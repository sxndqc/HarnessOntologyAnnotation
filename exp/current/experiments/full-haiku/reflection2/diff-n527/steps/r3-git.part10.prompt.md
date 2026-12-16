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

- READ FIRST: most points are lost to structure, not to labels. In doc 15 run 1 began with a disclaimer, wrote nearly every node bare and truncated sentences 30–33. In doc 16 (59 sentences) run 1 wrote two `# ::snt 31` blocks (the first empty), put `...` in a graph and wrote roles with no child (`:time? )`). In doc 17 (60 sentences) run 2 left sentences 20–59 EMPTY and ended with a long apology, and run 1 wrote sentence 29 as `(also? )` and lost sentence 30. In t0001 (51 sentences) run 1 wrote sentences 17–51 as one-node PLACEHOLDERS (`(s17a / 刊登-placeholder)`) and put `八卦-00-placeholder-removed` and `:possessor-of-placeholder-removed` inside graphs; run 2 wrote `(有-03?)`, `:consecutive?`, `(s42i / ORG)` and `版面-type`. All of these scored nothing on the second half. Every sentence, including the last one, gets exactly one complete graph with a variable on every node. Never write the word placeholder, a `?` or a suffix that is not a PropBank sense. When a sentence is long or hard, or you are running short, write a SIMPLER graph (the main predicate, its arguments, the clauses joined by and; e.g. 引用-01 :ARG0 paper :ARG1 (报导-01 :ARG1 main-event)), never a skipped, placeholder or partial one. Never write a preface or a closing comment about the quality of the output: the answer is the graphs and the document block, nothing else.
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
- Never merge tokens either: one op per token. Brackets 《 》 go in the name for game titles (game "《" "名" "侦探" … "》") and for newspapers and periodicals written with them: the t0001 gold wrote (newspaper "《" "世界" "新闻" "周报" "》"), "《" "大纪元" "时报" "》" and "《" "时代" "商报" "》" in about 40 mentions. Without brackets in the text, there are none in the name (新华网 → "新华网"). For TV episodes, series, films, books, laws and articles, leave the brackets out: 《 戴 立克 的 进化 》 → (show "戴" "立克" "的" "进化"); 《 异世 奇人 》 → (show "异世" "奇人"); 《 科学 怪人 》 (film) → (work-of-art "科学" "怪人"); 《 中华 人民 共和国 国歌 法 》 → (law "中华" "人民" "共和国" "国歌" "法"). A one-token name stays one op: 帝国大厦 → (building :op1 "帝国大厦"), 中央公园 → (park :op1 "中央公园"), 纽约市 → (city :op1 "纽约市"). Never split it into "帝国" "大厦".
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
- A recap of a TV season, competition, episode plot or production history (天桥 骄子 第十一季, 本次 挑战, an episode's plot, filming and reviews) is past, even when it uses 会 / 可 / 须. In such a recap, 会 and 可 are NOT nodes: write no :mod (会) and no :mod (可). The 会 events (获得, 得到, 穿, 采用, 协助, 选出) take :aspect performance, never process or activity. 可 V shows up only as (author :neutral-affirmative V). 须-01 stays (state), with its embedded events as performance. Temporal links: the sentences that RETELL AN EPISODE'S PLOT (doc 16, sentences 5–30) are chained like narrated fiction, (previous-sentence event :after current event), with (document-creation-time :before e) only on the first plot event. The sentences on production, filming, ratings and reviews (doc 16, sentences 31–59) each get their own (document-creation-time :before main), with that sentence's other events chained to its main event. Write temporal and modal triples for EVERY sentence down to the last one.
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
- A concept is ONE token with no space inside: never `(x / 加沙 地带)` or `:mod (本次 挑战)`; write (挑战 :mod (s19b / 本次)). A multi-token place is a named entity or a :mod chain. Every variable you point to must be defined INSIDE the one root graph of the same sentence: never write a second top-level graph for a node (run 2 of t0006 wrote `(s28mi / …)` after the root and lost sentence 28, and lost all of sentences 19 and 25 to `(本次 挑战)`). Run 1 of t0018 lost the WHOLE of sentence 8 to `(s8gg2 / 加沙 地带)` and an undefined `s8g2`. When you want to reuse a node, define it at its first mention inside the graph, then reuse the bare variable.
- Entity concepts nested inside roles need variables too: `:ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆))`, `:extent (s18d / distance-quantity :quant 2.43 :unit (s18k / 公里))`, `:quant (s6q / 二) :unit (s6u / 代)`, `:quant (s25q / 有)`. Run 1 of t0018 wrote every ordinal-entity bare, and run 2 wrote `:unit (辆)`, `(identity-91`, `(have-91` and `distance-quantity` bare.
- 以方 / 以色列 方面 / 美方 → the named country node itself (country "以色列"), with no 方 node. A bare country word such as 以色列 is always (country :name …), never a plain (以色列) node. 哈马斯 → armed-organization.
- Members picked out of a group: 遇难者 中 1 人 为 A ， 1 人 来自 B … → (include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 …) :ARG2 (遇难者)); 31 人 死亡 ， 其中 27 人 为 儿童 → (人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童))))). Never :part-of. 来自 X → (来自-01 :ARG0 person :ARG1 X). X 籍 / X 国籍 → (nationality :name …), not country.
- Plans and applications: 计划-01 takes :aspect endeavor, not performance. The planned or applied-for events under 计划 / 申请 (售-01, 发展-05, 转型-01, 加入-02, 创办-01, 改为-01) take :aspect process. 申请-01 itself stays performance (t0003 gold).
- 无意 V → (无意-01 :ARG0 x :ARG1 V :aspect state), with no :polarity on V. 难以 V → no 难以 node: V is written plainly, plus (author :partial-negative V) (t0003 gold: 认为 温哥华 地区 难以 支持 … → 支持-01 partial-negative).
- 设 / 设于 / 设在 (headquarters, branch, slot is located at) → (设-01 :ARG1 thing :ARG3 place), never 设于-00 or exist-91. 设有 → (设有-01 :ARG0 owner :ARG1 thing). 介乎 X 和 Y → (介乎-01 :ARG0 thing :ARG1 (range :op1 X :op2 Y)), never between, and or 介乎-00.
- Clock times go to the 24-hour form when the text says 晚 / 晚间 / 当晚: 每晚 7 : 30 → (date-entity :time (s28h / h19m30)); 当晚 11 : 30 → h23m30; 01 : 30 → h01m30. A time is always inside a date-entity, never :time on an event. 每天 alone → :frequency (每天); 每天 两次 → rate-entity-91.
- The channels a TV station runs (城市 2 高清 台, Talentvision II, a 主 频道 named in parentheses) → broadcast-program with all name tokens. The station itself (城市 电视) → company. A shopping mall (列治文 时代坊 商场) → building with all tokens.
- A title with NO name in the same phrase (他 是 委员, a list of titles) → (委员 :ARG3-of (sNh / have-org-role-91 :ARG2 org)), holder left implicit. A title written right before or after a NAME (前 美国 总统 柯林顿, 伊拉克 前 总统 萨达姆, X 学会 会长 、 Y 科学院 院士 Z) → (individual-person Z :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (总统 :mod (前)))), one have-org-role-91 per title (t0001 gold). The title word is always the head of ARG3, with 前 as its :mod, never (前 :mod 总统). 他 (也) 是 TITLE1 、 TITLE2 … → (identity-91 :ARG1 他 :ARG2 (and :op1 (委员 :ARG3-of (have-org-role-91 :ARG2 org1)) :op2 (主席 :ARG3-of …))), never have-org-role-91 nodes as ops of the root. 第十一届 、 十二届 全国 政协 委员 → the ordinals go on the organization: (political-organization "全国" "政协" :ord (and :op1 (ordinal-entity :value 11 :unit (届)) :op2 (ordinal-entity :value 12 :unit (届)))). 首任 主席 → (主席 :mod (首任)).
- A clause whose subject is left out (a biography line such as 1990 年 … 任 X 团长; 2004 年 自办 …; 翌年 举办 …; 2011 年 被 … 授予 …) → its argument is (sNi / implicit-argument), linked by :same-entity to the previous mention. Do not fill in a person or the name (t0005 gold, 4 sentences).
- X 因 Y 而 Z (Z happens because of Y, a non-physical reason: 因 曾 担任 … 而 知名) → (have-reason-91 :ARG1 Z :ARG2 Y) as the root, as in the t0005 gold. Never :cause here.
- Quantity and unit leaves are where bare nodes still slip in: `:quant (s7q / 一些)`, `:quant (s23q / 更多)`, `:quant (s30q / 几) :unit (s30u / 次)`, `:quant (s31q / 几十) :unit (s31u / 处)`, `:unit (s9u / 岁)`, `:unit (s27u / 年)`. A re-entrancy is the bare variable with no parenthesis: `:op1 s31b`, never `(s31b)`. A two-token modifier is a chain: (情结 :mod (s34z / 主义 :topic (s34a / 爱国))), never (爱国 主义). Run 1 of t0005 lost sentences 34 and 40 this way, and run 2 left every quant and unit bare.
- Senses and forms from t0005: 呼吁 + an action → (呼吁-01 :ARG0 x :ARG2 action), 呼吁-02 only for a bare appeal; 获评 为 / 被 评为 → (评为-01 :ARG1 person :ARG2 title); 第四届 X 奖 → (award :name (…without 第四届) :ord (ordinal-entity :value 4 :unit (届))); a quoted honorific (“德艺双馨 的 名师 名家”) → plain nouns (and :op1 (名师 :mod (德艺双馨)) :op2 (名家 …)), not an award; 连续 N 年 都 V (every year) → V :aspect habitual :frequency (连续); 表决 通过 X → (表决-01 :ARG0 meeting :ARG1 (通过-01 :ARG1 X)). Sequential clauses of a life story (考入 … ， 才 开始 …; 当选 … ， 进入 政界 … ， 连任) → consecutive, not and.
- Distributive and group subjects (t0006 gold): 每队 设计师 → (设计师 :part (s9p / 每队)); 两队 设计师 → (设计师 :part (s12q / 队 :quant 2)); 每位 设计师 → (设计师 :mod (s8m / 每位)). Never :quant (每队). Named teams in a contest (梦之队, 保持真我队) → organization, never team; X 的 队员 → (队员 :part-of (organization X)).
- A season number written after a show title is not part of the name: 天桥 骄子 第十一季 → (show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季))). 本季 最后 一场 挑战 → (挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季))), never :quant 1 plus :temporal.
- Senses from t0006: 有别于 → (有别-01 :ARG0 本季 :ARG1 (各季)), never 有别于-00. 分为 两队 → 分-01 (:ARG0 divider, :ARG1 thing divided, :ARG2 parts). 争取 冠军 头衔 → (争取-01 :ARG2 (头衔)). 用作 X 的 礼服 → (礼服 :ARG1-of (用作-01 :ARG2 X)), never :purpose. 穿着 → 穿-01. N 款 设计 of 其 系列 当中 → (设计 :ARG1-of (include-91 :ARG2 (系列))), never :part-of.
- Document-level triples go on EVERY event node, never on the and / consecutive / but-91 root. Run 2 of t0006 wrote only one temporal and one modal triple per sentence, all on the root (s10a, s11a, s16c …), and scored almost nothing at the document level. For each sentence, list each predicate and -91 node of the graph and give each one a temporal parent and an author modal triple.
- Circulation and amounts of an event: X 发行量 达到 / 跌至 N 份 → (达到-01 / 跌-01 :ARG0 (量 :quant-of (发行-01 :ARG1 X) :ARG1-of (have-quant-91 :ARG2 N :unit (份)))), as in the t0001 gold. Never (发行量 :possessor X) with (份 :quant N) as ARG1. 至 2007 年 → :temporal (date-entity :year 2007), with no 至 node; 直到 2012 年 → :temporal (直到 :op1 (date-entity …)).
- Named-entity types from t0001: NASA → government-organization; 地球 / 火星 / 月球 → planet (地球 活动 → :place (planet "地球")); 前 苏联 → (country-region "前" "苏联"); 犹太人 → (人 :mod (ethnic-group "犹太")); 艾滋 → disease; 美军 → armed-organization; 美国 空军 → armed-organization "美国" "空军"; 纳粹 → political-party; 民主党 → political-party; 白宫 and 美国 参议院 (as a place) → building; 夏威夷 → state; 哈伯 望远镜 → product; 2000 年 总统大选 → event; 学会 / 科学院 → academic-organization; TV news sites (新唐人 电视, 中央 电视台 网站) cited as sources → newspaper. One-token titles such as 第一夫人 stay whole.
- Small forms from t0001: 据传 → :mod (据传) on the reported event, never a 据传-01 root. 其中 (among them) → :mod (其中), never dropped. 被 指 / 被 称为 / 被 评为 → no added agent node (no 人 :ARG0-of 指-01). 看起来 → (看-05 :ARG0 thing). Four-character idiom adjectives (荒诞不经, 不明就里, 龇牙裂嘴) → :mod nodes, or have-mod-91 (:ARG1 thing :ARG2 (荒诞不经)) when they are the predicate; never -01 events. 奇闻 轶事 are two tokens and two nodes.
- Plot narration (doc 16 gold): sequential clauses of a plot (A ， 并 B; A 后 B; A ， B ， C 离开) → consecutive, not and. 试图 V → (试图-01 :ARG0 x :ARG1 V :aspect endeavor or performance) as the head, never :mod (试图) or :purpose V. 故 / 于是 / 因而 / 故此 between clauses → (have-reason-91 :ARG1 result :ARG2 cause) as the root; 为此 at the start of a clause → :purpose or :reason (thing :refer-person 3rd :refer-number singular). 协助 X V → (协助-02 :ARG0 helper :ARG1 X :ARG2 V); 协助-01 only when no person helped is named. 不 敌 → 不敌-01 (ARG0 the loser, ARG1 the stronger side).
- 系列 3 的 第 5 集 → (集 :ord (ordinal-entity :value 5) :part (系列 :ord (ordinal-entity :value 3) :part (show …))); a series number is :ord, never :quant 3. 名列 第 7 → (名列-01 :ARG0 show :ARG1 (ordinal-entity :value 7) :place (排行榜 …)). 设在 1930 年 → :ARG2 (date-entity :year 1930); 1930 年代 → (date-entity :era 1930); 大 萧条 as a period → (date-entity :era (大萧条)).
- Doc 16 again lost most of its graphs: run 2 left sentences 32–59 empty and run 1 lost about 20 sentences. One bad node scores the whole sentence as nothing. The forms that did it: phrases as concepts (`(十多分钟 后)`, `(不久 后)`, `(早 在 1966 年)`, `(道别 外)`, `(3 天)`, `(猪 奴隶)`, `(化学 反应)`, `(以 … 为主)`); bare `:ord (ordinal-entity …)` and `:unit (台)`; `?` roles (`:poss?`, `:location?`, `:ARG0-of? )`); invented `:location`, `:accompany`, `:and-js`, `:consequence`, `:contrast`; an extra `)` or a second top-level graph; a `# Note:` line. The right forms: 十多 分钟 后 → (后 :op1 (temporal-quantity :quant (十多) :unit (分钟))); 不久 后 → (后 :op1 (不久)); 3 天 → (temporal-quantity :quant 3 :unit (天)); 猪 奴隶 → (奴隶 :mod (猪)); with Y → :companion; 位于 X → (位于-01 :ARG1 X). If you cannot build a part, leave it out: never write a fragment.

## Edits so far (most recent last)

- applied add: Both runs wrote :cause for 因…而知名
- applied modify: The t0005 biography gold has no :quote; the runs added it everywhere
- applied add: Bare quant/unit leaves and malformed nodes in both t0005 runs
- applied add: Recurring sense and structure misses in both t0005 runs
- applied modify: Both t0006 runs wrote :mod 会/可 and process aspect; the gold has neither node and uses performance
- applied add: Both runs wrote :quant/:mod 每队 and team + :possessor
- applied add: Both runs put 第十一季 in the name and wrote last-of-season as quant + temporal
- applied add: Recurring sense misses in both runs of t0006
- applied modify: Run 2 of t0006 lost three whole sentences to two-token concepts and a second graph
- applied add: Run 2 of t0006 put one triple per sentence on the root and ignored embedded events
- applied modify: Run 1 of t0001 lost sentences 17–51 to placeholders
- applied modify: The t0001 gold kept 《 》 in newspaper names; both runs lost 5 triples per mention
- applied modify: The t0001 gold gives a named holder :ARG1-of; the old wording said never ARG1
- applied add: Both runs misbuilt 发行量 sentences
- applied add: Many NE types were missed in both runs of t0001
- applied add: Recurring small misses in both t0001 runs
- applied modify: The doc 16 gold chains the plot sentences and uses document-creation-time only for the production and review sentences; the old line forbade the chaining
- applied add: Both runs of doc 16 used and, :mod 试图, consecutive for 故, and 协助-01 where the gold did otherwise
- applied add: Both runs wrote :quant 3, a bare 1930年 node and the ordinal on the chart in doc 16
- applied add: Structural failures again cost both runs of doc 16 most of their score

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

# ::snt 1
(s1h / 举行-01 :aspect performance
    :ARG0 (s1g / individual-person :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91 :ARG2 (s1x / 歌手 :place (s1u / country :name (s1un / name :op1 "美国"))) :aspect state))
    :ARG1 (s1c / 演唱会)
    :place (s1v / sports-facility :name (s1vn / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22))

# ::snt 2
(s2b / 爆炸-01 :aspect performance
    :temporal (s2l / 临近-01 :aspect state :ARG0 (s2c / 演唱会) :ARG1 (s2w / 尾声))
    :temporal (s2d / date-entity :time (s2h / h22m33) :timezone (s2z / 时间 :mod (s2r / 当地)))
    :cause-of (s2a / and
        :op1 (s2x / 死亡-01 :aspect performance :ARG1 (s2p / 人 :quant 23))
        :op2 (s2y / 伤-01 :aspect performance :ARG1 (s2q / 人 :quant 119))))

# ::snt 3
(s3b / 爆炸-01 :aspect performance
    :place (s3r / 区域 :mod (s3s / 体育场))
    :temporal (s3d / date-entity :day (s3q / 当晚) :time (s3h / h22m33))
    :temporal (s3l / 临近-01 :aspect state
        :ARG0 (s3c / 演唱会 :mod (s3w / 巡回)
            :possessor (s3g / individual-person :name (s3gn / name :op1 "格兰德"))
            :mod (s3e / event :name (s3en / name :op1 "危险" :op2 "女人")))
        :ARG1 (s3t / 尾声)))

# ::snt 4
(s4a / and
    :op1 (s4d / 达-01 :aspect state
        :ARG0 (s4c / 观众 :mod (s4f / 现场))
        :ARG1 (s4p / 人 :quant 21000)
        :degree intensifier)
    :op2 (s4l / 离开-01 :aspect activity
        :ARG0 (s4r / 人士 :quant (s4q / 大批))
        :ARG1 (s4y / 体育场)
        :temporal (s4e / 事发-01 :aspect performance))
    :op3 (s4j / 聚集-01 :aspect performance
        :ARG0 s4r
        :ARG1 (s4h / 大堂)
        :purpose (s4b / 购买-01 :aspect performance :ARG0 s4r :ARG1 (s4g / 纪念品))))

# ::snt 5
(s5a / and
    :op1 (s5b / 宣布-01 :aspect performance
        :ARG0 (s5p / 警察 :place (s5r / local-region :name (s5n / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5e / 事件)
        :ARG2 (s5k / 袭击-01 :aspect performance :mod (s5l / 恐怖)))
    :op2 (s5c / 认定-02 :aspect performance
        :ARG0 s5p
        :ARG1 (s5t / thing :refer-number singular :refer-person 3rd)
        :ARG2 (s5h / 袭击-01 :aspect performance :mod (s5q / 自杀))))

# ::snt 6
(s6a / and
    :op1 (s6b / identity-91 :aspect state
        :ARG1 (s6t / thing :refer-number singular :refer-person 3rd)
        :ARG2 (s6k / 袭击-01 :aspect performance :mod (s6l / 恐怖)
            :ARG1-of (s6d / have-degree-91 :ARG2 (s6w / 惨重-01 :aspect state) :ARG3 (s6m / 最))
            :range (s6r / 以来 :op1 (s6e / event :name (s6en / name :op1 "伦敦" :op2 "七七" :op3 "爆炸案")))
            :place (s6p / country :name (s6pn / name :op1 "英国"))))
    :op2 (s6n / identity-91 :aspect state
        :ARG1 (s6t2 / thing :refer-number singular :refer-person 3rd)
        :ARG2 (s6q / 袭击-01 :aspect performance :mod (s6x / 恐怖)
            :ord (s6o / ordinal-entity :value 1 :unit (起))
            :place (s6y / city :name (s6yn / name :op1 "曼彻斯特"))
            :range (s6rr / 以来 :op1 (s6z / 策动-01 :aspect performance
                :ARG0 (s6za / armed-organization :name (s6zn / name :op1 "爱尔兰" :op2 "共和军"))
                :ARG1 (s6ea / 爆炸案)
                :temporal (s6yr / date-entity :year 1996))))))

# ::snt 7
(s7a / 声称-01 :aspect performance
    :ARG0 (s7p / 警方)
    :ARG1 (s7b / and
        :op1 (s7d / 身亡-01 :aspect performance
            :ARG0 (s7q / 人 :quant 23)
            :cause (s7e / 爆炸-01 :aspect performance))
        :op2 (s7h / 受伤-01 :aspect performance
            :ARG0 (s7j / 人 :quant 59 :mod (s7k / 另有)))))

# ::snt 8
(s8a / 包括-01 :aspect state
    :ARG0 (s8p / 者 :ARG0-of (s8d / 死-01 :aspect performance))
    :ARG1 (s8x / 者 :ARG0-of (s8y / 袭击-01 :aspect performance)))

# ::snt 9
(s9a / and
    :op1 (s9p / 派遣-01 :aspect performance
        :ARG0 (s9svc / organization :name (s9sn / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9c / 救护车 :quant 60 :unit (辆))
        :ARG2 (s9r / 赶往-01 :aspect performance :ARG0 s9c :ARG1 (s9x / 现场)))
    :op2 (s9e / 护送-01 :aspect performance
        :ARG0 s9svc
        :ARG1 (s9j / 人 :quant 59)
        :goal (s9h / 医院 :mod (s9hd / 当地)))
    :op3 (s9t / 救治-01 :aspect performance
        :ARG0 s9svc
        :ARG1 (s9q / 人 :ARG1-of (s9w / 伤-01 :mod (s9ww / 轻)))
        :place (s9z / 现场))
    :op4 (s9ex / exist-91 :aspect state
        :ARG1 (s9zz / 中 :op1 (s9zx / 伤者))
        :ARG2 (s9k / 人 :quant 12 :ARG1-of (s9ka / identity-91 :ARG2 (s9m / 儿童 :age (s9o / 以下 :op1 (s9u / temporal-quantity :quant 16 :unit (岁))))))))

# ::snt 10
(s10i / 受伤-01 :aspect performance :polarity -
    :ARG0 (s10g / individual-person :name (s10n / name :op1 "格兰德")
        :ARG1-of (s10s / identity-91 :ARG2 (s10x / 歌手) :aspect state))
    :place (s10m / 中 :op1 (s10e / 事件)))

# ::snt 11
(s11c / 认定-02 :aspect performance
    :ARG0 (s11p / 警方)
    :ARG1 (s11x / 者 :ARG0-of (s11y / 袭击-01 :aspect performance))
    :ARG2 (s11a / individual-person
        :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
        :age (s11t / temporal-quantity :quant 22 :unit (岁))
        :ARG1-of (s11i / identity-91 :ARG2 (s11m / 移民 :place (s11k / country :name (s11kn / name :op1 "英国")) :mod (s11r / 裔 :mod (中东)))
            :aspect state)))

# ::snt 12
(s12a / and
    :op1 (s12b / 出生-01 :aspect performance
        :ARG0 (s12p / person :refer-person 3rd :refer-number singular)
        :temporal (s12d / date-entity :year 1994)
        :place (s12f / 南部 :part-of (s12c / city :name (s12cn / name :op1 "曼彻斯特")))
        :ARG1 (s12g / 家庭 :quant 1 :unit (个) :mod (s12h / 穆斯林) :place (s12j / country :name (s12jn / name :op1 "利比亚"))))
    :op2 (s12k / 长大-01 :aspect performance :ARG0 s12p :place (s12l / 区 :name (s12ln / name :op1 "华里区")))
    :op3 (s12m / 住-01 :aspect state :ARG0 s12p :place (s12n / city-district :name (s12nn / name :op1 "法尔洛菲德")))
    :op4 (s12q / 礼拜-01 :aspect habitual
        :ARG0 (s12r / and :op1 (s12s / individual-person :name (s12sn / name :op1 "萨尔曼")) :op2 (s12t / person :refer-person 3rd :refer-number plural :mod (弟兄)))
        :place (s12u / religious-organization :name (s12un / name :op1 "迪玆伯里" :op2 "清真寺")))
    :op5 (s12v / 指-01 :aspect performance
        :ARG0 (s12w / 消息)
        :ARG1 (s12x / 常客 :ARG0-of (s12y / 是-01 :aspect state) :mod (s12z / 清真寺 :mod (该) :possessor s12u) :ARG1-of (s12aa / identity-91 :ARG2 (s12ab / 父亲 :possessor (s12ac / person :refer-person 3rd :refer-number plural) :mod (保安)))))))

# ::snt 13
(s13a / but-91
    :ARG1 (s13d / 否认-01 :aspect performance
        :ARG0 (s13p / 礼拜者 :poss (s13q / 寺 ))
        :ARG1 (s13t / 说法 :mod (这) :quant 1 :unit (一)))
    :ARG2 (s13b / 表示-01 :aspect performance
        :ARG0 s13p
        :ARG1 (s13c / and
            :op1 (s13k / 知道-01 :aspect state :polarity - :ARG0 (s13w / person :refer-person 1st :refer-number plural) :ARG1 (s13n / individual-person :refer-person 3rd :refer-number singular)
                :quote s13b)
            :op2 (s13m / 见过-01 :aspect performance :polarity - :ARG0 (s13w2 / person :refer-person 1st :refer-number plural) :ARG1 s13n :quote s13b))))

# ::snt 14
(s14a / and
    :op1 (s14j / 加入-01 :aspect performance
        :ARG0 (s14p / individual-person :name (s14n / name :op1 "阿比迪"))
        :ARG1 (s14g / 黑帮))
    :op2 (s14c / 变成-01 :aspect performance
        :ARG1 s14p
        :ARG2 (s14r / 分子 :mod (激进))
        :temporal (s14t / 近年 :op1 (s14tt / 来)) ))

# ::snt 15
(s15a / and
    :op1 (s15s / 支持-01 :aspect performance :ARG0 (s15o / 清真寺) :ARG1 (s15b / 布告 :mod (反恐)) )
    :op2 (s15z / 震惊-01 :aspect performance
        :ARG0 (s15c / 抱怨-01 :aspect performance :ARG0 (s15d / individual-person :name (s15dn / name :op1 "阿比迪")) :temporal (s15e / 当时))
        :ARG1 (s15f / 负责人))
    :op3 (s15q / 展现-01 :aspect performance
        :ARG0 (s15g / person :refer-person 3rd :refer-number singular)
        :ARG1 (s15h / 面目 :mod (仇恨))
        :temporal (s15i / 布告 :temporal-of? (s15j / 后)))
    :temporal (s15y / date-entity :year 2015))

# ::snt 16
(s16a / and
    :op1 (s16r / 就读-01 :aspect performance
        :ARG0 (s16p / individual-person :name (s16pn / name :op1 "阿比迪"))
        :place (s16u / school :name (s16un / name :op1 "索尔福德" :op2 "大学")))
    :op2 (s16x / 学习-01 :aspect performance :ARG0 s16p :ARG1 (s16y / 工商 :mod? (s16yy / 管理)))
    :op3 (s16k / 开除-01 :aspect performance :ARG1 s16p :temporal (s16j / 后)))

# ::snt 17
(s17a / and
    :op1 (s17x / 下台-01 :aspect performance :ARG1 (s17g / individual-person :name (s17gn / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲")))
    :op2 (s17r / 回到-01 :aspect performance :ARG0 (s17p / 父母) :ARG1 (s17c / country :name (s17cn / name :op1 "利比亚")) :temporal (s17t / 后 :op1 s17x)))

# ::snt 18
(s18a / and
    :op1 (s18c / 成为-01 :aspect performance
        :ARG1 (s18r / 住处 :mod (s18o / 阿贝迪) :place (s18l / city-district :name (s18ln / name :op1 "法尔洛菲德")))
        :ARG2 (s18d / 重点 :mod (s18e / 调查-01 :aspect activity :ARG0 (s18f / 警察))))
    :op2 (s18g / 利用-01 :aspect performance
        :ARG0 (s18h / 警察 :mod (武装))
        :ARG1 (s18i / 炸药 :mod (遥控))
        :purpose (s18j / 破门-01 :aspect performance :ARG0 s18h :ARG1 (s18k / 房屋))
        :ARG2 (s18m / 进入-01 :aspect performance :ARG0 s18h :ARG1 s18k)))

# ::snt 19
(s19a / and
    :op1 (s19b / 被捕-01 :aspect performance
        :ARG1 (s19c / individual-person :name (s19cn / name :op1 "伊斯梅尔") :ARG1-of (identity-91 :ARG2 (s19d / 哥哥 :possessor (s19e / individual-person :name (s19en / name :op1 "阿贝迪")))))
        :place (s19f / 区域 :mod (s19g / 南部) :part-of (s19h / city :name (s19hn / name :op1 "曼彻斯特")))
        :ARG1 s19c)
    :op2 (s19j / 有 :aspect state :ARG1 (s19k / 关联 :ARG0 s19c :ARG1 (s19l / 袭击-01 :aspect performance))))

# ::snt 20
(s20a / and
    :op1 (s20k / 展开-01 :aspect performance :ARG0 (s20g / 警方 :mod (还)) :ARG1 (s20m / 行动) :place (s20n / 地点 :quant (两) :mod (另外) :place (s20p / city :name (s20pn / name :op1 "曼彻斯特")))
    :op2 (s20t / 突袭-01 :aspect performance :ARG0 s20g :ARG1 (s20v / 住址 :quant 1 :unit (个) :place (s20w / local-region :name (s20wn / name :op1 "华里区"))))
    :op3 (s20r / 逮捕-01 :aspect performance :ARG0 s20g :ARG1 (s20q / 人士 :quant 3 :unit (名) :ARG1-of (s20z / identity-91 :ARG2 (s20y / 人 :mod (可能)))))))

# ::snt 21
(s21a / and
    :op1 (s21r / 报称-01 :aspect performance
        :ARG0 (s21p / 人 :ARG0-of (s21q / 工作-01) :mod (穆斯林 :mod (社区)))
        :ARG1 (s21w / 警告-01 :aspect performance :ARG0 (s21u / person :refer-person 3rd :refer-number plural) :ARG1 (s21v / person :name? ) ))
    :op2 (s21f / 发表-01 :aspect performance :ARG0 (s21h / individual-person :name (s21hn / name :op1 "萨尔曼")) :ARG1 (s21k / 言论 :mod (声援)) :quote s21r))

# ::snt 22
(s22a / and
    :op1 (s22c / 声称-01 :aspect performance
        :ARG0 (s22d / 情报 :ARG1-of (s22e / 浮现-01 :aspect performance))
        :ARG1 (s22f / 回过-01 :aspect performance :ARG0 (s22g / individual-person :refer-person 3rd :refer-number singular) :ARG1 (s22h / 叙利亚) :temporal (s22i / 最近)) )
    :op2 (s22j / 试图-01 :aspect performance
        :ARG0 (s22k / 机关 :mod (情报))
        :ARG1 (s22l / 确定-01 :aspect performance :ARG0 s22k :ARG1 (s22m / umr-choice :op1 (s22n / 行事-01 :aspect performance :ARG0 (s22o / 袭击者) :mod (单独)) :op2 (s22p / 成员 :ARG1-of? ))))
    )

# ::snt 23
(s23a / and
    :op1 (s23b / 告诉-01 :aspect performance
        :ARG0 (s23c / individual-person :name (s23cn / name :op1 "热拉德" :op2 "·" :op3 "科隆博") :ARG1-of (s23d / identity-91 :ARG2 (s23e / 部长 :mod (法国 内政 )))) 
        :ARG2 (s23f / 电视台 :place (s23g / country :name (s23gn / name :op1 "法国"))))
    :op2 (s23h / 回来-01 :aspect performance :ARG1 (s23i / individual-person :name (s23in / name :op1 "萨尔曼")) :source (s23j / country :name (s23jn / name :op1 "叙利亚")))
    :op3 (s23k / 有-03 :aspect state :ARG0 (s23l / individual-person :name (s23ln / name :op1 "萨尔曼")) :ARG1 (s23m / 联系 :mod (s23z / 已证实-01 :aspect state)) :ARG2 (s23o / 伊斯兰国 :mod? )))

# ::snt 24
(s24a / 逮捕-01 :aspect performance
    :ARG1 (s24b / and :op1 (s24c / person :poss? ) :op2 (s24d / person :refer-person 3rd :refer-number singular))
    :ARG0 (s24e / 当局 :place (s24f / country :name (s24fn / name :op1 "叙利亚")))
    :temporal (s24g / date-entity :month 5 :day 23)
    :temporal (s24h / date-entity :month 5 :day 24)
    :mod (s24i / 分别))

# ::snt 25
(s25a / and
    :op1 (s25d / 怀疑-01 :aspect state :ARG0 (s25e / individual-person :name (s25en / name :op1 "弟弟")) :ARG1 (s25f / 策划-01 :aspect performance :ARG0 s25e :ARG1 (s25g / 袭击-01 :aspect performance) :place (s25h / country :name (s25hn / name :op1 "叙利亚"))))
    :op2 (s25p / 接触-01 :aspect performance :ARG0 s25e :ARG1 (s25q / individual-person :name (s25qn / name :op1 "萨尔曼")) :mod (频繁))
    :op3 (s25k / 熟知-01 :aspect state :ARG0 s25e :ARG1 (s25l / 计划 :topic (s25m / 爆炸案 :topic (s25r / event :name (s25rn / name :op1 "曼彻斯特" :op2 "竞技场")))))  )

# ::snt 26
(s26a / 显示-01 :aspect state
    :ARG0 (s26b / 图片 :mod (s26c / 残片 :mod (s26d / 简易 爆炸装置)) :source (s26e / newspaper :name (s26en / name :op1 "纽约时报")))
    :ARG1 (s26f / 藏-01 :aspect state :ARG1 (s26g / 炸药 :ARG1-of (s26h / 炸弹 )) :location? ))

# ::snt 27
(s27a / 事发-01 :aspect performance
    :temporal (s27b / 大多数 :quant (大多数))
    :place (s27c / 周围 :op1 (s27d / 袭击者)))

# ::snt 28
(s28a / and
    :op1 (s28b / 掀翻-01 :aspect performance :ARG0 (s28c / 冲击力 :mod (s28d / 爆炸-01 :aspect performance)) :ARG1 (s28e / 袭击者))
    :op2 (s28f / 穿透-01 :aspect performance :ARG0 s28c :ARG1 (s28g / 大门 :ARG1-of (s28h / 进入-01 :aspect performance :ARG1 (s28i / 竞技场))))
    :op3 (s28j / 暗示-01 :aspect performance :ARG0 s28c :ARG1 (s28k / 装置 :mod (爆炸) :ARG1-of (s28l / 藏-01 :aspect state :location (s28m / 背包))) :mod (可能)))

# ::snt 29
(s29a / 发现-01 :aspect performance
    :ARG1 (s29b / 装置 :mod (小型) :mod (手动) :ARG2-of (s29c / 引爆-01 :aspect state) :mod (疑似)) :mod (也))

# ::snt 30
(s30a / and
    :op1 (s30b / 表示-01 :aspect performance
        :ARG0 (s30c / individual-person :name (s30cn / name :op1 "安珀" :op2 "·" :op3 "路德") :ARG1-of (identity-91 :ARG2 (s30d / 大臣 :mod (内政))))
        :ARG1 (s30e / 愤怒-01 :aspect state :ARG0 (s30f / person :refer-person 3rd :refer-number singular)))
    :op2 (s30g / 泄露-01 :aspect performance
        :ARG0 (s30h / 信息 :ARG1-of (s30i / 绝密-01)) :ARG1 (s30j / 名字 :possessor (s30k / individual-person :name (s30kn / name :op1 "阿贝迪")))
        :temporal (s30l / 数 :op1? (s30m / 小时 :quant (数)))
        :place (s30n / 媒体 :mod (新闻)))
    :op3 (s30o / 妨碍-01 :aspect performance :ARG0 s30g :ARG1 (s30p / 工作 :mod (调查)))
    :op4 (s30q / 需要-02 :aspect state :ARG0 (s30r / 人员 :mod (调查)) :ARG2 (s30s / 避免-01 :aspect performance :ARG0 s30r :ARG1 (s30t / 警觉 :ARG1-of (s30u / 引起-01 :aspect performance :ARG0 s30r :ARG1 (s30v / 共犯 :possessor (s30w / 袭击者))))) ))

# ::snt 31
(s31a / 要求-02 :aspect state
    :ARG0 (s31b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31c / 美方)
    :ARG2 (s31d / 泄露-01 :aspect performance :polarity - :ARG0 s31c :ARG1 (s31e / 信息)))

# ::snt 32
(s32a / and
    :op1 (s32b / 认为-02 :aspect state
        :ARG1 (s32c / 背叛 :mod (s32d / 这种) :ARG1-of (s32e / 行为 :ARG0 (s32f / 官员 :mod (s32g / 我行我素) :place (s32h / 机构 :mod (情报)))))
        :ARG2 (s32i / 成功-01 :aspect performance :ARG1 (s32j / 行动 :mod (调查) :mod (国际)) :mod (极其) :ARG1-of (s32k / 不利-01 :aspect state)))
    :op2 (s32l / 表明-01 :aspect state
        :ARG0 (s32m / 漏洞 :topic (s32n / 行动 :mod (安全) :possessor (s32o / country :name (s32on / name :op1 "美国")) ))
        :ARG1 (s32p / 扩大-01 :aspect activity :ARG1 s32m :mod (正) :mod (不断))))

# ::snt 33
(s33a / 报道-01 :aspect performance
    :ARG0 (s33b / organization :name (s33bn / name :op1 "BBC"))
    :ARG1 (s33c / and
        :op1 (s33d / 愤怒-01 :aspect state :ARG0 (s33e / 政府 :mod (英国)) :temporal (s33f / 后 :op1 (s33g / 展示-01 :aspect performance :ARG0 (s33h / newspaper :name (s33hn / name :op1 "美国" :op2 "报纸")) :ARG1 (s33i / 照片 :topic (s33j / 现场 :topic (s33k / 爆炸案 :topic (s33l / event :name (s33ln / name :op1 "曼彻斯特" :op2 "爆炸案")))))) :quote s33a)
        :op2 (s33m / 摧毁-01 :aspect performance :ARG0 (s33n / 泄露) :ARG1 (s33o / 调查 :ARG1-of (s33p / 行动 )) :quote s33a)
        :op3 (s33q / 补充-03 :aspect performance :ARG0 (s33r / 消息 :mod (白厅)) :quote s33a)))

# ::snt 34
(s34a / and
    :op1 (s34b / 发现-01 :aspect performance
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品 :mod (可疑))
        :place (s34e / 座堂 :mod? (s34f / 花园 :name (s34fn / name :op1 "座堂" :op2 "花园")))
        :temporal (s34g / date-entity :dayperiod (傍晚) :time (s34h / h13m32)))
    :op2 (s34i / 出动-01 :aspect performance :ARG0 s34c :ARG1 (s34j / 小组 :mod (爆炸控制))))

# ::snt 35
(s35a / 确认-01 :aspect performance
    :ARG1 (s35b / 物品 :ARG1-of (s35c / identity-91 :ARG2 (s35d / 衣物 :ARG1-of (s35e / 遗留-01 :aspect performance :ARG2 (s35f / 现场)))))
    :temporal (s35g / 后来))

# ::snt 36
(s36a / and
    :op1 (s36b / 提供-01 :aspect performance
        :ARG0 (s36c / and :op1 (s36d / 居民 :place (s36e / city :name (s36en / name :op1 "曼彻斯特"))) :op2 (s36f / 公司 :mod (出租车)))
        :ARG1 (s36g / and :op1 (s36h / 交通 :mod (免费)) :op2 (s36i / 住宿 :mod (免费)))
        :ARG2 (s36j / 民众 :ARG1-of (s36k / 滞留-01 :aspect state :place (s36l / 演唱会)))
        :medium (s36m / company :name (s36mn / name :op1 "Twitter"))))

# ::snt 37
(s37a / 走散-01 :aspect performance
    :ARG0 (s37b / and :op1 (s37c / 父母) :op2 (s37d / 孩子))
    :place (s37e / 演唱会)
    :temporal (s37f / 后 :op1 (s37g / 事发-01 :aspect performance)))

# ::snt 38
(s38a / and
    :op1 (s38b / 提供-02 :aspect performance
        :ARG0 (s38c / 酒店 :mod (附近) :quant (一家))
        :ARG1 (s38d / 庇护-01 :aspect performance)
        :ARG2 (s38e / 儿童 :ARG1-of (s38f / 走失-01 :aspect performance)))
    :op2 (s38g / 带到-01 :aspect performance :ARG0 (s38h / 警方) :ARG1 (s38i / 父母) :goal (s38j / 酒店))
    :op3 (s38k / 认领-01 :aspect performance :ARG0 (s38l / 父母) :ARG1 (s38m / 小孩)))

# ::snt 39
(s39a / and
    :op1 (s39b / 暂停-01 :aspect performance :ARG1 (s39c / 服务 :ARG1-of (s39d / station :name (s39dn / name :op1 "曼彻斯特" :op2 "维多利亚" :op3 "站"))) :place (s39e / 竞技场 :place-of? ) :mod (部分))
    :op2 (s39f / 疏散-01 :aspect performance :ARG1 (s39g / 乘客))
    :op3 (s39h / 关闭-01 :aspect performance :ARG1 (s39i / station :name (s39in / name :op1 "车站")) :temporal (s39j / 第二天)))

# ::snt 40
(s40a / and
    :op1 (s40b / 称-02 :aspect performance
        :ARG0 (s40c / individual-person :name (s40cn / name :op1 "特雷莎" :op2 "·" :op3 "梅") :ARG1-of (s40d / identity-91 :ARG2 (s40e / 首相)))
        :ARG1 (s40f / 恐怖袭击 :ARG1-of (s40g / identity-91 :ARG2 (s40h / 事件)) :mod (s40i / 骇人听闻)) )
    :op2 (s40j / 主持-01 :aspect performance :ARG0 s40c :ARG1 (s40k / 委员会 :mod (民事 :mod (紧急 情况))) :temporal (s40l / 第二天 :mod (早上))))

# ::snt 41
(s41a / 称-02 :aspect performance
    :ARG0 (s41b / individual-person :name (s41bn / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
    :ARG1 (s41c / 行为 :ARG1-of (s41d / identity-91 :ARG2 (s41e / 事件)) :mod (s41f / 邪恶)))

# ::snt 42
(s42a / and
    :op1 (s42b / 宣布-01 :aspect performance
        :ARG0 (s42c / person :refer-person 3rd :refer-number singular)
        :ARG1 (s42d / 举行-01 :aspect performance
            :ARG0 (s42e / 守夜 仪式 :mod? )
            :place (s42f / square :name (s42g / name :op1 "阿尔伯特" :op2 "广场"))
            :temporal (s42h / date-entity :day (s42i / 第二天) :dayperiod (晚上))))
    :op2 (s42j / 将 ))

# ::snt 43
(s43a / and
    :op1 (s43b / 宣布-01 :aspect performance
        :ARG0 (s43c / party :mod (各大))
        :ARG1 (s43d / 暂停-01 :aspect performance :ARG1 (s43e / 竞选 :mod (大选) :topic (s43f / country :name (s43fn / name :op1 "英国")) :temporal (s43g / date-entity :year 2017)))))

# ::snt 44
(s44a / 表达-01 :aspect performance
    :ARG0 (s44b / individual-person :name (s44bn / name :op1 "伊丽莎白" :op2 "二世") :mod (女王))
    :ARG1 (s44c / 同情 :ARG1-of (s44d / 深切-01 :degree intensifier) :mod (最) )
    :ARG2 (s44e / person :refer-person 3rd :refer-number plural :ARG1-of (s44f / 影响-01 :aspect performance :cause (s44g / 事件 :mod (可怕)))))

# ::snt 45
(s45a / and
    :op1 (s45b / 发表-01 :aspect performance
        :ARG0 (s45c / person :ARG0-of (s45d / 评论-01 :aspect activity) :mod (政治 专栏)  )
        :ARG1 (s45e / 推特 :topic (s45f / 寻找-01 :aspect activity :ARG0 (s45g / 人) :ARG1 (s45h / 方案 :mod (最终 :mod (解决))))) :temporal (s45i / 事发-01 :aspect performance))
    :op2 (s45j / 认为-01 :aspect state
        :ARG0 (s45k / 人 :quant (部分))
        :ARG1 (s45l / 嫌疑 :ARG1-of (s45m / identity-91 :ARG2 (s45n / 煽动-01 :aspect activity :ARG0 (s45o / 推特 :mod (这条)) :ARG1 (s45p / 发动-01 :aspect activity :ARG0 (s45q / 群体 :mod (穆斯林) :place (s45r / country :name (s45rn / name :op1 "英国")) :ARG1 (s45s / 种族清洗)))))))
    :op3 (s45t / 惹-01 :aspect performance :ARG0 s45b :ARG1 (s45u / 非议)))

# ::snt 46
(s46a / and
    :op1 (s46b / 开赛-01 :aspect performance
        :ARG0 (s46c / sports-organization :name (s46cn / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部")) :place? )
    :op2 (s46d / 举办-01 :aspect performance :ARG0 (s46e / organization :name (s46en / name :op1 "欧洲" :op2 "足球" :op3 "协会")) :ARG1 (s46f / 默哀 仪式 :purpose? ))
    :op3 (s46g / 加强-01 :aspect performance :ARG1 (s46h / 措施 :mod (安全防护) :place (s46i / 球场)))
    :op4 (s46j / 系上-01 :aspect performance :ARG0 (s46k / 球员 :quant (两队)) :ARG1 (s46l / 丝带 :mod (黑)))
    :op5 (s46m / 哀悼-01 :aspect performance :ARG0 s46k :ARG1 (s46n / 罹难者 :ARG1-of (s46o / 事件-01? ))))

# ::snt 47
(s47a / and
    :op1 (s47b / 声明-01 :aspect performance
        :ARG0 (s47c / sports-organization :name (s47cn / name :op1 "曼联")) :ARG1 (s47d / 不 举办-01 :polarity - :ARG1 (s47e / 游行 :mod (庆祝))) :condition? )
    :op2 (s47f / 取消-01 :aspect performance :ARG0 (s47g / 乐团 :mod (当地) :place (s47h / country :name (s47hn / name :op1 "瑞典"))) :ARG1 (s47i / 演出 :mod (开幕))))

# ::snt 48
(s48a / and
    :op1 (s48b / 夺冠-01 :aspect performance :ARG0 (s48c / sports-organization :name (s48cn / name :op1 "曼联")))
    :op2 (s48d / 献-01 :aspect performance :ARG0 s48c :ARG1 (s48e / 奖杯) :ARG2 (s48f / city :name (s48fn / name :op1 "曼彻斯特市")))
    :op3 (s48g / 捐出-01 :aspect performance :ARG0 (s48h / sports-organization :name (s48hn / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部")) :ARG1 (s48i / 英镑 :quant 1000000 :unit (英镑)) :purpose (s48j / 救助-01 :aspect performance :ARG1? (s48k / 基金)))
    :op4 (s48l / 成为-01 :aspect performance :ARG1 (s48m / 话题 :mod (大))))

# ::snt 49
(s49a / and
    :op1 (s49b / 震惊-01 :aspect state :ARG0 (s49c / individual-person :name (s49cn / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉") :ARG1-of (s49d / identity-91 :ARG2 (s49e / 总教练 :place (s49f / sports-organization :name (s49fn / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部" :op4 "队")))))
        :temporal (s49g / 后 :op1 (s49h / 听闻-01 :aspect performance :ARG0 s49c :ARG1 (s49i / 爆炸案))))
    :op2 (s49j / 参与-01 :aspect performance :ARG0 (s49k / 妻儿 :possessor s49c) :ARG1 (s49l / 演唱会 :possessor (s49m / individual-person :name (s49mn / name :op1 "亚莉安娜"))))
    :op3 (s49n / 得知-01 :aspect performance :ARG1 (s49o / 安然无恙-01 :aspect state :ARG1 (s49p / 妻儿)))
    :op4 (s49q / 造成-01 :aspect performance :ARG0 (s49r / 事件) :ARG1 (s49s / 伤亡) :cause-of (s49t / 表态-01 :polarity - :aspect performance :ARG0 (s49u / 球团)))
    :op5 (s49v / 指定-01 :aspect performance :ARG0 (s49w / government :name (s49wn / name :op1 "当地" :op2 "政府")) :ARG1 (s49x / 球场 :name (s49xn / name :op1 "阿提哈德" :op2 "球场")) :ARG2 (s49y / 中心 :mod (紧急 :mod (救难)))))

# ::snt 50
(s50a / and
    :op1 (s50b / 拿下-01 :aspect performance :ARG0 (s50c / sports-organization :name (s50cn / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部")) :ARG1 (s50d / 总冠军 :mod (英格兰 超级 联赛)))
    :op2 (s50e / 取消-01 :aspect performance :ARG0 s50c :ARG1 (s50f / 游街 :mod (庆祝) :mod (夺冠)) :cause (s50g / 突发事件 :mod (此一)))
    :op3 (s50h / 投入-01 :aspect performance :ARG0 s50c :ARG1 (s50i / 资源 :mod (原本) :ARG1-of (s50j / 预定-01 :aspect state)) :purpose (s50k / 救助-01 :aspect performance :ARG1 (s50l / 赈灾))))

# ::snt 51
(s51a / 取消-01 :aspect performance :ARG0 (s51b / sports-organization :name (s51bn / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部")) :ARG1 (s51c / 活动 :ARG1-of (s51d / 直播-01 :aspect performance :place (s51e / 酋长 :op1? ))) :cause (s51f / 安全 :mod (因素)) :temporal? )

# ::snt 52
(s52a / and
    :op1 (s52b / 成为-01 :aspect performance :ARG1 (s52c / 场地 :name (s52cn / name :op1 "千禧" :op2 "球场")) :ARG2 (s52d / 足球比赛 :ord (ordinal-entity :value 1)))
    :op2 (s52e / 封闭-01 :aspect performance :ARG1 (s52f / 顶棚) :cause (s52g / 事件 :mod (此一)) :polarity - :ARG2-of? ))

# ::snt 53
(s53a / 写道-01 :aspect performance
    :ARG0 (s53b / individual-person :name (s53bn / name :op1 "亚莉安娜"))
    :ARG1 (s53c / and
        :op1 (s53d / 碎-01 :aspect state :ARG1 (s53e / 心 :mod (都)) :quote s53a)
        :op2 (s53f / 抱歉-01 :aspect state :ARG0 s53b :ARG1 (s53g / 心底) :quote s53a)
        :op3 (s53h / 说-01 :aspect state :polarity - :ARG0 s53b :ARG1 (s53i / 什么) :quote s53a))
    :temporal (s53j / 事发 :op1? (s53k / 后 :op1 (s53l / 事发-01 :aspect performance)))
    :temporal (s53m / 几小时 ) )

# ::snt 54
(s54a / and
    :op1 (s54b / 确定-01 :aspect performance :ARG0 (s54c / 唱片 :mod (公司)) :ARG1 (s54d / 取消-01 :aspect performance :ARG0 s54c :ARG1 (s54e / 场次 :mod (欧洲) :ARG1-of (s54f / 演出-01 :aspect performance :mod (危险 尤物 世界 巡回)))))
    :op2 (s54g / 让-02 :aspect state :ARG0 s54c :ARG1 (s54h / individual-person :name (s54hn / name :op1 "亚莉安娜")) :ARG2 (s54i / 返回-01 :aspect performance :ARG1 (s54j / country :name (s54jn / name :op1 "美国")) :temporal (s54k / 先))))

# ::snt 55
(s55a / and
    :op1 (s55b / 抵-02 :aspect performance :ARG0 (s55c / individual-person :name (s55cn / name :op1 "亚莉安娜")) :ARG1 (s55d / 佛州 :place? ) :temporal (s55e / 翌日 :dayperiod (下午)) :mod (私人) )
    :op2 (s55f / 拍-02 :aspect performance :ARG0 (s55g / media :mod (媒体)) :ARG1 s55c :manner? )
    :op3 (s55h / 憔悴-01 :aspect state :ARG1 s55c)
    :op4 (s55i / 浮肿-01 :aspect state :ARG1 (s55j / 眼睛 :possessor s55c)))

# ::snt 56
(s56a / and
    :op1 (s56b / 发表-01 :aspect performance :ARG0 (s56c / individual-person :name (s56cn / name :op1 "亚莉安娜")) :ARG1 (s56d / 声明 :ARG1-of (s56e / 愿意-01 :aspect state :ARG0 s56c :ARG1 (s56f / 支付-01 :aspect performance :ARG0 s56c :ARG1 (s56g / 费用 :mod (丧葬) :ARG1-of? :mod (所有)) :ARG2 (s56h / 粉丝 :ARG1-of (s56i / 遇难-01 :aspect performance)))))) :temporal (s56j / 后 :op1 (s56k / 事发-01 :aspect performance)))
    :op2 (s56l / 举办-01 :aspect performance :ARG0 s56c :ARG1 (s56m / 追思 :mod? )))

# ::snt 57
(s57a / 宣布-01 :aspect performance
    :ARG0 (s57b / company :name (s57bn / name :op1 "唱片" :op2 "公司")) 
    :ARG1 (s57c / and
        :op1 (s57d / 举行-01 :aspect performance :ARG1 (s57e / 演唱会 :mod (部分)) :place (s57f / country :name (s57fn / name :op1 "欧洲" :op2 "国家")))
        :op2 (s57g / 举行-01 :aspect performance :ARG1 (s57h / 巡回 :mod (亚洲)) :mod (照常))))

# ::snt 58
(s58a / 宣布-01 :aspect performance
    :ARG0 (s58b / individual-person :name (s58bn / name :op1 "亚莉安娜"))
    :temporal (s58c / date-entity :month 5 :day 27)
    :ARG1 (s58d / 重返-01 :aspect performance :ARG0 s58b :ARG1 (s58e / country :name (s58en / name :op1 "英国")) :purpose (s58f / 举行-01 :aspect performance :ARG0 s58b :ARG1 (s58g / 演唱会 :mod (公益) :name (s58gn / name :op1 "One" :op2 "Love" :op3 "Manchester")))))

# ::snt 59
(s59a / and
    :op1 (s59b / 宣布-01 :aspect performance :temporal (s59c / date-entity :month 5 :day 30)
        :ARG1 (s59d / 举行-01 :aspect performance
            :ARG1 (s59e / 演唱会 :mod (公益))
            :place (s59f / stadium :name (s59fn / name :op1 "老" :op2 "特拉福德" :op3 "板球场"))
            :temporal (s59g / date-entity :month 6 :day 4)))
    :op2 (s59h / 演出-01 :aspect performance :ARG0 (s59i / 艺人 :example? (s59j / and :op1 (s59k / individual-person :name (s59kn / name :op1 "凯蒂" :op2 "·" :op3 "佩芮")) :op2 (s59l / individual-person :name (s59ln / name :op1 "麦莉" :op2 "·" :op3 "希拉")) :op3 (s59m / band :name (s59mn / name :op1 "酷玩" :op2 "乐团")) :op4 (s59n / individual-person :name (s59nn / name :op1 "小" :op2 "贾斯汀")) :op5 (s59o / individual-person :name (s59on / name :op1 "亚瑟" :op2 "小子")) :op6 (s59p / individual-person :name (s59pn / name :op1 "奈尔" :op2 "·" :op3 "霍兰")) :op7 (s59q / individual-person :name (s59qn / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯")) :op8 (s59r / band :name (s59rn / name :op1 "黑眼" :op2 "豆豆")) :op9 (s59s / social-group :name (s59sn / name :op1 "接招" :op2 "合唱团"))))) )
    :op3 (s59t / 募得-01 :aspect performance :ARG0 (s59u / 资金 :mod (所)) :ARG1 (s59v / 资金 :quant 250 :unit (万美元)) :ARG1-of? ))

# ::snt 60
(s60a / and
    :op1 (s60b / 表达-01 :aspect performance :ARG0 (s60c / country :name (s60cn / name :op1 "多国")) :ARG1 (s60d / 慰问 :ARG0 (s60e / 领导人 :mod (多国))))
    :op2 (s60f / 包括-01 :aspect state :ARG0 s60b :ARG1 (s60g / and :op1 (s60h / country :name (s60hn / name :op1 "亚美尼亚")) :op2 (s60i / country :name (s60in / name :op1 "澳大利亚")) :op3 (s60j / country :name (s60jn / name :op1 "美国")))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1h)
               (s1d :contained s2b)
               (s1h :overlap s2b)
               (s2b :after s3b)
               (s3b :after s5b)
               (s5b :after s7a)
               (s7a :after s8a)
               (s8a :after s9a)
               (s9a :after s10i)
               (s10i :after s11c)
               (s11c :after s12a)
               (s12a :after s13a)
               (s13a :after s14a)
               (s14a :after s15a)
               (s15a :after s16a)
               (s16a :after s17a)
               (s17a :after s18a)
               (s18a :after s19a)
               (s19a :after s20a)
               (s20a :after s21a)
               (s21a :after s22a)
               (s22a :after s23a)
               (s23a :after s24a)
               (s24a :after s25a)
               (s25a :after s26a)
               (s26a :after s27a)
               (s27a :after s28a)
               (s28a :after s29a)
               (s29a :after s30a)
               (s30a :after s31a)
               (s31a :after s32a)
               (s32a :after s33a)
               (s33a :after s34a)
               (s34a :after s35a)
               (s35a :after s36a)
               (s36a :after s37a)
               (s37a :after s38a)
               (s38a :after s39a)
               (s39a :after s40a)
               (s40a :after s41a)
               (s41a :after s42a)
               (s42a :after s43a)
               (s43a :after s44a)
               (s44a :after s45a)
               (s45a :after s46a)
               (s46a :after s47a)
               (s47a :after s48a)
               (s48a :after s49a)
               (s49a :after s50a)
               (s50a :after s51a)
               (s51a :after s52a)
               (s52a :after s53a)
               (s53a :after s54a)
               (s54a :after s55a)
               (s55a :after s56a)
               (s56a :after s57a)
               (s57a :after s58a)
               (s58a :after s59a)
               (s59a :after s60a)
               (document-creation-time :before s58f)
               (s58f :contained s59b))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s2b)
            (author :full-affirmative s2l)
            (author :full-affirmative s2x)
            (author :full-affirmative s2y)
            (author :full-affirmative s3b)
            (author :full-affirmative s3l)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4j)
            (author :full-affirmative s4b)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-affirmative s6k)
            (author :full-affirmative s6q)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s7h)
            (author :full-affirmative s8a)
            (author :full-affirmative s8d)
            (author :full-affirmative s8y)
            (author :full-affirmative s9p)
            (author :full-affirmative s9e)
            (author :full-affirmative s9t)
            (author :full-affirmative s10i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11y)
            (author :full-affirmative s11x)
            (author :full-affirmative s12b)
            (author :full-affirmative s12k)
            (author :full-affirmative s12m)
            (author :full-affirmative s12q)
            (author :full-affirmative s12v)
            (author :full-affirmative s13d)
            (author :full-affirmative s13b)
            (author :partial-affirmative s13k)
            (author :partial-affirmative s13m)
            (author :full-affirmative s14j)
            (author :full-affirmative s14c)
            (author :full-affirmative s15s)
            (author :full-affirmative s15z)
            (author :full-affirmative s16r)
            (author :full-affirmative s16x)
            (author :full-affirmative s16k)
            (author :full-affirmative s17x)
            (author :full-affirmative s17r)
            (author :full-affirmative s18c)
            (author :full-affirmative s18g)
            (author :full-affirmative s19b)
            (author :full-affirmative s20k)
            (author :full-affirmative s20t)
            (author :full-affirmative s20r)
            (author :full-affirmative s21r)
            (author :full-affirmative s21f)
            (author :partial-affirmative s22c)
            (author :partial-affirmative s22j)
            (author :full-affirmative s23b)
            (author :full-affirmative s23h)
            (author :full-affirmative s24a)
            (author :full-affirmative s25d)
            (author :full-affirmative s25p)
            (author :full-affirmative s25k)
            (author :full-affirmative s26a)
            (author :full-affirmative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28f)
            (author :full-affirmative s28j)
            (author :full-affirmative s29a)
            (author :full-affirmative s30b)
            (author :full-affirmative s30g)
            (author :full-affirmative s30o)
            (author :full-affirmative s31a)
            (author :full-affirmative s31d :polarity -)
            (author :full-affirmative s32b)
            (author :full-affirmative s32l)
            (author :full-affirmative s33a)
            (author :full-affirmative s34b)
            (author :full-affirmative s34i)
            (author :full-affirmative s35a)
            (author :full-affirmative s36b)
            (author :full-affirmative s37a)
            (author :full-affirmative s38b)
            (author :full-affirmative s38k)
            (author :full-affirmative s39b)
            (author :full-affirmative s39f)
            (author :full-affirmative s39h)
            (author :full-affirmative s40b)
            (author :full-affirmative s40j)
            (author :full-affirmative s41a)
            (author :full-affirmative s42b)
            (author :full-affirmative s43b)
            (author :full-affirmative s44a)
            (author :full-affirmative s45b)
            (author :full-affirmative s45j)
            (author :full-affirmative s46b)
            (author :full-affirmative s46d)
            (author :full-affirmative s47b)
            (author :full-affirmative s47f)
            (author :full-affirmative s48b)
            (author :full-affirmative s48d)
            (author :full-affirmative s49b)
            (author :full-affirmative s50a)
            (author :full-affirmative s51a)
            (author :full-affirmative s52b)
            (author :full-affirmative s53a)
            (author :full-affirmative s54b)
            (author :full-affirmative s55b)
            (author :full-affirmative s56b)
            (author :full-affirmative s57a)
            (author :full-affirmative s58a)
            (author :full-affirmative s59b)
            (author :full-affirmative s60b))
    :coref ((s1g :same-entity s3g)
            (s3g :same-entity s10g)
            (s11a :same-entity s14p)
            (s14p :same-entity s19e)
            (s1c :same-event s2c)
            (s2b :same-event s7e)
            (s5p :same-entity s20g)
            (s58b :same-entity s54h)
            (s54h :same-entity s55c)
            (s55c :same-entity s56c)
            (s56c :same-entity s58b)
            (s49m :same-entity s54h)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1h / 举行-01 :aspect performance
    :ARG0 (s1s / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91 :aspect state
            :ARG2 (s1g / 歌手 :place (s1c / country :name (s1cn / name :op1 "美国")))))
    :ARG1 (s1y / 演唱会)
    :place (s1p / sports-facility :name (s1pn / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22))

# ::snt 2
# sentence level graph:
(s2e / 爆炸-01 :aspect performance
    :temporal (s2l / 临近-01 :aspect state
        :ARG0 (s2c / 演唱会)
        :ARG1 (s2j / 尾声)
        :temporal (s2dt / date-entity
            :time (s2h / h22m33)
            :timezone (s2tz / 时间 :mod (s2ld / 当地))))
    :cause-of (s2a / and
        :op1 (s2d / 死亡-01 :aspect performance :ARG1 (s2p / 人 :quant 23))
        :op2 (s2w / 伤-01 :aspect performance :ARG1 (s2q / 人 :quant 119))))

# ::snt 3
# sentence level graph:
(s3e / 爆炸-01 :aspect performance
    :temporal (s3l / 临近-01 :aspect state
        :ARG0 (s3c / 演唱会
            :possessor (s3g / individual-person :name (s3gn / name :op1 "格兰德"))
            :mod (s3t / 巡回)
            :topic (s3w / event :name (s3wn / name :op1 "危险" :op2 "女人")))
        :ARG1 (s3j / 尾声)
        :temporal (s3dt / date-entity :day (s3dy / 当晚) :time (s3h / h22m33)))
    :place (s3a / 区域 :mod (s3b / 体育场)))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 达-01 :aspect state
        :ARG0 (s4v / 观众 :mod (s4x / 现场))
        :ARG1 (s4p / 人 :quant 21000)
        :degree intensifier)
    :op2 (s4l / 离开-01 :aspect activity
        :ARG0 (s4r / 人士 :quant (s4q / 大批))
        :ARG1 (s4t / 体育场)
        :temporal (s4f / 事发-01 :aspect performance))
    :op3 (s4g / 聚集-01 :aspect performance
        :ARG0 s4r
        :place (s4h / 大堂)
        :purpose (s4b / 购买-01 :aspect performance :ARG0 s4r :ARG1 (s4y / 纪念品))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 宣布-01 :aspect performance
        :ARG0 (s5p / 警察 :place (s5r / local-region :name (s5rn / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5e / 事件)
        :ARG2 (s5f / 袭击-01 :aspect state :mod (恐怖)))
    :op2 (s5c / 认定-02 :aspect performance
        :ARG0 s5p
        :ARG1 s5e
        :ARG2 (s5g / 攻击-01 :aspect state :mod (自杀))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6i / identity-91 :aspect state
        :ARG1 (s6t / thing :refer-number singular :refer-person 3rd)
        :ARG2 (s6f / 袭击-01 :aspect state :mod (恐怖)
            :ARG1-of (s6x / 惨重-01 :aspect state
                :ARG1 (s6d / 死伤 :possessor (s6c / country :name (s6cn / name :op1 "英国")))
                :mod (最))
            :range (s6y / 以来 :op1 (s6b / event :name (s6bn / name :op1 "伦敦" :op2 "七七" :op3 "爆炸案")))))
    :op2 (s6j / identity-91 :aspect state
        :ARG1 s6t
        :ARG2 (s6k / 袭击-01 :aspect state :mod (恐怖)
            :ord (s6o / ordinal-entity :value 1 :unit (起))
            :place (s6m / city :name (s6mn / name :op1 "曼彻斯特"))
            :range (s6z / 以来 :op1 (s6q / 策动-01 :aspect performance
                :ARG0 (s6g / armed-organization :name (s6gn / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                :ARG1 (s6e / 爆炸-01 :aspect performance)
                :temporal (s6yr / date-entity :year 1996)))))

# ::snt 7
# sentence level graph:
(s7a / 声称-01 :aspect performance
    :ARG0 (s7w / 警方)
    :ARG1 (s7b / and
        :op1 (s7d / 身亡-01 :aspect performance
            :ARG0 (s7p / 人 :quant 23)
            :cause (s7e / 爆炸-01 :aspect performance :quote s7a)
            :quote s7a)
        :op2 (s7f / 伤-01 :aspect performance
            :mod (另)
            :ARG1 (s7q / 人 :quant 59 :ARG1-of (s7k / 包括-01 :ARG1 (s7c / 儿童)))
            :quote s7a)))

# ::snt 8
# sentence level graph:
(s8a / 包括-01 :aspect state
    :ARG0 (s8d / 者 :ARG0-of (s8e / 死-01 :aspect performance))
    :ARG1 (s8f / 者 :ARG0-of (s8g / 袭击-01 :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9p / 派遣-01 :aspect performance
        :ARG0 (s9o / organization :name (s9on / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9c / 救护车 :quant 60 :unit (辆))
        :ARG2 (s9v / 赶往-01 :aspect performance :ARG0 s9c :ARG1 (s9x / 现场)))
    :op2 (s9h / 护送-01 :aspect performance
        :ARG0 s9o
        :ARG1 (s9q / 人 :quant 59)
        :goal (s9m / 医院 :mod (当地)))
    :op3 (s9r / 救治-01 :aspect performance
        :ARG1 (s9g / 者 :ARG1-of (s9gd / 伤-01 :aspect performance :mod (轻)))
        :place (s9z / 现场))
    :op4 (s9e / exist-91 :aspect state
        :ARG1 (s9ch / 中 :op1 s9g)
        :ARG2 (s9w / 人 :quant 12
            :ARG1-of (s9i / identity-91 :aspect state
                :ARG2 (s9kid / 儿童 :age (s9yi / 以下 :op1 (s9t / temporal-quantity :quant 16 :unit (岁)))))))

# ::snt 10
# sentence level graph:
(s10a / 受伤-01 :aspect performance :polarity -
    :ARG0 (s10g / individual-person
        :name (s10n / name :op1 "格兰德")
        :ARG1-of (s10i / identity-91 :aspect state :ARG2 (s10s / 歌手)))
    :place (s10z / 中 :op1 (s10ev / 事件)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11c / 认定-02 :aspect performance
        :ARG0 (s11w / 警方)
        :ARG1 (s11k / 者 :ARG0-of (s11l / 袭击-01 :aspect performance))
        :ARG2 (s11p / individual-person
            :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :age (s11ag / temporal-quantity :quant 22 :unit (岁))
            :ARG1-of (s11i / identity-91 :aspect state
                :ARG2 (s11m / 移民 :mod (中东) :place (s11co / country :name (s11cn / name :op1 "英国"))))))
    :op2 (s11x / 引起-01 :aspect performance
        :ARG0 s11p
        :ARG1 (s11y / 注意-01 :aspect state :ARG0 (s11d / 部门 :mod (情报)))))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 出生-01 :aspect performance
        :ARG0 (s12p / person :refer-person 3rd :refer-number singular)
        :temporal (s12d / date-entity :year 1994)
        :place (s12n / 南部 :part-of (s12cy / city :name (s12cyn / name :op1 "曼彻斯特")))
        :source (s12f / 家庭 :quant 1 :unit (个) :mod (穆斯林) :place (s12lb / country :name (s12lbn / name :op1 "利比亚"))))
    :op2 (s12e / 长大-01 :aspect performance
        :ARG0 s12p
        :place (s12w / city-district :name (s12wn / name :op1 "华里区")))
    :op3 (s12f2 / 住-01 :aspect state
        :ARG0 s12p
        :ARG1 (s12q / city-district :name (s12qn / name :op1 "法尔洛菲德")))
    :op4 (s12g / 礼拜-01 :aspect habitual
        :ARG0 (s12h / and
            :op1 (s12sal / individual-person :name (s12sn / name :op1 "萨尔曼"))
            :op2 (s12br / 弟兄 :possessor s12p))
        :place (s12mo / religious-organization :name (s12mn / name :op1 "迪玆伯里" :op2 "清真寺") :mod (该))
        :frequency (s12c / 常))
    :op5 (s12ms / 指-01 :aspect performance
        :ARG0 (s12xi / 消息 :quant (有))
        :ARG1 (s12id / identity-91 :aspect state
            :ARG1 (s12fa / 父亲 :possessor (s12pl / person :refer-person 3rd :refer-number plural))
            :ARG2 (s12ck / 常客 :possessor s12mo))))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13c / 否认-01 :aspect performance
            :ARG0 (s13d / 者 :ARG0-of (s13e / 礼拜-01 :aspect habitual :place (s13m / worship-place)))
            :ARG1 (s13f / 说法 :mod (这) :quant 1))
        :op2 (s13g / 表示-01 :aspect performance
            :ARG0 s13d
            :ARG1 (s13h / and
                :op1 (s13i / 知道-01 :aspect state :polarity -
                    :ARG0 (s13j / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13k / identity-91 :aspect state
                        :ARG1 (s13l / person :refer-person 3rd :refer-number singular)
                        :ARG2 (s13n / umr-unknown))
                    :quote s13g)
                :op2 (s13o / 见-01 :aspect performance :polarity - :mod (都)
                    :ARG0 s13j
                    :ARG1 (s13p / person :refer-person 3rd :refer-number singular)
                    :quote s13g)))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 加入-01 :aspect performance
        :ARG0 (s14p / individual-person :name (s14n / name :op1 "阿比迪"))
        :ARG1 (s14h / 黑帮))
    :op2 (s14c / 变成-01 :aspect performance
        :ARG1 s14p
        :end-state (s14f / 分子 :ARG1-of (s14g / 激进-01 :aspect state))
        :temporal (s14t / 近年)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-01 :aspect performance
        :ARG0 (s15m / worship-place)
        :ARG1 (s15c / 支持-01 :aspect performance
            :ARG1 (s15d / and :op1 (s15e / 反-01 :aspect performance :ARG1 (s15k / 恐)) :op2 (s15f / 尊严 :mod (生命))))
        :temporal (s15y / date-entity :year 2015))
    :op2 (s15h / 震惊-01 :aspect performance
        :ARG0 (s15i / 抱怨-01 :aspect performance :ARG0 s15p :temporal (当时))
        :ARG1 (s15j / 人 :ARG0-of (s15q / 负责-01 :aspect state)))
    :op3 (s15l / 展现-01 :aspect performance
        :ARG0 s15p
        :ARG1 (s15n / 面目 :mod (仇恨))
        :mod (继续)
        :temporal (后 :op1 s15b)))

Note: the individual 阿比迪 in this sentence is s15p; it is defined here as

(s15p / individual-person :name (s15pn / name :op1 "阿比迪")) in op2 of the sentence; the variable is the same node in every position.

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 就读-01 :aspect performance
        :ARG0 (s16p / individual-person :name (s16n / name :op1 "阿比迪"))
        :ARG1 (s16sc / school :name (s16scn / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16y / date-entity :year 2014))
    :op2 (s16c / 学习-01 :aspect performance
        :ARG0 s16p
        :ARG1 (s16m / 管理 :mod (工商)))
    :op3 (s16d / 开除-01 :aspect performance
        :ARG1 s16p
        :temporal (后 :op1 s16b)))

# ::snt 17
# sentence level graph:
(s17a / 回到-01 :aspect performance
    :ARG0 (s17p / 父母)
    :ARG1 (s17c / country :name (s17cn / name :op1 "利比亚"))
    :temporal (后 :op1 (s17x / 下台-01 :aspect performance
        :ARG1 (s17g / individual-person :name (s17gn / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))))))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 成为-01 :aspect performance
        :ARG1 (s18c / 住处
            :possessor (s18p / individual-person :name (s18pn / name :op1 "阿贝迪"))
            :place (s18d / city-district :name (s18dn / name :op1 "法尔洛菲德")))
        :ARG2 (s18e / 重点 :topic (s18f / 调查-01 :aspect performance :ARG0 (s18g / 警察))))
    :op2 (s18h / 利用-01 :aspect performance
        :ARG0 (s18i / 警察 :mod (武装))
        :ARG1 (s18j / 炸药 :mod (遥控))
        :purpose (s18k / 破门-01 :aspect performance :ARG0 s18i :ARG1 (s18l / 门)))
    :op3 (s18m / 进入-01 :aspect performance
        :ARG0 s18i
        :ARG1 (s18n / 房屋)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 逮捕-01 :aspect performance
        :ARG1 (s19i / individual-person
            :name (s19in / name :op1 "伊斯梅尔")
            :age (s19ag / temporal-quantity :quant 23 :unit (岁))
            :ARG1-of (s19r / have-rel-role-91 :ARG2 (s19p / individual-person :name (s19pn / name :op1 "阿贝迪")) :ARG3 (s19bb / 哥哥)))
        :place (s19pl / 南部 :part-of (s19c / city :name (s19cn / name :op1 "曼彻斯特"))))
    :op2 (s19d / 关联-01 :aspect state
        :ARG0 (s19e / and :op1 s19i :op2 (s19f / 案 :topic (s19g / 袭击-01 :aspect performance)))))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 展开-01 :aspect performance
        :mod (还)
        :ARG0 (s20c / 警方)
        :ARG1 (s20d / 行动)
        :place (s20e / 地点 :quant 2 :unit (个) :mod (另外)
            :part-of (s20f / 南部 :part-of (s20g / city :name (s20gn / name :op1 "曼彻斯特")))))
    :op2 (s20h / 突袭-01 :aspect performance
        :ARG0 s20c
        :ARG1 (s20i / 住址 :quant 1 :unit (个) :place (s20j / city-district :name (s20jn / name :op1 "华里区"))))
    :op3 (s20k / 逮捕-01 :aspect performance
        :ARG0 s20c
        :ARG1 (s20l / 人士 :quant 3 :unit (名) :mod (可能)
            :ARG1-of (s20m / identity-91 :aspect state
                :ARG2 (s20n / 支援-01 :aspect performance
                    :ARG0 s20l
                    :ARG1 (s20o / 网络 :possessor (s20p / 者 :ARG0-of (s20q / 袭击-01 :aspect performance))))))))

# ::snt 21
# sentence level graph:
(s21a / 报道-01 :aspect performance
    :ARG0 (s21p / 人员 :quant 1 :unit (位) :ARG0-of (s21q / 工作-01 :aspect state :place (s21r / 社区 :mod (穆斯林))))
    :ARG1 (s21b / and
        :op1 (s21c / 警告-01 :aspect performance :mod (曾)
            :quote s21a
            :ARG0 (s21d / person :refer-person 3rd :refer-number plural)
            :ARG1 (s21e / 人 :place (s21ec / country :name (s21ecn / name :op1 "英国")))
            :temporal (前 :op1 (temporal-quantity :quant 5 :unit (年))))
        :op2 (s21f / 发表-01 :aspect performance
            :mod (曾)
            :quote s21a
            :ARG0 (s21sal / individual-person :name (s21salN / name :op1 "萨尔曼"))
            :ARG1 (s21g / 言论 :topic (s21h / 声援-01 :aspect performance :ARG1 (s21i / 分子 :mod (恐怖)))))))

# ::snt 22
# sentence level graph:
(s22a / 试图-01 :aspect performance
    :ARG0 (s22b / 机关 :mod (情报))
    :ARG1 (s22c / 确定-02 :aspect performance
        :ARG0 s22b
        :ARG1 (s22d / umr-choice
            :op1 (s22e / 行事-01 :aspect performance :ARG0 (s22f / 者 :ARG0-of (s22g / 袭击-01 :aspect performance)) :mod (单独))
            :op2 (s22h / identity-91 :aspect state
                :ARG1 s22f
                :ARG2 (s22i / 成员 :possessor (s22j / 网络 :mod (s22k / 主义 :mod (s22l / 恐怖)))))))
    :temporal (后 :op1 (s22m / 浮现-01 :aspect performance
        :ARG1 (s22n / 情报 :ARG1-of (s22o / 声称-01 :aspect performance
            :ARG1 (s22p / 回-01 :aspect performance
                :ARG0 (s22q / person :refer-person 3rd :refer-number singular)
                :goal (s22r / country :name (s22rn / name :op1 "叙利亚"))
                :temporal (s22t / 最近)
                :mod (可能))))))

# ::snt 23
# sentence level graph:
(s23a / 告诉-01 :aspect performance
    :ARG0 (s23b / individual-person
        :name (s23bn / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23c / have-org-role-91 :ARG2 (s23d / government-organization :name (s23dn / name :op1 "法国" :op2 "内政" :op3 "部")) :ARG3 (s23e / 部长)))
    :ARG2 (s23f / company :name (s23fn / name :op1 "法国" :op2 "电视台"))
    :ARG1 (s23g / and
        :op1 (s23h / 回来-01 :aspect performance
            :ARG0 (s23i / individual-person :name (s23in / name :op1 "萨尔曼"))
            :source (s23j / country :name (s23jn / name :op1 "叙利亚"))
            :quote s23a)
        :op2 (s23k / 有-03 :aspect state
            :ARG0 s23i
            :ARG1 (s23l / 联系-01 :aspect state
                :ARG1 (s23m / organization :name (s23mn / name :op1 "伊斯兰国"))
                :ARG1-of (s23n / 证实-01 :aspect performance :mod (已)))
            :quote s23a)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 逮捕-01 :aspect performance
        :ARG0 (s24c / 当局 :place (s24d / country :name (s24dn / name :op1 "叙利亚")))
        :ARG1 (s24e / 父亲 :ARG3-of (s24f / have-rel-role-91 :ARG2 (s24g / 者 :ARG0-of (s24h / 袭击-01 :aspect performance))))
        :temporal (s24i / date-entity :month 5 :day 23))
    :op2 (s24j / 逮捕-01 :aspect performance
        :ARG0 s24c
        :ARG1 (s24k / 弟弟 :ARG3-of (s24l / have-rel-role-91 :ARG2 s24g))
        :temporal (s24m / date-entity :month 5 :day 24)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 怀疑-01 :aspect performance
        :ARG0 (s25c / 弟弟 :ARG3-of (s25d / have-rel-role-91 :ARG2 (s25e / individual-person :name (s25en / name :op1 "萨尔曼"))))
        :ARG1 (s25f / 策划-01 :aspect performance
            :ARG1 (s25g / 袭击-01 :aspect performance)
            :place (s25h / country :name (s25hn / name :op1 "叙利亚"))))
    :op2 (s25i / 接触-01 :aspect performance
        :ARG0 s25c
        :ARG1 s25e
        :frequency (频繁))
    :op3 (s25j / 熟知-01 :aspect state
        :ARG0 s25c
        :ARG1 (s25k / 计划 :topic (s25l / 爆炸-01 :aspect performance
            :place (s25m / sports-facility :name (s25mn / name :op1 "曼彻斯特" :op2 "竞技场")))))))

# ::snt 26
# sentence level graph:
(s26a / 显示-01 :aspect performance
    :ARG0 (s26b / 图片
        :ARG1-of (s26c / 发表-01 :aspect performance :ARG0 (s26d / newspaper :name (s26dn / name :op1 "纽约时报")))
        :topic (s26e / 残片 :part-of (s26f / 装置 :mod (简易) :purpose (s26g / 爆炸-01 :aspect state))))
    :ARG1 (s26h / and
        :op1 (s26i / 藏-01 :aspect performance
            :ARG1 (s26j / 炸药 :possessor (s26k / 炸弹))
            :place (s26l / 中 :op1 (s26m / 容器 :mod (轻量级) :material (s26n / 金属))))
        :op2 (s26o / 藏-01 :aspect performance
            :ARG1 s26f
            :place (s26p / 中 :op1 (s26q / or :op1 (s26r / 夹克衫 :mod (黑色)) :op2 (s26s / 背包 :mod (蓝色)))))))

# ::snt 27
# sentence level graph:
(s27a / have-place-91 :aspect state
    :ARG1 (s27b / 者 :ARG1-of (s27c / 受害-01 :aspect performance) :quant (大多数))
    :ARG2 (s27e / 周围 :op1 (s27f / 者 :ARG0-of (s27g / 袭击-01 :aspect performance)))
    :temporal (s27d / 事发-01 :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 掀翻-01 :aspect performance
        :force (s28c / 冲击力 :possessor (s28d / 爆炸-01 :aspect performance))
        :ARG1 (s28e / 身躯 :possessor (s28f / person :refer-person 3rd :refer-number singular)))
    :op2 (s28g / 穿透-01 :aspect performance
        :ARG0 s28e
        :ARG1 (s28h / 大门 :ARG1-of (s28i / 进入-01 :aspect performance :ARG1 (s28j / sports-facility :name (s28jn / name :op1 "竞技场")))))
    :op3 (s28k / 暗示-01 :aspect performance
        :ARG1 (s28l / 藏-01 :aspect performance
            :ARG1 (s28m / 装置 :purpose s28d)
            :place (s28o / 背包)
            :mod (可能)))
    :op4 (s28p / 推-01 :aspect performance
        :ARG0 s28c
        :ARG1 s28f
        :direction (前)
        :temporal s28d))

# ::snt 29
# sentence level graph:
(s29a / 发现-01 :aspect performance :mod (也)
    :ARG1 (s29b / 装置 :mod (小型)
        :ARG1-of (s29c / identity-91 :aspect state :mod (疑似) :ARG2 (s29d / 引爆器 :mod (手动)))))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30z / 表示-01 :aspect performance
        :ARG0 (s30b / individual-person
            :name (s30bn / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30c / have-org-role-91 :ARG2 (s30d / government-organization :name (s30dn / name :op1 "内政")) :ARG3 (s30e / 大臣)))
        :ARG1 (s30f / 愤怒-01 :aspect state :ARG0 s30b :quote s30z
            :cause (s30g / 泄露-01 :aspect performance
                :ARG1 (s30i / 信息 :mod (绝密) :topic (s30j / 名字 :possessor (s30k / individual-person :name (s30kn / name :op1 "阿贝迪"))))
                :place (s30m / 媒体 :mod (新闻))
                :temporal (s30l / 内 :op1 (temporal-quantity :quant (数) :unit (小时))))))
    :op2 (s30p / 妨碍-01 :aspect performance
        :ARG0 s30g
        :ARG1 (s30q / 工作 :topic (s30r / 调查-01 :aspect performance)))
    :op3 (s30t / 需要-02 :aspect state
        :ARG0 (s30u / 人员 :ARG0-of (s30v / 调查-01 :aspect performance))
        :ARG2 (s30w / 避免-01 :aspect performance
            :ARG0 s30u
            :ARG1 (s30x / 引起-01 :aspect performance
                :ARG1 (s30y / 警觉 :possessor (s30z2 / 共犯 :possessor (s30z3 / 者 :ARG0-of (s30z4 / 袭击-01 :aspect performance))))))))

# ::snt 31
# sentence level graph:
(s31a / 要求-02 :aspect performance
    :ARG0 (s31p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31b / country :name (s31bn / name :op1 "美国"))
    :ARG2 (s31c / 泄露-01 :aspect performance :polarity - :mod (继续)
        :ARG1 (s31d / 信息)))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32z / 认为-02 :aspect state
        :ARG1 (s32b / 行为 :mod (这) :quant 1 :unit (种)
            :topic (s32c / 背叛-01 :aspect performance
                :ARG0 (s32d / 官员 :mod (我行我素) :possessor (s32e / 机构 :mod (情报)))))
        :ARG2 (s32f / 不利-01 :aspect state :degree intensifier :mod (极其)
            :ARG1 (s32g / 行动 :mod (国际) :topic (s32h / 调查-01 :aspect performance))))
    :op2 (s32i / 表明-01 :aspect performance
        :ARG0 s32b
        :ARG1 (s32j / 扩大-01 :aspect activity :mod (正) :mod (不断)
            :ARG1 (s32k / 漏洞 :possessor (s32l / 行动 :mod (安全) :possessor (s32m / and :op1 (s32n / country :name (s32nn / name :op1 "美国")) :op2 (s32o / country :name (s32on / name :op1 "法国")))))))))

# ::snt 33
# sentence level graph:
(multi-sentence
    :snt1 (s33a / 报道-01 :aspect performance
        :ARG0 (s33b / company :name (s33bn / name :op1 "BBC"))
        :ARG1 (s33c / 表示-01 :aspect performance
            :ARG0 (s33d / and
                :op1 (s33e / government-organization :name (s33en / name :op1 "英国" :op2 "政府"))
                :op2 (s33f / 警察))
            :ARG1 (s33g / 愤怒-01 :aspect state :ARG0 s33d)
            :temporal (s33h / 后 :op1 (s33i / 展示-01 :aspect performance
                :ARG0 (s33j / 报纸 :place (s33jc / country :name (s33jn / name :op1 "美国")))
                :ARG1 (s33k / 照片 :topic (s33l / 现场 :topic (s33m / 爆炸-01 :aspect performance)))
                :mod (明显)))))
    :snt2 (s33n / 表示-01 :aspect performance
        :ARG0 (s33o / 主任 :mod (反恐) :ARG1-of (s33p / have-org-role-91 :ARG2 (s33q / 警察)))
        :ARG1 (s33r / 摧毁-01 :aspect performance
            :ARG0 (s33s / 泄露 :aspect performance)
            :ARG1 (s33t / and
                :op1 (s33u / 调查-01 :aspect performance :possessor (s33v / person :refer-person 3rd :refer-number plural))
                :op2 (s33w / 自信 :possessor (s33x / and :op1 (s33y / 受害者) :op2 (s33z / 目击者))))))
    :snt3 (s33aa / 补充-01 :aspect performance
        :ARG0 (s33ab / 人士 :ARG1-of? (s33ac / 消息 :mod (白厅)))
        :ARG1 (s33ad / 愤怒-01 :aspect state :ARG0 (s33ae / person :refer-person 1st :refer-number plural)
            :quote s33a
            :mod (深感)))
    )

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 发现-01 :aspect performance
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品 :ARG1-of (s34e / 可疑-01 :aspect state))
        :place (s34f / park :name (s34fn / name :op1 "座堂" :op2 "花园"))
        :temporal (s34g / date-entity :day (s34h / 第二天) :dayperiod (s34i / 傍晚) :time (s34j / h13m32)))
    :op2 (s34k / 出动-01 :aspect performance
        :ARG0 s34c
        :ARG1 (s34l / 小组 :topic (s34m / 控制-01 :aspect performance :ARG1 (s34n / 爆炸-01 :aspect performance)))))

# ::snt 35
# sentence level graph:
(s35a / 据-02 :aspect state
    :ARG1 (s35b / 确认-01 :aspect performance
        :ARG1 (s35c / identity-91 :aspect state
            :ARG1 (s35d / 物品)
            :ARG2 (s35e / 衣物 :ARG1-of (s35f / 遗留-01 :aspect performance :place (s35g / 现场)))))
    :temporal (s35h / 后来))

# ::snt 36
# sentence level graph:
(s36a / 提供-01 :aspect performance
    :ARG0 (s36b / and
        :op1 (s36c / 居民 :place (s36d / city :name (s36dn / name :op1 "曼彻斯特")))
        :op2 (s36e / 公司 :mod (出租车)))
    :ARG1 (s36f / and
        :op1 (s36g / 交通 :mod (免费))
        :op2 (s36h / 住宿 :mod (免费)))
    :ARG2 (s36i / 民众 :ARG1-of (s36j / 滞留-01 :aspect performance :place (s36k / 演唱会)))
    :medium (s36l / cultural-artifact :name (s36ln / name :op1 "Twitter")))

# ::snt 37
# sentence level graph:
(s37a / 走散-01 :aspect performance
    :ARG0 (s37b / and
        :op1 (s37c / 父母 :quant (许多))
        :op2 (s37d / 孩子))
    :place (s37e / 中 :op1 (s37f / 演唱会))
    :temporal (s37g / 后 :op1 (s37h / 事发-01 :aspect performance)))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 提供-02 :aspect performance
        :ARG0 (s38c / 酒店 :quant 1 :unit (家) :mod (附近))
        :ARG2 (s38d / 儿童 :ARG1-of (s38e / 走失-01 :aspect performance))
        :ARG3 (s38f / 庇护-01 :aspect state))
    :op2 (s38g / 带到-01 :aspect performance
        :ARG0 (s38h / 警方)
        :ARG1 (s38i / 父母)
        :goal (s38k / 酒店)
        :purpose (s38l / 认领-01 :aspect performance :ARG0 s38i :ARG1 (s38m / 小孩))))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39b / 暂停-01 :aspect performance
        :ARG1 (s39f / 服务 :possessor (s39c / station
            :name (s39cn / name :op1 "曼彻斯特" :op2 "维多利亚站")
            :quant (部分)
            :place (s39d / 下 :op1 (s39e / 竞技场)))))
    :op2 (s39g / 疏散-01 :aspect performance :ARG1 (s39h / 乘客))
    :op3 (s39i / 关闭-01 :aspect performance
        :ARG1 s39c
        :temporal (s39j / date-entity :day (s39k / 第二天))
        :mod (继续)))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 称-01 :aspect performance
        :ARG0 (s40c / individual-person
            :name (s40cn / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40d / have-org-role-91 :ARG3 (s40e / 首相)))
        :ARG1 (s40f / 事件)
        :ARG2 (s40g / 袭击-01 :aspect state :mod (恐怖)
            :ARG1-of (s40h / 骇人听闻-01 :aspect state)
            :quote s40b))
    :op2 (s40i / 主持-01 :aspect performance
        :ARG0 s40c
        :ARG1 (s40j / government-organization :name (s40jn / name :op1 "民事" :op2 "紧急" :op3 "情况" :op4 "委员会"))
        :temporal (s40k / date-entity :day (s40kd / 第二天) :dayperiod (s40kp / 早上))))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 称-01 :aspect performance
        :ARG0 (s41c / individual-person :name (s41cn / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41d / 事件)
        :ARG2 (s41e / 行为 :ARG1-of (s41f / 邪恶-01 :aspect state) :quote s41b))
    :op2 (s41g / 致敬-01 :aspect performance
        :ARG0 s41c
        :ARG2 (s41h / and
            :op1 (s41i / 居民 :mod (当地)
                :ARG0-of (s41j / 帮助-01 :aspect performance
                    :ARG1 (s41k / 者 :ARG1-of (s41l / 受害-01 :aspect performance))))
            :op2 (s41m / 企业))))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01 :aspect performance
    :ARG0 (s42b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01 :aspect performance :mod (将)
        :ARG0 s42b
        :ARG1 (s42d / 仪式 :mod (守夜))
        :place (s42e / park :name (s42en / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42f / date-entity :day (s42fd / 第二天) :dayperiod (s42fp / 晚上))
        :quote s42a)
    :temporal (s42g / 后来))

# ::snt 43
# sentence level graph:
(s43a / 宣布-01 :aspect performance
    :ARG0 (s43b / 党派 :quant (各大))
    :ARG1 (s43c / 暂停-01 :aspect performance
        :ARG1 (s43d / 活动 :mod (竞选)
            :topic (s43e / 大选
                :temporal (s43f / date-entity :year 2017)
                :place (s43g / country :name (s43gn / name :op1 "英国"))))
        :quote s43a))

# ::snt 44
# sentence level graph:
(s44a / 表达-01 :aspect performance
    :ARG0 (s44b / individual-person
        :name (s44bn / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44c / have-org-role-91 :ARG3 (s44d / 女王)))
    :ARG2 (s44e / 人们 :ARG1-of (s44f / 影响-01 :aspect performance
        :ARG0 (s44g / 事件 :mod (这) :ARG1-of (s44h / 可怕-01 :aspect state))))
    :ARG1 (s44i / 同情 :possessor s44b :ARG1-of (s44j / 深切-01 :aspect state :mod (最))))

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01 :aspect performance
        :ARG0 (s45c / 作家 :mod (政治) :mod (专栏))
        :ARG1 (s45d / cultural-artifact :name (s45dn / name :op1 "推特"))
        :temporal (s45e / 后 :op1 (s45f / 事发-01 :aspect performance)))
    :op2 (s45g / 称-02 :aspect performance
        :ARG0 s45c
        :ARG1 (s45h / 需要-02 :aspect state
            :ARG0 s45c
            :ARG2 (s45i / 寻找-01 :aspect performance
                :ARG0 s45c
                :ARG1 (s45j / 方案 :mod (最终) :topic (s45k / 解决-01 :aspect performance)))))
    :op3 (s45l / 认为-02 :aspect state
        :ARG0 (s45m / 人 :quant (部分))
        :ARG1 (s45n / have-91 :aspect state
            :ARG1 (s45o / 推特 :possessor s45c)
            :ARG2 (s45p / 嫌疑 :topic (s45q / 煽动-01 :aspect performance
                :ARG0 s45o
                :ARG1 (s45r / 清洗-01 :aspect performance :mod (种族)
                    :ARG1 (s45s / 群体 :mod (穆斯林) :place (s45t / country :name (s45tn / name :op1 "英国"))))))))
    :op4 (s45u / 惹-01 :aspect performance
        :ARG0 s45o
        :ARG1 (s45v / 非议)))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 举办-01 :aspect performance
        :ARG0 (s46c / association :name (s46cn / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46d / 仪式 :mod (默哀))
        :temporal (s46e / 前 :op1 (s46f / 开赛-01 :aspect performance
            :ARG0 (s46j / and
                :op1 (s46k / sports-organization :name (s46kn / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部") :mod (当地))
                :op2 (s46l / sports-organization :name (s46ln / name :op1 "阿贾克斯") :place (s46m / country :name (s46mn / name :op1 "荷兰"))))
            :ARG1 (s46g / 决赛 :mod (欧霸杯)
                :temporal (s46h / date-entity :year 2017)
                :place (s46i / country :name (s46in / name :op1 "瑞典"))))))
    :op2 (s46n / 加强-01 :aspect performance
        :ARG1 (s46o / 措施 :mod (安全 防护))
        :place (s46p / 周边 :op1 (s46q / 球场)))
    :op3 (s46r / 系上-01 :aspect performance
        :ARG0 (s46s / 球员 :quant (两队))
        :ARG1 (s46t / 丝带 :mod (黑))
        :manner (不约而同))
    :op4 (s46u / 表达-01 :aspect performance
        :ARG0 s46s
        :ARG1 (s46v / 哀悼-01 :aspect performance
            :ARG0 s46s
            :ARG1 (s46w / 者 :ARG1-of (s46x / 罹难-01 :aspect performance))
            :topic (s46y / 事件 :mod (此)))))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01 :aspect performance
        :mod (也)
        :ARG0 (s47c / sports-organization :name (s47cn / name :op1 "曼联"))
        :ARG1 (s47d / have-condition-91 :aspect state
            :ARG1 (s47e / 举办-01 :aspect performance :polarity - :mod (将)
                :ARG1 (s47f / 仪式 :mod (庆祝) :mod (游行)))
            :ARG2 (s47g / 夺冠-01 :aspect performance :ARG0 s47c :mod (顺利)))
        :temporal (此前))
    :op2 (s47i / 决议-01 :aspect performance
        :ARG0 (s47j / 乐团 :mod (当地) :place (s47k / country :name (s47kn / name :op1 "瑞典")))
        :ARG1 (s47l / 取消-01 :aspect performance
            :ARG1 (s47m / 出席-01 :aspect performance :ARG0 s47j :ARG1 (s47n / 演出 :mod (开幕))))
        :temporal (s47o / 后 :op1 (s47p / 获知-01 :aspect performance :ARG0 s47j :ARG1 (s47q / 爆炸-01 :aspect performance))))
    :op3 (s47r / 表示-01 :aspect performance
        :ARG0 s47j
        :ARG1 (s47s / identity-91 :aspect state :polarity -
            :ARG1 (s47t / thing :mod (这) :refer-number singular :refer-person 3rd)
            :ARG2 (s47u / 时机 :topic (s47v / 演出)))
        :mod (透过)))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献给-01 :aspect performance
        :ARG0 (s48c / sports-organization :name (s48cn / name :op1 "曼联"))
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / city :name (s48en / name :op1 "曼彻斯特市"))
        :temporal (s48f / 后 :op1 (s48g / 夺冠-01 :aspect performance :ARG0 s48c :place (s48h / event :name (s48hn / name :op1 "欧霸杯")))))
    :op2 (s48i / 捐出-01 :aspect performance
        :ARG0 (s48j / sports-organization :name (s48jn / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部"))
        :mod (亦)
        :ARG1 (s48k / monetary-quantity :quant 1000000 :unit (英镑))
        :purpose (s48l / 基金 :mod (救助)))
    :op3 (s48m / 联手-01 :aspect performance :ARG0 s48j :ARG1 s48c)
    :op4 (s48n / 成为-01 :aspect performance
        :ARG1 (s48o / 话题 :mod (大)
            :topic (s48q / 作品 :mod (图文) :mod (衍伸))
            :place (s48p / 网络 :mod (社交))))
    )

# ::snt 49
# sentence level graph:
(s49a / but-91
    :ARG1 (s49b / 震惊-01 :aspect state
        :ARG1 (s49c / individual-person :name (s49cn / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉"))
        :temporal (后 :op1 (s49e / 听闻-01 :aspect performance :ARG0 s49c :ARG1 (s49f / 爆炸-01 :aspect performance))))
    :ARG2 (s49g / 指定-01 :aspect performance
        :ARG0 (s49h / 政府 :mod (当地))
        :ARG1 (s49j / sports-facility :name (s49jn / name :op1 "阿提哈德" :op2 "球场"))
        :ARG2 (s49k / 中心 :mod (紧急 救难))
        :temporal (s49m / date-entity :day (当晚))
        :purpose (s49l / 协助-01 :aspect performance :ARG0 s49k :ARG1 (s49p / 者 :ARG1-of (s49q / 伤-01 :aspect performance)))))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 拿下-01 :aspect performance
        :ARG0 (s50c / sports-organization :name (s50cn / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部"))
        :ARG1 (s50d / 冠军 :mod (总) :topic (s50e / 联赛 :mod (超级) :place (s50f / country :name (s50fn / name :op1 "英格兰"))))
        :temporal (前夕 :op1 (s50h / 开赛-01 :aspect performance :ARG1 (s50i / 总决赛 :mod (足总杯)))))
    :op2 (s50k / 取消-01 :aspect performance
        :ARG0 s50c
        :ARG1 (s50l / 活动 :mod (庆祝) :mod (原本) :topic (s50m / 游街-01 :aspect performance))
        :reason (s50n / 事件 :mod (此一)))
    :op3 (s50p / 投入-01 :aspect performance
        :ARG0 s50c
        :ARG1 (s50q / 资源 :mod (原本))
        :goal (s50r / 行列 :topic (s50s / 救助-01 :aspect performance))))

# ::snt 51
# sentence level graph:
(s51a / 取消-01 :aspect performance :mod (也)
    :ARG0 (s51b / sports-organization :name (s51bn / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部") :mod (另) :quant (一))
    :ARG1 (s51c / 活动 :mod (直播) :mod (原订)
        :ARG1-of (s51d / 举办-01 :aspect performance
            :place (s51e / sports-facility :name (s51en / name :op1 "酋长" :op2 "球场")
                :ARG1-of (s51f / identity-91 :aspect state :ARG2 (s51g / 主场 :possessor s51b)))))
    :reason (s51h / 因素 :mod (安全)))

# ::snt 52
# sentence level graph:
(s52a / 成为-01 :aspect performance
    :ARG1 (s52b / sports-facility :name (s52bn / name :op1 "千禧" :op2 "球场"))
    :ARG2 (s52f / 比赛 :mod (足球) :ord (s52g / ordinal-entity :value 1 :unit (个))
        :ARG1-of (s52h / 封闭-01 :aspect performance :polarity -
            :ARG1 (s52i / 顶棚)
            :cause (s52j / and :op1 (s52k / 音乐会) :op2 (s52l / 橄榄 球赛))))
    :reason (s52m / 事件 :mod (此一))
    :temporal (s52n / date-entity :year 2017))

# ::snt 53
# sentence level graph:
(s53a / 写道-01 :aspect performance
    :ARG0 (s53b / individual-person :name (s53bn / name :op1 "亚莉安娜"))
    :medium (s53c / cultural-artifact :name (s53cn / name :op1 "推特"))
    :temporal (temporal-quantity :quant (几) :unit (小时) :mod (后 :op1 (s53e / 事发-01 :aspect performance)))
    :ARG1 (s53f / and
        :op1 (s53g / 碎-01 :aspect performance :mod (都) :ARG1 (s53h / 心) :quote s53a)
        :op2 (s53i / 抱歉-01 :aspect state :ARG0 s53b :manner (心底) :quote s53a)
        :op3 (s53j / 知道-01 :aspect state :polarity - :ARG0 s53b
            :ARG1 (s53k / 说-01 :aspect performance :ARG0 s53b :ARG1 (s53l / thing :refer-number singular :refer-person 3rd))
            :quote s53a)))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 确定-01 :aspect performance
        :ARG0 (s54c / 公司 :mod (唱片))
        :ARG1 (s54d / 取消-01 :aspect performance
            :ARG1 (s54e / 演出 :mod (欧洲) :quant (场次)
                :topic (s54f / 巡回 :mod (世界) :mod (危险 尤物))))
        :temporal (其后))
    :op2 (s54h / 让-02 :aspect state
        :ARG0 s54c
        :ARG1 (s54i / individual-person :name (s54in / name :op1 "亚莉安娜"))
        :ARG2 (s54j / 返回-01 :aspect performance :mod (先)
            :ARG0 s54i
            :goal (s54k / state :name (s54kn / name :op1 "佛罗里达" :op2 "州")
                :part-of (s54l / country :name (s54ln / name :op1 "美国")))
            :purpose (s54m / 休息-01 :aspect performance :ARG0 s54i :place (s54n / 家 :possessor s54i)))))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55b / 搭乘-01 :aspect performance
        :ARG0 (s55c / individual-person :name (s55cn / name :op1 "亚莉安娜"))
        :ARG1 (s55d / 飞机 :mod (私人))
        :temporal (s55e / date-entity :day (s55ed / 翌日) :dayperiod (s55ep / 下午))
        :goal (s55f / state :name (s55fn / name :op1 "佛州")))
    :op2 (s55g / 拍-01 :aspect performance
        :ARG0 (s55h / 媒体)
        :ARG1 s55c
        :ARG2 (s55i / 憔悴-01 :aspect state :ARG1 (s55j / 神情 :possessor s55c)))
    :op3 (s55k / 浮肿-01 :aspect state :ARG1 (s55l / 眼睛 :possessor s55c)))

# ::snt 56
# sentence level graph:
(s56a / 发表-01 :aspect performance
    :ARG0 (s56b / individual-person :name (s56bn / name :op1 "亚莉安娜"))
    :ARG1 (s56c / 声明 :topic (s56d / 愿意-01 :aspect state
        :ARG0 s56b
        :ARG1 (s56e / and
            :op1 (s56f / 支付-01 :aspect performance
                :ARG0 s56b
                :ARG1 (s56g / 丧葬费用 :possessor (s56h / 粉丝 :mod (所有) :ARG1-of (s56i / 遇难-01 :aspect performance))))
            :op2 (s56j / 举办-01 :aspect performance :ARG0 s56b :ARG1 (s56k / 追思)))))
    :temporal (temporal-quantity :quant 3 :unit (天) :mod (后 :op1 (s56m / 事发-01 :aspect performance))))

# ::snt 57
# sentence level graph:
(s57a / 宣布-01 :aspect performance :mod (也)
    :ARG0 (s57b / 公司 :mod (唱片))
    :ARG1 (s57c / 举行-01 :aspect performance :mod (照常)
        :ARG1 (s57d / and
            :op1 (s57e / 演唱会 :quant (部分) :place (s57f / 国家 :mod (欧洲)))
            :op2 (s57g / 巡回 :place (s57h / 洲 :mod (亚洲)))))
    :quote s57a)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01 :aspect performance
    :ARG0 (s58b / individual-person :name (s58bn / name :op1 "亚莉安娜"))
    :ARG1 (s58c / 重返-01 :aspect performance :mod (会) :ARG0 s58b
        :goal (s58d / city :name (s58dn / name :op1 "曼彻斯特") :place (s58e / country :name (s58en / name :op1 "英国")))
        :ARG1 (s58f / 举行-01 :aspect performance :ARG0 s58b
            :ARG1 (s58g / show :name (s58gn / name :op1 "One" :op2 "Love" :op3 "Manchester") :mod (公益))))
    :temporal (s58h / date-entity :month 5 :day 27))

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59x / 宣布-01 :aspect performance
        :ARG1 (s59b / 举行-01 :aspect performance
            :ARG1 (s59c / 演唱会 :mod (公益))
            :place (s59d / sports-facility :name (s59dn / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
            :temporal (s59e / date-entity :month 6 :day 4))
        :temporal (s59f / date-entity :month 5 :day 30))
    :op2 (s59g / 包括-01 :aspect state
        :ARG0 (s59h / 艺人 :ARG0-of (s59i / 演出-01 :aspect performance :mod (共同)))
        :ARG1 (s59j / and
            :op1 (s59k / individual-person :name (s59kn / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
            :op2 (s59l / individual-person :name (s59ln / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
            :op3 (s59m / social-group :name (s59mn / name :op1 "酷玩" :op2 "乐团"))
            :op4 (s59o / individual-person :name (s59on / name :op1 "小" :op2 "贾斯汀"))
            :op5 (s59p / individual-person :name (s59pn / name :op1 "亚瑟小子"))
            :op6 (s59q / individual-person :name (s59qn / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
            :op7 (s59r / individual-person :name (s59rn / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
            :op8 (s59s / individual-person :name (s59sn / name :op1 "黑眼" :op2 "豆豆"))
            :op9 (s59t / social-group :name (s59tn / name :op1 "接招" :op2 "合唱团"))))
    :op3 (s59u / 超过-01 :aspect state :mod (已)
        :ARG1 (s59v / 资金 :ARG1-of (s59w / 募得-01 :aspect performance))
        :ARG2 (s59y / monetary-quantity :quant 250 :unit (万美元))))

# ::snt 60
# sentence level graph:
(s60a / 表达-01 :aspect performance
    :ARG0 (s60b / and
        :op1 (s60c / 领导人 :quant (多国))
        :op2 (s60d / 政府))
    :ARG1 (s60e / 慰问-01 :aspect performance :ARG0 s60b)
    :topic (s60f / 包括-01 :aspect state :ARG0 s60b
        :ARG1 (s60g / and
            :op1 (s60g1 / and :op1 (s60c1 / country :name (s60c1n / name :op1 "亚美尼亚")) :op2 (s60c2 / country :name (s60c2n / name :op1 "澳大利亚")) :op3 (s60c3 / country :name (s60c3n / name :op1 "亚塞拜然")) :op4 (s60c4 / country :name (s60c4n / name :op1 "比利时")) :op5 (s60c5 / country :name (s60c5n / name :op1 "加拿大")) :op6 (s60c6 / country :name (s60c6n / name :op1 "中国")) :op7 (s60c7 / country :name (s60c7n / name :op1 "法国")) :op8 (s60c8 / country :name (s60c8n / name :op1 "德国")) :op9 (s60c9 / country :name (s60c9n / name :op1 "希腊")) :op10 (s60c10 / country :name (s60c10n / name :op1 "匈牙利")))
            :op2 (s60g2 / and :op1 (s60d1 / country :name (s60d1n / name :op1 "印度")) :op2 (s60d2 / country :name (s60d2n / name :op1 "伊朗")) :op3 (s60d3 / country :name (s60d3n / name :op1 "以色列")) :op4 (s60d4 / country :name (s60d4n / name :op1 "日本")) :op5 (s60d5 / country :name (s60d5n / name :op1 "肯亚")) :op6 (s60d6 / country :name (s60d6n / name :op1 "马来西亚")) :op7 (s60d7 / country :name (s60d7n / name :op1 "荷兰")) :op8 (s60d8 / country :name (s60d8n / name :op1 "挪威")) :op9 (s60d9 / country :name (s60d9n / name :op1 "巴勒斯坦")) :op10 (s60d10 / country :name (s60d10n / name :op1 "菲律宾")))
            :op3 (s60h / and :op1 (s60h1 / country :name (s60h1n / name :op1 "俄罗斯")) :op2 (s60h2 / country :name (s60h2n / name :op1 "新加坡")) :op3 (s60h3 / country :name (s60h3n / name :op1 "西班牙")) :op4 (s60h4 / country :name (s60h4n / name :op1 "瑞典")) :op5 (s60h5 / country :name (s60h5n / name :op1 "美国")))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1h)
               (s1h :after s2e)
               (s2e :after s5b)
               (s5b :after s7a)
               (s7a :after s11c)
               (s11c :after s16b)
               (s16b :after s17a)
               (s17a :after s18b)
               (s18b :after s19b)
               (s19b :after s20b)
               (s20b :after s22a)
               (s22a :after s23a)
               (s23a :after s24b)
               (s24b :after s25b)
               (s25b :after s26a)
               (s26a :after s27a)
               (s27a :after s28b)
               (s28b :after s29a)
               (s29a :after s30a)
               (s30a :after s31a)
               (s31a :after s32a)
               (s32a :after s33a)
               (s33a :after s34a)
               (s34a :after s35a)
               (s35a :after s36a)
               (s36a :after s37a)
               (s37a :after s38a)
               (s38a :after s39a)
               (s39a :after s40a)
               (s40a :after s41a)
               (s41a :after s42a)
               (s42a :after s43a)
               (s43a :after s44a)
               (s44a :after s45a)
               (s45a :after s46a)
               (s46a :after s47a)
               (s47a :after s48a)
               (s48a :after s49a)
               (s49a :after s50a)
               (s50a :after s51a)
               (s51a :after s52a)
               (s52a :after s53a)
               (s53a :after s54a)
               (s54a :after s55a)
               (s55a :after s56a)
               (s56a :after s57a)
               (s57a :after s58a)
               (s58a :after s59a)
               (s59a :after s60a)
               (s2e :overlap s2l)
               (s2e :overlap s2d)
               (s2e :overlap s2w)
               (s3e :overlap s3l)
               (s7a :overlap s7d)
               (s7a :overlap s7f)
               (s9a :overlap s9p)
               (s9p :overlap s9v)
               (s9p :overlap s9h)
               (s9p :overlap s9r)
               (s10a :overlap s10a)
               (s12b :after s12e)
               (s12e :after s12f2)
               (s13a :overlap s13g)
               (s14b :after s14c)
               (s15b :after s15i)
               (s22a :overlap s22c)
               (s25b :overlap s25f)
               (s30a :overlap s30p)
               (s33a :overlap s33c)
               (s35a :after s35b)
               (s36a :overlap s36j)
               (s43a :overlap s43c)
               (s46b :overlap s46n)
               (s47b :overlap s47i)
               (s49a :overlap s49b)
               (s54b :overlap s54h)
               (s55b :overlap s55g)
               (s56a :overlap s56m)
               (s58a :overlap s58c)
               (s59x :overlap s59g))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s2e)
            (author :full-affirmative s2l)
            (author :full-affirmative s2d)
            (author :full-affirmative s2w)
            (author :full-affirmative s3e)
            (author :full-affirmative s3l)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4f)
            (author :full-affirmative s4g)
            (author :full-affirmative s4b)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-affirmative s6t)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s7e)
            (author :full-affirmative s7f)
            (author :full-affirmative s8a)
            (author :full-affirmative s8e)
            (author :full-affirmative s8g)
            (author :full-affirmative s9p)
            (author :full-affirmative s9v)
            (author :full-affirmative s9h)
            (author :full-affirmative s9r)
            (author :full-affirmative s9gd)
            (author :full-affirmative s10a :polarity)
            (author :full-negative s10a)
            (author :full-affirmative s11c)
            (author :full-affirmative s11l)
            (author :full-affirmative s11x)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12g)
            (author :full-affirmative s13c)
            (author :full-affirmative s13g)
            (author :full-negative s13i)
            (author :full-negative s13o)
            (author :full-affirmative s14b)
            (author :full-affirmative s14c)
            (author :full-affirmative s15b)
            (author :full-affirmative s15h)
            (author :full-affirmative s15l)
            (author :full-affirmative s16b)
            (author :full-affirmative s16c)
            (author :full-affirmative s16d)
            (author :full-affirmative s17a)
            (author :full-affirmative s18b)
            (author :full-affirmative s18h)
            (author :full-affirmative s18m)
            (author :full-affirmative s19b)
            (author :full-affirmative s20b)
            (author :full-affirmative s20h)
            (author :full-affirmative s20k)
            (author :full-affirmative s21a)
            (author :full-affirmative s21c)
            (author :full-affirmative s21f)
            (author :full-affirmative s22a)
            (author :full-affirmative s22c)
            (author :neutral-affirmative s22p)
            (author :full-affirmative s22m)
            (author :full-affirmative s23a)
            (author :full-affirmative s23h)
            (author :full-affirmative s24b)
            (author :full-affirmative s24j)
            (author :full-affirmative s25b)
            (author :neutral-affirmative s25f)
            (author :full-affirmative s25i)
            (author :full-affirmative s25j)
            (author :full-affirmative s26a)
            (author :full-affirmative s26i)
            (author :full-affirmative s26o)
            (author :full-affirmative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28g)
            (author :full-affirmative s28k)
            (author :full-affirmative s28p)
            (author :full-affirmative s29a)
            (author :full-affirmative s30z)
            (author :full-affirmative s30p)
            (author :full-affirmative s30t)
            (author :full-affirmative s31a)
            (author :full-negative s31c)
            (author :full-affirmative s32z)
            (author :full-affirmative s32i)
            (author :full-affirmative s34b)
            (author :full-affirmative s34k)
            (author :full-affirmative s35a)
            (author :full-affirmative s35b)
            (author :full-affirmative s36a)
            (author :full-affirmative s36j)
            (author :full-affirmative s37a)
            (author :full-affirmative s38b)
            (author :full-affirmative s38g)
            (author :full-affirmative s39b)
            (author :full-affirmative s39g)
            (author :full-affirmative s39i)
            (author :full-affirmative s40b)
            (author :full-affirmative s40i)
            (author :full-affirmative s41b)
            (author :full-affirmative s41g)
            (author :full-affirmative s42a)
            (author :full-affirmative s42c)
            (author :full-affirmative s43a)
            (author :full-affirmative s43c)
            (author :full-affirmative s44a)
            (author :full-affirmative s45b)
            (author :full-affirmative s45g)
            (author :full-affirmative s45u)
            (author :full-affirmative s46b)
            (author :full-affirmative s46n)
            (author :full-affirmative s46r)
            (author :full-affirmative s46u)
            (author :full-affirmative s47b)
            (author :full-affirmative s47i)
            (author :full-affirmative s47r)
            (author :full-affirmative s48b)
            (author :full-affirmative s48i)
            (author :full-affirmative s48m)
            (author :full-affirmative s48n)
            (author :full-affirmative s49b)
            (author :full-affirmative s49g)
            (author :full-affirmative s50b)
            (author :full-affirmative s50k)
            (author :full-affirmative s50p)
            (author :full-affirmative s51a)
            (author :full-affirmative s52a)
            (author :full-affirmative s53a)
            (author :full-affirmative s54b)
            (author :full-affirmative s54h)
            (author :full-affirmative s55b)
            (author :full-affirmative s55g)
            (author :full-affirmative s56a)
            (author :full-affirmative s57a)
            (author :full-affirmative s58a)
            (author :full-affirmative s58c)
            (author :full-affirmative s59x)
            (author :full-affirmative s59g)
            (author :full-affirmative s60a)
            (author :full-affirmative s60e)
            (author :full-affirmative s60f))
    :coref ((s1s :same-entity s3g)
            (s3g :same-entity s10g)
            (s1s :same-entity s53b)
            (s53b :same-entity s54i)
            (s54i :same-entity s55c)
            (s55c :same-entity s56b)
            (s56b :same-entity s58b)
            (s2e :same-event s3e)
            (s2l :same-event s3l)
            (s3e :same-event s7e)
            (s5f :same-event s6f)
            (s11p :same-entity s12p)
            (s12p :same-entity s12sal)
            (s12sal :same-entity s13l)
            (s13l :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s18p)
            (s18p :same-entity s19p)
            (s19p :same-entity s21salN)
            (s21salN :same-entity s22q)
            (s22q :same-entity s23i)
            (s23i :same-entity s25e)
            (s25e :same-entity s28f)
            (s12mo :same-entity s13m)
            (s13m :same-entity s15m)
            (s34d :same-entity s35d)
            (s41c :same-entity s42b)
            (s47c :same-entity s48c)
            (s48c :same-entity s47c)
            (s30b :same-entity s31p))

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

Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 临近-01 :ARG0 show; show; show :name name; name :op1 "“"; name :op2 "危险"; name :op3 "女人"; name :op4 "”"; name :op5 "巡回"; name :op6 "演唱会"; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person
  you have, the gold does not: 临近-01 :ARG0 演唱会; 演唱会; 演唱会 :mod 巡回; 巡回; 演唱会 :possessor individual-person; 演唱会 :mod event; event; event :name name; name :op1 "危险"; name :op2 "女人"
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 事发-01 :ARG0 implicit-argument; implicit-argument; 聚集-01 :aspect state; 购买-01 :aspect activity
  you have, the gold does not: 观众 :mod 现场; 聚集-01 :aspect performance; 购买-01 :aspect performance; 购买-01 :ARG0 人士
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 认定-02 :ARG1 事件; 认定-02 :ARG2 攻击-01; 攻击-01; 攻击-01 :manner 自杀-01; 自杀-01; 自杀-01 :aspect performance; 攻击-01 :aspect performance
  you have, the gold does not: 宣布-01 :ARG2 袭击-01; 袭击-01; 袭击-01 :aspect performance; 袭击-01 :mod 恐怖; 认定-02 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 认定-02 :ARG2 袭击-01; 袭击-01; 袭击-01 :aspect performance; 袭击-01 :mod 自杀; 自杀
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91 :aspect state; have-degree-91 :range 以来; ordinal-entity :range 以来; 以来 :op1 爆炸案; name :op1 "临时派" ... (2 more)
  you have, the gold does not: thing :refer-person 3rd; have-degree-91 :ARG1 袭击-01; 惨重-01 :aspect state; 袭击-01 :range 以来; thing; thing :refer-number singular; thing :refer-person 3rd; ordinal-entity :unit None; None; 袭击-01 :range 以来; 以来 :op1 策动-01; name :op1 "爱尔兰"; name :op2 "共和军"
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 身亡-01 :reason 爆炸-01; 包括-01 :ARG0 人; 包括-01; 包括-01 :ARG1 儿童; 儿童; 包括-01 :aspect state
  you have, the gold does not: 身亡-01 :cause 爆炸-01; 爆炸-01 :aspect performance; 人 :mod 另有; 另有
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 救护车 :unit 辆; 辆; 赶往-01 :ARG0 s9x4; s9x4; 护送-01 :ARG0 救护车; 护送-01 :ARG2 到-01; 到-01; 到-01 :ARG0 人; 到-01 :ARG1 医院; 医院 :place 当地; 到-01 :aspect performance; 救治-01 :ARG0 救护车; 救治-01 :ARG1 者; 者 ... (14 more)
  you have, the gold does not: 救护车 :unit None; None; 赶往-01 :ARG0 救护车; 护送-01 :ARG0 organization; 护送-01 :goal 医院; 医院 :mod 当地; 救治-01 :aspect performance; 救治-01 :ARG0 organization; 救治-01 :ARG1 人; 伤-01 :ARG1 人; 伤-01 :mod 轻; 轻; and :op4 exist-91; exist-91 ... (12 more)
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01 :place 事件
  you have, the gold does not: identity-91 :aspect state; 受伤-01 :place 中; 中; 中 :op1 事件
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; 裔 :mod world-region; world-region; world-region :name name; name :op1 "中东"; identity-91 :mod 籍; 籍; 籍 :mod country; name; 引起-01 :ARG0 individual-person; 引起-01; 引起-01 :ARG1 注意-01; 注意-01; 注意-01 :ARG0 部门 ... (7 more)
  you have, the gold does not: individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 22; temporal-quantity :unit None; None; 移民 :place country; 裔 :mod None; None
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 出生-01 :place 家庭; 家庭 :mod country; 家庭 :unit 个; 个; 家庭 :place 南部; 长大-01 :place city-district; 住-01 :ARG1 city-district; city-district; city-district :name name; 住-01 :aspect activity; and :op4 and; and :op1 去-01; 去-01; 去-01 :ARG0 and ... (27 more)
  you have, the gold does not: 出生-01 :place 南部; 出生-01 :ARG1 家庭; 家庭 :unit None; None; 家庭 :place country; 长大-01 :place 区; 区; 区 :name name; 住-01 :aspect state; 住-01 :place city-district; and :op4 礼拜-01; 礼拜-01; 礼拜-01 :aspect habitual; 礼拜-01 :ARG0 and ... (28 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; and :op1 否认-01; 否认-01 :ARG0 者; 者; 礼拜-00 :ARG0 者; 礼拜-00; 礼拜-00 :place 寺; 礼拜-00 :aspect habitual; 说法 :mod 这; 这; and :op2 表示-01; 表示-01 :ARG0 者; and; 知道-01 :ARG1 umr-unknown ... (16 more)
  you have, the gold does not: but-91 :ARG1 否认-01; 否认-01 :ARG0 礼拜者; 礼拜者; 礼拜者 :poss 寺; 说法 :mod None; None; 说法 :unit None; None; but-91 :ARG2 表示-01; 表示-01 :ARG0 礼拜者; 知道-01 :ARG1 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular ... (9 more)
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: consecutive; consecutive :op1 加入-01; consecutive :op2 变成-01; 变成-01 :ARG0 individual-person; 分子 :mod 激进; 激进; 激进 :aspect state; 变成-01 :temporal 来; 来 :op1 近年
  you have, the gold does not: and; and :op1 加入-01; and :op2 变成-01; 变成-01 :ARG1 individual-person; 分子 :mod None; None; 变成-01 :temporal 近年; 近年 :op1 来
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00; 布告-00 :ARG0 清真寺; 布告-00 :temporal date-entity; 布告-00 :mod 曾; 曾; 布告-00 :aspect performance; 布告-00 :topic and; 支持-01 :ARG1 反-01; 反-01; 反-01 :ARG1 恐; 恐; and :op2 尊严 ... (20 more)
  you have, the gold does not: 支持-01 :aspect performance; 支持-01 :ARG0 清真寺; 支持-01 :ARG1 布告; 布告; 布告 :mod None; None; and :op2 震惊-01; 震惊-01 :ARG1 负责人; 负责人; and :op3 展现-01; 展现-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular ... (6 more)
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: 就读-01 :ARG1 school; 就读-01 :temporal date-entity; date-entity; date-entity :year 2014; 学习-01 :ARG1 管理; 管理 :mod 工商; 学习-01 :temporal date-entity; 开除-01 :ARG0 school
  you have, the gold does not: 就读-01 :aspect performance; 就读-01 :place school; 学习-01 :aspect performance; 学习-01 :ARG1 工商; 工商 :mod? 管理; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  the gold has, you do not: 下台-01 :ARG0 individual-person
  you have, the gold does not: and; and :op1 下台-01; 下台-01 :ARG1 individual-person; and :op2 回到-01
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 成为-01 :ARG0 住处; 住处 :possessor individual-person; individual-person; individual-person :name name; name; name :op1 "阿贝迪"; 成为-01 :ARG1 重点; 调查-01 :topic 重点; and :op2 consecutive; consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 警察 :mod 武装 ... (8 more)
  you have, the gold does not: 成为-01 :ARG1 住处; 住处 :mod 阿贝迪; 阿贝迪; 成为-01 :ARG2 重点; 重点 :mod 调查-01; and :op2 利用-01; 利用-01; 利用-01 :aspect performance; 利用-01 :ARG0 警察; 警察 :mod None; None; 利用-01 :ARG1 炸药; 炸药 :mod None; None ... (6 more)
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: 被捕-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; identity-91 :aspect state; 被捕-01 :place 南部; city :part 南部; and :op2 关联-01; 关联-01; 关联-01 :ARG1 袭击案 ... (2 more)
  you have, the gold does not: 被捕-01 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 哥哥; 哥哥 :possessor individual-person; 被捕-01 :place 区域; 区域; 区域 :mod 南部; city :part 区域; 被捕-01 :ARG1 individual-person; and :op2 有; 有; 有 :aspect state; 有 :ARG1 关联 ... (5 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: 展开-01 :ARG1 行动-01; 行动-01; 行动-01 :ARG0 警方; 行动-01 :aspect activity; 地点 :mod 另外; 另外; 地点 :quant 2; 地点 :unit 个; 个; 地点 :place 南部; 南部; city :part 南部; 展开-01 :mod 还; 还 ... (19 more)
  you have, the gold does not: 警方 :mod None; None; 展开-01 :ARG1 行动; 行动; 地点 :quant None; None; 地点 :mod None; None; 地点 :place city; 展开-01 :op2 突袭-01; 住址 :unit None; None; 住址 :place local-region; local-region ... (10 more)
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 报-01; 报-01 :ARG0 人员; 人员; 人员 :unit 位; 位; 人员 :quant 1; 工作-01 :ARG0 人员; 工作-01 :aspect habitual; 工作-01 :place 社区; 社区; 社区 :mod 穆斯林; 穆斯林; 报-01 :ARG1 称-02; 称-02 ... (29 more)
  you have, the gold does not: and; and :op1 报称-01; 报称-01; 报称-01 :aspect performance; 报称-01 :ARG0 人; 工作-01 :ARG0 人; 人 :mod None; None; None :mod None; None; 报称-01 :ARG1 警告-01; 警告-01 :ARG0 person; person; person :refer-person 3rd ... (8 more)
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 机关 :mod 情报; 情报; 行事-01 :ARG0 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; 行事-01 :mod 单独; 单独; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :part 成员 ... (29 more)
  you have, the gold does not: and; and :op1 声称-01; 声称-01 :ARG0 s22x情报; s22x情报; 浮现-01 :ARG1 s22x情报; 声称-01 :ARG1 回过-01; 回过-01; 回过-01 :aspect performance; 回过-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 回过-01 :ARG1 叙利亚; 叙利亚 ... (11 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: 告诉-01; 告诉-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "热拉德"; name :op2 "·"; name :op3 "科隆博"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name ... (42 more)
  you have, the gold does not: empty
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: and :op1 逮捕-01; 逮捕-01 :ARG1 父亲; 父亲; have-rel-role-91 :ARG3 父亲; have-rel-role-91; have-rel-role-91 :ARG2 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; and :op2 逮捕-01; 逮捕-01; 逮捕-01 :ARG0 当局; 逮捕-01 :ARG1 弟弟 ... (5 more)
  you have, the gold does not: 逮捕-01 :ARG1 and; and :op1 person; person; person :poss? None; and :op2 person; person; person :refer-person 3rd; person :refer-number singular; 逮捕-01 :mod 分别; 分别
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and :op1 策划-01; 策划-01 :ARG0 弟弟; 弟弟; 接触-01 :ARG0 弟弟; 接触-01 :frequency 频繁; 频繁; 熟知-01 :ARG0 弟弟; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 爆炸-01 ... (5 more)
  you have, the gold does not: and :op1 怀疑-01; 怀疑-01 :ARG0 individual-person; name :op1 "弟弟"; 怀疑-01 :ARG1 策划-01; 策划-01 :ARG0 individual-person; 接触-01 :ARG0 individual-person; individual-person; individual-person :name name; 接触-01 :mod None; None; 熟知-01 :ARG0 individual-person; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸案 ... (5 more)
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 显示-01; 显示-01 :ARG0 图片; 图片; 发表-01 :ARG1 图片; 发表-01; 发表-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "纽约时报"; name :op3 "》"; 发表-01 :aspect performance; 图片 :mod 残片 ... (41 more)
  you have, the gold does not: empty
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 者; 受害-01 :ARG1 者; 受害-01; 受害-01 :aspect performance; 者 :quant 大多数; 大多数; have-location-91 :ARG1 周围; 周围 :op1 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance ... (3 more)
  you have, the gold does not: 事发-01 :temporal s27x大多数; s27x大多数; s27x大多数 :quant None; None; 事发-01 :place 周围; 周围 :op1 袭击者; 袭击者
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: and :op1 掀翻-00; 掀翻-00; 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 爆炸; 掀翻-00 :ARG1 身躯; 身躯; 身躯 :part 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; 掀翻-00 :aspect performance; and :op2 穿透-00 ... (26 more)
  you have, the gold does not: and :op1 掀翻-01; 掀翻-01; 掀翻-01 :aspect performance; 掀翻-01 :ARG0 冲击力; 冲击力 :mod 爆炸-01; 掀翻-01 :ARG1 袭击者; 袭击者; and :op2 穿透-01; 穿透-01; 穿透-01 :aspect performance; 穿透-01 :ARG0 冲击力; 穿透-01 :ARG1 大门; 进入-01 :ARG1 大门; 进入-01 :aspect performance ... (10 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 装置 :mod 小型; 小型; 疑似-01 :ARG0 装置; 疑似-01; 疑似-01 :ARG1 引爆器; 引爆器; 引爆器 :mod 手动; 手动; 疑似-01 :aspect state
  you have, the gold does not: 装置 :mod None; None; 装置 :mod None; None; 引爆-01 :ARG2 装置; 引爆-01; 引爆-01 :aspect state; 装置 :mod None; None; 发现-01 :mod None; None
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 大臣; 大臣 :mod 内政; 内政; 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 愤怒-01 :ARG0 individual-person; 愤怒-01 :quote 表示-01; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 媒体 :mod 新闻; 新闻 ... (72 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 大臣; 大臣 :mod None; None; 愤怒-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; and :op2 泄露-01; 泄露-01 :ARG0 信息; 绝密-01 :ARG1 信息; 绝密-01; 泄露-01 :ARG1 名字 ... (21 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 要求-02 :ARG1 方; 方; 方 :mod country; country; country :name name; name; name :op1 "美"; 要求-02 :ARG2 继续-01; 继续-01; 继续-01 :ARG0 方; 继续-01 :ARG1 泄露-01; 泄露-01 :ARG0 方; 泄露-01 :aspect process; 继续-01 :polarity - ... (2 more)
  you have, the gold does not: 要求-02 :aspect state; 要求-02 :ARG1 美方; 美方; 要求-02 :ARG2 泄露-01; 泄露-01 :aspect performance; 泄露-01 :polarity -; 泄露-01 :ARG0 美方
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 认为-02 :ARG1 行为; 行为 :mod 背叛-01; 背叛-01; 背叛-01 :ARG0 官员; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构; 机构 :mod 情报; 情报; 背叛-01 :aspect performance; 背叛-01 :quote s32i2; s32i2; 行为 :mod 这种; 认为-02 :ARG2 不利-01 ... (29 more)
  you have, the gold does not: 认为-02 :ARG1 背叛; 背叛; 背叛 :mod 这种; 行为 :ARG1 背叛; 行为 :ARG0 官员; 官员 :place 机构; 机构 :mod None; None; 认为-02 :ARG2 成功-01; 成功-01 :aspect performance; 成功-01 :ARG1 行动; 行动; 行动 :mod None; None ... (21 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 报道-01 :ARG0 company; company; company :name name; 称-02 :ARG1 and; and :op1 表示-01; 表示-01; 表示-01 :ARG0 and; and; and :op1 政府; 政府 :place country; country; country :name name ... (99 more)
  you have, the gold does not: 报道-01 :ARG0 organization; organization; organization :name name; 报道-01 :ARG1 and; 愤怒-01 :ARG0 政府; 政府 :mod None; None; 愤怒-01 :temporal 后; 展示-01 :ARG0 newspaper; newspaper; newspaper :name name; name :op2 "报纸"; 照片 :topic 现场; 现场 :topic 爆炸案 ... (20 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 可疑-01 :ARG0 物品; 可疑-01; 可疑-01 :aspect state; 物品 :place park; park; park :name name; date-entity :day 第二天; 第二天; consecutive :op2 出动-01; 控制-01 :ARG0 小组; 控制-01; 控制-01 :ARG1 爆炸-01 ... (3 more)
  you have, the gold does not: and; and :op1 发现-01; 物品 :mod None; None; 发现-01 :place 座堂; 座堂; 座堂 :mod? 花园; 花园; 花园 :name name; date-entity :dayperiod None; None; and :op2 出动-01; 小组 :mod None; None
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 确认-02; 确认-02 :ARG1 物品; 确认-02 :ARG2 衣物; 确认-02 :temporal 后来; 确认-02 :aspect performance
  you have, the gold does not: 确认-01; 确认-01 :aspect performance; 确认-01 :ARG1 物品; identity-91 :ARG1 物品; identity-91; identity-91 :ARG2 衣物; 确认-01 :temporal 后来
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 公司 :mod 出租车; 出租车; 交通 :mod 免费; 免费; 住宿 :mod 免费; 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会; 提供-01 :medium cultural-artifact; cultural-artifact; cultural-artifact :name name
  you have, the gold does not: and :op1 提供-01; 公司 :mod None; None; and; 交通 :mod None; None; 住宿 :mod None; 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会; 提供-01 :medium company; company; company :name name
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 走散-00; 走散-00 :ARG0 and; 父母 :quant 许多; 许多; 孩子 :quant 许多; 走散-00 :place 演唱会; 走散-00 :temporal 后; 走散-00 :aspect performance
  you have, the gold does not: 走散-01; 走散-01 :aspect performance; 走散-01 :ARG0 and; 走散-01 :place 演唱会; 走散-01 :temporal 后
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: 酒店 :place 附近; 附近; 酒店 :quant 1; 酒店 :unit 家; 家; 走失-00 :ARG0 儿童; 走失-00; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 父母 :refer-number plural; 带到-01 :ARG2 酒店; 带到-01 :purpose 认领-00 ... (4 more)
  you have, the gold does not: 酒店 :mod None; None; 酒店 :quant None; None; 提供-02 :ARG1 庇护-01; 走失-01 :ARG1 儿童; 走失-01; 走失-01 :aspect performance; 带到-01 :goal 酒店; 酒店; and :op3 认领-01; 认领-01; 认领-01 :aspect performance; 认领-01 :ARG0 父母 ... (2 more)
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; 地处-01 :ARG0 station; 地处-01; 地处-01 :ARG1 下方; 下方; 下方 :op1 竞技场 ... (13 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :aspect performance; 暂停-01 :ARG1 服务; 服务; station :ARG1 服务; name :op2 "维多利亚"; name :op3 "站"; 暂停-01 :place 竞技场; 竞技场 :place-of? None; 暂停-01 :mod None; None; and :op2 疏散-01; and :op3 关闭-01 ... (7 more)
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01; 称-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "特雷莎"; name :op2 "·"; name :op3 "梅"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 首相; 首相 ... (27 more)
  you have, the gold does not: empty
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01; 称-01 :ARG0 individual-person; 称-01 :ARG1 事件; 称-01 :ARG2 行为; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 致敬-01; 致敬-01 :ARG0 individual-person; 致敬-01 :ARG1 and; and; and :op1 居民 ... (15 more)
  you have, the gold does not: 称-02; 称-02 :aspect performance; 称-02 :ARG0 individual-person; 称-02 :ARG1 行为; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 事件
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 宣布-01; 宣布-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 宣布-01 :ARG1 举行-01; 举行-01; 举行-01 :ARG1 仪式; 仪式; 仪式 :mod 守夜; 守夜; 举行-01 :place park; park; park :name name ... (12 more)
  you have, the gold does not: empty
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 宣布-01 :ARG0 党派; 党派; 党派 :mod 各大; 各大; 暂停-01 :ARG0 活动; 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :place country; 竞选 :mod 大选; 大选; identity-91 :aspect state; 暂停-01 :aspect state ... (1 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 party; party; party :mod None; None; 暂停-01 :aspect performance; 暂停-01 :ARG1 竞选; 竞选 :mod None; None; 竞选 :topic country
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG3 女王; 女王; 表达-01 :ARG1 同情-01; 同情-01; 同情-01 :ARG0 individual-person; 同情-01 :manner 深切; 深切; 深切 :degree intensifier; 同情-01 :aspect state; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人 ... (8 more)
  you have, the gold does not: individual-person :mod None; None; 表达-01 :ARG1 同情; 同情; 深切-01 :ARG1 同情; 深切-01; 深切-01 :degree intensifier; 同情 :mod None; None; 表达-01 :ARG2 person; person; person :refer-person 3rd; person :refer-number plural; 影响-01 :ARG1 person ... (3 more)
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
  the gold has, you do not: and :op1 献给-01; 献给-01; 献给-01 :ARG0 球会; 球会; 献给-01 :ARG1 奖杯; 献给-01 :ARG2 city; 献给-01 :temporal 后; 后; 后 :op1 夺冠-01; 夺冠-01 :place game; game; game :name name; name :op1 "欧霸杯"; 献给-01 :aspect performance ... (52 more)
  you have, the gold does not: and :op1 夺冠-01; and :op2 献-01; 献-01; 献-01 :aspect performance; 献-01 :ARG0 sports-organization; 献-01 :ARG1 奖杯; 献-01 :ARG2 city; and :op3 捐出-01; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; 捐出-01 :ARG1 s48x英镑; s48x英镑 ... (9 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 sports-organization; name :op3 "俱乐部队"; have-org-role-91 :ARG3 教练; 教练; 教练 :mod 总; 总; 听闻-01 :ARG1 事件 ... (89 more)
  you have, the gold does not: and :op1 震惊-01; identity-91 :ARG1 individual-person; identity-91 :ARG2 总教练; 总教练; 总教练 :place sports-organization; name :op3 "俱乐部"; name :op4 "队"; 听闻-01 :ARG1 爆炸案; and :op2 参与-01; 参与-01 :ARG0 妻儿; 妻儿 :possessor individual-person; 演唱会 :possessor individual-person; and :op3 得知-01; 得知-01 :aspect performance ... (30 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and; and :op1 取消-01; 取消-01; 取消-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "切尔西"; name :op2 "足球"; name :op3 "俱乐部"; 拿下-01 :ARG0 sports-organization; 拿下-01; 拿下-01 :ARG1 冠军; 冠军 ... (74 more)
  you have, the gold does not: empty
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍; 队伍 :mod 决赛; 决赛; 队伍 :mod 另; 另; 队伍 :quant 1; 活动 :manner 直播-01; 直播-01 :aspect process; 举办-01 :ARG1 活动; 举办-01; 举办-01 :place sports-facility ... (17 more)
  you have, the gold does not: 直播-01 :ARG1 活动; 直播-01 :aspect performance; 直播-01 :place 酋长; 酋长; 酋长 :op1? None; 取消-01 :cause 安全; 安全 :mod None; None; 取消-01 :temporal? None
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 场地; 场地 :mod 决赛; 决赛; event :place 场地; event; event :name name; name; name :op1 "2017"; name :op2 "年" ... (28 more)
  you have, the gold does not: and :op1 成为-01; 成为-01 :ARG1 场地; 场地 :name name; 成为-01 :ARG2 足球比赛; 足球比赛; 足球比赛 :ord None; None; None :value 1; and :op2 封闭-01; 封闭-01 :cause 事件; 事件 :mod None; None; 封闭-01 :polarity -; 封闭-01 :ARG2-of? None
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :ARG0 心; and :op2 觉得-01; 觉得-01; 觉得-01 :ARG1 抱歉-01; 觉得-01 :manner 打从心底; 打从心底; 觉得-01 :aspect state; and :op3 不知-01; 不知-01; 不知-01 :ARG1 说-01; 说-01 :ARG1 umr-unknown; umr-unknown; 说-01 :aspect process; 不知-01 :aspect state ... (17 more)
  you have, the gold does not: 碎-01 :ARG1 心; 心 :mod None; None; and :op2 抱歉-01; 抱歉-01 :ARG0 individual-person; 抱歉-01 :ARG1 心底; 心底; and :op3 说-01; 说-01 :aspect state; 说-01 :polarity -; 说-01 :ARG0 individual-person; 说-01 :ARG1 什么; 什么; 写道-01 :temporal 事发 ... (4 more)
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: and; and :op1 确定-01; 确定-01; 确定-01 :ARG1 公司; 公司; 公司 :mod 唱片; 唱片; 确定-01 :ARG2 取消-01; 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次; 场次 :part event ... (51 more)
  you have, the gold does not: empty
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 搭乘-01; 搭乘-01 :ARG0 individual-person; 拍到-01 :ARG2 individual-person; 拍到-01; 拍到-01 :ARG0 媒体; 媒体; 拍到-01 :aspect performance; 搭乘-01 :ARG1 飞机; 飞机; 飞机 :mod 私人; 私人; 搭乘-01 :temporal date-entity; date-entity ... (25 more)
  you have, the gold does not: and :op1 抵-02; 抵-02 :ARG1 佛州; 佛州; 佛州 :place? None; 抵-02 :temporal 翌日; 翌日 :dayperiod None; None; 抵-02 :mod None; None; and :op2 拍-02; 拍-02; 拍-02 :aspect performance; 拍-02 :ARG0 media; media ... (13 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and :op1 愿意-01; 费用 :mod 丧葬; 丧葬; 丧葬 :mod 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 粉丝 :mod 所有; 所有; 支付-01 :aspect process ... (20 more)
  you have, the gold does not: and :op1 发表-01; 发表-01 :ARG1 声明; 声明; 愿意-01 :ARG1 声明; 支付-01 :aspect performance; 支付-01 :ARG0 individual-person; 费用 :mod None; None; 费用 :ARG1-of? None; 费用 :mod None; None; 支付-01 :ARG2 粉丝; 遇难-01 :ARG1 粉丝; 遇难-01 :aspect performance ... (1 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 宣布-01 :ARG0 公司; 公司; 公司 :mod 唱片; 唱片; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; 举行-01 :ARG1 and; and; and :op1 演唱会; 演唱会 :place 国家; 国家; 国家 :mod continent ... (16 more)
  you have, the gold does not: 宣布-01 :ARG0 company; company; company :name name; name :op1 "唱片"; name :op2 "公司"; 宣布-01 :ARG1 and; and :op1 举行-01; 举行-01 :aspect performance; 举行-01 :ARG1 演唱会; 演唱会 :mod None; None; 举行-01 :place country; country; country :name name ... (10 more)
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01; 发生-01 :ARG0 事故; 事故; 发生-01 :aspect performance; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; identity-91; identity-91 :ARG2 city ... (16 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 重返-01 :ARG1 country; 重返-01 :purpose 举行-01; 举行-01 :ARG1 演唱会; 演唱会; 演唱会 :mod None; None; 演唱会 :name name; name :op1 "One"; name :op2 "Love"; name :op3 "Manchester"
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: 演唱会 :mod 公益; 公益; 举行-01 :place sports-facility; sports-facility; sports-facility :name name; 举行-01 :quote 宣布-01; and :op2 包括-01; 包括-01; 包括-01 :ARG0 艺人; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :quote 宣布-01 ... (25 more)
  you have, the gold does not: 演唱会 :mod None; None; 举行-01 :place stadium; stadium; stadium :name name; and :op2 演出-01; 艺人 :example? and; and :op3 band; band; band :name name; name :op1 "亚瑟"; name :op2 "小子"; and :op8 band; band ... (1 more)
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: 表达-01 :ARG0 and; and :op1 领导人; 领导人 :mod 国; 国; 国 :quant 多; 多; and :op2 政府; 政府; 政府 :mod 国; 表达-01 :ARG1 慰问-01; 慰问-01; 慰问-01 :aspect performance; and; name :op1 "亚塞拜然" ... (106 more)
  you have, the gold does not: 表达-01 :ARG0 country; name :op1 "多国"; 表达-01 :ARG1 慰问; 慰问; 慰问 :ARG0 领导人; 领导人 :mod None; None; 包括-01 :ARG0 表达-01
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 举行-01(s1)); (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (演唱会(s1) :same-entity 演唱会(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (爆炸-01(s2) :same-event 爆炸-01(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 事发-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)); (宣布-01(s5) :overlap 认定-02(s5)); (认定-02(s5) :before 攻击-01(s5)); (攻击-01(s5) :overlap 自杀-01(s5)); (author :full-affirmative 自杀-01(s5)) ... (789 more)
  you have, the gold does not: (date-entity(s1) :contained 举行-01(s1)); (date-entity(s1) :contained 爆炸-01(s2)); (举行-01(s1) :overlap 爆炸-01(s2)); (演唱会(s1) :same-event 演唱会(s2)); (爆炸-01(s2) :after 爆炸-01(s3)); (author :full-affirmative 爆炸-01(s3)); (爆炸-01(s3) :after 宣布-01(s5)); (宣布-01(s5) :after 声称-01(s7)); (爆炸-01(s2) :same-event 爆炸-01(s7)); (声称-01(s7) :after 包括-01(s8)); (包括-01(s8) :after and(s9)); (and(s9) :after 受伤-01(s10)); (author :full-affirmative 受伤-01(s10)); (受伤-01(s10) :after 认定-02(s11)); (author :full-affirmative 者(s11)); (认定-02(s11) :after and(s12)); (author :full-affirmative 礼拜-01(s12)); (author :full-affirmative 指-01(s12)); (and(s12) :after but-91(s13)); (author :partial-affirmative 知道-01(s13)); (author :partial-affirmative 见过-01(s13)); (but-91(s13) :after and(s14)); (individual-person(s11) :same-entity individual-person(s14)); (and(s14) :after and(s15)); (author :full-affirmative 支持-01(s15)); (and(s15) :after and(s16)); (author :full-affirmative 就读-01(s16)); (author :full-affirmative 学习-01(s16)) ... (47 more)

### Differences between run 2 and the gold

Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: 爆炸-01 :temporal date-entity
  you have, the gold does not: 临近-01 :temporal date-entity
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 临近-01 :ARG0 show; show; show :name name; name :op1 "“"; name :op2 "危险"; name :op3 "女人"; name :op4 "”"; name :op5 "巡回"; name :op6 "演唱会"; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person; 爆炸-01 :temporal date-entity
  you have, the gold does not: 临近-01 :ARG0 演唱会; 演唱会; 演唱会 :possessor individual-person; 演唱会 :mod 巡回; 巡回; 演唱会 :topic event; event; event :name name; name :op1 "危险"; name :op2 "女人"; 临近-01 :temporal date-entity
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 事发-01 :ARG0 implicit-argument; implicit-argument; 聚集-01 :ARG1 大堂; 聚集-01 :aspect state; 购买-01 :aspect activity
  you have, the gold does not: 观众 :mod 现场; 聚集-01 :aspect performance; 聚集-01 :place 大堂; 购买-01 :aspect performance; 购买-01 :ARG0 人士
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 恐怖; 攻击-01 :manner 自杀-01; 自杀-01; 自杀-01 :aspect performance; 攻击-01 :aspect performance
  you have, the gold does not: 宣布-01 :ARG2 袭击-01; 袭击-01; 袭击-01 :aspect state; 袭击-01 :mod None; None; 攻击-01 :aspect state; 攻击-01 :mod None; None
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: 袭击-01 :mod 恐怖; 恐怖; and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91; have-degree-91 :ARG2 惨重-01; have-degree-91 :ARG3 最 ... (12 more)
  you have, the gold does not: thing :refer-person 3rd; 袭击-01 :aspect state; 袭击-01 :mod None; None; 惨重-01 :ARG1 袭击-01; 惨重-01 :aspect state; 惨重-01 :ARG1 死伤; 死伤; 死伤 :possessor country; 惨重-01 :mod None; None; 袭击-01 :range 以来; 袭击-01 :aspect state; 袭击-01 :mod None ... (7 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 身亡-01 :reason 爆炸-01; and :op2 受伤-01; 受伤-01; 受伤-01 :ARG0 人; 包括-01 :ARG0 人; 包括-01 :aspect state; 受伤-01 :aspect performance
  you have, the gold does not: 身亡-01 :cause 爆炸-01; 爆炸-01 :aspect performance; 爆炸-01 :quote 声称-01; 身亡-01 :quote 声称-01; and :op2 伤-01; 伤-01; 伤-01 :aspect performance; 伤-01 :mod None; None; 伤-01 :ARG1 人; 包括-01 :ARG1 人; 伤-01 :quote 声称-01
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 救护车 :unit 辆; 辆; 赶往-01 :ARG0 s9x4; s9x4; 护送-01 :ARG0 救护车; 护送-01 :ARG2 到-01; 到-01; 到-01 :ARG0 人; 到-01 :ARG1 医院; 医院 :place 当地; 当地; 到-01 :aspect performance; 救治-01 :ARG0 救护车; 轻伤-01 :ARG0 者 ... (11 more)
  you have, the gold does not: 救护车 :unit None; None; 赶往-01 :ARG0 救护车; 护送-01 :ARG0 organization; 护送-01 :goal 医院; 医院 :mod None; None; 救治-01 :aspect performance; 伤-01 :ARG1 者; 伤-01 :mod None; None; and :op4 exist-91; exist-91; exist-91 :aspect state ... (9 more)
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01 :place 事件
  you have, the gold does not: identity-91 :aspect state; 受伤-01 :place 中; 中; 中 :op1 事件
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; 移民 :mod 裔; 裔; 裔 :mod world-region; world-region; world-region :name name; name :op1 "中东"; identity-91 :mod 籍; 籍; 籍 :mod country; name; 部门 :mod 情报; 情报; 引起-01 :mod 已 ... (1 more)
  you have, the gold does not: and; and :op1 认定-02; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 22; temporal-quantity :unit None; None; 移民 :mod None; None; 移民 :place country; and :op2 引起-01; 部门 :mod None; None
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 出生-01 :place 家庭; 家庭 :mod 穆斯林; 穆斯林; 家庭 :mod country; 家庭 :unit 个; 个; 家庭 :place 南部; 住-01 :aspect activity; and :op4 and; and :op1 去-01; 去-01; 去-01 :ARG0 and; and; 弟兄 :possessor individual-person ... (20 more)
  you have, the gold does not: 出生-01 :place 南部; 出生-01 :source 家庭; 家庭 :unit None; None; 家庭 :mod None; None; 家庭 :place country; 住-01 :aspect state; and :op4 礼拜-01; 礼拜-01; 礼拜-01 :aspect habitual; 礼拜-01 :ARG0 and; 弟兄 :possessor person; 礼拜-01 :place religious-organization ... (16 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; 礼拜-00 :ARG0 者; 礼拜-00; 礼拜-00 :place 寺; 寺; 礼拜-00 :aspect habitual; 说法 :mod 这; 这; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person; 见-01 :mod 都; 都
  you have, the gold does not: but-91 :ARG1 and; 礼拜-01 :ARG0 者; 礼拜-01; 礼拜-01 :aspect habitual; 礼拜-01 :place worship-place; worship-place; 说法 :mod None; None; 知道-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown; 见-01 :mod None; None; person ... (2 more)
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: consecutive; consecutive :op1 加入-01; consecutive :op2 变成-01; 变成-01 :ARG0 individual-person; 变成-01 :ARG2 分子; 分子 :mod 激进; 激进; 激进 :aspect state; 变成-01 :temporal 来; 来; 来 :op1 近年
  you have, the gold does not: and; and :op1 加入-01; and :op2 变成-01; 变成-01 :ARG1 individual-person; 变成-01 :end-state 分子; 激进-01 :ARG1 分子; 激进-01; 激进-01 :aspect state; 变成-01 :temporal 近年
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00; 布告-00 :ARG0 清真寺; 清真寺; 布告-00 :temporal date-entity; 布告-00 :mod 曾; 曾; 布告-00 :aspect performance; 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; 尊严 :mod 生命; 生命 ... (21 more)
  you have, the gold does not: and :op1 布告-01; 布告-01; 布告-01 :aspect performance; 布告-01 :ARG0 worship-place; worship-place; 布告-01 :ARG1 支持-01; 支持-01 :aspect performance; 支持-01 :ARG1 and; and; and :op1 反-01; 反-01 :aspect performance; 尊严 :mod None; None; 布告-01 :temporal date-entity ... (14 more)
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: 管理 :mod 工商; 工商; 学习-01 :temporal date-entity; 开除-01 :ARG0 school; 开除-01 :temporal 后; 后
  you have, the gold does not: 就读-01 :aspect performance; 学习-01 :aspect performance; 管理 :mod None; None; 开除-01 :aspect performance; 开除-01 :temporal None; None; None :op1 就读-01
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  the gold has, you do not: 回到-01 :temporal 后; 后; 后 :op1 下台-01; 下台-01 :ARG0 individual-person
  you have, the gold does not: 回到-01 :temporal None; None; None :op1 下台-01; 下台-01 :ARG1 individual-person
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 成为-01 :ARG0 住处; 成为-01 :ARG1 重点; 调查-01 :topic 重点; 调查-01 :aspect activity; and :op2 consecutive; consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 警察 :mod 武装; 武装; 破-02 :ARG1 门; 破-02 :instrument 炸药; 炸药 :mod 遥控-01 ... (3 more)
  you have, the gold does not: 成为-01 :ARG1 住处; 成为-01 :ARG2 重点; 重点 :topic 调查-01; 调查-01 :aspect performance; and :op2 利用-01; 利用-01; 利用-01 :aspect performance; 利用-01 :ARG0 警察; 警察 :mod None; None; 利用-01 :ARG1 炸药; 炸药 :mod None; None; 利用-01 :purpose 破门-01 ... (5 more)
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: and :op1 被捕-01; 被捕-01; 被捕-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; identity-91 :aspect state; 被捕-01 :place 南部; 被捕-01 :aspect performance; 关联-01 :ARG1 袭击案; 袭击案
  you have, the gold does not: and :op1 逮捕-01; 逮捕-01; 逮捕-01 :aspect performance; 逮捕-01 :ARG1 individual-person; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 23; temporal-quantity :unit None; None; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 哥哥; 逮捕-01 :place 南部; 关联-01 :ARG0 and; and ... (6 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: 展开-01 :ARG1 行动-01; 行动-01; 行动-01 :ARG0 警方; 行动-01 :aspect activity; 地点 :mod 另外; 另外; 地点 :unit 个; 个; 地点 :place 南部; 展开-01 :mod 还; 还; 住址 :unit 个; 个; 人士 :unit 名 ... (3 more)
  you have, the gold does not: 展开-01 :mod None; None; 展开-01 :ARG1 行动; 行动; 地点 :unit None; None; 地点 :mod None; None; 南部 :part 地点; 住址 :unit None; 人士 :unit None; None; 人士 :mod None; None ... (6 more)
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 报-01; 报-01 :ARG0 人员; 人员 :unit 位; 位; 工作-01 :aspect habitual; 社区 :mod 穆斯林; 穆斯林; 报-01 :ARG1 称-02; 称-02; 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG0 人员; 人 :refer-number plural; 警告-01 :mod 曾 ... (15 more)
  you have, the gold does not: 报道-01; 报道-01 :aspect performance; 报道-01 :ARG0 人员; 人员 :unit None; None; 工作-01 :aspect state; 社区 :mod None; None; 报道-01 :ARG1 and; and; and :op1 警告-01; 警告-01 :mod None; None; 警告-01 :quote 报道-01 ... (18 more)
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 机关 :mod 情报; 情报; 试图-01 :ARG1 确定-01; 确定-01; 确定-01 :ARG0 机关; 确定-01 :ARG1 umr-choice; 行事-01 :mod 单独; 单独; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :part 成员; 确定-01 :aspect process ... (10 more)
  you have, the gold does not: 机关 :mod None; None; 试图-01 :ARG1 确定-02; 确定-02; 确定-02 :aspect performance; 确定-02 :ARG0 机关; 确定-02 :ARG1 umr-choice; 行事-01 :mod None; None; umr-choice :op2 identity-91; identity-91 :ARG1 者; identity-91 :ARG2 成员; 成员 :possessor 网络; 试图-01 :temporal None ... (9 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: 回来-01 :ARG1 country; and :op2 联系-02; 联系-02; 联系-02 :ARG1 country; country; country :name name; 联系-02 :aspect state; 证实-01 :ARG1 联系-02; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; 联系-02 :quote 告诉-01; 告诉-01 :ARG2 电视台; 电视台; 电视台 :place country ... (2 more)
  you have, the gold does not: 告诉-01 :ARG2 company; company; company :name name; name :op2 "电视台"; 回来-01 :ARG0 individual-person; 回来-01 :source country; and :op2 有-03; 有-03; 有-03 :aspect state; 有-03 :ARG0 individual-person; 有-03 :ARG1 联系-01; 联系-01; 联系-01 :aspect state; 联系-01 :ARG1 organization ... (6 more)
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and :op1 策划-01; 策划-01 :ARG0 弟弟; 接触-01 :frequency 频繁; 频繁; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 案 :place sports-facility; 计划-01 :aspect performance; 怀疑-01 :aspect state
  you have, the gold does not: and :op1 怀疑-01; 怀疑-01 :aspect performance; 怀疑-01 :ARG0 弟弟; have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; 怀疑-01 :ARG1 策划-01; 接触-01 :frequency None; None; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸-01; 爆炸-01 :place sports-facility
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: name :op1 "《"; name :op2 "纽约时报"; name :op3 "》"; 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :ARG0 装置; 爆炸-01 :aspect process; 装置 :mod 简易; 简易; 显示-01 :ARG1 藏-01; 炸弹 :part 炸药; 藏-01 :aspect state; 藏-01 :ARG1 容器; 藏-01 :place or ... (11 more)
  you have, the gold does not: name :op1 "纽约时报"; 图片 :topic 残片; 装置 :part 残片; 装置 :mod None; None; 装置 :purpose 爆炸-01; 爆炸-01 :aspect state; 显示-01 :ARG1 and; and; and :op1 藏-01; 炸药 :possessor 炸弹; 容器 :mod None; None; and :op2 藏-01 ... (10 more)
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 者 :quant 大多数; 大多数; have-location-91 :ARG1 周围; have-location-91 :temporal 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument
  you have, the gold does not: have-place-91; have-place-91 :aspect state; have-place-91 :ARG1 者; 者 :quant None; None; have-place-91 :ARG2 周围; have-place-91 :temporal 事发-01
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: and :op1 掀翻-00; 掀翻-00; 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 爆炸; 掀翻-00 :ARG1 身躯; 身躯 :part 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; 掀翻-00 :aspect performance; and :op2 穿透-00; 穿透-00 ... (26 more)
  you have, the gold does not: and :op1 掀翻-01; 掀翻-01; 掀翻-01 :aspect performance; 掀翻-01 :force 冲击力; 冲击力 :possessor 爆炸-01; 掀翻-01 :ARG1 身躯; 身躯 :possessor person; person; person :refer-person 3rd; person :refer-number singular; and :op2 穿透-01; 穿透-01; 穿透-01 :aspect performance; 穿透-01 :ARG0 身躯 ... (23 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 装置 :mod 小型; 小型; 疑似-01 :ARG0 装置; 疑似-01; 疑似-01 :ARG1 引爆器; 引爆器 :mod 手动; 手动; 疑似-01 :aspect state
  you have, the gold does not: 发现-01 :mod None; None; 装置 :mod None; None; identity-91 :ARG1 装置; identity-91; identity-91 :aspect state; identity-91 :mod None; None; identity-91 :ARG2 引爆器; 引爆器 :mod None; None
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: 大臣 :mod 内政; 内政; 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 媒体 :mod 新闻; 新闻; 泄露-01 :ARG1 and; and; and :op1 名字; and :op2 信息; 信息 :mod 绝密 ... (57 more)
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "内政"; 愤怒-01 :cause 泄露-01; 泄露-01 :ARG1 信息; 信息 :mod None; None; 信息 :topic 名字; 泄露-01 :place 媒体; 媒体 :mod None; None; 内 :op1 None; None ... (14 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 要求-02 :ARG1 方; 方; 方 :mod country; name :op1 "美"; 要求-02 :ARG2 继续-01; 继续-01; 继续-01 :ARG0 方; 继续-01 :ARG1 泄露-01; 泄露-01 :ARG0 方; 泄露-01 :aspect process; 继续-01 :polarity -; 继续-01 :aspect activity
  you have, the gold does not: 要求-02 :ARG1 country; name :op1 "美国"; 要求-02 :ARG2 泄露-01; 泄露-01 :aspect performance; 泄露-01 :polarity -; 泄露-01 :mod None; None
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 行为 :mod 背叛-01; 官员 :mod 我行我素; 我行我素; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构; 机构 :mod 情报; 情报; 背叛-01 :quote s32i2; s32i2; 行为 :mod 这种; 这种; 不利-01 :ARG1 成功-01; 成功-01 ... (25 more)
  you have, the gold does not: 行为 :mod None; None; 行为 :quant 1; 行为 :unit None; None; 行为 :topic 背叛-01; 官员 :mod None; None; 官员 :possessor 机构; 机构 :mod None; None; 不利-01 :mod None; None; 不利-01 :ARG1 行动 ... (27 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 称-02 :ARG1 and; and :op1 表示-01; and :op1 政府; 政府; 政府 :place country; 警察 :place country; country; country :name name; 照片 :topic 爆炸案; 爆炸案; 爆炸案 :place city; city ... (66 more)
  you have, the gold does not: None; None :snt1 报道-01; 报道-01 :ARG1 表示-01; and :op1 government-organization; name :op2 "政府"; 照片 :topic 现场; 现场 :topic 爆炸-01; 爆炸-01; 爆炸-01 :aspect performance; 展示-01 :mod None; None; None :snt2 表示-01; 主任 :mod None; None ... (29 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 可疑-01 :ARG0 物品; 物品 :place park; consecutive :op2 出动-01; 控制-01 :ARG0 小组; 爆炸-01 :aspect process; 控制-01 :aspect activity
  you have, the gold does not: and; and :op1 发现-01; 可疑-01 :ARG1 物品; 发现-01 :place park; date-entity :dayperiod 傍晚; 傍晚; and :op2 出动-01; 小组 :topic 控制-01; 控制-01 :aspect performance; 爆炸-01 :aspect performance
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 确认-02; 确认-02 :ARG1 物品; 确认-02 :ARG2 衣物; 遗留-01 :ARG2 现场; 确认-02 :temporal 后来; 确认-02 :aspect performance
  you have, the gold does not: 据-02; 据-02 :aspect state; 据-02 :ARG1 确认-01; 确认-01; 确认-01 :aspect performance; 确认-01 :ARG1 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 物品; identity-91 :ARG2 衣物; 遗留-01 :place 现场; 据-02 :temporal 后来
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 公司 :mod 出租车; 出租车; 交通 :mod 免费; 免费; 住宿 :mod 免费; 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会; 滞留-01 :aspect state
  you have, the gold does not: 公司 :mod None; None; 交通 :mod None; None; 住宿 :mod None; 滞留-01 :ARG1 民众; 滞留-01 :aspect performance; 滞留-01 :place 演唱会
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 走散-00; 走散-00 :ARG0 and; 父母 :quant 许多; 许多; 孩子 :quant 许多; 走散-00 :place 演唱会; 走散-00 :temporal 后; 走散-00 :aspect performance
  you have, the gold does not: 走散-01; 走散-01 :aspect performance; 走散-01 :ARG0 and; 父母 :quant None; None; 走散-01 :place 中; 中; 中 :op1 演唱会; 走散-01 :temporal 后
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: 酒店 :place 附近; 附近; 酒店 :unit 家; 家; 走失-00 :ARG0 儿童; 走失-00; 走失-00 :aspect state; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 庇护-01 :aspect performance; 父母 :refer-number plural; 带到-01 :ARG2 酒店; 带到-01 :purpose 认领-00; 认领-00 ... (3 more)
  you have, the gold does not: 酒店 :unit None; None; 酒店 :mod None; None; 走失-01 :ARG1 儿童; 走失-01; 走失-01 :aspect performance; 庇护-01 :aspect state; 带到-01 :goal 酒店; 酒店; 带到-01 :purpose 认领-01; 认领-01; 认领-01 :aspect performance; 认领-01 :ARG0 父母 ... (1 more)
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name; 地处-01 :ARG0 station; 地处-01; 地处-01 :ARG1 下方; 下方 ... (14 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :aspect performance; 暂停-01 :ARG1 服务; 服务; 服务 :possessor station; name :op2 "维多利亚站"; station :quant None; None; station :place 下; 下; 下 :op1 竞技场; and :op2 疏散-01; and :op3 关闭-01 ... (8 more)
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 袭击-01 :mod 恐怖; 恐怖; 袭击-01 :mod 骇人听闻; 骇人听闻; 袭击-01 :aspect performance; 称-01 :aspect state; consecutive :op2 主持-01; 主持-01 :ARG1 委员会; 委员会; 委员会 :topic 情况; 情况; 情况 :manner 紧急 ... (5 more)
  you have, the gold does not: and; and :op1 称-01; 称-01 :aspect performance; 袭击-01 :aspect state; 袭击-01 :mod None; None; 骇人听闻-01 :ARG1 袭击-01; 骇人听闻-01; 骇人听闻-01 :aspect state; and :op2 主持-01; 主持-01 :ARG1 government-organization; government-organization; government-organization :name name; name ... (8 more)
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 行为 :mod 邪恶; 邪恶; 称-01 :aspect state; consecutive :op2 致敬-01; 致敬-01 :ARG1 and; 居民 :mod 当地; 当地; 企业 :mod 当地; 帮助-01 :ARG0 and
  you have, the gold does not: and :op1 称-01; 称-01 :aspect performance; 邪恶-01 :ARG1 行为; 邪恶-01; 邪恶-01 :aspect state; and :op2 致敬-01; 致敬-01 :ARG2 and; and; 居民 :mod None; None; 帮助-01 :ARG0 居民
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 仪式 :mod 守夜; 守夜; 举行-01 :temporal 第二天; 第二天 :temporal 晚上
  you have, the gold does not: 举行-01 :mod None; None; 举行-01 :ARG0 person; 仪式 :mod None; None; 举行-01 :temporal date-entity; date-entity; date-entity :day 第二天; date-entity :dayperiod 晚上
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 党派 :mod 各大; 各大; 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state
  you have, the gold does not: 党派 :quant None; None; 暂停-01 :aspect performance; 暂停-01 :ARG1 活动; 活动 :mod None; None; 活动 :topic 大选; 大选 :temporal date-entity; 大选 :place country
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; 表达-01 :ARG1 同情-01; 同情-01; 同情-01 :ARG0 individual-person; 同情-01 :manner 深切; 深切; 深切 :degree intensifier; 同情-01 :aspect state; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人; 人 :refer-number plural; 影响-01 :ARG1 人; 事件 :mod 可怕 ... (4 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; 表达-01 :ARG2 人们; 人们; 影响-01 :ARG1 人们; 事件 :mod None; None; 可怕-01 :ARG1 事件; 可怕-01; 可怕-01 :aspect state; 表达-01 :ARG1 同情; 同情; 同情 :possessor individual-person; 深切-01 :ARG1 同情; 深切-01 ... (3 more)
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 作家 :mod 专栏; 专栏; 专栏 :topic 政治; 政治; 发表-01 :ARG1 推特; 事发-01 :ARG0 implicit-argument; implicit-argument; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01 :aspect process; 解决-01 :quote 发表-01; 方案 :mod 最终 ... (41 more)
  you have, the gold does not: 作家 :mod None; None; 作家 :mod None; None; 发表-01 :ARG1 cultural-artifact; cultural-artifact; cultural-artifact :name name; name :op1 "推特"; 称-02 :ARG1 需要-02; 需要-02; 需要-02 :aspect state; 需要-02 :ARG0 作家; 需要-02 :ARG2 寻找-01; 寻找-01 :aspect performance ... (29 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: and; and :op1 举办-01; 举办-01; 举办-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "欧洲"; name :op2 "足球"; name :op3 "协会"; 举办-01 :ARG1 仪式; 仪式; 仪式 :manner 默哀-01; 默哀-01 ... (124 more)
  you have, the gold does not: empty
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 举办-01 :ARG0 sports-organization; 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01; 顺利-01 :ARG0 sports-organization; 顺利-01 :aspect state; 声明-01 :temporal 之前; 之前 ... (39 more)
  you have, the gold does not: 声明-01 :mod None; None; have-condition-91 :aspect state; 举办-01 :mod None; None; 仪式 :mod None; None; 仪式 :mod None; None; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :mod None; None; 声明-01 :temporal None; None ... (17 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: 献给-01 :ARG0 球会; 球会; 夺冠-01 :place game; game; game :name name; 捐出-01 :ARG0 and; and; and :op1 sports-organization; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球"; name :op5 "俱乐部"; and :op2 sports-organization ... (36 more)
  you have, the gold does not: 献给-01 :ARG0 sports-organization; 夺冠-01 :place event; event; event :name name; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; 捐出-01 :mod None; None; monetary-quantity :unit None; None; 捐出-01 :purpose 基金; 基金 :mod None ... (16 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; 震惊-01; 震惊-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "佩普"; name :op2 "·"; name :op3 "瓜迪奥拉" ... (131 more)
  you have, the gold does not: empty
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and :op1 取消-01; 冠军 :mod 总; 总; 拿下-01 :place game; game; game :name name; name :op2 "超级"; name :op3 "联赛"; 拿下-01 :temporal 甫; 甫; include-91 :ARG1 sports-organization; include-91; include-91 :ARG2 球队; 球队 ... (48 more)
  you have, the gold does not: and :op1 拿下-01; 冠军 :mod None; None; 冠军 :topic 联赛; 联赛; 联赛 :mod None; None; 联赛 :place country; country; country :name name; 拿下-01 :temporal None; None; None :op1 开赛-01; 开赛-01 :aspect performance ... (22 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: identity-91 :ARG1 sports-organization; identity-91 :ARG2 队伍; 队伍; 队伍 :mod 决赛; 决赛; 队伍 :mod 另; 另; 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; identity-91; 原订-01 :ARG1 举办-01; 原订-01 ... (4 more)
  you have, the gold does not: 取消-01 :mod None; None; sports-organization :mod None; None; sports-organization :quant None; None; 活动 :mod None; None; 活动 :mod None; None; 举办-01 :aspect performance; identity-91 :aspect state; 因素 :mod None; None
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01; 成为-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; name; name :op1 "千禧"; name :op2 "球场"; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 场地; 场地; 场地 :mod 决赛; 决赛; event :place 场地 ... (40 more)
  you have, the gold does not: empty
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :ARG0 心; 碎-01 :aspect state; and :op2 觉得-01; 觉得-01; 觉得-01 :ARG1 抱歉-01; 觉得-01 :manner 打从心底; 打从心底; 觉得-01 :aspect state; and :op3 不知-01; 不知-01; 不知-01 :ARG1 说-01; 说-01 :ARG1 umr-unknown; umr-unknown; 说-01 :quote 写道-01 ... (17 more)
  you have, the gold does not: 写道-01 :medium cultural-artifact; 写道-01 :temporal None; None; None :quant None; None; None :unit None; None; None :mod None; None; None :op1 事发-01; 碎-01 :aspect performance; 碎-01 :mod None; None; 碎-01 :ARG1 心 ... (17 more)
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: and; and :op1 确定-01; 确定-01; 确定-01 :ARG1 公司; 公司; 公司 :mod 唱片; 唱片; 确定-01 :ARG2 取消-01; 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次; 场次 :part event ... (51 more)
  you have, the gold does not: empty
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: 拍到-01 :ARG2 individual-person; 拍到-01; 拍到-01 :ARG0 媒体; 拍到-01 :aspect performance; 飞机 :mod 私人; 私人; date-entity :timezone 下午; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state; 抵-02 :aspect performance; and :op3 have-mod-91; have-mod-91 ... (11 more)
  you have, the gold does not: 飞机 :mod None; None; date-entity :dayperiod 下午; 搭乘-01 :goal state; and :op2 拍-01; 拍-01; 拍-01 :aspect performance; 拍-01 :ARG0 媒体; 拍-01 :ARG1 individual-person; 拍-01 :ARG2 憔悴-01; 憔悴-01; 憔悴-01 :aspect state; 憔悴-01 :ARG1 神情; and :op3 浮肿-01 ... (4 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG1 支付-01; 支付-01 :ARG1 费用; 费用; 费用 :mod 丧葬; 丧葬; 丧葬 :mod 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01 ... (22 more)
  you have, the gold does not: 发表-01 :ARG1 声明; 声明; 声明 :topic 愿意-01; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :aspect performance; 支付-01 :ARG0 individual-person; 支付-01 :ARG1 丧葬费用; 丧葬费用; 丧葬费用 :possessor 粉丝; 粉丝 :mod None; None; 遇难-01 :ARG1 粉丝; 遇难-01 :aspect performance ... (11 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 公司 :mod 唱片; 唱片; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; and; 国家 :mod continent; continent; continent :name name; name; name :op1 "欧洲"; 演唱会 :mod 部分; 部分 ... (13 more)
  you have, the gold does not: 宣布-01 :mod None; None; 公司 :mod None; None; 宣布-01 :ARG1 举行-01; 举行-01 :aspect performance; 举行-01 :mod None; None; 演唱会 :quant None; None; 国家 :mod None; None; and :op2 巡回; 巡回 ... (5 more)
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01; 发生-01 :ARG0 事故; 事故; 发生-01 :aspect performance; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; identity-91; identity-91 :ARG2 city ... (12 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 重返-01 :mod None; None; 重返-01 :goal city; city :place country; 重返-01 :ARG1 举行-01; 举行-01 :ARG1 show; show; show :name name; name :op1 "One"; name :op2 "Love"; name :op3 "Manchester"; show :mod None; None
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: 演唱会 :mod 公益; 公益; name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :quote 宣布-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :quote 宣布-01; and :op8 social-group; social-group; social-group :name name; 包括-01 :quote 宣布-01 ... (7 more)
  you have, the gold does not: 演唱会 :mod None; None; name :op2 "特拉福德板"; name :op3 "球场"; 演出-01 :mod None; None; and :op8 individual-person; individual-person; individual-person :name name; 超过-01 :mod None; None; 超过-01 :ARG1 资金; 超过-01 :ARG2 monetary-quantity; monetary-quantity :quant 250 ... (2 more)
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: and :op1 表达-01; 领导人 :mod 国; 国; 国 :quant 多; 多; 政府 :mod 国; and :op2 包括-01; and :op11 country; and :op12 country; and :op13 country; and :op14 country; and :op15 country; and :op16 country; and :op17 country ... (8 more)
  you have, the gold does not: 领导人 :quant None; None; 慰问-01 :ARG0 and; 表达-01 :topic 包括-01; 包括-01 :ARG0 and; and :op1 and; and :op2 and; and; and :op1 country; and :op2 country; and :op3 country; and :op4 country; and :op5 country; and :op6 country ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 举行-01(s1)); (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (演唱会(s1) :same-entity 演唱会(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)); (宣布-01(s5) :overlap 认定-02(s5)); (认定-02(s5) :before 攻击-01(s5)); (攻击-01(s5) :overlap 自杀-01(s5)); (author :full-affirmative 自杀-01(s5)); (author :full-affirmative 攻击-01(s5)); (事发-01(s4) :same-event 事件(s5)); (事发-01(s4) :same-event 攻击-01(s5)); (document-creation-time :after identity-91(s6)) ... (743 more)
  you have, the gold does not: (date-entity(s1) :contained 举行-01(s1)); (爆炸-01(s2) :overlap 死亡-01(s2)); (爆炸-01(s2) :overlap 伤-01(s2)); (爆炸-01(s3) :overlap 临近-01(s3)); (author :full-affirmative 爆炸-01(s3)); (临近-01(s2) :same-event 临近-01(s3)); (爆炸-01(s2) :after 宣布-01(s5)); (author :full-affirmative thing(s6)); (袭击-01(s5) :same-event 袭击-01(s6)); (宣布-01(s5) :after 声称-01(s7)); (声称-01(s7) :overlap 身亡-01(s7)); (声称-01(s7) :overlap 伤-01(s7)); (author :full-affirmative 爆炸-01(s7)); (author :full-affirmative 伤-01(s7)); (爆炸-01(s3) :same-event 爆炸-01(s7)); (and(s9) :overlap 派遣-01(s9)); (派遣-01(s9) :overlap 护送-01(s9)); (派遣-01(s9) :overlap 救治-01(s9)); (受伤-01(s10) :overlap 受伤-01(s10)); (声称-01(s7) :after 认定-02(s11)); (长大-01(s12) :after 住-01(s12)); (author :full-affirmative 礼拜-01(s12)); (person(s12) :same-entity individual-person(s12)); (but-91(s13) :overlap 表示-01(s13)); (author :full-negative 知道-01(s13)); (author :full-negative 见-01(s13)); (individual-person(s12) :same-entity person(s13)); (person(s13) :same-entity person(s13)) ... (83 more)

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
