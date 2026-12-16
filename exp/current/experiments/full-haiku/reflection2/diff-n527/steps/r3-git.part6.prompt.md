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
- 由于 / 因为 … 所以 and A 致使 B → (have-cause-91 :ARG1 result :ARG2 cause), as in the t0011 gold. When 导致 is the main verb of a simple clause (X 的 袭击 导致 数万 人 被 驱逐) → (导致-01 :ARG1 cause :ARG2 result :aspect performance), as in the t0017 gold. CLAUSES ， 因此 / 因而 RESULT and 有见于 X ， Y → (have-reason-91 :ARG1 result :ARG2 (and :op1 clause1 :op2 clause2 …)) as the ROOT, with every clause before 因此 inside ARG2. This holds even when the sentence opens with 然而 / 但: the t0003 gold wrote no but-91 there (然而 ， A 改变 初衷 ， 并 表示 … ， 计划 因此 告吹 → have-reason-91 :ARG1 告吹 :ARG2 (and 改变 表示)). Never a :reason (thing) pronoun when the cause is stated in the same sentence. 由于 X 等 缘故 → :cause (缘故 :ARG2-of (include-91 :ARG1 X)) on the main event.
- Write each graph once and finish it, for every sentence of the document. Never write drafts, prose notes between graphs ("Note: … should be removed"), disclaimers that the output is unfinished, `?` marks on roles (`:ARG?`, `:ARG1-of?`, `:name?`), placeholders or `...`. If something is wrong, fix it in the graph itself.
  - Never write `:modal-strength` inside a graph. Run 2 did it on every event again. Modality goes only in the document-level :modal triples.
  - Never reuse a variable from an earlier sentence (run 2 wrote s21g in sentence 22). Make a new node in each sentence and link it by :coref.
- Never invent relations or concepts. Seen and wrong: `:location`, `:poss`, `:domain`, `:ability`, `:week`, `:ref`, `:time-after`, `:same-event-as`, `:mod-also`, `:quote-of`, `:quant-group`, `:destination` (use :goal or :ARG2), `:distance` (use :extent or the ARG2 of 离 / 相隔), `:coord` (use and), `coordinate-entity`, `zone`, `hospital` (write 医院). Use :place for locations and :possessor for possessors. GPS coordinates 北纬 31.4118 ° 东经 34.3231 ° → (geographical-coordinate-entity :lat 31.4118 :long 34.3231), never string-entity or angle-quantity.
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
- Relational words take :op1 for physical positions: 海滩 上 → (上 :op1 (海滩)); 小屋 中 → (中 :op1 (小屋)); 尸体 附近 → (附近 :op1 尸体). An abstract 在 X 下 has no 下 node: 在 某些 情况 下 → :condition (情况 :mod (某些)); 寒潮 下 → :force (寒潮).
  - X 所在 的 Y / Y where X is → (Y :ARG2-of (have-location-91 :ARG1 X)), or (Y :ARG1-of (所在-01 :ARG0 X)).
  - 在 柯南 结局 中 (frame, not a place) → :topic (结局 …).
- Numbers are digits: 697 万 → 6970000; 24 , 470 → 24470.
  - Classifiers are never dropped:
    - 一款 游戏 → (游戏 :quant 1 :unit (款)); 一名 男子 → (男子 :quant 1 :unit (名)); 两个 结局 → (结局 :quant 2 :unit (个)).
    - Sold copies: 售出 24470 套 游戏 → (售出-01 :ARG1 (游戏 :quant 24470 :unit (套))). The counted noun is the node, the classifier is the :unit.
- Quantity words stay exactly as written: 很多 → :quant (很多), 许多 → :quant (许多), 多家 → :quant (多家); 多所 学校 → (学校 :quant (多) :unit (所)); 多地 → (地 :mod (多)). 部分 before a noun (部分 来源, 部分 地区) → :mod (部分), as in the t0008 and t0010 golds. Never replace one quantity word with another: 多 is never 很多, and 许多 is never 很多. Never more-than, never many.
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
- 以 X 形式 进行 / 发展 → (进行-04 :ARG0 thing :manner (形式 :ARG1-of (identity-91 :ARG2 X))), e.g. 以 视觉 小说 形式 → (形式 :ARG1-of (identity-91 :ARG2 (小说 :mod (视觉)))). Never (形式 :mod X) or :topic X. 发展 → 发展-05.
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
- When the token 时 is written (X 时 / 当 X 时 / 在 X 时), write :temporal (时 :op1 X) on the main event. The gold of docs t0008–t0010 did this 5 times: (使用-01 :temporal (时 :op1 (购买-01 …))), (时 :op1 (推出-01 …)), (时 :op1 (结婚-01 …)). 当 and 同时 between clauses are not nodes. 同时 / 之后 / 随即 / 最终 / 最后 / 当晚 used alone as adverbs → :temporal with THAT word: :temporal (同时), :temporal (最终), :temporal (随即), :temporal (最后). Never replace them with 之后, and never also add :mod (最终).
  - Never write `after` or `before` as a concept, and never date-interval.
- Discourse connectives:
- 但 / 但是 / 可是 / 不过 / 然而 → `but-91` (:ARG1 first clause, :ARG2 the 但 clause). When a sentence opens with 但 / 可是 / 但是 and has one main clause, the doc 18 gold wrote (s5b / but-91 :ARG1 main-clause) with that clause as its ONLY argument (6 times); write it that way, with a variable. If the sentence itself has a 但 between its own clauses, use :ARG1 / :ARG2. Never write (implicit-predicate) as a filler argument.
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
- Descriptions of what is true now in an encyclopedia or news text (X 是 Y 的 一种, 现存, 位于, 有 N 座, 认为 that is held today, a form that is 一般 used) → (document-creation-time :overlap e), as in the t0011 gold, which never used present-reference. Use present-reference :overlap only for truly generic, recurring facts (五百年 一 遇; 一 河 之 隔). Never use root, past-reference or future-reference. Never link an event to itself.
- Coreference:
  - Add a :coref triple for every pronoun, every 此 / 该 / 其 noun, and every repeated mention of a central entity: each named character in each sentence, the game (此 游戏), recurring places.
  - Chaining to the previous mention is fine. Use :subset-of for a member versus the group, e.g. 二人 or 他们 ⊂ a larger group.
  - Events corefer too (:same-event).
  - Both ends must be defined entity or event nodes: never a name node, never an and node, never a node to itself.
- EVERY node needs its own variable, leaves included: `:unit (s1u / 美元)`, `(s2a / and …)`, `:name (s3n / name :op1 "阿耀")`, `:mod (s5z / 这)`. A node written as `(美元)` or `(and` with no variable scores as nothing, and so does every triple attached to it. This still lost more points than anything else. The forms seen bare in practice were `(and`, `(or`, `(but-91`, `(consecutive`, `(have-reason-91`, `(exist-91`, `(multi-sentence`, `(subtract-91`, `(instead-of-91`, `(have-degree-91`, `(between`, `(date-entity`, `:unit (位)`, `:unit (科)`, `:unit (个)`, `:unit (月)`, `:quant (所有)`, `:quant (许多)`, `:mod (笔记本)`, `(后 :op1 …)`, `:dayperiod (上午)` and `:mod (逆冲)`. Before finishing, check that every `(` is followed by `s<number><letters> /`. Variables are always s + sentence number + letters: never `c4` or `x1`.
- Prices: 定价 3,499 美元 / 价格 为 3,499 美元 → (thing :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))) on the priced thing, not 定价-01 and not identity-91.
- Event venues: 在 活动 上 / 在 大会 上 → :place (活动) / :place (大会). Drop 上 here. Keep 上 / 中 / 下 with :op1 only for physical positions (海滩 上, 小屋 中).
- Modal and auxiliary words stay as :mod nodes on their event: 只能 → :mod (只能), 无法 → :mod (无法), 要 → :mod (要), 将 → :mod (将), 不得不 → :mod (不得不), 应当 → :mod (应当). Never drop them and never turn them into :polarity.
- More single tokens that stay whole: 此前 → :temporal (此前); 婚后 → :temporal (婚后); 次年 → :temporal (次年); 今日 → :temporal (今日); 人们 → (人们); 各地 → (各地 :part (country 中国)), never (地 :mod 各); 两侧 → (两侧), never (侧 :quant 两); 其下 → (其下); 原居国 → (原居国); 营养不良 → 营养不良-01; 两年 后 → (后 :op1 (两年)). Whole-word verbs: 刻有-01, 头戴-01, 称为-01, 配有-01, 重考-01. 二度 → :frequency 2.
- Demonstrative + classifier: 这种 金币 → (金币 :mod (这) :unit (种)). 这 一 举措 → (举措 :mod (这) :quant 1). Never :mod (这种). Material adjectives: 银质 硬币 → (硬币 :material (银质)); likewise 铜质.
- Government bodies are named entities: 国会 → (government-organization :name (name :op1 "国会")). 联邦 国会 → name "联邦" "国会". 中国 政府 → (government-organization :name (name :op1 "政府") :mod (country "中国")). 铸币局 → government-organization "铸币局".
- 有 before a subject noun meaning 'some' (有 学校 强制…, 有 学生 发 视频, 有 家长 投诉) → :quant (有) on that noun: (学校 :quant (有)). No exist-91 and no have-91 here.
- 随着 X (as X happens) → :temporal (随着 :op1 X) on the main event. A sentence opening with 例如 / 比如 / 如 that gives an example of the previous sentence → (sNh / have-example-91 :ARG2 main-event) as the root (t0014 gold; doc 16 used implicit-argument :example instead). For a list of further examples (其他 有名 的 X 包括 …) → (have-example-91 :ARG1 (implicit-predicate) :ARG2 main-event). Never :mod (比如).
- A number before a unit token that contains 万 / 亿 stays as written: 5.6 万元 → (monetary-quantity :quant 5.6 :unit (万元)). Multiply out only when 万 is a separate token from the unit.
- Rules, policies and general requirements (学校 不能 强迫 学生…, 不 强制 校服, 神父 可以 被 允许 祝福…, 重视 安全): the regulated events get :aspect habitual, not performance or state. The single act of announcing or issuing them (表示, 发出, 宣布) stays performance.
- 水浸 → (浸-01 :ARG2 (水) :aspect process), in every occurrence. Never a 水浸 noun.
- When a generic head token follows a proper name and the two together name the thing, the head is part of the name: 黄大仙 站 → (station "黄大仙" "站"); 黄大仙 中心 → (building "黄大仙" "中心"); 缅甸 内战 → (war "缅甸" "内战"). Named military operations such as 1027 行动 → war.
- 受 X 影响 ， … / 受 X 影响 而 … / 因 X 而 升级 → :cause (影响-01 :ARG0 X) on the main event (or have-cause-91). Never have-reason-91 for weather or other physical causes.
- N 年 一 遇 → (遇-01 :aspect habitual :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant N :unit (年)))). Frequency expressions make the event habitual, not state.
- Office titles after an organization: 政务司 司长 X → (individual-person X :ARG1-of (have-org-role-91 :ARG2 (government-organization "政务司") :ARG3 (司长))). Never (司长 :mod 政务司), and never have-org-role-92.
- Write the variable the moment you open a parenthesis: type `(s4x / ` before the concept, every time. Run 1 of doc 13 even wrote root predicates bare (`(开始-01`, `(接触-01`, `(分配-01`, `(掌握-01`), which lost the whole sentence. Bare `(and`, `(consecutive`, `(have-reason-91`, `(but-91` roots and bare leaves such as `:mod (全部)` or `:unit (位)` lose the node and every triple under it. When the graph is finished, scan it once for any `(` not followed by `s<number>`. Write the document-level triples by copying variables from the finished graphs: run 1 of doc 13 pointed at s14kai, s15jc, s16f, s22j, s27t and s28b, none of which existed.
- Armies: 以色列 国防军 → (armed-organization :name (name :op1 "国防军")) with country 以色列 as its possessor. 以军 → (军队) with country 以色列 as its possessor. But the t0017 gold typed the named forces of a civil war as military: 缅军 → (military :name (name :op1 "缅军")) (never 军队 :possessor 缅甸), and likewise 钦兰 国防军, 人民 防卫军, 三兄弟 联盟, 若开 军部队. 军政府 stays a plain node (军政府), not a named organization. NGOs and UN agencies (世界 中央 厨房, 联合国 … 处) → international-organization.
- An ordinal with a classifier keeps the classifier inside the ordinal-entity: 第一 辆 汽车 → (汽车 :ord (ordinal-entity :value 1 :unit (辆))); 第三次 袭击 → (袭击-01 :ord (ordinal-entity :value 3 :unit (次))).
- X 前 / 后 + a duration: 事发 前 3 天 → (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01))); 空袭 发生 前 一 小时 → (temporal-quantity :quant (一) :unit (小时) :mod (前 :op1 (发生-01 …))).
- Numerals written in Chinese characters stay as nodes: 一种 牌坊 → (牌坊 :quant (一) :unit (种)); 明清 二代 → (明清 :quant (二) :unit (代)); 四 大 字 → (字 :quant (四)); 前 两天 → :quant (两); 一亿五千万 港元 → (monetary-quantity :quant "一亿五千万" :unit (港元)), never 150000000. Numbers written in Arabic digits stay digits.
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
- PERIOD / ORG 有 N 位 X V … (本季 有 16 位 设计师 争取 冠军 头衔; UNRWA 已 有 173 名 工作 人员 身亡) → V is the root, with X as its argument and :temporal (本季); the organization goes on X (人员 :ARG0-of (工作-01 :place org)). No have-91 or exist-91 here. A clause opening with 结果 → (consecutive :op1 first :op2 (second :mod (结果))). 鉴于 X (的 关系) → :reason X on the main event.
- Modality of reported, unverified claims (tabloid stories, rumours, X 引用 报导, 据传, 传, 称 that an odd thing happened): the reporting events (引用-01, 报导-01) are (author :full-affirmative e). Each event of the reported content gets (author :partial-affirmative e), plus (source :partial-affirmative e), where the source is the reporting newspaper or person node. A claim the text presents as false → full-negative.
- X 引用 报导 ， CONTENT → (引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 CONTENT)), or (consecutive :op1 (引用-01 :ARG0 X :ARG1 (implicit-argument)) :op2 (报导-01 :ARG0 X :ARG1 CONTENT)). Several sources → :ARG0 (and :op1 … :op2 …), with (等) as the last op when written. 据 / 根据 X 报告 / 报道 ， CONTENT → (报告-01 :ARG0 X :ARG1 CONTENT) as the root, with no 据-02 node (t0018 gold), or CONTENT as root with :source (报道 :source X) (t0011 gold). Online news sites (新华网, 凤凰网, 环球网, 新浪网) → newspaper.
- 虽然 / 尽管 X ， (但 / 不过 / 可是 / 仍) Y, with the concessive clause FIRST → (but-91 :ARG1 X :ARG2 Y). When 尽管 X comes AFTER the main clause (Y ， 尽管 X) → (have-concession-91 :ARG1 Y :ARG2 X) as the root, or :concession X on Y's event (t0017 gold, both cases).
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
- Narrated plots (doc 18): link each sentence's main event to the previous sentence's main event as (previous-main :after current-main), e.g. (s3x :after s4x). That is the form the gold and the guidelines use. Never write the reversed (current :before previous), which scores nothing. Give (document-creation-time :before e) only to the first event of the plot and to events that start a new section (e.g. 'in the Conan ending').
- A title token written after a character's name belongs to the name: 阿笠 博士 → name "阿笠" "博士"; 熊田 巡警 → "熊田" "巡警"; 三井 镇长 → "三井" "镇长". No :mod or have-org-role-91 for these. Split names only at the spaces: 箍 山彻 → "箍" "山彻", never "箍山" "彻".
- have-91 takes only :ARG1 (possessor) and :ARG2 (possessum); never :possessor / :possessum inside it. 事件 有 两个 犯人 (an event has culprits) → (exist-91 :ARG1 (事件) :ARG2 (犯人 :quant 2 :unit (个))).
- Game mechanics: events embedded under 让-02 / 需要-02 / 能 (沟通, 移动, 调查, 检查, 选择, 放置, 出示) are :aspect performance, not activity or process. Only events named as the purpose of a command or a game type, such as (指令 :purpose (对话-01)) or (游戏 :topic (拆除-01)), are process. Senses: 抢 到手 → 抢-04; 下跌 至 X → (下跌-02 :ARG1 X); 破解 / 解破 案件 → 破解-01; 捡回来 → 捡回-01.
- Doc 18 again: run 1 opened with a preface, run 2 wrote nearly every non-root node bare and wrote `:ARG1-of? ` / `:purpose? `, and both runs pointed coref triples at variables that do not exist (s4s, s24, s32jn, s48w) or at a node itself. Before writing the coref list, copy each variable from the finished graphs. Chain every mention of each named character (柯南, 金田一, 日冲 龙平 …) across sentences.
- A money amount used as the denomination of a coin, note or stamp (3 美元 金币, 2.5 美元 金币, 3 美分 邮票, 银质 3 美分 硬币) → (金币 :quant 3 :unit (美元)) on the noun itself, as in the doc t0008 gold. have-value-91 is only for a price stated with 定价 / 价格 为 / 售卖. Never put have-value-91 on a denomination.
- 首款 / 首部 and numbered names such as 一号 (中央 一号 文件) stay whole as :mod: (装置 :mod (首款)), (文件 :mod (中央) :mod (一号)). Never ordinal-entity for these. Only 首次 / 第 N + classifier get :ord.
- Product, festival and facility names keep their head noun inside the name: M2 处理器 → (product :name (name :op1 "M2" :op2 "处理器")); likewise R1 处理器 and Mac 电脑 → product "Mac" "电脑"; 连花清瘟 胶囊 → product "连花清瘟" "胶囊"; 竹篙湾 检疫 中心 → one named facility with all three tokens. 圣诞 / 元旦 → (festival :name (name :op1 "圣诞")). Never write (处理器 :mod (M2)) or a plain 圣诞 node.
- A side or position word before 刻有 / 有 / 是 goes on the event as :place, and the whole object is the argument: 硬币 正面 刻有 X → (刻有-01 :ARG1 (硬币) :ARG2 X :place (正面)); 周围 有 花环 → (有-03 :ARG1 硬币 :ARG2 (花环) :place (周围)); 背面 的 中间 是 X → (identity-91 :ARG1 硬币 :ARG2 X :place (背面 :part (中间))). An object 存在 versions or kinds (这种 硬币 存在 多种 版本) → (have-91 :ARG1 硬币 :ARG2 版本). Never write 硬币 :part 正面, (周围 :op1 …) or exist-91 here.
- Opinion and claim verbs (认为-01, 指-02, 视-02) take :aspect state, not performance. These are the t0008 and t0009 golds.
- Write every graph INDENTED, one role per line, never a whole graph on one line. Run 2 of t0013 and run 2 of t0014 wrote one-line graphs and left dozens of nodes bare: (里氏), (该), (同性), (某些), (identity-91 …), (have-org-role-91 …), (include-91 …), (达到-01 …). In t0003 BOTH runs again wrote bare modifiers inside nested nodes: (电视 :mod (收费)), (牌照 :mod (地区性)), (台 :mod (该)), (频道 :mod (主)), (电视台 :mod (中文)), plus `:ARG1-of (identity-91`, `:ARG2-of (include-91`, `(subtract-91` as root, `:op1 (date-entity :time (h10m00))`. The short modifier inside a nested node is where bare leaves slip in: write (s6m / 收费) there too. Coref triples use only variables copied from the graphs: never invented ones such as s3tn-ref.
- A verb PropBank lacks, and that cannot be split into verbs it has, still takes -01 in the gold, never -00: 停驶-01, 失联-01, 移除-01, 外宿-01. PropBank verbs seen as -00 in the runs: 返校-01, 保暖-01 (ARG0 the thing that keeps warm), 收礼-01, 着重-01, 避寒-01, 半倒-01 (one predicate; never 倒-01 :mod 半).
- 婚姻 (只能) 是 一 男 一 女 之间 / 视 婚姻 为 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant (一)) :op2 (女 :quant (一)))) :ARG2 (婚姻)), with 只能 as :mod. Never identity-91 here.
- 强制 要求 X / 不 强制 要求 校服 → (要求-01 :ARG1 X :manner (强制) :polarity -). 强制 is 强制-01 only when it is the only verb (强制 学生 穿 校服, 强制 校服).
- A city's bureau or department is a plain noun with its place: 广州 市 教育局 → (教育局 :place (city :name (name :op1 "广州" :op2 "市"))); 泉州 教育局, 教育 部门 likewise. Never a named government-organization. 全 台 → (region :name (name :op1 "全" :op2 "台")). More token splits: 保暖服 → (服 :mod (保暖)); 热饮 → (饮 :mod (热)).
- News reports AND encyclopedia / Wikipedia-style articles (anything that is not a narrated fiction plot): give the main event of EVERY sentence its own (document-creation-time :before e), and chain only events inside the same sentence. NEVER write a triple that links two different sentences (s1x :after s2y, s5f :after s6st …): the t0013, t0015, t0016, t0017 and t0018 golds have none. Both runs of t0018 chained s12→s13→…→s29 again and lost all of those triples. In t0017 the gold even linked embedded events straight to DCT: (document-creation-time :before e). Before writing a temporal triple, check that both of its variables carry the same sentence number (or that one end is a constant).
- In news reports, events under 要求 / 提醒 / 应 / 宜 / 可以 get (author :full-affirmative e), or :full-negative when the event carries :polarity -. Never partial- or neutral- for them (t0015 gold).
- 开始 / 继续 + verb: the golds use two forms. In news reports (t0017) the started event is the head: 反对派 开始 联合 → (联合-01 :ARG0 (反对派) :ARG1-of (开始-01 :aspect performance)); 继续 进行 → (进行-01 :ARG1-of (继续-01)). In encyclopedia histories (t0003) 开始-01 / 继续-01 is the head with the verb as ARG1: 继续 限于 卑诗省 以内 广播 → (继续-01 :ARG1 (限于-02 :ARG0 X :ARG1 (以内 :op1 province) :ARG2 (广播-01)) :aspect state); 开始 全国 播放 → (开始-01 :ARG0 X :ARG1 (播放-01 :aspect habitual)). 政变 is always the event 政变-01, never a plain noun.
- Forms from t0016: 各区 is one token → (各区 :part (city 香港)), never (区 :mod 各). 送院 → one predicate 送院-00. 无需 / 不必 + V → (V :polarity -) with no 需要 node. A need with no needer (站点 需要 关闭) → (需要-01 :ARG1 (关闭-01 …) :aspect state). 降 暴雨 / 下 暴雨 → 降-01 / 下-05. 恰逢 X → :temporal (恰逢 :op1 X), never 恰逢-00.
- A verb + 着 / 著 that describes a scene (洪水 浸泡 著 电梯; 漂浮 着 杂物), and being trapped (被 困 于 站内), take :aspect state, not activity or performance.
- A list ending in 等 under a broad category word (孟加拉 、 印度 和 泰国 等 邻国; 谬杭 等 地区) → (邻国 :example (and :op1 … :op3 …)), with no 等 node, as in the t0017 gold. Keep include-91 with (等) for 等 人 / 等 语言 lists.
- A concept is ONE token with no space inside: never `(x / 加沙 地带)`. A multi-token place is a named entity or a :mod chain. Every variable you point to must be defined in the same sentence: run 1 of t0018 lost the WHOLE of sentence 8 to `(s8gg2 / 加沙 地带)` and an undefined `s8g2`, and run 2 used s8gaza, s11o2 and s20q, none of them defined. When you want to reuse a node, check that its variable appears earlier in that graph; otherwise write a new node.
- Entity concepts nested inside roles need variables too: `:ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆))`, `:extent (s18d / distance-quantity :quant 2.43 :unit (s18k / 公里))`, `:quant (s6q / 二) :unit (s6u / 代)`, `:quant (s25q / 有)`. Run 1 of t0018 wrote every ordinal-entity bare, and run 2 wrote `:unit (辆)`, `(identity-91`, `(have-91` and `distance-quantity` bare.
- 以方 / 以色列 方面 / 美方 → the named country node itself (country "以色列"), with no 方 node. A bare country word such as 以色列 is always (country :name …), never a plain (以色列) node. 哈马斯 → armed-organization.
- Members picked out of a group: 遇难者 中 1 人 为 A ， 1 人 来自 B … → (include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 …) :ARG2 (遇难者)); 31 人 死亡 ， 其中 27 人 为 儿童 → (人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童))))). Never :part-of. 来自 X → (来自-01 :ARG0 person :ARG1 X). X 籍 / X 国籍 → (nationality :name …), not country.
- Plans and applications: 计划-01 takes :aspect endeavor, not performance. The planned or applied-for events under 计划 / 申请 (售-01, 发展-05, 转型-01, 加入-02, 创办-01, 改为-01) take :aspect process. 申请-01 itself stays performance (t0003 gold).
- 无意 V → (无意-01 :ARG0 x :ARG1 V :aspect state), with no :polarity on V. 难以 V → no 难以 node: V is written plainly, plus (author :partial-negative V) (t0003 gold: 认为 温哥华 地区 难以 支持 … → 支持-01 partial-negative).
- 设 / 设于 / 设在 (headquarters, branch, slot is located at) → (设-01 :ARG1 thing :ARG3 place), never 设于-00 or exist-91. 设有 → (设有-01 :ARG0 owner :ARG1 thing). 介乎 X 和 Y → (介乎-01 :ARG0 thing :ARG1 (range :op1 X :op2 Y)), never between, and or 介乎-00.
- Clock times go to the 24-hour form when the text says 晚 / 晚间 / 当晚: 每晚 7 : 30 → (date-entity :time (s28h / h19m30)); 当晚 11 : 30 → h23m30; 01 : 30 → h01m30. A time is always inside a date-entity, never :time on an event. 每天 alone → :frequency (每天); 每天 两次 → rate-entity-91.
- The channels a TV station runs (城市 2 高清 台, Talentvision II, a 主 频道 named in parentheses) → broadcast-program with all name tokens. The station itself (城市 电视) → company. A shopping mall (列治文 时代坊 商场) → building with all tokens.

## Edits so far (most recent last)

- applied add: t0017 gold used :example twice; runs wrote include-91 with 等
- applied add: Malformed concepts and undefined variables lost entire sentences in t0018
- applied add: ordinal-entity and quantity entities were written bare in t0018 and t0011
- applied modify: t0018 runs invented :distance, :location and zone, and wrote coordinates wrongly
- applied modify: Both t0018 runs chained sentences again despite the note
- applied modify: t0011 gold used DCT :overlap for current states; runs used present-reference
- applied modify: t0011 gold used have-cause-91 for all three 由于/因为…所以; runs wrote have-reason-91
- applied add: t0018 runs wrote 方 :possessor country and a plain 以色列 node
- applied add: t0018 gold used include-91 and nationality; runs wrote :part-of and country
- applied modify: Run 1 of t0018 wrote have-91 for 已 有 N 人 身亡
- applied modify: Runs split the single tokens 各地, 两侧 and 原居国 in t0011 and t0018
- applied modify: t0018 and t0011 golds had no 据-02 node; runs wrote one
- applied modify: t0003 gold made 继续/开始 the head; the old 'never' contradicted it
- applied modify: t0003 gold used have-reason-91 as the root for 因此 with clauses as ARG2; runs wrote :reason thing or but-91
- applied add: Both t0003 runs gave 计划 and planned events performance
- applied add: Runs wrote 放弃 :polarity -, 难以-01 and :mod 难以
- applied add: Runs invented 设于-00, used exist-91, and wrote between/and for 介乎
- applied add: Run 1 wrote h7m30 and :time on an event; both runs turned 每天 into a rate-entity
- applied add: Both t0003 runs typed channels as company and the mall as market
- applied modify: Bare leaves recurred in both t0003 runs

The practice material is given to you in 11 parts; this is part 6. The current notes already hold what you wrote from the earlier parts.

## Practice document 13 (zh-t0005)

The document, one sentence per line: the sentence number, a tab, its words.

1	于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， 1970 年 考入 中国 人民 解放军 军乐团 。
2	1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 。
3	他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院 颁发 的 政府 特殊 津贴 。
4	于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。
5	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 建议 人 。
6	于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。
7	在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐器 演奏 出 语录歌 和 样板戏 片段 。
8	幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。
9	1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。
10	虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。
11	1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。
12	于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。
13	后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。
14	考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。
15	在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。
16	进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。
17	由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的 时间 偷偷 练习 单簧管 ， 学习 视唱 练耳 和 音乐 理论 。
18	凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。
19	在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。
20	于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任 中国 人民 解放军 军乐团 团长 ， 至 2010 年 7 月 不再 担任 。
21	2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。
22	翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。
23	2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 全国 各地 的 部队 、 学校 、 机关 、 厂矿 演出 ， 受到 热烈 欢迎 。
24	他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国际 管乐 大赛 评委 ， 2010 年 被 教育部 聘为 全国 艺术 教育 委员会 常委 。
25	此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 管乐 节 、 中国 青岛 青少年 管乐 夏令营 等 大型 活动 ， 并 担任 艺术 总监 。
26	于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。
27	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。
28	他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； 在 婚丧 、 商业 活动 中 播放 国歌 。
29	还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。
30	而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。
31	2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 中 引用 的 一个 国歌 曲谱 版本 有 几十处 错误 的 新闻 ， 并 表示 “ 这些 现象 都 太 不 应该 了 ” 。
32	他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。
33	为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 国歌 。
34	他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。
35	2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌 法 》 。
36	在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩 ” 。
37	另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。
38	于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。
39	2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。
40	1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， 适度 严谨 ， 柔中 有 刚 ， 刚中 有 柔 ， 他 的 指挥棒 运行 的 点 和 线 之间 闪烁着 生命 的 活力 与 光彩 ” ， 被 乐评界 誉为 国内 “ 最具 人气 和 影响力 的 军旅 指挥家 ” 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i1 / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1cn / name :op1 "日照")
                :place (s1pv / province
                    :name (s1pvn / name :op1 "山东")))))
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1g / 指挥家
            :mod (s1j / 军旅)
            :place (s1co / country
                :name (s1con / name :op1 "中华" :op2 "人民" :op3 "共和国"))))
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1gc / 指挥
            :mod (s1gn / 国家)
            :mod (s1yi / 一级)))
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1sj / 少将
            :mod (s1ls / 陆军)))
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1sc / and
            :op1 (s1sch / school :name (s1scn / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1un / university :name (s1unn / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1e / 考入-01
        :ARG0 s1p
        :ARG1 (s1am / armed-organization
            :name (s1amn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 担任-01
        :ARG0 (s2p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s2t / and
            :op1 (s2y / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG1 s2p
                    :ARG2 (s2o / armed-organization
                        :name (s2on / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s2z / 指挥 :ARG3-of s2h)
            :op3 (s2q / 队长 :mod (乐队) :ARG3-of s2h)
            :op4 (s2v / 团长 :mod (副) :ARG3-of s2h)
            :op5 (s2w / 团长 :ARG3-of s2h))
        :duration (s2j / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect performance)
    :op2 (s2c / 担任-01
        :ARG0 s2p
        :ARG1 (s2m / 总监
            :mod (音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG1 s2p
                :ARG2 s2o))
        :mod (s2cx / 现任)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h1 / have-org-role-91
        :ARG1 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3o / political-organization
            :name (s3on / name :op1 "全国" :op2 "政协"))
        :ARG3 (s3r / 委员 :ord (s3ord / ordinal-entity :value 11))
        :mod (s3tg / 同时)
        :mod (s3al / 也))
    :op2 (s3h2 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3wl / organization :name (s3wln / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3r2 / 委员))
    :op3 (s3h3 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3xh / association
            :name (s3xhn / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3zx / 主席))
    :op4 (s3h4 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3yj / association
            :name (s3yjn / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3ls / 理事))
    :op5 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (政府)
            :mod (特殊)
            :ARG1-of (s3f / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3gn / name :op1 "国务院"))))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG1 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :cause (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4g / 指挥-01
            :ARG0 s4p
            :ARG1 (s4y / 演奏-01 :ARG1 (s4gy / 国歌))
            :place (s4ev / 活动
                :mod (s4qd / 庆典
                    :mod (s4gj / 国家)
                    :mod (s4zd / 重大))))
        :frequency (s4mc / 多次)
        :mod (s4z / 曾)
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5y / 提出-01
        :ARG0 (s5p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5t / 提案-01
            :ARG1 (s5l / 立法-01 :affectee (s5g / 国歌)))
        :mod (s5lx / 连续)
        :duration (s5dd / temporal-quantity :quant 10 :unit (s5du / 年))
        :mod (s5dou / 都)
        :place (s5h / 会议
            :mod (s5zx / political-organization
                :name (s5zxn / name :op1 "全国" :op2 "政协")))
        :temporal (s5hh / 后
            :op1 (s5x / 当选-01
                :ARG0 s5p
                :ARG1 (s5v / have-org-role-91
                    :ARG1 s5p
                    :ARG2 (s5zx2 / political-organization
                        :name (s5zxn2 / name :op1 "全国" :op2 "政协"))
                    :ARG3 (s5w / 委员))
                :temporal (s5d / date-entity :year 2008)))
        :aspect performance)
    :op2 (s5c / 成为-01
        :ARG1 s5p
        :ARG2 (s5r / 人
            :mod (s5zy / 主要)
            :ARG0-of (s5o / 建议-01
                :ARG1 (s5l2 / 立法-01 :affectee (s5g2 / 国歌))))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6cn / name :op1 "日照")
            :place (s6pr / province :name (s6pn / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6gg / city :name (s6gn / name :op1 "高密"))
        :aspect activity)
    :op3 (s6h / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6x / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7c / 参加-01
        :ARG0 (s7p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7b / 宣传队 :mod (s7xx / 学校))
        :temporal (s7x / 年级 :mod (小学) :quant (三))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7p
        :ARG1 (s7z / 自学-01
            :ARG0 s7p
            :ARG1 (s7ins / and
                :op1 (s7ir / 竹笛)
                :op2 (s7ik / 口琴)
                :op3 (s7ie / 二胡)
                :op4 (s7iw / 等)))
        :aspect performance)
    :op3 (s7e / 演奏-01
        :ARG0 s7p
        :ARG1 (s7sj / and
            :op1 (s7lv / 语录歌)
            :op2 (s7pd / 片段 :mod (样板戏)))
        :instrument (s7yq / 乐器 :quant (一些))
        :mod (s7nn / 能)
        :mod (s7yj / 已经)
        :temporal (s7dd / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8b / 为主-01
        :ARG0 (s8x / and
            :op1 (s8l / 学习-01
                :ARG0 (s8p / person :refer-person 3rd :refer-number singular)
                :ARG1 (s8mu / 音乐))
            :op2 (s8lj / 了解-01 :ARG0 s8p :ARG1 s8mu))
        :ARG1 (s8ms / 摸索-01 :ARG0 s8p)
        :temporal (s8yn / 幼年)
        :mod (s8zy / 主要)
        :aspect state)
    :op2 (s8t / 尽显-01
        :ARG1 (s8tal / 天赋
            :mod (音乐)
            :possessor s8p)
        :temporal (s8zh / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9b / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9ag / temporal-quantity :quant 13 :unit (s9u / 岁)))
        :ARG1 (s9y / 年龄)
        :temporal (s9d / 底
            :part-of (s9yr / date-entity :year 1968))
        :aspect performance)
    :op2 (s9c / 报名-01
        :ARG0 s9p
        :ARG1 (s9ge / 参加-01
            :ARG0 s9p
            :ARG1 (s9jb / military :name (s9jbn / name :op1 "工程兵")))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s10x / and
            :op1 (s10tx / 体检-01 :ARG0 s10p)
            :op2 (s10zx / 政审-01 :ARG0 s10p))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :polarity -
        :ARG1 s10p
        :reason (s10m / 满-02
            :polarity -
            :ARG0 s10p
            :ARG1 (s10ag / 年龄))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / consecutive
    :op1 (s11c / 招生-01
        :ARG0 (s11o / armed-organization
            :name (s11on / name :op1 "解放军" :op2 "军乐团"))
        :place (s11p / province :name (s11pn / name :op1 "山东"))
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11g / city
            :name (s11gn / name :op1 "高密")
            :mod (s11w / 整个))
        :ARG2 (s11nm / 名额 :quant 8 :unit (个))
        :mod (s11j / 只有)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12x / 入选-01
        :ARG0 (s12p / individual-person :name (s12n / name :op1 "于海"))
        :polarity -
        :cause (s12k / 咳嗽-01 :ARG0 s12p)
        :aspect performance)
    :ARG2 (s12c / 接到-01
        :ARG0 s12p
        :ARG1 (s12nt / 通知-01
            :ARG2 s12p
            :ARG1 (s12r / 让-02
                :ARG1 s12p
                :ARG2 (s12t / 体检-01 :ARG0 s12p :mod (s12zc / 再次))))
        :temporal (s12h / 后 :op1 (s12ds / 数天))
        :reason (s12kx / 空缺-01
            :ARG1 (s12m / 名额 :quant (一) :unit (个))
            :place (s12cn / county :name (s12cnn / name :op1 "临县")))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / consecutive
    :temporal (s13lt / 后来)
    :op1 (s13b / 通过-03
        :ARG0 (s13p / person
            :refer-person 3rd
            :refer-number singular
            :mod (s13m / 满-02
                :polarity -
                :ARG0 s13p
                :ARG1 (s13y / temporal-quantity :quant 15 :unit (s13u / 岁))))
        :ARG1 (s13t / 体检-01 :ARG0 s13p)
        :temporal (s13dt / 当时)
        :mod (s13sl / 顺利)
        :aspect performance)
    :op2 (s13c / 考入-01
        :ARG0 s13p
        :ARG1 (s13am / armed-organization
            :name (s13amn / name :op1 "解放军" :op2 "军乐团"))
        :manner (and
            :op1 (s13e / 努力)
            :op2 (s13ta / 天赋 :possessor s13p))
        :mod (s13cg / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14k / 开始-01
    :ARG0 (s14p / individual-person :name (s14n / name :op1 "于海"))
    :ARG1 (s14b / 学习-01
        :ARG0 s14p
        :ARG1 (s14m / 音乐)
        :mod (s14zh / 正式))
    :mod (s14c / 才)
    :temporal (s14h / 之后
        :op1 (s14ce / 考入-01
            :ARG0 s14p
            :ARG1 (s14am / armed-organization
                :name (s14amn / name :op1 "解放军" :op2 "军乐团"))))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 接触-01
    :polarity -
    :ARG0 (s15p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s15i / 乐器 :mod (西洋))
    :mod (s15w / 完全)
    :temporal (s15h / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15j / 家乡 :possessor s15p)))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / 分配-01
    :ARG0 (s16l / 老师)
    :ARG1 (s16p / person :refer-person 3rd :refer-number singular)
    :ARG2 (s16b / 吹奏-01
        :ARG0 s16p
        :ARG1 (s16d / 单簧管))
    :temporal (s16h / 后
        :op1 (s16e / 进入-01
            :ARG0 s16p
            :ARG1 (s16am / armed-organization
                :name (s16amn / name :op1 "军乐团"))))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17h / exist-91
        :ARG1 (s17s / 学员
            :part-of (s17am / armed-organization
                :name (s17amn / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17tt / temporal-quantity :quant 1 :unit (s17un / 小时) :mod (不到))
        :frequency (s17dy / 每天)
        :cause (s17c / 处于-01
            :ARG1 (s17tm / 时期
                :mod (文化)
                :mod (大革命)
                :temporal (s17ny / 当年)))
        :aspect state)
    :ARG2 (s17u / and
        :op1 (s17v / 利用-01
            :ARG0 (s17p / person :refer-person 3rd :refer-number singular)
            :ARG1 (s17t / 时间
                :ARG1-of (s17r / 休息-01
                    :ARG0 (s17q / person :mod (别人))))
            :mod (s17yy / 也)
            :mod (s17hu / 会)
            :purpose (s17k / 练习-01
                :ARG0 s17p
                :ARG1 (s17d / 单簧管)
                :manner (s17tu / 偷偷))
            :aspect performance)
        :op2 (s17l / 学习-01
            :ARG0 s17p
            :ARG1 (and
                :op1 (s17vc / 视唱)
                :op2 (s17lj / 练耳)
                :op3 (s17lt / 理论 :mod (音乐))))))

# ::snt 18
# sentence level graph:
(s18a / 掌握-01
    :ARG0 (s18p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :topic (s18ins / 乐器 :mod (西洋)))
    :manner (and
        :op1 (s18q / 勤奋)
        :op2 (s18w / 悟性))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19b / 脱颖而出-01
        :ARG0 (s19p / individual-person :name (s19n / name :op1 "于海"))
        :place (s19z / 中
            :op1 (s19k / 考核-01
                :temporal (s19h / 之后)))
        :aspect performance)
    :op2 (s19e / 进入-01
        :ARG0 s19p
        :ARG1 (s19zz / 阶段
            :mod (正规)
            :mod (紧张)
            :temporal-of (s19l / 学习-01
                :ARG0 s19p
                :place (s19yx / 院校)))
        :temporal (s19h2 / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20b / 担任-01
        :ARG0 (s20p / individual-person :name (s20n / name :op1 "于海"))
        :ARG1 (s20t / and
            :op1 (s20y / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG1 s20p
                    :ARG2 (s20o / armed-organization
                        :name (s20on / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s20z / 指挥 :ARG3-of s20h)
            :op3 (s20q / 队长 :mod (乐队) :ARG3-of s20h)
            :op4 (s20v / 团长 :mod (副) :ARG3-of s20h))
        :mod (s20xx / 先后)
        :duration (s20j / 间
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :aspect performance)
    :op2 (s20c / 出任-01
        :ARG0 s20p
        :ARG1 (s20u / 团长
            :ARG3-of (s20h2 / have-org-role-91
                :ARG1 s20p
                :ARG2 (s20w / armed-organization
                    :name (s20wn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20e / 担任-01
        :polarity -
        :ARG0 s20p
        :temporal (s20zh / 至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21b / 举办-01
        :ARG0 (s21p / person :refer-person 3rd :refer-number singular)
        :mod (s21zi / 自)
        :ARG1 (s21ass / association
            :name (s21an / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21c / 推举-01
        :ARG1 s21p
        :ARG2 (s21z / 主席 :ord (s21o / ordinal-entity :value 1))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 举办-01
    :ARG0 (s22p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / consecutive
    :op1 (s23b / 放到-01
        :ARG0 (s23p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23e / 精力 :quant (更多))
        :goal (and
            :op1 (s23t / 推广-01 :ARG0 s23p :ARG1 (s23m / 管乐))
            :op2 (s23q / 普及-01 :ARG0 s23p :ARG1 s23m))
        :temporal (s23h / 后
            :op1 (s23dd / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23c / 举办-01
        :ARG0 s23p
        :ARG1 (s23l / 讲座 :mod (音乐) :mod (普及))
        :place (s23g / 高校 :mod (各大))
        :mod (s23xx / 先后)
        :aspect performance)
    :op3 (s23d / 演出-01
        :ARG0 s23p
        :place (and
            :op1 (s23bd / 部队)
            :op2 (s23xy / 学校)
            :op3 (s23jg / 机关)
            :op4 (s23cx / 厂矿))
        :mod (s23jj / 经常)
        :aspect performance)
    :op4 (s23f / 欢迎-01
        :ARG1 s23p
        :mod (s23rl / 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24b / 担任-01
        :ARG0 (s24p / person :refer-person 3rd :refer-number singular)
        :ARG1 (and
            :op1 (s24ex / 执委
                :ARG3-of (s24h / have-org-role-91
                    :ARG1 s24p
                    :ARG2 (s24o / government-organization
                        :name (s24on / name :op1 "解放军" :op2 "艺术" :op3 "系列"))))
            :op2 (s24zr / 主任 :mod (副) :ARG3-of s24h))
        :mod (s24hai / 还)
        :aspect state)
    :op2 (s24c / 担任-01
        :ARG0 s24p
        :ARG1 (s24pj / 评委 :quant (许多))
        :aspect performance)
    :op3 (s24d / 担任-01
        :ARG0 s24p
        :frequency (s24mc / 多次)
        :place (s24gw / 国外)
        :ARG1 (s24pk / 评委
            :topic (s24ev / 大赛 :mod (国际) :mod (管乐)))
        :aspect performance)
    :op4 (s24e / 聘-01
        :ARG0 (s24g / government-organization :name (s24gn / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24cm / 常委
            :ARG3-of (s24hh / have-org-role-91
                :ARG1 s24p
                :ARG2 (s24cc / government-organization
                    :name (s24ccn / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24y / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :mod (s25cx / 此外)
    :op1 (s25i / identity-91
        :ARG1 (s25p / individual-person :name (s25n / name :op1 "于海"))
        :ARG2 (s25j / 教授
            :mod (兼职)
            :ARG3-of (s25h / have-org-role-91
                :ARG1 s25p
                :ARG2 (s25u / 大学 :quant (十余) :unit (所)))))
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (and
            :op1 (s25f1 / festival
                :name (s25f1n / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
            :op2 (s25f2 / festival
                :name (s25f2n / name :op1 "上海" :op2 "管乐" :op3 "节"))
            :op3 (s25f3 / festival
                :name (s25f3n / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
            :op4 (s25w / 等)
            :mod (s25dx / 大型))
        :aspect performance)
    :op3 (s25d / 担任-01
        :ARG0 s25p
        :ARG1 (s25z / 总监 :mod (艺术))
        :mod (s25bx / 并)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26b / 当选-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ord (s26o / ordinal-entity :value 11)
            :ARG3-of (s26h / have-org-role-91
                :ARG1 s26p
                :ARG2 (s26g / political-organization
                    :name (s26gn / name :op1 "全国" :op2 "政协"))))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26e / 进入-01
        :ARG0 s26p
        :ARG1 (s26zj / 政界)
        :temporal (s26cs / 从此)
        :purpose (s26f / 参政-01 :ARG0 s26p)
        :aspect performance)
    :op3 (s26r / 连任-01
        :ARG0 s26p
        :ARG1 (s26x / 委员 :ARG3-of s26h)
        :temporal (s26y / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27y / 提出-01
    :ARG0 (s27p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s27t / 提案-01
        :ARG1 (s27l / 立法-01 :affectee (s27g / 国歌)))
    :mod (s27lx / 连续)
    :duration (s27dd / temporal-quantity :quant 10 :unit (s27du / 年))
    :mod (s27dou / 都)
    :place (s27h / 会议
        :mod (s27zx / political-organization
            :name (s27zxn / name :op1 "全国" :op2 "政协")))
    :temporal (s27hh / 后
        :op1 (s27x / 当选-01
            :ARG0 s27p
            :ARG1 (s27v / have-org-role-91
                :ARG1 s27p
                :ARG2 (s27zx2 / political-organization
                    :name (s27zx2n / name :op1 "全国" :op2 "政协"))
                :ARG3 (s27w / 委员))
            :temporal (s27d / date-entity :year 2008)))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s28i / 出现-01
        :ARG1 (s28l / 乱象
            :quant (一些)
            :example (and
                :op1 (s28c / 改变-01
                    :quote s28b
                    :manner (随意)
                    :ARG1 (and
                        :op1 (s28sp / 速度 :possessor (s28gy / 国歌))
                        :op2 (s28qx / 情绪 :possessor s28gy)))
                :op2 (s28xy / 嬉笑-01
                    :quote s28b
                    :temporal (s28yc / 演唱-01 :ARG1 s28gy :quote s28b))
                :op3 (s28pl / 播放-01
                    :quote s28b
                    :ARG1 s28gy
                    :place (and
                        :op1 (s28hs / 婚丧)
                        :op2 (s28sy / 活动 :mod (商业))))))
        :temporal (s28jn / 近年来)
        :quote s28b
        :aspect performance)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29a / 作出-01
    :ARG0 (s29q / 人 :quant (一些) :mod (还有))
    :ARG1 (and
        :op1 (s29x / 尊重-01 :polarity - :ARG1 (s29g / 国歌))
        :op2 (s29y / 亵渎-01 :ARG1 s29g)
        :op3 (s29z / 侮辱-01 :ARG1 s29g))
    :mod (s29mj / 甚至)
    :example (s29t / 篡改-01
        :ARG0 (s29q2 / 人 :quant (一些))
        :ARG1 s29g
        :result (and
            :op1 (s29k1 / 歌 :mod (二奶))
            :op2 (s29k2 / 歌 :mod (炒股))
            :op3 (s29dd / 等)))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30e / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30c / 变动 :quant (几次))
        :temporal (s30h / 历史)
        :aspect performance)
    :op2 (s30u / 统一-01
        :ARG1 (s30v / 版本 :mod (乐谱))
        :polarity -
        :aspect state)
    :op3 (s30x / exist-91
        :polarity -
        :ARG1 (s30f / 方面
            :topic (and
                :op1 (s30sp / 速度)
                :op2 (s30li / 力度)
                :op3 (s30dd2 / 等)))
        :ARG2 (s30bz / 标准
            :ARG1-of (s30tt / 统一-01))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / consecutive
    :op1 (s31b / 提交-01
        :ARG1 (s31dr / 草案
            :topic (law :name (s31ln / name :op1 "国歌法")))
        :ARG2 (s31cv / government-organization
            :name (s31cvn / name :op1 "全国" :op2 "人大" :op3 "常委会")
            :mod (s31cs / 初审))
        :temporal (s31t / date-entity :year 2017 :month 6)
        :aspect performance)
    :op2 (s31c / 看到-01
        :ARG0 (s31p / individual-person :name (s31n / name :op1 "于海"))
        :ARG1 (s31m / 音乐家
            :mod (老)
            :age (多
                :op1 (s31ag / temporal-quantity :quant 70 :unit (s31u / 岁)))
            :ARG0-of (s31f / 发现-01
                :ARG1 (s31nw / 新闻
                    :topic (s31ep / 错误
                        :quant (几十)
                        :unit (处)
                        :poss (s31vs / 版本
                            :mod (曲谱)
                            :mod (国歌))))))
        :temporal (s31dd / 时 :op1 (s31b))
        :aspect performance)
    :op3 (s31d / 表示-01
        :ARG0 s31p
        :ARG1 (s31e / 应该-01
            :polarity -
            :degree intensifier
            :ARG1 (s31xx / 现象 :mod (这些) :mod (都))
            :quote s31d)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32p / person :refer-person 3rd :refer-number singular)
    :mod (s32hu / 还)
    :temporal (s32f / 发表-01
        :ARG0 s32p
        :ARG1 (s32w / 文章)
        :place (s32nw / newspaper :name (s32nwn / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :ARG1 (s32e / exist-91
        :ARG1 (s32ys / 意识
            :poss (s32gy / 国歌)
            :mod (教育))
        :ARG2 (s32q / 问题)
        :mod (s32ye / 也)
        :temporal (s32t / 当时)
        :quote s32b
        :aspect state)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33r / have-reason-91
    :ARG1 (s33m / 必须-01
        :ARG1 (s33i / 立法-01
            :ARG0 (s33p / individual-person :name (s33n / name :op1 "于海"))
            :affectee (s33g / 国歌)
            :purpose (s33pr / 保护-01 :ARG1 s33g)
            :aspect performance)
        :aspect state)
    :ARG2 (s33c / 认为-01
        :ARG0 s33p
        :ARG1 (s33id / identity-91
            :ARG1 s33g
            :ARG2 (s33ao / and
                :op1 (s33v / 声音
                    :ord (ordinal-entity :value 1)
                    :poss (s33gj / 国家))
                :op2 (s33bz / 标志
                    :topic (s33sy / 声音 :poss (s33gjj / 国家)))))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34r / 反映-02
        :instrument (s34lf / 立法-01 :ARG0 s34p)
        :ARG1 (and
            :op1 (s34a / 精神 :mod (民族))
            :op2 (s34b / 情结 :mod (爱国 主义))
            :op3 (s34c / 故事 :mod (中国)))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 通过-01
    :ARG0 (s35c / government-organization
        :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会"))
    :ARG1 (s35l / law
        :name (s35ln / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :manner (s35b / 表决-01
        :ARG0 s35c
        :place (s35m / 会议
            :ord (ordinal-entity :value 3)
            :mod (全体)))
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36w / 写下-01
    :ARG0 (s36p / individual-person :name (s36n / name :op1 "于海"))
    :ARG1 (s36f / 感慨-01
        :ARG1 (and
            :op1 (exist-91 :ARG1 (s36zh / 中 :op1 (s36g / 国歌)) :ARG2 (s36gs / 故事 :mod (中国)))
            :op2 (s36e2 / exist-91 :ARG1 s36zh :ARG2 (s36ms / 精神 :mod (民族)))
            :op3 (s36h / 喝彩-01
                :ARG0 (s36we / person :refer-person 1st :refer-number plural)
                :ARG1 (s36li / 立法-01 :ARG1 s36g)
                :temporal (s36zz / 终于))))
    :temporal (s36hh / 后
        :op1 (s36s / 宣布-01
            :ARG1 (s36t / 通过-01
                :ARG1 (s36l / law :name (s36ln / name :op1 "国歌" :op2 "法")))))
    :mod (s36yy / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37h / 呼吁-02
    :ARG0 (s37p / individual-person :name (s37n / name :op1 "于海"))
    :ARG1 (s37l / 让-02
        :ARG1 (s37cz / 孩子 :quant (更多))
        :ARG2 (s37k / 喜欢-01
            :ARG0 s37cz
            :ARG1 (s37ya / 艺术 :mod (管乐)))
        :mod (s37yao / 要)
        :aspect state)
    :mod (s37ly / 另外)
    :mod (s37zq / 曾)
    :mod (s37yy / 也)
    :place (s37hu / 会)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / consecutive
    :op1 (s38g / 获-01
        :ARG0 (s38p / individual-person :name (s38n / name :op1 "于海"))
        :ARG1 (s38w / award
            :name (s38wn / name :op1 "第四届" :op2 "北京" :op3 "十大" :op4 "杰出" :op5 "青年"))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38e / 评选-01
        :ARG0 (s38mg / magazine :name (s38mgn / name :op1 "音乐" :op2 "周报"))
        :ARG1 s38p
        :ARG2 (s38r / 人物
            :mod (年度)
            :mod (音乐)
            :mod (中国)
            :temporal (s38y / date-entity :year 2009))
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39g / 授予-01
    :ARG0 (s39o / armed-organization
        :name (s39on / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39p / person :refer-person 3rd :refer-number singular)
    :ARG2 (s39a / award
        :name (s39an / name :op1 "德艺双馨" :op2 "的" :op3 "名师" :op4 "名家"))
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / consecutive
    :op1 (s40e / 评价-01
        :ARG0 (s40np / newspaper :name (s40npn / name :op1 "解放军报"))
        :ARG1 (s40p / individual-person :name (s40n / name :op1 "于海"))
        :manner (为题-01
            :ARG1 (s40t / publication
                :name (s40tn / name :op1 "军中" :op2 "第一" :op3 "青年" :op4 "指挥")
                :quant 1
                :unit (篇)))
        :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
        :mod (s40z / 曾)
        :aspect performance)
    :op2 (s40c / 称-02
        :ARG1 (and
            :op1 (s40x / 朴实-01 :ARG1 (s40dz / 动作 :mod (指挥)) :quote s40c)
            :op2 (s40y / 大方-01 :ARG1 s40dz :quote s40c)
            :op3 (s40vv / 闪烁-01 :ARG1 (s40w / 活力 :mod (生命)) :quote s40c))
        :aspect performance)
    :op3 (s40n / 誉为-01
        :ARG0 (s40jk / 界 :mod (乐评))
        :ARG1 s40p
        :ARG2 (s40j / 指挥家
            :mod (军旅)
            :mod (国内)
            :mod (最具))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
        (document-creation-time :overlap s2c)
        (document-creation-time :overlap s3e)
        (document-creation-time :before s9yr)
        (document-creation-time :before s11d)
        (document-creation-time :before s31t)
        (document-creation-time :before s35d)
        (document-creation-time :before s40d)
        (s1e :overlap s1b)
        (s9yr :overlap s9b)
        (s11d :overlap s11c)
        (s31t :overlap s31b)
        (s35d :contained s35a)
        (s38d :overlap s38g)
        (s39d :overlap s39g)
        (s40d :overlap s40e)
        (s1e :after s2r)
        (s2r :after s4d)
        (s4d :after s5x)
        (s5x :after s5y)
        (s5y :after s6b)
        (s6b :after s7c)
        (s7c :after s8b)
        (s8b :after s9b)
        (s9b :after s10l)
        (s10l :after s11c)
        (s11c :after s12x)
        (s12x :after s13c)
        (s13c :after s14k)
        (s14k :after s15a)
        (s15a :after s16e)
        (s16e :after s17l)
        (s17l :after s18a)
        (s18a :after s19b)
        (s19b :after s20b)
        (s20b :after s21b)
        (s21b :after s22a)
        (s22a :after s23b)
        (s23b :after s24b)
        (s24b :after s25c)
        (s25c :after s26b)
        (s26b :after s27y)
        (s27y :after s28b)
        (s28b :after s29a)
        (s29a :after s30e)
        (s30e :after s31b)
        (s31b :after s32b)
        (s32b :after s33c)
        (s33c :after s34h)
        (s34h :after s35a)
        (s35a :after s36w)
        (s36w :after s37h)
        (s37h :after s38g)
        (s38g :after s39g)
        (s39g :after s40e))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s1e)
        (author :full-affirmative s2r)
        (author :full-affirmative s2c)
        (author :full-affirmative s3e)
        (author :full-affirmative s4k)
        (author :full-affirmative s4d)
        (author :full-affirmative s4g)
        (author :full-affirmative s4y)
        (author :full-affirmative s5y)
        (author :full-affirmative s5t)
        (author :full-affirmative s5l)
        (author :full-affirmative s5x)
        (author :full-affirmative s5c)
        (author :full-affirmative s5o)
        (author :full-affirmative s6b)
        (author :full-affirmative s6g)
        (author :full-affirmative s6h)
        (author :full-affirmative s7c)
        (author :full-affirmative s7k)
        (author :full-affirmative s7z)
        (author :full-affirmative s7e)
        (author :full-affirmative s8b)
        (author :full-affirmative s8l)
        (author :full-affirmative s8ms)
        (author :full-affirmative s8t)
        (author :full-affirmative s9b)
        (author :full-affirmative s9c)
        (author :full-affirmative s9ge)
        (author :full-affirmative s10t)
        (author :full-negative s10l)
        (author :full-affirmative s11c)
        (author :full-affirmative s11e)
        (author :full-negative s12x)
        (author :full-affirmative s12c)
        (author :full-affirmative s12nt)
        (author :full-affirmative s12t)
        (author :full-affirmative s13b)
        (author :full-affirmative s13c)
        (author :full-affirmative s14k)
        (author :full-affirmative s14b)
        (author :full-negative s15a)
        (author :full-affirmative s15l)
        (author :full-affirmative s16a)
        (author :full-affirmative s16e)
        (author :full-affirmative s16b)
        (author :full-affirmative s17h)
        (author :full-affirmative s17v)
        (author :full-affirmative s17l)
        (author :full-affirmative s17k)
        (author :full-affirmative s18a)
        (author :full-affirmative s19b)
        (author :full-affirmative s19e)
        (author :full-affirmative s20b)
        (author :full-affirmative s20c)
        (author :full-negative s20e)
        (author :full-affirmative s21b)
        (author :full-affirmative s21c)
        (author :full-affirmative s22a)
        (author :full-affirmative s23b)
        (author :full-affirmative s23c)
        (author :full-affirmative s23d)
        (author :full-affirmative s23f)
        (author :full-affirmative s24b)
        (author :full-affirmative s24c)
        (author :full-affirmative s24d)
        (author :full-affirmative s24e)
        (author :full-affirmative s25c)
        (author :full-affirmative s25d)
        (author :full-affirmative s26b)
        (author :full-affirmative s26e)
        (author :full-affirmative s26f)
        (author :full-affirmative s26r)
        (author :full-affirmative s27y)
        (author :full-affirmative s27t)
        (author :full-affirmative s27l)
        (author :full-affirmative s27x)
        (author :full-affirmative s28b)
        (author :full-affirmative s28i)
        (author :full-affirmative s28c)
        (author :full-affirmative s28xy)
        (author :full-affirmative s28pl)
        (author :full-affirmative s29a)
        (author :full-affirmative s29t)
        (author :full-affirmative s30e)
        (author :full-negative s30u)
        (author :full-negative s30x)
        (author :full-affirmative s31b)
        (author :full-affirmative s31c)
        (author :full-affirmative s31d)
        (author :full-negative s31e)
        (author :full-affirmative s31f)
        (author :full-affirmative s32b)
        (author :full-affirmative s32f)
        (author :full-affirmative s32e)
        (author :full-affirmative s33i)
        (author :full-affirmative s33m)
        (author :full-affirmative s33c)
        (author :full-affirmative s34h)
        (author :full-affirmative s34r)
        (author :full-affirmative s35a)
        (author :full-affirmative s35b)
        (author :full-affirmative s36w)
        (author :full-affirmative s36s)
        (author :full-affirmative s36t)
        (author :full-affirmative s36f)
        (author :full-affirmative s37h)
        (author :full-affirmative s37l)
        (author :full-affirmative s37k)
        (author :full-affirmative s38g)
        (author :full-affirmative s38e)
        (author :full-affirmative s39g)
        (author :full-affirmative s40e)
        (author :full-affirmative s40c)
        (author :full-affirmative s40n))
    :coref ((s1p :same-entity s2p)
        (s1p :same-entity s3p)
        (s1p :same-entity s4p)
        (s1p :same-entity s5p)
        (s1p :same-entity s6p)
        (s1p :same-entity s7p)
        (s1p :same-entity s8p)
        (s1p :same-entity s9p)
        (s1p :same-entity s10p)
        (s1p :same-entity s12p)
        (s1p :same-entity s13p)
        (s1p :same-entity s14p)
        (s1p :same-entity s15p)
        (s1p :same-entity s16p)
        (s1p :same-entity s17p)
        (s1p :same-entity s18p)
        (s1p :same-entity s19p)
        (s1p :same-entity s20p)
        (s1p :same-entity s21p)
        (s1p :same-entity s22p)
        (s1p :same-entity s23p)
        (s1p :same-entity s24p)
        (s1p :same-entity s25p)
        (s1p :same-entity s26p)
        (s1p :same-entity s27p)
        (s1p :same-entity s28p)
        (s1p :same-entity s31p)
        (s1p :same-entity s32p)
        (s1p :same-entity s33p)
        (s1p :same-entity s34p)
        (s1p :same-entity s36p)
        (s1p :same-entity s37p)
        (s1p :same-entity s38p)
        (s1p :same-entity s39p)
        (s1p :same-entity s40p)
        (s1am :same-entity s11o)
        (s2o :same-entity s20w)
        (s5l :same-event s27l)
        (s5g :same-entity s27g))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i1 / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1cn / name :op1 "日照")
                :place (s1pv / province
                    :name (s1pn / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1z / 指挥家
            :mod (s1j / 军旅)
            :place (s1co / country
                :name (s1con / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1g / 指挥
            :mod (s1gl / 一级)
            :mod (s1gn / 国家))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1m / 少将
            :mod (s1l / 陆军))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1ua / and
            :op1 (s1sc / school
                :name (s1scn / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u / university
                :name (s1un / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1ao / armed-organization
            :name (s1aon / name :op1 "解放军" :op2 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2t / 任-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "于海"))
        :ARG1 (s2ra / and
            :op1 (s2e / 演奏员)
            :op2 (s2c / 指挥)
            :op3 (s2q / 队长
                :mod (s2l / 乐队))
            :op4 (s2v / 团长
                :mod (s2f / 副)))
        :duration (s2j / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2x / 任-01
        :ARG0 s2p
        :ARG1 (s2y / 总监
            :mod (s2yy / 音乐)
            :ARG3-of (s2h / have-org-role-91
                :ARG1 s2p
                :ARG2 (s2o / armed-organization
                    :name (s2on / name :op1 "解放军" :op2 "军乐团"))))
        :mod (s2z / 现)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h1 / have-org-role-91
        :ARG1 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3o1 / political-organization
            :name (s3on1 / name :op1 "全国" :op2 "政协"))
        :ARG3 (s3c1 / 委员
            :ord (s3r1 / ordinal-entity :value 11)))
    :op2 (s3h2 / have-org-role-91
        :ARG1 s3p
        :ARG2 s3o1
        :ARG3 (s3c2 / 委员
            :ord (s3r2 / ordinal-entity :value 12)))
    :op3 (s3h3 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o2 / association
            :name (s3on2 / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3c3 / 委员))
    :op4 (s3h4 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o3 / association
            :name (s3on3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3c4 / 主席))
    :op5 (s3h5 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o4 / association
            :name (s3on4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3c5 / 理事))
    :op6 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3k / 政府)
            :mod (s3l / 特殊)
            :ARG1-of (s3f / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3gn / name :op1 "国务院"))))
        :mod (s3m / 同时)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG1 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :cause (s4t / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥-01
            :ARG0 s4p
            :ARG1 (s4y / 演奏-01
                :ARG1 (s4gt / 国歌))
            :place (s4hd / 活动
                :mod (s4cq / 庆典)
                :mod (s4zd / 重大)
                :mod (s4gj / 国家)))
        :frequency (s4f / 多次)
        :mod (s4cz / 曾)
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / 当选-01
        :ARG0 (s5p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5w / 委员
            :ARG3-of (s5h / have-org-role-91
                :ARG1 s5p
                :ARG2 (s5o / political-organization
                    :name (s5on / name :op1 "全国" :op2 "政协"))))
        :temporal (s5ho / 后
            :op1 (s5d / date-entity :year 2008))
        :aspect performance)
    :op2 (s5t / 提出-01
        :ARG0 s5p
        :ARG1 (s5pp / 提案-01
            :ARG0 s5p
            :ARG1 (s5l / 立法-01
                :affectee (s5gg / 国歌)))
        :duration (s5tn / temporal-quantity :quant (十) :unit (年))
        :mod (s5lx / 连续)
        :mod (s5du / 都)
        :place (s5m / 会议
            :mod (s5mq / 全国)
            :mod (s5pz / 政协))
        :aspect performance)
    :op3 (s5r / 成为-01
        :ARG1 s5p
        :ARG2 (s5j / 人
            :mod (s5zy / 主要)
            :ARG0-of (s5k / 建议-01
                :ARG1 s5l))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG1 (s6p / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6cn / name :op1 "日照")
            :place (s6pv / province
                :name (s6pn / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG1 s6p
        :place (s6gc / city
            :name (s6gcn / name :op1 "高密"))
        :aspect activity)
    :op3 (s6h / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7j / 参加-01
        :ARG0 (s7p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7tt / 宣传队
            :mod (s7xx / 学校))
        :temporal (s7g / 年级
            :mod (s7xs / 小学)
            :quant (三))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG1 (s7z / 自学-01
            :ARG0 s7p
            :ARG1 (s7ua / and
                :op1 (s7zd / 竹笛)
                :op2 (s7kq / 口琴)
                :op3 (s7eh / 二胡)
                :op4 (s7mz / 乐器
                    :mod (s7mj / 民族))))
        :aspect performance)
    :op3 (s7u / 演奏-01
        :ARG0 s7p
        :ARG1 (s7ub / and
            :op1 (s7lu / 歌
                :mod (s7yl / 语录))
            :op2 (s7yj / 片段
                :mod (s7ydj / 样板戏)))
        :instrument (s7yq / 乐器 :quant (一些))
        :mod (s7nn / 能)
        :temporal (s7dy / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 为主-01
        :ARG0 (s8c / and
            :op1 (s8x / 学习-01
                :ARG0 (s8p / person :refer-person 3rd :refer-number singular)
                :ARG1 (s8m / 音乐)
                :temporal (s8yn / 幼年)
                :aspect activity)
            :op2 (s8y / 了解-01
                :ARG0 s8p
                :ARG1 s8m
                :aspect state))
        :ARG1 (s8u / 摸索-01
            :ARG0 s8p)
        :mod (s8zy / 主要)
        :aspect state)
    :op2 (s8d / 尽显-01
        :ARG1 (s8t / 天赋
            :mod (s8tm / 音乐)
            :possessor s8p)
        :temporal (s8f / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9t / temporal-quantity :quant 13 :unit (岁)))
        :ARG1 (s9ag / 年龄)
        :temporal (s9dd / 底
            :part-of (s9dy / date-entity :year 1968))
        :aspect performance)
    :op2 (s9c / 报名-01
        :ARG0 s9p
        :ARG1 (s9q / 参加-01
            :ARG0 s9p
            :ARG1 (s9e / 工程兵))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s10ua / and
            :op1 (s10x / 体检-01
                :ARG0 s10p)
            :op2 (s10y / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10r / 录取-01
        :ARG1 s10p
        :polarity -
        :reason (s10rq / 要求-02
            :ARG2 (s10ag / 满-02
                :polarity -
                :ARG0 s10p
                :ARG1 (s10yr / 年龄)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 招生-01
        :ARG0 (s11o / armed-organization
            :name (s11on / name :op1 "解放军" :op2 "军乐团"))
        :goal (s11pv / province
            :name (s11pn / name :op1 "山东"))
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11cn / name :op1 "高密")
            :mod (s11w / 整个))
        :ARG2 (s11n / 名额
            :quant 8
            :unit (s11u / 个))
        :mod (s11z / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12i / 入选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "于海"))
        :polarity -
        :cause (s12ca / have-cause-91
            :ARG1 (s12ex / exist-91
                :ARG1 (s12lg / 肺部)
                :ARG2 (s12cal / 钙化点))
            :ARG2 (s12co / 咳嗽-01
                :ARG0 s12p))
        :aspect performance)
    :ARG2 (s12j / 接到-01
        :ARG0 s12p
        :ARG1 (s12tg / 通知-01
            :ARG2 s12p
            :ARG1 (s12r / 让-02
                :ARG1 s12p
                :ARG2 (s12tj / 体检-01
                    :ARG0 s12p
                    :mod (s12zc / 再次))
                :aspect state))
        :temporal (s12h / 后
            :op1 (s12ds / temporal-quantity :quant (数) :unit (天)))
        :reason (s12e / 空缺-01
            :ARG1 (s12mm / 名额
                :quant (一)
                :unit (个))
            :place (s12lx / county
                :name (s12lxn / name :op1 "临县")))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 通过-03
        :ARG0 (s13p / person
            :refer-person 3rd
            :refer-number singular
            :mod (s13m / 满-02
                :polarity -
                :ARG1 (s13g / temporal-quantity :quant 15 :unit (岁))))
        :ARG1 (s13t / 体检-01
            :ARG0 s13p)
        :temporal (s13dy / 当时)
        :mod (s13sl / 顺利)
        :aspect performance)
    :op2 (s13c / 考入-01
        :ARG0 s13p
        :ARG1 (s13ao / armed-organization
            :name (s13aon / name :op1 "解放军" :op2 "军乐团"))
        :reason (s13r / 凭借-01
            :ARG1 (s13ua / and
                :op1 (s13e / 努力
                    :possessor s13p)
                :op2 (s13tf / 天赋
                    :possessor s13p)))
        :mod (s13cg / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 开始-01
    :ARG1 (s14l / 学习-01
        :ARG0 (s14p / individual-person
            :name (s14n / name :op1 "于海"))
        :ARG1 (s14m / 音乐)
        :mod (s14z / 正式)
        :aspect activity)
    :temporal (s14b / 之后
        :op1 (s14k / 考入-01
            :ARG0 s14p
            :ARG1 (s14ao / armed-organization
                :name (s14aon / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :mod (s14c / 才)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15t / 接触-01
    :ARG0 (s15p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s15i / 乐器
        :mod (s15x / 西洋))
    :polarity -
    :mod (s15w / 完全)
    :temporal (s15b / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15h / 家乡)))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16d / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16b / 吹奏-01
        :ARG0 (s16p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s16c / 单簧管))
    :ARG2 s16p
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16k / armed-organization
                :name (s16kn / name :op1 "军乐团")))))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17e / exist-91
        :ARG1 (s17x / 学员
            :possessor (s17arm / armed-organization
                :name (s17an / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :mod (s17zy / 专业)
            :duration (s17q / temporal-quantity
                :quant (一)
                :unit (小时)
                :mod (s17bd / 不到)))
        :temporal (s17d / 每天)
        :reason (s17h / 处于-01
            :ARG1 (s17era / 时期
                :mod (s17dg / 大革命)
                :mod (s17wh / 文化))
            :temporal (s17dy2 / 当年))
        :aspect state)
    :ARG2 (s17bx / and
        :op1 (s17ut / 利用-01
            :ARG0 (s17pp / person :refer-person 3rd :refer-number singular)
            :ARG1 (s17ti / 时间
                :mod (s17xx / 休息-01
                    :ARG0 (s17rb / 人
                        :mod (s17bl / 别))))
            :aspect performance)
        :op2 (s17lt / 练习-01
            :ARG0 s17pp
            :ARG1 (s17dz / 单簧管)
            :manner (s17tx / 偷偷)
            :aspect performance)
        :op3 (s17xl / 学习-01
            :ARG0 s17pp
            :ARG1 (s17ua / and
                :op1 (s17sc / 视唱)
                :op2 (s17lx2 / 练耳)
                :op3 (s17lt2 / 理论
                    :mod (s17ym / 音乐)))
            :aspect activity)))

# ::snt 18
# sentence level graph:
(s18m / 掌握-01
    :ARG0 (s18p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :possessor (s18yy / 乐器
            :mod (s18xy / 西洋)))
    :reason (s18k / 凭借-01
        :ARG1 (s18ua / and
            :op1 (s18qy / 勤奋)
            :op2 (s18wx / 悟性)))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19v / 脱颖而出-01
        :ARG1 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :temporal (s19c / 中
            :op1 (s19k / 考核-01
                :temporal (s19z / 之后)))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19jj / 阶段
            :mod (s19xx / 学习-01
                :ARG1 (s19yj / 院校
                    :mod (s19ua / and
                        :op1 (s19zz / 正规)
                        :op2 (s19zy / 紧张)))))
        :temporal (s19h / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20t / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20ua / and
            :op1 (s20e / 演奏员)
            :op2 (s20c / 指挥)
            :op3 (s20q2 / 队长
                :mod (s20l / 乐队))
            :op4 (s20v / 团长
                :mod (s20f / 副)))
        :duration (s20j / 间
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :mod (s20x / 先后)
        :aspect state)
    :op2 (s20c2 / 出任-01
        :ARG0 s20p
        :ARG1 (s20z / 团长
            :ARG3-of (s20h / have-org-role-91
                :ARG1 s20p
                :ARG2 (s20o / armed-organization
                    :name (s20on / name :op1 "解放军" :op2 "军乐团"))))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20q / 担任-01
        :ARG0 s20p
        :ARG1 s20z
        :polarity -
        :temporal (s20to / 至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21z / 自办-01
        :ARG0 (s21p / individual-person
            :name (s21n / name :op1 "于海"))
        :ARG1 (s21as / association
            :name (s21asn / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21p
        :ARG2 (s21j / 主席
            :ord (s21o / ordinal-entity :value 1)
            :ARG3-of (s21h / have-org-role-91
                :ARG1 s21p
                :ARG2 s21as))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 举办-01
    :ARG0 (s22p / individual-person
        :name (s22n / name :op1 "于海"))
    :ARG1 (s22s / show
        :name (s22sn / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23p / 放到-01
        :ARG0 (s23q / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力
            :quant (更多))
        :ARG2 (s23ua / and
            :op1 (s23ts / 推广-01
                :ARG1 (s23ub / 管乐))
            :op2 (s23pu / 普及-01
                :ARG1 (s23ub2 / 管乐)))
        :mod (s23w / 将)
        :temporal (s23d / 后
            :op1 (s23dd / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23h / 举办-01
        :ARG0 s23q
        :ARG1 (s23lz / 讲座
            :mod (s23mu / 音乐)
            :mod (s23pb / 普及))
        :place (s23g / 高校
            :quant (各大))
        :mod (s23xz / 先后)
        :aspect performance)
    :op3 (s23k / 演出-01
        :ARG0 s23q
        :place (s23bl / and
            :op1 (s23bu / 部队)
            :op2 (s23xt / 学校)
            :op3 (s23jg / 机关)
            :op4 (s23cy / 厂矿))
        :mod (s23jj / 经常)
        :mod (s23hh / 还)
        :aspect performance)
    :op4 (s23hw / 欢迎-01
        :ARG1 s23q
        :mod (s23rl / 热烈)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24h1 / have-org-role-91
        :ARG1 (s24p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s24o / organization
            :name (s24on / name :op1 "解放军" :op2 "艺术" :op3 "系列"))
        :ARG3 (s24r / 执委))
    :op2 (s24h2 / have-org-role-91
        :ARG1 s24p
        :ARG2 s24o
        :ARG3 (s24vd / 主任
            :mod (s24fu / 副)))
    :op3 (s24h3 / 担任-01
        :ARG0 s24p
        :ARG1 (s24jj / 评委
            :ARG3-of (s24hj / have-org-role-91
                :ARG1 s24p
                :ARG2 (s24bs / 比赛
                    :mod (s24qg / 全国性)
                    :mod (s24yy / 音乐)
                    :quant (s24xu / 许多))))
        :aspect state)
    :op4 (s24h4 / 担任-01
        :ARG0 s24p
        :ARG1 (s24pp / 评委
            :ARG3-of (s24hp / have-org-role-91
                :ARG1 s24p
                :ARG2 (s24gp / 大赛
                    :mod (s24gj / 国际)
                    :mod (s24gm / 管乐))))
        :frequency (s24dc / 多次)
        :goal (s24gw / country
            :name (s24gwn / name :op1 "国外"))
        :aspect performance)
    :op5 (s24h5 / 聘-01
        :ARG0 (s24ed / government-organization
            :name (s24edn / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24cm / 常委
            :ARG3-of (s24hc / have-org-role-91
                :ARG1 s24p
                :ARG2 (s24cw / government-organization
                    :name (s24cwn / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24d / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i / identity-91
        :ARG1 (s25p / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25j / 教授
            :mod (s25jz / 兼职)
            :place (s25pl / and
                :op1 (s25u1 / university
                    :name (s25u1n / name :op1 "北京" :op2 "大学"))
                :op2 (s25u2 / university
                    :name (s25u2n / name :op1 "中国" :op2 "人民" :op3 "大学"))
                :op3 (s25u3 / school
                    :name (s25u3n / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                :op4 (s25u4 / 大学
                    :quant (十余)
                    :unit (所))))
        :aspect state)
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (s25ua / and
            :op1 (s25f1 / festival
                :name (s25f1n / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
            :op2 (s25f2 / festival
                :name (s25f2n / name :op1 "上海" :op2 "管乐" :op3 "节"))
            :op3 (s25f3 / festival
                :name (s25f3n / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
            :op4 (s25hd / 活动
                :mod (s25dx / 大型)))
        :aspect performance)
    :op3 (s25d / 担任-01
        :ARG0 s25p
        :ARG1 (s25zj / 总监
            :mod (s25ys / 艺术))
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26c / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ord (s26o / ordinal-entity :value 11)
            :ARG3-of (s26h / have-org-role-91
                :ARG1 s26p
                :ARG2 (s26org / political-organization
                    :name (s26on / name :op1 "全国" :op2 "政协"))))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26p
        :ARG1 (s26g / 政界)
        :temporal (s26x / 从此)
        :aspect performance)
    :op3 (s26k / 参政-01
        :ARG0 s26p
        :aspect activity)
    :op4 (s26l / 连任-01
        :ARG0 s26p
        :temporal (s26d2 / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27c / 当选-01
        :ARG0 (s27p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s27w / 委员
            :ARG3-of (s27h / have-org-role-91
                :ARG1 s27p
                :ARG2 (s27org / political-organization
                    :name (s27on / name :op1 "全国" :op2 "政协"))))
        :temporal (s27hh / 后
            :op1 (s27d / date-entity :year 2008))
        :aspect performance)
    :op2 (s27t / 提出-01
        :ARG0 s27p
        :ARG1 (s27pp / 提案-01
            :ARG0 s27p
            :ARG1 (s27l / 立法-01
                :affectee (s27g / 国歌)))
        :duration (s27dd / temporal-quantity :quant (十) :unit (年))
        :mod (s27z / 连续)
        :mod (s27du / 都)
        :place (s27m / 会议
            :mod (s27mq / 全国)
            :mod (s27mp / 政协))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / 表示-01
    :ARG0 (s28p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s28e / 出现-01
        :ARG1 (s28x / 乱象
            :quant (一些)
            :topic (s28u / 使用-01
                :ARG1 (s28g / 国歌))
            :example (s28ex / and
                :op1 (s28c / 改变-01
                    :ARG1 (s28sp / 速度
                        :possessor (s28gq / 国歌))
                    :quote s28a)
                :op2 (s28d / 嬉笑-01
                    :temporal (s28cy / 演唱-01
                        :ARG1 (s28gy / 国歌)
                        :quote s28a)
                    :quote s28a)
                :op3 (s28n / 打闹-01
                    :quote s28a)
                :op4 (s28bl / 播放-01
                    :ARG1 (s28gz / 国歌)
                    :place (s28mg / and
                        :op1 (s28hs / 婚丧)
                        :op2 (s28sy / 活动
                            :mod (s28ss / 商业)))
                    :quote s28a)))
        :temporal (s28t / 近年来)
        :quote s28a
        :aspect performance)
    :place (s28m / 会议)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29w / 作出-01
    :ARG0 (s29p / 人
        :quant (一些)
        :mod (s29h / 还))
    :ARG1 (s29b / 行为
        :mod (and-s29a / and
            :op1 (s29x / 不尊重-01
                :ARG1 (s29g / 国歌))
            :op2 (s29y / 亵渎-01
                :ARG1 s29g)
            :op3 (s29z / 侮辱-01
                :ARG1 s29g)))
    :example (s29e / 篡改-01
        :ARG0 (s29q / 人
            :quant (一些))
        :ARG1 (s29gg / 国歌)
        :end-state (s29ua / and
            :op1 (s29s / 歌
                :mod (s29tt / 二奶))
            :op2 (s29t / 歌
                :mod (s29tc / 炒股))
            :op3 (s29u / 等)))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30e / 经历-01
        :ARG0 (s30n / 国歌)
        :ARG1 (s30c / 变动
            :quant (几次))
        :temporal (s30h / 上
            :op1 (s30hi / 历史))
        :aspect performance)
    :op2 (s30u / 统一-01
        :ARG1 (s30v / 版本
            :mod (s30lp / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30x / exist-91
        :ARG1 (s30m / 方面
            :mod (s30ua / and
                :op1 (s30sp / 速度
                    :mod (s30cs / 唱奏))
                :op2 (s30lu / 力度
                    :mod (s30cs2 / 唱奏))))
        :ARG2 (s30s / 标准
            :mod (s30tn / 统一))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31k / 看到-01
        :ARG0 (s31p / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31nw / 新闻
            :topic (s31ew / 错误
                :quant (几十)
                :unit (处)
                :ARG1-of (s31v / 版本
                    :mod (s31cp / 曲谱)
                    :mod (s31gg / 国歌)))
            :ARG1-of (s31bd / 报道-01
                :ARG0 (s31me / 媒体)
                :ARG1 (s31yy / 引用-01
                    :ARG0 s31me
                    :ARG1 s31v)))
        :temporal (s31tj / 提交-01
            :ARG1 (s31cc / 草案
                :mod (s31fa / 国歌法))
            :ARG2 (s31cs / 初审
                :mod (s31qw / 常委会)))
        :aspect performance)
    :op2 (s31y2 / 表示-01
        :ARG0 s31p
        :ARG1 (s31x / 应该-00
            :polarity -
            :ARG1 (s31z / 现象
                :mod (s31zz / 这些)
                :mod (s31ta / 太)))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / 表示-01
    :ARG0 (s32p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s32e / exist-91
        :ARG1 (s32i / 意识
            :mod (s32jy / 教育)
            :possessor (s32g / 国歌))
        :ARG2 (s32q / 问题)
        :temporal (s32dy / 当时)
        :mod (s32ya / 也)
        :quote s32a
        :aspect state)
    :temporal (s32t / 发表-01
        :ARG0 s32p
        :ARG1 (s32w / 文章)
        :place (s32n / newspaper
            :name (s32nn / name :op1 "中国" :op2 "艺术" :op3 "报")))
    :mod (s32hh / 还)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / consecutive
    :op1 (s33c / 认为-01
        :ARG0 (s33p / individual-person
            :name (s33n / name :op1 "于海"))
        :ARG1 (s33id / identity-91
            :ARG1 (s33g / 国歌)
            :ARG2 (s33ua / and
                :op1 (s33sv / 声音
                    :ord (s33r / ordinal-entity :value 1)
                    :possessor (s33cc / 国家))
                :op2 (s33bz / 标志
                    :possessor (s33sb / 声音
                        :possessor (s33ck / 国家)))))
        :reason (s33t / thing :refer-number singular :refer-person 3rd)
        :aspect state)
    :op2 (s33m / 必须-01
        :ARG1 (s33l / 立法-01
            :ARG0 s33p
            :purpose (s33bo / 保护-01
                :ARG0 (s33fa / 法律)
                :ARG1 s33g
                :mod (s33li / 理应)))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34a / 希望-01
    :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34r / 反映-01
        :ARG0 (s34y / 渗透-01
            :place (s34zz / 中
                :op1 (s34gg / 国歌)))
        :ARG1 (s34ua / and
            :op1 (s34g / 精神
                :mod (s34mz / 民族))
            :op2 (s34h / 情结
                :mod (s34k / 主义
                    :mod (s34ai / 爱国)))
            :op3 (s34o / 故事
                :mod (s34cn / 中国)))
        :manner (s34m / 通过-04
            :ARG1 (s34l / 立法-01
                :ARG0 s34p))
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35a / 通过-01
    :ARG0 (s35m / 会议
        :ord (s35r / ordinal-entity :value 3)
        :mod (s35q / 全体)
        :mod (s35g / government-organization
            :name (s35gn / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")))
    :ARG1 (s35l / law
        :name (s35ln / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :manner (s35b / 表决-01
        :aspect performance)
    :temporal (s35t / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / 写下-01
    :ARG0 (s36p / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36f / 感慨
        :ARG1-of (s36ua / and
            :op1 (s36e1 / exist-91
                :ARG1 (s36zh / 中
                    :op1 (s36gu / 国歌))
                :ARG2 (s36g1 / 故事
                    :mod (s36cn / 中国))
                :quote s36a)
            :op2 (s36e2 / exist-91
                :ARG1 (s36zh2 / 中
                    :op1 (s36gu2 / 国歌))
                :ARG2 (s36g2 / 精神
                    :mod (s36mz / 民族))
                :quote s36a)
            :op3 (s36h / 喝彩-01
                :ARG0 (s36we / person :refer-person 1st :refer-number plural)
                :ARG1 (s36l1 / 立法-01
                    :affectee (s36gu3 / 国歌
                        :possessor s36we))
                :quote s36a)))
    :temporal (s36h2 / 后
        :op1 (s36y / 宣布-01
            :ARG1 (s36tt / 通过-01
                :ARG1 (s36lw / law))))
    :mod (s36ya / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 呼吁-02
    :ARG0 (s37p / individual-person
        :name (s37n / name :op1 "于海"))
    :ARG1 (s37l / 让-02
        :ARG1 (s37k / 孩子
            :quant (更多))
        :ARG2 (s37h / 喜欢-01
            :ARG0 s37k
            :ARG1 (s37y / 艺术
                :mod (s37gy / 管乐)))
        :mod (s37m / 要)
        :aspect state)
    :place (s37mn / 会议)
    :mod (s37zz / 另外)
    :mod (s37ca / 曾)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38e / 评选-01
        :ARG1 (s38aw / award
            :name (s38awn / name :op1 "第四届" :op2 "北京" :op3 "十大" :op4 "杰出" :op5 "青年"))
        :ARG2 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38f / 评选-01
        :ARG0 (s38mg / magazine
            :name (s38mgn / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38ppl / 人物
            :mod (s38nd / 年度)
            :mod (s38mu / 音乐)
            :mod (s38cn / 中国))
        :ARG2 s38p
        :temporal (s38d2 / date-entity :year 2009)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39g / 授予-01
    :ARG0 (s39o / armed-organization
        :name (s39on / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39aw / award
        :name (s39awn / name :op1 "德艺双馨" :op2 "的" :op3 "名师" :op4 "名家"))
    :ARG2 (s39p / individual-person
        :name (s39n / name :op1 "于海"))
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40c / 出版-01
        :ARG1 (s40np / newspaper
            :name (s40npn / name :op1 "解放军报"))
        :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
        :aspect performance)
    :op2 (s40e / 评价-01
        :ARG0 s40np
        :ARG1 (s40p / individual-person
            :name (s40n / name :op1 "于海"))
        :manner (s40t / 为题-01
            :ARG1 (s40pub / publication
                :name (s40pn / name :op1 "军中" :op2 "第一" :op3 "青年" :op4 "指挥")))
        :mod (s40z / 曾)
        :aspect performance)
    :op3 (s40s / 称-02
        :ARG0 s40np
        :ARG1 (s40ua / and
            :op1 (s40q / 朴实-01
                :ARG1 (s40dz / 动作
                    :mod (s40zh / 指挥))
                :quote s40s)
            :op2 (s40r / 严谨-01
                :mod (s40sd / 适度)
                :quote s40s)
            :op3 (s40v / 闪烁-01
                :ARG1 (s40hl / and
                    :op1 (s40hh / 活力
                        :mod (s40sm / 生命))
                    :op2 (s40gg / 光彩
                        :mod (s40sm2 / 生命)))
                :quote s40s)))
    :op4 (s40b / 誉为-01
        :ARG0 (s40yy / 乐评界)
        :ARG1 s40p
        :ARG2 (s40hz / 指挥家
            :mod (s40jm / 军旅)
            :mod (s40zu / 最)
            :mod (s40rq / 人气))
        :place (s40gn / 国内)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
        (document-creation-time :before s6b)
        (document-creation-time :before s31k)
        (present-reference :overlap s1i2)
        (s1k :after s2t)
        (s2t :after s3e)
        (s3e :after s4k)
        (s4k :after s5t)
        (s5t :after s6b)
        (s6b :after s7j)
        (s7j :after s8d)
        (s8d :after s9b)
        (s9b :after s10r)
        (s10r :after s11b)
        (s11b :after s12i)
        (s12i :after s13b)
        (s13b :after s14l)
        (s14l :after s15t)
        (s15t :after s16d)
        (s16d :after s17e)
        (s17e :after s18m)
        (s18m :after s19v)
        (s19v :after s20t)
        (s20t :after s21t)
        (s21t :after s22b)
        (s22b :after s23p)
        (s23p :after s24h5)
        (s24h5 :after s25c)
        (s25c :after s26c)
        (s26c :after s27t)
        (s27t :after s28a)
        (s28a :after s29w)
        (s29w :after s30e)
        (s30e :after s31k)
        (s31k :after s32a)
        (s32a :after s33c)
        (s33c :after s34a)
        (s34a :after s35a)
        (s35a :after s36a)
        (s36a :after s37a)
        (s37a :after s38e)
        (s38e :after s39g)
        (s39g :after s40c)
        (s6d :overlap s6b)
        (s9dy :overlap s9b)
        (s11d :overlap s11b)
        (s26d :overlap s26c)
        (s35t :contained s35a)
        (s40d :contained s40c))
    :modal ((root :modal author)
        (author :full-affirmative s1k)
        (author :full-affirmative s2t)
        (author :full-affirmative s3e)
        (author :full-affirmative s4k)
        (author :full-affirmative s5t)
        (author :full-affirmative s6b)
        (author :full-affirmative s7j)
        (author :full-affirmative s8d)
        (author :full-affirmative s9b)
        (author :full-affirmative s10t)
        (author :full-negative s10r)
        (author :full-affirmative s11b)
        (author :full-affirmative s12j)
        (author :full-negative s12i)
        (author :full-affirmative s13b)
        (author :full-affirmative s14l)
        (author :full-negative s15t)
        (author :full-affirmative s16d)
        (author :full-affirmative s17e)
        (author :full-affirmative s18m)
        (author :full-affirmative s19v)
        (author :full-affirmative s20t)
        (author :full-negative s20q)
        (author :full-affirmative s21t)
        (author :full-affirmative s22b)
        (author :full-affirmative s23p)
        (author :full-affirmative s24h5)
        (author :full-affirmative s25c)
        (author :full-affirmative s26c)
        (author :full-affirmative s27t)
        (author :full-affirmative s28a)
        (author :full-affirmative s29w)
        (author :full-affirmative s30e)
        (author :full-affirmative s31k)
        (author :full-negative s31x)
        (author :full-affirmative s32a)
        (author :full-affirmative s33c)
        (author :full-affirmative s34a)
        (author :full-affirmative s35a)
        (author :full-affirmative s36a)
        (author :full-affirmative s37a)
        (author :full-affirmative s38e)
        (author :full-affirmative s39g)
        (author :full-affirmative s40c))
    :coref ((s1p :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s4p)
        (s4p :same-entity s5p)
        (s5p :same-entity s6p)
        (s6p :same-entity s7p)
        (s7p :same-entity s8p)
        (s8p :same-entity s9p)
        (s9p :same-entity s10p)
        (s10p :same-entity s12p)
        (s12p :same-entity s13p)
        (s13p :same-entity s14p)
        (s14p :same-entity s15p)
        (s15p :same-entity s16p)
        (s16p :same-entity s17pp)
        (s17pp :same-entity s18p)
        (s18p :same-entity s19p)
        (s19p :same-entity s20p)
        (s20p :same-entity s21p)
        (s21p :same-entity s22p)
        (s22p :same-entity s23q)
        (s23q :same-entity s24p)
        (s24p :same-entity s25p)
        (s25p :same-entity s26p)
        (s26p :same-entity s27p)
        (s27p :same-entity s28p)
        (s28p :same-entity s31p)
        (s31p :same-entity s32p)
        (s32p :same-entity s33p)
        (s33p :same-entity s34p)
        (s34p :same-entity s36p)
        (s36p :same-entity s37p)
        (s37p :same-entity s38p)
        (s38p :same-entity s39p)
        (s39p :same-entity s40p))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i5 / identity-91
        :ARG1 (s1i3 / individual-person
            :name (s1n4 / name
                :op1 "于海"))
        :ARG2 (s1x11 / 人
            :place (s1c2 / city
                :name (s1n3 / name
                    :op1 "日照")
                :place (s1p / province
                    :name (s1n2 / name
                        :op1 "山东"))))
        :aspect state)
    :op2 (s1i6 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x10 / 指挥家
            :ARG3-of (s1h3 / have-org-role-91
                :ARG2 (s1x12 / 军旅
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "中华"
                            :op2 "人民"
                            :op3 "共和国")))))
        :aspect state)
    :op3 (s1i7 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x6 / 指挥
            :mod (s1x7 / 国家)
            :mod (s1x8 / 一级))
        :aspect state)
    :op4 (s1i8 / implicit-predicate
        :ARG1 s1i3
        :ARG1 (s1x2 / 军衔
            :ARG1-of (s1i4 / identity-91
                :ARG2 (s1x3 / 少将
                    :mod (s1x4 / 陆军))))
        :aspect state)
    :op5 (s1x / 毕业-01
        :ARG0 s1i3
        :ARG1 (s1a2 / and
            :op1 (s1u / university
                :name (s1n5 / name
                    :op1 "中央"
                    :op2 "音乐"
                    :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name
                    :op1 "北京"
                    :op2 "大学")))
        :aspect performance)
    :op6 (s1x5 / 考入-01
        :ARG0 s1i3
        :ARG1 (s1o / organization
            :name (s1n7 / name
                :op1 "中国"
                :op2 "人民"
                :op3 "解放军"
                :op4 "军乐团"))
        :temporal (s1d2 / date-entity
            :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 任-01
        :ARG0 (s2i2 / implicit-argument)
        :ARG1 (s2c / consecutive
            :op1 (s2x2 / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2a3 / armed-organization
                        :name (s2n2 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s2x3 / 指挥
                :ARG3-of s2h)
            :op3 (s2x4 / 队长
                :mod (s2x8 / 乐队)
                :ARG3-of s2h)
            :op4 (s2x5 / 团长
                :mod (s2x9 / 副)
                :ARG3-of s2h)
            :op5 (s2x6 / 团长
                :ARG3-of s2h))
        :aspect state
        :duration (s2x14 / 间
            :op1 (s2d2 / date-entity
                :year 1990)
            :op2 (s2d3 / date-entity
                :month 7
                :year 2011)))
    :op2 (s2x10 / 现任-01
        :ARG0 s2i2
        :ARG1 (s2x11 / 总监
            :mod (s2x12 / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2a3))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3i3 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG2 (s3a3 / and
            :op1 (s3x10 / 委员
                :ARG3-of (s3h5 / have-org-role-91
                    :ARG2 (s3p3 / political-organization
                        :name (s3n6 / name
                            :op1 "全国"
                            :op2 "政协")
                        :ord (s3a4 / and
                            :op1 (s3o5 / ordinal-entity
                                :unit (s3x11 / 届)
                                :value 11)
                            :op2 (s3o6 / ordinal-entity
                                :unit (s3x12 / 届)
                                :value 12)))))
            :op2 (s3x8 / 委员
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG2 (s3o3 / organization
                        :name (s3n4 / name
                            :op1 "全国"
                            :op2 "文联"))))
            :op3 (s3x7 / 主席
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG2 (s3o2 / organization
                        :name (s3n3 / name
                            :op1 "中国"
                            :op2 "音协"
                            :op3 "管乐"
                            :op4 "学会"))))
            :op4 (s3x6 / 理事
                :ARG3-of (s3h / have-org-role-91
                    :ARG2 (s3o / organization
                        :name (s3n2 / name
                            :op1 "中国"
                            :op2 "音乐家"
                            :op3 "协会")))))
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3i3
        :ARG1 (s3x2 / 津贴
            :ARG1-of (s3x3 / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n / name
                        :op1 "国务院"))
                :aspect performance)
            :mod (s3x4 / 政府)
            :mod (s3x5 / 特殊))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4x9 / 知名-01
        :ARG0 (s4i3 / individual-person
            :name (s4n / name
                :op1 "于海"))
        :aspect state)
    :ARG2 (s4x / 担任-01
        :ARG0 s4i3
        :ARG1 (s4x2 / 指挥
            :mod (s4x3 / 演奏-01
                :ARG1 (s4x4 / 国歌)
                :aspect performance)
            :place (s4x5 / 活动
                :topic (s4x6 / 庆典
                    :mod (s4x7 / 重大)
                    :mod (s4x8 / 国家))))
        :frequency (s4x10 / 多次)
        :mod (s4x11 / 曾)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5x6 / 提出-01
        :ARG0 (s5i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s5x8 / 提案-01
            :ARG0 s5i2
            :ARG1 (s5x9 / 立法-01
                :affectee (s5x10 / 国歌)
                :aspect process)
            :aspect performance)
        :place (s5x7 / 会议
            :mod (s5g2 / government-organization
                :name (s5n2 / name
                    :op1 "全国"
                    :op2 "政协")))
        :temporal (s5x / 后
            :op1 (s5x2 / 当选-01
                :ARG0 s5i2
                :ARG1 (s5x3 / 委员
                    :ARG3-of (s5h / have-org-role-91
                        :ARG2 (s5g / government-organization
                            :name (s5n / name
                                :op1 "全国"
                                :op2 "政协"))))
                :temporal (s5d / date-entity
                    :year 2008)
                :aspect performance))
        :duration (s5t / temporal-quantity
            :quant 10
            :unit (s5x4 / 年))
        :frequency (s5x5 / 连续)
        :aspect habitual)
    :op2 (s5x11 / 成为-01
        :ARG0 s5i2
        :ARG1 (s5x12 / 人
            :ARG0-of (s5x13 / 建议-01
                :ARG1 (s5x15 / 立法-01
                    :affectee (s5x16 / 国歌)
                    :aspect process)
                :aspect performance)
            :mod (s5x14 / 主要))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 出生-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "于海"))
        :temporal (s6d / date-entity
            :year 1955
            :month 3)
        :place (s6c / city
            :name (s6n2 / name
                :op1 "日照")
            :place (s6p / province
                :name (s6n3 / name
                    :op1 "山东")))
        :aspect performance)
    :op2 (s6x2 / 成长-01
        :ARG0 s6x
        :place (s6c2 / city
            :name (s6n4 / name
                :op1 "高密"))
        :aspect performance)
    :op3 (s6x3 / 喜欢-01
        :ARG0 s6i2
        :ARG1 (s6x4 / 文艺)
        :temporal (s6x5 / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 参加-01
        :ARG0 (s7i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s7x25 / 宣传队
            :possessor (s7x26 / 学校))
        :temporal (s7b / between
            :op1 (s7x22 / 年级
                :ord (s7o / ordinal-entity
                    :value 3)
                :temporal (s7x24 / 小学))
            :op2 (s7x23 / 年级
                :value 4
                :temporal s7x24))
        :aspect endeavor)
    :op2 (s7x5 / 开始-01
        :ARG0 s7i2
        :ARG1 (s7x6 / 自学-01
            :ARG0 s7i2
            :ARG1 (s7x7 / 乐器
                :mod (s7x8 / 民族)
                :example (s7a2 / and
                    :op1 (s7x9 / 竹笛)
                    :op2 (s7x10 / 口琴)
                    :op3 (s7x11 / 二胡)
                    :op4 (s7x12 / 等)))
            :aspect endeavor)
        :aspect performance)
    :op3 (s7x13 / 演奏-01
        :ARG0 s7i2
        :ARG1 (s7a3 / and
            :op1 (s7x14 / 歌
                :topic (s7x18 / 语录))
            :op2 (s7x15 / 片段
                :part (s7x16 / 戏
                    :topic (s7x17 / 样板))))
        :instrument (s7x19 / 乐器
            :quant (s7x20 / 一些))
        :temporal (s7x21 / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x10 / 为主-01
        :ARG0 (s8a / and
            :op1 (s8x5 / 学习-01
                :ARG0 (s8i2 / individual-person
                    :mod (s8x7 / 幼年)
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8x6 / 音乐)
                :aspect performance)
            :op2 (s8x4 / 了解-02
                :ARG0 s8i2
                :ARG1 (s8s / s8x7)
                :aspect performance))
        :ARG1 (s8x8 / 摸索-02
            :ARG0 s8i2
            :aspect performance)
        :aspect state)
    :op2 (s8x / 尽显-00
        :ARG0 (s8x2 / 天赋
            :mod (s8x3 / 音乐)
            :possessor s8i2)
        :temporal (s8x9 / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9i2 / individual-person
            :name (s9n / name
                :op1 "于海")
            :age (s9t / temporal-quantity
                :quant 13
                :unit (s9x6 / 岁)))
        :ARG1 (s9x7 / 年龄)
        :temporal (s9x8 / 底
            :part-of (s9d / date-entity
                :year 1968))
        :aspect performance)
    :op2 (s9x2 / 报名-01
        :ARG0 (s9s / s9i2)
        :aspect performance
        :purpose (s9x3 / 参加-01
            :ARG0 s9i2
            :ARG1 (s9x4 / 兵
                :topic (s9x5 / 工程))
            :aspect performance)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10x / 通过-03
        :ARG0 (s10i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s10a / and
            :op1 (s10x2 / 体检)
            :op2 (s10x3 / 政审))
        :mod (s10x4 / 全部)
        :aspect performance)
    :ARG2 (s10x5 / 录取-01
        :ARG1 s10i2
        :reason (s10x6 / 满-02
            :ARG0 (s10x8 / 年龄)
            :ARG1 (s10x7 / 要求)
            :aspect state
            :polarity -)
        :aspect performance
        :polarity -))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 到-01
        :ARG0 (s11a2 / armed-organization
            :name (s11n4 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n / name
                :op1 "山东"))
        :aspect performance
        :temporal (s11d / date-entity
            :month 10
            :year 1969)
        :purpose (s11x2 / 招生-01
            :ARG0 s11a2
            :aspect performance))
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n2 / name
                :op1 "高密")
            :mod (s11x5 / 整个))
        :ARG2 (s11x6 / 名额
            :quant 8
            :unit (s11x7 / 个))
        :mod (s11x8 / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-01
    :ARG1 (s12h3 / have-reason-91
        :ARG1 (s12x6 / 接到-01
            :ARG0 (s12i3 / individual-person
                :name (s12n2 / name
                    :op1 "于海"))
            :ARG1 (s12x9 / 通知
                :ARG0-of (s12x10 / 让-02
                    :ARG1 s12i3
                    :ARG2 (s12x11 / 体检-01
                        :ARG1 s12i3
                        :frequency (s12x12 / 再次)
                        :aspect performance)))
            :temporal (s12x13 / 后
                :op1 (s12t / temporal-quantity
                    :quant (s12x14 / 数)
                    :unit (s12x15 / 天)))
            :aspect performance)
        :ARG2 (s12x5 / 空缺-01
            :place (s12x7 / 县
                :mod (s12x8 / 临))
            :aspect state))
    :ARG2 (s12h / have-reason-91
        :ARG1 (s12x / 入选-01
            :ARG0 s12i3
            :aspect performance
            :polarity -)
        :ARG2 (s12e / exist-91
            :ARG0 (s12x2 / 肺部)
            :ARG1 (s12x3 / 钙化点)
            :reason (s12x4 / 咳嗽-01
                :ARG0 s12i3
                :aspect habitual)
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 通过-03
        :ARG0 (s13i2 / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s13x4 / 满-02
                :ARG1 (s13t / temporal-quantity
                    :quant 15
                    :unit (s13x13 / 岁))
                :temporal (s13x5 / 当时)
                :aspect state
                :polarity -))
        :ARG1 (s13x7 / 体检)
        :manner (s13x6 / 顺利)
        :aspect performance)
    :op2 (s13x3 / 考入-01
        :ARG0 s13i2
        :ARG1 (s13a / armed-organization
            :name (s13n / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance
        :mod (s13x10 / 成功)
        :reason (s13x2 / 凭借-01
            :ARG0 s13i2
            :ARG1 (s13a2 / and
                :op1 (s13x9 / 努力
                    :possessor s13i2)
                :op2 (s13x8 / 天赋
                    :possessor s13i2))
            :aspect state)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 考入-01
        :ARG1 (s14a2 / armed-organization
            :name (s14n3 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance)
    :op2 (s14x2 / 开始-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "于海"))
        :ARG1 (s14x3 / 学习-01
            :ARG1 (s14x4 / 音乐)
            :aspect process)
        :mod (s14x7 / 才)
        :aspect activity))

# ::snt 15
# sentence level graph:
(s15x / 接触-00
    :ARG0 (s15i3 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15x2 / 乐器
        :mod (s15x3 / 西洋))
    :temporal (s15x4 / 之前
        :op1 (s15x5 / 离开-01
            :ARG0 s15i3
            :ARG1 (s15x6 / 家乡)
            :aspect performance))
    :aspect performance
    :polarity -)

# ::snt 16
# sentence level graph:
(s16x / 分配-01
    :ARG0 (s16x2 / 老师)
    :ARG1 (s16x3 / 吹奏-00
        :ARG0 (s16i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s16x4 / 单簧管)
        :aspect habitual)
    :ARG2 s16i3
    :temporal (s16x5 / 后
        :op1 (s16x6 / 进入-01
            :ARG0 s16i3
            :ARG1 (s16x7 / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-reason-91
        :ARG1 (s17h2 / have-91
            :ARG0 (s17x4 / 学员
                :part (s17a3 / armed-organization
                    :name (s17n2 / name
                        :op1 "解放军"
                        :op2 "军乐团")))
            :ARG1 (s17x5 / 时间
                :purpose (s17x7 / 学习-01
                    :ARG0 s17x4
                    :ARG1 (s17x8 / 专业)
                    :aspect performance)
                :ARG0-of (s17x6 / 到-01
                    :ARG0 (s17t / temporal-quantity
                        :quant 1
                        :unit (s17x9 / 小时))
                    :aspect state
                    :polarity -))
            :frequency (s17x11 / 每天)
            :aspect state)
        :ARG2 (s17x / 处于-01
            :ARG0 (s17x2 / 当年)
            :ARG1 (s17x3 / 时期
                :temporal-of (s17e / event
                    :name (s17n / name
                        :op1 "文化"
                        :op2 "大革命")))
            :aspect state))
    :ARG2 (s17x18 / 利用-01
        :ARG0 (s17i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17x19 / 时间
            :duration-of (s17x20 / 休息-01
                :ARG0 (s17x21 / 别人)
                :aspect state))
        :purpose (s17x16 / 练习-01
            :ARG0 s17i3
            :ARG1 (s17x17 / 单簧管)
            :aspect performance)
        :purpose (s17x10 / 学习-01
            :ARG0 s17i3
            :ARG1 (s17a2 / and
                :op1 (s17x23 / 视唱练耳)
                :op2 (s17x12 / 理论
                    :mod (s17x13 / 音乐)))
            :aspect performance)
        :aspect performance
        :mod (s17x22 / 也)))

# ::snt 18
# sentence level graph:
(s18h / have-91
    :ARG0 (s18i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s18x2 / 掌握-01
        :ARG0 s18i2
        :ARG1 (s18x3 / 要领
            :mod (s18x4 / 乐器
                :mod (s18x5 / 西洋)))
        :aspect state)
    :reason (s18x6 / 凭借-01
        :ARG0 s18i2
        :ARG1 (s18a / and
            :op1 (s18x7 / 勤奋)
            :op2 (s18x8 / 悟性))
        :aspect performance)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19x / 脱颖而出-01
        :ARG0 (s19i2 / individual-person
            :name (s19n / name
                :op1 "于海"))
        :ARG1 (s19x8 / 考核
            :temporal (s19x9 / 之后))
        :aspect performance)
    :op2 (s19x2 / 进入-01
        :ARG0 s19i2
        :ARG1 (s19x3 / 阶段
            :duration-of (s19x4 / 学习-01
                :ARG0 s19i2
                :place (s19x5 / 院校)
                :aspect process)
            :mod (s19x6 / 正规)
            :mod (s19x7 / 紧张))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / consecutive
    :op1 (s20x / 任-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "于海"))
        :ARG1 (s20a2 / and
            :op1 (s20x2 / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20a / armed-organization
                        :name (s20n4 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s20x6 / 指挥
                :ARG3-of s20h)
            :op3 (s20x7 / 队长
                :ARG3-of (s20h2 / have-org-role-91
                    :ARG2 (s20x11 / 乐队)))
            :op4 (s20x8 / 团长
                :ARG3 s20h
                :mod (s20x12 / 副)))
        :mod (s20x5 / 先后)
        :duration (s20b / between
            :op1 (s20d4 / date-entity
                :year 1990)
            :op2 (s20d5 / date-entity
                :year 2003
                :month 3))
        :aspect state)
    :op2 (s20x9 / 出任-01
        :ARG0 s20i2
        :ARG1 (s20x10 / 团长
            :ARG3-of (s20h3 / have-org-role-91
                :ARG2 (s20a3 / armed-organization
                    :name (s20n3 / name
                        :op1 "中国"
                        :op2 "人民"
                        :op3 "解放军"
                        :op4 "军乐团"))))
        :temporal (s20d / date-entity
            :year 2003
            :month 3)
        :aspect state)
    :op3 (s20x14 / 不再-01
        :ARG0 (s20x15 / 担任-01
            :ARG0 s20i2
            :ARG1 s20x10
            :aspect state)
        :aspect state
        :temporal (s20x4 / 至
            :op1 (s20d2 / date-entity
                :month 7
                :year 2010))))

# ::snt 21
# sentence level graph:
(s21c / consecutive
    :op1 (s21x / 自办-01
        :ARG0 (s21i2 / implicit-argument)
        :ARG1 (s21a / association
            :name (s21n / name
                :op1 "中国"
                :op2 "音乐家"
                :op3 "协会"
                :op4 "管乐"
                :op5 "学会"))
        :temporal (s21d / date-entity
            :year 2004)
        :aspect performance)
    :op2 (s21x2 / 推举-01
        :ARG1 s21i2
        :ARG2 (s21x3 / 主席
            :mod (s21x4 / 首任))
        :temporal s21d
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 举办-01
    :ARG0 (s22i2 / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name
            :op1 "中国"
            :op2 "首届"
            :op3 "非职业"
            :op4 "优秀"
            :op5 "管乐"
            :op6 "团队"
            :op7 "展演"))
    :temporal (s22x2 / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23x20 / 放到-01
        :ARG0 (s23i2 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23x21 / 精力
            :quant (s23x22 / 精力))
        :ARG2 (s23a4 / and
            :op1 (s23x23 / 推广-01
                :ARG0 s23i2
                :ARG1 (s23x25 / 管乐)
                :aspect performance)
            :op2 (s23x24 / 普及-01
                :ARG0 s23i2
                :ARG1 s23x25
                :aspect performance))
        :aspect performance)
    :op2 (s23x / 举办-01
        :ARG0 s23i2
        :ARG1 (s23x2 / 讲座
            :cause-of (s23x3 / 普及-01
                :ARG0 s23i2
                :ARG1 (s23x4 / 音乐)
                :aspect performance))
        :place (s23x5 / 高校
            :mod (s23x6 / 各大))
        :temporal (s23x7 / 先后)
        :aspect performance)
    :op3 (s23x8 / 带队-01
        :ARG0 s23i2
        :aspect performance
        :frequency (s23x9 / 经常)
        :purpose (s23x10 / 演出-01
            :ARG0 s23i2
            :aspect performance
            :ARG0-of (s23x11 / 受到-02
                :ARG1 (s23x12 / 欢迎
                    :mod (s23x13 / 热烈))
                :aspect performance)
            :place (s23a3 / and
                :op1 (s23x17 / 部队
                    :mod (s23x18 / 各地
                        :part (s23x19 / 全国)))
                :op2 (s23x16 / 学校
                    :mod s23x19)
                :op3 (s23x15 / 机关
                    :mod s23x19)
                :op4 (s23x14 / 厂矿
                    :mod s23x19))))
    :temporal (s23x26 / 后
        :op1 (s23d / date-entity
            :month 7
            :year 2010)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 担任-01
        :ARG0 (s24i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s24a2 / and
            :op1 (s24x7 / 执委
                :ARG3-of (s24h3 / have-org-role-91
                    :ARG2 (s24a3 / association
                        :name (s24n2 / name
                            :op1 "解放军"
                            :op2 "艺术"
                            :op3 "系列"
                            :op4 "（"
                            :op5 "音乐"
                            :op6 "专业"
                            :op7 "）"
                            :op8 "资格"
                            :op9 "评审"))))
            :op2 (s24x8 / 主任
                :mod (s24x9 / 副)
                :ARG3-of s24h3))
        :aspect performance)
    :op2 (s24x2 / 担任-01
        :ARG0 s24i2
        :ARG1 (s24x10 / 评委
            :place (s24x11 / 比赛
                :topic (s24x12 / 音乐)
                :mod (s24x13 / 全国性)
                :quant (s24x14 / 许多)))
        :aspect performance)
    :op3 (s24x3 / 赴-01
        :ARG0 s24i2
        :ARG1 (s24x17 / 国外)
        :aspect performance
        :frequency (s24x16 / 多次)
        :purpose (s24x15 / 担任-01
            :ARG0 s24i2
            :ARG1 (s24x18 / 评委
                :ARG3-of (s24h2 / have-org-role-91
                    :ARG2 (s24x19 / 大赛
                        :mod (s24x20 / 国际)
                        :topic (s24x21 / 管乐))))
            :aspect performance))
    :op4 (s24x4 / 聘-01
        :ARG0 (s24x5 / 教育部)
        :ARG1 s24i2
        :ARG2 (s24x6 / 常委
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24g / government-organization
                    :name (s24n / name
                        :op1 "全国"
                        :op2 "艺术"
                        :op3 "教育"
                        :op4 "委员会"))))
        :temporal (s24d / date-entity
            :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i2 / identity-91
        :ARG1 (s25i3 / individual-person
            :name (s25n4 / name
                :op1 "于海"))
        :ARG2 (s25x8 / 教授
            :mod (s25x9 / 兼职)
            :place (s25x10 / 大学
                :unit (s25x11 / 所)
                :example (s25a3 / and
                    :op1 (s25s / school
                        :name (s25n5 / name
                            :op1 "北京"
                            :op2 "大学"))
                    :op2 (s25s2 / school
                        :name (s25n6 / name
                            :op1 "中国"
                            :op2 "人民"
                            :op3 "大学"))
                    :op3 (s25s3 / school
                        :name (s25n7 / name
                            :op1 "中央"
                            :op2 "音乐"
                            :op3 "学院"))
                    :op4 (s25x12 / 等))
                :quant (s25x13 / 十余)))
        :aspect state)
    :op2 (s25x / 策划-01
        :ARG0 s25i3
        :ARG1 (s25x3 / 活动
            :mod (s25x4 / 大型)
            :example (s25a2 / and
                :op1 (s25f / festival
                    :name (s25n / name
                        :op1 "南昌"
                        :op2 "国际"
                        :op3 "军乐"
                        :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25n2 / name
                        :op1 "上海"
                        :op2 "管乐"
                        :op3 "节"))
                :op3 (s25f3 / festival
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "青岛"
                        :op3 "青少年"
                        :op4 "管乐"
                        :op5 "夏令营"))
                :op4 (s25x5 / 等)))
        :aspect performance)
    :op3 (s25x2 / 担任-01
        :ARG0 s25i3
        :ARG1 (s25x6 / 总监
            :mod (s25x7 / 艺术))
        :aspect state
        :place s25x3))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 当选-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "于海"))
        :ARG1 (s26x2 / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26x3 / 政协
                    :ord (s26o / ordinal-entity
                        :unit (s26x4 / 届)
                        :value 11)
                    :mod (s26x5 / 全国))))
        :temporal (s26d / date-entity
            :year 2008)
        :aspect performance)
    :op2 (s26x6 / 进入-01
        :ARG0 s26i2
        :ARG1 (s26x9 / 政界)
        :aspect performance
        :temporal (s26x7 / 从此)
        :purpose (s26x8 / 参政-01
            :ARG0 s26i2
            :aspect activity))
    :op3 (s26x10 / 连任-01
        :ARG0 s26i2
        :temporal (s26d2 / date-entity
            :year 2013)
        :aspect state))

# ::snt 27
# sentence level graph:
(s27x / 提出-01
    :ARG0 (s27i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s27x2 / 提案-01
        :ARG0 s27i2
        :ARG1 (s27x3 / 立法-01
            :affectee (s27x4 / 国歌)
            :aspect process)
        :aspect performance)
    :duration (s27t / temporal-quantity
        :quant 10
        :unit (s27x5 / 年))
    :mod (s27x6 / 连续)
    :temporal (s27x7 / 后
        :op1 (s27x8 / 当选-01
            :ARG0 s27i2
            :ARG1 (s27x9 / 委员
                :ARG3-of (s27h / have-org-role-91
                    :ARG2 (s27x10 / 政协
                        :mod (s27x11 / 全国))))
            :temporal (s27d / date-entity
                :year 2008)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28x / 表示-01
    :ARG0 (s28i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s28x2 / 出现-01
        :ARG0 (s28x3 / 使用-01
            :ARG1 (s28x4 / 国歌)
            :aspect performance)
        :ARG1 (s28x5 / 乱象
            :quant (s28x6 / 一些)
            :example (s28a / and
                :op1 (s28x7 / 改变-01
                    :ARG1 (s28a2 / and
                        :op1 (s28x9 / 速度
                            :mod s28x4)
                        :op2 (s28x10 / 情绪
                            :mod s28x4))
                    :manner (s28x8 / 随意)
                    :aspect performance)
                :op2 (s28a3 / and
                    :op1 (s28x12 / 嬉笑-00
                        :aspect performance)
                    :op2 (s28x13 / 打闹-00
                        :aspect performance)
                    :temporal (s28x14 / 演唱-01
                        :ARG1 s28x4
                        :aspect performance))
                :op3 (s28x16 / 播放-01
                    :ARG1 s28x4
                    :aspect performance
                    :place (s28o / or
                        :op1 (s28x20 / 婚丧)
                        :op2 (s28x21 / 活动
                            :topic (s28x22 / 商业))))))
        :aspect state
        :temporal (s28x15 / 近年来))
    :place (s28x11 / 上
        :op1 (s28x18 / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29x / 作出-01
    :ARG0 (s29x2 / 人
        :quant (s29x3 / 一些))
    :ARG1 (s29x4 / 行为
        :mod (s29o / or
            :op1 (s29x5 / 尊重
                :polarity -)
            :op2 (s29x6 / 亵渎)
            :op3 (s29x7 / 侮辱
                :mod (s29x8 / 甚至)))
        :example (s29x9 / 篡改-01
            :ARG0 (s29x10 / 人
                :quant (s29x11 / 一些))
            :ARG1 s29x12
            :aspect performance
            :end-state (s29h / have-example-91
                :ARG2 (s29a / and
                    :op1 (s29x14 / 歌
                        :topic (s29x16 / 二奶))
                    :op2 (s29x15 / 歌
                        :topic (s29x17 / 炒股))
                    :op3 (s29x13 / 等)))))
    :affectee (s29x12 / 国歌)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a2 / and
    :op1 (s30x / 经历-01
        :ARG0 (s30x2 / 国歌)
        :ARG1 (s30x3 / 变动
            :quant (s30x4 / 几)
            :unit (s30x5 / 次))
        :place (s30x6 / 历史)
        :aspect performance)
    :op2 (s30h / have-mod-91
        :ARG0 (s30x7 / 版本
            :mod (s30x8 / 乐谱))
        :ARG1 (s30x9 / 统一)
        :aspect state
        :polarity -)
    :op3 (s30e / exist-91
        :ARG1 (s30x12 / 方面
            :example (s30a / and
                :op1 (s30x13 / 速度
                    :mod (s30x14 / 唱奏))
                :op2 (s30x15 / 力度
                    :mod s30x14)
                :op3 (s30x16 / 等)))
        :ARG2 (s30x10 / 标准
            :mod (s30x11 / 统一))
        :aspect state
        :polarity -))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 看到-01
        :ARG0 (s31i2 / individual-person
            :name (s31n / name
                :op1 "于海"))
        :ARG1 (s31x25 / 新闻
            :ARG1-of (s31i3 / identity-91
                :ARG1 (s31x2 / 发现-01
                    :ARG0 (s31x14 / 音乐家
                        :age (s31x15 / 多
                            :op1 70)
                        :unit (s31x16 / 位)
                        :quant 1
                        :mod (s31x17 / 老))
                    :ARG1 (s31e / exist-91
                        :ARG1 (s31x7 / 版本
                            :ARG1-of (s31x8 / 引用-01
                                :ARG0 (s31x9 / 报道-01
                                    :ARG0 (s31x10 / 媒体)
                                    :aspect performance)
                                :aspect performance)
                            :mod (s31x11 / 曲谱
                                :part (s31x12 / 国歌))
                            :unit (s31x13 / 个)
                            :quant 1)
                        :ARG2 (s31x6 / 错误
                            :quant (s31x4 / 几十)
                            :unit (s31x5 / 处)))
                    :aspect state)))
        :temporal (s31x22 / 提交-01
            :ARG1 (s31x23 / 草案
                :mod (s31l / law
                    :name (s31n2 / name
                        :op1 "国歌法")))
            :ARG2 (s31g / government-organization
                :name (s31n3 / name
                    :op1 "全国"
                    :op2 "人大"
                    :op3 "常委会"))
            :purpose (s31x3 / 初审-00)
            :temporal (s31d / date-entity
                :year 2017
                :month 6)
            :aspect performance)
        :aspect state)
    :op2 (s31x18 / 表示-01
        :ARG0 s31i2
        :ARG1 (s31h2 / have-mod-91
            :ARG0 (s31x19 / 现象
                :quant (s31x20 / 这些))
            :ARG1 (s31x21 / 应该
                :degree intensifier)
            :aspect state)
        :aspect performance
        :temporal s31x22))

# ::snt 32
# sentence level graph:
(s32x / 表示-01
    :ARG0 (s32i2 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32x4 / 存在-01
        :ARG0 (s32x6 / 意识
            :mod (s32x7 / 教育
                :mod (s32x8 / 国歌)))
        :ARG1 (s32x10 / 问题)
        :mod (s32x5 / 也)
        :temporal (s32x9 / 当时)
        :aspect state)
    :temporal (s32x2 / 发表-01
        :ARG0 s32i2
        :ARG1 (s32x3 / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name
                :op1 "中国"
                :op2 "艺术"
                :op3 "报"))
        :aspect performance)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33x / 认为-02
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "于海"))
    :ARG1 (s33h / have-reason-91
        :ARG1 (s33x11 / 必须-01
            :ARG0 (s33x12 / 立法-01
                :purpose (s33x13 / 保护-01
                    :ARG1 (s33x14 / 国歌))))
        :ARG2 (s33h2 / have-reason-91
            :ARG1 (s33x17 / 理应-00
                :ARG0 (s33x3 / 受到-01
                    :ARG1 (s33x5 / 保护-01
                        :ARG0 (s33x16 / 法律)
                        :ARG1 s33x14
                        :aspect process)
                    :aspect performance)
                :aspect state)
            :ARG2 (s33a / and
                :op1 (s33i4 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x9 / 声音
                        :mod (s33x10 / 国家)
                        :ord (s33o / ordinal-entity
                            :value 1))
                    :aspect state)
                :op2 (s33i3 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x6 / 标志
                        :mod (s33x7 / 声音
                            :mod (s33x8 / 国家)))
                    :aspect state)))
        :aspect state)
    :reason (s33t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s34x2 / 反映-02
        :ARG1 (s34a / and
            :op1 (s34x8 / 精神
                :mod (s34x9 / 民族))
            :op2 (s34x5 / 情结
                :mod (s34x6 / 主义
                    :topic (s34x7 / 爱国)))
            :op3 (s34x4 / 故事
                :topic (s34c / country
                    :name (s34n / name
                        :op1 "中国")))
            :ARG0-of (s34x3 / 渗透-01
                :ARG1 (s34x10 / 国歌)
                :aspect performance))
        :medium (s34x11 / 立法-01
            :aspect process)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 表决-01
    :ARG0 (s35x4 / 会议
        :ord (s35o2 / ordinal-entity
            :value 29
            :unit (s35x6 / 次))
        :part (s35p / political-organization
            :name (s35n2 / name
                :op1 "全国"
                :op2 "人民"
                :op3 "代表"
                :op4 "大会"
                :op5 "常务"
                :op6 "委员会")
            :ord (s35o3 / ordinal-entity
                :value 12
                :unit (s35x7 / 届))))
    :ARG1 (s35x2 / 通过-01
        :ARG1 (s35l / law
            :name (s35n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "国歌"
                :op5 "法"))
        :aspect performance)
    :aspect performance
    :temporal (s35d / date-entity
        :year 2017
        :month 9
        :day 1)
    :mod (s35x3 / 全体)
    :ord (s35o / ordinal-entity
        :unit (s35x5 / 次)
        :value 3))

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36i2 / individual-person
        :name (s36n / name
            :op1 "于海"))
    :ARG1 (s36x2 / 感慨
        :ARG1-of (s36i3 / identity-91
            :ARG2 (s36a / and
                :op1 (s36e / exist-91
                    :ARG1 (s36x6 / 中
                        :op1 (s36x15 / 国歌))
                    :ARG2 (s36x7 / 故事
                        :topic (s36c / country
                            :name (s36n2 / name
                                :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36x6
                    :ARG2 (s36x9 / 精神
                        :mod (s36x10 / 民族))
                    :aspect state)
                :op3 (s36x11 / 喝彩-01
                    :ARG1 (s36x12 / 立法-01
                        :temporal (s36x13 / 终于)
                        :affectee (s36x14 / 国歌
                            :possessor (s36p / person
                                :refer-person 1st
                                :refer-number plural))
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36x3 / 后
        :op1 (s36x4 / 宣布-01
            :ARG1 (s36x5 / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 呼吁-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "于海"))
    :ARG2 (s37x2 / 让-02
        :ARG1 (s37x6 / 孩子
            :quant (s37x7 / 更多))
        :ARG2 (s37x3 / 喜欢-01
            :ARG0 s37x6
            :ARG1 (s37x4 / 艺术
                :mod (s37x5 / 管乐))
            :aspect state)
        :aspect endeavor)
    :place (s37x8 / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x5 / 评为-01
        :ARG1 (s38i3 / individual-person
            :name (s38n3 / name
                :op1 "于海"))
        :ARG2 (s38a2 / award
            :name (s38n / name
                :op1 "北京"
                :op2 "十大"
                :op3 "杰出"
                :op4 "青年")
            :ord (s38o / ordinal-entity
                :unit (s38x6 / 届)
                :value 4))
        :aspect performance
        :temporal (s38d2 / date-entity
            :year 2000))
    :op2 (s38x / 评选-01
        :ARG0 (s38m / magazine
            :name (s38n4 / name
                :op1 "音乐"
                :op2 "周报"))
        :ARG1 (s38x2 / 人物
            :mod (s38x3 / 年度)
            :temporal (s38d / date-entity
                :year 2009)
            :topic (s38x4 / 音乐)
            :place (s38c / country
                :name (s38n2 / name
                    :op1 "中国")))
        :ARG2 s38i3
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39x / 授予-01
    :ARG0 (s39x5 / 政治部
        :mod (s39x6 / 总)
        :part (s39a2 / armed-organization
            :name (s39n / name
                :op1 "解放军")))
    :ARG1 (s39a / and
        :op1 (s39x2 / 名师
            :mod (s39x4 / 德艺双馨))
        :op2 (s39x3 / 名家
            :mod s39x4))
    :ARG2 (s39i2 / implicit-argument)
    :temporal (s39d / date-entity
        :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40x / 评价-02
        :ARG0 (s40n / newspaper
            :name (s40n2 / name
                :op1 "解放军报")
            :ARG1-of (s40x4 / 出版-01
                :temporal (s40d / date-entity
                    :year 1995
                    :month 11
                    :day 20)
                :aspect performance))
        :ARG1 (s40i2 / individual-person
            :name (s40n3 / name
                :op1 "于海"))
        :aspect performance
        :instrument (s40x13 / 题
            :ARG0-of (s40x14 / 为-01
                :ARG1 (s40x15 / 指挥
                    :mod (s40x16 / 青年)
                    :place (s40x17 / 军中)
                    :ord (s40o / ordinal-entity
                        :value 1))
                :mod (s40x18 / 曾)
                :aspect state)))
    :op2 (s40x2 / 称-01
        :ARG0 s40n
        :ARG1 s40i2
        :ARG2 (s40a3 / and
            :op1 (s40x34 / 朴实-01
                :ARG0 (s40x19 / 动作
                    :ARG1-of (s40i3 / identity-91
                        :ARG2 (s40x20 / 指挥-01
                            :ARG0 s40i2))))
            :op2 (s40x35 / 大方-01
                :ARG0 s40x19)
            :op3 (s40x22 / 适度-01
                :ARG0 s40x19)
            :op4 (s40x36 / 严谨-01
                :ARG0 s40x19)
            :op5 (s40e / exist-91
                :ARG1 (s40x21 / 柔)
                :ARG2 (s40x23 / 刚)
                :topic s40x19)
            :op6 (s40e2 / exist-91
                :ARG2 (s40x24 / 刚)
                :ARG2 (s40x25 / 柔)
                :topic s40x19)
            :op7 (s40x26 / 闪烁-00
                :ARG0 (s40a5 / and
                    :op1 (s40x27 / 点
                        :mod (s40x29 / 运行-01
                            :ARG1 (s40x30 / 指挥棒
                                :possessor s40i2)))
                    :op2 (s40x28 / 线
                        :mod s40x27))
                :ARG1 (s40a6 / and
                    :op1 (s40x31 / 活力
                        :mod (s40x33 / 生命))
                    :op2 (s40x32 / 光彩
                        :mod s40x33))
                :aspect state))
        :aspect performance)
    :op3 (s40x3 / 誉为-01
        :ARG0 (s40x5 / 界
            :topic (s40x6 / 乐评))
        :ARG1 s40i2
        :ARG2 (s40x7 / 指挥家
            :mod (s40x8 / 军旅)
            :ARG0-of (s40x9 / 具-01
                :ARG1 (s40a2 / and
                    :op1 (s40x10 / 人气)
                    :op2 (s40x11 / 影响力))
                :aspect state)
            :place (s40x12 / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1i6 :overlap s1i7)
        (s1i7 :overlap s1i8)
        (s1i8 :before s1x)
        (s1d2 :overlap s1x5)
        (s2x14 :overlap s2x)
        (s2x :after s2x10)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x)
        (s3x :overlap s3x3)
        (document-creation-time :overlap s4x9)
        (s4x9 :before s4x)
        (s4x :overlap s4x3)
        (s5x :overlap s5x6)
        (s5x6 :overlap s5x8)
        (s5x6 :before s5x2)
        (s5x6 :after s5x11)
        (s5x11 :overlap s5x13)
        (s6d :overlap s6x)
        (s6x :after s6x2)
        (s6x2 :overlap s6x3)
        (document-creation-time :before s7x)
        (s7x :overlap s7x5)
        (s7x5 :overlap s7x6)
        (s7x5 :overlap s7x13)
        (document-creation-time :before s8x10)
        (s8x10 :overlap s8x5)
        (s8x10 :overlap s8x4)
        (s8x10 :overlap s8x8)
        (s8x10 :after s8x)
        (s9x8 :overlap s9x)
        (s9x :overlap s9x2)
        (s9x2 :overlap s9x3)
        (s9x2 :overlap s10x)
        (s10x :after s10x5)
        (s10x5 :overlap s10x6)
        (s11d :overlap s11x)
        (s11x :overlap s11x2)
        (s11x :overlap s11e)
        (s11e :overlap s12x)
        (s12x5 :overlap s12x6)
        (s12x6 :overlap s12x10)
        (s12x10 :overlap s12x11)
        (s12x6 :before s12e)
        (s12e :before s12x4)
        (s12e :overlap s12x)
        (document-creation-time :before s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x2)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s14x2 :after s14x3)
        (document-creation-time :before s15x)
        (s15x :after s15x5)
        (document-creation-time :before s16x)
        (s16x :overlap s16x3)
        (s16x :before s16x6)
        (s17x3 :overlap s17x)
        (s17h2 :overlap s17x6)
        (s17x6 :overlap s17x7)
        (s17h2 :overlap s17x)
        (s17h2 :overlap s17x18)
        (s17x18 :overlap s17x20)
        (s17x18 :overlap s17x16)
        (s17x16 :overlap s17x10)
        (document-creation-time :before s18h)
        (s18h :overlap s18x2)
        (s18x2 :overlap s18x6)
        (document-creation-time :before s19x)
        (s19x :after s19x2)
        (s19x2 :overlap s19x4)
        (s20b :overlap s20x)
        (s20d :overlap s20x9)
        (s20x4 :overlap s20x14)
        (s20x14 :overlap s20x15)
        (s21d :overlap s21x)
        (s21x :overlap s21x2)
        (s22x2 :overlap s22x)
        (s21d :after s22x2)
        (s23x26 :overlap s23x20)
        (s23x20 :overlap s23x23)
        (s23x20 :overlap s23x24)
        (s23x20 :overlap s23x)
        (s23x :overlap s23x3)
        (s23x :overlap s23x8)
        (s23x8 :overlap s23x10)
        (s23x10 :overlap s23x11)
        (document-creation-time :before s24x)
        (s24x :overlap s24x2)
        (s24x2 :overlap s24x3)
        (s24x3 :overlap s24x15)
        (s24d :overlap s24x4)
        (document-creation-time :before s25i2)
        (s25i2 :overlap s25x)
        (s25x :overlap s25x2)
        (s26d :overlap s26x)
        (s26d2 :overlap s26x10)
        (s26x :after s26x6)
        (s26d :after s26d2)
        (s27d :overlap s27x8)
        (s27x8 :after s27x)
        (s27x :overlap s27x2)
        (s27x2 :overlap s27x3)
        (document-creation-time :before s28x)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x4)
        (s28x2 :overlap s28x7)
        (s28x2 :overlap s28x12)
        (s28x12 :overlap s28x14)
        (s28x2 :overlap s28x13)
        (s28x2 :overlap s28x16)
        (document-creation-time :before s29x)
        (s29x :overlap s29x9)
        (document-creation-time :before s30x)
        (s30x :overlap s30h)
        (s31d :overlap s31x)
        (s31d :overlap s31x18)
        (s31x :before s31x2)
        (s31x2 :overlap s31e)
        (s31x2 :before s31x8)
        (s31x8 :overlap s31x9)
        (s31d :overlap s31x22)
        (s31x18 :overlap s31h2)
        (s31x22 :overlap s31x3)
        (document-creation-time :before s32x)
        (s32x :overlap s32x4)
        (s32x :overlap s32x2)
        (document-creation-time :before s33x)
        (s33x :overlap s33x11)
        (s33x11 :overlap s33x12)
        (s33x12 :overlap s33x13)
        (s33x :overlap s33i3)
        (s33x :overlap s33i4)
        (s33x :overlap s33x8)
        (s33x8 :overlap s33x9)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (s34x2 :before s34x3)
        (s34x :overlap s34x11)
        (s35d :overlap s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s36x)
        (s36x :overlap s36e)
        (s36x :overlap s36e2)
        (s36x :overlap s36x11)
        (s36x :before s36x4)
        (s36x4 :before s36x5)
        (document-creation-time :before s37x)
        (s37x :overlap s37x2)
        (s37x2 :overlap s37x3)
        (s38d2 :overlap s38x5)
        (s38x5 :after s38x3)
        (s39d :overlap s39x)
        (s40d :overlap s40x4)
        (s40x :overlap s40x4)
        (s40x :overlap s40x14)
        (s40x :overlap s40x2)
        (s40x26 :overlap s40x29)
        (s40x2 :overlap s40x3)
        (s40x3 :overlap s40x9)
        (s40x2 :overlap s40x34)
        (s40x34 :overlap s40x20)
        (s40x2 :overlap s40x35)
        (s40x2 :overlap s40x22)
        (s40x2 :overlap s40x36)
        (s40x2 :overlap s40e)
        (s40x2 :overlap s40e2))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1i6)
        (author :full-affirmative s1i7)
        (author :full-affirmative s1i8)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x10)
        (root :modal author)
        (author :full-affirmative s3h2)
        (author :full-affirmative s3h3)
        (author :full-affirmative s3h5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x9)
        (root :modal author)
        (author :full-affirmative s5x9)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x15)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x3)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x13)
        (author :neutral-affirmative s7x13)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9i2)
        (s9i2 :full-affirmative s9x2)
        (s9x2 :unspecified s9x3)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-negative s10x5)
        (author :full-negative s10x6)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11e)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x4)
        (author :full-negative s12x)
        (author :full-affirmative s12h)
        (author :full-affirmative s12e)
        (root :modal author)
        (author :full-negative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-negative s15x)
        (author :full-affirmative s15x5)
        (root :modal author)
        (author :full-affirmative s16x3)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x7)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17h2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x20)
        (author :full-affirmative s17x18)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x10)
        (root :modal author)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18h)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x9)
        (author :full-affirmative s20x15)
        (author :full-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x23)
        (author :full-affirmative s23x24)
        (author :full-affirmative s23x20)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x11)
        (root :modal author)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (author :full-affirmative s24x3)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x4)
        (root :modal author)
        (author :full-affirmative s25i2)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x6)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x10)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x8)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x7)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x2)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x5)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-negative s30h)
        (root :modal author)
        (author :full-affirmative s31x16)
        (author :full-affirmative s31x15)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x22)
        (author :full-affirmative s31x)
        (author :full-negative s31x21)
        (author :full-affirmative s31x18)
        (author :full-affirmative s31x9)
        (author :full-affirmative s31x8)
        (author :full-negative s31h2)
        (root :modal author)
        (author :full-affirmative s32x4)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33i4)
        (author :full-affirmative s33x9)
        (author :strong-partial-affirmative s33x8)
        (author :full-affirmative s33h)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34x3)
        (author :full-affirmative s34x11)
        (author :full-affirmative s34x2)
        (author :neutral-affirmative s34x)
        (root :modal author)
        (author :full-affirmative s35x2)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36e)
        (author :full-affirmative s36e2)
        (author :full-affirmative s36x12)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36i3)
        (author :full-affirmative s36x5)
        (author :full-affirmative s36x4)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x2)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x2)
        (author :full-affirmative s38x3)
        (author :full-affirmative s38x5)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (author :full-affirmative s40x4)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x14)
        (author :full-affirmative s40x26)
        (author :full-affirmative s40x9))
    :coref ((s1i3 :same-entity s2i2)
        (s2i2 :same-entity s3i3)
        (s3i3 :same-entity s4i3)
        (s4i3 :same-entity s5i2)
        (s5i2 :same-entity s6i2)
        (s1c2 :same-entity s6c)
        (s6i2 :same-entity s7i2)
        (s7i2 :same-entity s8i2)
        (s8i2 :same-entity s9i2)
        (s9i2 :same-entity s10i2)
        (s10i2 :same-entity s12i3)
        (s12i3 :same-entity s13i2)
        (s13i2 :same-entity s14i2)
        (s14i2 :same-entity s15i3)
        (s15i3 :same-entity s16i3)
        (s18i2 :same-entity s19i2)
        (s19i2 :same-entity s20i2)
        (s20i2 :same-entity s21i2)
        (s21i2 :same-entity s22i2)
        (s22i2 :same-entity s23i2)
        (s23i2 :same-entity s24i2)
        (s24i2 :same-entity s25i3)
        (s25i3 :same-entity s26i2)
        (s26i2 :same-entity s27i2)
        (s27i2 :same-entity s28i2)
        (s28i2 :same-entity s31i2)
        (s31i2 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s32x4 :same-event s33t)
        (s33i2 :same-entity s34i2)
        (s34i2 :same-entity s36i2)
        (s35x2 :same-event s36x5)
        (s36x5 :same-event s36t)
        (s36i2 :same-entity s37i2)
        (s35x4 :same-entity s37x8)
        (s37i2 :same-entity s38i3)
        (s37i2 :same-entity s39i2)
        (s39i2 :same-entity s40i2)))

### Differences between run 1 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: identity-91 :aspect state; have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; identity-91 :aspect state; identity-91 :aspect state; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; 军衔; identity-91 :ARG1 军衔; implicit-predicate :aspect state ... (6 more)
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; and :op1 school; school; school :name name; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: and :op1 任-01; 任-01; 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; consecutive :op3 队长; 队长 :mod 乐队; 乐队; consecutive :op4 团长; 团长 :mod 副; 副 ... (10 more)
  you have, the gold does not: and :op1 担任-01; 担任-01; 担任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 担任-01 :ARG1 and; and; and :op1 演奏员; have-org-role-91 :ARG1 person; and :op2 指挥; and :op3 队长; 队长 :mod None; None ... (16 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; identity-91 :ARG2 and; and; and :op1 委员; political-organization :ord and; and; and :op1 ordinal-entity; ordinal-entity :unit 届; 届 ... (23 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :ord ordinal-entity; have-org-role-91 :mod 同时; 同时; have-org-role-91 :mod 也; 也; and :op2 have-org-role-91; have-org-role-91 :ARG1 person; and :op3 have-org-role-91; have-org-role-91 :ARG1 person ... (15 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; 知名-01 :ARG0 individual-person; have-reason-91 :ARG2 担任-01; 担任-01 :ARG1 指挥; 指挥; 指挥 :mod 演奏-01; 演奏-01 :aspect performance; 指挥 :place 活动; 活动 :topic 庆典
  you have, the gold does not: 知名-01 :ARG1 individual-person; 知名-01 :cause 担任-01; 担任-01 :ARG1 指挥-01; 指挥-01; 指挥-01 :ARG0 individual-person; 指挥-01 :ARG1 演奏-01; 指挥-01 :place 活动; 活动 :mod 庆典
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; 当选-01 :ARG0 individual-person; 当选-01 :ARG1 委员; have-org-role-91 :ARG2 government-organization; government-organization ... (8 more)
  you have, the gold does not: 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 提出-01 :mod 连续; 提出-01 :mod 都; 都; 会议 :mod political-organization; political-organization; political-organization :name name; 当选-01 :ARG0 person; 当选-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-organization ... (5 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: and; and :op1 出生-01; and :op2 成长-01; 成长-01 :ARG0 出生-01; 成长-01 :aspect performance; and :op3 喜欢-01
  you have, the gold does not: consecutive; consecutive :op1 出生-01; consecutive :op2 成长-01; 成长-01 :ARG0 individual-person; 成长-01 :aspect activity; consecutive :op3 喜欢-01
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and :op1 参加-01; 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; 小学 ... (27 more)
  you have, the gold does not: consecutive; consecutive :op1 参加-01; 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 宣传队 :mod 学校; 参加-01 :temporal 年级; 年级 :mod None; None; 年级 :quant None; None; 参加-01 :aspect performance; consecutive :op2 开始-01 ... (15 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :ARG1 音乐; 音乐; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance ... (12 more)
  you have, the gold does not: 学习-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 学习-01 :ARG1 s8x音乐; s8x音乐; and :op2 了解-01; 了解-01; 了解-01 :ARG0 person; 了解-01 :ARG1 s8x音乐; 为主-01 :ARG1 摸索-01; 摸索-01; 摸索-01 :ARG0 person; 为主-01 :temporal 幼年 ... (10 more)
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 报名-01 :purpose 参加-01; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程; 参加-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 虚报-01; consecutive :op2 报名-01; 报名-01 :ARG0 individual-person; 报名-01 :ARG1 参加-01; 参加-01 :ARG1 military; military; military :name name; name; name :op1 "工程兵"
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; and :op1 体检; 体检; and :op2 政审; 政审; 录取-01 :ARG1 individual-person; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 要求; 满-02 :aspect state
  you have, the gold does not: 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; and :op1 体检-01; 体检-01; 体检-01 :ARG0 person; and :op2 政审-01; 政审-01; 政审-01 :ARG0 person; 录取-01 :ARG1 person; 满-02 :ARG0 person; 满-02 :ARG1 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and; and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; and :op2 exist-91; 名额 :unit 个; 个; exist-91 :mod 只; 只
  you have, the gold does not: consecutive; consecutive :op1 招生-01; 招生-01 :place province; 招生-01 :temporal date-entity; consecutive :op2 exist-91; 名额 :unit None; None; exist-91 :mod 只有; 只有
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 体检-01 :aspect performance; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 数; 数 ... (21 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :cause 咳嗽-01; but-91 :ARG2 接到-01; 接到-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG2 individual-person; 通知-01 :ARG1 让-02; 体检-01 :ARG0 individual-person; 体检-01 :mod 再次; 后 :op1 数天; 数天; 接到-01 :reason 空缺-01; 空缺-01 :ARG1 名额 ... (10 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02 :temporal 当时; 满-02 :aspect state; 通过-03 :ARG1 体检; 体检; 通过-03 :manner 顺利; 考入-01 :ARG0 individual-person; 考入-01 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person ... (7 more)
  you have, the gold does not: consecutive :temporal 后来; 后来; 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; person :mod 满-02; 满-02 :ARG0 person; 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 person; 通过-03 :temporal 当时; 通过-03 :mod 顺利; 考入-01 :ARG0 person ... (5 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; 考入-01 :aspect performance; consecutive :op2 开始-01; 学习-01 :aspect process; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :mod 正式; 正式; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 乐器 :mod 西洋; 西洋; 接触-00 :temporal 之前; 离开-01 :ARG0 individual-person; 离开-01 :aspect performance; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :polarity -; 接触-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接触-01 :ARG1 乐器; 乐器 :mod None; None; 接触-01 :mod 完全; 完全; 接触-01 :temporal 之前; 离开-01 :ARG0 person; 家乡 :possessor person ... (1 more)
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 军乐团; 军乐团; 进入-01 :aspect performance
  you have, the gold does not: 分配-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 分配-01 :ARG2 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 person; 吹奏-01 :ARG1 单簧管; 进入-01 :ARG0 person; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "军乐团"
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01 ... (37 more)
  you have, the gold does not: but-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; armed-organization :part 学员; exist-91 :ARG2 temporal-quantity; temporal-quantity :mod None; None; exist-91 :frequency 每天; exist-91 :cause 处于-01; 时期 :mod None; None; 时期 :mod None; None; 时期 :temporal 当年 ... (29 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 要领 :mod 乐器; 乐器 :mod 西洋; 西洋; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person ... (6 more)
  you have, the gold does not: 掌握-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 要领 :topic 乐器; 乐器 :mod None; None; 掌握-01 :manner None; None; None :op1 勤奋; None :op2 悟性; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 考核; 考核 :temporal 之后; 学习-01 :duration 阶段; 学习-01 :aspect process; 阶段 :mod 正规; 正规; 阶段 :mod 紧张; 紧张
  you have, the gold does not: 脱颖而出-01 :place 中; 中; 中 :op1 考核-01; 考核-01; 考核-01 :temporal 之后; 阶段 :mod None; None; 阶段 :mod None; None; 学习-01 :temporal 阶段; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive :op1 任-01; 任-01; 任-01 :ARG0 individual-person; 任-01 :ARG1 and; have-org-role-91 :ARG2 乐队; 乐队; 团长 :ARG3 have-org-role-91; 团长 :mod 副; 副; 任-01 :mod 先后; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity ... (10 more)
  you have, the gold does not: consecutive :op1 担任-01; 担任-01 :ARG1 and; have-org-role-91 :ARG1 individual-person; 队长 :mod None; None; 团长 :mod None; None; 担任-01 :mod 先后; 担任-01 :duration 间; 间; 间 :op1 date-entity; 间 :op2 date-entity; 担任-01 :aspect performance; have-org-role-91 :ARG3 团长 ... (8 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; 自办-01 :temporal date-entity; 自办-01 :aspect performance; 推举-01 :ARG1 implicit-argument; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: consecutive :op1 举办-01; 举办-01; 举办-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 举办-01 :mod 自; 自; 举办-01 :ARG1 association; 举办-01 :temporal date-entity; 举办-01 :aspect performance; 推举-01 :ARG1 person; 主席 :ord ordinal-entity; ordinal-entity ... (1 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG0 implicit-argument; implicit-argument
  you have, the gold does not: 举办-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and; and :op1 放到-01; 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; and; and :op1 推广-01; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; and :op2 普及-01 ... (40 more)
  you have, the gold does not: consecutive; consecutive :op1 放到-01; 放到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 精力 :quant None; None; 放到-01 :goal None; None; None :op1 推广-01; 推广-01 :ARG0 person; None :op2 普及-01; 普及-01 :ARG0 person ... (23 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: and; and :op1 担任-01; 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 担任-01 :ARG1 and; and; and :op1 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op4 "（"; name :op5 "音乐" ... (37 more)
  you have, the gold does not: consecutive; consecutive :op1 担任-01; 担任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 担任-01 :ARG1 None; None; None :op1 执委; have-org-role-91 :ARG1 person; None :op2 主任; 主任 :mod None; None; 担任-01 :mod 还 ... (26 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and; and :op1 identity-91; 教授 :mod 兼职; 兼职; 教授 :place 大学; 大学 :unit 所; 所; 大学 :example and; and; and :op1 school; school; school :name name; name :op1 "北京"; name :op2 "大学" ... (35 more)
  you have, the gold does not: s25and; s25and :mod 此外; 此外; s25and :op1 identity-91; 教授 :mod None; None; have-org-role-91 :ARG3 教授; have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 大学; 大学 :quant None; None; 大学 :unit None; None ... (14 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity :unit 届; 届; 政协 :mod 全国; 全国; 参政-01 :aspect activity; 连任-01 :aspect state
  you have, the gold does not: 委员 :ord ordinal-entity; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 连任-01 :ARG1 委员; 委员; have-org-role-91 :ARG3 委员; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提案-01 :aspect performance; 当选-01 :ARG0 individual-person; 当选-01 :ARG1 委员; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 当选-01 :aspect performance
  you have, the gold does not: 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 提出-01 :mod 都; 都; 提出-01 :place 会议; 会议; 会议 :mod political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协" ... (9 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 出现-01 :ARG0 使用-01; 使用-01; 使用-01 :ARG1 国歌; 使用-01 :aspect performance; 乱象 :quant 一些; 一些; 乱象 :example and; and; and :op1 改变-01; 改变-01 :ARG1 and ... (31 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 乱象 :quant None; None; 乱象 :example None; None; None :op1 改变-01; 改变-01 :quote 表示-01; 改变-01 :manner None; None; 改变-01 :ARG1 None; None :op1 速度 ... (17 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 人 :quant 一些; 一些; 作出-01 :ARG1 行为; 行为; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至 ... (16 more)
  you have, the gold does not: 人 :quant None; None; 人 :mod None; None; 作出-01 :ARG1 None; None; None :op1 尊重-01; 尊重-01; 尊重-01 :polarity -; 尊重-01 :ARG1 国歌; None :op2 亵渎-01; 亵渎-01; 亵渎-01 :ARG1 国歌; None :op3 侮辱-01 ... (13 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: and; and :op1 经历-01; 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; 版本 :mod 乐谱; 乐谱; have-mod-91 :ARG1 统一; 统一 ... (13 more)
  you have, the gold does not: s30and; s30and :op1 经历-01; 变动 :quant None; None; 经历-01 :temporal 历史; s30and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 版本 :mod None; None; 统一-01 :polarity -; 统一-01 :aspect state; s30and :op3 exist-91; 方面 :topic None ... (6 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; 看到-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位; 音乐家 :quant 1; 音乐家 :mod 老; 老 ... (42 more)
  you have, the gold does not: consecutive; consecutive :op1 提交-01; 草案 :topic None; None; None :name name; government-organization :mod 初审; 初审; consecutive :op2 看到-01; 看到-01 :ARG1 音乐家; 音乐家 :mod None; None; 音乐家 :age None; None; None :op1 temporal-quantity ... (30 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 意识 :mod 教育; 教育; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 存在-01 :temporal 当时; 存在-01 :aspect state ... (2 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 表示-01 :mod 还; 还; 发表-01 :ARG0 person; 表示-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 意识; 意识 :poss 国歌; 意识 :mod None; None; exist-91 :ARG2 问题 ... (5 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 保护-01; 保护-01 :ARG0 法律; 法律 ... (25 more)
  you have, the gold does not: 必须-01 :ARG1 立法-01; 立法-01 :ARG0 individual-person; 立法-01 :affectee 国歌; 立法-01 :aspect performance; 必须-01 :aspect state; have-reason-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 identity-91; identity-91 :ARG2 and; and :op1 声音; 声音 :ord None; None; None :value 1 ... (5 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01; 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; and; and :op1 精神; 精神; 精神 :mod 民族; 民族; and :op2 情结 ... (22 more)
  you have, the gold does not: empty
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; ordinal-entity; ordinal-entity :value 12; ordinal-entity :unit 届; 届 ... (10 more)
  you have, the gold does not: 通过-01 :ARG0 government-organization; government-organization; government-organization :name name; 通过-01 :manner 表决-01; 表决-01 :ARG0 government-organization; 表决-01 :place 会议; 会议 :ord None; None; None :value 3; 会议 :mod None; None; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: 写下-01 :ARG1 感慨; 感慨; identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; exist-91 :ARG2 故事; 故事 :topic country; country; country :name name; name :op1 "中国" ... (22 more)
  you have, the gold does not: 写下-01 :ARG1 感慨-01; 感慨-01; 感慨-01 :ARG1 None; None; None :op1 None; None; None :ARG1 中; None :ARG2 故事; 故事 :mod None; None; None :op2 s36exist-91; s36exist-91; s36exist-91 :ARG1 中; s36exist-91 :ARG2 精神 ... (13 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; 呼吁-01 :ARG2 让-02; 孩子 :quant 更多; 更多; 艺术 :mod 管乐; 管乐; 喜欢-01 :aspect state; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上; 呼吁-01 :aspect performance
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 individual-person; 呼吁-02 :ARG1 让-02; 孩子 :quant None; None; 艺术 :mod None; None; 让-02 :mod 要; 要; 让-02 :aspect state; 呼吁-02 :mod 另外; 另外; 呼吁-02 :mod 曾; 曾 ... (5 more)
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and; and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 4 ... (14 more)
  you have, the gold does not: consecutive; consecutive :op1 获-01; 获-01; 获-01 :ARG0 individual-person; 获-01 :ARG1 award; name :op1 "第四届"; name :op2 "北京"; name :op3 "十大"; name :op4 "杰出"; name :op5 "青年"; 获-01 :temporal date-entity; 获-01 :aspect performance; consecutive :op2 评选-01; 评选-01 :ARG1 individual-person ... (7 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家; 名家; 名家 :mod 德艺双馨 ... (2 more)
  you have, the gold does not: 授予-01 :ARG0 armed-organization; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 授予-01 :ARG2 award; award; award :name name; name; name :op1 "德艺双馨"; name :op2 "的"; name :op3 "名师" ... (1 more)
Sentence 40: your graph is missing or cannot be read.
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)) ... (263 more)
  you have, the gold does not: (document-creation-time :before 考入-01(s1)); (考入-01(s1) :overlap 毕业-01(s1)); (document-creation-time :overlap 担任-01(s2)); (考入-01(s1) :after 担任-01(s2)); (author :full-affirmative 担任-01(s2)); (author :full-affirmative 担任-01(s2)); (individual-person(s1) :same-entity person(s2)); (document-creation-time :overlap 享受-01(s3)); (individual-person(s1) :same-entity person(s3)); (担任-01(s2) :after 担任-01(s4)); (author :full-affirmative 指挥-01(s4)); (individual-person(s1) :same-entity individual-person(s4)); (担任-01(s4) :after 当选-01(s5)); (当选-01(s5) :after 提出-01(s5)); (individual-person(s1) :same-entity person(s5)); (提出-01(s5) :after 出生-01(s6)); (individual-person(s1) :same-entity individual-person(s6)); (出生-01(s6) :after 参加-01(s7)); (individual-person(s1) :same-entity person(s7)); (参加-01(s7) :after 为主-01(s8)); (author :full-affirmative 摸索-01(s8)); (author :full-affirmative 尽显-01(s8)); (individual-person(s1) :same-entity person(s8)); (document-creation-time :before date-entity(s9)); (date-entity(s9) :overlap 虚报-01(s9)); (为主-01(s8) :after 虚报-01(s9)); (individual-person(s1) :same-entity individual-person(s9)); (虚报-01(s9) :after 录取-01(s10)) ... (87 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; 军衔; identity-91 :ARG1 军衔; implicit-predicate :aspect state; and :op1 university; university; university :name name ... (7 more)
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :aspect state; and :op1 school; school; school :name name; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name :op1 "解放军"; name :op2 "军乐团"
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长; consecutive :op5 团长; 团长 ... (8 more)
  you have, the gold does not: 任-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op2 任-01; 任-01; 任-01 :ARG0 individual-person; 任-01 :ARG1 总监 ... (5 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; identity-91 :ARG2 and; and; and :op1 委员; political-organization :ord and; and; and :op1 ordinal-entity; ordinal-entity :unit 届; 届 ... (20 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :ord ordinal-entity; and :op2 have-org-role-91; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-organization; 委员 :ord ordinal-entity; and :op3 have-org-role-91; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 association; association ... (19 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; 知名-01 :ARG0 individual-person; have-reason-91 :ARG2 担任-01; 担任-01 :ARG1 指挥; 指挥; 指挥 :mod 演奏-01; 演奏-01 :aspect performance; 指挥 :place 活动; 活动 :topic 庆典; 庆典 :mod 重大; 庆典 :mod 国家
  you have, the gold does not: 知名-01 :ARG1 individual-person; 知名-01 :cause 担任-01; 担任-01 :ARG1 指挥-01; 指挥-01; 指挥-01 :ARG0 individual-person; 指挥-01 :ARG1 演奏-01; 指挥-01 :place 活动; 活动 :mod 庆典; 活动 :mod 重大; 活动 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; 提出-01 :temporal 后; 后 :op1 当选-01 ... (21 more)
  you have, the gold does not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; 当选-01 :temporal 后; 后 :op1 date-entity; and :op2 提出-01; 提出-01 :ARG0 person ... (16 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 出生-01 :ARG0 individual-person; 成长-01 :ARG0 出生-01; 成长-01 :aspect performance
  you have, the gold does not: 出生-01 :ARG1 individual-person; 成长-01 :ARG1 individual-person; 成长-01 :aspect activity
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; between :op2 年级; 年级 ... (18 more)
  you have, the gold does not: 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 宣传队 :mod 学校; 参加-01 :temporal 年级; 年级 :mod 小学; 年级 :quant None; None; 参加-01 :aspect performance; 自学-01 :ARG0 person; 自学-01 :ARG1 and; and :op4 乐器; 演奏-01 :ARG0 person ... (7 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance ... (10 more)
  you have, the gold does not: and :op1 为主-01; and; 学习-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 学习-01 :temporal 幼年; 学习-01 :aspect activity; and :op2 了解-01; 了解-01; 了解-01 :ARG0 person; 了解-01 :ARG1 音乐; 了解-01 :aspect state; 为主-01 :ARG1 摸索-01 ... (10 more)
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: temporal-quantity :unit 岁; 岁; 报名-01 :ARG0 s9i2; s9i2; 报名-01 :purpose 参加-01; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程; 参加-01 :aspect performance
  you have, the gold does not: temporal-quantity :unit None; None; 报名-01 :ARG0 individual-person; 报名-01 :ARG1 参加-01; 参加-01 :ARG1 工程兵; 工程兵
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; and :op1 体检; 体检; 录取-01 :ARG1 individual-person; 录取-01 :reason 满-02; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 要求; 满-02 :aspect state
  you have, the gold does not: 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; and :op1 体检-01; 体检-01; 体检-01 :ARG0 person; 录取-01 :ARG1 person; 录取-01 :reason 要求-02; 要求-02; 要求-02 :ARG2 满-02; 满-02 :ARG0 person; 满-02 :ARG1 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01
  you have, the gold does not: and :op1 招生-01; 招生-01 :goal province; 招生-01 :temporal date-entity
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 体检-01 :aspect performance; temporal-quantity :quant 数; 数; temporal-quantity :unit 天; 天 ... (16 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :cause have-cause-91; have-cause-91; have-cause-91 :ARG1 exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; have-cause-91 :ARG2 咳嗽-01; but-91 :ARG2 接到-01; 接到-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG2 individual-person; 通知-01 :ARG1 让-02; 体检-01 :ARG0 individual-person ... (18 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; temporal-quantity :unit 岁; 岁; 满-02 :temporal 当时; 满-02 :aspect state; 通过-03 :ARG1 体检; 体检; 通过-03 :manner 顺利 ... (6 more)
  you have, the gold does not: and :op1 通过-03; 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; person :mod 满-02; temporal-quantity :unit None; None; 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 person; 通过-03 :temporal 当时; 通过-03 :mod 顺利; and :op2 考入-01 ... (4 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :ARG0 individual-person; 学习-01 :aspect process; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :mod 正式; 正式; 学习-01 :aspect activity; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 离开-01 :ARG0 individual-person; 离开-01 :aspect performance; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接触-01 :ARG1 乐器; 接触-01 :polarity -; 接触-01 :mod 完全; 完全; 接触-01 :temporal 之前; 离开-01 :ARG0 person; 接触-01 :aspect performance
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 军乐团; 军乐团; 进入-01 :aspect performance; 分配-01 :aspect performance
  you have, the gold does not: 分配-01 :ARG1 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 吹奏-01 :ARG1 单簧管; 分配-01 :ARG2 person; 进入-01 :ARG0 person; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "军乐团"
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity ... (36 more)
  you have, the gold does not: but-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; 学员 :possessor armed-organization; exist-91 :ARG2 时间; 时间 :mod 专业; 时间 :duration temporal-quantity; temporal-quantity :quant None; None; temporal-quantity :unit None; None; temporal-quantity :mod 不到; 不到; exist-91 :temporal 每天 ... (31 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 要领 :mod 乐器; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 要领 :possessor 乐器; 掌握-01 :reason 凭借-01; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive; consecutive :op1 脱颖而出-01; 脱颖而出-01 :ARG0 individual-person; 脱颖而出-01 :ARG1 考核; 考核; 考核 :temporal 之后; consecutive :op2 进入-01; 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 学习-01 :aspect process; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: and; and :op1 脱颖而出-01; 脱颖而出-01 :ARG1 individual-person; 脱颖而出-01 :temporal 中; 中; 中 :op1 考核-01; 考核-01; 考核-01 :temporal 之后; and :op2 进入-01; 阶段 :mod 学习-01; 学习-01 :ARG1 院校; 院校 :mod and; and; and :op1 正规 ... (3 more)
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; have-org-role-91 :ARG3 演奏员; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity; consecutive :op2 出任-01; have-org-role-91 ... (14 more)
  you have, the gold does not: and :op1 任-01; and; 队长 :mod 乐队; 任-01 :duration 间; 间; 间 :op1 date-entity; 间 :op2 date-entity; and :op2 出任-01; have-org-role-91 :ARG1 individual-person; 出任-01 :aspect performance; and :op3 担任-01; 担任-01 :polarity -; 担任-01 :temporal 至
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; consecutive :op2 推举-01; 推举-01 :ARG1 implicit-argument; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-01; 自办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; name; and :op2 推举-01; 推举-01 :ARG1 individual-person; 主席 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; have-org-role-91 :ARG3 主席; have-org-role-91 ... (2 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG0 implicit-argument; implicit-argument
  you have, the gold does not: 举办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; name
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; 举办-01 :ARG0 individual-person; 普及-01 :cause 讲座; 普及-01; 普及-01 :ARG0 individual-person ... (26 more)
  you have, the gold does not: 放到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 精力 :quant None; None; 管乐; 放到-01 :mod 将; 将; 放到-01 :temporal 后; 举办-01 :ARG0 person; 讲座 :mod 音乐; 讲座 :mod 普及; 普及 ... (13 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: and :op1 担任-01; 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 担任-01 :ARG1 and; and; and :op1 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op4 "（"; name :op5 "音乐"; name :op6 "专业" ... (25 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; have-org-role-91 :ARG2 organization; organization; organization :name name; and :op2 have-org-role-91; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; and :op3 担任-01; 担任-01 :ARG0 person; have-org-role-91 :ARG1 person ... (24 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: 教授 :place 大学; 大学 :unit 所; 所; 大学 :example and; and :op1 school; and :op2 school; school; school :name name; school; school :name name; and :op4 等; 等; 大学 :quant 十余; 十余 ... (6 more)
  you have, the gold does not: 教授 :place and; and :op1 university; university; university :name name; and :op2 university; university; university :name name; and :op4 大学; 大学 :quant None; None; 大学 :unit None; None; 策划-01 :ARG1 and; and :op4 活动 ... (1 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity :unit 届; 届; 政协 :mod 全国; 全国; consecutive :op2 进入-01; 进入-01 :purpose 参政-01; consecutive :op3 连任-01; 连任-01 :aspect state
  you have, the gold does not: and; and :op1 当选-01; 委员 :ord ordinal-entity; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; and :op2 进入-01; and :op3 参政-01; and :op4 连任-01; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提案-01 :aspect performance; temporal-quantity :quant 10; temporal-quantity :unit 年; 年; 提出-01 :temporal 后; 后 :op1 当选-01; 当选-01 :ARG0 individual-person; have-org-role-91 :ARG2 政协 ... (2 more)
  you have, the gold does not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 当选-01 :temporal 后 ... (14 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 出现-01 :ARG0 使用-01; 使用-01 :aspect performance; 乱象 :quant 一些; 一些; 改变-01 :ARG1 and; and :op1 速度; 速度 :mod 国歌; and :op2 情绪; 情绪; 情绪 :mod 国歌 ... (25 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 乱象 :quant None; None; 乱象 :topic 使用-01; 改变-01 :ARG1 速度; 速度 :possessor 国歌; 国歌; 改变-01 :quote 表示-01; and :op2 嬉笑-01; 嬉笑-01; 嬉笑-01 :temporal 演唱-01 ... (17 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 人 :quant 一些; 一些; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至; 甚至; 行为 :example 篡改-01 ... (9 more)
  you have, the gold does not: 人 :quant None; None; 人 :mod 还; 还; 行为 :mod and; and :op1 不尊重-01; 不尊重-01; 不尊重-01 :ARG1 国歌; and :op2 亵渎-01; 亵渎-01; 亵渎-01 :ARG1 国歌; and :op3 侮辱-01; 侮辱-01; 侮辱-01 :ARG1 国歌 ... (7 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; 方面 :example and; and :op3 等; 等 ... (1 more)
  you have, the gold does not: 变动 :quant None; None; 经历-01 :temporal 上; 上; 上 :op1 历史; and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state; 方面 :mod and; 唱奏
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 发现-01; 发现-01 :ARG0 音乐家; 音乐家; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位; 音乐家 :quant 1; 音乐家 :mod 老; 老 ... (45 more)
  you have, the gold does not: 新闻 :topic 错误; 错误 :quant None; None; 错误 :unit None; None; 版本 :ARG1 错误; 版本 :mod 国歌; 报道-01 :ARG1 新闻; 报道-01 :ARG1 引用-01; 引用-01 :ARG0 媒体; 草案 :mod 国歌法; 国歌法; 提交-01 :ARG2 初审; 初审 ... (10 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 存在-01 :temporal 当时; 存在-01 :aspect state; 发表-01 :ARG0 individual-person; 发表-01 :aspect performance ... (1 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 表示-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 意识; 意识 :possessor 国歌; exist-91 :ARG2 问题; exist-91 :temporal 当时; exist-91 :mod 也; exist-91 :quote 表示-01; exist-91 :aspect state; 发表-01 :ARG0 person ... (3 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 保护-01 ... (19 more)
  you have, the gold does not: consecutive; consecutive :op1 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 identity-91; identity-91 :ARG2 and; and :op1 声音; 声音 :possessor 国家; and :op2 标志; 标志 :possessor 声音; 声音 :possessor 国家; 认为-01 :reason thing; 认为-01 :aspect state; consecutive :op2 必须-01 ... (5 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 主义 :topic 爱国; 故事 :topic country; country; country :name name; name; name :op1 "中国"; 渗透-01 :ARG0 and ... (5 more)
  you have, the gold does not: 希望-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG0 渗透-01; 渗透-01 :place 中; 中; 中 :op1 国歌; 反映-01 :ARG1 and; 主义 :mod 爱国; 故事 :mod 中国; 中国 ... (5 more)
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; ordinal-entity; ordinal-entity :value 12; ordinal-entity :unit 届; 届; 表决-01 :ARG1 通过-01; 表决-01 :temporal date-entity ... (5 more)
  you have, the gold does not: 通过-01 :ARG0 会议; 会议 :mod 全体; 会议 :mod government-organization; government-organization; government-organization :name name; 通过-01 :manner 表决-01; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; 故事 :topic country; country; country :name name; name; name :op1 "中国"; exist-91 :aspect state; exist-91 :aspect state; 立法-01 :temporal 终于; 终于; 立法-01 :aspect performance; 喝彩-01 :aspect performance ... (7 more)
  you have, the gold does not: and :ARG1 感慨; 故事 :mod 中国; 中国; exist-91 :quote 写下-01; 中; 中 :op1 国歌; exist-91 :quote 写下-01; 喝彩-01 :ARG0 person; 国歌; 喝彩-01 :quote 写下-01; 通过-01 :ARG1 law; law; 写下-01 :mod 也; 也
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; 呼吁-01 :ARG2 让-02; 孩子 :quant 更多; 更多; 喜欢-01 :aspect state; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上; 呼吁-01 :aspect performance
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 individual-person; 呼吁-02 :ARG1 让-02; 孩子 :quant None; None; 让-02 :mod 要; 要; 让-02 :aspect state; 呼吁-02 :place 会议; 会议; 呼吁-02 :mod 另外; 另外; 呼吁-02 :mod 曾; 曾 ... (1 more)
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 4; 评为-01 :aspect performance ... (8 more)
  you have, the gold does not: and :op1 评选-01; 评选-01 :ARG1 award; name :op1 "第四届"; name :op2 "北京"; name :op3 "十大"; name :op4 "杰出"; name :op5 "青年"; 评选-01 :temporal date-entity; 评选-01; 人物 :mod 音乐; 人物 :mod 中国; 中国; 评选-01 :ARG2 individual-person; 评选-01 :temporal date-entity ... (1 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家; 名家; 名家 :mod 德艺双馨 ... (2 more)
  you have, the gold does not: 授予-01 :ARG0 armed-organization; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 award; award; award :name name; name; name :op1 "德艺双馨"; name :op2 "的"; name :op3 "名师"; name :op4 "名家"; 授予-01 :ARG2 individual-person; individual-person; individual-person :name name ... (2 more)
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 军中 ... (69 more)
  you have, the gold does not: and :op1 出版-01; and :op2 评价-01; 评价-01; 评价-01 :ARG0 newspaper; 评价-01 :ARG1 individual-person; 评价-01 :manner 为题-01; 为题-01; 为题-01 :ARG1 publication; publication; publication :name name; name; name :op1 "军中"; name :op2 "第一"; name :op3 "青年" ... (26 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative 毕业-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (author :full-affirmative 担任-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)) ... (309 more)
  you have, the gold does not: (document-creation-time :before 考入-01(s1)); (present-reference :overlap identity-91(s1)); (考入-01(s1) :after 任-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (任-01(s2) :after 享受-01(s3)); (individual-person(s2) :same-entity person(s3)); (享受-01(s3) :after 知名-01(s4)); (person(s3) :same-entity individual-person(s4)); (知名-01(s4) :after 提出-01(s5)); (individual-person(s4) :same-entity person(s5)); (document-creation-time :before 出生-01(s6)); (提出-01(s5) :after 出生-01(s6)); (person(s5) :same-entity individual-person(s6)); (出生-01(s6) :after 参加-01(s7)); (individual-person(s6) :same-entity person(s7)); (参加-01(s7) :after 尽显-01(s8)); (author :full-affirmative 尽显-01(s8)); (person(s7) :same-entity person(s8)); (尽显-01(s8) :after 虚报-01(s9)); (date-entity(s9) :overlap 虚报-01(s9)); (person(s8) :same-entity individual-person(s9)); (虚报-01(s9) :after 录取-01(s10)); (individual-person(s9) :same-entity person(s10)); (录取-01(s10) :after 招生-01(s11)); (date-entity(s11) :overlap 招生-01(s11)); (招生-01(s11) :after 入选-01(s12)); (person(s10) :same-entity individual-person(s12)); (入选-01(s12) :after 通过-03(s13)) ... (58 more)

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
