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
- Reported speech: the content of 表示 / 称 / 声称 / 说 / 宣布 / 声明 / 告诉 / 写道 / 道 / 报道 / 指 is :ARG1 of the reporting verb, nested inside it. In NEWS reports (docs 15 and 17) the gold puts `:quote <reporting-event variable>` on every event inside the content: e.g. (宣布-01 :ARG1 (举行-01 … :quote s42x)). Content attributed to a document with no reporting verb (据 照片 显示, 被 认为) → `:quote (sNi / implicit-predicate)` on the root and on its events. In biographies and encyclopedia articles (t0005: 他 在 会上 表示 …, 写下 感慨) the gold wrote NO :quote. Never put :quote on events under 指出 / 建议 / 强调 / 提醒 / 呼吁 / 要求.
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
- Chain every other event of the sentence: (main :overlap e), (main :after earlier), (main :before later). Do NOT link a sentence's main event to the previous sentence (only narrated fiction plots do that); give it its own document-creation-time or date-entity parent.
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
- News reports, encyclopedia / Wikipedia-style articles AND BIOGRAPHIES of real people (anything that is not a narrated fiction plot): give the main event of EVERY sentence its own (document-creation-time :before e), or (date-entity :overlap e) when the sentence has a date, and chain only events inside the same sentence. NEVER write a triple that links two different sentences (s1x :after s2y, s5f :after s6st …): the t0005, t0013, t0015, t0016, t0017 and t0018 golds have none. Both runs of the t0005 biography (于海) chained s1→s2→…→s40 and lost every one of those triples. Before writing a temporal triple, check that both of its variables carry the same sentence number (or that one end is a constant).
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
- have-org-role-91 never gets :ARG1 in the gold: write (委员 :ARG3-of (sNh / have-org-role-91 :ARG2 org)) and leave the holder implicit. 他 (也) 是 TITLE1 、 TITLE2 … → (identity-91 :ARG1 他 :ARG2 (and :op1 (委员 :ARG3-of (have-org-role-91 :ARG2 org1)) :op2 (主席 :ARG3-of …))), never have-org-role-91 nodes as ops of the root. 第十一届 、 十二届 全国 政协 委员 → the ordinals go on the organization: (political-organization "全国" "政协" :ord (and :op1 (ordinal-entity :value 11 :unit (届)) :op2 (ordinal-entity :value 12 :unit (届)))). 首任 主席 → (主席 :mod (首任)).
- A clause whose subject is left out (a biography line such as 1990 年 … 任 X 团长; 2004 年 自办 …; 翌年 举办 …; 2011 年 被 … 授予 …) → its argument is (sNi / implicit-argument), linked by :same-entity to the previous mention. Do not fill in a person or the name (t0005 gold, 4 sentences).
- X 因 Y 而 Z (Z happens because of Y, a non-physical reason: 因 曾 担任 … 而 知名) → (have-reason-91 :ARG1 Z :ARG2 Y) as the root, as in the t0005 gold. Never :cause here.
- Quantity and unit leaves are where bare nodes still slip in: `:quant (s7q / 一些)`, `:quant (s23q / 更多)`, `:quant (s30q / 几) :unit (s30u / 次)`, `:quant (s31q / 几十) :unit (s31u / 处)`, `:unit (s9u / 岁)`, `:unit (s27u / 年)`. A re-entrancy is the bare variable with no parenthesis: `:op1 s31b`, never `(s31b)`. A two-token modifier is a chain: (情结 :mod (s34z / 主义 :topic (s34a / 爱国))), never (爱国 主义). Run 1 of t0005 lost sentences 34 and 40 this way, and run 2 left every quant and unit bare.
- Senses and forms from t0005: 呼吁 + an action → (呼吁-01 :ARG0 x :ARG2 action), 呼吁-02 only for a bare appeal; 获评 为 / 被 评为 → (评为-01 :ARG1 person :ARG2 title); 第四届 X 奖 → (award :name (…without 第四届) :ord (ordinal-entity :value 4 :unit (届))); a quoted honorific (“德艺双馨 的 名师 名家”) → plain nouns (and :op1 (名师 :mod (德艺双馨)) :op2 (名家 …)), not an award; 连续 N 年 都 V (every year) → V :aspect habitual :frequency (连续); 表决 通过 X → (表决-01 :ARG0 meeting :ARG1 (通过-01 :ARG1 X)). Sequential clauses of a life story (考入 … ， 才 开始 …; 当选 … ， 进入 政界 … ， 连任) → consecutive, not and.

## Edits so far (most recent last)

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
- applied modify: This sub-point told the annotator to chain across sentences, against the gold and the later rule
- applied modify: Both t0005 runs chained the sentences of a biography
- applied add: Both t0005 runs added :ARG1 to about 15 org roles and misbuilt the list of titles
- applied add: The runs filled in person or 于海 where the gold had implicit-argument
- applied add: Both runs wrote :cause for 因…而知名
- applied modify: The t0005 biography gold has no :quote; the runs added it everywhere
- applied add: Bare quant/unit leaves and malformed nodes in both t0005 runs
- applied add: Recurring sense and structure misses in both t0005 runs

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

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / show :name (s1n / name :op1 "天桥" :op2 "骄子" :op3 "第十一季"))
        :ARG2 (s1j / 节目 :mod (s1m / 竞赛 :mod (s1r / 实境)) :topic (s1d / 设计 :mod (s1f / 时装)))
        :aspect state)
    :op2 (s1b / 首播-01
        :ARG0 (s1u / country :name (s1un / name :op1 "美国"))
        :ARG1 s1p
        :temporal (s1dt / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有别于-00 :ARG1 (s2s / 本季) :ARG2 (s2e / 季 :mod (以往) :quant (各)) :aspect state)
    :op2 (s2i / identity-91 :ARG1 s2s :ARG2 (s2t / 赛季 :mod (团体)) :aspect state)
    :op3 (s2p / 进行-04
        :ARG0 (s2c / 挑战赛 :quant (所有))
        :manner (s2f / 形式 :ARG1-of (s2j / identity-91 :ARG2 (s2q / 队制)))
        :mod (s2d / 都)
        :mod (s2h / 会)
        :aspect process))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人 :temporal (本季))
        :ARG2 (s3tm / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3q / identity-91 :ARG2 (s3m / 名模 :mod (超级))))
        :mod (s3t / 同样)
        :aspect state)
    :op2 (s3v / 担任-01
        :ARG0 s3tm
        :ARG1 (s3r / 评审 :mod (常座))
        :companion (s3c / 总监
            :place (s3mag / magazine :name (s3mn / name :op1 "美丽佳人"))
            :mod (s3ed / 专栏 :mod (时尚)))
        :mod (s3hu / 会)
        :aspect process)
    :op3 (s3b / 取代-01
        :ARG1 (s3ms / individual-person :name (s3mn2 / name :op1 "迈可·寇斯"))
        :ARG2 (s3d / 设计师)
        :temporal (s3qq / 起 :op1 (s3bn / 本季))
        :place (s3pos / 位置 :mod (s3r2 / 评审 :mod (常座)))
        :mod (s3hw / 会)
        :aspect process)
    :op4 (s3g / identity-91
        :ARG1 (s3tim / individual-person :name (s3tn / name :op1 "提姆·冈恩"))
        :ARG2 (s3k / 顾问 :mod (指导) :possessor (s3d2 / 设计师))
        :mod (s3que / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4c / 争取-01
    :ARG0 (s4d / 设计师 :quant 16 :unit (位))
    :ARG1 (s4t / 头衔 :mod (s4ch / 冠军))
    :temporal (s4bn / 本季)
    :aspect activity)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5g / 得到-01
        :ARG0 (s5w / 设计师 :mod (冠军))
        :ARG1 (s5l / and
            :op1 (s5x / 专访 :mod (特别) :place (s5nb / 内页 :part-of (s5mag / magazine :name (s5mn / name :op1 "美丽佳人"))))
            :op2 (s5car / car-make :name (s5cn / name :op1 "Lexus" :op2 "GS") :quant 1 :unit (辆) :mod (s5yr / 型 :temporal (s5yd / date-entity :year 2013)))
            :op3 (s5k / 科技
                :ARG1-of (s5p1 / 提供-01 :ARG0 (s5hp / company :name (s5hpn / name :op1 "惠普公司")))
                :ARG1-of (s5v / have-value-91 :ARG2 (s5mq / monetary-quantity :quant 50000 :unit (美元))))
            :op4 (s5e / 设备 :ARG1-of s5p1)
            :op5 (s5cy / 创业金 :quant 100000 :unit (美元) :ARG1-of (s5p2 / 提供-01 :ARG0 (s5ol / company :name (s5oln / name :op1 "欧莱雅")))))
        :mod (s5kk / 可)
        :aspect process)
    :op2 (s5ob / 获得-01
        :ARG0 s5w
        :ARG1 (s5oc / 机会
            :topic (s5sell / 销售-01
                :place (s5rt / company :name (s5rtn / name :op1 "罗德与泰勒"))
                :ARG1 (s5cl / 成衣 :ARG1-of (s5dz / 设计-01 :ARG0 s5w))))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m / 模特儿 :ARG0-of (s6ws / 胜出-01 :companion (s6w / 设计师 :mod (冠军))))
    :ARG1 (s6l / and
        :op1 (s6c / 机会 :topic (s6pub / 刊登-01 :ARG0 (s6mag / magazine :name (s6mn / name :op1 "美丽佳人")) :ARG1 s6m))
        :op2 (s6mq / monetary-quantity :quant 25000 :unit (美元) :ARG1-of (s6p / 提供-01 :ARG0 (s6ol / company :name (s6oln / name :op1 "欧莱雅")))))
    :mod (s6bi / 并)
    :mod (s6hu2 / 会)
    :aspect process)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 来到-01
        :ARG1 (s7d / 设计师 :quant 16 :unit (位))
        :goal (s7ny / city :name (s7nn / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7t / 告知-01
        :ARG1 (s7i / identity-91 :ARG1 (s7bs / 本季) :ARG2 (s7ts / 赛季 :mod (团体)))
        :ARG2 s7d
        :aspect performance)
    :op3 (s7b / 分为-01
        :ARG0 (s7pg / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队 :quant 2)
        :temporal (s7x / 事先)
        :mod (s7bi / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8s / 须-01
    :ARG0 (s8d / 设计师 :quant (每位) :place (s8c / 挑战 :mod (本次)))
    :ARG1 (s8y / 为-02
        :ARG0 (s8nyc / city :name (s8nn / name :op1 "纽约"))
        :ARG1 (s8l / 灵感)
        :purpose (s8e / 设计-01
            :ARG0 s8d
            :ARG1 (s8f / 时装 :quant 1 :unit (款)
                :ARG0-of (s8g / 代表-01
                    :mod (s8nen / 能够)
                    :ARG1 (s8h / 风格 :possessor s8d)))
            :aspect process))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师 :quant (每队))
        :ARG2 (s9and / and
            :op1 (s9b / 预算 :ARG1-of (s9i / identity-91 :ARG2 (s9mq / monetary-quantity :quant 1000 :unit (美元))))
            :op2 (s9t / 时间 :ARG1-of (s9i2 / identity-91 :ARG2 (s9tq / temporal-quantity :quant 1 :unit (天)))))
        :purpose (s9c / 完成-01 :ARG0 s9d :ARG1 (s9w / 作品))
        :mod (s9hu / 会)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9wy / 优胜者)
        :ARG1 (s9x / 权 :mod (s9ex / 豁免-01 :ARG1 (s9el / 淘汰-01 :place (s9ch / 挑战 :mod (下一场)))))
        :mod (s9hv / 会)
        :aspect process))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10y / 须-01
        :ARG0 (s10d0 / 设计师 :quant (每队))
        :ARG1 (s10d / 设计-01
            :ARG0 s10d0
            :ARG1 (s10c / 制服 :quant 5 :unit (款) :mod (工作)
                :ARG0-of (s10k / 包含-01
                    :ARG1 (and
                        :op1 (s10w1 / 服 :mod (侍应) :mod (男))
                        :op2 (s10w2 / 服 :mod (侍应) :mod (女))
                        :op3 (s10w3 / 服 :mod (球童)))))
            :affectee (s10club / 俱乐部 :mod (乒乓) :mod (社交)
                :ARG1-of (s10cb / 创办-01
                    :ARG0 (s10su / individual-person
                        :name (s10sn / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10id / identity-91 :ARG2 (s10yy / 演员 :mod (知名))))))
            :aspect process)
        :aspect state)
    :op2 (s10h / 采用-01
        :ARG0 (s10c2 / 挑战 :mod (本次))
        :ARG1 (and
            :op1 (s10f / 模特儿 :quant 3 :unit (名) :mod (女))
            :op2 (s10m / 模特儿 :quant 2 :unit (名) :mod (男)))
        :mod (s10bi / 并)
        :mod (s10hu / 会)
        :aspect process))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师 :quant (每队))
        :ARG2 (s11and / and
            :op1 (s11b / 预算 :ARG1-of (s11i / identity-91 :ARG2 (s11mq / monetary-quantity :quant 500 :unit (美元))))
            :op2 (s11t / 时间 :ARG1-of (s11i2 / identity-91 :ARG2 (s11tq / temporal-quantity :quant 1 :unit (天)))))
        :purpose (s11c / 完成-01 :ARG0 s11d :ARG1 (s11w / 作品))
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11wy / 优胜者)
        :ARG1 (s11x / 权 :mod (s11ex / 豁免-01 :ARG1 (s11el / 淘汰-01 :place (s11ch / 挑战 :mod (下一场)))))
        :mod (s11bz / 不仅)
        :mod (s11hu / 会)
        :aspect process)
    :op3 (s11z / 作为-02
        :ARG0 (s11sd / 设计 :mod (优胜) :possessor s11wy)
        :ARG1 (s11u / 制服 :mod (工作) :possessor (s11sp / company :name (s11spn / name :op1 "SPiN")))
        :mod (s11bi / 并)
        :mod (s11hv / 会)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12v / 须-01
        :ARG0 (s12d / 设计师 :quant (两队))
        :ARG1 (s12e / 设计-01
            :ARG0 s12d
            :affectee (s12h / individual-person :name (s12hn / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
            :ARG1 (s12g / 礼服 :quant 2 :unit (款)
                :purpose (s12p / 宣传-01
                    :ARG1 (s12pb / product :name (s12pn / name :op1 "Surprise") :mod (香水) :possessor s12h))))
        :aspect state)
    :op2 (s12v2 / 须-01
        :ARG0 (s12d2 / 设计师 :quant (每队))
        :ARG1 (s12e2 / 设计-01
            :ARG0 s12d2
            :ARG1 (and
                :op1 (s12g2 / 礼服 :quant 4 :unit (款)
                    :purpose (s12sh / 拍摄-01 :ARG1 (s12ad / 广告 :mod (电视))))
                :op2 (s12g3 / 礼服 :quant 2 :unit (款)
                    :purpose (s12at / 出席-01 :ARG1 (s12pr / 发布会 :mod (香水)))))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13d / 设计师 :quant (每队))
        :ARG2 (s13and / and
            :op1 (s13b / 预算 :ARG1-of (s13i / identity-91 :ARG2 (s13mq / monetary-quantity :quant 1200 :unit (美元))))
            :op2 (s13t / 时间 :ARG1-of (s13i2 / identity-91 :ARG2 (s13tq / temporal-quantity :quant 1 :unit (天)))))
        :purpose (s13c / 完成-01 :ARG0 s13d :ARG1 (s13w / 作品))
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13win / 设计师 :quant (两位) :mod (优胜))
        :ARG1 (s13x / 权 :mod (s13ex / 豁免-01 :ARG1 (s13el / 淘汰-01 :place (s13ch / 挑战 :mod (下一场)))))
        :mod (s13bz / 不仅)
        :mod (s13hu / 会)
        :aspect process)
    :op3 (s13wr / 穿-01
        :ARG0 (s13hd / individual-person :name (s13hn / name :op1 "海迪"))
        :ARG1 (s13dz / 设计 :quant 2 :unit (款) :mod (优胜))
        :purpose (and
            :op1 (s13sh / 拍摄-01 :ARG1 (s13ad / 广告 :mod (电视)))
            :op2 (s13at / 出席-01 :ARG1 (s13pr / 发布会 :mod (香水))))
        :mod (s13bi / 并)
        :mod (s13fb / 分别)
        :mod (s13hv / 会)
        :aspect process))

# ::snt 14
# sentence level graph:
(s14v / 须-01
    :ARG0 (s14d / 设计师 :quant (每队))
    :ARG1 (s14w / 作为-01
        :ARG1 (s14and / and :op1 (s14f / 花) :op2 (s14m / 素材 :mod (五金)))
        :ARG2 (s14mt / 材料 :place (s14c / 挑战 :mod (本次)))
        :purpose (s14e / 设计-01
            :ARG0 s14d
            :ARG1 (s14x / 系列 :quant 1 :unit (个)
                :ARG0-of (s14g / 包含-01 :ARG1 (s14y / 设计 :quant 6 :unit (款))))))
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师 :quant (每队))
        :ARG2 (s15and / and
            :op1 (s15b / 预算 :ARG1-of (s15i / identity-91 :ARG2 (s15mq / monetary-quantity :quant 2500 :unit (美元))))
            :op2 (s15t / 时间 :ARG1-of (s15i2 / identity-91 :ARG2 (s15tq / temporal-quantity :quant 2 :unit (天)))))
        :purpose (s15c / 完成-01 :ARG0 s15d :ARG1 (s15w / 作品))
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15wy / 优胜者)
        :ARG1 (s15x / 权 :mod (s15ex / 豁免-01 :ARG1 (s15el / 淘汰-01 :place (s15ch / 挑战 :mod (下一场)))))
        :mod (s15hu / 会)
        :aspect process))

# ::snt 16
# sentence level graph:
(consecutive
    :op1 (s16a / 选择-01
        :ARG0 (s16d / 设计师
            :mod (s16tm / team :name (s16tmn / name :op1 "梦之队"))
            :place (s16ch / 挑战 :mod (本次)))
        :ARG1 (s16m / 队员 :quant 2 :unit (名)
            :possessor (s16pt / team :name (s16ptn / name :op1 "保持真我队")))
        :purpose (s16j / 加入-01 :ARG0 s16m :ARG1 s16tm)
        :reason (s16r / 关系 :topic (s16p / 人数 :mod (两队) :ARG1-of (s16q / 不均-01)))
        :mod (s16kk / 可)
        :aspect performance)
    :op2 (s16b / 选择-01
        :ARG0 s16tm
        :ARG1 (and
            :op1 (s16l / individual-person :name (s16ln / name :op1 "Layana"))
            :op2 (s16st / individual-person :name (s16stn / name :op1 "Stanley")))
        :mod (s16jg / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(consecutive
    :op1 (s17a / 选择-01
        :ARG0 (s17pt / team :name (s17ptn / name :op1 "保持真我队"))
        :ARG1 (s17m / 队员 :quant 1 :unit (名)
            :possessor (s17mt / team :name (s17mtn / name :op1 "梦之队")))
        :purpose (s17j / 加入-01 :ARG0 s17m :ARG1 s17pt)
        :mod (s17tg / 同样)
        :mod (s17bi / 并)
        :mod (s17kk / 可)
        :aspect performance)
    :op2 (s17b / 选择-01
        :ARG0 s17pt
        :ARG1 (s17mi / individual-person :name (s17min / name :op1 "Michelle"))
        :mod (s17jg / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18s / 须-01
    :ARG0 (s18r / 设计师 :mod (剩下) :quant 10)
    :ARG1 (s18w / 作为-01
        :ARG1 (s18t / 胶带)
        :ARG2 (s18m / 材料 :place (s18c / 挑战 :mod (本次)))
        :purpose (s18e / 设计-01
            :ARG0 s18r
            :ARG1 (s18l / 礼裙 :quant 1 :unit (款) :mod (毕业) :mod (晚会))
            :aspect process))
    :temporal (s18h / 后
        :op1 (s18x / 选择-01
            :ARG0 s18r
            :ARG1 (s18p / 拍档 :possessor s18r)
            :mod (s18cx / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师 :place (s19c / 挑战 :mod (本次)))
        :ARG2 (s19tm / 时间 :ARG0-of (s19bu / 不足-01 :ARG2 (s19tq / temporal-quantity :quant 1 :unit (天))))
        :purpose (s19cc / 完成-01 :ARG0 s19d :ARG1 (s19w / 作品))
        :aspect state)
    :op2 (s19f / 前往-01
        :ARG0 s19d
        :ARG1 (s19ev / 晚会 :mod (毕业) :possessor (s19sc / 学校 :quant (某)))
        :purpose (s19s / 展示-01
            :ARG0 s19d
            :ARG1 (s19dz / 设计 :possessor s19d)
            :ARG2 (s19hs / 高中生))
        :temporal (s19n / 晚上)
        :mod (s19gn / 更)
        :mod (s19hu / 会)
        :aspect process)
    :op3 (s19x / 选择-01
        :ARG0 s19hs
        :ARG1 (s19dz2 / 设计 :mod (心爱) :possessor s19hs)
        :manner (s19fg / 方式 :ARG1-of (identity-91 :ARG2 (s19vt / 投票-01 :ARG0 s19hs)))
        :mod (s19bi / 并)
        :mod (s19hv / 会)
        :aspect process))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20w / 优胜者 :place (s20c0 / 挑战 :mod (本次)))
    :ARG1 (s20x / 权 :mod (s20ex / 豁免-01
        :ARG1 (s20el / 淘汰-01
            :place (s20c / 挑战 :mod (下一场) :quant 1 :mod (最后) :temporal (s20t / 本季)))))
    :mod (s20hu / 会)
    :aspect process)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21s / 须-01
        :ARG0 (s21d / 设计师)
        :manner (s21m / 队 :quant 2 :unit (人))
        :ARG1 (s21fa / 为-02
            :ARG0 (s21mu / museum :name (s21mun / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21l / 灵感)
            :purpose (s21y / 运用-01
                :ARG0 s21d
                :ARG1 (s21sw / 软件
                    :ARG1-of (s21pv / 提供-01 :ARG0 (s21hp / company :name (s21hpn / name :op1 "惠普公司")))
                    :purpose (s21ds / 设计-01 :ARG0 s21d :ARG1 (s21cl / 布料 :mod (花纹)))))
            :aspect state)
        :aspect state)
    :op2 (s21u / 运用-01
        :ARG0 s21d
        :ARG1 s21cl
        :purpose (and
            :op1 (s21e1 / 设计-01 :ARG0 s21d :ARG1 (s21ts / 时装 :quant 1 :unit (款) :mod (前卫派)))
            :op2 (s21e2 / 设计-01 :ARG0 s21d :ARG1 (s21cy / 成衣 :quant 1 :unit (款))))
        :mod (s21bi / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22h / have-91
    :ARG1 (s22d / 设计师 :quant (每队))
    :ARG2 (s22and / and
        :op1 (s22b / 预算
            :ARG1-of (s22i / identity-91 :ARG2 (s22mq / monetary-quantity :quant 200 :unit (美元)))
            :purpose (s22bu / 购买-01 :ARG0 s22d :ARG1 (s22bl / 布料 :mod (其他))))
        :op2 (s22t / 时间 :ARG1-of (s22i2 / identity-91 :ARG2 (s22tq / temporal-quantity :quant 2 :unit (天)))))
    :purpose (s22c / 完成-01 :ARG0 s22d :ARG1 (s22w / 作品))
    :mod (s22bi / 并)
    :mod (s22hu / 会)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23w / 优胜者)
    :ARG1 (s23and / and
        :op1 (s23nb / 计算机 :mod (笔记本) :quant 1 :unit (部))
        :op2 (s23mq / monetary-quantity :quant 10000 :unit (美元)
            :ARG1-of (s23p / 提供-01 :ARG0 (s23hp / company :name (s23hpn / name :op1 "惠普公司")))))
    :mod (s23hu / 会)
    :aspect process)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24g / 告知-01
        :ARG2 (s24d / 设计师 :mod (剩下) :quant 5)
        :ARG1 (s24j / 进行-04
            :ARG0 (s24ct / 挑战 :quant (所有) :temporal (s24q / 起 :op1 (s24bc / 挑战 :mod (本次))))
            :manner (s24f / 形式 :ARG1-of (s24id0 / identity-91 :ARG2 (s24dz / 队制)))
            :polarity -
            :aspect process)
        :aspect performance)
    :ARG2 (and
        :op1 (s24xie / 协助-02
            :ARG0 (s24h / 助手 :mod (缝纫))
            :ARG1 s24d
            :ARG2 (s24wc / 完成-01 :ARG0 s24d :ARG1 (s24wk / 作品))
            :temporal (s24qq / 其后)
            :reason (s24id / identity-91 :ARG1 (s24bn / 本季) :ARG2 (s24ts / 赛季 :mod (团体)))
            :aspect process)
        :op2 (s24ii / identity-91
            :ARG1 s24h
            :ARG2 (s24d3 / 设计师 :ARG1-of (s24e / 淘汰-01 :temporal (s24zc / 早前)))
            :mod (s24que / 却)
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25s / 设计-01
        :ARG0 (s25d / 设计师 :place (s25c / 挑战 :mod (本次)))
        :affectee (s25mag / magazine :name (s25mn / name :op1 "美丽佳人"))
        :ARG1 (s25f / 时装 :quant 1 :unit (套) :mod (杂志) :mod (封面))
        :mod (s25yao / 要)
        :aspect process)
    :op2 (s25h / have-91
        :ARG1 (s25d2 / 设计师 :quant (每位))
        :ARG2 (s25and / and
            :op1 (s25b / 预算 :ARG1-of (s25i / identity-91 :ARG2 (s25mq / monetary-quantity :quant 250 :unit (美元))))
            :op2 (s25t / 时间 :ARG1-of (s25i2 / identity-91 :ARG2 (s25tq / temporal-quantity :quant 1 :unit (天)))))
        :purpose (s25c2 / 完成-01 :ARG0 s25d2 :ARG1 (s25w / 作品))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26c / 穿-01
        :ARG0 (s26j / individual-person :name (s26jn / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26w / 设计 :mod (优胜))
        :mod (s26hu / 会)
        :aspect process)
    :op2 (s26p / 刊载-01
        :ARG1 s26w
        :place (s26cov / 封面 :part-of (s26mag2 / magazine :name (s26mn2 / name :op1 "美丽佳人" :op2 "美国版")))
        :temporal (s26d / date-entity :year 2013 :month 5)
        :mod (s26bi / 并)
        :aspect process))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27s / 须-01
        :ARG0 (s27d / 设计师)
        :ARG1 (s27f / 前往-01
            :ARG0 s27d
            :companion (s27h / 助手 :mod (缝纫) :possessor s27d)
            :mod (s27bf / 分别)
            :goal (s27and / and
                :op1 (s27lo / city :name (s27lon / name :op1 "伦敦"))
                :op2 (s27pa / city :name (s27pan / name :op1 "巴黎"))
                :op3 (s27be / city :name (s27ben / name :op1 "柏林"))
                :op4 (s27bl / city :name (s27bln / name :op1 "巴塞罗那")))
            :aspect process)
        :aspect state)
    :op2 (s27x / 汲取-01 :ARG0 s27d :ARG1 (s27l / 灵感) :aspect performance)
    :op3 (s27dz / 设计-01
        :ARG0 s27d
        :ARG1 (s27sj / 时装 :quant 1 :unit (款) :mod (高级) :mod (定制))
        :aspect process))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28i / identity-91
        :ARG1 (s28c / 挑战 :mod (本次) :mod (同样))
        :ARG2 (s28z / 生死战
            :ARG1-of (s28u / 运用-01
                :ARG0 (s28mi / individual-person
                    :name (s28min / name :op1 "Michelle")
                    :ARG1-of (s28el / 淘汰-01
                        :mod (s28xian / 险)
                        :place (s28zh1 / 中 :op1 (s28pc / 挑战 :mod (上场)))))
                :ARG1 (s28m / 机会 :ord (ordinal-entity :value 2)
                    :ARG1-of (s28g / 给予-01 :ARG0 (s28j / 评审 :refer-number plural) :ARG2 s28mi)))))
        :aspect state)
    :op2 (s28sh / 须-01
        :ARG0 s28mi
        :mod (s28que / 却)
        :ARG1 (and
            :op1 (s28lw / 留-01 :ARG0 s28mi :ARG1 (s28ny / city :name (s28nyn / name :op1 "纽约市")))
            :op2 (s28zh / 找寻-01 :ARG0 s28mi :ARG1 (s28lg / 灵感)))
        :aspect state))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG1 (s29d / 设计师 :quant (每位))
    :ARG2 (s29and / and
        :op1 (s29b / 预算 :ARG1-of (s29i / identity-91 :ARG2 (s29mq / monetary-quantity :quant 1000 :unit (美元))))
        :op2 (s29t / 时间 :ARG1-of (s29i2 / identity-91 :ARG2 (s29tq / temporal-quantity :quant 2 :unit (天)))))
    :purpose (s29c / 完成-01 :ARG0 s29d :ARG1 (s29w / 作品))
    :mod (s29hu / 会)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / identity-91
        :ARG1 (s30c / 挑战 :mod (本次) :mod (同样))
        :ARG2 (s30c2 / 挑战 :mod (最后) :quant 1 :unit (场) :temporal (s30t / 本季))
        :aspect state)
    :op2 (s30x / 选出-01
        :ARG0 (s30ev / 评审 :refer-number plural)
        :ARG1 (s30d / 设计师 :ARG0-of (s30j / 晋身-00 :mod (s30nen / 能够) :ARG2 (s30sw / 时装周)))
        :place (s30pl / 中 :op1 (s30c3 / 挑战 :mod (本次)))
        :mod (s30bi / 并)
        :mod (s30hu / 会)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31s / 须-01
        :ARG0 (s31d0 / 设计师 :mod (剩下) :quant 4)
        :ARG1 (s31y / 运用-01
            :ARG0 s31d0
            :ARG1 (s31bu / 预算 :ARG1-of (s31i / identity-91 :ARG2 (s31mq / monetary-quantity :quant 10000 :unit (美元))))
            :purpose (s31dg / 设计-01
                :ARG0 s31d0
                :ARG1 (s31xl / 系列 :quant 1 :unit (个) :mod (秋装)
                    :ARG0-of (s31bg / 包含-01 :ARG1 (s31d2 / 设计 :quant 12 :unit (款)))))
            :temporal (s31ti / 内 :op1 (s31tq / temporal-quantity :quant 4 :unit (个月)))
            :aspect performance)
        :aspect state)
    :op2 (s31and / and
        :op1 (s31t / 拜访-01
            :ARG0 (s31tim / individual-person :name (s31tn / name :op1 "提姆·冈恩"))
            :ARG1 s31d0
            :mod (s31zq / 亲自)
            :temporal (s31qi / 期间 :op1 (s31gz / 工作-01 :ARG0 s31d0))
            :aspect performance)
        :op2 (s31zh2 / 指导-02 :ARG0 s31tim :ARG1 s31d0 :aspect performance))
    :op3 (s31ph / 协助-02
        :ARG0 (s31zh / 助手 :mod (缝纫))
        :ARG1 s31d0
        :ARG2 (s31cp / 完成-01 :ARG0 s31d0 :ARG1 (s31dd / 设计))
        :temporal (s31hh / 后 :op1 (s31bk / 回到-01 :ARG1 s31d0 :goal (s31ny / city :name (s31nyn / name :op1 "纽约"))))
        :mod (s31bi2 / 并)
        :mod (s31hu3 / 会)
        :aspect process))

# ::snt 32
# sentence level graph:
(s32b / but-91
    :ARG1 (and
        :op1 (s32s / 须-01
            :ARG0 (s32d / 设计师 :quant 4)
            :ARG1 (s32z / 展示-01
                :ARG0 s32d
                :ARG1 (s32dz / 设计 :quant 3 :unit (款) :part-of (s32xl / 系列 :possessor s32d))
                :ARG2 (s32ps / 评审 :refer-number plural)
                :temporal (s32hh / 后 :op1 (s32bk / 回到-01 :ARG1 s32d :goal (s32ny / city :name (s32nyn / name :op1 "纽约"))))
                :reason (s32r / 关系 :topic (s32jj / 晋身-00 :ARG0 (s32rp / 人 :quant 3) :mod (只有) :ARG2 (s32sw / 时装周))))
            :aspect state)
        :op2 (s32x / 选出-01
            :ARG0 s32ps
            :ARG1 (s32ds / 设计师 :ARG0-of (s32j / 晋身-00 :mod (s32nen2 / 能够) :ARG2 (s32sw2 / 时装周)))
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33s / 须-01
        :ARG0 (s33d / 设计师 :quant 3)
        :ARG1 (s33y / 运用-01
            :ARG0 s33d
            :ARG1 (s33tm / 时间 :mod (剩下))
            :purpose (s33c / 完成-01
                :ARG0 s33d
                :ARG1 (s33gz / 工作 :mod (准备) :topic (s33sr / 系列 :mod (时装周) :mod (最后))))
            :aspect performance)
        :aspect state)
    :op2 (s33t / 试衣-01 :ARG0 s33d :affectee (s33md / 模特儿) :aspect performance)
    :op3 (s33dc / 讨论-01
        :ARG0 s33d
        :companion (s33zh / 造型师)
        :ARG1 (s33dz / 设计 :topic (and :op1 (s33fx / 发型) :op2 (s33hu / 化妆)))
        :aspect performance)
    :op4 (s33z / 展示-01
        :ARG0 s33d
        :ARG1 (s33xl / 系列 :mod (时装) :possessor s33d)
        :place (s33zf / 时装周)
        :temporal (s33zz / 最后)
        :aspect performance))

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34ev / 评审 :refer-number plural)
    :ARG1 (s34c / 冠军 :temporal (s34b / 本季))
    :manner (s34p / 点出-01
        :ARG0 s34ev
        :ARG1 (s34yq / 优缺点 :topic (s34sy / 系列 :possessor (s34d / 设计师 :quant 3))))
    :temporal (s34l / 最后)
    :mod (s34hu / 会)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91
        :ARG1 (s35j / 集 :mod (本))
        :ARG2 (s35hz / 回顾 :mod (s35ss / 季 :ord (ordinal-entity :value 11)))
        :aspect state)
    :op2 (s35rv / 回顾-01
        :ARG0 (s35dz / 设计师 :quant (所有) :mod (s35ss2 / 季 :ord (ordinal-entity :value 11)))
        :companion (s35ed / 编辑 :mod (高级) :mod (时尚)
            :place (s35mag / magazine :name (s35mn / name :op1 "美丽佳人")))
        :ARG1 (s35wp / 往事 :temporal (s35bn / 本季))
        :mod (s35hu / 会)
        :mod (s35yt / 一同)
        :aspect process))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
        (s1dt :contained s1b)
        (present-reference :overlap s1i)
        (present-reference :overlap s2y)
        (document-creation-time :before s2p)
        (s2p :overlap s2i)
        (s2p :overlap s2y)
        (present-reference :overlap s3i)
        (document-creation-time :before s3v)
        (s3v :overlap s3b)
        (s3v :overlap s3g)
        (document-creation-time :before s4c)
        (document-creation-time :before s5g)
        (s5g :overlap s5ob)
        (s5g :overlap s5p1)
        (s5g :overlap s5p2)
        (document-creation-time :before s6g)
        (s6g :overlap s6pub)
        (s6g :overlap s6p)
        (document-creation-time :before s7l)
        (s7l :overlap s7t)
        (s7l :overlap s7b)
        (present-reference :overlap s7i)
        (document-creation-time :before s8s)
        (s8s :overlap s8y)
        (s8y :overlap s8e)
        (document-creation-time :before s9g)
        (s9g :overlap s9h)
        (s9g :overlap s9ex)
        (document-creation-time :before s10y)
        (s10y :overlap s10d)
        (s10y :overlap s10h)
        (document-creation-time :before s11g)
        (s11g :overlap s11h)
        (s11g :overlap s11ex)
        (s11g :overlap s11z)
        (document-creation-time :before s12v)
        (s12v :overlap s12e)
        (s12v :overlap s12v2)
        (s12v2 :overlap s12e2)
        (s12e2 :overlap s12sh)
        (s12e2 :overlap s12at)
        (document-creation-time :before s13g)
        (s13g :overlap s13h)
        (s13g :overlap s13ex)
        (s13g :overlap s13wr)
        (s13wr :overlap s13sh)
        (s13wr :overlap s13at)
        (document-creation-time :before s14v)
        (s14v :overlap s14w)
        (s14w :overlap s14e)
        (document-creation-time :before s15g)
        (s15g :overlap s15h)
        (s15g :overlap s15ex)
        (document-creation-time :before s16a)
        (s16a :overlap s16j)
        (s16b :after s16a)
        (document-creation-time :before s17a)
        (s17b :after s17a)
        (s17a :overlap s17j)
        (document-creation-time :before s18s)
        (s18s :overlap s18w)
        (s18s :overlap s18x)
        (s18w :overlap s18e)
        (document-creation-time :before s19f)
        (s19f :overlap s19h)
        (s19f :overlap s19s)
        (s19f :overlap s19x)
        (document-creation-time :before s20g)
        (s20g :overlap s20ex)
        (document-creation-time :before s21s)
        (s21s :overlap s21y)
        (s21s :overlap s21u)
        (s21y :overlap s21ds)
        (document-creation-time :before s22h)
        (s22h :overlap s22c)
        (s22h :overlap s22bu)
        (document-creation-time :before s23g)
        (s23g :overlap s23p)
        (document-creation-time :before s24g)
        (s24g :overlap s24j)
        (s24g :overlap s24xie)
        (s24xie :overlap s24wc)
        (s24g :overlap s24e)
        (document-creation-time :before s25s)
        (s25s :overlap s25h)
        (document-creation-time :before s26c)
        (s26c :overlap s26p)
        (document-creation-time :before s27s)
        (s27s :overlap s27f)
        (s27s :overlap s27x)
        (s27s :overlap s27dz)
        (document-creation-time :before s28sh)
        (s28sh :overlap s28lw)
        (s28sh :overlap s28zh)
        (s28sh :overlap s28u)
        (s28sh :overlap s28el)
        (document-creation-time :before s29h)
        (s29h :overlap s29c)
        (document-creation-time :before s30x)
        (s30x :overlap s30j)
        (document-creation-time :before s31s)
        (s31s :overlap s31t)
        (s31s :overlap s31zh2)
        (s31s :overlap s31ph)
        (document-creation-time :before s32s)
        (s32s :overlap s32z)
        (s32s :overlap s32x)
        (document-creation-time :before s33s)
        (s33s :overlap s33y)
        (s33s :overlap s33t)
        (s33s :overlap s33dc)
        (s33s :overlap s33z)
        (document-creation-time :before s34x)
        (s34x :overlap s34p)
        (present-reference :overlap s35i)
        (document-creation-time :before s35rv)
        (s35rv :overlap s35i))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s1i)
        (author :full-affirmative s2y)
        (author :full-affirmative s2i)
        (author :full-affirmative s2p)
        (author :full-affirmative s3i)
        (author :full-affirmative s3v)
        (author :full-affirmative s3b)
        (author :full-affirmative s3g)
        (author :full-affirmative s4c)
        (author :full-affirmative s5g)
        (author :full-affirmative s5ob)
        (author :full-affirmative s5p1)
        (author :full-affirmative s5p2)
        (author :full-affirmative s5sell)
        (author :full-affirmative s6g)
        (author :full-affirmative s6pub)
        (author :full-affirmative s6p)
        (author :full-affirmative s6ws)
        (author :full-affirmative s7l)
        (author :full-affirmative s7t)
        (author :full-affirmative s7i)
        (author :full-affirmative s7b)
        (author :full-affirmative s8s)
        (author :full-affirmative s8y)
        (author :full-affirmative s8e)
        (author :neutral-affirmative s8g)
        (s8s :unspecified s8y)
        (author :full-affirmative s9h)
        (author :full-affirmative s9g)
        (author :full-affirmative s9c)
        (author :full-affirmative s9ex)
        (author :full-affirmative s10y)
        (author :full-affirmative s10d)
        (author :full-affirmative s10h)
        (s10y :unspecified s10d)
        (author :full-affirmative s11g)
        (author :full-affirmative s11h)
        (author :full-affirmative s11c)
        (author :full-affirmative s11z)
        (author :full-affirmative s12v)
        (author :full-affirmative s12e)
        (author :full-affirmative s12v2)
        (author :full-affirmative s12e2)
        (author :full-affirmative s12sh)
        (author :full-affirmative s12at)
        (s12v :unspecified s12e)
        (s12v2 :unspecified s12e2)
        (author :full-affirmative s13g)
        (author :full-affirmative s13h)
        (author :full-affirmative s13wr)
        (author :full-affirmative s13sh)
        (author :full-affirmative s13at)
        (author :full-affirmative s14v)
        (author :full-affirmative s14w)
        (author :full-affirmative s14e)
        (s14v :unspecified s14w)
        (author :full-affirmative s15g)
        (author :full-affirmative s15h)
        (author :neutral-affirmative s16a)
        (author :full-affirmative s16b)
        (author :neutral-affirmative s17a)
        (author :full-affirmative s17b)
        (author :full-affirmative s18s)
        (author :full-affirmative s18w)
        (author :full-affirmative s18e)
        (s18s :unspecified s18w)
        (author :full-affirmative s19f)
        (author :full-affirmative s19h)
        (author :full-affirmative s19s)
        (author :full-affirmative s19x)
        (author :full-affirmative s20g)
        (author :full-affirmative s20ex)
        (author :full-affirmative s21s)
        (author :full-affirmative s21fa)
        (author :full-affirmative s21y)
        (author :full-affirmative s21u)
        (s21s :unspecified s21fa)
        (author :full-affirmative s22h)
        (author :full-affirmative s22c)
        (author :full-affirmative s23g)
        (author :full-affirmative s24g)
        (author :full-affirmative s24xie)
        (author :full-affirmative s24ii)
        (author :full-negative s24j)
        (author :full-affirmative s25s)
        (author :full-affirmative s25h)
        (author :full-affirmative s26c)
        (author :full-affirmative s26p)
        (author :full-affirmative s27s)
        (author :full-affirmative s27f)
        (author :full-affirmative s27x)
        (author :full-affirmative s27dz)
        (s27s :unspecified s27f)
        (author :full-affirmative s28i)
        (author :full-affirmative s28u)
        (author :full-affirmative s28sh)
        (author :full-affirmative s28lw)
        (author :full-affirmative s28zh)
        (s28sh :unspecified s28lw)
        (author :full-affirmative s29h)
        (author :full-affirmative s29c)
        (author :full-affirmative s30x)
        (author :full-affirmative s30j)
        (author :full-affirmative s31s)
        (author :full-affirmative s31y)
        (author :full-affirmative s31t)
        (author :full-affirmative s31zh2)
        (author :full-affirmative s31ph)
        (s31s :unspecified s31y)
        (author :full-affirmative s32s)
        (author :full-affirmative s32z)
        (author :full-affirmative s32x)
        (s32s :unspecified s32z)
        (author :full-affirmative s33s)
        (author :full-affirmative s33y)
        (author :full-affirmative s33t)
        (author :full-affirmative s33dc)
        (author :full-affirmative s33z)
        (s33s :unspecified s33y)
        (author :full-affirmative s34x)
        (author :full-affirmative s34p)
        (author :full-affirmative s35i)
        (author :full-affirmative s35rv))
    :coref ((s3tm :same-entity s12h)
        (s12h :same-entity s13hd)
        (s3tim :same-entity s31tim)
        (s16pt :same-entity s17pt)
        (s16tm :same-entity s17mt)
        (s17mi :same-entity s28mi)
        (s3mag :same-entity s5mag)
        (s5mag :same-entity s6mag)
        (s6mag :same-entity s25mag)
        (s25mag :same-entity s26mag2)
        (s26mag2 :same-entity s35mag)
        (s7ny :same-entity s8nyc)
        (s8nyc :same-entity s28ny)
        (s28ny :same-entity s31ny)
        (s31ny :same-entity s32ny)
        (s4d :same-entity s7d)
        (s7d :same-entity s8d)
        (s18r :subset-of s4d)
        (s24d :subset-of s18r)
        (s31d0 :subset-of s24d)
        (s33d :subset-of s32d)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1s / show
            :name (s1n / name :op1 "天桥" :op2 "骄子" :op3 "第十一季"))
        :ARG2 (s1c / 节目
            :quant 1 :unit (s1u / 个)
            :mod (s1m / 竞赛 :mod (s1x / 实境))
            :ARG0-of (s1r / 有关-01
                :ARG1 (s1d / 设计-01 :ARG1 (s1f / 时装) :aspect state)
                :aspect state))
        :aspect state)
    :op2 (s1p / 首播-01
        :ARG0 (s1co / country :name (s1cn / name :op1 "美国"))
        :ARG1 s1s
        :temporal (s1dt / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有别于-00
        :ARG1 (s2b / 本季)
        :ARG2 (s2e / 季 :mod (以往) :quant (各))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2b
        :ARG2 (s2t / 赛季 :mod (团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2c / 挑战赛 :quant (所有))
        :manner (s2f / 形式 :ARG1-of (s2q / identity-91 :ARG2 (s2k / 队制)))
        :mod (s2h / 会)
        :mod (s2dd / 都)
        :aspect habitual))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人 :possessor (s3b / 本季) :mod (s3t / 同样))
        :ARG2 (s3m / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3ii / identity-91
                :ARG2 (s3nm / 名模 :mod (超级))
                :aspect state))
        :aspect state)
    :op2 (s3j / 担任-01
        :ARG0 s3m
        :ARG1 (s3pj / 评审 :mod (常座))
        :companion (s3c / 总监
            :possessor (s3mg / magazine :name (s3mn / name :op1 "美丽" :op2 "佳人"))
            :mod (s3z / 专栏 :mod (时尚)))
        :mod (s3hu / 会)
        :aspect state)
    :op3 (s3k / 取代-01
        :ARG0 (s3d / 设计师)
        :ARG1 (s3ms / individual-person :name (s3mn2 / name :op1 "迈可·寇斯"))
        :place (s3pos / 位置 :possessor (s3ps / 评审 :mod (常座)))
        :temporal (s3q / 起 :op1 s3b)
        :mod (s3hu2 / 会)
        :aspect process)
    :op4 (s3ii2 / identity-91
        :ARG1 (s3tim / individual-person :name (s3tn / name :op1 "提姆·冈恩"))
        :ARG2 (s3gw / 顾问 :ARG0-of (s3g / 指导-01 :ARG1 (s3ds / 设计师) :aspect activity))
        :mod (s3qu / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 争取-01
    :ARG0 (s4d / 设计师 :quant 16 :unit (s4u / 位))
    :ARG1 (s4h / 头衔 :mod (冠军))
    :temporal (s4b / 本季)
    :aspect activity)

# ::snt 5
# sentence level graph:
(s5g / 得到-01
    :ARG0 (s5d / 设计师 :mod (冠军))
    :mod (s5k / 可)
    :ARG1 (s5and / and
        :op1 (s5i / 专访
            :mod (特别)
            :place (s5p / 内页
                :part-of (s5mg / magazine :name (s5mn / name :op1 "美丽" :op2 "佳人"))))
        :op2 (s5car / 汽车
            :quant 1 :unit (s5cu / 辆)
            :mod (s5yr / 型 :mod (s5y / date-entity :year 2013))
            :mod (s5lx / car-make :name (s5lxn / name :op1 "Lexus" :op2 "GS")))
        :op3 (s5tp / 提供-01
            :ARG0 (s5hp / company :name (s5hn / name :op1 "惠普公司"))
            :ARG1 (s5tech / and
                :op1 (s5kj / 科技)
                :op2 (s5sb / 设备)
                :ARG1-of (s5v / have-value-91 :ARG2 (monetary-quantity :quant 50000 :unit (美元)))))
        :op4 (s5cr / 提供-01
            :ARG0 (s5oc / company :name (s5on / name :op1 "欧莱雅"))
            :ARG1 (s5cj / 创业金
                :ARG1-of (s5v2 / have-value-91 :ARG2 (monetary-quantity :quant 100000 :unit (美元)))))
        :op5 (s5gh / 获得-01
            :ARG0 s5d
            :ARG1 (s5ch / 机会
                :purpose (s5sl / 销售-01
                    :ARG1 (s5cl / 成衣 :ARG1-of (s5ds / 设计-01 :ARG0 s5d))
                    :place (s5rt / company :name (s5rn / name :op1 "罗德与泰勒"))
                    :aspect process)))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6g / 得到-01
        :ARG0 (s6m / 模特儿
            :ARG0-of (s6w / 胜出-01
                :companion (s6d / 设计师 :mod (冠军))))
        :ARG1 (and
            :op1 (s6j / 机会
                :purpose (s6p / 刊登-01
                    :ARG1 (s6mag2 / magazine :name (s6mn2 / name :op1 "美丽" :op2 "佳人"))
                    :ARG2 s6m
                    :aspect process))
            :op2 (s6mo / monetary-quantity :quant 25000 :unit (美元)))
        :mod (s6b / 并)
        :mod (s6hui / 会)
        :aspect performance)
    :op2 (s6pv / 提供-01
        :ARG0 (s6oc / company :name (s6on / name :op1 "欧莱雅"))
        :ARG1 s6mo
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 来到-01
        :ARG0 (s7d / 设计师 :quant 16 :unit (位))
        :ARG1 (s7c / city :name (s7cn / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :mod (s7b / 并)
        :ARG1 (s7i / identity-91
            :ARG1 (s7bs / 赛季 :temporal (s7tb / 本季) :mod (团体))
            :ARG2 (s7bx / 赛季 :mod (团体))
            :aspect state)
        :ARG2 s7d
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (s7jm / 节目组)
        :ARG1 s7d
        :ARG2 (s7dui / 队 :quant (两))
        :mod (s7sx / 事先)
        :mod (s7bb / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8d / 设计师 :quant (每位))
    :ARG1 (s8w / 为-02
        :ARG0 (s8ny / city :name (s8nn / name :op1 "纽约"))
        :ARG1 (s8ls / 灵感)
        :purpose (s8dz / 设计-01
            :ARG0 s8d
            :ARG1 (s8sh / 时装 :quant 1 :unit (s8k / 款)
                :ARG0-of (s8dy / 代表-01
                    :mod (能够)
                    :ARG1 (s8st / 风格 :possessor s8d)
                    :aspect state)))
        :aspect process)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师 :mod (每队))
        :ARG2 (s9and / and
            :op1 (s9b / 预算 :ARG1-of (s9i / identity-91 :ARG2 (monetary-quantity :quant 1000 :unit (美元))))
            :op2 (s9t / 时间 :ARG1-of (s9i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天)))))
        :purpose (s9c / 完成-01 :ARG0 s9d :ARG1 (s9w / 作品))
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9p / 优胜者)
        :ARG1 (s9q / 权 :mod (s9e / 豁免-01 :ARG1 (s9f / 淘汰-01 :place (s9ch / 挑战 :mod (s9nx / 下一场)))))
        :mod (s9sh / 会)
        :aspect process))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10dd / 设计师 :mod (每队))
        :ARG1 (s10d / 设计-01
            :ARG0 s10dd
            :ARG1 (s10u / 制服 :quant 5 :unit (款) :mod (工作)
                :ARG0-of (s10k / 包含-01
                    :ARG1 (and
                        :op1 (s10m / 服 :mod (男) :mod (侍应))
                        :op2 (s10n / 服 :mod (女) :mod (侍应))
                        :op3 (s10o / 服 :mod (球童)))))
            :affectee (s10cl / 俱乐部 :mod (乒乓) :mod (社交)
                :ARG1-of (s10cr / 创办-01
                    :ARG0 (s10su / individual-person
                        :name (s10sn / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10ii / identity-91 :ARG2 (s10ya / 演员 :mod (知名)))))))
        :aspect state)
    :op2 (s10v / 采用-01
        :ARG0 (s10c / 挑战 :mod (本次))
        :ARG1 (and
            :op1 (s10f / 模特儿 :quant 3 :unit (名) :mod (女))
            :op2 (s10g / 模特儿 :quant 2 :unit (名) :mod (男)))
        :mod (s10bi / 并)
        :mod (s10hu / 会)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师 :mod (每队))
        :ARG2 (s11and / and
            :op1 (s11b / 预算 :ARG1-of (s11i / identity-91 :ARG2 (monetary-quantity :quant 500 :unit (美元))))
            :op2 (s11t / 时间 :ARG1-of (s11i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天)))))
        :purpose (s11c / 完成-01 :ARG0 s11d :ARG1 (s11w / 作品))
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11p / 优胜者)
        :ARG1 (s11q / 权 :mod (s11e / 豁免-01 :ARG1 (s11f / 淘汰-01 :place (s11ch / 挑战 :mod (s11nx / 下一场)))))
        :mod (s11bu / 不仅)
        :mod (s11sh / 会)
        :aspect process)
    :op3 (s11z / 作为-02
        :ARG0 (s11ds / 设计-01 :mod (优胜))
        :ARG1 (s11ws / 制服 :mod (工作) :possessor (s11spn / company :name (s11spn2 / name :op1 "SPiN")))
        :mod (s11bi / 并)
        :mod (s11hu / 会)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12s1 / 须-01
        :ARG0 (s12sd / 设计师 :mod (两队))
        :ARG1 (s12d1 / 设计-01
            :ARG0 s12sd
            :ARG1 (s12l1 / 礼服 :quant 2 :unit (款)
                :purpose (宣传-01
                    :ARG1 (s12pd / product :name (s12nn / name :op1 "Surprise") :mod (香水))
                    :aspect process))
            :affectee s3m
            :aspect process)
        :aspect state)
    :op2 (s12s2 / 须-01
        :ARG0 (s12ds2 / 设计师 :mod (每队))
        :ARG1 (s12d2 / 设计-01
            :ARG0 s12ds2
            :ARG1 (and
                :op1 (s12l2 / 礼服 :quant 4 :unit (款)
                    :purpose (s12pt / 拍摄-01 :ARG1 (s12ad / 广告 :mod (电视)) :aspect process))
                :op2 (s12l3 / 礼服 :quant 2 :unit (款)
                    :purpose (s12cx / 出席-01 :ARG1 (s12fa / 发布会 :mod (香水)) :aspect process)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13v / have-91
        :ARG1 (s13d / 设计师 :mod (每队))
        :ARG2 (s13and / and
            :op1 (s13b / 预算 :ARG1-of (s13i / identity-91 :ARG2 (monetary-quantity :quant 1200 :unit (美元))))
            :op2 (s13t / 时间 :ARG1-of (s13i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天)))))
        :purpose (s13c0 / 完成-01 :ARG0 s13d :ARG1 (s13w / 作品))
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13p / 设计师 :quant (两) :unit (位) :mod (优胜))
        :ARG1 (s13q / 权 :mod (s13e / 豁免-01 :ARG1 (s13f / 淘汰-01 :place (s13ch / 挑战 :mod (s13nx / 下一场)))))
        :mod (s13bu / 不仅)
        :mod (s13sh / 会)
        :aspect process)
    :op3 (s13c / 穿着-01
        :ARG0 (s13hd / individual-person :name (s13hn / name :op1 "海迪"))
        :ARG1 (s13ds / 设计-01 :mod (优胜) :quant (两) :unit (款))
        :purpose (and
            :op1 (s13pt / 拍摄-01 :ARG1 (s13ad / 广告 :mod (电视)) :aspect process)
            :op2 (s13cx / 出席-01 :ARG1 (s13fa / 发布会 :mod (香水)) :aspect process))
        :mod (s13bi / 并)
        :mod (s13fb / 分别)
        :mod (s13hu / 会)
        :aspect process))

# ::snt 14
# sentence level graph:
(s14s / 须-01
    :ARG0 (s14d / 设计师 :mod (每队))
    :ARG1 (s14w / 作为-01
        :ARG1 (and :op1 (s14h / 花) :op2 (s14sq / 素材 :mod (五金)))
        :ARG2 (s14m / 材料 :possessor (s14ch / 挑战 :mod (s14bc / 本次)))
        :purpose (s14ds / 设计-01
            :ARG0 s14d
            :ARG1 (s14xl / 系列 :quant 1 :unit (s14u / 个)
                :ARG0-of (s14bh / 包含-01
                    :ARG1 (s14dd / 设计 :quant 6 :unit (款)))))
        :aspect process)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师 :mod (每队))
        :ARG2 (s15and / and
            :op1 (s15b / 预算 :ARG1-of (s15i / identity-91 :ARG2 (monetary-quantity :quant 2500 :unit (美元))))
            :op2 (s15t / 时间 :ARG1-of (s15i2 / identity-91 :ARG2 (temporal-quantity :quant 2 :unit (天)))))
        :purpose (s15c / 完成-01 :ARG0 s15d :ARG1 (s15w / 作品))
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15p / 优胜者)
        :ARG1 (s15q / 权 :mod (s15e / 豁免-01 :ARG1 (s15f / 淘汰-01 :place (s15ch / 挑战 :mod (s15nx / 下一场)))))
        :mod (s15sh / 会)
        :aspect process))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16a / 选择-01
        :ARG0 (s16d / 设计师
            :possessor (s16t / team :name (s16tn / name :op1 "梦之队")))
        :ARG1 (s16j / 加入-01
            :ARG0 (s16q / 队员 :quant (两) :unit (名) :possessor (s16ct / team :name (s16cn / name :op1 "保持真我队")))
            :ARG1 s16t
            :aspect performance)
        :mod (s16k / 可)
        :reason (s16r / 人数 :mod (不均) :possessor (s16dq / 队 :quant (两)))
        :aspect performance)
    :op2 (s16b / 选择-01
        :ARG0 s16t
        :ARG1 (and
            :op1 (s16la / individual-person :name (s16ln / name :op1 "Layana"))
            :op2 (s16st / individual-person :name (s16sn / name :op1 "Stanley")))
        :mod (s16js / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17a / 选择-01
        :ARG0 (s17tb / team :name (s17tbn / name :op1 "保持真我队"))
        :ARG1 (s17j / 加入-01
            :ARG0 (s17q / 队员 :quant (一) :unit (名) :possessor (s17t / team :name (s17tn / name :op1 "梦之队")))
            :ARG1 s17tb
            :aspect performance)
        :mod (s17sm / 同样)
        :mod (s17bn / 并)
        :mod (s17k / 可)
        :aspect performance)
    :op2 (s17b / 选择-01
        :ARG0 (s17p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s17mi / individual-person :name (s17min / name :op1 "Michelle"))
        :mod (s17js / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18d / 设计师 :mod (剩下) :quant (十强))
    :ARG1 (s18w / 作为-01
        :ARG1 (s18tj / 胶带)
        :ARG2 (s18m / 材料 :possessor (s18c / 挑战 :mod (本次)))
        :purpose (s18ds / 设计-01
            :ARG0 s18d
            :ARG1 (s18lq / 礼裙 :quant 1 :unit (款)
                :mod (s18ws / 晚会 :mod (毕业))))
        :aspect process)
    :mod (s18mg / 每队)
    :temporal (s18hou / 后 :op1 (s18xz / 选择-01
        :ARG0 s18d
        :ARG1 (s18pt / 拍档 :possessor s18d :mod (重新))
        :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师 :mod (本次 挑战))
        :ARG2 (s19sh / 时间 :ARG0-of (s19bz / 不足-01 :ARG2 (temporal-quantity :quant (一) :unit (天))))
        :purpose (s19c / 完成-01 :ARG0 s19d :ARG1 (s19w / 作品))
        :aspect state)
    :op2 (s19g / 前往-01
        :ARG0 s19d
        :ARG1 (s19ws / 晚会 :mod (毕业) :possessor (s19xx / 学校 :mod (某)))
        :temporal (s19ev / 晚上 :dayperiod (s19dp / 晚上))
        :mod (s19gg / 更)
        :mod (s19hu / 会)
        :purpose (s19zs / 展示-01
            :ARG0 s19d
            :ARG1 (s19sj / 设计 :possessor s19d)
            :recipient (s19gz / 高中生))
        :aspect process)
    :op3 (s19t / 投选-00
        :ARG0 (s19gs / 高中生)
        :ARG1 (s19xs / 设计 :mod (心爱) :possessor s19gs)
        :manner (s19fs / 方式 :ARG1-of (identity-91 :ARG2 (s19vo / 投票-01 :aspect performance)))
        :mod (s19bi / 并)
        :mod (s19hu2 / 会)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20p / 优胜者 :possessor (s20c / 挑战 :mod (本次)))
    :ARG1 (s20q / 权 :mod (s20e / 豁免-01
        :ARG1 (s20f / 淘汰-01
            :place (s20ch / 挑战 :quant (一) :mod (最后) :mod (s20nx / 下一场) :temporal (s20sea / 本季)))))
    :mod (s20hu / 会)
    :aspect process)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 须-01
        :ARG0 (s21d / 设计师)
        :manner (s21q / 队 :quant (一) :mod (两人))
        :ARG1 (s21w / 为-02
            :ARG0 (s21mu / museum :name (s21mn / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21ls / 灵感)
            :purpose (s21ds / 设计-01
                :ARG0 s21d
                :ARG1 (s21bl / 布料 :mod (花纹))
                :instrument (s21sw / 软件
                    :ARG1-of (s21tp / 提供-01
                        :ARG0 (s21hp / company :name (s21hn / name :op1 "惠普公司"))))
                :aspect performance))
        :aspect state)
    :op2 (s21op / 设计-01
        :ARG0 (s21d2 / 设计师 :mod (每队))
        :ARG1 (and
            :op1 (s21sh / 时装 :quant 1 :unit (款) :mod (前卫派))
            :op2 (s21cl / 成衣 :quant 1 :unit (款)))
        :instrument s21bl
        :mod (s21ya / 其)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22h / have-91
    :ARG1 (s22d / 设计师 :mod (每队))
    :ARG2 (s22and / and
        :op1 (s22b / 预算
            :ARG1-of (s22i / identity-91 :ARG2 (monetary-quantity :quant 200 :unit (美元)))
            :purpose (s22bu / 购买-01 :ARG0 s22d :ARG1 (s22ot / 布料 :mod (其他))))
        :op2 (s22t / 时间 :ARG1-of (s22i2 / identity-91 :ARG2 (temporal-quantity :quant 2 :unit (天)))))
    :purpose (s22c / 完成-01 :ARG0 s22d :ARG1 (s22w / 作品))
    :mod (s22bi / 并)
    :mod (s22hu / 会)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23p / 优胜者)
    :ARG1 (and
        :op1 (s23c / 计算机 :quant 1 :unit (s23u / 部) :mod (笔记本))
        :op2 (s23pv / 提供-01
            :ARG0 (s23hp / company :name (s23hn / name :op1 "惠普公司"))
            :ARG1 (s23m / monetary-quantity :quant (一) :unit (万美元))))
    :mod (s23hu / 会)
    :aspect process)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24t / 告知-01
        :ARG1 (s24j / 进行-04
            :ARG0 (s24c / 挑战 :quant (所有) :temporal (s24qi / 起 :op1 (s24h / 挑战 :mod (本次))))
            :manner (s24f / 形式 :ARG1-of (s24q / identity-91 :ARG2 (s24k / 队制)))
            :polarity -
            :aspect habitual)
        :ARG2 (s24d / 设计师 :mod (剩下) :quant (五强))
        :aspect performance)
    :ARG2 (and
        :op1 (s24ac / 协助-01
            :ARG0 (s24hz / 助手 :quant (有) :mod (缝纫))
            :ARG1 (s24wc / 完成-01 :ARG0 s24d :ARG1 (s24wz / 作品))
            :temporal (s24hh / 后 :op1 (s24jc / 挑战))
            :reason (s24hz2 / identity-91 :ARG1 (s24bz / 本季) :ARG2 (s24tz / 赛季 :mod (团体)))
            :aspect state)
        :op2 (s24id / identity-91
            :ARG1 (s24hz3 / 助手 :mod (缝纫))
            :ARG2 (s24sg / 设计师 :ARG1-of (s24es / 淘汰-01 :temporal (s24zq / 早前)))
            :mod (s24qu / 却)
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25s / 设计-01
        :ARG0 (s25d / 设计师 :mod (本次 挑战))
        :affectee (s25m / magazine :name (s25mn / name :op1 "美丽" :op2 "佳人"))
        :ARG1 (s25f / 时装 :quant 1 :unit (套) :mod (封面 :mod (杂志)))
        :mod (s25y / 要)
        :aspect process)
    :op2 (s25h / have-91
        :ARG1 (s25e / 设计师 :quant (每位))
        :ARG2 (s25and / and
            :op1 (s25b / 预算 :ARG1-of (s25i / identity-91 :ARG2 (monetary-quantity :quant 250 :unit (美元))))
            :op2 (s25t / 时间 :ARG1-of (s25i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天)))))
        :purpose (s25c / 完成-01 :ARG0 s25e :ARG1 (s25w / 作品))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26c / 穿着-01
        :ARG0 (s26j / individual-person :name (s26jn / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26d / 设计-01 :mod (优胜))
        :mod (s26hu / 会)
        :aspect process)
    :op2 (s26k / 刊载-01
        :ARG1 s26d
        :place (s26cv / 封面 :part-of (s26v / 版
            :mod (美国)
            :possessor (s26mg / magazine :name (s26mn2 / name :op1 "美丽" :op2 "佳人"))))
        :temporal (s26dt / date-entity :year 2013 :month 5)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27s / 须-01
    :ARG0 (s27d / 设计师)
    :ARG1 (s27f / 前往-01
        :ARG0 s27d
        :companion (s27hu / 助手 :mod (缝纫))
        :mod (s27bf / 分别)
        :ARG1 (and
            :op1 (s27lo / city :name (s27ln / name :op1 "伦敦"))
            :op2 (s27pa / city :name (s27pn / name :op1 "巴黎"))
            :op3 (s27bl / city :name (s27bn / name :op1 "柏林"))
            :op4 (s27bc / city :name (s27bcn / name :op1 "巴塞罗那")))
        :purpose (s27xl / 汲取-01
            :ARG0 s27d
            :ARG1 (s27lw / 灵感)
            :purpose (s27ds / 设计-01
                :ARG0 s27d
                :ARG1 (s27sh / 时装 :quant 1 :unit (款) :mod (高级) :mod (定制))))
        :aspect process)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28i / identity-91
        :ARG1 (s28c / 挑战 :mod (本次) :mod (同样))
        :ARG2 (s28z / 生死战
            :ARG1-of (s28yy / 运用-01
                :ARG0 s28mi
                :ARG1 (s28oo / 机会 :ord (ordinal-entity :value 2)
                    :ARG1-of (s28gg / 给予-01
                        :ARG0 (s28ps / person :refer-person 3rd :refer-number plural)
                        :ARG2 s28mi))))
        :aspect state)
    :op2 (s28x / 须-01
        :ARG0 s28mi
        :mod (s28que / 却)
        :ARG1 (s28l / 留在-01
            :ARG1 s28mi
            :ARG2 (s28nyc / city :name (s28nn / name :op1 "纽约市"))
            :purpose (s28zs / 找寻-01 :ARG0 s28mi :ARG1 (s28lv / 灵感))
            :aspect state)
        :aspect state)
    :mod (s28dx / 而))
(s28mi / individual-person :name (s28min / name :op1 "Michelle") :ARG1-of (s28ff / 淘汰-01 :mod (险) :temporal (s28sc / 挑战 :mod (上场)) :aspect performance))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG1 (s29d / 设计师 :quant (每位))
    :ARG2 (s29and / and
        :op1 (s29b / 预算 :ARG1-of (s29i / identity-91 :ARG2 (monetary-quantity :quant 1000 :unit (美元))))
        :op2 (s29t / 时间 :ARG1-of (s29i2 / identity-91 :ARG2 (temporal-quantity :quant 2 :unit (天)))))
    :purpose (s29c / 完成-01 :ARG0 s29d :ARG1 (s29w / 作品))
    :aspect state)

# ::snt 30
# sentence level graph:
(s30c / and
    :op1 (s30i / identity-91
        :ARG1 (s30b / 挑战 :mod (本次) :mod (同样))
        :ARG2 (s30z / 挑战 :quant (一) :unit (场) :mod (最后) :temporal (s30sn / 本季))
        :aspect state)
    :op2 (s30x / 选出-01
        :ARG0 (s30rv / 评审 :refer-number plural)
        :ARG1 (s30ds / 设计师 :ARG0-of (s30t / 晋身-00 :ARG1 (s30zw / 时装周) :mod (能够)))
        :place (s30c2 / 挑战 :mod (本次))
        :mod (s30bi / 并)
        :mod (s30hu / 会)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31s / 须-01
        :ARG0 (s31d / 设计师 :mod (剩下) :quant (四强))
        :ARG1 (s31y / 运用-01
            :ARG0 s31d
            :ARG1 (s31bu / 预算 :ARG1-of (s31i / identity-91 :ARG2 (monetary-quantity :quant (一) :unit (万美元))))
            :temporal (s31n / 内 :op1 (temporal-quantity :quant (四) :unit (个月)))
            :purpose (s31ds / 设计-01
                :ARG0 s31d
                :ARG1 (s31xl / 系列 :quant 1 :unit (个) :mod (秋装)
                    :ARG0-of (s31bh / 包含-01 :ARG1 (s31dd / 设计 :quant 12 :unit (款)))))
            :aspect activity)
        :aspect state)
    :op2 (s31op / and
        :op1 (s31bv / 拜访-01
            :ARG0 (s31tg / individual-person :name (s31tn / name :op1 "提姆·冈恩"))
            :ARG1 s31d
            :mod (s31qz / 亲自)
            :aspect performance)
        :op2 (s31zh / 指导-01
            :ARG0 s31tg
            :ARG1 s31d
            :aspect activity)
        :temporal (s31qq / 期间 :op1 (s31gg / 工作)))
    :op3 (s31xx / 协助-01
        :ARG0 (s31zz / 助手 :quant (有) :mod (缝纫))
        :ARG1 (s31wz / 完成-01 :ARG0 s31d :ARG1 (s31ss / 设计))
        :temporal (s31hh / 后 :op1 (s31bb / 回到-01 :ARG0 s31d :ARG1 (s31ny / city :name (s31nyn / name :op1 "纽约"))))
        :mod (s31bi / 并)
        :mod (s31hu / 会)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32b / but-91
    :ARG1 (s32a / and
        :op1 (s32x / 须-01
            :ARG0 (s32d / 设计师 :mod (四强))
            :ARG1 (s32z / 展示-01
                :ARG0 s32d
                :ARG1 (s32sy / 设计 :quant 3 :unit (款) :part-of (s32xl / 系列))
                :recipient (s32ps / 评审 :refer-number plural)
                :temporal (s32hh / 后 :op1 (s32bb / 回到-01 :ARG0 s32d :ARG1 (s32ny / city :name (s32nyn / name :op1 "纽约"))))
                :aspect performance)
            :aspect state)
        :op2 (s32y / 选出-01
            :ARG0 (s32ps2 / 评审 :refer-number plural)
            :ARG1 (s32ds / 设计师 :ARG0-of (s32t / 晋身-00 :ARG1 (s32zw / 时装周) :mod (能够)))
            :mod (s32bi / 并)
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33s / 须-01
    :ARG0 (s33d / 设计师 :mod (三强))
    :ARG1 (and
        :op1 (s33y / 运用-01
            :ARG0 s33d
            :ARG1 (s33t / 时间 :mod (剩下))
            :purpose (s33c / 完成-01
                :ARG0 s33d
                :ARG1 (s33w / 工作 :mod (准备)
                    :topic (s33xl / 系列 :mod (时装周 :mod (最后)))))
            :aspect activity)
        :op2 (s33f / 试衣-01
            :ARG0 (s33mo / 模特儿)
            :aspect activity)
        :op3 (s33dz / 讨论-01
            :ARG0 s33d
            :ARG1 (s33sd / 设计-01 :ARG1 (and :op1 (s33fx / 发型) :op2 (s33hz / 化妆)))
            :companion (s33zz / 造型师)
            :aspect activity)
        :op4 (s33zs / 展示-01
            :ARG0 s33d
            :ARG1 (s33sx / 系列 :mod (时装))
            :place (s33sw / 时装周)
            :temporal (s33zx / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34rv / 评审 :refer-number plural)
    :ARG1 (s34cj / 冠军 :temporal (s34bj / 本季))
    :manner (s34pt / 点出-01
        :ARG0 s34rv
        :ARG1 (s34yy / 优缺点 :possessor (s34sy / 系列)))
    :temporal (s34zm / 最后)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91
        :ARG1 (s35j / 集 :mod (本))
        :ARG2 (s35hu / 回顾 :topic (s35s / 季 :ord (ordinal-entity :value 11)))
        :aspect state)
    :op2 (s35h / 回顾-01
        :ARG0 (s35d / 设计师 :mod (所有) :mod (第十一季))
        :ARG1 (s35w / 往事 :temporal (s35b / 本季))
        :companion (s35e / 编辑 :mod (高级) :mod (时尚) :possessor (s35m / magazine :name (s35mn / name :op1 "美丽" :op2 "佳人")))
        :mod (s35hu2 / 会)
        :mod (s35yt / 一同)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :contained s1p)
               (document-creation-time :before s2j)
               (document-creation-time :before s3j)
               (document-creation-time :before s4a)
               (document-creation-time :before s5g)
               (document-creation-time :before s6g)
               (document-creation-time :before s7l)
               (document-creation-time :before s8x)
               (document-creation-time :before s9h)
               (document-creation-time :before s10a)
               (document-creation-time :before s11a)
               (document-creation-time :before s12a)
               (document-creation-time :before s13a)
               (document-creation-time :before s14s)
               (document-creation-time :before s15a)
               (document-creation-time :before s16c)
               (document-creation-time :before s17c)
               (document-creation-time :before s18x)
               (document-creation-time :before s19a)
               (document-creation-time :before s20g)
               (document-creation-time :before s21a)
               (document-creation-time :before s22h)
               (document-creation-time :before s23g)
               (document-creation-time :before s24b)
               (document-creation-time :before s25a)
               (document-creation-time :before s26a)
               (document-creation-time :before s27s)
               (document-creation-time :before s28a)
               (document-creation-time :before s29h)
               (document-creation-time :before s30c)
               (document-creation-time :before s31a)
               (document-creation-time :before s32b)
               (document-creation-time :before s33s)
               (document-creation-time :before s34x)
               (document-creation-time :before s35a)
               (s16a :overlap s16b)
               (s17a :overlap s17b)
               (s6g :overlap s6pv))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s2j)
            (author :full-affirmative s3j)
            (author :full-affirmative s4a)
            (author :full-affirmative s5g)
            (author :neutral-affirmative s5g)
            (author :full-affirmative s6g)
            (author :full-affirmative s7l)
            (author :full-affirmative s8x)
            (s8x :unspecified s8w)
            (author :neutral-affirmative s8dy)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-affirmative s11a)
            (author :full-affirmative s12a)
            (author :full-affirmative s13a)
            (author :full-affirmative s14s)
            (author :full-affirmative s15a)
            (author :full-affirmative s16c)
            (author :neutral-affirmative s16a)
            (author :full-affirmative s17c)
            (author :neutral-affirmative s17a)
            (author :full-affirmative s18x)
            (author :full-affirmative s19a)
            (author :full-affirmative s20g)
            (author :full-affirmative s21a)
            (author :full-affirmative s22h)
            (author :full-affirmative s23g)
            (author :full-affirmative s24b)
            (author :full-negative s24j)
            (author :full-affirmative s25a)
            (author :full-affirmative s26a)
            (author :full-affirmative s27s)
            (author :full-affirmative s28a)
            (author :full-affirmative s29h)
            (author :full-affirmative s30c)
            (author :neutral-affirmative s30t)
            (author :full-affirmative s31a)
            (author :full-affirmative s32b)
            (author :full-affirmative s33s)
            (author :full-affirmative s34x)
            (author :full-affirmative s35a))
    :coref ((s3m :same-entity s13hd)
            (s7c :same-entity s8ny)
            (s7c :same-entity s28nyc)
            (s3mg :same-entity s5mg)
            (s5mg :same-entity s6mag2)
            (s6mag2 :same-entity s25m)
            (s25m :same-entity s26mg)
            (s16t :same-entity s17t)
            (s16tn :same-entity s17tb)
            (s17mi :same-entity s28mi)))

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
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 节目 :quant 1; 节目 :unit 个; 个 ... (7 more)
  you have, the gold does not: and; and :op1 identity-91; name :op3 "第十一季"; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 节目 :topic 设计; 设计; 设计 :mod 时装; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 以往; 有别-01 :aspect state; 赛季 :mod 团体; 团体; 挑战赛 :quant 所有; 所有; 形式 :mod 队制; 进行-04 :aspect performance
  you have, the gold does not: and :op1 有别于-00; 有别于-00; 有别于-00 :ARG1 本季; 有别于-00 :ARG2 季; 季; 季 :mod None; None; 季 :quant None; None; 有别于-00 :aspect state; 赛季 :mod None; None; identity-91 :aspect state; 挑战赛 :quant None ... (7 more)
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 本季; 名模 :mod 超级; 超级; 评审 :mod 常座; 常座; 专栏 :mod 时尚; 时尚; have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志" ... (17 more)
  you have, the gold does not: 主持人 :temporal None; None; 名模 :mod None; None; 评审 :mod None; None; 总监 :place magazine; name :op1 "美丽佳人"; 专栏 :mod None; None; 担任-01 :mod 会; 会; 担任-01 :aspect process; 取代-01 :ARG1 individual-person ... (16 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 设计师 :unit 位; 位; 争取-01 :ARG2 头衔; 争取-01 :aspect performance
  you have, the gold does not: 设计师 :unit None; None; 争取-01 :ARG1 头衔; 争取-01 :aspect activity
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: 设计师 :mod 冠军; 冠军; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别; 特别; 专访-01 :aspect performance; and :op2 vehicle; vehicle ... (37 more)
  you have, the gold does not: 设计师 :mod None; None; and :op1 专访; 专访; 专访 :mod None; None; 专访 :place 内页; magazine :part 内页; and :op2 car-make; car-make; car-make :name name; car-make :quant 1; car-make :unit None; None ... (17 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 设计师 :mod 冠军; 冠军; 胜出-01 :aspect performance; identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01 :aspect performance; 25000; monetary-quantity :unit 美元; 美元; 提供-01 :aspect performance; 得到-01 :aspect performance
  you have, the gold does not: 设计师 :mod None; None; 机会 :topic 刊登-01; 刊登-01 :ARG1 模特儿; monetary-quantity :unit None; None; 得到-01 :mod 并; 并; 得到-01 :mod 会; 会; 得到-01 :aspect process
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 来到-01 :ARG0 设计师; 设计师 :unit 位; 位; 来到-01 :ARG1 city; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先 ... (2 more)
  you have, the gold does not: 来到-01 :ARG1 设计师; 设计师 :unit None; None; 来到-01 :goal city; 告知-01 :ARG1 identity-91; 赛季 :mod None; None; 告知-01 :ARG2 设计师; and :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先 ... (2 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计师 :mod 每位; 每位; 为-02 :aspect state; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance; 代表-01 :aspect state; 时装 :unit 款; 款; 设计-01 :aspect performance
  you have, the gold does not: 设计师 :quant None; None; 设计师 :place 挑战; 挑战; 挑战 :mod None; None; 时装 :unit None; None; 代表-01 :mod 能够; 能够; 风格 :possessor 设计师; 设计-01 :aspect process
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; 每队; have-91 :ARG1 and; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; temporal-quantity :unit 天; 天; identity-91 :aspect state; 完成-01 :aspect performance; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 挑战 :mod 下一场; 下一场 ... (2 more)
  you have, the gold does not: 设计师 :quant None; None; have-91 :ARG2 and; monetary-quantity :unit None; None; temporal-quantity :unit None; None; have-91 :mod 会; 会; 挑战 :mod None; None; 获得-01 :mod 会; 会; 获得-01 :aspect process
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and; and :op1 须-01; 设计师 :part 队; 队; 队 :mod 每; 每; 包含-01 :ARG1 and; and; and :op1 侍应服; 侍应服; 侍应服 :mod 男; 男; and :op2 侍应服; 侍应服 ... (33 more)
  you have, the gold does not: s10and; s10and :op1 须-01; 设计师 :quant None; None; 制服 :unit None; None; 制服 :mod None; None; 包含-01 :ARG1 None; None; None :op1 服; 服; 服 :mod None; None ... (32 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: 设计师 :part 每队; 每队; have-91 :ARG1 and; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; temporal-quantity :unit 天; 天; identity-91 :aspect state; 完成-01 :aspect performance; 淘汰-01 :ARG0 优胜者; 淘汰-01 :aspect process; 挑战 :mod 下一场; 下一场 ... (11 more)
  you have, the gold does not: 设计师 :quant None; None; have-91 :ARG2 and; monetary-quantity :unit None; None; temporal-quantity :unit None; None; 挑战 :mod None; None; 获得-01 :mod 不仅; 不仅; 获得-01 :mod 会; 会; 获得-01 :aspect process ... (10 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and; and :op1 须-01; 设计师 :part 队; 队; 队 :quant 2; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌 ... (39 more)
  you have, the gold does not: s12and; s12and :op1 须-01; 设计师 :quant None; None; name :op2 "·"; name :op3 "克隆"; 礼服 :unit None; None; 礼服 :purpose 宣传-01; 宣传-01 :ARG1 product; product; product :name name; product :mod None; None ... (16 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; and :op2 时间; temporal-quantity :unit 天; 天; identity-91 :aspect state ... (37 more)
  you have, the gold does not: s13andx; s13andx :op1 have-91; 设计师 :quant None; None; have-91 :ARG2 s13andx; s13andx; s13andx :op1 预算; monetary-quantity :unit None; None; s13andx :op2 时间; temporal-quantity :unit None; None; s13andx :op2 获得-01; 获得-01 :ARG0 设计师 ... (32 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 设计师 :part 每队; 每队; 素材 :material 五金; 五金; 挑战 :mod 本次; 本次; 设计 :unit 款; 款; 包含-01 :aspect state; 系列 :unit 个; 个; 设计-01 :aspect performance; 作为-01 :aspect state
  you have, the gold does not: 设计师 :quant None; None; 素材 :mod None; None; 挑战 :mod None; None; 系列 :unit None; None; 设计 :unit None; None; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 设计师 :part 每队; 每队; have-91 :ARG1 and; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; temporal-quantity :unit 天; 天; identity-91 :aspect state; 完成-01 :aspect performance; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 挑战 :mod 下一场; 下一场 ... (2 more)
  you have, the gold does not: 设计师 :quant None; None; have-91 :ARG2 and; monetary-quantity :unit None; None; temporal-quantity :unit None; None; 挑战 :mod None; None; 获得-01 :mod 会; 会; 获得-01 :aspect process
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; organization; organization :name name; 队员 :unit 名; 名; organization :part 队员; organization; organization :name name; 加入-01 :ARG1 organization; 加入-01 :aspect performance; 选择-01 :place 挑战; 挑战 :mod 本次 ... (15 more)
  you have, the gold does not: None; None :op1 选择-01; 设计师 :mod team; team; team :name name; 设计师 :place 挑战; 挑战 :mod None; None; 队员 :unit None; None; 队员 :possessor team; team; team :name name; 选择-01 :purpose 加入-01 ... (16 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; 队员 :unit 名; 名; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person ... (2 more)
  you have, the gold does not: None; None :op1 选择-01; 选择-01 :ARG0 team; team; team :name name; 队员 :unit None; None; 队员 :possessor team; team; team :name name; 选择-01 :purpose 加入-01; 加入-01 :ARG1 team; 选择-01 :mod 并; 并 ... (7 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计师 :part 每队; 每队; 挑战 :mod 本次; 本次; 礼裙 :unit 款; 款; 礼裙 :topic 晚会; 晚会; 晚会 :mod 毕业; 毕业; 设计-01 :aspect performance; 作为-01 :aspect state; 设计师; 设计师 :mod 剩下 ... (4 more)
  you have, the gold does not: 设计师 :mod None; None; 设计师 :quant 10; 挑战 :mod None; None; 礼裙 :unit None; None; 礼裙 :mod None; None; 礼裙 :mod None; None; 设计-01 :aspect process; 拍档 :possessor 设计师; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: temporal-quantity :unit 天; 天; 不足-01 :aspect state; 完成-01 :aspect performance; have-91 :place 挑战; 挑战 :mod 本次; 本次; 晚会 :topic 毕业; 毕业; 晚会 :place 学校; 学校 :mod 某; 某; 展示-01 :ARG1 设计-01; 设计-01 ... (14 more)
  you have, the gold does not: 设计师 :place 挑战; 挑战 :mod None; None; temporal-quantity :unit None; None; 完成-01 :ARG0 设计师; 晚会 :mod None; None; 晚会 :possessor 学校; 学校 :quant None; None; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计 ... (26 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 挑战 :mod 本次; 本次; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :mod 下一场; 下一场; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1; ordinal-entity :unit 个; 个; ordinal-entity :range 本季 ... (5 more)
  you have, the gold does not: 挑战 :mod None; None; 淘汰-01 :place 挑战; 挑战 :mod None; None; 挑战 :quant 1; 挑战 :mod None; None; 挑战 :temporal 本季; 获得-01 :mod 会; 会; 获得-01 :aspect process
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and; and :op1 须-01; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队 :quant 1; implicit-predicate :aspect state; and :op2 须-01; 须-01; 须-01 :ARG1 and; and ... (34 more)
  you have, the gold does not: s21and; s21and :op1 须-01; 须-01 :manner 队; 队 :quant 2; 队 :unit None; None; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :purpose 运用-01; 软件 :purpose 设计-01; 布料 :mod None; None ... (16 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG2 预算; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; have-91 :purpose 购买-01; 布料 :mod 其他; 其他; 购买-01 :aspect performance; and :op2 have-91; have-91; have-91 :ARG1 设计师 ... (6 more)
  you have, the gold does not: 设计师 :quant None; None; have-91 :ARG2 and; and :op1 预算; monetary-quantity :unit None; None; 预算 :purpose 购买-01; 布料 :mod None; None; and :op2 时间; temporal-quantity :unit None; None; have-91 :mod 并; 并 ... (2 more)
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 计算机 :mod 笔记本; 笔记本; 计算机 :unit 部; 部; monetary-quantity :value 10000; monetary-quantity :unit 美元; 美元; 提供-01 :aspect performance; 获得-01 :aspect performance
  you have, the gold does not: 计算机 :mod None; None; 计算机 :unit None; None; monetary-quantity :quant 10000; monetary-quantity :unit None; None; 获得-01 :mod 会; 会; 获得-01 :aspect process
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and; and :op1 进行-04; 挑战 :quant 所有; 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 挑战 :mod 本次; 本次; 进行-04 :aspect performance ... (23 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 设计师 :mod None; None; 设计师 :quant 5; 告知-01 :ARG1 进行-04; 挑战 :quant None; None; 挑战 :temporal 起; 挑战 :mod None; None; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式 ... (17 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: 时装 :unit 套; 套; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; 挑战 :mod 本次; 本次; 设计-01 :aspect performance; 设计师 :mod 每位 ... (8 more)
  you have, the gold does not: 设计师 :place 挑战; 挑战 :mod None; None; 设计-01 :affectee magazine; magazine; magazine :name name; 时装 :unit None; None; 时装 :mod None; None; 时装 :mod None; None; 设计-01 :mod 要; 要 ... (13 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 设计 :mod 优胜; 优胜; 穿-01 :aspect performance; 刊载-01 :ARG0 封面; 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01; 刊载-01 :aspect performance
  you have, the gold does not: 设计 :mod None; None; 穿-01 :mod 会; 会; 穿-01 :aspect process; 刊载-01 :ARG1 设计; 刊载-01 :place 封面; magazine :part 封面; 刊载-01 :temporal date-entity; 刊载-01 :mod 并; 并; 刊载-01 :aspect process
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 前往-01 :ARG1 时尚之都; 时尚之都; 时尚之都 :place continent; continent; continent :name name; name :op1 "欧洲"; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; name; 助手 :topic 缝纫; 缝纫; implicit-predicate :ARG1 助手; implicit-predicate ... (12 more)
  you have, the gold does not: and :op1 须-01; 助手 :mod None; None; 助手 :possessor 设计师; 前往-01 :mod 分别; 分别; 前往-01 :goal and; 前往-01 :aspect process; 须-01 :aspect state; and :op2 汲取-01; and :op3 设计-01; 时装 :unit None; None; 时装 :mod None ... (4 more)
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: 挑战 :mod 本次; 本次; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 淘汰-01 :aspect performance; 机会 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; ordinal-entity :unit 次; 次; 运用-01 :aspect performance; and :op2 须-01 ... (23 more)
  you have, the gold does not: and :op1 identity-91; 挑战 :mod None; None; 挑战 :mod None; None; 运用-01 :ARG1 生死战; 淘汰-01 :place 中; 中; 中 :op1 挑战; 挑战; 挑战 :mod None; None; 机会 :ord None; None ... (2 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; 设计师 :mod 每位; 每位; have-91 :ARG1 and; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; temporal-quantity :unit 天; 天; identity-91 :aspect state; 完成-01 :aspect performance
  you have, the gold does not: have-91 :ARG1 设计师; 设计师 :quant None; None; have-91 :ARG2 and; monetary-quantity :unit None; None; temporal-quantity :unit None; None; have-91 :mod 会; 会
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :mod 本次; 本次; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; 最后; ordinal-entity :unit 场; 场; identity-91 :mod 同样; 同样; 设计师 :ARG1 晋身-00; 晋身-00 :ARG1 时装周 ... (4 more)
  you have, the gold does not: 挑战 :mod None; None; 挑战 :mod None; None; 挑战 :mod None; None; 挑战 :quant 1; 挑战 :unit None; None; 挑战 :temporal 本季; 晋身-00 :ARG0 设计师; 晋身-00 :mod 能够; 能够; 晋身-00 :ARG2 时装周 ... (8 more)
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 设计师 :mod 四强; 四强; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; 设计 :unit 款; 款; 包含-01 :aspect state; 系列 :unit 个; 个; 系列 :topic 秋装 ... (22 more)
  you have, the gold does not: 设计师 :mod None; None; 设计师 :quant 4; monetary-quantity :unit None; None; 系列 :unit None; None; 系列 :mod None; None; 设计 :unit None; None; 运用-01 :temporal 内; temporal-quantity :unit None; None ... (21 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and; and :op1 须-01; 设计师 :mod 四强; 四强; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; 款; include-91 :ARG1 设计-01 ... (22 more)
  you have, the gold does not: but-91; but-91 :ARG1 None; None; None :op1 须-01; 设计师 :quant 4; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit None; None; 系列 :part 设计 ... (15 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 设计师 :mod 三强; 三强; 须-01 :ARG1 and; and; and :op1 运用-01; 时间 :mod 剩下; 剩下; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿 ... (30 more)
  you have, the gold does not: s33and; s33and :op1 须-01; 设计师 :quant 3; 须-01 :ARG1 运用-01; 时间 :mod None; None; 工作 :mod None; None; 工作 :topic 系列; 系列 :mod None; None; 系列 :mod None; None; s33and :op2 试衣-01 ... (18 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 冠军 :mod 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 点出-01 :aspect performance
  you have, the gold does not: 冠军 :temporal 本季; 选出-01 :manner 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :topic 系列; 系列 :possessor 设计师; 设计师; 设计师 :quant 3; 选出-01 :mod 会; 会
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: identity-91 :ARG1 本集; 本集; identity-91 :ARG2 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 回顾-01 :aspect performance; 回顾-01; 设计师 :quant 所有; 所有; 设计师 :part implicit-argument ... (10 more)
  you have, the gold does not: identity-91 :ARG1 集; 集; 集 :mod None; None; identity-91 :ARG2 回顾; 回顾; 回顾 :mod 季; 季 :ord None; None; None :value 11; None :value 11; 设计师 :quant None; None; 设计师 :mod 季 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 首播-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (本季(s3) :same-entity 本季(s4)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 得到-01(s5)); (author :full-affirmative 设计-01(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 获得-01(s5)) ... (277 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 首播-01(s1)); (present-reference :overlap identity-91(s1)); (present-reference :overlap 有别于-00(s2)); (document-creation-time :before 进行-04(s2)); (进行-04(s2) :overlap identity-91(s2)); (进行-04(s2) :overlap 有别于-00(s2)); (author :full-affirmative 有别于-00(s2)); (author :full-affirmative identity-91(s2)); (present-reference :overlap identity-91(s3)); (document-creation-time :before 担任-01(s3)); (担任-01(s3) :overlap identity-91(s3)); (author :full-affirmative 得到-01(s5)); (author :full-affirmative 获得-01(s5)); (magazine(s3) :same-entity magazine(s5)); (来到-01(s7) :overlap 分为-01(s7)); (present-reference :overlap identity-91(s7)); (author :full-affirmative identity-91(s7)); (author :full-affirmative 分为-01(s7)); (author :neutral-affirmative 代表-01(s8)); (须-01(s8) :unspecified 为-02(s8)); (document-creation-time :before 获得-01(s9)); (获得-01(s9) :overlap have-91(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative 获得-01(s9)); (author :full-affirmative 完成-01(s9)); (author :full-affirmative 豁免-01(s9)); (须-01(s10) :unspecified 设计-01(s10)) ... (100 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 有关-01 :ARG2 设计-01; 设计-01 :aspect performance
  you have, the gold does not: and; and :op1 identity-91; name :op3 "第十一季"; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 有关-01 :ARG1 设计-01; 设计-01 :aspect state; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 以往; 有别-01 :aspect state; 赛季 :mod 团体; 团体; 挑战赛 :quant 所有; 所有; 形式 :mod 队制; 进行-04 :aspect performance
  you have, the gold does not: and :op1 有别于-00; 有别于-00; 有别于-00 :ARG1 本季; 有别于-00 :ARG2 季; 季; 季 :mod None; None; 季 :quant None; None; 有别于-00 :aspect state; 赛季 :mod None; None; identity-91 :aspect state; 挑战赛 :quant None ... (7 more)
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 名模 :mod 超级; 超级; identity-91 :mod 同样; 评审 :mod 常座; 常座; 专栏 :mod 时尚; 时尚; have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; name :op3 "杂志"; 担任-01 :aspect performance; 取代-01 :ARG1 person ... (13 more)
  you have, the gold does not: 主持人 :possessor 本季; 主持人 :mod 同样; 名模 :mod None; None; 评审 :mod None; None; 总监 :possessor magazine; 专栏 :mod None; None; 担任-01 :mod 会; 会; 担任-01 :aspect state; 取代-01 :ARG1 individual-person; 取代-01 :place 位置 ... (14 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔; 头衔 :mod 冠军; 冠军; 争取-01 :aspect performance
  you have, the gold does not: 争取-01 :ARG1 头衔; 头衔 :mod None; None; 争取-01 :aspect activity
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 得到-01; 设计师 :mod 冠军; 冠军; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; name :op1 "美丽佳人"; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别; 特别; 专访-01 :aspect performance ... (40 more)
  you have, the gold does not: 设计师 :mod None; None; 得到-01 :mod 可; 可; and :op1 专访; 专访; 专访 :mod None; None; 专访 :place 内页; magazine :part 内页; name :op1 "美丽"; name :op2 "佳人"; and :op2 汽车; 汽车 ... (25 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 设计师 :mod 冠军; 冠军; 胜出-01 :aspect performance; 得到-01 :ARG1 and; and; and :op1 机会; identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01 :ARG0 magazine; name :op1 "美丽佳人"; 刊登-01 :aspect performance; and :op2 monetary-quantity; 25000 ... (2 more)
  you have, the gold does not: s6and; s6and :op1 得到-01; 设计师 :mod None; None; 得到-01 :ARG1 None; None; None :op1 机会; 机会 :purpose 刊登-01; 刊登-01 :ARG1 magazine; name :op1 "美丽"; name :op2 "佳人"; 刊登-01 :ARG2 模特儿; 刊登-01 :aspect process; None :op2 monetary-quantity ... (7 more)
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 设计师 :unit 位; 位; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; identity-91 :ARG1 本季; 赛季 :manner 团体; 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 队 :quant 2; 分-01 :temporal 事先 ... (2 more)
  you have, the gold does not: 设计师 :unit None; None; 告知-01 :mod 并; 告知-01 :ARG1 identity-91; identity-91 :ARG1 赛季; 赛季 :temporal 本季; 赛季 :mod None; None; 赛季; 赛季 :mod None; identity-91 :aspect state; 告知-01 :ARG2 设计师; and :op3 分为-01; 分为-01 ... (9 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计师 :mod 每位; 每位; 为-02 :aspect state; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance; 设计-01 :aspect performance
  you have, the gold does not: 设计师 :quant None; None; 代表-01 :mod None; None; 风格 :possessor 设计师; 为-02 :aspect process
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; 每队; have-91 :ARG1 and; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 1000; identity-91 :aspect state; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1 ... (6 more)
  you have, the gold does not: 设计师 :mod None; None; have-91 :ARG2 and; identity-91 :ARG2 None; None; None :quant 1000; None :unit None; None; identity-91 :ARG2 None; None; None :quant 1; None :unit None; None; 获得-01 :mod 会 ... (2 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and; and :op1 须-01; 设计师 :part 队; 队; 队 :mod 每; 每; 包含-01 :ARG1 and; and; and :op1 侍应服; 侍应服; 侍应服 :mod 男; 男; and :op2 侍应服; 侍应服 ... (32 more)
  you have, the gold does not: s10and; s10and :op1 须-01; 设计师 :mod None; None; 制服 :unit None; None; 制服 :mod None; None; 包含-01 :ARG1 None; None; None :op1 服; 服; 服 :mod None; None ... (30 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: 设计师 :part 每队; 每队; have-91 :ARG1 and; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 500; identity-91 :aspect state; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1 ... (12 more)
  you have, the gold does not: 设计师 :mod None; None; have-91 :ARG2 and; identity-91 :ARG2 None; None; None :quant 500; None :unit None; None; identity-91 :ARG2 None; None; None :quant 1; None :unit None; None; 获得-01 :mod 不仅 ... (10 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and; and :op1 须-01; 设计师 :part 队; 队; 队 :quant 2; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01; 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91 ... (43 more)
  you have, the gold does not: s12and; s12and :op1 须-01; 设计师 :mod None; None; 礼服 :unit None; None; 礼服 :purpose None; None; None :ARG1 product; product; product :name name; product :mod None; None; None :aspect process ... (17 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 1200; identity-91 :aspect state; and :op2 时间 ... (43 more)
  you have, the gold does not: s13andx; s13andx :op1 have-91; 设计师 :mod None; None; have-91 :ARG2 s13andx; s13andx; s13andx :op1 预算; identity-91 :ARG2 None; None; None :quant 1200; None :unit None; None; s13andx :op2 时间; identity-91 :ARG2 None ... (42 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 设计师 :part 每队; 每队; 作为-01 :ARG1 and; and; and :op1 花; and :op2 素材; 素材 :material 五金; 五金; 材料 :place 挑战; 设计 :unit 款; 款; 包含-01 :aspect state; 设计-01 :aspect performance; 作为-01 :aspect state
  you have, the gold does not: 设计师 :mod None; None; 作为-01 :ARG1 None; None; None :op1 花; None :op2 素材; 素材 :mod None; None; 材料 :possessor 挑战; 设计 :unit None; None; 作为-01 :aspect process; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 设计师 :part 每队; 每队; have-91 :ARG1 and; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 2500; identity-91 :aspect state; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 2 ... (6 more)
  you have, the gold does not: 设计师 :mod None; None; have-91 :ARG2 and; identity-91 :ARG2 None; None; None :quant 2500; None :unit None; None; identity-91 :ARG2 None; None; None :quant 2; None :unit None; None; 获得-01 :mod 会 ... (2 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: 设计师 :part organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员 :quant 2; 队员 :unit 名; 名; organization :part 队员; organization; organization :name name; 加入-01 :ARG1 organization; 选择-01 :place 挑战; 挑战; 挑战 :mod 本次 ... (13 more)
  you have, the gold does not: 设计师 :possessor team; team; team :name name; 选择-01 :ARG1 加入-01; 队员 :quant None; None; 队员 :unit None; None; 队员 :possessor team; team; team :name name; 加入-01 :ARG1 team; 选择-01 :mod 可; 可 ... (10 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: 选择-01 :ARG0 organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员 :unit 名; 名; 队员 :quant 1; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person ... (2 more)
  you have, the gold does not: 选择-01 :ARG0 team; team; team :name name; 选择-01 :ARG1 加入-01; 队员 :quant None; None; 队员 :unit None; None; 队员 :possessor team; team; team :name name; 加入-01 :ARG1 team; 加入-01 :aspect performance; 选择-01 :mod 并 ... (11 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计师 :part 每队; 材料 :place 挑战; 挑战 :mod 本次; 本次; 礼裙 :unit 款; 款; 礼裙 :topic 晚会; 晚会 :mod 毕业; 毕业; 设计-01 :aspect performance; 作为-01 :aspect state; 设计师; 设计师 :mod 剩下; 剩下 ... (5 more)
  you have, the gold does not: 设计师 :mod None; None; 设计师 :quant None; None; 材料 :possessor 挑战; 挑战 :mod None; None; 礼裙 :unit None; None; 礼裙 :mod 晚会; 晚会 :mod None; None; 作为-01 :aspect process; 须-01 :mod 每队 ... (4 more)
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; have-91 :ARG2 时间; 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1 ... (44 more)
  you have, the gold does not: empty
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 挑战 :mod 本次; 本次; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1; ordinal-entity :unit 个; 个; ordinal-entity :range 本季; ordinal-entity :mod 最后 ... (4 more)
  you have, the gold does not: 优胜者 :possessor 挑战; 挑战 :mod None; None; 淘汰-01 :place 挑战; 挑战 :quant None; None; 挑战 :mod None; None; 挑战 :temporal 本季; 获得-01 :mod 会; 会; 获得-01 :aspect process
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and; and :op1 须-01; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队 :quant 1; implicit-predicate :aspect state; and :op2 须-01; 须-01; 须-01 :ARG1 and; and ... (40 more)
  you have, the gold does not: s21and; s21and :op1 须-01; 须-01 :manner 队; 队 :quant None; None; 队 :mod None; None; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :purpose 设计-01; 布料 :mod None; None ... (17 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG2 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 200; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; have-91 :purpose 购买-01; 布料 :mod 其他; 其他; 购买-01 :aspect performance ... (12 more)
  you have, the gold does not: 设计师 :mod None; None; have-91 :ARG2 and; and :op1 预算; identity-91 :ARG2 None; None; None :quant 200; None :unit None; None; 预算 :purpose 购买-01; 布料 :mod None; None; and :op2 时间; identity-91 :ARG2 None ... (8 more)
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG1 and; and; and :op1 计算机; 计算机 :mod 笔记本; 笔记本; and :op2 monetary-quantity; monetary-quantity :value 10000; monetary-quantity :unit 美元; 美元; 提供-01 :aspect performance; 获得-01 :aspect performance
  you have, the gold does not: 获得-01 :ARG1 None; None; None :op1 计算机; 计算机 :mod None; None; None :op2 提供-01; monetary-quantity :quant None; None; monetary-quantity :unit None; None; 获得-01 :mod 会; 会; 获得-01 :aspect process
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and; and :op1 进行-04; 挑战 :quant 所有; 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 挑战 :mod 本次; 本次; 进行-04 :aspect performance ... (27 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 告知-01 :ARG1 进行-04; 挑战 :quant None; None; 挑战 :temporal 起; 挑战 :mod None; None; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式; identity-91 :ARG2 队制; 进行-04 :polarity -; 进行-04 :aspect habitual ... (27 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计师; 设计-01 :ARG1 时装; 时装; 时装 :unit 套; 套; 时装 :quant 1; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志 ... (39 more)
  you have, the gold does not: empty
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; 穿-01 :ARG1 设计; 设计; 设计 :mod 优胜; 优胜; 穿-01 :aspect performance; 刊载-01 :ARG0 封面; 封面 :part magazine; name :op1 "美丽佳人"; name :op2 "美国版"; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: and :op1 穿着-01; 穿着-01; 穿着-01 :ARG0 individual-person; 穿着-01 :ARG1 设计-01; 设计-01; 设计-01 :mod None; None; 穿着-01 :mod 会; 会; 穿着-01 :aspect process; 刊载-01 :ARG1 设计-01; 刊载-01 :place 封面; 版 :part 封面; 版 ... (6 more)
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 前往-01 :ARG1 时尚之都; 时尚之都; 时尚之都 :place continent; continent; continent :name name; name :op1 "欧洲"; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; and; and :op1 city; and :op2 city; and :op3 city; and :op4 city ... (19 more)
  you have, the gold does not: 助手 :mod None; None; 前往-01 :mod 分别; 分别; 前往-01 :ARG1 None; None; None :op1 city; None :op2 city; None :op3 city; None :op4 city; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :unit None; None ... (6 more)
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: 挑战 :mod 本次; 本次; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 运用-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "Michelle"; 淘汰-01 :ARG1 individual-person; 淘汰-01; 淘汰-01 :mod 险; 险 ... (24 more)
  you have, the gold does not: and :op1 identity-91; 挑战 :mod None; None; 挑战 :mod None; None; 运用-01 :ARG1 生死战; 运用-01 :ARG0 s28mi; 机会 :ord None; None; None :value 2; 给予-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural ... (12 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; 设计师 :mod 每位; 每位; have-91 :ARG1 and; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 1000; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 天 ... (3 more)
  you have, the gold does not: have-91 :ARG1 设计师; 设计师 :quant None; None; have-91 :ARG2 and; identity-91 :ARG2 None; None; None :quant 1000; None :unit None; None; identity-91 :ARG2 None; None; None :quant 2; None :unit None; None
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :mod 本次; 本次; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; 最后; ordinal-entity :unit 场; 场; identity-91 :mod 同样; 同样; 设计师 :ARG1 晋身-00; 晋身-00 :aspect performance ... (2 more)
  you have, the gold does not: 挑战 :mod None; None; 挑战 :mod None; None; 挑战 :quant None; None; 挑战 :unit None; None; 挑战 :mod None; None; 挑战 :temporal 本季; 晋身-00 :ARG0 设计师; 晋身-00 :mod None; None ... (5 more)
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 设计师 :mod 四强; 四强; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 10000; identity-91 :aspect state; 设计 :unit 款; 款; 包含-01 :aspect state ... (33 more)
  you have, the gold does not: 设计师 :mod None; None; 设计师 :quant None; None; identity-91 :ARG2 None; None; None :quant None; None; None :unit None; None; 运用-01 :temporal 内; 内 :op1 None; None; None :quant None ... (35 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 设计师 :mod 四强; 四强; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列 ... (21 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 设计师 :mod None; None; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit None; None; 系列 :part 设计; 展示-01 :recipient 评审 ... (8 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 设计师 :mod 三强; 三强; 须-01 :ARG1 and; and; and :op1 运用-01; 时间 :mod 剩下; 剩下; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿 ... (31 more)
  you have, the gold does not: 设计师 :mod None; None; 须-01 :ARG1 None; None; None :op1 运用-01; 时间 :mod None; None; 工作 :mod None; None; 工作 :topic 系列; 系列 :mod None; None; None :mod None; None ... (17 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 冠军 :mod 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 点出-01 :aspect performance
  you have, the gold does not: 冠军 :temporal 本季; 选出-01 :manner 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :possessor 系列
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: identity-91 :ARG1 本集; 本集; identity-91 :ARG2 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 回顾-01; 设计师 :quant 所有; 所有; 设计师 :part implicit-argument; 往事 :mod 本季 ... (10 more)
  you have, the gold does not: identity-91 :ARG1 集; 集; 集 :mod None; None; identity-91 :ARG2 回顾; 回顾; 回顾 :topic 季; 季 :ord None; None; None :value 11; 设计师 :mod None; None; 设计师 :mod None; None ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 首播-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 取代-01(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (本季(s3) :same-entity 本季(s4)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)) ... (370 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 首播-01(s1)); (document-creation-time :before 进行-04(s2)); (document-creation-time :before 担任-01(s3)); (author :full-affirmative 得到-01(s5)); (magazine(s3) :same-entity magazine(s5)); (须-01(s8) :unspecified 为-02(s8)); (author :neutral-affirmative 代表-01(s8)); (author :full-affirmative have-91(s9)); (document-creation-time :before s10and(s10)); (author :full-affirmative s10and(s10)); (document-creation-time :before and(s11)); (author :full-affirmative and(s11)); (document-creation-time :before s12and(s12)); (author :full-affirmative s12and(s12)); (document-creation-time :before s13andx(s13)); (author :full-affirmative s13andx(s13)); (individual-person(s3) :same-entity individual-person(s13)); (document-creation-time :before 须-01(s14)); (author :full-affirmative 须-01(s14)); (document-creation-time :before and(s15)); (author :full-affirmative and(s15)); (document-creation-time :before consecutive(s16)); (author :full-affirmative consecutive(s16)); (document-creation-time :before consecutive(s17)); (author :full-affirmative consecutive(s17)); (team(s16) :same-entity team(s17)); (name(s16) :same-entity team(s17)) ... (23 more)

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
