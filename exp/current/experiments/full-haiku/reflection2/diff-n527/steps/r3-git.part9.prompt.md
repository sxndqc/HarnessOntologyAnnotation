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
- A recap of a TV season, competition, episode plot or production history (天桥 骄子 第十一季, 本次 挑战, an episode's plot, filming and reviews) is past, even when it uses 会 / 可 / 须: link each main event as (document-creation-time :before e), not :overlap. In such a recap, 会 and 可 are NOT nodes: write no :mod (会) and no :mod (可). The 会 events (获得, 得到, 穿, 采用, 协助, 选出) take :aspect performance, never process or activity. 可 V shows up only as (author :neutral-affirmative V). 须-01 stays (state), with its embedded events as performance. Give each sentence's main event its own document-creation-time parent, then chain that sentence's other events to it. Do not chain main events across sentences instead (run 2 of doc 16 chained s5 → s6 → … → s59). Write temporal and modal triples for EVERY sentence down to the last one: run 1 of doc 16 stopped after sentence 18.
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

## Edits so far (most recent last)

- applied modify: This sub-point told the annotator to chain across sentences, against the gold and the later rule
- applied modify: Both t0005 runs chained the sentences of a biography
- applied add: Both t0005 runs added :ARG1 to about 15 org roles and misbuilt the list of titles
- applied add: The runs filled in person or 于海 where the gold had implicit-argument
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

The practice material is given to you in 11 parts; this is part 9. The current notes already hold what you wrote from the earlier parts.

## Practice document 16 (zh-t0004)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播放 。
2	在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有 很重 的 戏份 。
3	这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， 众人 成功 阻止 戴 立克 的 阴谋 。
4	这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。
5	上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。
6	然而 ， 中央公园 出现 大量 失踪人口 。
7	在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。
8	为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。
9	他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。
10	格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ， 故 极力 提倡 将 人类 与 戴 立克 二 合为 一 。
11	为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。
12	博士 不 同意 ， 利用 协助 众人 逃走 。
13	回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。
14	不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。
15	格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮 的 惯性 。
16	博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。
17	此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的 接收器 ， 以待 耀斑 最 活跃 之 时 ， 即 十多分钟 后 ， 这些 人类 能会 变成 戴 立克 人 。
18	这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。
19	原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了 手脚 ， 使得 人类 会 直接 变成 戴 立克 。
20	同时 ， 他们 还 制伏 格拉斯 。
21	另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。
22	博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。
23	此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。
24	不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。
25	博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。
26	戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。
27	戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。
28	原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。
29	戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。
30	在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。
31	这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。
32	而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。
33	这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对手 正是 戴 立克 。
34	另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次 相遇 之 事 。
35	《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。
36	同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与 过 凡 有关 的 剧集 能够 吸引 观众 的 目光 。
37	为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 萧条 为 时代背景 。
38	这集 的 初稿 与 最终 的 剧本 有 不少 出入 。
39	比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风格 与 剧情 不 相符 ， 故雷娜 最终 将 背景 改为 胡佛 村 。
40	此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。
41	这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。
42	尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。
43	其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。
44	虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。
45	比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是 错 的 。
46	此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。
47	这集 的 拍摄 过程 遇到 一些 障碍 。
48	首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自由 神像 之下 。
49	然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。
50	为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。
51	还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。
52	《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排行榜 名列 第 7 。
53	在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。
54	《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化学 反应 、 猪 奴隶 的 化妆 以及 戴 立克 的 人性 化 ， 但 同时 直言 这集 有 「 太 多 不合理 的 地方 」 ， 令 这集 打 大 折扣 。
55	娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， 他 对 戴 立克 为何 把 人们 变成 猪 奴隶 表示 不解 ， 并 认为 1930 年代 的 纽约 种族歧视 严重 ， 故 身为 黑人 的 罗所门 不太可能 成为 胡佛 村 的 领袖 。
56	《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。
57	在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员 是 一件 有趣 的 事 ， 又 赞许 。
58	尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 深度 不足 。
59	总括 而言 ， 他 不 太 满意 这集 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91 :ARG1 (s1e / show :name (s1n / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :ARG2 (s1tv / 电视剧 :mod (s1sf / 科幻) :place (s1uk / country :name (s1ukn / name :op1 "英国"))))
    :op2 (s1i2 / identity-91 :ARG1 s1e
        :ARG2 (s1ep / 集 :ord (s1o / ordinal-entity :value 5)
            :part-of (s1sr / 系列 :quant 3
                :part-of (s1sh / show :name (s1shn / name :op1 "异世" :op2 "奇人")))))
    :op3 (s1p / 播放-01 :aspect performance
        :ARG0 (s1b / company :name (s1bn / name :op1 "BBC" :op2 "One"))
        :ARG1 s1e
        :temporal (s1d / date-entity :year 2007 :month 4 :day 28)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2h / have-91 :ARG1 (s2g / individual-person :name (s2gn / name :op1 "格拉斯")
            :ARG1-of (s2i / identity-91 :ARG2 (s2p / 人 :mod (s2e / ethnic-group :name (s2en / name :op1 "戴" :op2 "立克")))))
        :ARG2 (s2w / 戏份 :mod (s2hv / 重-01 :ARG1 s2w :degree intensifier :aspect state))
        :mod (s2ye / 也) :aspect state)
    :op2 (s2f / 饰演-01 :aspect state :ARG0 (s2dv / individual-person :name (s2dvn / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
        :ARG1 (s2bs / 博士))
    :op3 (s2fm / 扮演-01 :aspect state :ARG0 (s2fa / individual-person :name (s2fan / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
        :ARG1 (s2mj / individual-person :name (s2mjn / name :op1 "马莎" :op2 "·" :op3 "琼斯"))))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3j / 继承-01 :aspect performance :ARG0 (s3ep / 集 :mod (s3z / 这))
        :ARG1 (s3sh / show :name (s3shn / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿")))
    :op2 (s3l / 讲述-01 :aspect performance :ARG0 s3ep
        :ARG1 (s3t / 试图-01 :aspect performance :ARG0 (s3dl / ethnic-group :name (s3dln / name :op1 "戴" :op2 "立克"))
            :ARG1 (s3g / 改造-01 :aspect performance :ARG0 s3dl
                :ARG1 (s3r / 人类 :mod (s3all / 所有))
                :ARG2 (s3tl / 同类 :possessor s3dl)
                :instrument (s3esb / building :name (s3esn / name :op1 "帝国大厦")))))
    :op3 (s3c / 阻止-01 :aspect performance :ARG0 (s3zh / 众人)
        :ARG1 (s3p / 阴谋 :possessor s3dl)
        :mod (s3cg / 成功)
        :manner (s3he / 合作-01 :aspect state
            :ARG0 (s3and / and :op1 (s3bs / 博士) :op2 (s3js / individual-person :name (s3jn / name :op1 "琼斯"))))))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4a / 吸引-02 :aspect performance :ARG0 (s4e / 集 :mod (s4z / 这))
        :ARG1 (s4p / 人 :quant 6970000)
        :ARG2 (s4w / 收看-01 :aspect performance :ARG0 s4p)
        :temporal (s4t / 最终)
        :mod (s4g / 共))
    :op2 (s4m / 为主-01 :aspect state :ARG0 (s4ev / 评价-01 :aspect state :ARG1 s4e)
        :ARG1 (s4q / 不过不失-01 :aspect state)))

# ::snt 5
# sentence level graph:
(s5t / 提到-01 :aspect performance
    :ARG0 (s5ep / 集 :mod (s5sh / 上))
    :ARG1 (s5g / 到-01 :aspect performance
        :ARG0 (s5and / and :op1 (s5bs / 博士) :op2 (s5js / individual-person :name (s5jn / name :op1 "琼斯")))
        :ARG1 (s5ny / city :name (s5nyn / name :op1 "纽约市"))
        :temporal (s5d / date-entity :year 1930)
        :purpose (s5k / 见证-01 :aspect performance :ARG0 s5and
            :ARG1 (s5l / 落成-01 :aspect performance :ARG1 (s5esb / building :name (s5esn / name :op1 "帝国大厦"))))))

# ::snt 6
# sentence level graph:
(s6e / 出现-01 :aspect performance
    :ARG0 (s6pk / park :name (s6pkn / name :op1 "中央公园"))
    :ARG1 (s6m / 失踪-01 :aspect state :ARG1 (s6p / 人口 :quant (大量))))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发现-01 :aspect performance :temporal (s7q / 查明-01 :aspect performance :ARG0 (s7bs0 / 博士) :ARG1 (s7x / thing :refer-number singular :refer-person 3rd))
        :ARG0 (s7bs / 博士)
        :ARG1 (s7dl / ethnic-group :name (s7dln / name :op1 "戴" :op2 "立克")
            :location-of (s7x2 / 余下-01 :aspect state :ARG1 (s7p / 人 :quant 4 :part-of (s7tt / 人 :refer-person 3rd :refer-number plural))
                :temporal (s7bg / 背水一战-01 :aspect performance :ARG1 (s7bw / 后 :op1 s7bg)))))
    :op2 (s7e / 逃亡-01 :aspect performance :ARG0 (s7tt2 / person :refer-person 3rd :refer-number plural) :ARG1 (s7sh / 时代 :mod (s7zh / 这))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 掳走-01 :aspect performance :ARG0 (s8dl / ethnic-group :name (s8dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s8r / 人类)
        :purpose (s8z / 壮大-01 :aspect performance :ARG0 (s8tt / person :refer-person 3rd :refer-number plural) :ARG1 (s8sl / 势力 :possessor s8tt)))
    :op2 (s8c / 合成-01 :aspect performance :ARG0 s8dl :ARG1 (s8rr / 人 :ARG1-of (s8sm / 具-01 :ARG1 (s8zh / 智慧)))
        :ARG2 (s8dl2 / 人 :mod (s8dln2 / ethnic-group :name (s8dln3 / name :op1 "戴" :op2 "立克")))))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9c / 改造-01 :aspect performance :ARG0 (s9tt / person :refer-person 3rd :refer-number plural)
        :ARG1 (s9h / 人类 :ord (ordinal-entity :value 1) :mod (s9ch / 首名) :ARG1-of (s9ge / identity-91 :ARG2 (individual-person :name (s9gn / name :op1 "格拉斯") :ARG1-of (s9gd / identity-91 :ARG2 (商人 :mod (富)))))) 
        :ARG2 (s9dl / 人 :mod (s9dln / ethnic-group :name (s9dn / name :op1 "戴" :op2 "立克")))
        :temporal (s9y / 已)
        :mod (s9yy / 成功-01 :aspect performance)
        :mod (s9z / 已))
    :op2 (s9t / 推举-01 :aspect performance :ARG0 (s9tt2 / person :refer-person 3rd :refer-number plural)
        :ARG1 (s9gl / individual-person :name (s9gn2 / name :op1 "格拉斯"))
        :ARG2 (s9sl / 首领 :mod (s9ch2 / 首领-marker)))) 

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10s / 称-01 :aspect performance :ARG0 (s10g / individual-person :name (s10gn / name :op1 "格拉斯"))
        :ARG1 (s10gg / individual-person :name (s10gn2 / name :op1 "格拉斯"))
        :ARG2 (s10z / 上 :op1 (s10t / 当-01 :ARG1 (s10dl / 人 :mod (s10dln / ethnic-group :name (s10dn / name :op1 "戴" :op2 "立克"))))))
    :op2 (s10f / 感觉-01 :aspect state :ARG0 (s10tt / person :refer-person 3rd :refer-number singular)
        :ARG1 (s10e / 体验-01 :aspect performance :ARG0 s10tt :ARG1 (s10gan / 感情 :mod (s10qs / 前所未有))))
    :op3 (s10r / 认为-01 :aspect state :ARG0 s10tt
        :ARG1 (s10y / 拥有-01 :aspect state :ARG0 (s10dl2 / ethnic-group :name (s10dln2 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s10gan2 / 感情))
        :consecutive? (s10x / 进步-01 :aspect performance :ARG0 s10dl2))
    :op4 (s10p / 提倡-01 :aspect performance :ARG0 s10tt
        :ARG1 (s10ht / 合为-01 :aspect performance :ARG0 (s10rl / 人类) :ARG1 (s10dl3 / ethnic-group :name (s10dln3 / name :op1 "戴" :op2 "立克")) :quant (s10er / 二))))

# ::snt 11
# sentence level graph:
(s11a / 合成-01 :aspect performance
    :ARG0 (s11tt / person :refer-person 3rd :refer-number singular)
    :ARG1 (s11js / individual-person :name (s11jn / name :op1 "琼斯") :ARG1-of (s11e / 等-01))
    :purpose (s11dl / 人 :mod (s11dln / ethnic-group :name (s11dn / name :op1 "戴" :op2 "立克")))
    :reason (s11h / thing :refer-number singular :refer-person 3rd))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12t / 同意-01 :aspect performance :polarity - :ARG0 (s12bs / 博士))
    :op2 (s12u / 协助-01 :aspect performance :ARG0 s12bs
        :ARG1 (s12zh / 逃走-01 :aspect performance :ARG0 (s12zz / 众人))))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / 回到-01 :aspect performance :ARG1 (s13vl / village :name (s13vn / name :op1 "胡佛村")))
    :op2 (s13t / 告诉-01 :aspect performance :ARG0 (s13bs / 博士) :ARG1 (s13e / 发动-01 :aspect performance :ARG0 (s13dl / ethnic-group :name (s13dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s13x / 袭击-01 :aspect performance :ARG1 (s13yi / 一场 :quant 1 :unit (场))) ) :ARG2 (s13sl / individual-person :name (s13sln / name :op1 "所罗门")))
    :op3 (s13cg / 认为-01 :aspect state :ARG0 (s13sl2 / individual-person :name (s13sln2 / name :op1 "所罗门"))
        :ARG1 (s13hh / 化解-01 :aspect neutral :mod (s13ky / 可) :ARG0 (s13tg / 谈判) :ARG1 (s13zj / 危机 :mod (s13zh / 这场))))
    :contrast (s13b / but-91 :ARG1 s13t :ARG2 s13cg))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14k / 杀害-01 :aspect performance :ARG0 (s14dl / ethnic-group :name (s14dln / name :op1 "戴" :op2 "立克")) :ARG1 (s14tt / person :refer-person 3rd :refer-number singular) :mod (s14yy / 也) :polarity - )
    :op2 (s14c / 带到-01 :aspect performance :ARG0 (s14cc / 一众 :op1 s14dl) :ARG1 (s14bs / 博士) :ARG2 (s14esb / building :name (s14esn / name :op1 "帝国大厦")) :temporal (s14k2 / 指令-01 :ARG0 (s14gl / individual-person :name (s14gln / name :op1 "格拉斯"))) )
    :op3 (s14c2 / have-cause-91 :ARG1 s14k :ARG2 (s14d / 不料 ) ))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15y / 游说-01 :aspect performance :ARG0 (s15gl / individual-person :name (s15gln / name :op1 "格拉斯")) :ARG1 (s15bs / 博士) :ARG2 (s15xh / 计划 :mod (s15hc / 合成-01 :aspect performance :ARG1 (s15dl / 人类 ))))
    :op2 (s15y2 / 退而求其次-01 :aspect performance :ARG0 s15gl)
    :op3 (s15zh / 指-01 :aspect performance :ARG0 s15gl :ARG1 (s15sx / 重过-01 :aspect performance :ARG0 (s15bsx / 博士) :ARG1 (s15sn / 新生 :mod (s15xx / 新 ) :place (s15xl / 星球 :mod (s15xl2 / 新) :mod (s15xx2 / 一个)))))
    :op4 (s15gg / 改掉-01 :aspect performance :ARG0 (s15dl2 / ethnic-group :name (s15dln2 / name :op1 "戴" :op2 "立克")) :ARG1 (s15i / 惯性 :mod (s15rq / 入侵) :op (s15rq2 / 杀戮 ) )))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16t / 同意-01 :aspect performance :ARG0 (s16bs / 博士))
    :op2 (s16x / 协助-01 :aspect performance :ARG0 s16bs :ARG1 (s16ig / 注入-01 :aspect performance :ARG0 s16bs :ARG1 (s16dna / DNA :poss? (s16dl / ethnic-group :name (s16dln / name :op1 "戴" :op2 "立克"))) :ARG2 (s16ry / 人 :mod (s16dn / 地球 :mod (s16eh / planet :name (s16ehn / name :op1 "地球")))) :mod (s16si / 已) :mod (s16si2 / 死-01)))
    :op3 (s16ms / 成为-01 :aspect performance :ARG1 (s16dl2 / 人 :mod (s16dln2 / ethnic-group :name (s16dn2 / name :op1 "戴" :op2 "立克")))))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17x / 解释-01 :aspect performance :ARG0 (s17gl / individual-person :name (s17gln / name :op1 "格拉斯"))
        :ARG1 (s17ne / 需要-02 :aspect state :ARG0 (s17ge / 基因工程) :ARG2 (s17en / 能源 :quant (大量)))  )
    :op2 (s17e / 建立-01 :aspect performance :ARG0 (s17tt / person :refer-person 3rd :refer-number plural) :ARG1 (s17esb / building :name (s17esn / name :op1 "帝国大厦")) :place (s17ny / city :name (s17nyn / name :op1 "纽约市")) :mod (s17ye / 以 ))
    :op3 (s17i / 安装-01 :aspect performance :ARG0 s17tt :ARG1 (s17rc / 接收器 :mod (s17te / 特别) :quant 1) :place (s17tt2 / 天台)  :purpose (s17wl / 等待-01 :aspect performance :ARG0 s17tt :ARG1 (s17yb / 耀斑 :ARG1-of (s17hh / 活跃-01 :degree intensifier :ARG1 s17yb))))
    :op4 (s17n / 变成-01 :aspect neutral-affirmative :ARG1 (s17rs / 人类 :refer-number plural) :ARG2 (s17dl / 人 :mod (s17dln / ethnic-group :name (s17dn / name :op1 "戴" :op2 "立克"))) :temporal (s17sf / 十多分钟 后)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18g / 完成-01 :aspect performance :ARG0 (s18gc / 基因工程 ) :mod (s18sh / 已) :temporal (s18zz / 这时))
    :op2 (s18w / 等待-01 :aspect activity :ARG0 (s18tt / person :refer-person 3rd :refer-number plural) :ARG1 (s18fb / 耀斑 :poss? ) )
    :op3 (s18fi / 发现-01 :aspect performance :ARG0 (s18gl / individual-person :name (s18gln / name :op1 "格拉斯")) :ARG1 (s18gn / 基因 :ARG1-of (s18yc / 异常-01 :aspect state :ARG1 s18gn))  :temporal (s18ww / 忽然)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19c / 产生-02 :aspect performance :ARG0 (s19ob / 其余 :op1 (s19dl / ethnic-group :name (s19dln / name :op1 "戴" :op2 "立克"))) :ARG1 (s19sus / 怀疑-01 :aspect state :ARG0 s19ob :ARG1 (s19gl / individual-person :name (s19gln / name :op1 "格拉斯"))) :temporal (s19yy / 已对))
    :op2 (s19h / 认为-01 :aspect state :ARG0 s19ob :ARG1 (s19ks / 偏软 :ARG1-of (s19tt / identity-91 :ARG2 (s19a2 / 态度 :possessor (s19gl2 / individual-person :name (s19gln2 / name :op1 "格拉斯"))))) )
    :op3 (s19gf / 格格不入-01 :aspect state :ARG1 (s19zx / 作风 :possessor s19dl :temporal (s19gx / 过去)))
    :op4 (s19sh / 动-01 :aspect performance :ARG0 s19ob :ARG1 (s19sh2 / 手脚) :place (s19gc / 工程 :mod (s19zh / 中))
        :result (s19u / 使得-01 :aspect performance :ARG1 (s19rs / 人类 :refer-number plural) :ARG2 (s19z / 变成-01 :aspect performance :ARG1 s19rs :ARG2 (s19dl2 / ethnic-group :name (s19dln2 / name :op1 "戴" :op2 "立克"))) :mod (s19hu / 会))))

# ::snt 20
# sentence level graph:
(s20a / 制伏-01 :aspect performance
    :ARG0 (s20ob / 其余 :op1 (s20dl / ethnic-group :name (s20dln / name :op1 "戴" :op2 "立克")))
    :ARG1 (s20gl / individual-person :name (s20gln / name :op1 "格拉斯"))
    :temporal (s20tg / 同时))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 明白-01 :aspect performance :ARG0 (s21js / individual-person :name (s21jn / name :op1 "琼斯"))
        :ARG1 (s21zs / 指示 :ARG0 (s21bs / 博士) :ARG1 (s21hh / 此前 ) :place (s21hu / village :name (s21hun / name :op1 "胡佛村"))) :temporal (s21ze / 终于))
    :op2 (s21w / 走-01 :aspect performance :ARG0 (s21js2 / individual-person :name (s21jn2 / name :op1 "琼斯")) :ARG1 (s21ta / 天台 :part-of (s21esb / building :name (s21esn / name :op1 "帝国大厦"))) :accompany (s21tl / individual-person :name (s21tln / name :op1 "塔罗" :op2 "拉")) ))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22z / 赶到-01 :aspect performance :ARG0 (s22bs / 博士) :ARG1 (s22tt / 天台) :mod (s22z2 / 这时 ))
    :op2 (s22t / 拆-01 :aspect performance :ARG0 s22bs :ARG1 (s22jq / 接收器 :mod (s22na / 那)) :purpose (s22c / 成功-01 :polarity - :aspect performance :ARG0 s22bs :mod (s22ff / 未能)))
    :op3 (s22x / 击-01 :aspect performance :ARG0 (s22sd / 闪电) :ARG1 s22bs :result (s22hh2 / 昏倒-01 :aspect performance :ARG1 s22bs) :mod (s22f / 反而)))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23p / 派出-01 :aspect performance :ARG0 (s23dl / ethnic-group :name (s23dln / name :op1 "戴" :op2 "立克")) :ARG1 (s23zh / 猪 :mod (s23na / 奴隶 ) ) :purpose (s23k / 杀掉-01 :aspect performance :ARG0 s23zh :ARG1 (s23bs / 博士)))
    :op2 (s23sv / 救-01 :aspect performance :ARG0 (s23js / individual-person :name (s23jn / name :op1 "琼斯")) :ARG1 (s23bs2 / 博士) :temporal (s23mm / 此时)) )
(s23h / 幸免于难-01 :aspect performance :ARG1 s23bs))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24w / 醒来-01 :aspect performance :ARG0 (s24bs / 博士) :temporal (s24bj / 不久 后))
    :op2 (s24yi / 意识-01 :aspect performance :ARG0 s24bs :ARG1 (s24gg / 改造-01 :aspect performance :ARG1 (s24rr / 人 :refer-number plural :ARG1-of (s24ca / identity-91 :ARG2 (s24dl / ethnic-group :name (s24dln / name :op1 "戴" :op2 "立克"))))) ) )

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25x / 深信-01 :aspect state :ARG0 (s25bs / 博士) :ARG1 (s25gg / 改造-01 :aspect performance :ARG0 (s25dl / ethnic-group :name (s25dln / name :op1 "戴" :op2 "立克")) :ARG1 (s25rr / 人类 :mod (s25dd / 更多))))
    :op2 (s25yl / 诱使-01 :aspect performance :ARG0 s25bs :ARG1 s25dl :ARG2 (s25tl / 剧院 :place-of (s25tla / 工作-01 :aspect state :ARG0 (s25ta / individual-person :name (s25tn / name :op1 "塔罗" :op2 "拉")))) ))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26f / 发现-01 :aspect performance :ARG0 (s26dl / ethnic-group :name (s26dln / name :op1 "戴" :op2 "立克")) :ARG1 (s26bs / 博士 :poss-of? ) :mod (s26yh / 踪影 ))
    :op2 (s26k / 杀死-01 :aspect performance :ARG0 s26dl :ARG1 (s26bs2 / 博士) :mod (s26sh / 试图 ))
    :op3 (s26j / 救-01 :aspect performance :ARG0 (s26gl / individual-person :name (s26gln / name :op1 "格拉斯")) :ARG1 s26bs2 :manner (s26sz / 舍身取命-01 :aspect performance :ARG0 s26gl)))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27j / 攻击-01 :aspect performance :ARG0 (s27dl / ethnic-group :name (s27dln / name :op1 "戴" :op2 "立克")) :ARG1 (s27bs / 博士) :temporal (s27sm / 此令 ) :ARG1-of (s27ag / 见-01 :aspect performance :ARG0 s27dl))
    :op2 (s27z / 服从-01 :aspect performance :polarity - :ARG0 (s27rr / 人 :mod (s27dl2 / ethnic-group :name (s27dln2 / name :op1 "戴" :op2 "立克")) :ARG1-of (s27g / 改造-01 :aspect performance)) :ARG1 (s27zl / 指令 ) :mod (s27bd / 不但))
    :op3 (s27kz / 开火-01 :aspect performance :ARG0 s27rr :ARG1 s27dl :manner (s27fx / 反向 )))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28jc / 加入-01 :aspect performance :ARG0 (s28bs / 博士) :ARG1 (s28jy / 基因 :poss-of (s28sj / 时间领主 )) :temporal (s28gg / 协助-01 :aspect performance :ARG0 s28bs :ARG1 (s28gc / 进入-01 :aspect performance :ARG0 (s28gl / individual-person :name (s28gln / name :op1 "格拉斯")) :ARG1 (s28jg / 基因工程))) :mod (s28qq / 悄悄地 ))
    :op2 (s28y / 有-01 :aspect state :ARG0 (s28dl / ethnic-group :name (s28dln / name :op1 "戴" :op2 "立克")) :ARG1 (s28fk / 反抗 :ARG1-of (s28yi / identity-91 :ARG2 (s28zs / 意识)))))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29k / 敌-01 :aspect performance :ARG0 (s29dl / ethnic-group :name (s29dln / name :op1 "戴" :op2 "立克")) :ARG1 (s29hy / 火力 :mod (s29qj / 强劲)) :polarity -)
    :op2 (s29x / 袭击-01 :aspect performance :ARG0 (s29ww / 火力 ) :result (s29cq / 覆没-01 :aspect performance :ARG1 (s29xx / 全军 )))
    :op3 (s29dc / 决定-01 :aspect performance :ARG0 (s29yh / 一台 :quant 1 :unit (台)) :ARG1 (s29lt / 逃到-01 :aspect performance :ARG0 s29yh :ARG1 (s29sk / 时空 :mod (s29bd / 别 一个)))))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30dd / 道别-01 :aspect performance :ARG0 (s30bs / 博士) :ARG1 (s30pl / individual-person :name (s30pln / name :op1 "培" :op2 "罗拉")))
    :op2 (s30ht / 回到-01 :aspect performance :ARG0 (s30bs2 / 博士) :ARG1 (s30sh / building :name (s30shn / name :op1 "自由" :op2 "神像")) :temporal (s30ch / 道别 外 ) :and-js (s30jj / individual-person :name (s30jjn / name :op1 "钟斯")))
    :op3 (s30ch2 / 乘坐-01 :aspect performance :ARG0 s30bs2 :ARG1 (s30tardis / ship :name (s30tn / name :op1 "TARDIS")))
    :op4 (s30lk / 离开-01 :aspect performance :ARG0 s30bs2))

# ::snt 31
# sentence level graph:
(s31a / 有-01 :aspect state
    :ARG0 (s31tt / thing :refer-number singular :refer-person 3rd :mod (s31zs / 这集))
    :ARG1 (s31jh / 计划-01 :aspect state :ARG0 (s31dl / ethnic-group :name (s31dln / name :op1 "戴" :op2 "立克")) :mod (s31f / 首次) :polarity -))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32dl / 目睹-01 :aspect performance :ARG0 (s32bs / 女子 :mod (s32sh / 神秘)) :ARG1 (s32ke / 成为-01 :aspect performance :ARG1 (s32dl2 / ethnic-group :name (s32dln / name :op1 "戴" :op2 "立克")) :ARG0 (s32kl / individual-person :name (s32kln / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德"))) :mod (s32ye / 亲眼) :temporal (s32zz / 系列 :quant 8))  )

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33bs / 剧集 :mod (s33zz / 这集) :polarity - :mod-of (s33kk / 首部 ))
    :op2 (s33tt / 到-01 :aspect performance :ARG0 (s33pp / 追捕 ) :ARG1 (s33bs2 / place :name (s33bsn / name :op1 "这儿")) :temporal (s33yy / 早 在 1966 年 ))
    :op3 (s33dd / 对手-01 :aspect state :ARG0 (s33xx / 戴立克 ) ))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34t / 闲聊-01 :aspect performance :ARG0 (s34lk / individual-person :name (s34lkn / name :op1 "塔罗" :op2 "拉")) :ARG1 (s34ww / 认识-01 :aspect performance :ARG0 (s34js / individual-person :name (s34jn / name :op1 "琼斯")) :ARG1 (s34bs / 博士)))
    :op2 (s34z / 指-01 :aspect performance :ARG0 s34js :ARG1 (s34hy / 相识-01 :aspect performance :ARG1 s34bs :place (s34yy / 医院)) :ARG2 (s34wd / 初次 相遇 ))
    :op3 (s34zz / 相遇-01 :aspect performance :ARG1 (s34ep / 二人 :quant 2)))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35x / 编写-01 :aspect performance :ARG0 (s35fm / individual-person :name (s35fmn / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特")) :ARG1 (s35jb / 剧本 :topic (s35ep / show :name (s35epn / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")) ) :temporal (s35yy / 原本 ) )
    :op2 (s35ew / 出任-01 :aspect performance :ARG0 (s35fm2 / individual-person :name (s35fmn2 / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特")) :ARG1 (s35bj / 编剧 :topic (s35ww / show :name (s35wn / name :op1 "眨眼")))) )
    :op3 (s35zb / 交由-01 :aspect performance :ARG1 (s35jb2 / 剧本 :mod (s35zh / 这集)) :ARG2 (s35fz / 负责-01 :aspect performance :ARG0 (s35rr / person :refer-person 3rd :refer-number plural))))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 设在-01 :aspect performance :ARG1 (s36bg / 背景 :mod (s36zz / 这集)) :ARG2 (s36yy / 1930年 ) :mod (s36xs / 特意 ))
    :op2 (s36dv / 认为-01 :aspect state :ARG0 (s36dv2 / individual-person :name (s36dvn / name :op1 "戴维斯")) :ARG1 (s36hh / 侧重-01 :aspect state :ARG0 (s36gg / 系列 :quant 2 :mod (s36ll / 过去 )) :ARG2 (s36xx / 当代 与 未来 ) :degree intensifier))
    :op3 (s36ee / 认为-01 :aspect state :ARG0 s36dv2 :ARG1 (s36pp / 制作-01 :aspect performance :ARG0 (s36tt / person :refer-person 3rd :refer-number singular) :ARG1 (s36rd / 剧集 :topic (s36ff / 过 凡 ))) :ARG2 (s36uu / 能够-01 :aspect state :ARG0 s36pp)))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37bb / 观看-01 :aspect performance :ARG0 (s37rr / individual-person :name (s37rn / name :op1 "雷娜")) :ARG1 (s37mm / 电影 :mod (s37zz / 怪兽 ) :mod (s37aa / 旧时 )))
    :op2 (s37ii / 包括-01 :aspect state :ARG0 s37mm :ARG1 (s37kk / 科学怪人 :ARG1-of (s37ll / 上映-01 :aspect performance :temporal (s37ww / 1931 年 ))))
    :op3 (s37pp / 把 这 集 设在 — 时代背景 ))

# ::snt 38
# sentence level graph:
(s38a / 有-01 :aspect state
    :ARG0 (s38ep / 集 :mod (s38zz / 这))
    :ARG1 (s38cc / 初稿 :ord (ordinal-entity :value 1))
    :mod (s38xx / 不少 ))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39bb / 打算-01 :aspect performance :ARG0 (s39rr / individual-person :name (s39rn / name :op1 "雷娜")) :ARG1 (s39xx / 设在-01 :aspect performance :ARG1 (s39bg / 背景) :ARG2 (s39jj / bar :name (s39jn / name :op1 "酒吧"))))
    :op2 (s39cc / 认为-01 :aspect state :ARG0 (s39dd / individual-person :name (s39dn / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯")) :ARG1 (s39ee / 不相符-01 :aspect state :ARG1 (s39ff / 风格 :mod (s39gg / 爵士乐 :topic? ))))
    :op3 (s39hh / 改为-01 :aspect performance :ARG0 s39rr :ARG1 (s39ii / 背景) :end-state (s39jj2 / village :name (s39jn2 / name :op1 "胡佛村"))))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 发现-01 :aspect performance :ARG0 (s40tl / individual-person :name (s40tln / name :op1 "塔罗" :op2 "拉")) :ARG1 (s40cg / 笼子 :mod (s40yy / 一个)) :place (s40esb / building :name (s40esn / name :op1 "帝国大厦")) :cause (s40sf / 实验-01 :aspect performance :result? ))
    :op2 (s40d / 删除-01 :aspect performance :ARG1 (s40qq / 情节 :mod (s40rr / 此外 )) :mod (s40zz / 也)))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41f / 取景-01 :aspect performance :ARG1 (s41ny / city :name (s41nyn / name :op1 "纽约")) :mod (s41dd / 大部份 ) :mod (s41zz / 都))
    :op2 (s41c / 包括-01 :aspect state :ARG0 s41dd :ARG1 (s41ap / and :op1 (s41cp / park :name (s41cpn / name :op1 "中央公园")) :op2 (s41esb / building :name (s41esn / name :op1 "帝国大厦")) :op3 (s41lb / work-of-art :name (s41lbn / name :op1 "自由" :op2 "神像")))))

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42d / 完成-01 :aspect performance :ARG0 (s42dr / individual-person :name (s42drn / name :op1 "占士" :op2 "·" :op3 "史唐")) :ARG1 (s42wj / 外景 拍摄 ) :temporal (s42ss / 3天 ) )
    :op2 (s42z / 尽管-01 :aspect state :ARG1 (s42ph / 拍摄-01 :aspect performance :ARG1 (s42pp / 地点 :quant (众多)))) )

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43f / 取景-01 :aspect performance :ARG1 (s43uk / country :name (s43ukn / name :op1 "英国")))
    :op2 (s43b / 充当-01 :aspect performance :ARG0 (s43pk / park :name (s43pkn / name :op1 "布特" :op2 "公园")) :ARG1 (s43vl / village :name (s43vln / name :op1 "胡佛村")))
    :op3 (s43c / 拍摄-01 :aspect performance :ARG1 (s43th / building :name (s43thn / name :op1 "剧院")) :place (s43ds / city :name (s43dsn / name :op1 "朗" :op2 "达喀尔" :op3 "嫩" :op4 "塔夫")))
    :op4 (s43cc / 位于-01 :aspect state :ARG1 (s43bk / 布特 公园 ) :place (s43cf / city :name (s43cfn / name :op1 "卡迪夫")))  )

# ::snt 44
# sentence level graph:
(s44a / and
    :op1 (s44b / 拍摄-01 :aspect performance :ARG1 (s44tz / 这集) :place (s44us / country :name (s44usn / name :op1 "美国")) :mod (s44z / 实景))
    :op2 (s44c / 考虑-01 :aspect state :ARG1 (s44q / 需要-01 :aspect state :ARG0 (s44ja / 剧情)))
    :op3 (s44d / 修改-01 :aspect performance :ARG1 (s44ds / 距离 :part-of (s44lm / 地标 :quant (一些)))))

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45f / 看到-01 :aspect performance :ARG0 (s45pp / 胡佛村 ) :ARG1 (s45esb / building :name (s45esn / name :op1 "帝国大厦")) :mod (s45ke / 可 ) :manner (s45cl / 清楚 ))
    :op2 (s45g / 错-01 :aspect state :ARG1 (s45dj / 设定 :mod (s45zh / 这)) :cause? (s45ds / 距离-01 :ARG1 (s45cp / park :name (s45cpn / name :op1 "中央公园")) :ARG2 (s45esb2 / building :name (s45esn2 / name :op1 "帝国大厦")) :ARG3 (s45dm / distance-quantity :quant 2 :unit (公里)))) )

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 有限-01 :aspect state :ARG1 (s46d / 距离 :part-of (s46sg / 自由神像 :mod (s46zz / 剧中)) ) :degree intensifier)
    :op2 (s46c / 是-01 :aspect state :ARG1 (s46dis / 距离 :part-of (s46hh / 两者 )) :ARG2 (s46dm / distance-quantity :quant 8 :unit (公里))))

# ::snt 47
# sentence level graph:
(s47a / 遇到-01 :aspect performance
    :ARG0 (s47ep / 拍摄过程 :mod (s47zz / 这集))
    :ARG1 (s47ob / 障碍 :quant (一些)))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 问题 :topic (s48ce / 经费) :ARG1-of (identity-91 :ARG2 (s48c / 首先-01 :aspect state)))
    :op2 (s48d / 打算-01 :aspect performance :ARG0 (s48rr / individual-person :name (s48rn / name :op1 "雷娜")) :ARG1 (s48ef / 停泊-01 :aspect performance :ARG1 (s48ts / TARDIS :name (s48tn / name :op1 "TARDIS")) :place (s48bb / building :name (s48bbn / name :op1 "百老汇" :op2 "剧院") ) ) )
    :op3 (s48cc / 考虑-01 :aspect state :ARG1 (s48zz / 资金 :mod (s48xx / 有限))) :contrast (s48xy / but-91 :ARG1 s48d :ARG2 s48cc) :mod (s48yy / 只能 ))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / 问题 :topic (s49c / 道具) :mod (s49qq / 然后))
    :op2 (s49d / 发现-01 :aspect performance :ARG0 (s49dl / 剧组 ) :polarity - :ARG1 (s49ef / 准备-01 :aspect performance :polarity - :ARG1 (s49gg / 手套 :mod (s49tt / 特制) :ARG1-of (s49nn / identity-91 :ARG2 (s49gl / individual-person :name (s49gln / name :op1 "格拉斯"))))) :temporal (s49ww / 拍摄 前一刻 )))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 解决-01 :aspect performance :ARG0 (s50dl / 剧组) :ARG1 (s50ww / 问题 :mod (s50zz / 这)))
    :op2 (s50c / 要求-02 :aspect performance :ARG0 s50dl :ARG1 (s50yy / 戴-01 :aspect performance :ARG0 (s50rr / 演员) :ARG1 (s50pp / 手套 :mod (s50ff / 皮制) :mod (s50gg / 烧焊 专用 )))) )

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51b / 难题 :topic (s51c / 拍摄-01 :aspect performance :ARG1 (s51dd / 一幕 :mod (s51ee / 其中) :place (s51ff / park :name (s51fn / name :op1 "中央公园")))))
    :op2 (s51g / 延迟-01 :aspect performance :ARG1 (s51hh / 拍摄 ) :cause (s51ii / 光线 :mod (s51jj / 不足 )) :mod (s51kk / 被迫)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52b / 首播-01 :aspect performance :ARG1 (s52c / show :name (s52cn / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")) :ARG0 (s52ch / company :name (s52chn / name :op1 "BBC" :op2 "One")) :temporal (s52d / date-entity :year 2007 :month 4 :day 28))
    :op2 (s52e / 吸引-02 :aspect performance :ARG0 (s52f / 集 :mod (s52zz / 这)) :ARG1 (s52g / 人 :quant 6970000) :ARG2 (s52h / 收看-01 :aspect performance :ARG0 s52g) :mod (s52ii / 共))
    :op3 (s52j / 名列-01 :aspect state :ARG1 (s52k / 排行榜 :ord (ordinal-entity :value 7) :mod (s52l / 收视)) :place (s52m / 星期 :mod (s52zz2 / 该)) ))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53b / 得分-01 :aspect state :ARG1 (s53c / 集 :mod (s53zz / 这)) :ARG2 (s53d / score-on-scale-91 :ARG1 85 :ARG3 100 ) :place (s53e / 欣赏 指数 ))
    :op2 (s53f / 满意-01 :aspect state :ARG0 (s53g / 影评人) :ARG1 (s53h / 集 :mod (s53zz2 / 这)) :degree intensifier :mod (s53ii / 大致 )))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 给-01 :aspect performance :ARG0 (s54c / individual-person :name (s54cn / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科") :ARG0-of (have-org-role-91 :ARG1 (s54d / company :name (s54dn / name :op1 "IGN")))) :ARG1 (s54e / 集 :mod (s54zz / 这)) :ARG2 (s54f / score-on-scale-91 :ARG1 6.7 :ARG3 10))
    :op2 (s54g / 欣赏-01 :aspect state :ARG0 s54c :ARG1 (s54h / 化学 反应 :ARG1-of (s54i / identity-91 :ARG2 (s54j / 田纳特 和 阿吉曼 )) :mod (s54k / 的)))
    :op3 (s54l / 直言-01 :aspect performance :ARG0 s54c :ARG1 (s54m / 有-01 :aspect state :ARG0 s54e :ARG1 (s54n / 地方 :mod (s54o / 太多 不合理 ))))
    :op4 (s54p / 打折-01 :aspect performance :ARG1 s54e :mod (s54q / 大) :manner (s54r / 不过不失))  )

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55b / 给-01 :aspect performance :ARG0 (s55c / individual-person :name (s55cn / name :op1 "阿拉斯代尔") :ARG0-of (have-org-role-91 :ARG1 (s55d / newspaper :name (s55dn / name :op1 "影音" :op2 "俱乐部")))) :ARG1 (s55e / 集 :mod (s55zz / 这)) :ARG2 (s55f / score-on-scale-91 :ARG1 (s55g / b)))
    :op2 (s55h / 赞扬-01 :aspect performance :ARG0 s55c :ARG1 (s55i / 作用 :ARG1-of (s55j / 起到-01 :aspect performance :ARG0 (s55k / individual-person :name (s55kn / name :op1 "琼斯")))))
    :op3 (s55l / 表示-01 :aspect performance :ARG0 (s55m / person :refer-person 3rd :refer-number singular) :ARG1 (s55n / 不解-01 :aspect state :ARG0 (s55o / person :refer-person 3rd :refer-number singular) :ARG1 (s55p / 变成-01 :aspect performance :ARG0 (s55q / 人们) :ARG2 (s55r / 猪 :mod (s55s / 奴隶)))))
    :op4 (s55t / 认为-01 :aspect state :ARG0 s55c :ARG1 (s55u / 严重-01 :aspect state :ARG1 (s55v / 种族歧视 :topic (s55w / 纽约) :temporal (s55x / 1930年代 ))) :consequence (s55y / 不太可能-01 :aspect state :ARG1 (s55z / 成为-01 :aspect state :ARG1 (s55aa / individual-person :name (s55ab / name :op1 "罗所门")) :ARG2 (s55ac / 领袖 :place (s55ad / village :name (s55ae / name :op1 "胡佛村"))))))  )

# ::snt 56
# sentence level graph:
(s56a / and
    :op1 (s56b / 喜欢-01 :aspect state :ARG0 (s56c / individual-person :name (s56cn / name :op1 "尼克" :op2 "·" :op3 "里昂斯") :ARG0-of (have-org-role-91 :ARG1 (s56d / newspaper :name (s56dn / name :op1 "DVD" :op2 "Talk")))) :ARG1 (s56e / 人 :mod (s56ee / ethnic-group :name (s56en / name :op1 "戴" :op2 "立克"))))
    :op2 (s56f / 指-01 :aspect performance :ARG0 s56c :ARG1 (s56g / 为主-01 :aspect state :ARG0 (s56h / 集 :mod (s56hz / 这)) :ARG1 (s56ii / 杀戮 和 逃跑 )) :mod (s56jj / 也))
    :op3 (s56kk / 沉闷-01 :aspect state :ARG1 (s56ll / 觉得-01 :aspect state :ARG0 (s56mm / 人们 ) :ARG1 s56kk) :mod (s56nn / 令人))  )

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57b / 认为-01 :aspect state :ARG0 (s57c / 作者) :ARG1 (s57d / 是-01 :aspect state :ARG1 (s57e / 加入-01 :aspect performance :ARG1 (s57f / 演员 :mod (s57g / 美国) :example (s57h / and :op1 (s57i / individual-person :name (s57in / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲")) :op2 (s57j / individual-person :name (s57jn / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))))) :ARG2 (s57k / 有趣-01 :aspect state :ARG1 (s57l / 事 :mod (s57zz / 一件))))
    :op2 (s57m / 赞许-01 :aspect state :ARG0 s57c :mod (s57mm / 又)))

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58b / 欣赏-01 :aspect state :ARG0 (s58c / 作者) :ARG1 (s58d / 企图-01 :aspect state :ARG0 (s58dl / ethnic-group :name (s58dln / name :op1 "戴" :op2 "立克")) :ARG1 (s58e / 改造-01 :aspect performance :ARG0 s58dl :ARG1 (s58f / 人类)) :mod (s58g / 还)))
    :op2 (s58h / 认为-01 :aspect state :ARG0 (s58i / person :refer-person 3rd :refer-number singular) :ARG1 (s58j / 发挥-01 :aspect state :polarity - :ARG0 (s58k / individual-person :name (s58kn / name :op1 "雷娜")) :ARG1 (s58l / 两点 :mod (s58m / 这两)) :manner (s58n / 好好 ) :degree intensifier)
    :op3 (s58o / 不足-01 :aspect state :ARG1 (s58p / 深度 :part-of (s58q / 故事))))

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59b / 总括-01 :aspect state :ARG0 (s59c / person :refer-person 3rd :refer-number singular) :ARG1 (s59d / 满意-01 :aspect state :ARG0 (s59e / person :refer-person 3rd :refer-number singular) :ARG1 (s59f / 集 :mod (s59zz / 这)) :polarity - :degree intensifier)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1p)
               (document-creation-time :before s3j)
               (document-creation-time :before s4a)
               (document-creation-time :before s5t)
               (document-creation-time :before s6e)
               (document-creation-time :before s7f)
               (document-creation-time :before s8b)
               (document-creation-time :before s9c)
               (document-creation-time :before s10s)
               (document-creation-time :before s11a)
               (document-creation-time :before s12t)
               (document-creation-time :before s13h)
               (document-creation-time :before s14k)
               (document-creation-time :before s15y)
               (document-creation-time :before s16t)
               (document-creation-time :before s17n)
               (document-creation-time :before s18g)
               (document-creation-time :before s19c)
               (document-creation-time :before s20a)
               (document-creation-time :before s21m)
               (document-creation-time :before s22z)
               (document-creation-time :before s23p)
               (document-creation-time :before s24w)
               (document-creation-time :before s25x)
               (document-creation-time :before s26f)
               (document-creation-time :before s27j)
               (document-creation-time :before s28jc)
               (document-creation-time :before s29dc)
               (document-creation-time :before s30dd)
               (document-creation-time :before s31jh)
               (document-creation-time :before s32dl)
               (document-creation-time :before s33bs)
               (document-creation-time :before s34t)
               (document-creation-time :before s35x)
               (document-creation-time :before s36b)
               (document-creation-time :before s37bb)
               (document-creation-time :before s38a)
               (document-creation-time :before s39bb)
               (document-creation-time :before s40b)
               (document-creation-time :before s41f)
               (document-creation-time :before s42d)
               (document-creation-time :before s43f)
               (document-creation-time :before s44b)
               (document-creation-time :before s45f)
               (document-creation-time :before s46b)
               (document-creation-time :before s47a)
               (document-creation-time :before s48d)
               (document-creation-time :before s49d)
               (document-creation-time :before s50b)
               (document-creation-time :before s51c)
               (document-creation-time :before s52b)
               (document-creation-time :before s53b)
               (document-creation-time :before s54b)
               (document-creation-time :before s55b)
               (document-creation-time :before s56b)
               (document-creation-time :before s57b)
               (document-creation-time :before s58b)
               (document-creation-time :before s59b))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s3j)
            (author :full-affirmative s4a)
            (author :full-affirmative s5t)
            (author :full-affirmative s6e)
            (author :full-affirmative s7f)
            (author :full-affirmative s8b)
            (author :full-affirmative s9c)
            (author :full-affirmative s10s)
            (author :full-affirmative s11a)
            (author :full-negative s12t)
            (author :full-affirmative s13h)
            (author :neutral-affirmative s13hh)
            (author :full-affirmative s14k)
            (author :full-affirmative s15y)
            (author :full-affirmative s16t)
            (author :full-affirmative s17n)
            (author :neutral-affirmative s17n)
            (author :full-affirmative s18g)
            (author :full-affirmative s19c)
            (author :full-affirmative s20a)
            (author :full-affirmative s21m)
            (author :full-affirmative s22z)
            (author :full-negative s22c)
            (author :full-affirmative s23p)
            (author :full-affirmative s24w)
            (author :full-affirmative s25x)
            (author :full-affirmative s26f)
            (author :full-affirmative s27j)
            (author :full-negative s27z)
            (author :full-affirmative s28jc)
            (author :full-negative s29k)
            (author :full-affirmative s30dd)
            (author :full-negative s31jh)
            (author :full-affirmative s32dl)
            (author :full-affirmative s33bs)
            (author :full-affirmative s34t)
            (author :full-affirmative s35x)
            (author :full-affirmative s36b)
            (author :full-affirmative s37bb)
            (author :full-affirmative s38a)
            (author :full-affirmative s39bb)
            (author :full-affirmative s40b)
            (author :full-affirmative s41f)
            (author :full-affirmative s42d)
            (author :full-affirmative s43f)
            (author :full-affirmative s44b)
            (author :full-affirmative s45f)
            (author :full-affirmative s46b)
            (author :full-affirmative s47a)
            (author :full-affirmative s48d)
            (author :full-affirmative s49d)
            (author :full-affirmative s50b)
            (author :full-affirmative s51c)
            (author :full-affirmative s52b)
            (author :full-affirmative s53b)
            (author :full-affirmative s54b)
            (author :full-affirmative s55b)
            (author :full-affirmative s56b)
            (author :full-affirmative s57b)
            (author :full-affirmative s58b)
            (author :full-affirmative s59b))
    :coref ((s2bs :same-entity s3bs)
            (s3bs :same-entity s5bs)
            (s5bs :same-entity s7bs)
            (s7bs :same-entity s9c)
            (s2g :same-entity s9gn)
            (s2mj :same-entity s3js)
            (s3js :same-entity s5js)
            (s3dl :same-entity s8dl)
            (s8dl :same-entity s9dln)
            (s13sl :same-entity s14gl)
            (s14gl :same-entity s15gl)
            (s15gl :same-entity s17gl)
            (s17gl :same-entity s18gl)
            (s18gl :same-entity s19gl)
            (s19gl :same-entity s20gl)
            (s20gl :same-entity s21js)
            (s25bs :same-entity s26bs)
            (s30bs :same-entity s33bs)
            (s33bs :same-entity s34bs)
            (s34js :same-entity s35x)
            (s54c :same-entity s56c))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1s / show :name (s1sn / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :ARG2 (s1j / 集 :ord (s1o / ordinal-entity :value 5)
            :part-of (s1x / 系列 :quant 3 :mod (s1y / show :name (s1yn / name :op1 "异世" :op2 "奇人")))))
    :op2 (s1k / identity-91
        :ARG1 s1s
        :ARG2 (s1t / 电视剧 :mod (s1g / 科幻) :place (s1uk / country :name (s1ukn / name :op1 "英国"))))
    :op3 (s1p / 播放-01 :ARG1 s1j :aspect performance
        :temporal (s1d / date-entity :year 2007 :month 4 :day 28)
        :place (s1b / company :name (s1bn / name :op1 "BBC" :op2 "One"))))

# ::snt 2
# sentence level graph:
(s2s / subtract-91
    :ARG1 (s2h / have-91
        :ARG1 (s2g / individual-person :name (s2gn / name :op1 "格拉斯")
            :ARG1-of (identity-91 :ARG2 (s2r / 人 :mod (s2et / ethnic-group :name (s2etn / name :op1 "戴" :op2 "立克")))))
        :ARG2 (s2f / 戏份 :ARG1-of (s2w / 重-01 :degree intensifier :aspect state))
        :mod (s2ye / 也) :aspect state)
    :ARG2 (s2a / and
        :op1 (s2d / 饰演-01 :aspect performance
            :ARG0 (s2tn / individual-person :name (s2tnn / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
            :ARG1 (s2bh / 博士))
        :op2 (s2e / 扮演-01 :aspect performance
            :ARG0 (s2ag / individual-person :name (s2agn / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
            :ARG1 (s2jo / individual-person :name (s2jn / name :op1 "马莎" :op2 "·" :op3 "琼斯"))))
    :topic (s2y / 演员))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3j / 继承-01 :aspect performance
        :ARG0 (s3zh / 集 :mod (s3zz / 这))
        :ARG1 (s3k / show :name (s3kn / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿")))
    :op2 (s3l / 讲述-01 :aspect performance
        :ARG0 s3zh
        :ARG1 (s3t / 试图-01 :aspect performance
            :ARG0 (s3dl / ethnic-group :name (s3dln / name :op1 "戴" :op2 "立克"))
            :ARG1 (s3g / 改造-01 :aspect performance
                :ARG0 s3dl
                :ARG1 (s3r / 人类 :quant (s3q2 / 所有))
                :end-state (s3x / 同类 :possessor s3dl)
                :instrument (s3b / building :name (s3bn / name :op1 "帝国大厦")))))
    :op3 (s3c / 阻止-01 :aspect performance
        :ARG0 (s3p / 众人)
        :ARG1 (s3y / 阴谋 :possessor s3dl)
        :mod (s3cs / 成功)
        :place (s3xia / 下 :op1 (s3hz / 合作-01 :aspect activity
            :ARG0 (s3ha / and
                :op1 (s3bh / 博士)
                :op2 (s3q / individual-person :name (s3qn / name :op1 "琼斯"))))))))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4y / 吸引-02 :aspect performance
        :ARG0 (s4j / 集 :mod (s4jz / 这))
        :ARG1 (s4p / 人 :quant 6970000)
        :ARG2 (s4k / 收看-01 :aspect performance)
        :mod (s4c / 共)
        :temporal (s4t / 最终))
    :op2 (s4m / 为主-01 :aspect state
        :ARG0 (s4v / 评价)
        :ARG1 (s4q / 不过不失)))

# ::snt 5
# sentence level graph:
(s5t / 提到-01 :aspect performance
    :ARG0 (s5e / 集 :mod (s5z / 上))
    :ARG1 (s5g / 到-01 :aspect performance
        :ARG1 (s5ha / and
            :op1 (s5b / 博士)
            :op2 (s5j / individual-person :name (s5jn / name :op1 "琼斯")))
        :goal (s5ny / city :name (s5nyn / name :op1 "纽约") :temporal (s5yr / date-entity :year 1930))
        :purpose (s5v / 见证-01 :aspect performance
            :ARG0 s5ha
            :ARG1 (s5f / 落成-01 :aspect performance
                :ARG1 (s5dh / building :name (s5dhn / name :op1 "帝国大厦"))))))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6c / 出现-01 :aspect performance
        :ARG1 (s6p / 人口 :quant (s6dl / 大量) :ARG1-of (s6m / 失踪-01 :aspect state))
        :place (s6z / park :name (s6zn / name :op1 "中央公园"))))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发现-01 :aspect performance
        :ARG0 (s7bh / 博士)
        :ARG1 (s7y / 余下-01 :aspect state
            :ARG1 (s7pp / 人 :quant 4 :possessor (s7dl / ethnic-group :name (s7dln / name :op1 "戴" :op2 "立克")))
            :mod (s7jz / 仅)
            :temporal (s7hh / 后 :op1 (s7bb / show :name (s7bbn / name :op1 "背水一战")))
            :location? (s7zz / 戴立克))
        :temporal (s7hq / 后 :op1 (s7q / 查明-01 :aspect performance)))
    :op2 (s7e / 逃亡-01 :aspect performance
        :ARG0 (s7ta / person :refer-person 3rd :refer-number plural)
        :goal (s7sj / 时代 :mod (s7sz / 这))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8v / 掳走-01 :aspect performance
        :ARG0 (s8ta / person :refer-person 3rd :refer-number plural)
        :ARG1 (s8rl / 人类)
        :purpose (s8h / 壮大-01 :aspect performance
            :ARG1 (s8sl / 势力 :possessor s8ta)))
    :op2 (s8c / 合成-01 :aspect performance
        :ARG0 s8ta
        :ARG1 (s8rr / 人 :ARG0-of (s8yy / 具有-01 :ARG1 (智慧)))
        :result (s8rq / 人 :mod (s8et / ethnic-group :name (s8etn / name :op1 "戴" :op2 "立克")))))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9c / 改造-01 :aspect performance
        :ARG0 (s9ta / person :refer-person 3rd :refer-number plural)
        :ARG1 (s9g / individual-person :name (s9gn / name :op1 "格拉斯")
            :ord (s9o / ordinal-entity :value 1)
            :ARG1-of (s9i / identity-91 :ARG2 (s9f / 富商)))
        :end-state (s9e / 人 :mod (s9ee / ethnic-group :name (s9een / name :op1 "戴" :op2 "立克")))
        :mod (s9hh / 已)
        :mod (s9sc / 成功))
    :op2 (s9t / 推举-01 :aspect performance
        :ARG0 s9ta
        :ARG1 (s9h / person :refer-person 3rd :refer-number singular)
        :ARG2 (s9lead / 首领)))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10c / 称-02 :aspect performance
        :ARG0 (s10g / individual-person :name (s10gn / name :op1 "格拉斯"))
        :ARG1 (s10v / 当上-01 :aspect performance
            :ARG1 s10g
            :ARG2 (s10dl / 人 :mod (s10et / ethnic-group :name (s10etn / name :op1 "戴" :op2 "立克")))
            :temporal (s10hou / 后 :op1 s10v)))
    :op2 (s10e / 感觉-01 :aspect performance
        :ARG0 (s10h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s10x / 体验 :mod (s10qq / 前所未有)
            :ARG1-of (s10id / identity-91 :ARG2 (s10f / 感情))))
    :op3 (s10p / 提倡-01 :aspect performance
        :ARG0 s10h
        :ARG1 (s10hm / 合-01 :aspect performance
            :ARG1 (s10and / and :op1 (s10rr / 人类) :op2 (s10dl2 / ethnic-group :name (s10dln2 / name :op1 "戴" :op2 "立克")))
            :result (s10one / 一))
        :reason (s10n / 认为-02 :aspect state
            :ARG0 s10h
            :ARG1 (s10hc / have-condition-91
                :ARG1 (s10y / 拥有-01 :aspect state :ARG0 s10dl2 :ARG1 s10f :mod (s10yd / 应当))
                :ARG2 (s10j / 进步-01 :aspect state :ARG1 s10dl2 :mod (s10zt / 真正) :mod (s10yao / 要))))))

# ::snt 11
# sentence level graph:
(s11a / consecutive
    :op1 (s11p / 打算-01 :aspect state
        :ARG0 (s11h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s11c / 合成-01 :aspect process
            :ARG0 s11h
            :ARG1 (s11ren / 人 :ARG2-of (s11inc / include-91 :ARG1 (and :op1 (s11q / individual-person :name (s11qn / name :op1 "琼斯")) :op2 (s11d / 等))))
            :result (s11rq / 人 :mod (s11ee / ethnic-group :name (s11een / name :op1 "戴" :op2 "立克")))))
    :op2 (s11t / thing :refer-number singular :refer-person 3rd :mod (s11zz / 为此)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12t / 同意-01 :polarity - :aspect state
        :ARG0 (s12bh / 博士))
    :op2 (s12y / 利用-01 :aspect performance
        :ARG0 s12bh
        :ARG1 (s12x / 协助-01 :aspect performance
            :ARG0 s12bh
            :ARG1 (s12ppl / 众人)
            :ARG2 (s12l / 逃走-01 :aspect performance :ARG0 s12ppl))))

# ::snt 13
# sentence level graph:
(s13a / consecutive
    :op1 (s13g / 回到-01 :aspect performance
        :ARG1 (s13ha / and :op1 (s13bh / 博士) :op2 (s13j / individual-person :name (s13jn / name :op1 "琼斯")))
        :goal (s13cv / city-district :name (s13cvn / name :op1 "胡佛" :op2 "村")))
    :op2 (s13b / but-91
        :ARG1 (s13t / 告诉-01 :aspect performance
            :ARG0 s13ha
            :ARG1 (s13f / 发动-01 :aspect performance
                :ARG0 (s13dl / ethnic-group :name (s13dln / name :op1 "戴" :op2 "立克"))
                :ARG1 (s13x / 袭击-01 :aspect performance :ARG0 s13dl :quant 1 :unit (s13yi / 场)))
            :ARG2 (s13sl / individual-person :name (s13sln / name :op1 "所罗门")))
        :ARG2 (s13a2 / 认为-02 :aspect state
            :ARG0 s13sl
            :ARG1 (s13h / 化解-01 :aspect performance
                :ARG0 s13sl
                :ARG1 (s13wj / 危机 :mod (s13zh / 这场))
                :instrument (s13n / 谈判-01 :aspect performance)))))

# ::snt 14
# sentence level graph:
(s14a / but-91
    :ARG1 (s14b / 杀害-01 :aspect performance
        :ARG0 (s14dl / ethnic-group :name (s14dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14h / person :refer-person 3rd :refer-number singular)
        :mod (s14ye / 也)
        :mod (s14bu / 不料))
    :ARG2 (s14d / 带到-01 :aspect performance
        :ARG0 (s14dl2 / ethnic-group :name (s14dln2 / name :op1 "戴" :op2 "立克") :quant (s14yi / 一众))
        :ARG1 (s14bh / 博士)
        :goal (s14sy / 实验室 :quant 1 :unit (s14ge / 个) :part-of (s14bd / building :name (s14bdn / name :op1 "帝国大厦")))
        :place (s14xia / 下 :op1 (s14zl / 指令 :possessor (s14gl / individual-person :name (s14gln / name :op1 "格拉斯"))))))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15g / 游说-01 :aspect performance
        :ARG0 (s15gl / individual-person :name (s15gln / name :op1 "格拉斯"))
        :ARG1 (s15bh / 博士)
        :ARG2 (s15jh / 计划 :ARG1-of (s15hc / 合成-01 :aspect performance))
        :mod (s15cx / 继续))
    :op2 (s15y / 指-01 :aspect performance
        :ARG0 s15gl
        :ARG1 (s15and / and
            :op1 (s15c / 重过新生-01 :aspect performance
                :ARG0 (s15ta / person :refer-person 3rd :refer-number plural)
                :companion (s15dl / ethnic-group :name (s15dln / name :op1 "戴" :op2 "立克"))
                :goal (s15xing / 星球 :quant 1 :unit (s15ge / 个) :mod (s15xin / 新))
                :mod (s15hui / 会))
            :op2 (s15m / 改掉-01 :aspect performance
                :ARG0 s15ta
                :ARG1 (s15i / 惯性 :topic (s15rq / and :op1 (s15ru / 入侵-01 :aspect performance) :op2 (s15sh / 杀戮-01 :aspect performance))))))
    :mod (s15tui / 退而求其次))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16t / 同意-01 :aspect state :ARG0 (s16bh / 博士))
    :op2 (s16x / 协助-01 :aspect performance
        :ARG0 s16bh
        :ARG1 (s16g / individual-person :name (s16gn / name :op1 "格拉斯"))
        :ARG2 (s16i / 注入-01 :aspect performance
            :ARG0 s16g
            :ARG1 (s16p / 人 :ARG1-of (s16d / 死-01 :aspect state) :mod (s16e / 已) :mod (s16ren / 地球人 :mod (s16pl / planet :name (s16pln / name :op1 "地球"))))
            :ARG2 (s16dna / DNA :poss (s16dl / ethnic-group :name (s16dln / name :op1 "戴" :op2 "立克")))))
    :op3 (s16s / 令-02 :aspect performance
        :ARG0 s16bh
        :ARG1 (s16th / person :refer-person 3rd :refer-number plural)
        :ARG2 (s16bb / 成为-01 :aspect performance :ARG1 s16th :ARG2 (s16dl2 / ethnic-group :name (s16dln2 / name :op1 "戴" :op2 "立克"))))))

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17f / 解释-01 :aspect performance
        :ARG0 (s17g / individual-person :name (s17gn / name :op1 "格拉斯"))
        :ARG1 (s17n / 需要-02 :aspect state
            :ARG0 (s17zj / 基因工程 :mod (s17zh / 这))
            :ARG2 (s17en / 能源 :quant (s17dl / 大量))))
    :op2 (s17j / 建立-01 :aspect performance
        :ARG0 (s17tp / person :refer-person 3rd :refer-number plural)
        :ARG1 (s17bd / building :name (s17bdn / name :op1 "帝国大厦"))
        :place (s17nyc / city :name (s17nycn / name :op1 "纽约市"))
        :ARG1-of (s17ye / identity-91 :ARG2 (s17yz / 业主)))
    :op3 (s17a2 / 安装-01 :aspect performance
        :ARG0 s17tp
        :ARG1 (s17jsq / 接收器 :quant 1 :unit (s17ge / 个) :mod (s17te / 特别))
        :place (s17tt / 天台))
    :op4 (s17b / 变成-01 :aspect performance :neutral? s17dh
        :ARG1 (s17ren / 人 :mod (s17rk / 这些) :ARG1-of (s17rh / 人类))
        :ARG2 (s17rr / 人 :mod (s17ee / ethnic-group :name (s17een / name :op1 "戴" :op2 "立克")))
        :temporal (s17hh / 后 :op1 (s17min / temporal-quantity :quant 10 :unit (分钟) :mod (s17duo / 多)))
        :mod (s17neng / 能会)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18w / 完成-01 :aspect performance :ARG1 (s18gg / 基因工程))
    :op2 (s18d / 等待-01 :aspect activity
        :ARG0 (s18tp / person :refer-person 3rd :refer-number plural)
        :ARG1 (s18lai / 来临-01 :aspect state :ARG1 (s18yao / 耀斑)))
    :op3 (s18f / 发现-01 :aspect performance
        :ARG0 (s18gl / individual-person :name (s18gln / name :op1 "格拉斯"))
        :ARG1 (s18jx / 出现异常-01 :aspect performance :ARG1 (s18gx / 基因))
        :temporal (s18hh / 忽然)))

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19y / 产生-01 :aspect performance
        :ARG0 (s19ot / person :refer-person 3rd :refer-number plural :mod (s19qy / 其余))
        :ARG1 (s19hh / 怀疑-01 :aspect state :ARG0 s19ot :ARG1 (s19gl / individual-person :name (s19gln / name :op1 "格拉斯")))
        :mod (s19yi / 已))
    :op2 (s19r / 认为-02 :aspect state
        :ARG0 s19ot
        :ARG1 (s19tt / 偏软-01 :aspect state :ARG1 (s19tai / 态度 :possessor s19gl)))
    :op3 (s19yy / 动-01 :aspect performance
        :ARG0 s19ot
        :ARG1 (s19sj / 手脚 :location? (s19gc / 工程))
        :reason (s19ge / 格格不入-01 :aspect state :ARG1 (s19ze / 作风 :possessor (s19dl / ethnic-group :name (s19dln / name :op1 "戴" :op2 "立克")) :temporal (s19gu / 过去)))
        :purpose (s19sh / 使得-02 :aspect performance :ARG1 (s19rn / 人类) :ARG2 (s19bian / 变成-01 :aspect performance :ARG1 s19rn :ARG2 (s19dl2 / ethnic-group :name (s19dln2 / name :op1 "戴" :op2 "立克"))))))

# ::snt 20
# sentence level graph:
(s20z / 制伏-01 :aspect performance
    :ARG0 (s20tp / person :refer-person 3rd :refer-number plural)
    :ARG1 (s20gl / individual-person :name (s20gln / name :op1 "格拉斯"))
    :mod (s20tb / 同时))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 明白-01 :aspect performance
        :ARG0 (s21jo / individual-person :name (s21jn / name :op1 "琼斯"))
        :ARG1 (s21zh / 指示-01 :aspect performance
            :ARG0 (s21bh / 博士)
            :ARG1 (s21ta / person :refer-person 3rd :refer-number singular)
            :location (s21hc / city-district :name (s21hcn / name :op1 "胡佛" :op2 "村"))
            :temporal (s21ci / 此前)))
    :op2 (s21w / 走-01 :aspect performance
        :ARG0 (s21jo2 / individual-person :name (s21jn2 / name :op1 "琼斯"))
        :ARG1 (s21tl / individual-person :name (s21tln / name :op1 "塔罗" :op2 "拉"))
        :goal (s21tian / 天台 :part-of (s21bd / building :name (s21bdn / name :op1 "帝国大厦"))))
    :temporal (s21ti / 于是))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22j / 赶到-01 :aspect performance
        :ARG1 (s22bh / 博士)
        :goal (s22tt / 天台)
        :temporal (s22sz / 这时))
    :op2 (s22c / 拆-01 :aspect performance
        :ARG0 s22bh
        :ARG1 (s22jsq / 接收器 :mod (s22na / 那))
        :mod (s22ts / 试图))
    :op3 (s22o / 成功-01 :polarity - :aspect performance
        :ARG0 s22bh
        :mod (s22fe / 非但 未能))
    :op4 (s22z / 击-01 :aspect performance
        :ARG0 (s22sd / 闪电)
        :ARG1 s22bh
        :result (s22hd / 昏倒-01 :aspect state :ARG1 s22bh)
        :mod (s22fa / 反而)))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23p / 派出-01 :aspect performance
        :ARG0 (s23dl / ethnic-group :name (s23dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23z / 猪 :ARG0-of? (s23nu / 奴隶))
        :purpose (s23k / 杀掉-01 :aspect performance :ARG0 s23z :ARG1 (s23bh / 博士)))
    :op2 (s23x / 相救-01 :aspect performance
        :ARG0 (s23jo / individual-person :name (s23jn / name :op1 "琼斯"))
        :ARG1 s23bh
        :condition? (s23pp / 下 :op1 (s23z2 / 出手)))
    :op3 (s23h / 幸免于难-01 :aspect performance
        :ARG1 s23bh))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24w / 醒来-01 :aspect performance
        :ARG1 (s24bh / 博士)
        :temporal (s24hh / 后 :op1 (s24bu / 不久)))
    :op2 (s24y / 意识-01 :aspect performance
        :ARG0 s24bh
        :ARG1 (s24g / 改造-01 :aspect performance
            :ARG0 (s24dl / ethnic-group :name (s24dln / name :op1 "戴" :op2 "立克"))
            :ARG1 (s24rr / 人们)
            :end-state (s24e / 人 :mod (s24ee / ethnic-group :name (s24een / name :op1 "戴" :op2 "立克")))
            :mod (s24yy / 已))))

# ::snt 25
# sentence level graph:
(s25a / consecutive
    :op1 (s25b / 深信-01 :aspect state
        :ARG0 (s25bh / 博士)
        :ARG1 (s25g / 改造-01 :aspect process
            :ARG0 (s25dl / ethnic-group :name (s25dln / name :op1 "戴" :op2 "立克"))
            :ARG1 (s25rl / 人类 :quant (s25duo / 更多))))
    :op2 (s25y / 诱使-02 :aspect performance
        :ARG0 s25bh
        :ARG1 s25dl
        :ARG2 (s25lt / 来到-01 :aspect performance
            :ARG1 s25dl
            :goal (s25jd / 剧院 :place-of? (s25tl / individual-person :name (s25tln / name :op1 "塔罗" :op2 "拉")) :ARG1-of (s25gw / 工作-01 :aspect performance :ARG0 s25tl)))))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26f / 发现-01 :aspect performance
        :ARG0 (s26dl / ethnic-group :name (s26dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26ji / 踪影 :possessor (s26bh / 博士))
        :temporal (s26hh / 后))
    :op2 (s26k / 杀死-01 :aspect performance
        :ARG0 s26dl
        :ARG1 (s26ta / person :refer-person 3rd :refer-number singular)
        :mod (s26sh / 试图))
    :op3 (s26j / 救-01 :aspect performance
        :ARG0 (s26gl / individual-person :name (s26gln / name :op1 "格拉斯"))
        :ARG1 s26bh
        :manner (s26sy / 舍身取命-01 :aspect performance :ARG0 s26gl)))

# ::snt 27
# sentence level graph:
(s27a / but-91
    :ARG1 (s27l / 见-01 :aspect performance
        :ARG0 (s27dl / ethnic-group :name (s27dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s27cm / 此令)
        :ARG2 (s27j / 攻击-01 :aspect performance
            :ARG0 (s27dl2 / ethnic-group :name (s27dln2 / name :op1 "戴" :op2 "立克") :ARG1-of (s27g / 改造-01 :aspect performance :ARG0 s27dl))
            :ARG1 s27bh)
        :mod (s27gg / 刚))
    :ARG2 (s27f / 服从-01 :polarity - :aspect state
        :ARG0 (s27tp / person :refer-person 3rd :refer-number plural)
        :ARG1 (s27zz / 指令))
    )

# ::snt 28
# sentence level graph:
(s28a / consecutive
    :op1 (s28x / 协助-01 :aspect performance
        :ARG0 (s28bh / 博士)
        :ARG1 (s28gl / individual-person :name (s28gln / name :op1 "格拉斯"))
        :ARG2 (s28jin / 进入-01 :aspect performance :ARG1 s28gl :ARG2 (s28gg / 基因工程)))
    :op2 (s28j / 加入-01 :aspect performance
        :ARG0 s28bh
        :ARG1 (s28jdn / 基因 :possessor (s28ld / 时间领主))
        :mod (s28qq / 悄悄地 还))
    :op3 (s28s / 使-02 :aspect performance
        :ARG0 s28j
        :ARG1 (s28gp / 戴立克 :ARG1-of (s28gz / 改造-01 :aspect performance))
        :ARG2 (s28yy / 有-03 :aspect state :ARG0 s28gp :ARG1 (s28fk / 反抗意识)))))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29d / 敌-01 :aspect performance
        :ARG0 (s29dl / ethnic-group :name (s29dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29hl / 火力 :ARG1-of (s29qq / 强劲-01 :aspect state) :ARG2-of (s29xl / 袭击-01 :aspect performance)) :mod (s29bu / 不))
    :op2 (s29f / 覆没-01 :aspect performance
        :ARG1 (s29ar / 全军 :mod (s29cl / 几乎)))
    :op3 (s29j / 决定-01 :aspect performance
        :ARG0 (s29yt / 一台 :quant 1 :unit (s29tai / 台) :ARG1-of (s29rs / 硕果仅存-01 :aspect state) :ARG0-of? )
        :ARG1 (s29t / 逃到-01 :aspect performance
            :ARG1 s29yt
            :goal (s29sk / 时空 :mod (s29bie / 别) :quant 1 :unit (s29yi / 个)))))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 道别-01 :aspect performance
        :ARG0 (s30bh / 博士)
        :ARG1 (s30p / 培罗拉 :ARG2-of (s30dh / include-91 :ARG1 (and :op1 (s30pl / individual-person :name (s30pln / name :op1 "培" :op2 "罗拉")) :op2 (s30dd / 等)))))
    :op2 (s30h / 回到-01 :aspect performance
        :ARG1 (s30bz / and :op1 s30bh :op2 (s30zs / individual-person :name (s30zsn / name :op1 "钟斯")))
        :goal (s30sh / statue :name (s30shn / name :op1 "自由" :op2 "神像") :part? (s30bt / 底部)))
    :op3 (s30l / 离开-01 :aspect performance
        :ARG0 s30bz
        :manner (s30ts / 乘坐-01 :aspect performance :ARG1 (s30tr / ship :name (s30trn / name :op1 "TARDIS")))))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / identity-91 :polarity -
        :ARG1 (s31z / 这集)
        :ARG2 (s31y / 首次 :ord (ordinal-entity :value 1)))
    :op2 (s31g / 改造-01 :aspect performance
        :ARG0 (s31dl / ethnic-group :name (s31dln / name :op1 "戴" :op2 "立克"))
        :ARG1 (s31rl / 人类)
        :end-state (s31tl / 同类 :possessor s31dl))
    :op3 (s31c / 有-03 :aspect state
        :ARG0 (s31dl2 / ethnic-group :name (s31dln2 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s31p / 计划 :mod (s31ci / 此))
        :location (s31bg / 背水一战 :name (s31bgn / name :op1 "背水一战") :mod? (s31ch / 中)))
    )

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32m / 目睹-01 :aspect performance
        :ARG0 (s32z / 系列)
        :ARG1 (s32c / 成为-01 :aspect performance
            :ARG1 (s32w / individual-person :name (s32wn / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德") :mod (s32mm / 神秘 女子))
            :ARG2 (s32dl / ethnic-group :name (s32dln / name :op1 "戴" :op2 "立克")))))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33g / 到-01 :aspect performance
        :ARG1 (s33bh / 博士)
        :location (s33zy / 这儿)
        :temporal (s33zo / 1966 年 的 追捕 中))
    :op2 (s33y / 对手-01 :aspect state
        :ARG0 (s33tt / person :refer-person 3rd :refer-number singular)
        :ARG1 (s33dl / ethnic-group :name (s33dln / name :op1 "戴" :op2 "立克")))
    :mod (s33c / 早))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34c / 闲聊-01 :aspect performance
        :ARG0 (s34tl / individual-person :name (s34tln / name :op1 "塔罗" :op2 "拉"))
        :ARG1 (s34jo / individual-person :name (s34jn / name :op1 "琼斯"))
        :temporal (s34sj / 时 :op1? s34c))
    :op2 (s34w / 问-01 :aspect performance
        :ARG0 s34tl
        :ARG1 (s34rr / 如何-01 :aspect performance :ARG1 (s34rk / 认识-01 :aspect performance :ARG0 s34jo :ARG1 (s34bh / 博士))))
    :op3 (s34z / 指-01 :aspect performance
        :ARG0 s34jo
        :ARG1 (s34hv / 相识-01 :aspect performance
            :location (s34mh / hospital :op1? s34yy)
            :ARG1-of (s34sm / identity-91 :ARG2 (s34sv / event))))
    :op4 (s34m / 相遇-01 :aspect performance
        :ARG1 (s34ss / 《 史密斯 与 琼斯 》 二人 初次 相遇 之 事 )))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / 编写-01 :aspect performance
        :ARG0 (s35sm / individual-person :name (s35smn / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35jb / show :name (s35jbn / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化") :poss? ))
    :op2 (s35c / 出任-01 :aspect performance
        :ARG0 (s35ta / person :refer-person 3rd :refer-number singular)
        :ARG1 (s35zz / 编剧 :mod (s35kk / show :name (s35kkn / name :op1 "眨眼")))))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36s / 设在-01 :aspect performance
        :ARG1 (s36bj / 背景)
        :ARG2 (s36tm / 1930 年 :year? (s36yr / date-entity :year 1930)))
    :op2 (s36r / 认为-02 :aspect state
        :ARG0 (s36dv / individual-person :name (s36dvn / name :op1 "戴维斯"))
        :ARG1 (s36g / 侧重-01 :aspect state
            :ARG0 (s36zz / 系列 :quant 2 :mod (s36gx / 过去))
            :ARG1 (s36dd / and :op1 (s36dz / 当代) :op2 (s36wl / 未来))))
    :op3 (s36w / 吸引-02 :aspect performance
        :ARG0 (s36nw / 剧集 :ARG1-of (s36yc / 制作-01 :aspect performance :ARG1 (s36pj / 与 过 凡 有关)))
        :ARG1 (s36gg / 观众 :mod? (s36ee / 目光)))
    )

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37g / 观看-01 :aspect performance
        :ARG0 (s37re / individual-person :name (s37ren / name :op1 "雷娜"))
        :ARG1 (s37mv / 电影 :mod (s37gu / 怪兽) :ARG1-of (s37jq / 旧时-01 :aspect state))
        :mod (s37tv / 特意))
    :op2 (s37b / 包括-01 :aspect performance
        :ARG0 (s37qq / 电影 :mod (s37pq / 1931 年 上映 的 科学 怪人 ) :ARG1-of? )
        :ARG1 (s37ww / work-of-art :name (s37wwn / name :op1 "科学" :op2 "怪人")))
    :op3 (s37s / 使-02 :aspect performance
        :ARG0 (s37ta / 这集)
        :ARG1 (s37sh / individual-person :name (s37shn / name :op1 "雷娜"))
        :ARG2 (s37q / 取景-01 :aspect performance
            :ARG1 s37ta
            :ARG2 (s37dep / 时代 :mod (s37dpr / 大 萧条)))))

# ::snt 38
# sentence level graph:
(s38a / have-91
    :ARG1 (s38cu / 初稿 :ord (ordinal-entity :value 1) :ARG2? )
    :ARG2 (s38ca / 出入 :quant (s38bs / 不少) :mod (s38cu2 / 有)))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39d / 打算-01 :aspect state
        :ARG0 (s39lei / individual-person :name (s39leins / name :op1 "雷娜"))
        :ARG1 (s39s / 设在-01 :aspect performance :ARG1 (s39bj / 背景) :ARG2 (s39jj / 酒吧 :mod (s39nei / 内)))
        :mod (s39chu / 起初))
    :op2 (s39r / 认为-02 :aspect state
        :ARG0 (s39zhi / person :ARG0-of (s39zh / 制作-01 :aspect performance :ARG1 (s39ye / 剧集 :mod (s39zz / 执行))) :refer-person 3rd :refer-number singular)
        :ARG1 (s39x / 不相符-01 :aspect state
            :ARG1 (s39fu / 风格 :ARG1-of? (s39bo / 播出 :aspect habitual :ARG1 (s39jzx / 爵士乐)))
            :ARG2 (s39qn / 剧情) :polarity -))
    :op3 (s39g / 改为-01 :aspect performance
        :ARG0 s39lei
        :ARG1 s39bj
        :end-state (s39hc / city-district :name (s39hcn / name :op1 "胡佛" :op2 "村")))
    :mod (s39zz2 / 故))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40f / 发现-01 :aspect performance
        :ARG0 (s40tl / individual-person :name (s40tln / name :op1 "塔罗" :op2 "拉"))
        :ARG1 (s40cg / 笼子 :quant 1 :unit (s40ge / 个) :ARG1-of (s40yf / 装满-01 :aspect state :ARG1 (s40sy / 失败 品 :mod (s40cj / 实验)))))
        :location (s40bd / building :name (s40bdn / name :op1 "帝国大厦"))
    :op2 (s40d / 删除-01 :aspect performance
        :ARG1 (s40qb / 情节 :topic s40f)
        :mod (s40ye / 也)))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41q / 取景-01 :aspect performance
        :ARG1 (s41bu / 镜头 :quant (s41da / 大部份))
        :place (s41nyc / city :name (s41nycn / name :op1 "纽约"))
        :mod (s41dou / 都))
    :op2 (s41b / 包括-01 :aspect performance
        :ARG0 (s41gg / 地点 :mod (s41nm / 镜头))
        :ARG1 (s41and / and
            :op1 (s41zz / park :name (s41zzn / name :op1 "中央公园"))
            :op2 (s41bdg / building :name (s41bdgn / name :op1 "帝国大厦"))
            :op3 (s41ss / work-of-art :name (s41ssn / name :op1 "自由" :op2 "神像")))))

# ::snt 42
# sentence level graph:
(s42a / but-91
    :ARG1 (s42p / 拍摄-01 :aspect performance
        :ARG1 (s42dd / 地点 :quant (s42zh / 众多)))
    :ARG2 (s42w / 完成-01 :aspect performance
        :ARG0 (s42dd2 / individual-person :name (s42ddn / name :op1 "占士" :op2 "·" :op3 "史唐"))
        :ARG1 (s42wo / 外景 :quant (s42all / 所有) :ARG1-of (s42ycl / 拍摄-01 :aspect performance))
        :temporal (s42ti / 3 天 :quant 3 :unit (天))
        :mod (s42yong / 只用了)))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43q / 取景-01 :aspect performance
        :ARG1 (s43lc / 镜头 :quant (s43qi / 其余))
        :place (s43uk / country :name (s43ukn / name :op1 "英国")))
    :op2 (s43c / 充当-01 :aspect performance
        :ARG1 (s43pk / park :name (s43pkn / name :op1 "布特" :op2 "公园") :location (s43cd / city :name (s43cdn / name :op1 "卡迪夫")))
        :ARG2 (s43hv / city-district :name (s43hvn / name :op1 "胡佛" :op2 "村")))
    :op3 (s43p / 拍摄-01 :aspect performance
        :ARG1 (s43tc / 剧院 :location (s43lz / city :name (s43lzn / name :op1 "朗" :op2 "达喀尔" :op3 "嫩" :op4 "塔夫"))))
    )

# ::snt 44
# sentence level graph:
(s44a / but-91
    :ARG1 (s44s / 拍摄-01 :aspect performance
        :ARG1 (s44ep / 这集)
        :place (s44uk / country :name (s44ukn / name :op1 "美国")))
    :ARG2 (s44and / and
        :op1 (s44k / 考虑-01 :aspect performance
            :ARG0 (s44zz / person :refer-person 3rd :refer-number singular :mod? )
            :ARG1 (s44zz2 / 剧情 :ARG1-of? (s44xu / 需要-02 :aspect state)))
        :op2 (s44m / 修改-01 :aspect performance
            :ARG1 (s44dd / 距离 :topic (s44lm / 地标))))
    )

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45k / 看到-01 :aspect performance
        :ARG0 (s45hc / 胡佛 村 :op1? )
        :ARG1 (s45zh / 正面 :part-of (s45dd / building :name (s45dn / name :op1 "帝国大厦")))
        :place (s45cs / city-district :name (s45csn / name :op1 "胡佛" :op2 "村"))
        :mod (s45ke / 可清楚地))
    :op2 (s45d / 错-01 :aspect state
        :ARG1 (s45sd / 设定 :topic (s45zj / 这)))
    :op3 (s45w / 为-01 :aspect state
        :ARG1 (s45jl / 距离 :quant 2 :unit (s45gl / 公里) :mod (s45zz / 左右)))
    :mod (s45ed / 故))

# ::snt 46
# sentence level graph:
(s46a / but-91
    :ARG1 (s46l / 有限-01 :aspect state
        :ARG1 (s46jl / 距离 :possessor (s46jj / 自由 神像 : ??)))
    :ARG2 (s46d / identity-91
        :ARG1 (s46dd / 距离)
        :ARG2 (s46zz / distance-quantity :quant 8 :unit (公里))))

# ::snt 47
# sentence level graph:
(s47a / 遇到-01 :aspect performance
    :ARG0 (s47zj / 拍摄-01 :aspect performance :ARG1 (s47jn / 过程 :possessor (s47ck / 这集)))
    :ARG1 (s47zz / 障碍 :quant (s47xy / 一些)))

# ::snt 48
# sentence level graph:
(s48a / consecutive
    :op1 (s48sh / 首先 :topic (s48jf / 经费 :ARG1-of (s48wt / 问题-01 :aspect state)))
    :op2 (s48d / but-91
        :ARG1 (s48p / 打算-01 :aspect state
            :ARG0 (s48lei / individual-person :name (s48leins / name :op1 "雷娜"))
            :ARG1 (s48tp / 停泊-01 :aspect performance
                :ARG1 (s48tar / TARDIS :name? )
                :place (s48yt / 屋顶 :part-of (s48bj / 剧院 :name (s48bjn / name :op1 "百老汇")))))
        :ARG2 (s48g / 改-01 :aspect performance
            :ARG1 s48tp
            :end-state (s48zy / 地点 :location (s48zyr / 自由神像) :mod (s48yy / 只能)))))

# ::snt 49
# sentence level graph:
(s49a / consecutive
    :op1 (s49sw / 然后)
    :op2 (s49f / 发现-01 :aspect performance
        :ARG0 (s49zu / 剧组 :ARG0-of? )
        :ARG1 (s49zz / 准备-01 :aspect performance :polarity - :ARG1 (s49gl / 特制 手套 :poss (s49glw / individual-person :name (s49glwn / name :op1 "格拉斯"))))
        :temporal (s49qq / 直到 拍摄 前一刻 )))

# ::snt 50
# sentence level graph:
(s50a / consecutive
    :op1 (s50j / 解决-01 :aspect performance :ARG1 (s50wt / 问题 :mod (s50zh / 这)))
    :op2 (s50y / 要求-02 :aspect performance
        :ARG0 (s50zu / 剧组)
        :ARG1 (s50yy / 演员)
        :ARG2 (s50dai / 戴上-01 :aspect performance
            :ARG0 s50yy
            :ARG1 (s50sh / 手套 :ARG1-of (s50ym / 皮制 :mod (s50ly / 烧焊 专用)))))
    :mod (s50jj / 只能))

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51p / 拍摄-01 :aspect performance
        :ARG1 (s51ly / 难题 :mod (s51ye / 还有)))
    :op2 (s51y / 延迟-01 :aspect performance
        :ARG1 (s51mm / 拍摄-01 :aspect performance :location (s51cy / 中央公园 :part-of? (s51jm / 一幕)))
        :cause (s51gg / 不足-01 :aspect state :ARG1 (s51gu / 光线))
        :mod (s51bp / 被迫)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52s / 首播-01 :aspect performance
        :ARG1 (s52zz / show :name (s52zzn / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :temporal (s52dd / date-entity :year 2007 :month 4 :day 28)
        :place (s52bb / company :name (s52bbn / name :op1 "BBC" :op2 "One")))
    :op2 (s52a2 / 吸引-02 :aspect performance
        :ARG0 (s52jj / 集 :mod (s52zh / 这))
        :ARG1 (s52rr / 人 :quant 6970000)
        :ARG2 (s52sx / 收看-01 :aspect performance)
        :mod (s52gg / 共))
    :op3 (s52p / 排行-01 :aspect state
        :ARG1 (s52zk / ordinal-entity :value 7)
        :location (s52py / 榜 :mod (s52xi / 收视) :mod (s52xing / 星期 :mod (s52gu / 该))))))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53g / 得分-01 :aspect state
        :ARG1 (s53jj / 这集)
        :ARG2 (s53sc / score-on-scale-91 :ARG1 85 :ARG3 100))
    :op2 (s53m / 满意-01 :aspect state
        :ARG0 (s53rr / person :ARG0-of (s53yy / 影评 ) :refer-number plural)
        :ARG1 (s53zz / 这集)
        :mod (s53ga / 大致)))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54g / 给-01 :aspect performance
        :ARG0 (s54tl / individual-person :name (s54tln / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科") :ARG0-of? (s54ig / have-org-role-91 :ARG1 (s54cm / company :name (s54cmn / name :op1 "IGN"))))
        :ARG1 (s54jj / 集 :mod (s54zh / 这))
        :ARG2 (s54sc / score-on-scale-91 :ARG1 6.7 :ARG3 10))
    :op2 (s54x / 欣赏-01 :aspect state
        :ARG0 s54tl
        :ARG1 (s54and / and
            :op1 (s54hr / 化学 反应 :ARG1 (s54tn / individual-person :name (s54tnn / name :op1 "田纳特")))
            :op2 (s54zx / 化妆 :ARG1 (s54zu / 猪 奴隶))
            :op3 (s54rr / 人性化 :ARG1 (s54ld / ethnic-group :name (s54ldn / name :op1 "戴" :op2 "立克")))))
    :op3 (s54z / 直言-01 :aspect state
        :ARG0 s54tl
        :ARG1 (s54yw / 有-03 :aspect state :ARG0 (s54jj2 / 集 :mod (s54zh2 / 这)) :ARG1 (s54bu / 地方 :mod (s54bb / 太多 不合理)))))
    :op4 (s54d / 打-01 :aspect performance :ARG0 (s54jj3 / 这集) :ARG1 (s54dz / 折扣 :mod (s54dd / 大))))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55g / 给-01 :aspect performance
        :ARG0 (s55al / individual-person :name (s55aln / name :op1 "阿拉斯" :op2 "代尔") :ARG0-of (s55ho / have-org-role-91 :ARG1 (s55nn / newspaper :name (s55nnn / name :op1 "影音" :op2 "俱乐部"))))
        :ARG1 (s55jj / 集 :mod (s55zh / 这))
        :ARG2 (s55sc / score-on-scale-91 :ARG1 (s55b / B)))
    :op2 (s55z / 赞扬-01 :aspect performance
        :ARG0 s55al
        :ARG1 (s55jo / individual-person :name (s55jon / name :op1 "琼斯"))
        :ARG2 (s55zu / 作用 :location (s55jz / 剧中)))
    :op3 (s55b2 / 表示-01 :aspect performance
        :ARG0 s55al
        :ARG1 (s55bk / 不解-01 :aspect state
            :ARG0 s55al
            :ARG1 (s55dl / 行为 :ARG1-of? (s55bz / 变成-01 :aspect performance :ARG1 (s55rr2 / 人们) :ARG2 (s55ch / 猪 奴隶) :ARG0 (s55dl2 / ethnic-group :name (s55dln / name :op1 "戴" :op2 "立克")))))))
    :op4 (s55r / 认为-02 :aspect state
        :ARG0 s55al
        :ARG1 (s55ty / 种族歧视 :mod (s55ny / 纽约) :mod? (s55ye / 严重-01 :aspect state) :temporal (s55yy / 1930 年代)))
    :op5 (s55c / 成为-01 :polarity - :aspect state
        :ARG1 (s55lm / individual-person :name (s55lmn / name :op1 "罗所门") :ARG1-of (s55bl / identity-91 :ARG2 (s55ba / 黑人)))
        :ARG2 (s55lz / 领袖 :possessor (s55hc / city-district :name (s55hcn / name :op1 "胡佛" :op2 "村")))
        :mod (s55bk2 / 不太可能)))

# ::snt 56
# sentence level graph:
(s56a / but-91
    :ARG1 (s56x / 喜欢-01 :aspect state
        :ARG0 (s56rr / individual-person :name (s56rn / name :op1 "尼克" :op2 "·" :op3 "里昂斯") :ARG0-of (s56zu / have-org-role-91 :ARG1 (s56bw / newspaper :name (s56bwn / name :op1 "DVD" :op2 "Talk"))))
        :ARG1 (s56ld / ethnic-group :name (s56ldn / name :op1 "戴" :op2 "立克")))
    :ARG2 (s56z / 指-01 :aspect performance
        :ARG0 s56rr
        :ARG1 (s56fx / 集 :mod (s56zh / 这) :ARG1-of (s56yc / 以 … 为主)))
    :mod (s56ye / 也))
# Note: 令人觉得沉闷 is not modeled here.

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57r / 认为-02 :aspect state
        :ARG0 (s57zz / 作者 :mod (s57ym / 书))
        :ARG1 (s57jr / 加入-01 :aspect performance
            :ARG0 (s57zz2 / 作者)
            :ARG1 (s57ax / and :op1 (s57af / individual-person :name (s57afn / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲")) :op2 (s57rk / individual-person :name (s57rkn / name :op1 "赖安" :op2 "·" :op3 "卡恩斯")) :op3 (s57et / 美国 演员)))
        :ARG2 (s57ss / 有趣-01 :aspect state :ARG1 (s57sj / 事))))
    :op2 (s57zan / 赞许-01 :aspect performance :ARG0 s57zz))

# ::snt 58
# sentence level graph:
(s58a / but-91
    :ARG1 (s58x / 欣赏-01 :aspect state
        :ARG0 (s58zz / 作者)
        :ARG1 (s58dl / 改造人类 :ARG0 (s58dl2 / ethnic-group :name (s58dln / name :op1 "戴" :op2 "立克"))))
    :ARG2 (s58r / 认为-02 :aspect state
        :ARG0 s58zz
        :ARG1 (s58q / 发挥-01 :polarity - :aspect performance
            :ARG0 (s58lj / individual-person :name (s58ljn / name :op1 "雷娜"))
            :ARG1 (s58dd / 两点 :quant 2)))
    :mod (s58yy / 尽管))

# ::snt 59
# sentence level graph:
(s59a / but-91
    :ARG1 (s59m / 满意-01 :polarity - :aspect state
        :ARG0 (s59tt / person :refer-person 3rd :refer-number singular)
        :ARG1 (s59zz / 这集)
        :mod (s59bu / 总括 而言)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1p)
               (present-reference :overlap s2d)
               (document-creation-time :before s4y)
               (s4y :overlap s4m)
               (document-creation-time :before s5t)
               (s5t :after s6c)
               (s6c :after s7f)
               (s7f :after s8v)
               (s8v :after s9c)
               (s9c :after s10c)
               (s10c :after s11p)
               (s11p :after s12y)
               (s12y :after s13g)
               (s13g :after s14b)
               (s14b :after s15g)
               (s15g :after s16t)
               (s16t :after s17f)
               (s17f :after s18w)
               (s18w :after s19y)
               (s19y :after s20z)
               (s20z :after s21m)
               (s21m :after s22j)
               (s22j :after s23p)
               (s23p :after s24w)
               (s24w :after s25b)
               (s25b :after s26f)
               (s26f :after s27g)
               (s27g :after s28s)
               (s28s :after s29j)
               (s29j :after s30b)
               (s30b :after s31g)
               (s31g :after s32m)
               (s32m :after s33g)
               (s33g :after s34c)
               (s34c :after s35b)
               (s35b :after s36s)
               (s36s :after s37g)
               (s37g :after s39d)
               (s39d :after s40f)
               (s40f :after s41q)
               (s41q :after s42p)
               (s42p :after s43q)
               (s43q :after s44s)
               (s44s :after s45k)
               (s45k :after s47y)
               (s47y :after s48d)
               (s48d :after s49f)
               (s49f :after s50j)
               (s50j :after s51y)
               (s51y :after s52s)
               (s52s :after s53g)
               (s53g :after s54g)
               (s54g :after s55g)
               (s55g :after s56x)
               (s56x :after s57r)
               (s57r :after s58x)
               (s58x :after s59m)
               (present-reference :overlap s59m))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s3l)
            (author :full-affirmative s3j)
            (author :full-affirmative s3t)
            (author :full-affirmative s3g)
            (author :full-affirmative s3c)
            (author :full-affirmative s4y)
            (author :full-affirmative s4m)
            (author :full-affirmative s5t)
            (author :full-affirmative s5g)
            (author :full-affirmative s5v)
            (author :full-affirmative s5f)
            (author :full-affirmative s6c)
            (author :full-affirmative s7f)
            (author :full-affirmative s7e)
            (author :full-affirmative s8v)
            (author :full-affirmative s8c)
            (author :full-affirmative s9c)
            (author :full-affirmative s9t)
            (author :full-affirmative s10c)
            (author :full-affirmative s10e)
            (author :full-affirmative s10p)
            (author :full-affirmative s11p)
            (author :full-affirmative s12t)
            (author :full-negative s12t)
            (author :full-affirmative s12y)
            (author :full-affirmative s12x)
            (author :full-affirmative s13g)
            (author :full-affirmative s13t)
            (author :full-affirmative s13f)
            (author :neutral-affirmative s13h)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s15g)
            (author :full-affirmative s15y)
            (author :full-affirmative s16t)
            (author :full-affirmative s16x)
            (author :full-affirmative s17f)
            (author :full-affirmative s17j)
            (author :full-affirmative s17a2)
            (author :neutral-affirmative s17b)
            (author :full-affirmative s18w)
            (author :full-affirmative s18d)
            (author :full-affirmative s18f)
            (author :full-affirmative s19y)
            (author :full-affirmative s19yy)
            (author :full-affirmative s20z)
            (author :full-affirmative s21m)
            (author :full-affirmative s21w)
            (author :full-affirmative s22j)
            (author :full-affirmative s22c)
            (author :full-affirmative s22z)
            (author :full-negative s22o)
            (author :full-affirmative s23p)
            (author :full-affirmative s23x)
            (author :full-affirmative s24w)
            (author :full-affirmative s24y)
            (author :full-affirmative s25y)
            (author :full-affirmative s26f)
            (author :full-affirmative s26k)
            (author :full-affirmative s26j)
            (author :full-affirmative s27j)
            (author :full-negative s27f)
            (author :full-affirmative s28s)
            (author :full-affirmative s28x)
            (author :full-affirmative s28j)
            (author :full-affirmative s29j)
            (author :full-affirmative s29t)
            (author :full-affirmative s30b)
            (author :full-affirmative s30h)
            (author :full-affirmative s30l)
            (author :full-affirmative s31g)
            (author :full-affirmative s32m)
            (author :full-affirmative s32c)
            (author :full-affirmative s33g)
            (author :full-affirmative s34c)
            (author :full-affirmative s34w)
            (author :full-affirmative s34z)
            (author :full-affirmative s34m)
            (author :full-affirmative s35b)
            (author :full-affirmative s35c)
            (author :full-affirmative s36s)
            (author :full-affirmative s36w)
            (author :full-affirmative s37g)
            (author :full-affirmative s37q)
            (author :full-affirmative s39d)
            (author :full-affirmative s39g)
            (author :full-affirmative s40f)
            (author :full-affirmative s40d)
            (author :full-affirmative s41q)
            (author :full-affirmative s41b)
            (author :full-affirmative s42p)
            (author :full-affirmative s42w)
            (author :full-affirmative s43q)
            (author :full-affirmative s43c)
            (author :full-affirmative s43p)
            (author :full-affirmative s44s)
            (author :full-affirmative s44k)
            (author :full-affirmative s44m)
            (author :full-affirmative s45k)
            (author :full-affirmative s47y)
            (author :full-affirmative s48p)
            (author :full-affirmative s48g)
            (author :full-affirmative s49f)
            (author :full-affirmative s50j)
            (author :full-affirmative s50y)
            (author :full-affirmative s51p)
            (author :full-affirmative s51y)
            (author :full-affirmative s52s)
            (author :full-affirmative s52a2)
            (author :full-affirmative s53g)
            (author :full-affirmative s54g)
            (author :full-affirmative s54x)
            (author :full-affirmative s54z)
            (author :full-affirmative s54d)
            (author :full-affirmative s55g)
            (author :full-affirmative s55z)
            (author :full-affirmative s55b3)
            (author :full-affirmative s55r)
            (author :partial-negative s55c)
            (author :full-affirmative s56x)
            (author :full-affirmative s56z)
            (author :full-affirmative s57r)
            (author :full-affirmative s57jr)
            (author :full-affirmative s57zan)
            (author :full-affirmative s58x)
            (author :full-affirmative s58r)
            (author :full-negative s58q)
            (author :full-negative s59m))
    :coref ((s2bh :same-entity s3bh)
            (s2jo :same-entity s3q)
            (s3q :same-entity s5j)
            (s2g :same-entity s9g)
            (s9g :same-entity s9h)
            (s9g :same-entity s10g)
            (s10g :same-entity s10h)
            (s10h :same-entity s11c)
            (s13sl :same-entity s14h)
            (s14bh :same-entity s16bh)
            (s16g :same-entity s17g)
            (s17g :same-entity s18gl)
            (s18gl :same-entity s19gl)
            (s19gl :same-entity s20gl)
            (s20gl :same-entity s21ta)
            (s21jo :same-entity s22j)
            (s26bh :same-entity s27j)
            (s22bh :same-entity s23bh)
            (s23bh :same-entity s24bh)
            (s24bh :same-entity s25bh)
            (s25bh :same-entity s26ji)
            (s30bh :same-entity s33bh)
            (s34jo :same-entity s35b)
            (s36dv :same-entity s36r)
            (s41gg :same-entity s41bu)
            (s42dd2 :same-entity s42ddn)
            (s54tl :same-entity s54x)
            (s56rr :same-entity s56z)
            (s57zz :same-entity s58zz)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i4 / identity-91
        :ARG1 (s1s / show
            :name (s1n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :ARG2 (s1x2 / 集
            :part (s1x3 / 系列
                :part (s1s2 / show
                    :name (s1n3 / name
                        :op1 "异世"
                        :op2 "奇人")
                    :ARG1-of (s1i3 / identity-91
                        :ARG2 (s1x4 / 电视剧
                            :topic (s1x5 / 科幻)
                            :place (s1c / country
                                :name (s1n2 / name
                                    :op1 "英国")))
                        :aspect state))
                :ord (s1o / ordinal-entity
                    :value 3))
            :ord (s1o2 / ordinal-entity
                :value 5))
        :aspect state)
    :op2 (s1x / 播放-01
        :ARG0 (s1c2 / company
            :name (s1n4 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 s1s
        :aspect performance
        :temporal (s1d / date-entity
            :year 2007
            :month 4
            :day 28)))

# ::snt 2
# sentence level graph:
(s2h / have-91
    :ARG0 (s2i7 / individual-person
        :ARG0-of (s2x2 / 出演-00
            :ARG1 (s2i2 / individual-person
                :name (s2n5 / name
                    :op1 "格拉斯")
                :ARG1-of (s2i3 / identity-91
                    :ARG2 (s2x5 / 人
                        :mod (s2e / ethnic-group
                            :name (s2n / name
                                :op1 "戴"
                                :op2 "立克")))
                    :aspect state)
                :subtraction (s2a / and
                    :op1 (s2x8 / 博士
                        :ARG1-of (s2x9 / 饰演-01
                            :ARG0 (s2i6 / individual-person
                                :name (s2n4 / name
                                    :op1 "戴维"
                                    :op2 "·"
                                    :op3 "田纳特"))
                            :aspect performance))
                    :op2 (s2i4 / individual-person
                        :name (s2n3 / name
                            :op1 "马莎"
                            :op2 "·"
                            :op3 "琼斯")
                        :mod (s2x6 / 固有)
                        :ARG1-of (s2x7 / 扮演-01
                            :ARG0 (s2i5 / individual-person
                                :name (s2n2 / name
                                    :op1 "费马"
                                    :op2 "·"
                                    :op3 "阿吉曼"))
                            :aspect performance)))
                :ARG0-of (s2x12 / 出演-01
                    :aspect performance))
            :aspect performance))
    :ARG1 (s2x3 / 戏份
        :ARG0-of (s2x4 / 重-02
            :degree intensifier
            :aspect state))
    :mod (s2x / 也)
    :aspect state
    :topic (s2x11 / 演员))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 继承-01
        :ARG0 (s3x6 / 集
            :mod (s3x7 / 这))
        :ARG1 (s3s2 / show
            :name (s3n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "在"
                :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3x2 / 讲述-01
        :ARG0 s3x6
        :ARG1 (s3c / consecutive
            :op1 (s3x3 / 试图-01
                :ARG0 (s3e / ethnic-group
                    :name (s3n2 / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s3x4 / 改造-01
                    :ARG0 s3e
                    :ARG1 (s3x8 / 人类
                        :quant (s3x9 / 所有))
                    :ARG2 (s3x10 / 同类
                        :possessor s3e)
                    :aspect process
                    :medium (s3b / building
                        :name (s3n3 / name
                            :op1 "帝国大厦")))
                :aspect performance)
            :op2 (s3x5 / 阻止-02
                :ARG0 (s3x14 / 众人)
                :ARG1 (s3x12 / 阴谋)
                :mod (s3x11 / 成功)
                :reason (s3x13 / 合作-01
                    :ARG0 (s3a2 / and
                        :op1 (s3x15 / 博士)
                        :op2 (s3i4 / individual-person
                            :name (s3n4 / name
                                :op1 "琼斯")))
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-02
        :ARG0 (s4x3 / 集
            :mod (s4x4 / 这))
        :ARG1 (s4x5 / 人
            :quant 6970000
            :mod (s4x7 / 共))
        :ARG2 (s4x6 / 收看-01
            :aspect performance)
        :temporal (s4x2 / 最终)
        :aspect performance)
    :op2 (s4x8 / 为主-01
        :ARG0 (s4x9 / 评价)
        :ARG1 (s4x10 / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / 提到-01
    :ARG0 (s5x5 / 集
        :mod (s5x6 / 上))
    :ARG1 (s5x2 / 到-01
        :ARG0 (s5a / and
            :op1 (s5i3 / individual-person
                :name (s5n2 / name
                    :op1 "琼斯"))
            :op2 (s5x7 / 博士))
        :ARG1 (s5c / city
            :name (s5n3 / name
                :op1 "纽约")
            :temporal (s5d / date-entity
                :year 1930))
        :purpose (s5x3 / 见证-01
            :ARG0 s5a
            :ARG1 (s5x4 / 落成-01
                :ARG0 (s5b / building
                    :name (s5n4 / name
                        :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG2 (s6x / 出现-01
        :ARG0 (s6p / park
            :name (s6n / name
                :op1 "中央公园"))
        :ARG1 (s6x2 / 人口
            :ARG0-of (s6x3 / 失踪-01
                :aspect state)
            :quant (s6x4 / 大量))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 发现-01
    :ARG0 (s7x10 / 博士)
    :ARG1 (s7a / and
        :op1 (s7x4 / 余下-01
            :ARG0 (s7e / ethnic-group
                :name (s7n2 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s7x9 / 人
                :quant 4
                :ARG1-of (s7i4 / identity-91
                    :ARG2 (s7p / person
                        :refer-person 3rd
                        :refer-number plural)
                    :aspect state))
            :temporal (s7x6 / 后
                :op1 (s7s2 / show
                    :name (s7n3 / name
                        :op1 "背水一战")))
            :aspect performance)
        :op2 (s7x5 / 逃亡-01
            :ARG0 s7x9
            :ARG1 (s7x7 / 时代
                :mod (s7x8 / 这))
            :aspect performance))
    :temporal (s7x2 / 后
        :op1 (s7x3 / 查明-01
            :ARG0 s7x10
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x / 掳走-01
        :ARG0 (s8p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8x2 / 人类)
        :purpose (s8x8 / 壮大-01
            :ARG1 (s8x9 / 势力
                :mod s8p)
            :aspect process)
        :aspect performance)
    :op2 (s8x3 / 合成-01
        :ARG0 s8p
        :ARG1 (s8x4 / 人
            :ARG0-of (s8x5 / 具-01
                :ARG1 (s8x6 / 智慧)
                :aspect state))
        :result (s8x7 / 人
            :mod (s8e / ethnic-group
                :name (s8n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 改造-01
        :ARG0 (s9p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s9x2 / 人类
            :ord (s9o / ordinal-entity
                :value 1
                :unit (s9x3 / 名))
            :ARG1-of (s9i2 / identity-91
                :ARG0 (s9i3 / individual-person
                    :name (s9n / name
                        :op1 "格拉斯")
                    :ARG1-of (s9i4 / identity-91
                        :ARG0 (s9x4 / 富商)
                        :aspect state))
                :aspect state))
        :ARG2 (s9x5 / 人
            :mod (s9e / ethnic-group
                :name (s9n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance
        :mod (s9x8 / 成功))
    :op2 (s9x6 / 推举-01
        :ARG0 s9p
        :ARG1 s9x2
        :ARG2 (s9x7 / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 称-02
        :ARG0 (s10i2 / individual-person
            :name (s10n / name
                :op1 "格拉斯"))
        :ARG1 (s10x2 / 感觉-01
            :ARG0 s10i2
            :ARG1 (s10x3 / 体验
                :mod (s10x4 / 前所未有)
                :ARG1-of (s10i4 / identity-91
                    :ARG0 (s10x5 / 感情)
                    :aspect state)
                :possessor (s10e / ethnic-group
                    :name (s10n2 / name
                        :op1 "戴"
                        :op2 "立克")))
            :aspect performance
            :temporal (s10x15 / 后
                :op1 (s10x17 / 当上-01
                    :ARG0 s10i2
                    :ARG1 (s10x16 / 人
                        :mod s10e)
                    :aspect performance)))
        :aspect performance)
    :op2 (s10h / have-reason-91
        :ARG0 (s10x6 / 认为-01
            :ARG0 s10i2
            :ARG1 (s10x7 / 拥有-01
                :ARG0 (s10i3 / individual-person)
                :ARG1 (s10x8 / 感情)
                :purpose (s10x9 / 进步-01
                    :ARG0 s10e
                    :mod (s10x10 / 真正)
                    :aspect process)
                :aspect process)
            :aspect state)
        :ARG1 (s10x11 / 提倡-01
            :ARG0 s10i2
            :ARG1 (s10x13 / 合为-01
                :ARG0 s10i2
                :ARG1 (s10s2 / species
                    :quant 2
                    :ARG0-of (s10i5 / identity-91
                        :ARG1 (s10a2 / and
                            :op1 (s10x14 / 人类)
                            :op2 s10e)
                        :aspect state))
                :ARG2 (s10s3 / species
                    :quant 1)
                :aspect process)
            :mod (s10x12 / 极力)
            :aspect performance)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11x / 打算-01
    :ARG0 (s11p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s11x2 / 合成-01
        :ARG0 s11p
        :ARG1 (s11x3 / 人
            :example (s11a / and
                :op1 (s11i2 / individual-person
                    :name (s11n / name
                        :op1 "琼斯"))
                :op2 (s11x4 / 等)))
        :result (s11x5 / 人
            :mod (s11e / ethnic-group
                :name (s11n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect process)
    :purpose (s11t / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect endeavor)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 同意-01
        :ARG0 (s12x2 / 博士)
        :aspect performance
        :polarity -)
    :op2 (s12x3 / 协助-02
        :ARG0 s12x2
        :ARG1 (s12x5 / 人
            :quant (s12x6 / 众))
        :ARG2 (s12x4 / 逃走-01
            :ARG0 s12x5
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 回到-01
        :ARG1 (s13c2 / city-district
            :name (s13n / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect performance)
    :op2 (s13x2 / 告诉-01
        :ARG0 (s13a / and
            :op1 (s13x3 / 博士)
            :op2 (s13i3 / individual-person
                :name (s13n3 / name
                    :op1 "琼斯")))
        :ARG1 (s13x4 / 发动-01
            :ARG0 (s13e / ethnic-group
                :name (s13n4 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s13x5 / 袭击
                :quant 1
                :unit (s13x6 / 场))
            :aspect process)
        :ARG2 (s13i2 / individual-person
            :name (s13n2 / name
                :op1 "所罗门"))
        :aspect performance)
    :op3 (s13b / but-91
        :ARG2 (s13x7 / 认为-01
            :ARG0 (s13s / s13i2)
            :ARG1 (s13x8 / 可-02
                :ARG0 (s13x9 / 化解-01
                    :ARG1 (s13x10 / 危机
                        :mod (s13x11 / 这)
                        :unit (s13x12 / 场))
                    :manner (s13x13 / 谈判-01
                        :aspect process)
                    :aspect process)
                :aspect state))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14x / 杀害-01
        :ARG0 (s14e / ethnic-group
            :name (s14n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s14p / person
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s14x3 / 带到-01
        :ARG0 s14e
        :ARG1 (s14x6 / 博士)
        :ARG2 (s14x4 / 实验室
            :quant 1
            :unit (s14x5 / 个)
            :place (s14b / building
                :name (s14n2 / name
                    :op1 "帝国大厦")))
        :cause (s14x8 / 指令
            :possessor (s14i2 / individual-person
                :name (s14n4 / name
                    :op1 "格拉斯")))
        :aspect performance)
    :manner (s14x2 / 不料))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 继续-01
        :ARG0 (s15i2 / individual-person
            :name (s15n / name
                :op1 "格拉斯"))
        :ARG1 (s15x2 / 游说-01
            :ARG0 s15i2
            :ARG1 (s15x3 / 博士)
            :ARG2 (s15x4 / 计划
                :mod (s15x5 / 合成-01
                    :aspect process)
                :possessor s15i2)
            :aspect endeavor)
        :aspect endeavor)
    :op2 (s15x6 / 退而求其次-01
        :ARG0 s15i2
        :aspect performance)
    :op3 (s15c / consecutive
        :op1 (s15x7 / 到-01
            :ARG0 (s15a2 / and
                :op1 (s15p / person
                    :refer-person 3rd
                    :refer-number plural)
                :op2 (s15e / ethnic-group
                    :name (s15n2 / name
                        :op1 "戴"
                        :op2 "立克"
                        :op3 "人")))
            :ARG1 (s15x8 / 星球
                :mod (s15x9 / 新)
                :quant 1
                :unit (s15x10 / 个))
            :aspect activity)
        :op2 (s15x11 / 过-01
            :ARG1 (s15x13 / 新生)
            :mod (s15x12 / 重)
            :aspect process))
    :op4 (s15x14 / 改掉-00
        :ARG0 s15e
        :ARG1 (s15x15 / 惯性
            :mod (s15x16 / 入侵-01
                :aspect process)
            :mod (s15x17 / 杀戮-01
                :aspect process))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 同意-01
        :ARG0 (s16x3 / 博士)
        :aspect state)
    :op2 (s16x2 / 协助-02
        :ARG0 s16x3
        :ARG1 (s16i2 / individual-person
            :name (s16n / name
                :op1 "格拉斯"))
        :ARG2 (s16x4 / 注入-01
            :ARG0 s16x3
            :ARG1 (s16d / dna
                :possessor (s16e / ethnic-group
                    :name (s16n3 / name
                        :op1 "戴"
                        :op2 "立克")))
            :ARG2 (s16x5 / 人
                :mod (s16p / planet
                    :name (s16n2 / name
                        :op1 "地球"))
                :ARG0-of (s16x6 / 死-01
                    :mod (s16x7 / 已)
                    :aspect state))
            :ARG2-of (s16x8 / 成为-01
                :ARG0 s16x5
                :ARG1 (s16x9 / 人
                    :mod s16e)
                :aspect performance)
            :aspect performance)
        :aspect endeavor))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17i2 / implicit-argument)
    :op2 (s17h / have-reason-91
        :ARG1 (s17x / 解释-01
            :ARG0 (s17i3 / individual-person
                :name (s17n / name
                    :op1 "格拉斯"))
            :ARG3 (s17x2 / 需要-03
                :ARG0 (s17x3 / 工程
                    :mod (s17x4 / 基因))
                :aspect state))
        :ARG2 (s17a2 / and
            :op1 (s17x5 / 建立-01
                :ARG0 (s17p / person
                    :refer-person 3rd
                    :refer-number plural
                    :ARG0-of (s17x23 / 以-01
                        :ARG1 (s17x24 / 身份
                            :ARG1-of (s17i4 / identity-91
                                :ARG2 (s17x25 / 业主)))
                        :aspect state))
                :ARG1 (s17b / building
                    :name (s17n3 / name
                        :op1 "帝国大厦"))
                :ARG2 (s17c / city
                    :name (s17n2 / name
                        :op1 "纽约市"))
                :aspect performance)
            :op2 (s17x6 / 安装-01
                :ARG0 s17p
                :ARG1 (s17x7 / 接收器
                    :mod (s17x8 / 特别)
                    :quant 1
                    :unit (s17x10 / 个))
                :ARG2 (s17x9 / 天台)
                :aspect performance)
            :purpose (s17x11 / 待-01
                :ARG1 (s17x12 / 时
                    :temporal-of (s17x13 / 活跃-01
                        :ARG1 (s17x14 / 耀斑)
                        :degree intensifier
                        :aspect state))
                :aspect process)
            :ARG0-of (s17x15 / 即-02
                :ARG1 (s17x16 / 变成-01
                    :ARG1 (s17x17 / 人类
                        :mod (s17x18 / 这些))
                    :ARG2 (s17x19 / 人
                        :mod (s17e / ethnic-group
                            :name (s17n4 / name
                                :op1 "戴"
                                :op2 "立克")))
                    :temporal (s17x20 / 后
                        :op1 (s17t / temporal-quantity
                            :quant (s17x21 / 十多)
                            :unit (s17x22 / 分钟)))
                    :aspect process)
                :aspect state))))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 完成-01
        :ARG0 (s18x4 / 工程
            :mod (s18x5 / 基因))
        :mod (s18x6 / 已)
        :temporal (s18x7 / 时
            :mod (s18x8 / 这)))
    :op2 (s18x2 / 等待-01
        :ARG0 (s18x11 / 人
            :refer-number plural)
        :ARG1 (s18x9 / 来临-01
            :ARG0 (s18x10 / 耀斑))
        :temporal (s18x15 / 正在))
    :op3 (s18x3 / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "格拉斯"))
        :ARG1 (s18x13 / 异常-01
            :ARG0 (s18x14 / 基因))
        :manner (s18x12 / 忽然)))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19i3 / implicit-predicate)
    :ARG2 (s19h2 / have-reason-91
        :ARG1 (s19x / 動手脚-00
            :ARG1 (s19x4 / 工程)
            :aspect performance
            :cause-of (s19x2 / 变成-01
                :ARG0 (s19x3 / 人类)
                :aspect process))
        :ARG2 (s19a / and
            :op1 (s19x12 / 怀疑-01
                :ARG0 (s19x13 / 其余
                    :part (s19e2 / ethnic-group
                        :name (s19n2 / name
                            :op1 "戴"
                            :op2 "立克")))
                :ARG1 (s19i2 / individual-person
                    :name (s19n / name
                        :op1 "格拉斯"))
                :aspect state)
            :op2 (s19x8 / 认为-01
                :ARG0 (s19e / ethnic-group)
                :ARG1 (s19h3 / have-mod-91
                    :ARG0 (s19x11 / 态度)
                    :ARG1 (s19x9 / 软
                        :mod (s19x10 / 偏))
                    :aspect state)
                :aspect state)
            :op3 (s19x5 / 格格不入-01
                :ARG0 (s19a2 / and
                    :op1 (s19x6 / 作风
                        :temporal (s19x7 / 过去)))
                :aspect state))))

# ::snt 20
# sentence level graph:
(s20x / 制伏-00
    :ARG0 (s20p / person
        :refer-number plural
        :refer-person 3rd)
    :ARG1 (s20i2 / individual-person
        :name (s20n / name
            :op1 "格拉斯"))
    :temporal (s20x2 / 同时)
    :mod (s20x3 / 还)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21c / contrast-91
    :ARG2 (s21c2 / consecutive
        :op1 (s21x3 / 明白-01
            :ARG0 (s21i3 / individual-person
                :name (s21n4 / name
                    :op1 "琼斯"))
            :ARG1 (s21x5 / 指示-02
                :ARG0 (s21x6 / 博士)
                :aspect performance
                :place (s21c3 / city-district
                    :name (s21n3 / name
                        :op1 "胡佛"
                        :op2 "村")))
            :aspect state
            :temporal (s21x4 / 终于))
        :op2 (s21x / 走到-01
            :ARG0 (s21a / and
                :op1 (s21i2 / individual-person
                    :name (s21n2 / name
                        :op1 "塔罗"
                        :op2 "拉")))
            :ARG1 (s21x2 / 天台
                :place (s21b / building
                    :name (s21n / name
                        :op1 "帝国大厦")))
            :aspect performance)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 赶到-01
        :ARG0 (s22x6 / 博士)
        :ARG1 (s22x9 / 天台)
        :temporal (s22x7 / 时
            :mod (s22x14 / 这))
        :mod (s22x8 / 也)
        :aspect performance)
    :op2 (s22x2 / 试图-01
        :ARG0 s22x6
        :ARG1 (s22x10 / 拆走
            :ARG0 s22x6
            :ARG1 (s22x11 / 接收器
                :mod (s22x12 / 那))
            :aspect process)
        :aspect performance)
    :op3 (s22x3 / 成功-01
        :ARG0 s22x10
        :aspect performance
        :polarity -)
    :op4 (s22x4 / 击-01
        :ARG0 (s22x5 / 闪电)
        :ARG1 s22x6
        :result (s22x13 / 昏倒-01
            :ARG0 s22x6
            :aspect state)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23c / consecutive
    :op1 (s23x / 派出-01
        :ARG0 (s23e / ethnic-group
            :name (s23n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s23x3 / 奴隶
            :mod (s23x4 / 猪))
        :ARG1 (s23x5 / 试图-01
            :ARG0 s23x3
            :ARG1 (s23x6 / 杀掉-01
                :ARG0 s23x3
                :ARG1 (s23x7 / 博士)
                :aspect process)
            :aspect endeavor)
        :temporal (s23x8 / 此时)
        :aspect performance)
    :op2 (s23x2 / 幸免于难-01
        :ARG0 s23x7
        :reason (s23a / and
            :op1 (s23x9 / 出手-01
                :ARG0 (s23i3 / individual-person
                    :name (s23n2 / name
                        :op1 "琼斯"))
                :aspect performance)
            :op2 (s23x10 / 相救-00
                :ARG0 s23i3
                :aspect performance))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24c / consecutive
    :op1 (s24x / 醒来-01
        :ARG0 (s24x3 / 博士)
        :temporal (s24x4 / 后
            :ARG0 (s24x5 / 不久))
        :aspect state)
    :op2 (s24x2 / 意识-01
        :ARG0 s24x3
        :ARG1 (s24x6 / 改造-01
            :ARG1 (s24x7 / 人们)
            :ARG2 (s24e / ethnic-group
                :name (s24n / name
                    :op1 "戴"
                    :op2 "立克"))
            :mod (s24x8 / 已))))

# ::snt 25
# sentence level graph:
(s25h / have-reason-91
    :ARG0 (s25x / 深信-01
        :ARG0 (s25x3 / 博士)
        :ARG1 (s25x4 / 改造-01
            :ARG0 (s25e / ethnic-group
                :name (s25n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s25x5 / 人类
                :quant (s25x6 / 更多))
            :aspect process)
        :aspect state)
    :ARG1 (s25x2 / 诱使-00
        :ARG0 s25x3
        :ARG1 (s25e2 / ethnic-group
            :name (s25n2 / name
                :op1 "戴"
                :op2 "立克"))
        :ARG2 (s25x7 / 来到-01
            :ARG0 s25e2
            :ARG1 (s25x8 / 剧院
                :place-of (s25x9 / 工作-01
                    :ARG0 (s25i2 / individual-person
                        :name (s25n3 / name
                            :op1 "塔罗"
                            :op2 "拉"))
                    :aspect habitual))
            :aspect performance)
        :aspect endeavor))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 试图-01
        :ARG0 (s26e / ethnic-group
            :name (s26n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s26x3 / 杀死-01
            :ARG0 s26e
            :ARG1 (s26x4 / 博士))
        :temporal (s26x5 / 后
            :op1 (s26x6 / 发现-01
                :ARG0 s26e
                :ARG1 (s26x7 / 踪影
                    :possessor s26x4))))
    :op2 (s26x2 / 舍身取命-00
        :ARG0 (s26i2 / individual-person
            :name (s26n2 / name
                :op1 "格拉斯")))
    :op3 (s26x8 / 救-01
        :ARG0 s26i2
        :ARG1 s26x4
        :frequency (s26r / rate-entity-91
            :ARG1 1)))

# ::snt 27
# sentence level graph:
(s27b / but-91
    :ARG0 (s27c / consecutive
        :op1 (s27x / 见-01
            :ARG0 (s27e / ethnic-group
                :name (s27n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s27x2 / 此)
            :aspect state)
        :op2 (s27x3 / 令-01
            :ARG0 s27e
            :ARG1 (s27e2 / ethnic-group
                :name (s27n2 / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s27x6 / 改造-01
                    :temporal (s27x7 / 刚)
                    :aspect performance))
            :ARG2 (s27x4 / 攻击-01
                :ARG0 s27e2
                :ARG1 (s27x5 / 博士)
                :aspect process)
            :aspect endeavor))
    :ARG1 (s27x8 / 开火-01
        :ARG0 s27e2
        :ARG1 s27e
        :substitute (s27x9 / 服从-01
            :ARG0 s27e2
            :ARG1 (s27x10 / 指令)
            :aspect performance
            :polarity -)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28h / have-reason-91
    :ARG2 (s28x / 加入-02
        :ARG0 (s28x12 / 博士)
        :ARG2 (s28x9 / 基因
            :part-of (s28x10 / 领主
                :mod (s28x11 / 时间)))
        :aspect performance
        :causer (s28h2 / have-91
            :ARG0 (s28e / ethnic-group
                :name (s28n / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s28x4 / 改造-01
                    :aspect performance))
            :ARG1 (s28x2 / 意识
                :mod (s28x3 / 反抗-01
                    :aspect habitual))
            :aspect state)
        :temporal (s28x5 / 协助-02
            :ARG1 (s28i2 / individual-person
                :name (s28n2 / name
                    :op1 "格拉斯"))
            :ARG2 (s28x6 / 进入-01
                :ARG1 (s28x7 / 工程
                    :mod (s28x8 / 基因)))
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 不敌-01
        :ARG0 (s29e / ethnic-group
            :name (s29n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s29x4 / 袭击
            :mod (s29x5 / 火力)
            :mod (s29x6 / 强劲))
        :aspect state)
    :op2 (s29x2 / 全军覆没-01
        :mod (s29x7 / 几乎)
        :aspect state)
    :op3 (s29x3 / 决定-01
        :ARG0 (s29x12 / 台
            :quant 1
            :ARG0-of (s29x13 / 硕果仅存-01
                :aspect state))
        :ARG1 (s29x8 / 逃到-01
            :ARG1 (s29x9 / 时空
                :mod (s29x10 / 别)
                :quant 1
                :unit (s29x11 / 个))
            :aspect process)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30c / consecutive
    :op1 (s30x / 道别-01
        :ARG0 (s30a2 / and
            :op1 (s30x6 / 博士)
            :op2 (s30i3 / individual-person
                :name (s30n2 / name
                    :op1 "钟斯")))
        :ARG1 (s30x4 / 人
            :example (s30a / and
                :op1 (s30i2 / individual-person
                    :name (s30n / name
                        :op1 "培"
                        :op2 "罗拉"))
                :op2 (s30x5 / 等)))
        :aspect performance)
    :op2 (s30x2 / 回到-01
        :ARG0 s30a2
        :ARG1 (s30x7 / 底部
            :part-of (s30w / work-of-art
                :name (s30n4 / name
                    :op1 "自由"
                    :op2 "神像")))
        :aspect performance)
    :op3 (s30x3 / 乘坐-01
        :ARG0 s30a2
        :ARG1 (s30s / ship
            :name (s30n3 / name
                :op1 "TARDIS"))
        :aspect state)
    :op4 (s30x9 / 离开-01
        :ARG0 s30a2
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i2 / identity-91
        :ARG1 (s31x / 集
            :mod (s31x2 / 这))
        :ARG2 (s31x3 / 改造-01
            :ARG0 (s31e / ethnic-group
                :name (s31n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s31x4 / 人类)
            :ARG2 (s31x5 / 同类
                :possessor s31e)
            :ord (s31o / ordinal-entity
                :value 1
                :unit (s31x6 / 次))
            :aspect performance)
        :aspect state
        :polarity -)
    :op2 (s31h2 / have-91
        :ARG0 s31e
        :ARG1 (s31x7 / 计划
            :mod (s31x8 / 此))
        :mod (s31x9 / 就)
        :aspect state
        :place (s31s / show
            :name (s31n2 / name
                :op1 "背水一战"))))

# ::snt 32
# sentence level graph:
(s32x / 目睹-01
    :ARG1 (s32x2 / 成为-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "克拉拉"
                :op2 "·"
                :op3 "奥"
                :op4 "斯瓦尔德")
            :ARG1-of (s32i3 / identity-91
                :ARG2 (s32x3 / 女子
                    :mod (s32x4 / 神秘))
                :aspect state))
        :ARG1 (s32e / ethnic-group
            :name (s32n2 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect performance)
    :mod (s32x5 / 亲眼)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33i2 / identity-91
        :ARG1 (s33x2 / 集
            :mod (s33x3 / 这))
        :ARG2 (s33x4 / 剧集
            :part-of (s33s2 / show
                :name (s33n4 / name
                    :op1 (s33x14 / 异世)
                    :op2 (s33x13 / 奇人))
                :ord (s33o / ordinal-entity
                    :unit (s33x6 / 部)
                    :value 1)
                :ARG0-of (s33x11 / 为-02
                    :ARG1 (s33x12 / 背景)
                    :ARG2 (s33b / building
                        :name (s33n / name
                            :op1 "帝国大厦"))
                    :aspect state)))
        :aspect state
        :polarity -)
    :op2 (s33x / 到-01
        :ARG1 (s33x7 / 这儿)
        :mod (s33x8 / 就)
        :temporal (s33s / show
            :name (s33n2 / name
                :op1 "追捕")
            :temporal (s33d / date-entity
                :year 1966))
        :mod (s33x9 / 早)
        :aspect performance)
    :op3 (s33i3 / identity-91
        :ARG1 (s33x10 / 对手
            :possessor (s33p / person
                :refer-number singular
                :refer-person 3rd))
        :ARG2 (s33e / ethnic-group
            :name (s33n3 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 问-01
        :ARG0 s34i2
        :ARG1 (s34x5 / 认识-01
            :ARG0 s34i3
            :ARG1 (s34x6 / 博士)
            :manner (s34u / umr-unknown)
            :aspect state)
        :ARG2 s34i3
        :temporal (s34x3 / 时
            :op1 (s34x4 / 闲聊-01
                :ARG0 (s34a / and
                    :op1 (s34i2 / individual-person
                        :name (s34n / name
                            :op1 "塔罗拉"))
                    :op2 (s34i3 / individual-person
                        :name (s34n2 / name
                            :op1 "琼斯")))
                :aspect activity))
        :aspect performance)
    :op2 (s34x2 / 指-02
        :ARG0 s34i3
        :ARG1 (s34x7 / 相识-01
            :ARG0 (s34a2 / and
                :op1 s34i3
                :op2 s34x6)
            :place (s34x8 / 医院)
            :ARG1-of (s34i4 / identity-91
                :ARG2 (s34x9 / 事
                    :ARG1-of (s34i5 / identity-91
                        :ARG2 (s34x10 / 相遇-01
                            :ARG0 (s34x11 / 人
                                :quant 2)
                            :ord (s34o / ordinal-entity
                                :value 1
                                :unit (s34x12 / 次))
                            :temporal (s34s / show
                                :name (s34n3 / name
                                    :op1 "史密斯"
                                    :op2 "与"
                                    :op3 "琼斯"))
                            :aspect state))))
            :aspect performance)
        :aspect state))

# ::snt 35
# sentence level graph:
(s35b / but-91
    :ARG1 (s35x / 编写-01
        :ARG0 (s35i2 / individual-person
            :name (s35n / name
                :op1 "史蒂芬"
                :op2 "·"
                :op3 "莫法特"))
        :ARG1 (s35x2 / 剧本
            :part-of (s35s / show
                :name (s35n2 / name
                    :op1 "戴"
                    :op2 "立克"
                    :op3 "的"
                    :op4 "进化")))
        :aspect performance
        :mod (s35x12 / 原本))
    :ARG2 (s35h / have-reason-91
        :ARG0 (s35x3 / 出任-01
            :ARG0 s35i2
            :ARG1 (s35x10 / 编剧-00
                :ARG1 (s35s2 / show
                    :name (s35n3 / name
                        :op1 "眨眼"))
                :aspect habitual)
            :temporal (s35x11 / 后来)
            :aspect state)
        :ARG1 (s35x4 / 交由-01
            :ARG2 (s35x5 / 负责-01
                :ARG1 (s35x6 / 剧本
                    :part-of (s35x7 / 集
                        :mod (s35x8 / 这)))
                :aspect state)
            :mod (s35x9 / 才)
            :aspect performance)
        :aspect state))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 安排-01
        :ARG1 (s36x2 / 设在-01
            :ARG1 (s36x3 / 背景
                :possessor (s36x4 / 集
                    :mod (s36x5 / 这)))
            :ARG2 (s36d / date-entity
                :year 1930)
            :aspect state)
        :manner (s36x6 / 特意)
        :aspect performance)
    :op2 (s36h / have-reason-91
        :ARG0 (s36x7 / 认为-01
            :ARG0 (s36i2 / individual-person
                :name (s36n / name
                    :op1 "戴维斯"))
            :ARG1 (s36x8 / 侧重-01
                :ARG1 (s36x9 / 系列
                    :quant 2
                    :unit (s36x10 / 个))
                :ARG2 (s36a2 / and
                    :op1 (s36x11 / 当代)
                    :op2 (s36x12 / 未来))
                :aspect state
                :mod (s36x18 / 过于))
            :aspect state)
        :ARG1 (s36x13 / 认为-01
            :ARG0 s36i2
            :ARG1 (s36x14 / 吸引-01
                :ARG0 (s36x17 / 剧集)
                :ARG1 (s36x15 / 目光
                    :possessor (s36x16 / 观众))
                :aspect state)
            :aspect state)
        :aspect state))

# ::snt 37
# sentence level graph:
(s37x / 观看-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "雷娜"))
    :ARG1 (s37x3 / 电影
        :mod (s37x4 / 怪兽)
        :temporal (s37x5 / 旧时)
        :quant (s37x6 / 一些)
        :ARG0-of (s37x7 / 包括-01
            :ARG1 (s37w / work-of-art
                :name (s37n2 / name
                    :op1 "科学"
                    :op2 "怪人")
                :ARG1-of (s37x8 / 上映-01
                    :temporal (s37d / date-entity
                        :year 1931)
                    :aspect performance))
            :aspect state))
    :reason (s37t / thing
        :refer-person 3rd
        :refer-number singular)
    :manner (s37x2 / 特意)
    :aspect habitual
    :cause-of (s37x9 / 为-02
        :ARG0 s37i2
        :ARG1 (s37x10 / 背景
            :mod (s37x11 / 时代)
            :possessor (s37x14 / 集
                :mod (s37x15 / 这)))
        :ARG2 (s37d2 / date-entity
            :era (s37x12 / 大萧条))
        :temporal (s37x13 / 最终)
        :aspect state))

# ::snt 38
# sentence level graph:
(s38h / have-91
    :ARG0 (s38a / and
        :op1 (s38x3 / 稿
            :part-of (s38x5 / 集
                :mod (s38x6 / 这))
            :ord (s38o / ordinal-entity
                :value 1))
        :op2 (s38x7 / 剧本
            :mod (s38x8 / 最终)))
    :ARG1 (s38x / 出入
        :quant (s38x2 / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39i2 / implicit-argument
    :example (s39h / have-reason-91
        :ARG1 (s39b / but-91
            :ARG1 (s39x / 打算-01
                :ARG0 (s39i3 / individual-person
                    :name (s39n / name
                        :op1 "雷娜"))
                :ARG1 (s39x2 / 设在-01
                    :ARG0 s39i3
                    :ARG1 (s39x3 / 背景)
                    :ARG2 (s39x4 / 内
                        :op1 (s39x5 / 酒吧))
                    :aspect state)
                :aspect state)
            :ARG2 (s39x19 / 认为-01
                :ARG0 (s39i6 / individual-person
                    :name (s39n4 / name
                        :op1 "拉塞尔"
                        :op2 "·"
                        :op3 "T"
                        :op4 "·"
                        :op5 "戴维斯")
                    :ARG0-of (s39i7 / identity-91
                        :ARG1 (s39a4 / and
                            :op1 (s39x28 / 制作人
                                :place (s39x29 / 剧集)
                                :mod (s39x30 / 执行-01
                                    :aspect habitual))
                            :op2 (s39x26 / 编剧
                                :mod (s39x27 / 总)))
                        :aspect state))
                :ARG1 (s39x20 / 相符-01
                    :ARG0 (s39a3 / and
                        :op1 (s39x22 / 风格
                            :manner-of (s39x23 / 爵士乐
                                :ARG1-of (s39x24 / 播出-01
                                    :ARG0 (s39x25 / 酒吧)
                                    :aspect habitual)))
                        :op2 (s39x21 / 剧情))
                    :polarity -
                    :aspect state)
                :aspect state))
        :ARG2 (s39x6 / 改为-01
            :ARG0 s39i3
            :ARG1 s39x4
            :ARG2 (s39c / city-district
                :name (s39n2 / name
                    :op1 "胡佛"
                    :op2 "村")))
        :aspect performance))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40i4 / implicit-predicate)
    :op2 (s40x / 删除-01
        :ARG1 (s40x2 / 情节
            :ARG0-of (s40x3 / 发现-01
                :ARG0 (s40i3 / individual-person
                    :name (s40n3 / name
                        :op1 "塔罗拉"))
                :ARG1 (s40x9 / 笼子)
                :aspect performance
                :place (s40b / building
                    :name (s40n2 / name
                        :op1 "帝国大厦")
                    :ARG2-of (s40x4 / 装满-01
                        :ARG1 (s40x5 / 失败品
                            :ARG1-of (s40x6 / 实验-01
                                :aspect performance
                                :ARG0-of (s40i2 / identity-91
                                    :ARG1 (s40x7 / 改造-01
                                        :ARG2 (s40x8 / 人
                                            :mod (s40e / ethnic-group
                                                :name (s40n / name
                                                    :op1 "戴"
                                                    :op2 "立克")))
                                        :aspect performance))))
                        :aspect state))))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41x / 取景-01
        :ARG1 (s41c / city
            :name (s41n / name
                :op1 "纽约"))
        :aspect habitual)
    :op2 (s41i2 / implicit-predicate
        :ARG1 (s41x2 / 镜头
            :quant (s41x3 / 大部份)
            :part-of (s41x4 / 集
                :mod (s41x5 / 这))
            :ARG0-of (s41x6 / 包括-01
                :ARG1 (s41a2 / and
                    :op1 (s41p / park
                        :name (s41n2 / name
                            :op1 "中央公园"))
                    :op2 (s41b / building
                        :name (s41n3 / name
                            :op1 "帝国大厦"))
                    :op3 (s41w / work-of-art
                        :name (s41n4 / name
                            :op1 "自由"
                            :op2 "神像")))
                :aspect state))))

# ::snt 42
# sentence level graph:
(s42b / but-91
    :ARG0 (s42x / 众多-01
        :ARG0 (s42x2 / 地点
            :place-of (s42x3 / 拍摄-01
                :aspect habitual))
        :aspect state)
    :ARG1 (s42x4 / 完成-01
        :ARG0 (s42i2 / individual-person
            :name (s42n / name
                :op1 "占士"
                :op2 "·"
                :op3 "史唐")
            :ARG1-of (s42i3 / identity-91
                :ARG2 (s42x10 / 导演)
                :aspect state))
        :ARG1 (s42x7 / 拍摄-01
            :aspect habitual
            :quant (s42x8 / 所有)
            :place (s42x9 / 外景))
        :duration (s42t / temporal-quantity
            :mod (s42x5 / 只)
            :unit (s42x6 / 天)
            :quant 3)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43a2 / and
        :op1 (s43x / 取景-01
            :ARG1 (s43c / country
                :name (s43n / name
                    :op1 "英国"))
            :aspect habitual)
        :op2 (s43i2 / implicit-predicate
            :ARG1 (s43x8 / 其余
                :part (s43x9 / 镜头))))
    :op2 (s43x2 / 充当-01
        :ARG1 (s43p / park
            :name (s43n2 / name
                :op1 "布特"
                :op2 "公园")
            :ARG0-of (s43x3 / 位于-01
                :ARG1 (s43c3 / city
                    :name (s43n4 / name
                        :op1 "卡迪夫"))
                :aspect state))
        :ARG2 (s43c2 / city-district
            :name (s43n3 / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect state)
    :op3 (s43x4 / 拍摄-01
        :ARG1 (s43x5 / 剧院)
        :place (s43c4 / city
            :name (s43n5 / name
                :op1 "朗达卡嫩塔夫"))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44b / but-91
    :ARG1 (s44x / 拍摄-01
        :ARG1 (s44x2 / 实景
            :part-of (s44x3 / 集
                :mod (s44x4 / 这)))
        :place (s44c / country
            :name (s44n / name
                :op1 "美国"))
        :aspect habitual)
    :ARG2 (s44x5 / 修改-01
        :ARG1 (s44x6 / 距离
            :ARG0-of (s44i2 / identity-91
                :ARG1 (s44x10 / 之间
                    :op1 (s44x11 / 地标
                        :quant (s44x12 / 一些)))
                :aspect state))
        :reason (s44x7 / 考虑-01
            :ARG1 (s44x8 / 需要-01
                :ARG1 (s44x9 / 剧情)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 45
# sentence level graph:
(s45i2 / implicit-argument
    :example (s45a / and
        :op1 (s45h / have-reason-91
            :ARG1 (s45a2 / and
                :op1 (s45x / 看到-01
                    :ARG1 (s45x2 / 正面
                        :part-of (s45b / building
                            :name (s45n / name
                                :op1 "帝国大厦")))
                    :place (s45c / city-district
                        :name (s45n2 / name
                            :op1 "胡佛"
                            :op2 "村"))
                    :place (s45x3 / 中
                        :op1 (s45x4 / 剧))
                    :aspect state)
                :op2 (s45b2 / but-91
                    :ARG2 (s45x5 / 距离-01
                        :ARG0 (s45a3 / and
                            :op1 (s45p / park
                                :name (s45n3 / name
                                    :op1 "中央公园"))
                            :op2 s45b)
                        :ARG1 (s45x6 / 左右
                            :op1 (s45d / distance-quantity
                                :value 2
                                :unit (s45x7 / 公里)))
                        :mod (s45x11 / 事实上)
                        :aspect state)))
            :ARG2 (s45x8 / 错-01
                :ARG0 (s45x9 / 设定
                    :mod (s45x10 / 这))
                :aspect state)
            :aspect state)))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46i2 / implicit-predicate)
    :op2 (s46b / but-91
        :ARG1 (s46x / 有限-01
            :ARG1 (s46x2 / 距离-01
                :ARG0 (s46a2 / and
                    :op1 (s46w / work-of-art
                        :name (s46n / name
                            :op1 "自由"
                            :op2 "神像")
                        :place (s46x6 / 剧中))
                    :op2 (s46b2 / building
                        :name (s46n2 / name
                            :op1 "帝国大厦")))
                :aspect state)
            :aspect state
            :mod (s46x7 / 相当))
        :ARG2 (s46x3 / 距离-01
            :ARG1 (s46x5 / 两者)
            :ARG2 (s46d / distance-quantity
                :unit (s46x4 / 公里)
                :value 8)
            :aspect state
            :mod (s46x8 / 事实上))))

# ::snt 47
# sentence level graph:
(s47x / 遇到-01
    :ARG1 (s47x2 / 障碍
        :quant (s47x3 / 一些))
    :duration (s47x4 / 拍摄-01
        :ARG1 (s47x5 / 集
            :mod (s47x6 / 这))
        :aspect performance)
    :aspect state)

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48e / exist-91
        :ARG1 (s48x2 / 问题
            :ARG1-of (s48i2 / identity-91
                :ARG2 (s48b / but-91
                    :ARG1 (s48x9 / 打算-01
                        :ARG0 (s48i3 / individual-person
                            :name (s48n4 / name
                                :op1 "雷娜"))
                        :ARG1 (s48x11 / 停泊-01
                            :ARG0 (s48s / ship
                                :name (s48n3 / name
                                    :op1 "TARDIS"))
                            :ARG1 (s48x12 / 屋顶
                                :part-of (s48t / theater
                                    :name (s48n2 / name
                                        :op1 "百老汇"
                                        :op2 "剧院")))
                            :aspect process)
                        :aspect state
                        :mod (s48x10 / 原先))
                    :ARG2 (s48x3 / 改-01
                        :ARG1 (s48x8 / 地点)
                        :ARG2 (s48x7 / 下
                            :op1 (s48w / work-of-art
                                :name (s48n / name
                                    :op1 "自由"
                                    :op2 "神像")))
                        :aspect performance
                        :reason (s48x4 / 考虑-01
                            :ARG1 (s48x5 / 有限-01
                                :ARG0 (s48x6 / 资金)
                                :aspect state)
                            :aspect state)))
                :aspect state)
            :topic (s48x13 / 经费))
        :aspect state))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / implicit-predicate)
    :op2 (s49e / exist-91
        :ARG1 (s49x2 / 问题
            :ARG1-of (s49i3 / identity-91
                :ARG2 (s49x3 / 发现-01
                    :ARG0 (s49x12 / 剧组)
                    :ARG1 (s49x9 / 准备-01
                        :ARG1 (s49x10 / 手套
                            :possessor (s49i4 / individual-person
                                :name (s49n / name
                                    :op1 "格拉斯"))
                            :mod (s49x11 / 特制))
                        :aspect performance)
                    :aspect state
                    :temporal (s49x4 / 直到
                        :op1 (s49t / temporal-quantity
                            :mod (s49x5 / 前
                                :op1 (s49x6 / 拍摄-01))
                            :unit (s49x7 / 刻)
                            :value 1))
                    :mod (s49x8 / 才))
                :aspect state)
            :topic (s49x13 / 道具))
        :aspect state))

# ::snt 50
# sentence level graph:
(s50x / 要求-01
    :ARG0 (s50x2 / 剧组)
    :ARG1 (s50x3 / 演员)
    :ARG2 (s50x4 / 戴上-01
        :ARG0 s50x3
        :ARG1 (s50x5 / 手套
            :material (s50x6 / 皮制)
            :ARG1-of (s50x7 / 专用-01
                :ARG2 (s50x8 / 烧焊)
                :aspect state))
        :aspect process)
    :purpose (s50x9 / 解决-01
        :ARG1 (s50x10 / 问题
            :mod (s50x11 / 这))
        :aspect process)
    :aspect state
    :mod (s50x12 / 只能))

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51x / 难题
        :mod (s51x2 / 拍摄-01
            :aspect habitual)
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x3 / 被迫-01
                :ARG1 (s51x4 / 延迟-01
                    :ARG0 (s51x5 / 拍摄-01
                        :ARG1 (s51x6 / 幕
                            :quant 1
                            :mod (s51x7 / 其中)
                            :place (s51p / park
                                :name (s51n / name
                                    :op1 "中央公园")))
                        :aspect habitual)
                    :aspect state)
                :reason (s51x8 / 不足-01
                    :ARG0 (s51x9 / 光线)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x / 首播-01
        :ARG0 (s52c / company
            :name (s52n2 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 (s52s / show
            :name (s52n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :temporal (s52d / date-entity
            :year 2007
            :month 4
            :day 28)
        :aspect performance)
    :op2 (s52x2 / 吸引-02
        :ARG0 s52s
        :ARG1 (s52x3 / 人
            :quant 6970000)
        :ARG2 (s52x5 / 收看-01
            :aspect performance)
        :mod (s52x4 / 共)
        :aspect performance)
    :op3 (s52x6 / 名列-01
        :ARG0 s52s
        :ARG1 (s52o / ordinal-entity
            :value 7)
        :place (s52x7 / 排行榜
            :mod (s52x8 / 收视)
            :temporal (s52x9 / 星期
                :mod (s52x10 / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53i2 / identity-91
        :ARG1 (s53x6 / 得分-00
            :ARG0 (s53x7 / 集
                :mod (s53x8 / 这))
            :aspect performance)
        :ARG2 (s53s / score-entity
            :value 85
            :unit (s53x9 / 分))
        :aspect state)
    :op2 (s53x / 满意-01
        :ARG0 (s53x2 / 影评人)
        :ARG1 s53x7
        :mod (s53x5 / 大致)
        :aspect state)
    :topic (s53x3 / 指数
        :degree-of (s53x4 / 欣赏-01
            :aspect habitual)))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x16 / 给-01
        :ARG0 (s54i5 / individual-person
            :name (s54n4 / name
                :op1 "特"
                :op2 "拉维斯"
                :op3 "·"
                :op4 "费科")
            :ARG0-of (s54h2 / have-org-role-91
                :ARG1 (s54c / company
                    :name (s54n5 / name
                        :op1 "IGN"))))
        :ARG1 (s54x18 / 集
            :mod (s54x19 / 这))
        :ARG2 (s54s / score-on-scale-91
            :ARG1 6.7
            :ARG3 10
            :ARG1-of (s54h3 / have-mod-91
                :ARG2 (s54x20 / 不过不失)
                :aspect state))
        :aspect performance)
    :op2 (s54x / 欣赏-01
        :ARG0 s54i5
        :ARG1 (s54a2 / and
            :op1 (s54x2 / 反应-01
                :ARG0 (s54x3 / 化学)
                :ARG1 (s54a3 / and
                    :op1 (s54i2 / individual-person
                        :name (s54n / name
                            :op1 "田纳特"))
                    :op2 (s54i3 / individual-person
                        :name (s54n2 / name
                            :op1 "阿吉曼")))
                :aspect performance)
            :op2 (s54x4 / 化妆-01
                :ARG1 (s54x5 / 奴隶
                    :mod (s54x6 / 猪))
                :aspect performance)
            :op3 (s54x7 / 人性化
                :mod (s54e / ethnic-group
                    :name (s54n3 / name
                        :op1 "戴"
                        :op2 "立克"))))
        :aspect state)
    :op3 (s54b / but-91
        :ARG2 (s54x8 / 直言-01
            :ARG0 s54i5
            :ARG1 (s54h / have-91
                :ARG0 s54x18
                :ARG1 (s54x12 / 地方
                    :mod (s54x13 / 合理
                        :polarity -)
                    :quant (s54x14 / 太多))
                :cause-of (s54x15 / 大打折扣-01
                    :ARG0 s54x18
                    :aspect performance)
                :aspect state)
            :temporal (s54x9 / 同时)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x4 / 给-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "阿拉斯"
                :op2 "代尔")
            :ARG0-of (s55h / have-org-role-91
                :ARG1 (s55n2 / newspaper
                    :name (s55n3 / name
                        :op1 "影音"
                        :op2 "俱乐部")
                    :ARG1 (s55i3 / identity-91
                        :ARG2 (s55x5 / 报纸
                            :mod (s55x6 / 娱乐))
                        :aspect state))))
        :ARG1 (s55x8 / 集
            :mod (s55x9 / 这))
        :ARG2 (s55s / score-on-scale-91
            :ARG1 (s55b / b))
        :aspect performance)
    :op2 (s55x / 赞扬-02
        :ARG0 s55i2
        :ARG1 (s55a2 / and
            :op1 (s55x7 / 作用-01
                :ARG0 (s55i5 / individual-person
                    :name (s55n8 / name
                        :op1 "琼斯"))
                :place (s55x10 / 剧中)
                :aspect performance)
            :op2 (s55x2 / 演出-01
                :ARG0 (s55x3 / 配角
                    :refer-number plural)
                :aspect habitual))
        :aspect performance)
    :op3 (s55b2 / but-91
        :ARG2 (s55x11 / 表示-02
            :ARG0 s55i2
            :ARG1 (s55x12 / 不解-01
                :ARG0 s55i2
                :ARG1 (s55u / umr-unknown
                    :reason-of (s55x13 / 变成-01
                        :ARG0 (s55e / ethnic-group
                            :name (s55n4 / name
                                :op1 "戴"
                                :op2 "立克"))
                        :ARG1 (s55x14 / 人
                            :refer-number plural)
                        :ARG2 (s55x15 / 奴隶
                            :mod (s55x16 / 猪))
                        :aspect performance))
                :aspect state)
            :aspect performance))
    :op4 (s55x17 / 认为-01
        :ARG0 s55i2
        :ARG1 (s55h2 / have-reason-91
            :ARG1 (s55x18 / 严重-01
                :ARG0 (s55x19 / 歧视
                    :mod (s55x20 / 种族))
                :place (s55c / city
                    :name (s55n5 / name
                        :op1 "纽约"))
                :temporal (s55d / date-entity
                    :era 1930)
                :aspect state)
            :ARG2 (s55x21 / 成为-01
                :ARG0 (s55i4 / individual-person
                    :name (s55n7 / name
                        :op1 "罗所门")
                    :ARG0-of (s55x23 / 身为-01
                        :ARG1 (s55x24 / 黑人)
                        :aspect state))
                :ARG1 (s55x22 / 领袖
                    :place (s55c2 / city-district
                        :name (s55n6 / name
                            :op1 "胡佛"
                            :op2 "村")))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56a / and
    :op1 (s56x / 喜欢-01
        :ARG0 (s56i2 / individual-person
            :name (s56n2 / name
                :op1 "尼克"
                :op2 "·"
                :op3 "里昂斯")
            :ARG1-of (s56h / have-org-role-91
                :ARG2 (s56m / magazine
                    :name (s56n3 / name
                        :op1 "DVD"
                        :op2 "Talk"))))
        :ARG1 (s56x9 / 人
            :mod (s56e / ethnic-group
                :name (s56n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect state)
    :op2 (s56b / but-91
        :ARG2 (s56x2 / 指-02
            :ARG0 s56i2
            :ARG1 (s56x3 / 为主-01
                :ARG0 (s56x10 / 集
                    :mod (s56x11 / 这))
                :ARG1 (s56a2 / and
                    :op1 (s56x4 / 杀戮-01
                        :aspect process)
                    :op2 (s56x5 / 逃跑-01
                        :aspect process))
                :cause-of (s56x6 / 觉得-01
                    :ARG0 (s56x7 / 人)
                    :ARG1 (s56x8 / 沉闷)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 认为-02
        :ARG0 (s57x3 / 作者
            :ARG0-of (s57i4 / implicit-predicate
                :ARG1 (s57b / book
                    :name (s57n4 / name
                        :op1 "谁"
                        :op2 "是"
                        :op3 "博士")
                    :ARG1-of (s57i5 / identity-91
                        :ARG2 (s57b2 / book
                            :name (s57n5 / name
                                :op1 "Who"
                                :op2 "Is"
                                :op3 "the"
                                :op4 "Doctor"))))))
        :ARG1 (s57x4 / 加入-02
            :ARG1 (s57x5 / 演员
                :mod (s57c / country
                    :name (s57n / name
                        :op1 "美国"))
                :example (s57a2 / and
                    :op1 (s57i2 / individual-person
                        :name (s57n2 / name
                            :op1 "安德鲁"
                            :op2 "·"
                            :op3 "嘉菲"))
                    :op2 (s57i3 / individual-person
                        :name (s57n3 / name
                            :op1 "赖安"
                            :op2 "·"
                            :op3 "卡恩斯"))))
            :aspect performance)
        :ARG2 (s57x6 / 事
            :value 1
            :unit (s57x7 / 件)
            :ARG0-of (s57x8 / 有趣-01))
        :aspect state)
    :op2 (s57x2 / 赞许-01
        :aspect state))

# ::snt 58
# sentence level graph:
(s58b / but-91
    :ARG1 (s58x / 欣赏-01
        :ARG0 (s58x3 / 作者)
        :ARG1 (s58a / and
            :op1 (s58x4 / 企图-01
                :ARG0 (s58e / ethnic-group
                    :name (s58n / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s58x5 / 改造-01
                    :ARG1 (s58x6 / 人类)
                    :aspect process)
                :aspect state)
            :op2 (s58x7 / 设在-01
                :ARG1 (s58x8 / 背景)
                :ARG2 (s58c / city
                    :name (s58n2 / name
                        :op1 "纽约市")
                    :temporal (s58d / date-entity
                        :era (s58x9 / 大萧条)))
                :aspect state))
        :aspect state)
    :ARG2 (s58x2 / 认为-01
        :ARG0 s58x3
        :ARG1 (s58x10 / 发挥-01
            :ARG0 (s58i2 / individual-person
                :name (s58n3 / name
                    :op1 "雷娜"))
            :ARG1 s58a
            :mod (s58x11 / 好好)
            :cause-of (s58x12 / 不足-01
                :ARG0 (s58x13 / 深度
                    :possessor (s58x14 / 故事))
                :aspect state)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59x / 满意-01
    :ARG0 (s59p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s59x2 / 集
        :mod (s59x3 / 这))
    :mod (s59x4 / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1i4 :overlap s1x)
        (s1x :overlap s1d)
        (s2x2 :overlap s2x6)
        (s2x6 :overlap s2x7)
        (s2h :overlap s2x2)
        (s2x7 :overlap s2x4)
        (document-creation-time :before s2x2)
        (s3x :overlap s3x2)
        (s3x2 :overlap s3x3)
        (s3x3 :overlap s3x4)
        (s3x4 :after s3x5)
        (s3x5 :after s3x13)
        (document-creation-time :before s3x)
        (s4x :overlap s4x6)
        (s4x :overlap s4x8)
        (document-creation-time :before s4x)
        (s3x :overlap s5x2)
        (s5x2 :overlap s5x3)
        (document-creation-time :before s5x)
        (s5x2 :after s6x)
        (s6x :overlap s6x3)
        (s7x :before s7x4)
        (s7x4 :after s7x5)
        (s7x4 :overlap s7x5)
        (s7x :before s7x2)
        (s6x :after s7x)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x :after s8x3)
        (s8x3 :overlap s8x5)
        (s8x :after s9x)
        (s9x :after s9x6)
        (s9x6 :after s10x)
        (s10x :overlap s10x2)
        (s10x2 :before s10x17)
        (s10x2 :after s10x6)
        (s10x6 :overlap s10x7)
        (s10x7 :after s10x9)
        (s10x6 :overlap s10x11)
        (s10x6 :after s10x13)
        (s10x2 :after s11x)
        (s11x :overlap s11x2)
        (s11x :after s12x)
        (s12x :overlap s12x3)
        (s12x3 :overlap s12x4)
        (s12x4 :after s13x)
        (s13x :after s13x2)
        (s13x2 :overlap s13x7)
        (s13x2 :after s13x4)
        (s13x7 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (s13x9 :overlap s13x13)
        (s13x7 :after s14x)
        (s14x :overlap s14x3)
        (s14x3 :after s15x)
        (s15x :overlap s15x2)
        (s15x2 :overlap s15x5)
        (s15x :overlap s15x6)
        (s15x6 :after s15x7)
        (s15x7 :overlap s15x11)
        (s15x6 :overlap s15x14)
        (s15x :after s16x)
        (s16x :overlap s16x2)
        (s16x2 :before s16x6)
        (s16x2 :overlap s16x4)
        (s16x4 :after s16x8)
        (s15x :overlap s17x)
        (s17x :overlap s17x2)
        (s17x2 :before s17x5)
        (s17x5 :overlap s17x23)
        (s17x5 :overlap s17x6)
        (s17x6 :overlap s17x11)
        (s17x11 :after s17x13)
        (s17x :overlap s17x15)
        (s17x15 :overlap s17x16)
        (s17x :after s18x)
        (s18x :overlap s18x2)
        (s18x :overlap s18x3)
        (s18x3 :overlap s18x13)
        (s18x3 :before s19x)
        (s19x :after s19x2)
        (s19x :before s19x12)
        (s19x12 :overlap s19x8)
        (s19x8 :overlap s19h3)
        (s19x8 :overlap s19x5)
        (s19x :overlap s20x)
        (document-creation-time :before s21x3)
        (s21x3 :before s21x5)
        (s21x3 :after s21x)
        (s21x :overlap s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x3)
        (s22x3 :after s22x4)
        (s22x4 :overlap s22x13)
        (s22x13 :overlap s23x)
        (s23x :overlap s23x5)
        (s23x5 :overlap s23x6)
        (s22x5 :after s23x2)
        (s23x2 :before s23x9)
        (s23x9 :overlap s23x10)
        (s23x10 :after s24x)
        (s24x :after s24x2)
        (s24x2 :before s24x6)
        (s24x2 :overlap s25x)
        (s25x :after s25x4)
        (s25x :overlap s25x2)
        (s25x2 :overlap s25x7)
        (s25x9 :contained s25x7)
        (s25x2 :after s26x)
        (s26x :overlap s26x3)
        (s26x :before s26x6)
        (s26x :after s26x2)
        (s26x2 :overlap s26x8)
        (s26x8 :after s27x)
        (s27x :overlap s27x3)
        (s27x3 :before s27x6)
        (s27x3 :overlap s27x4)
        (s27x3 :after s27x8)
        (s27x8 :overlap s27x9)
        (s27x8 :before s28x)
        (s27x :overlap s28x4)
        (s27x4 :overlap s28x5)
        (s28x5 :overlap s28x6)
        (s28x :after s29x)
        (s29x :overlap s29x2)
        (s29x2 :after s29x3)
        (s29x3 :overlap s29x13)
        (s29x3 :overlap s29x8)
        (s29x8 :after s30x)
        (s30x :after s30x2)
        (s30x2 :after s30x3)
        (s30x3 :overlap s30x9)
        (document-creation-time :before s31x3)
        (s31x3 :overlap s31h2)
        (document-creation-time :before s32x)
        (s32x :overlap s32x2)
        (document-creation-time :before s33d)
        (s33x :overlap s33d)
        (document-creation-time :before s34x)
        (s34x :before s34x5)
        (s34x :overlap s34x4)
        (s34x :overlap s34x2)
        (s34x7 :overlap s34x10)
        (s34x2 :before s34x7)
        (document-creation-time :before s35x)
        (s35x :after s35x3)
        (s35x3 :after s35x4)
        (s35x4 :overlap s35x5)
        (document-creation-time :before s36x)
        (s36x :overlap s36x2)
        (s36x :overlap s36x7)
        (s36x7 :overlap s36x8)
        (s36x7 :overlap s36x13)
        (s36x13 :after s36x14)
        (document-creation-time :before s37x)
        (s37x :overlap s37x7)
        (s37x :before s37x8)
        (s36x :after s37x)
        (document-creation-time :before s38h)
        (document-creation-time :before s39x)
        (s39x :overlap s39x2)
        (s39x2 :overlap s39x19)
        (s39x19 :overlap s39x20)
        (s39x20 :overlap s39x24)
        (s39x :after s39x6)
        (document-creation-time :before s40x)
        (s40x :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x4 :before s40x6)
        (s40x6 :overlap s40x7)
        (document-creation-time :before s41x)
        (s41x :overlap s41x6)
        (document-creation-time :before s42x)
        (s42x :overlap s42x3)
        (s42x3 :overlap s42x4)
        (s42x4 :overlap s42x7)
        (document-creation-time :before s43x)
        (s43x :overlap s43x2)
        (s43x2 :overlap s43x3)
        (s43x :overlap s43x4)
        (document-creation-time :before s44x)
        (s44x :before s44x5)
        (s44x5 :overlap s44x7)
        (s44x7 :overlap s44x8)
        (s1x :after s47x)
        (document-creation-time :before s48x9)
        (s48x9 :overlap s48x11)
        (s48x9 :after s48x3)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x5)
        (document-creation-time :before s49x3)
        (s49x2 :after s50x)
        (s50x :overlap s50x4)
        (s50x :overlap s50x9)
        (document-creation-time :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :overlap s51x5)
        (s51x3 :overlap s51x8)
        (s52d :overlap s52x)
        (document-creation-time :before s52d)
        (s52x :overlap s52x2)
        (s52x2 :overlap s52x5)
        (s52x2 :overlap s52x6)
        (document-creation-time :before s53x6)
        (s53x6 :overlap s53x)
        (document-creation-time :before s54x16)
        (s54x16 :overlap s54x)
        (s54x :overlap s54x2)
        (s54x :overlap s54x4)
        (s54x :overlap s54x8)
        (s54x8 :overlap s54h)
        (s54x8 :overlap s54x15)
        (document-creation-time :before s55x4)
        (s55x4 :overlap s55x)
        (s55x :overlap s55x7)
        (s55x :overlap s55x2)
        (s55x :overlap s55x11)
        (s55x11 :overlap s55x12)
        (s55x12 :overlap s55x13)
        (s55x11 :overlap s55x17)
        (s55x17 :overlap s55x18)
        (s55x18 :overlap s55x21)
        (s55x21 :overlap s55x23)
        (document-creation-time :before s56x)
        (s56x :overlap s56x2)
        (s56x2 :overlap s56x3)
        (s56x3 :before s56x6)
        (document-creation-time :before s57x)
        (s57x :before s57x4)
        (s57x :overlap s57x8)
        (s57x2 :overlap s58x)
        (s58x :before s58x4)
        (s58x4 :overlap s58x5)
        (s58x4 :overlap s58x7)
        (s58x :overlap s58x2)
        (s58x2 :before s58x10)
        (s58x10 :after s58x12)
        (s58x2 :overlap s59x))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2h)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x4)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x2)
        (root :modal author)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x8)
        (root :modal author)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x3)
        (root :modal author)
        (author :full-affirmative s9i4)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x6)
        (author :full-affirmative s10i5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x17)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x3)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :partial-affirmative s13x4)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (root :modal author)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x11)
        (author :full-affirmative s15x16)
        (author :full-affirmative s15x17)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x8)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x2)
        (root :modal author)
        (author :full-affirmative s17x2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x23)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x13)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x15)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19h2)
        (author :full-affirmative s19x2)
        (author :full-negative s19x7)
        (author :full-affirmative s19x12)
        (author :full-affirmative s19x10)
        (author :full-affirmative s19h3)
        (author :full-affirmative s19x8)
        (author :full-negative s19x5)
        (root :modal author)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x10)
        (author :full-affirmative s22x2)
        (author :full-negative s22x3)
        (author :full-affirmative s22x13)
        (author :full-affirmative s22x4)
        (root :modal author)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x2)
        (root :modal author)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x3)
        (author :full-negative s27x9)
        (author :full-affirmative s27x8)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x10)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28h)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x3)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x2)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x3)
        (author :full-negative s31i2)
        (author :full-affirmative s31h2)
        (root :modal author)
        (author :full-affirmative s32i3)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-negative s33i2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x11)
        (root :modal author)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x10)
        (author :full-affirmative s34x7)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x10)
        (author :full-affirmative s35x3)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35h)
        (root :modal author)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x8)
        (author :full-affirmative s36x7)
        (author :partial-affirmative s36x14)
        (author :neutral-affirmative s36x14)
        (author :full-affirmative s36h)
        (root :modal author)
        (author :full-affirmative s37x8)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x9)
        (root :modal author)
        (author :full-affirmative s38h)
        (root :modal author)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x30)
        (author :full-affirmative s39i7)
        (author :full-affirmative s39x24)
        (author :full-negative s39x20)
        (author :full-affirmative s39x19)
        (author :full-affirmative s39h)
        (root :modal author)
        (author :full-affirmative s40x8)
        (author :full-affirmative s40x7)
        (author :full-affirmative s40x5)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x6)
        (author :full-affirmative s40x4)
        (root :modal author)
        (author :full-affirmative s41x)
        (author :full-affirmative s41x6)
        (root :modal author)
        (author :full-affirmative s42x3)
        (author :full-affirmative s42x)
        (author :full-affirmative s42i3)
        (author :full-affirmative s42x7)
        (author :full-affirmative s42x4)
        (root :modal author)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x3)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x4)
        (root :modal author)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x8)
        (author :full-affirmative s44x7)
        (author :full-affirmative s44x5)
        (root :modal author)
        (author :neutral-affirmative s45x)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x8)
        (author :full-affirmative s45h)
        (root :modal author)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46x)
        (author :full-affirmative s46x3)
        (root :modal author)
        (author :full-affirmative s47x4)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x12)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x8)
        (author :full-affirmative s48i3)
        (author :full-affirmative s48i2)
        (root :modal author)
        (author :full-affirmative s49x6)
        (author :full-affirmative s49x4)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x9)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49e)
        (root :modal author)
        (author :full-affirmative s50x7)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x9)
        (author :full-affirmative s50x)
        (root :modal author)
        (author :full-affirmative s51x2)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x4)
        (author :full-negative s51x8)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51i2)
        (root :modal author)
        (author :full-affirmative s52x)
        (author :full-affirmative s52x5)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x6)
        (root :modal author)
        (author :full-affirmative s53x6)
        (author :full-affirmative s53i2)
        (author :full-affirmative s53x)
        (root :modal author)
        (author :full-affirmative s54h3)
        (author :full-affirmative s54x16)
        (author :full-affirmative s54x2)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-negative s54x13)
        (author :full-affirmative s54x15)
        (author :full-affirmative s54h)
        (author :full-affirmative s54x8)
        (root :modal author)
        (author :full-affirmative s55i3)
        (author :full-affirmative s55x4)
        (author :full-affirmative s55x7)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x13)
        (author :full-affirmative s55x12)
        (author :full-affirmative s55x11)
        (author :full-affirmative s55x18)
        (author :full-affirmative s55x23)
        (author :neutral-negative s55x21)
        (author :full-affirmative s55h2)
        (author :full-affirmative s55x17)
        (root :modal author)
        (author :full-affirmative s56x)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56x6)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (author :full-affirmative s58x5)
        (author :full-affirmative s58x4)
        (author :full-affirmative s58x7)
        (author :full-affirmative s58x)
        (author :full-negative s58x10)
        (author :full-affirmative s58x12)
        (author :full-negative s58x10)
        (author :full-affirmative s58x2)
        (root :modal author)
        (author :partial-negative s59x)
        (author :partial-negative s59x))
    :coref ((s1s :same-entity s3x6)
        (s2x5 :same-entity s3x15)
        (s2i4 :same-entity s3i4)
        (s3x6 :same-entity s4x3)
        (s3s2 :same-entity s5x5)
        (s3s2 :same-entity s5x5)
        (s3x15 :same-entity s5x7)
        (s3i4 :same-entity s5i3)
        (s3b :same-entity s5b)
        (s7e :subset-of s7x9)
        (s5x7 :same-entity s7x10)
        (s3e :same-entity s7e)
        (s7x9 :same-entity s8p)
        (s7e :same-entity s8e)
        (s7x9 :same-entity s9p)
        (s8e :same-entity s9e)
        (s9i3 :same-entity s10i2)
        (s9e :same-entity s10e)
        (s10x9 :same-event s11t)
        (s10i2 :same-entity s11p)
        (s5a :same-entity s11x3)
        (s10e :same-entity s11e)
        (s11x3 :same-entity s12x5)
        (s12x2 :same-entity s13x3)
        (s11i2 :same-entity s13i3)
        (s11e :same-entity s13e)
        (s13x4 :same-event s13x10)
        (s13x3 :same-entity s14x6)
        (s10i2 :same-entity s14i2)
        (s13i2 :same-entity s14p)
        (s13e :same-entity s14e)
        (s14i2 :same-entity s15i2)
        (s14x6 :same-entity s15x3)
        (s14x3 :same-entity s15x)
        (s15x3 :same-entity s16x3)
        (s15i2 :same-entity s16i2)
        (s15e :same-entity s16e)
        (s16x :same-event s17i2)
        (s16i2 :same-entity s17i3)
        (s14b :same-entity s17b)
        (s5c :same-entity s17c)
        (s16e :same-entity s17e)
        (s17i3 :same-entity s18i2)
        (s17x14 :same-entity s18x10)
        (s18i2 :same-entity s19i2)
        (s17e :same-entity s19e)
        (s18x3 :same-event s19i3)
        (s19i2 :same-entity s20i2)
        (s19e :same-entity s20p)
        (s13i3 :same-entity s21i2)
        (s16x3 :same-entity s21x4)
        (s17b :same-entity s21b)
        (s13c2 :same-entity s21c2)
        (s21x4 :same-entity s22x6)
        (s21x5 :same-entity s22x9)
        (s17x7 :same-entity s22x11)
        (s22x6 :same-entity s23x7)
        (s21i2 :same-entity s23i3)
        (s19e :same-entity s23e)
        (s23x7 :same-entity s24x3)
        (s17x17 :same-entity s24x7)
        (s23e :same-entity s24e)
        (s24x3 :same-entity s25x3)
        (s23e :same-entity s25e)
        (s21i3 :same-entity s25i2)
        (s25e :same-entity s26e)
        (s25x3 :same-entity s26x4)
        (s19i2 :same-entity s26i2)
        (s26e :same-entity s27e)
        (s24x6 :same-event s27x6)
        (s26x4 :same-entity s27x5)
        (s26x2 :same-event s27x2)
        (s27x5 :same-entity s28x2)
        (s26i2 :same-entity s28i2)
        (s27x6 :same-event s28x10)
        (s27e2 :same-entity s28e)
        (s27e2 :same-entity s29e)
        (s28x2 :same-entity s30x6)
        (s21i3 :same-entity s30i2)
        (s23i3 :same-entity s30i3)
        (s1s :same-entity s31x)
        (s28x10 :subset-of s31x3)
        (s29e :same-entity s31e)
        (s31e :same-entity s32e)
        (s21b :same-entity s33b)
        (s1s2 :same-entity s33s2)
        (s3e :same-entity s33e)
        (s30x6 :same-entity s34x6)
        (s30i2 :same-entity s34i2)
        (s23i3 :same-entity s34i3)
        (s34x5 :same-event s34x7)
        (s34x7 :same-event s34x10)
        (s1s :same-entity s35s)
        (s35s :same-entity s36x4)
        (s36x13 :same-event s37t)
        (s36x4 :same-entity s37x14)
        (s37x14 :same-entity s38x5)
        (s37i2 :same-entity s39i3)
        (s13c2 :same-entity s39c)
        (s36i2 :same-entity s39i6)
        (s1s2 :same-entity s39x29)
        (s34i2 :same-entity s40i2)
        (s5b :same-entity s40b)
        (s33e :same-entity s40e)
        (s39h :same-event s40i4)
        (s38x5 :same-entity s41x4)
        (s6p :same-entity s41p)
        (s5b :same-entity s41b)
        (s30w :same-entity s41w)
        (s5c :same-entity s41c)
        (s39c :same-entity s43c2)
        (s1s :same-entity s44x3)
        (s40b :same-entity s45b)
        (s43c2 :same-entity s45c)
        (s41p :same-entity s45p)
        (s41w :same-entity s46w)
        (s45b :same-entity s46b2)
        (s45a :same-event s46i2)
        (s46w :same-entity s48w)
        (s28i2 :same-entity s49i4)
        (s48e :same-event s49i2)
        (s49x5 :same-entity s50x2)
        (s49x6 :same-event s50x10)
        (s45p :same-entity s51p)
        (s1s :same-entity s52s)
        (s1x :same-event s52x)
        (s52s :same-entity s53x7)
        (s53x7 :same-entity s54x18)
        (s2i7 :same-entity s54i2)
        (s2i6 :same-entity s54i3)
        (s3e :same-entity s54e)
        (s54x18 :same-entity s55x8)
        (s34i3 :same-entity s55i5)
        (s54e :same-entity s55e)
        (s54x5 :same-entity s55x15)
        (s13i2 :same-entity s55i4)
        (s45c :same-entity s55c2)
        (s55e :same-entity s56e)
        (s1s :same-entity s56x10)
        (s57x3 :same-entity s58x3)
        (s56e :same-entity s58e)
        (s5c :same-entity s58c)
        (s39i3 :same-entity s58i2)
        (s58x3 :same-entity s59p)
        (s56x10 :same-entity s59x2)))

### Differences between run 1 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: 集 :part 系列; 系列 :part show; 电视剧 :topic 科幻; identity-91 :aspect state; 系列 :ord ordinal-entity; ordinal-entity :value 3; ordinal-entity; identity-91 :aspect state; and :op2 播放-01
  you have, the gold does not: 电视剧 :mod 科幻; and :op2 identity-91; 系列 :part 集; 系列 :quant 3; show :part 系列; and :op3 播放-01
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; 出演-00; 出演-00 :ARG1 individual-person; identity-91 :aspect state; individual-person :subtraction and; and :op1 博士; 饰演-01 :aspect performance; and :op2 individual-person; individual-person :mod 固有; 固有; individual-person; 扮演-01 :aspect performance; 出演-01 :ARG0 individual-person ... (10 more)
  you have, the gold does not: and :op1 have-91; have-91 :ARG1 individual-person; have-91 :ARG2 戏份; 戏份 :mod 重-01; 重-01; 重-01 :ARG1 戏份; 重-01 :degree intensifier; 重-01 :aspect state; and :op2 饰演-01; 饰演-01 :aspect state; and :op3 扮演-01; 扮演-01 :aspect state
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 人类 :quant 所有; 改造-01 :aspect process; 改造-01 :medium building; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 阻止-02 :reason 合作-01; 合作-01 :aspect performance; 阻止-02 :aspect performance
  you have, the gold does not: 讲述-01 :ARG1 试图-01; 改造-01 :aspect performance; 人类 :mod 所有; 改造-01 :instrument building; and :op3 阻止-01; 阻止-01; 阻止-01 :aspect performance; 阻止-01 :ARG0 众人; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :mod 成功; 阻止-01 :manner 合作-01; 合作-01 :aspect state
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共; 为主-01 :ARG0 评价; 评价; 为主-01 :ARG1 不过不失; 不过不失
  you have, the gold does not: 收看-01 :ARG0 人; 吸引-02 :mod 共; 为主-01 :ARG0 评价-01; 评价-01; 评价-01 :aspect state; 评价-01 :ARG1 集; 为主-01 :ARG1 不过不失-01; 不过不失-01; 不过不失-01 :aspect state
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: and :op1 individual-person; and :op2 博士; name :op1 "纽约"; city :temporal date-entity; 落成-01 :ARG0 building
  you have, the gold does not: and :op1 博士; and :op2 individual-person; name :op1 "纽约市"; 到-01 :temporal date-entity; 落成-01 :ARG1 building
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91; but-91 :ARG2 出现-01; 出现-01 :ARG1 人口; 失踪-01 :ARG0 人口; 人口 :quant 大量; 大量
  you have, the gold does not: 出现-01 :ARG1 失踪-01; 失踪-01 :ARG1 人口; 人口 :quant None; None
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG1 and; and :op1 余下-01; 余下-01 :ARG0 ethnic-group; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; identity-91 :aspect state; 余下-01 :temporal 后; 后 :op1 show; show; show :name name; name; name :op1 "背水一战"; 余下-01 :aspect performance ... (4 more)
  you have, the gold does not: and :op1 发现-01; 发现-01 :temporal 查明-01; 查明-01 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 博士; 发现-01 :ARG1 ethnic-group; 余下-01 :location ethnic-group; 余下-01 :aspect state; 人 :part 人; 人; 人 :refer-person 3rd; 人 :refer-number plural ... (6 more)
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: consecutive; consecutive :op1 掳走-01; 掳走-01 :ARG0 person; 势力 :mod person; 壮大-01 :aspect process; consecutive :op2 合成-01; 合成-01 :ARG0 person; 具-01 :ARG0 人; 具-01 :aspect state; 合成-01 :result 人
  you have, the gold does not: and; and :op1 掳走-01; 掳走-01 :ARG0 ethnic-group; 壮大-01 :aspect performance; 壮大-01 :ARG0 person; 势力 :possessor person; and :op2 合成-01; 合成-01 :ARG0 ethnic-group; 具-01 :ARG1 人; 合成-01 :ARG2 人; ethnic-group; ethnic-group :name name; name; name :op1 "戴" ... (1 more)
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: consecutive; consecutive :op1 改造-01; 人类 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 名; 名; identity-91 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 :ARG0 富商; 富商; identity-91 :aspect state ... (5 more)
  you have, the gold does not: and; and :op1 改造-01; 人类 :ord None; None; None :value 1; 人类 :mod 首名; 首名; identity-91 :ARG2 None; None; None :name name; identity-91 :ARG1 None; identity-91 :ARG2 None; None; None :mod None ... (19 more)
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: and :op1 称-02; 称-02; 称-02 :ARG0 individual-person; 称-02 :ARG1 感觉-01; 感觉-01 :ARG0 individual-person; 感觉-01 :ARG1 体验; 体验; 体验 :mod 前所未有; identity-91 :ARG1 体验; identity-91; identity-91 :ARG0 感情; identity-91 :aspect state; 体验 :possessor ethnic-group; 感觉-01 :aspect performance ... (38 more)
  you have, the gold does not: and :op1 称-01; 称-01; 称-01 :aspect performance; 称-01 :ARG0 individual-person; 称-01 :ARG1 individual-person; individual-person :name name; name :op1 "格拉斯"; 称-01 :ARG2 上; 上; 上 :op1 当-01; 当-01; 当-01 :ARG1 人; name; and :op2 感觉-01 ... (34 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 打算-01; 打算-01 :ARG0 person; 打算-01 :ARG1 合成-01; 合成-01 :ARG1 人; 人 :example and; and; and :op1 individual-person; and :op2 等; 等; 合成-01 :result 人; 人; 合成-01 :aspect process; 打算-01 :purpose thing; 打算-01 :aspect endeavor
  you have, the gold does not: 合成-01 :aspect performance; 合成-01 :ARG1 individual-person; 等-01 :ARG1 individual-person; 等-01; 合成-01 :purpose 人; 合成-01 :reason thing
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: and :op2 协助-02; 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 人; 人; 人 :quant 众; 众; 协助-02 :ARG2 逃走-01; 逃走-01 :ARG0 人; 协助-02 :aspect performance
  you have, the gold does not: and :op2 协助-01; 协助-01; 协助-01 :aspect performance; 协助-01 :ARG0 博士; 协助-01 :ARG1 逃走-01; 逃走-01 :ARG0 众人; 众人
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; 回到-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "胡佛"; name :op2 "村"; consecutive :op2 告诉-01; 告诉-01 :ARG0 and; and :op1 博士; and :op2 individual-person; name :op1 "琼斯"; 发动-01 :ARG1 袭击; 袭击 ... (19 more)
  you have, the gold does not: and :op1 回到-01; 回到-01 :ARG1 village; village; village :name name; name :op1 "胡佛村"; and :op2 告诉-01; 告诉-01 :ARG0 博士; 发动-01 :aspect performance; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :aspect performance; 袭击-01 :ARG1 一场; 一场; 一场 :quant 1 ... (16 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: 带到-01 :ARG0 ethnic-group; 带到-01 :ARG2 实验室; 实验室; 实验室 :quant 1; 实验室 :unit 个; 个; 实验室 :place building; 带到-01 :cause 指令; 指令; 指令 :possessor individual-person; and :manner 不料
  you have, the gold does not: 杀害-01 :mod 也; 也; 杀害-01 :polarity -; 带到-01 :ARG0 一众; 一众; 一众 :op1 ethnic-group; 带到-01 :ARG2 building; 带到-01 :temporal 指令-01; 指令-01; 指令-01 :ARG0 individual-person; and :op3 have-cause-91; have-cause-91; have-cause-91 :ARG1 杀害-01; have-cause-91 :ARG2 不料
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG0 individual-person; 继续-01 :ARG1 游说-01; 合成-01 :aspect process; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op3 consecutive; consecutive; consecutive :op1 到-01; 到-01; 到-01 :ARG0 and; and ... (28 more)
  you have, the gold does not: and :op1 游说-01; 游说-01 :aspect performance; 合成-01 :aspect performance; 合成-01 :ARG1 人类; 人类; and :op3 指-01; 指-01; 指-01 :aspect performance; 指-01 :ARG0 individual-person; 指-01 :ARG1 重过-01; 重过-01; 重过-01 :aspect performance; 重过-01 :ARG0 博士; 博士 ... (15 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: 同意-01 :aspect state; and :op2 协助-02; 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "格拉斯"; 协助-02 :ARG2 注入-01; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 人 :mod planet; 死-01 :ARG0 人 ... (5 more)
  you have, the gold does not: 同意-01 :aspect performance; and :op2 协助-01; 协助-01; 协助-01 :aspect performance; 协助-01 :ARG0 博士; 协助-01 :ARG1 注入-01; 注入-01 :ARG1 DNA; DNA; DNA :poss? ethnic-group; 人 :mod 地球; 地球; 地球 :mod planet; 注入-01 :mod 已; 注入-01 :mod 死-01 ... (5 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and; and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01; 解释-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "格拉斯"; 解释-01 :ARG3 需要-03; 需要-03 ... (83 more)
  you have, the gold does not: empty
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :temporal 时; 时; 时 :mod 这; 这; 等待-01 :ARG0 人; 人; 人 :refer-number plural; 等待-01 :ARG1 来临-01; 来临-01; 来临-01 :ARG0 耀斑; 等待-01 :temporal 正在 ... (5 more)
  you have, the gold does not: 完成-01 :aspect performance; 完成-01 :ARG0 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 等待-01 :aspect activity; 等待-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 等待-01 :ARG1 耀斑; 耀斑 :poss? None; 发现-01 :aspect performance; 发现-01 :ARG1 基因 ... (4 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; 变成-01 :aspect process; have-reason-91 :ARG2 and; and :op1 怀疑-01 ... (13 more)
  you have, the gold does not: and :op1 产生-02; 产生-02; 产生-02 :aspect performance; 产生-02 :ARG0 其余; 其余 :op1 ethnic-group; 产生-02 :ARG1 怀疑-01; 产生-02 :temporal 已对; 已对; 认为-01 :ARG0 其余; 认为-01 :ARG1 偏软; 偏软; identity-91 :ARG1 偏软; identity-91; identity-91 :ARG2 态度 ... (31 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; person; person :refer-number plural; person :refer-person 3rd; 制伏-00 :ARG1 individual-person; 制伏-00 :temporal 同时; 制伏-00 :mod 还; 还; 制伏-00 :aspect performance
  you have, the gold does not: 制伏-01; 制伏-01 :aspect performance; 制伏-01 :ARG0 其余; 其余; 其余 :op1 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 制伏-01 :ARG1 individual-person; name; 制伏-01 :temporal 同时
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; consecutive; consecutive :op1 明白-01; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 指示-02 :aspect performance; 指示-02 :place city-district; city-district; city-district :name name; name :op1 "胡佛"; name :op2 "村"; 明白-01 :aspect state ... (7 more)
  you have, the gold does not: and :op1 明白-01; 明白-01 :aspect performance; 明白-01 :ARG1 指示; 指示; 指示 :ARG0 博士; 指示 :ARG1 此前; 此前; 指示 :place village; village; village :name name; name :op1 "胡佛村"; and :op2 走-01; 走-01; 走-01 :aspect performance ... (8 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: 赶到-01 :temporal 时; 时; 时 :mod 这; 这; 赶到-01 :mod 也; 也; and :op2 试图-01; 试图-01; 试图-01 :ARG0 博士; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process ... (6 more)
  you have, the gold does not: 赶到-01 :mod 这时; 这时; and :op2 拆-01; 拆-01; 拆-01 :aspect performance; 拆-01 :ARG0 博士; 拆-01 :ARG1 接收器; 拆-01 :purpose 成功-01; 成功-01 :ARG0 博士; 成功-01 :mod 未能; 未能; and :op3 击-01; 昏倒-01 :aspect performance; 昏倒-01 :ARG1 博士 ... (2 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01 :ARG1 奴隶; 奴隶 :mod 猪; 派出-01 :ARG1 试图-01; 试图-01; 试图-01 :ARG0 奴隶; 试图-01 :ARG1 杀掉-01; 杀掉-01 :ARG0 奴隶; 杀掉-01 :aspect process; 试图-01 :aspect endeavor; 派出-01 :temporal 此时; consecutive :op2 幸免于难-01; 幸免于难-01 ... (11 more)
  you have, the gold does not: and :op1 派出-01; 派出-01 :ARG1 猪; 猪 :mod 奴隶; 派出-01 :purpose 杀掉-01; 杀掉-01 :aspect performance; 杀掉-01 :ARG0 猪; and :op2 救-01; 救-01; 救-01 :aspect performance; 救-01 :ARG0 individual-person; 救-01 :ARG1 博士; 博士; 救-01 :temporal 此时
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: consecutive; consecutive :op1 醒来-01; 醒来-01; 醒来-01 :ARG0 博士; 博士; 醒来-01 :temporal 后; 后; 后 :ARG0 不久; 不久; 醒来-01 :aspect state; consecutive :op2 意识-01; 意识-01; 意识-01 :ARG0 博士; 意识-01 :ARG1 改造-01 ... (11 more)
  you have, the gold does not: empty
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 人类 :quant 更多; 改造-01 :aspect process; have-reason-91 :ARG1 诱使-00; 诱使-00; 诱使-00 :ARG0 博士; 诱使-00 :ARG1 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 诱使-00 :ARG2 来到-01; 来到-01 ... (6 more)
  you have, the gold does not: and; and :op1 深信-01; 改造-01 :aspect performance; 人类 :mod 更多; and :op2 诱使-01; 诱使-01; 诱使-01 :aspect performance; 诱使-01 :ARG0 博士; 诱使-01 :ARG1 ethnic-group; 诱使-01 :ARG2 剧院; 工作-01 :aspect state
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; 试图-01 :ARG1 杀死-01; 试图-01 :temporal 后; 后; 后 :op1 发现-01; 发现-01 :ARG1 踪影; 踪影 :possessor 博士; consecutive :op2 舍身取命-00; 舍身取命-00; 舍身取命-00 :ARG0 individual-person; consecutive :op3 救-01 ... (3 more)
  you have, the gold does not: and; and :op1 发现-01; 发现-01 :aspect performance; 发现-01 :ARG1 博士; 博士 :poss-of? None; 发现-01 :mod 踪影; and :op2 杀死-01; 杀死-01 :aspect performance; 博士; 杀死-01 :mod 试图; 试图; and :op3 救-01; 救-01 :aspect performance; 救-01 :manner 舍身取命-01 ... (3 more)
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91; but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 令-01; 令-01 :ARG0 ethnic-group; 令-01 :ARG1 ethnic-group; 改造-01 :ARG1 ethnic-group; 改造-01 :temporal 刚; 刚 ... (7 more)
  you have, the gold does not: and; and :op1 攻击-01; 攻击-01 :aspect performance; 攻击-01 :temporal 此令; 此令; 见-01 :ARG1 攻击-01; 见-01 :aspect performance; and :op2 服从-01; 服从-01 :ARG0 人; 人; 人 :mod ethnic-group; 改造-01 :ARG1 人; 服从-01 :mod 不但; 不但 ... (4 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG2 加入-02; 加入-02; 加入-02 :ARG0 博士; 加入-02 :ARG2 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :aspect performance; 加入-02 :causer have-91; have-91; have-91 :ARG0 ethnic-group; 改造-01 :ARG1 ethnic-group ... (16 more)
  you have, the gold does not: and; and :op1 加入-01; 加入-01; 加入-01 :aspect performance; 加入-01 :ARG0 博士; 加入-01 :ARG1 基因; 时间领主 :poss 基因; 时间领主; 加入-01 :temporal 协助-01; 协助-01; 协助-01 :aspect performance; 协助-01 :ARG0 博士; 协助-01 :ARG1 进入-01; 进入-01 :aspect performance ... (14 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01; 不敌-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 火力; 袭击 :mod 强劲 ... (26 more)
  you have, the gold does not: empty
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive; consecutive :op1 道别-01; 道别-01; 道别-01 :ARG0 and; and; and :op1 博士; 博士; and :op2 individual-person; individual-person; individual-person :name name; name; name :op1 "钟斯"; 道别-01 :ARG1 人; 人 ... (36 more)
  you have, the gold does not: empty
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 改造-01; 改造-01; 改造-01 :ARG0 ethnic-group; 改造-01 :ARG1 人类; 人类; 改造-01 :ARG2 同类; 同类 ... (24 more)
  you have, the gold does not: 有-01; 有-01 :aspect state; 有-01 :ARG0 thing; thing; thing :refer-number singular; thing :refer-person 3rd; thing :mod 这集; 这集; 有-01 :ARG1 计划-01; 计划-01; 计划-01 :aspect state; 计划-01 :ARG0 ethnic-group; 计划-01 :mod 首次; 首次 ... (1 more)
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女子; identity-91 :aspect state; 目睹-01 :aspect state
  you have, the gold does not: and; and :op1 目睹-01; 目睹-01 :aspect performance; 目睹-01 :ARG0 女子; 目睹-01 :temporal 系列; 系列; 系列 :quant 8
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 剧集; 剧集; show :part 剧集; show; show :name name; name; name :op1 异世 ... (52 more)
  you have, the gold does not: empty
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 问-01; 问-01 :ARG0 individual-person; 问-01 :ARG1 认识-01; 认识-01; 认识-01 :ARG0 individual-person; 认识-01 :ARG1 博士; 博士; 认识-01 :manner umr-unknown; umr-unknown; 认识-01 :aspect state; 问-01 :ARG2 individual-person; 问-01 :temporal 时 ... (54 more)
  you have, the gold does not: empty
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91; but-91 :ARG1 编写-01; show :part 剧本; 编写-01 :mod 原本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 出任-01 :ARG1 编剧-00; 编剧-00; 编剧-00 :ARG1 show; 编剧-00 :aspect habitual; 出任-01 :temporal 后来; 后来; 出任-01 :aspect state ... (15 more)
  you have, the gold does not: and; and :op1 编写-01; 剧本 :topic show; 编写-01 :temporal 原本; and :op2 出任-01; 出任-01 :aspect performance; individual-person; individual-person :name name; name :op1 "史蒂芬"; name :op2 "·"; name :op3 "莫法特"; 出任-01 :ARG1 编剧; 编剧; 编剧 :topic show ... (1 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and; and :op1 安排-01; 安排-01; 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 背景; 背景 :possessor 集; 集; 集 :mod 这; 这; 设在-01 :ARG2 date-entity; date-entity; date-entity :year 1930 ... (44 more)
  you have, the gold does not: empty
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 观看-01; 观看-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "雷娜"; 观看-01 :ARG1 电影; 电影; 电影 :mod 怪兽; 怪兽; 电影 :temporal 旧时; 旧时; 电影 :quant 一些; 一些 ... (40 more)
  you have, the gold does not: empty
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91; have-91 :ARG0 and; and; and :op1 稿; 稿; 集 :part 稿; 稿 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; and :op2 剧本; 剧本; 剧本 :mod 最终; 最终; have-91 :ARG1 出入 ... (3 more)
  you have, the gold does not: 有-01; 有-01 :aspect state; 有-01 :ARG0 集; 有-01 :ARG1 初稿; 初稿; 初稿 :ord None; None; None :value 1; 有-01 :mod 不少
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; but-91; but-91 :ARG1 打算-01; 设在-01 :ARG0 individual-person; 设在-01 :ARG2 内; 内; 内 :op1 酒吧; 酒吧; 设在-01 :aspect state; 打算-01 :aspect state; but-91 :ARG2 认为-01 ... (38 more)
  you have, the gold does not: and :op1 打算-01; 打算-01 :aspect performance; 设在-01 :aspect performance; 设在-01 :ARG2 bar; bar; bar :name name; name :op1 "酒吧"; and :op2 认为-01; 认为-01 :ARG1 不相符-01; 不相符-01; 不相符-01 :aspect state; 不相符-01 :ARG1 风格; 风格 :mod 爵士乐; 爵士乐 :topic? None ... (9 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 装满-01 :ARG2 building; 装满-01; 装满-01 :ARG1 失败品; 失败品; 实验-01 :ARG1 失败品; identity-91 :ARG0 实验-01; identity-91; identity-91 :ARG1 改造-01; 改造-01; 改造-01 :ARG2 人 ... (9 more)
  you have, the gold does not: and :op1 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :mod 一个; 一个; 发现-01 :cause 实验-01; 实验-01 :result? None; 情节 :mod 此外; 此外; 删除-01 :mod 也; 也
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 镜头; 镜头 :quant 大部份; 集 :part 镜头; 集; 集 :mod 这; 这; 包括-01 :ARG0 镜头
  you have, the gold does not: 取景-01 :aspect performance; 取景-01 :mod 大部份; 取景-01 :mod 都; 都; and :op2 包括-01; 包括-01 :ARG0 大部份
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 众多-01; 众多-01 :ARG0 地点; 地点; 拍摄-01 :place 地点; 拍摄-01; 拍摄-01 :aspect habitual; 众多-01 :aspect state; but-91 :ARG1 完成-01; 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name ... (24 more)
  you have, the gold does not: empty
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 取景-01; 取景-01; 取景-01 :ARG1 country; country; country :name name; name; name :op1 "英国"; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余 ... (36 more)
  you have, the gold does not: empty
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01 :ARG1 实景; 集 :part 实景; 集; 集 :mod 这; 这; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间; 之间; 之间 :op1 地标 ... (5 more)
  you have, the gold does not: and; and :op1 拍摄-01; 拍摄-01 :aspect performance; 拍摄-01 :ARG1 这集; 这集; 拍摄-01 :mod 实景; and :op2 考虑-01; 需要-01 :ARG0 剧情; and :op3 修改-01; 地标 :part 距离; 地标 :quant None; None
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and; 看到-01 :ARG1 正面; 正面; building :part 正面; 看到-01 :place city-district; city-district; city-district :name name; name :op1 "胡佛"; name :op2 "村" ... (24 more)
  you have, the gold does not: 看到-01 :aspect performance; 看到-01 :ARG0 胡佛村; 胡佛村; 看到-01 :ARG1 building; 看到-01 :mod 可; 可; 看到-01 :manner 清楚; 清楚; and :op2 错-01; 错-01 :ARG1 设定; 错-01 :cause? 距离-01; 距离-01 :ARG1 park; 距离-01 :ARG2 building; building ... (6 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; but-91; but-91 :ARG1 有限-01; 有限-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 and; and; and :op1 work-of-art; work-of-art; work-of-art :name name; name; name :op1 "自由" ... (20 more)
  you have, the gold does not: and :op1 有限-01; 有限-01 :ARG1 距离; 距离; 自由神像 :part 距离; 自由神像; 自由神像 :mod 剧中; 有限-01 :degree intensifier; and :op2 是-01; 是-01; 是-01 :aspect state; 是-01 :ARG1 距离; 距离; 两者 :part 距离; 是-01 :ARG2 distance-quantity ... (3 more)
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 障碍 :quant 一些; 一些; 遇到-01 :duration 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 集; 集; 集 :mod 这; 这; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :aspect performance; 遇到-01 :ARG0 拍摄过程; 拍摄过程; 拍摄过程 :mod 这集; 这集; 障碍 :quant None; None
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and :op1 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 but-91; 停泊-01 :ARG0 ship; ship; ship :name name; 停泊-01 :ARG1 屋顶; 屋顶; theater :part 屋顶; theater; theater :name name ... (24 more)
  you have, the gold does not: and :op1 问题; None :ARG1 问题; None; None :ARG2 首先-01; 首先-01; 首先-01 :aspect state; and :op2 打算-01; 打算-01 :aspect performance; 停泊-01 :aspect performance; 停泊-01 :ARG1 TARDIS; TARDIS; TARDIS :name name; 停泊-01 :place building; building ... (9 more)
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 发现-01; 发现-01; 发现-01 :ARG0 剧组; 剧组; 发现-01 :ARG1 准备-01 ... (29 more)
  you have, the gold does not: empty
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 剧组; 要求-01 :ARG1 演员; 演员; 要求-01 :ARG2 戴上-01; 戴上-01; 戴上-01 :ARG0 演员; 戴上-01 :ARG1 手套; 手套; 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01 ... (14 more)
  you have, the gold does not: empty
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 幕; 幕; 幕 :quant 1; 幕 :mod 其中; 幕 :place park ... (8 more)
  you have, the gold does not: 难题 :topic 拍摄-01; 拍摄-01 :aspect performance; 拍摄-01 :ARG1 一幕; 一幕; 一幕 :mod 其中; 一幕 :place park; and :op2 延迟-01; 延迟-01 :aspect performance; 延迟-01 :ARG1 拍摄; 拍摄; 延迟-01 :cause 光线; 光线 :mod 不足; 不足; 延迟-01 :mod 被迫 ... (1 more)
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 吸引-02 :ARG0 show; 名列-01 :ARG0 show; 名列-01 :ARG1 ordinal-entity; ordinal-entity; ordinal-entity :value 7; 名列-01 :place 排行榜; 排行榜 :temporal 星期
  you have, the gold does not: 吸引-02 :ARG0 集; 集; 集 :mod 这; 这; 收看-01 :ARG0 人; 名列-01 :ARG1 排行榜; 排行榜 :ord None; None; None :value 7; 名列-01 :place 星期
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 得分-00; 得分-00; 得分-00 :ARG0 集; 集; 集 :mod 这; 这; 得分-00 :aspect performance; identity-91 :ARG2 score-entity; score-entity; score-entity :value 85; score-entity :unit 分 ... (15 more)
  you have, the gold does not: empty
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: and; and :op1 给-01; 给-01; 给-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "特"; name :op2 "拉维斯"; name :op3 "·"; name :op4 "费科"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 company ... (79 more)
  you have, the gold does not: empty
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 newspaper; newspaper :ARG1 identity-91; identity-91; identity-91 :ARG2 报纸; 报纸; 报纸 :mod 娱乐; 娱乐; identity-91 :aspect state; and :op2 赞扬-02; 赞扬-02 ... (68 more)
  you have, the gold does not: name :op1 "阿拉斯代尔"; None :ARG0 individual-person; None; None :ARG1 newspaper; and :op2 赞扬-01; 赞扬-01; 赞扬-01 :aspect performance; 赞扬-01 :ARG0 individual-person; 赞扬-01 :ARG1 作用; 作用; 起到-01 :ARG1 作用; 起到-01; 起到-01 :aspect performance; 起到-01 :ARG0 individual-person ... (35 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and; and :op1 喜欢-01; 喜欢-01; 喜欢-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "尼克"; name :op2 "·"; name :op3 "里昂斯"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 magazine; magazine ... (41 more)
  you have, the gold does not: empty
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; book; book :name name; name :op1 "谁"; name :op2 "是"; name :op3 "博士"; identity-91 :ARG1 book; identity-91; identity-91 :ARG2 book ... (24 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :aspect state; 认为-01 :ARG0 作者; 认为-01 :ARG1 是-01; 是-01; 是-01 :aspect state; 是-01 :ARG1 加入-01; 加入-01; 加入-01 :aspect performance; 加入-01 :ARG1 演员; 演员 :mod 美国; 美国; 是-01 :ARG2 有趣-01 ... (8 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: but-91; but-91 :ARG1 欣赏-01; 欣赏-01 :ARG1 and; and :op1 企图-01; 改造-01 :aspect process; and :op2 设在-01; 设在-01; 设在-01 :ARG1 背景; 背景; 设在-01 :ARG2 city; city; city :name name; name :op1 "纽约市"; city :temporal date-entity ... (13 more)
  you have, the gold does not: and :op1 欣赏-01; 欣赏-01 :ARG1 企图-01; 改造-01 :aspect performance; 改造-01 :ARG0 ethnic-group; 企图-01 :mod 还; 还; and :op2 认为-01; 认为-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 发挥-01 :aspect state; 发挥-01 :polarity -; 发挥-01 :ARG1 两点 ... (8 more)
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01 :mod 总括而言; 总括而言
  you have, the gold does not: and; and :op1 总括-01; 总括-01; 总括-01 :aspect state; 总括-01 :ARG0 person; 总括-01 :ARG1 满意-01; person; person :refer-person 3rd; person :refer-number singular; 满意-01 :polarity -; 满意-01 :degree intensifier
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (author :full-affirmative identity-91(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 扮演-01(s2)); (author :full-affirmative 重-02(s2)); (author :full-affirmative have-91(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (author :full-affirmative 改造-01(s3)); (author :full-affirmative 试图-01(s3)); (author :full-affirmative 合作-01(s3)); (author :full-affirmative 阻止-02(s3)); (author :full-affirmative 讲述-01(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (吸引-02(s4) :overlap 为主-01(s4)); (author :full-affirmative 收看-01(s4)) ... (593 more)
  you have, the gold does not: (date-entity(s1) :contained 播放-01(s1)); (博士(s2) :same-entity 博士(s3)); (document-creation-time :before 出现-01(s6)); (document-creation-time :before 发现-01(s7)); (ethnic-group(s3) :same-entity ethnic-group(s8)); (document-creation-time :before 改造-01(s9)); (博士(s7) :same-entity 改造-01(s9)); (individual-person(s2) :same-entity name(s9)); (document-creation-time :before 称-01(s10)); (author :full-affirmative 称-01(s10)); (document-creation-time :before 合成-01(s11)); (document-creation-time :before 同意-01(s12)); (document-creation-time :before 回到-01(s13)); (author :neutral-affirmative 化解-01(s13)); (document-creation-time :before 杀害-01(s14)); (individual-person(s13) :same-entity individual-person(s14)); (document-creation-time :before 游说-01(s15)); (document-creation-time :before 同意-01(s16)); (document-creation-time :before 完成-01(s18)); (author :full-affirmative 完成-01(s18)); (document-creation-time :before 产生-02(s19)); (author :full-affirmative 产生-02(s19)); (document-creation-time :before 制伏-01(s20)); (author :full-affirmative 制伏-01(s20)); (individual-person(s20) :same-entity individual-person(s21)); (document-creation-time :before 赶到-01(s22)); (document-creation-time :before 派出-01(s23)); (document-creation-time :before 深信-01(s25)) ... (22 more)

### Differences between run 2 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: 集 :part 系列; 系列 :part show; 电视剧 :topic 科幻; identity-91 :aspect state; 系列 :ord ordinal-entity; ordinal-entity :value 3; ordinal-entity; identity-91 :aspect state; and :op2 播放-01; 播放-01 :ARG0 company; 播放-01 :ARG1 show
  you have, the gold does not: 系列 :part 集; 系列 :quant 3; 系列 :mod show; and :op2 identity-91; 电视剧 :mod 科幻; and :op3 播放-01; 播放-01 :ARG1 集; 播放-01 :place company
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; 出演-00; 出演-00 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 人; identity-91 :aspect state; individual-person :subtraction and; and :op1 博士; and :op2 individual-person; individual-person :mod 固有; 固有; individual-person ... (10 more)
  you have, the gold does not: subtract-91; subtract-91 :ARG1 have-91; have-91 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 人; have-91 :ARG2 戏份; 重-01 :ARG1 戏份; 重-01; 重-01 :degree intensifier; 重-01 :aspect state; subtract-91 :ARG2 and; and :op1 饰演-01; and :op2 扮演-01 ... (1 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 改造-01 :ARG2 同类; 改造-01 :aspect process; 改造-01 :medium building; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 阻止-02 :reason 合作-01; 合作-01 :aspect performance; 阻止-02 :aspect performance
  you have, the gold does not: 讲述-01 :ARG1 试图-01; 改造-01 :aspect performance; 改造-01 :end-state 同类; 改造-01 :instrument building; and :op3 阻止-01; 阻止-01; 阻止-01 :aspect performance; 阻止-01 :ARG0 众人; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :mod 成功; 阻止-01 :place 下; 下; 下 :op1 合作-01 ... (1 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共
  you have, the gold does not: 吸引-02 :mod 共
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 到-01 :ARG0 and; and :op1 individual-person; and :op2 博士; 到-01 :ARG1 city; 落成-01 :ARG0 building
  you have, the gold does not: 到-01 :ARG1 and; and :op1 博士; and :op2 individual-person; 到-01 :goal city; 落成-01 :ARG1 building
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91 :ARG2 出现-01; 出现-01 :ARG0 park; 失踪-01 :ARG0 人口
  you have, the gold does not: but-91 :ARG1 出现-01; 失踪-01 :ARG1 人口; 出现-01 :place park
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG1 and; and :op1 余下-01; 余下-01 :ARG0 ethnic-group; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; identity-91 :aspect state; 余下-01 :aspect performance; 逃亡-01 :ARG0 人; 逃亡-01 :ARG1 时代; 查明-01 :ARG0 博士
  you have, the gold does not: and :op1 发现-01; 发现-01 :ARG1 余下-01; 余下-01 :aspect state; 人 :possessor ethnic-group; 余下-01 :mod 仅; 仅; 余下-01 :location? 戴立克; 戴立克; 逃亡-01 :ARG0 person; 逃亡-01 :goal 时代
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: consecutive; consecutive :op1 掳走-01; 势力 :mod person; 壮大-01 :aspect process; consecutive :op2 合成-01; 具-01 :ARG0 人; 具-01; 具-01 :ARG1 智慧; 智慧; 具-01 :aspect state
  you have, the gold does not: and; and :op1 掳走-01; 壮大-01 :aspect performance; 势力 :possessor person; and :op2 合成-01; 具有-01 :ARG0 人; 具有-01; 具有-01 :ARG1 None; None
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: consecutive; consecutive :op1 改造-01; 改造-01 :ARG1 人类; 人类; 人类 :ord ordinal-entity; ordinal-entity :unit 名; 名; identity-91 :ARG1 人类; identity-91 :ARG0 individual-person; identity-91; identity-91 :ARG0 富商; identity-91 :aspect state; identity-91 :aspect state; 改造-01 :ARG2 人 ... (2 more)
  you have, the gold does not: and; and :op1 改造-01; 改造-01 :ARG1 individual-person; individual-person :ord ordinal-entity; identity-91 :ARG2 富商; 改造-01 :end-state 人; 改造-01 :mod 已; 已; and :op2 推举-01; 推举-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: 称-02 :ARG1 感觉-01; 感觉-01 :ARG0 individual-person; identity-91 :ARG0 感情; identity-91 :aspect state; 体验 :possessor ethnic-group; 感觉-01 :temporal 后; 当上-01 :ARG0 individual-person; 当上-01 :ARG1 人; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG0 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 拥有-01 ... (27 more)
  you have, the gold does not: 称-02 :ARG1 当上-01; 当上-01 :ARG1 individual-person; 当上-01 :ARG2 人; 当上-01 :temporal 后; and :op2 感觉-01; 感觉-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG2 感情; and :op3 提倡-01; 提倡-01 :ARG0 person; 提倡-01 :ARG1 合-01; 合-01 ... (25 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 人 :example and; and; and :op1 individual-person; and :op2 等; 打算-01 :purpose thing; 打算-01 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 打算-01; 打算-01 :aspect state; include-91 :ARG2 人; include-91; include-91 :ARG1 None; None; None :op1 individual-person; None :op2 等; consecutive :op2 thing; thing :mod 为此; 为此
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: 同意-01 :aspect performance; and :op2 协助-02; 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 人; 人; 人 :quant 众; 众; 协助-02 :ARG2 逃走-01; 逃走-01 :ARG0 人; 协助-02 :aspect performance
  you have, the gold does not: 同意-01 :aspect state; and :op2 利用-01; 利用-01; 利用-01 :aspect performance; 利用-01 :ARG0 博士; 利用-01 :ARG1 协助-01; 协助-01; 协助-01 :aspect performance; 协助-01 :ARG0 博士; 协助-01 :ARG1 众人; 众人; 协助-01 :ARG2 逃走-01; 逃走-01 :ARG0 众人
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: 回到-01 :ARG1 city-district; consecutive :op2 告诉-01; 发动-01 :ARG1 袭击; 袭击; 袭击 :quant 1; 袭击 :unit 场; 发动-01 :aspect process; consecutive :op3 but-91; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 s13i2; s13i2; 认为-01 :ARG1 可-02; 可-02 ... (9 more)
  you have, the gold does not: 回到-01 :ARG1 and; 回到-01 :goal city-district; consecutive :op2 but-91; but-91 :ARG1 告诉-01; 发动-01 :aspect performance; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :aspect performance; 袭击-01 :ARG0 ethnic-group; 袭击-01 :quant 1; 袭击-01 :unit 场; but-91 :ARG2 认为-02; 认为-02; 认为-02 :aspect state ... (8 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; and :op2 带到-01; 带到-01 :ARG2 实验室; 实验室 :place building; 带到-01 :cause 指令; and :manner 不料
  you have, the gold does not: but-91; but-91 :ARG1 杀害-01; 杀害-01 :mod 也; 也; 杀害-01 :mod 不料; but-91 :ARG2 带到-01; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; ethnic-group :quant 一众; 一众; 带到-01 :goal 实验室; building :part 实验室 ... (4 more)
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG0 individual-person; 继续-01 :ARG1 游说-01; 计划 :mod 合成-01; 合成-01 :aspect process; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01; 退而求其次-01; 退而求其次-01 :ARG0 individual-person; 退而求其次-01 :aspect performance; and :op3 consecutive ... (25 more)
  you have, the gold does not: and :op1 游说-01; 游说-01 :aspect performance; 合成-01 :ARG1 计划; 合成-01 :aspect performance; 游说-01 :mod 继续; 继续; and :op2 指-01; 指-01; 指-01 :aspect performance; 指-01 :ARG0 individual-person; 指-01 :ARG1 and; and :op1 重过新生-01; 重过新生-01; 重过新生-01 :aspect performance ... (18 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and :op2 协助-02; 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 individual-person; 协助-02 :ARG2 注入-01; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 注入-01 :ARG2 人; 人 :mod planet; 死-01 :ARG0 人; 死-01 :mod 已; 成为-01 :ARG2 注入-01 ... (5 more)
  you have, the gold does not: and :op2 协助-01; 协助-01; 协助-01 :aspect performance; 协助-01 :ARG0 博士; 协助-01 :ARG1 individual-person; 协助-01 :ARG2 注入-01; 注入-01 :ARG0 individual-person; 注入-01 :ARG1 人; 死-01 :ARG1 人; 人 :mod 已; 人 :mod 地球人; 地球人; 地球人 :mod planet; 注入-01 :ARG2 DNA ... (18 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and; and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and ... (33 more)
  you have, the gold does not: consecutive; consecutive :op1 解释-01; 解释-01 :aspect performance; 解释-01 :ARG1 需要-02; 需要-02; 需要-02 :aspect state; 需要-02 :ARG0 基因工程; 基因工程; 基因工程 :mod 这; 这; 需要-02 :ARG2 能源; 能源; 能源 :quant 大量; 大量 ... (19 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :mod 已; 已; 完成-01 :temporal 时; 时; 时 :mod 这; 这; 等待-01 :ARG0 人; 人; 人 :refer-number plural; 来临-01 :ARG0 耀斑; 等待-01 :temporal 正在 ... (6 more)
  you have, the gold does not: 完成-01 :aspect performance; 完成-01 :ARG1 基因工程; 基因工程; 等待-01 :aspect activity; 等待-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 来临-01 :aspect state; 来临-01 :ARG1 耀斑; 发现-01 :aspect performance; 发现-01 :ARG1 出现异常-01; 出现异常-01; 出现异常-01 :aspect performance ... (2 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; 变成-01 :aspect process; have-reason-91 :ARG2 and; and ... (19 more)
  you have, the gold does not: consecutive; consecutive :op1 产生-01; 产生-01; 产生-01 :aspect performance; 产生-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 其余; 产生-01 :ARG1 怀疑-01; 怀疑-01 :ARG0 person; 产生-01 :mod 已; 已; consecutive :op2 认为-02 ... (30 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; 制伏-00 :ARG1 individual-person; 制伏-00 :temporal 同时; 制伏-00 :mod 还; 还; 制伏-00 :aspect performance
  you have, the gold does not: 制伏-01; 制伏-01 :aspect performance; 制伏-01 :ARG0 person; 制伏-01 :ARG1 individual-person; 制伏-01 :mod 同时
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; consecutive; consecutive :op1 明白-01; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 指示-02 :aspect performance; 指示-02 :place city-district; 明白-01 :aspect state; 明白-01 :temporal 终于; 终于; consecutive :op2 走到-01; 走到-01 ... (5 more)
  you have, the gold does not: and :op1 明白-01; 明白-01 :aspect performance; 明白-01 :ARG1 指示-01; 指示-01; 指示-01 :aspect performance; 指示-01 :ARG0 博士; 指示-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 指示-01 :location city-district; 指示-01 :temporal 此前; 此前; and :op2 走-01 ... (12 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01; 赶到-01 :ARG0 博士; 博士; 赶到-01 :ARG1 天台; 天台; 赶到-01 :temporal 时; 时; 时 :mod 这; 这; 赶到-01 :mod 也; 也; 赶到-01 :aspect performance ... (27 more)
  you have, the gold does not: empty
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01 :ARG1 奴隶; 奴隶 :mod 猪; 派出-01 :ARG1 试图-01; 试图-01; 试图-01 :ARG0 奴隶; 试图-01 :ARG1 杀掉-01; 杀掉-01 :ARG0 奴隶; 杀掉-01 :aspect process; 试图-01 :aspect endeavor; 派出-01 :temporal 此时; 此时; consecutive :op2 幸免于难-01 ... (11 more)
  you have, the gold does not: and :op1 派出-01; 派出-01 :ARG1 猪; 猪 :ARG0-of? 奴隶; 派出-01 :purpose 杀掉-01; 杀掉-01 :aspect performance; 杀掉-01 :ARG0 猪; and :op2 相救-01; 相救-01; 相救-01 :aspect performance; 相救-01 :ARG0 individual-person; 相救-01 :ARG1 博士; 相救-01 :condition? 下; 下; 下 :op1 出手 ... (4 more)
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: 醒来-01 :ARG0 博士; 后 :ARG0 不久; 醒来-01 :aspect state; 改造-01 :ARG2 ethnic-group
  you have, the gold does not: 醒来-01 :aspect performance; 醒来-01 :ARG1 博士; 后 :op1 不久; 意识-01 :aspect performance; 改造-01 :aspect performance; 改造-01 :ARG0 ethnic-group; 改造-01 :end-state 人; 人; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; have-reason-91 :ARG1 诱使-00; 诱使-00; 诱使-00 :ARG0 博士; 诱使-00 :ARG1 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 诱使-00 :ARG2 来到-01; 来到-01 :ARG0 ethnic-group; 来到-01 :ARG1 剧院; 工作-01 :place 剧院 ... (3 more)
  you have, the gold does not: consecutive; consecutive :op1 深信-01; consecutive :op2 诱使-02; 诱使-02; 诱使-02 :aspect performance; 诱使-02 :ARG0 博士; 诱使-02 :ARG1 ethnic-group; 诱使-02 :ARG2 来到-01; 来到-01 :ARG1 ethnic-group; 来到-01 :goal 剧院; 剧院 :place-of? individual-person; 工作-01 :ARG1 剧院; 工作-01 :aspect performance
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; 试图-01 :ARG1 杀死-01; 杀死-01 :ARG1 博士; 试图-01 :temporal 后; 后 :op1 发现-01; consecutive :op2 舍身取命-00; 舍身取命-00; 舍身取命-00 :ARG0 individual-person; consecutive :op3 救-01; 救-01 :frequency rate-entity-91; rate-entity-91 ... (1 more)
  you have, the gold does not: and; and :op1 发现-01; 发现-01 :aspect performance; 发现-01 :temporal 后; and :op2 杀死-01; 杀死-01 :aspect performance; 杀死-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 杀死-01 :mod 试图; 试图; and :op3 救-01; 救-01 :aspect performance ... (4 more)
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 令-01; 令-01 :ARG0 ethnic-group; 令-01 :ARG1 ethnic-group; 改造-01 :temporal 刚; 令-01 :ARG2 攻击-01; 攻击-01 :ARG1 博士; 博士 ... (10 more)
  you have, the gold does not: but-91 :ARG1 见-01; 见-01 :aspect performance; 见-01 :ARG1 此令; 此令; 见-01 :ARG2 攻击-01; 攻击-01 :aspect performance; 改造-01 :ARG0 ethnic-group; 攻击-01 :ARG1 s27bh; 见-01 :mod 刚; but-91 :ARG2 服从-01; 服从-01 :aspect state; 服从-01 :ARG0 person; person; person :refer-person 3rd ... (1 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG2 加入-02; 加入-02; 加入-02 :ARG0 博士; 博士; 加入-02 :ARG2 基因; 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :aspect performance; 加入-02 :causer have-91; have-91 ... (29 more)
  you have, the gold does not: empty
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01; 不敌-01 :ARG0 ethnic-group; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 强劲; 不敌-01 :aspect state; consecutive :op2 全军覆没-01; 全军覆没-01; 全军覆没-01 :mod 几乎; 全军覆没-01 :aspect state ... (7 more)
  you have, the gold does not: and; and :op1 敌-01; 敌-01; 敌-01 :aspect performance; 敌-01 :ARG0 ethnic-group; 敌-01 :ARG1 火力; 强劲-01 :ARG1 火力; 强劲-01; 强劲-01 :aspect state; 袭击-01 :ARG2 火力; 袭击-01; 袭击-01 :aspect performance; 敌-01 :mod 不; 不 ... (17 more)
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive; consecutive :op1 道别-01; 道别-01 :ARG0 and; and; and :op1 博士; and :op2 individual-person; 道别-01 :ARG1 人; 人; 人 :example and; and; and :op1 individual-person; and :op2 等; consecutive :op2 回到-01; 回到-01 :ARG0 and ... (9 more)
  you have, the gold does not: s30and; s30and :op1 道别-01; 道别-01 :ARG0 博士; 道别-01 :ARG1 培罗拉; 培罗拉; include-91 :ARG2 培罗拉; include-91; include-91 :ARG1 None; None; None :op1 individual-person; None :op2 等; s30and :op2 回到-01; 回到-01 :ARG1 s30and; s30and ... (10 more)
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 改造-01; 改造-01 :ARG2 同类; 改造-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 次; identity-91 :aspect state; and :op2 have-91; have-91 ... (8 more)
  you have, the gold does not: identity-91 :ARG1 这集; 这集; identity-91 :ARG2 首次; 首次; 首次 :ord None; None; None :value 1; and :op2 改造-01; 改造-01 :end-state 同类; and :op3 有-03; 有-03; 有-03 :aspect state; 有-03 :ARG0 ethnic-group; ethnic-group ... (10 more)
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 目睹-01; 目睹-01 :ARG1 成为-01; 成为-01; 成为-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "克拉拉"; name :op2 "·"; name :op3 "奥"; name :op4 "斯瓦尔德"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女子 ... (14 more)
  you have, the gold does not: empty
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 剧集; 剧集; show :part 剧集; show; show :name name; name; name :op1 异世 ... (52 more)
  you have, the gold does not: empty
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 问-01; 问-01 :ARG0 individual-person; 问-01 :ARG1 认识-01; 认识-01; 认识-01 :ARG0 individual-person; 认识-01 :ARG1 博士; 博士; 认识-01 :manner umr-unknown; umr-unknown; 认识-01 :aspect state; 问-01 :ARG2 individual-person; 问-01 :temporal 时 ... (54 more)
  you have, the gold does not: empty
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91; but-91 :ARG1 编写-01; 编写-01 :ARG1 剧本; 剧本; show :part 剧本; 编写-01 :mod 原本; 原本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 出任-01 :ARG0 individual-person; 出任-01 :ARG1 编剧-00; 编剧-00; 编剧-00 :ARG1 show ... (19 more)
  you have, the gold does not: and; and :op1 编写-01; 编写-01 :ARG1 show; show :poss? None; and :op2 出任-01; 出任-01 :aspect performance; 出任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 出任-01 :ARG1 编剧; 编剧; 编剧 :mod show
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and; and :op1 安排-01; 安排-01; 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 背景; 背景 :possessor 集; 集; 集 :mod 这; 这; 设在-01 :ARG2 date-entity; date-entity; date-entity :year 1930 ... (44 more)
  you have, the gold does not: empty
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 观看-01; 观看-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "雷娜"; 观看-01 :ARG1 电影; 电影; 电影 :mod 怪兽; 怪兽; 电影 :temporal 旧时; 旧时; 电影 :quant 一些; 一些 ... (40 more)
  you have, the gold does not: empty
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91 :ARG0 and; and; and :op1 稿; 稿; 集 :part 稿; 集; 集 :mod 这; 这; 稿 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; and :op2 剧本; 剧本; 剧本 :mod 最终 ... (3 more)
  you have, the gold does not: have-91 :ARG1 初稿; 初稿; 初稿 :ord None; None; None :value 1; 初稿 :ARG2? None; have-91 :ARG2 出入; 出入 :mod 有; 有
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; but-91; but-91 :ARG1 打算-01; 设在-01 :ARG0 individual-person; 设在-01 :ARG2 内; 内 :op1 酒吧; 设在-01 :aspect state; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 individual-person; individual-person ... (40 more)
  you have, the gold does not: and :op1 打算-01; 设在-01 :aspect performance; 设在-01 :ARG2 酒吧; 酒吧 :mod 内; 打算-01 :mod 起初; 起初; and :op2 认为-02; 认为-02; 认为-02 :aspect state; 认为-02 :ARG0 person; person; 制作-01 :ARG0 person; 制作-01; 制作-01 :aspect performance ... (21 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 删除-01; 删除-01 :ARG1 情节; 情节; 发现-01 :ARG0 情节; 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "塔罗拉" ... (30 more)
  you have, the gold does not: empty
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: 取景-01 :ARG1 city; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 集 :part 镜头; 集; 集 :mod 这; 这; 包括-01 :ARG0 镜头; 包括-01 :aspect state
  you have, the gold does not: 取景-01 :aspect performance; 取景-01 :ARG1 镜头; 取景-01 :place city; 取景-01 :mod 都; 都; and :op2 包括-01; 包括-01 :aspect performance; 包括-01 :ARG0 地点; 地点; 地点 :mod 镜头; 镜头
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 众多-01; 众多-01 :ARG0 地点; 地点; 拍摄-01 :place 地点; 拍摄-01; 拍摄-01 :aspect habitual; 众多-01 :aspect state; but-91 :ARG1 完成-01; 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name ... (24 more)
  you have, the gold does not: empty
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; 取景-01 :ARG1 country; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 其余 :part 镜头; 位于-01 :ARG0 park; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 充当-01 :aspect state; 拍摄-01 :place city ... (2 more)
  you have, the gold does not: 取景-01 :aspect performance; 取景-01 :ARG1 镜头; 镜头 :quant 其余; 取景-01 :place country; 充当-01 :aspect performance; park :location city; 拍摄-01 :aspect performance; 剧院 :location city; name :op1 "朗"; name :op2 "达喀尔"; name :op3 "嫩"; name :op4 "塔夫"
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: 拍摄-01 :ARG1 实景; 实景; 集 :part 实景; 集; 集 :mod 这; 这; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间; 之间; 之间 :op1 地标; 地标 :quant 一些 ... (8 more)
  you have, the gold does not: 拍摄-01 :aspect performance; 拍摄-01 :ARG1 这集; 这集; but-91 :ARG2 and; and; and :op1 考虑-01; 考虑-01 :aspect performance; 考虑-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; person :mod? None; 考虑-01 :ARG1 剧情; 剧情 :ARG1-of? 需要-02 ... (4 more)
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and; and :op1 看到-01; 看到-01; 看到-01 :ARG1 正面; 正面; building :part 正面; building; building :name name ... (43 more)
  you have, the gold does not: empty
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; but-91; but-91 :ARG1 有限-01; 有限-01; 有限-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 and; and; and :op1 work-of-art; work-of-art; work-of-art :name name ... (26 more)
  you have, the gold does not: empty
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01 :ARG1 集; 集; 集 :mod 这; 这; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :aspect performance; 遇到-01 :ARG0 拍摄-01; 拍摄-01 :ARG1 过程; 过程; 过程 :possessor 这集; 这集
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 but-91; 停泊-01 :ARG0 ship; ship; ship :name name; name :op1 "TARDIS"; 停泊-01 :ARG1 屋顶; theater :part 屋顶 ... (27 more)
  you have, the gold does not: consecutive; consecutive :op1 首先; 首先; 首先 :topic 经费; 问题-01 :ARG1 经费; 问题-01; 问题-01 :aspect state; consecutive :op2 but-91; 停泊-01 :aspect performance; 停泊-01 :ARG1 TARDIS; TARDIS; TARDIS :name? None; 停泊-01 :place 屋顶; 剧院 :part 屋顶 ... (8 more)
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 发现-01; 发现-01; 发现-01 :ARG0 剧组; 剧组; 发现-01 :ARG1 准备-01 ... (29 more)
  you have, the gold does not: empty
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 剧组; 要求-01 :ARG1 演员; 演员; 要求-01 :ARG2 戴上-01; 戴上-01; 戴上-01 :ARG0 演员; 戴上-01 :ARG1 手套; 手套; 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01 ... (14 more)
  you have, the gold does not: empty
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and :op1 难题; 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01 :ARG1 幕; 幕; 幕 :quant 1; 幕 :mod 其中; 其中 ... (11 more)
  you have, the gold does not: and :op1 拍摄-01; 拍摄-01 :aspect performance; 拍摄-01 :ARG1 难题; 难题 :mod 还有; 还有; and :op2 延迟-01; 延迟-01 :aspect performance; 延迟-01 :ARG1 拍摄-01; 拍摄-01 :aspect performance; 拍摄-01 :location 中央公园; 中央公园; 中央公园 :part-of? 一幕; 一幕; 延迟-01 :cause 不足-01 ... (3 more)
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 首播-01 :ARG0 company; 吸引-02 :ARG0 show; and :op3 名列-01; 名列-01; 名列-01 :ARG0 show; 名列-01 :ARG1 ordinal-entity; 名列-01 :place 排行榜; 排行榜; 排行榜 :mod 收视; 排行榜 :temporal 星期; 名列-01 :aspect state
  you have, the gold does not: 首播-01 :place company; 吸引-02 :ARG0 集; 集; 集 :mod 这; 这; and :op3 排行-01; 排行-01; 排行-01 :aspect state; 排行-01 :ARG1 ordinal-entity; 排行-01 :location 榜; 榜; 榜 :mod 收视; 榜 :mod 星期
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 得分-00; 得分-00; 得分-00 :ARG0 集; 集; 集 :mod 这; 这; 得分-00 :aspect performance; identity-91 :ARG2 score-entity; score-entity; score-entity :value 85; score-entity :unit 分; 分 ... (9 more)
  you have, the gold does not: and :op1 得分-01; 得分-01; 得分-01 :aspect state; 得分-01 :ARG1 这集; 这集; 得分-01 :ARG2 score-on-scale-91; score-on-scale-91; score-on-scale-91 :ARG1 85; score-on-scale-91 :ARG3 100; 满意-01 :ARG0 person; person; 影评 :ARG0 person; 影评; person :refer-number plural ... (2 more)
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: and; and :op1 给-01; 给-01; 给-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "特"; name :op2 "拉维斯"; name :op3 "·"; name :op4 "费科"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 company ... (79 more)
  you have, the gold does not: empty
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: and; and :op1 给-01; 给-01; 给-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 newspaper; newspaper; newspaper :name name ... (112 more)
  you have, the gold does not: empty
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and; and :op1 喜欢-01; 喜欢-01; 喜欢-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "尼克"; name :op2 "·"; name :op3 "里昂斯"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 magazine; magazine ... (41 more)
  you have, the gold does not: empty
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and; and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; book; book :name name; name; name :op1 "谁"; name :op2 "是"; name :op3 "博士" ... (47 more)
  you have, the gold does not: empty
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: 欣赏-01 :ARG1 and; and; and :op1 企图-01; 企图-01; 企图-01 :ARG0 ethnic-group; 企图-01 :ARG1 改造-01; 改造-01; 改造-01 :ARG1 人类; 人类; 改造-01 :aspect process; 企图-01 :aspect state; and :op2 设在-01; 设在-01; 设在-01 :ARG1 背景 ... (26 more)
  you have, the gold does not: 欣赏-01 :ARG1 改造人类; 改造人类; 改造人类 :ARG0 ethnic-group; but-91 :ARG2 认为-02; 认为-02; 认为-02 :aspect state; 认为-02 :ARG0 作者; 认为-02 :ARG1 发挥-01; 发挥-01 :polarity -; 发挥-01 :ARG1 两点; 两点; 两点 :quant 2; but-91 :mod 尽管; 尽管
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01; 满意-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 满意-01 :ARG1 集; 集; 集 :mod 这; 这; 满意-01 :mod 总括而言; 总括而言; 满意-01 :aspect state
  you have, the gold does not: empty
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (author :full-affirmative identity-91(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 重-02(s2)); (author :full-affirmative have-91(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (author :full-affirmative 合作-01(s3)); (author :full-affirmative 阻止-02(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (author :full-affirmative 收看-01(s4)); (集(s3) :same-entity 集(s4)); (继承-01(s3) :overlap 到-01(s5)); (到-01(s5) :overlap 见证-01(s5)); (show(s3) :same-entity 集(s5)) ... (575 more)
  you have, the gold does not: (date-entity(s1) :contained 播放-01(s1)); (present-reference :overlap 饰演-01(s2)); (author :full-affirmative 饰演-01(s2)); (author :full-affirmative 阻止-01(s3)); (博士(s2) :same-entity 博士(s3)); (author :full-affirmative 落成-01(s5)); (提到-01(s5) :after 出现-01(s6)); (发现-01(s7) :after 掳走-01(s8)); (individual-person(s2) :same-entity individual-person(s9)); (individual-person(s9) :same-entity person(s9)); (改造-01(s9) :after 称-02(s10)); (individual-person(s10) :same-entity person(s10)); (称-02(s10) :after 打算-01(s11)); (person(s10) :same-entity 合成-01(s11)); (打算-01(s11) :after 利用-01(s12)); (author :full-affirmative 同意-01(s12)); (author :full-affirmative 利用-01(s12)); (author :full-affirmative 协助-01(s12)); (利用-01(s12) :after 回到-01(s13)); (author :full-affirmative 发动-01(s13)); (author :neutral-affirmative 化解-01(s13)); (回到-01(s13) :after 杀害-01(s14)); (杀害-01(s14) :after 游说-01(s15)); (author :full-affirmative 指-01(s15)); (游说-01(s15) :after 同意-01(s16)); (author :full-affirmative 协助-01(s16)); (博士(s14) :same-entity 博士(s16)); (同意-01(s16) :after 解释-01(s17)) ... (35 more)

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
