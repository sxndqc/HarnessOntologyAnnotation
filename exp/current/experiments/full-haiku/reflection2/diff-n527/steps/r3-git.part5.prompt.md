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
- 因此 between two clauses, 由于 / 因为 … 所以, and A 致使 B → (have-cause-91 :ARG1 result :ARG2 cause). This holds even when an agent acts on the cause: the t0011 gold wrote have-cause-91 for 由于 银两 有限 … 所以 当局 设立 节孝祠 and for both other 由于 / 因为 … 所以 sentences. But when 导致 is the main verb of a simple clause (X 的 袭击 导致 数万 人 被 驱逐) → (导致-01 :ARG1 cause :ARG2 result :aspect performance), as in the t0017 gold. Keep have-reason-91 only for a stated motive with no 所以 (当局 认为 X ， 因此 加入 条款; 有见于 X ， 公司 改革). 由于 X 等 缘故 → :cause (缘故 :ARG2-of (include-91 :ARG1 X)) on the main event.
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
- Write every graph INDENTED, one role per line, never a whole graph on one line. Run 2 of t0013 and run 2 of t0014 wrote one-line graphs and left dozens of nodes bare: (里氏), (该), (同性), (某些), (identity-91 …), (have-org-role-91 …), (include-91 …), (达到-01 …). The runs that wrote indented graphs almost never did. Coref triples use only variables copied from the graphs: never invented ones such as s3tn-ref.
- A verb PropBank lacks, and that cannot be split into verbs it has, still takes -01 in the gold, never -00: 停驶-01, 失联-01, 移除-01, 外宿-01. PropBank verbs seen as -00 in the runs: 返校-01, 保暖-01 (ARG0 the thing that keeps warm), 收礼-01, 着重-01, 避寒-01, 半倒-01 (one predicate; never 倒-01 :mod 半).
- 婚姻 (只能) 是 一 男 一 女 之间 / 视 婚姻 为 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant (一)) :op2 (女 :quant (一)))) :ARG2 (婚姻)), with 只能 as :mod. Never identity-91 here.
- 强制 要求 X / 不 强制 要求 校服 → (要求-01 :ARG1 X :manner (强制) :polarity -). 强制 is 强制-01 only when it is the only verb (强制 学生 穿 校服, 强制 校服).
- A city's bureau or department is a plain noun with its place: 广州 市 教育局 → (教育局 :place (city :name (name :op1 "广州" :op2 "市"))); 泉州 教育局, 教育 部门 likewise. Never a named government-organization. 全 台 → (region :name (name :op1 "全" :op2 "台")). More token splits: 保暖服 → (服 :mod (保暖)); 热饮 → (饮 :mod (热)).
- News reports AND encyclopedia / Wikipedia-style articles (anything that is not a narrated fiction plot): give the main event of EVERY sentence its own (document-creation-time :before e), and chain only events inside the same sentence. NEVER write a triple that links two different sentences (s1x :after s2y, s5f :after s6st …): the t0013, t0015, t0016, t0017 and t0018 golds have none. Both runs of t0018 chained s12→s13→…→s29 again and lost all of those triples. In t0017 the gold even linked embedded events straight to DCT: (document-creation-time :before e). Before writing a temporal triple, check that both of its variables carry the same sentence number (or that one end is a constant).
- In news reports, events under 要求 / 提醒 / 应 / 宜 / 可以 get (author :full-affirmative e), or :full-negative when the event carries :polarity -. Never partial- or neutral- for them (t0015 gold).
- 开始 / 继续 + verb: the started or continued event is the head and 开始 / 继续 hangs under it: 反对派 开始 联合 → (联合-01 :ARG0 (反对派) :ARG1-of (开始-01 :aspect performance)); 缅军 开始 面临 问题 → (面临-01 … :ARG1-of (开始-01)); 继续 进行 → (进行-01 :ARG1-of (继续-01)). Never make 开始-01 / 继续-01 the root with the verb as its ARG1. 政变 is always the event 政变-01, never a plain noun.
- Forms from t0016: 各区 is one token → (各区 :part (city 香港)), never (区 :mod 各). 送院 → one predicate 送院-00. 无需 / 不必 + V → (V :polarity -) with no 需要 node. A need with no needer (站点 需要 关闭) → (需要-01 :ARG1 (关闭-01 …) :aspect state). 降 暴雨 / 下 暴雨 → 降-01 / 下-05. 恰逢 X → :temporal (恰逢 :op1 X), never 恰逢-00.
- A verb + 着 / 著 that describes a scene (洪水 浸泡 著 电梯; 漂浮 着 杂物), and being trapped (被 困 于 站内), take :aspect state, not activity or performance.
- A list ending in 等 under a broad category word (孟加拉 、 印度 和 泰国 等 邻国; 谬杭 等 地区) → (邻国 :example (and :op1 … :op3 …)), with no 等 node, as in the t0017 gold. Keep include-91 with (等) for 等 人 / 等 语言 lists.
- A concept is ONE token with no space inside: never `(x / 加沙 地带)`. A multi-token place is a named entity or a :mod chain. Every variable you point to must be defined in the same sentence: run 1 of t0018 lost the WHOLE of sentence 8 to `(s8gg2 / 加沙 地带)` and an undefined `s8g2`, and run 2 used s8gaza, s11o2 and s20q, none of them defined. When you want to reuse a node, check that its variable appears earlier in that graph; otherwise write a new node.
- Entity concepts nested inside roles need variables too: `:ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆))`, `:extent (s18d / distance-quantity :quant 2.43 :unit (s18k / 公里))`, `:quant (s6q / 二) :unit (s6u / 代)`, `:quant (s25q / 有)`. Run 1 of t0018 wrote every ordinal-entity bare, and run 2 wrote `:unit (辆)`, `(identity-91`, `(have-91` and `distance-quantity` bare.
- 以方 / 以色列 方面 / 美方 → the named country node itself (country "以色列"), with no 方 node. A bare country word such as 以色列 is always (country :name …), never a plain (以色列) node. 哈马斯 → armed-organization.
- Members picked out of a group: 遇难者 中 1 人 为 A ， 1 人 来自 B … → (include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 …) :ARG2 (遇难者)); 31 人 死亡 ， 其中 27 人 为 儿童 → (人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童))))). Never :part-of. 来自 X → (来自-01 :ARG0 person :ARG1 X). X 籍 / X 国籍 → (nationality :name …), not country.

## Edits so far (most recent last)

- applied modify: Runs again chained s1→s2→… in t0016 and t0017; gold never does
- applied add: t0017 gold used ARG1-of 开始/继续 three times; both runs made them the root and wrote 政变 as a noun
- applied modify: t0017 gold used have-concession-91 / :concession for a trailing 尽管; runs wrote but-91
- applied modify: t0017 gold kept 导致-01 as a verb; the runs followed the old ban
- applied modify: t0017 gold used military for 缅军 and other armed groups; runs wrote armed-organization or 军队+country
- applied add: Both t0016/t0017 runs split 各区 and 送院, kept 需要 for 无需, and wrote 降-03 and 恰逢-00
- applied add: t0016 gold gave state to these; runs gave activity or performance
- applied modify: Both t0016 runs converted 一亿五千万 to digits; gold kept it as written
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

The practice material is given to you in 11 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

## Practice document 12 (zh-t0003)

The document, one sentence per line: the sentence number, a tab, its words.

1	城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。
2	该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 地区 的 列治文山 设有 分部 。
3	该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以 有线 电视 、 宽带 电视 和 卫星 电视 接收 ， 后者 于 启播 初期 则 在 贝尔 公司 的 宽带 电视 系统 播放 。
4	与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。
5	城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。
6	该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。
7	世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 。
8	该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。
9	世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙 之父 ） 于 多伦多 创办 的 加拿大 中文 电视 有限 公司 （ 简称 「 中文 电视 」 ） 。
10	而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 中文 电视 的 牌照 上 加入 条款 ， 限制 该台 于 启播 两年 内 不能 于卑诗省 落地 ， 令 世界 电视 得以 维持 其 省内 唯一 中文 电视台 的 地位 。
11	温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 资产 ， 并 同时 以 380 万元 收购 国泰 电视 。
12	两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌照 改组 为 城市 电视 ， 而 原属 中文 电视 的 全国性 电视 牌照 则 改组 为 新 时代 电视 。
13	改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 制作 一些 本地 节目 。
14	新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。
15	罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。
16	然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。
17	有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 普通话 频道 ， 对象 由 讲 粤语 的 香港 移民 转移 为 讲 普通话 的 中国 移民 和 台湾 移民 ， 并 改为 播放 中国 大陆 和 台湾 电视台 制作 的 节目 。
18	粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。
19	城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。
20	申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。
21	该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时代坊 商场 ， 全面 采用 了 数码制式 的 摄影 用具 。
22	城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放 普通话 节目 。
23	申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。
24	新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 5 月 23 日以 「 城市 2 高清 台 」 的 名义 启播 。
25	城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。
26	为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。
27	除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。
28	城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并 于 当晚 11 : 30 （ 星期六 11 : 40 、 星期日 11 : 50 ） 回放 。
29	节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。
30	此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 种类 的 节目 ， 包括 《 在 加 学 英语 》 、 《 城市 大 视界 》 、 《 专家 来 开讲 》 、 《 枫华 博览 》 、 《 都市 有约 》 、 《 新 枫采 》 、 《 家国 纵横 》 和 《 两岸 三地 加国 情 》 。
31	城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台 :quant 1 :unit (s1u / 间) :mod (s1sf / 收费)
            :place (s1co / country :name (s1con / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01 :ARG0 s1c
        :medium (s1l / language :name (s1ln / name :op1 "普通话"))
        :temporal (s1ts / 时段 :quant (s1dp / 大部分))
        :aspect habitual)
    :op3 (s1se / 设-01 :ARG0 s1c
        :ARG1 (s1ti / 时段 :mod (s1nd / 节目
            :medium (s1an / and
                :op1 (s1kr / language :name (s1krn / name :op1 "韩语"))
                :op2 (s1vi / language :name (s1vin / name :op1 "越南语")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东 :possessor (s2tt / 台 :mod (s2g / 该))
            :ARG1-of (s2d / have-degree-91 :ARG2 (s2da / 大) :ARG3 (s2mx / 最)))
        :ARG2 (s2gp / company
            :name (s2gn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :mod (s2z / 子公司 :part-of (s2p / company
                :name (s2pn / name :op1 "新" :op2 "时代" :op3 "集团"))))
        :aspect state)
    :op2 (s2sz / 设-01 :ARG1 (s2hq / 总部)
        :ARG3 (s2c / city :name (s2cn / name :op1 "列治文")
            :part-of (s2lr / local-region :name (s2lrn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2pv / province :name (s2pvn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2c2 / city :name (s2c2n / name :op1 "列治文山")
            :part-of (s2lr2 / local-region :name (s2lr2n / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2pv2 / province :name (s2pv2n / name :op1 "安大略省"))))
        :ARG2 (s2fb / 分部)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h / have-91
        :ARG1 (s3t / 台 :mod (s3g / 该))
        :ARG2 (s3ch / 频道 :quant 2 :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91 :mod (s3fb / 分别)
        :ARG1 s3ch
        :ARG2 (s3an / and
            :op1 (s3m1 / 频道 :mod (s3mz / 主)
                :ARG1-of (s3b1 / 播放-01 :manner (s3sd / 标清)))
            :op2 (s3m2 / company
                :name (s3mn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3b2 / 播放-01 :manner (s3sh / 高清))))
        :aspect state)
    :op3 (s3r / 接收-01 :ARG1 s3m1
        :place (s3qg / 全国)
        :instrument (s3an2 / and
            :op1 (s3yx / 电视 :mod (有线))
            :op2 (s3kd / 电视 :mod (宽带))
            :op3 (s3wx / 电视 :mod (卫星)))
        :mod (s3k / 可)
        :aspect habitual)
    :op4 (s3p / 播放-01 :ARG0 s3m2
        :ARG1 s3m2
        :place (s3sy / 系统 :possessor (s3bl / company :name (s3bln / name :op1 "贝尔" :op2 "公司"))
            :mod (s3dy / 电视 :mod (宽带)))
        :temporal (s3cc / 初期 :op1 (s3q / 启-01 :ARG0 s3m2 :ARG1 (s3bo / 播-01 :ARG0 s3m2)))
        :mod (s3ze / 则)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4c / 频道 :quant 2 :unit (s4u / 条)
            :possessor (s4ct / company :name (s4cn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4m / 频道 :mod (s4z / 主)
            :possessor (s4st / company :name (s4sn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :aspect state)
    :op2 (s4p / 播放-01 :ARG0 s4c
        :place (s4q / 全国)
        :mod (s4g / 各自)
        :instrument (s4x / 讯号 :mod (s4y / 同一))
        :aspect habitual)
    :op3 (s4n / 设-01 :polarity -
        :ARG1 (s4ad / and
            :op1 (s4e / 版 :mod (country-region :name (s4en / name :op1 "加东")))
            :op2 (s4w / 版 :mod (country-region :name (s4wn / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史 :possessor (s5c / company :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5cy / city :name (s5cyn / name :op1 "温哥华")))
    :mod (s5k / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6l / individual-person :name (s6ln / name :op1 "刘天均"))
        :ARG1 (s6st / 台 :mod (s6o / 该))
        :aspect performance)
    :op2 (s6h / 获-01
        :ARG0 s6st
        :ARG1 (s6fa / 发放-01
            :ARG0 (s6g2 / government-organization
                :name (s6gn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会"))
            :ARG1 (s6lic / 牌照 :mod (地区性)
                :mod (s6tv / 电视 :mod (收费)))
            :ARG2 s6st)
        :temporal (s6y / date-entity :year 1982)
        :aspect performance)
    :op3 (s6k / 启-01
        :ARG0 s6st
        :ARG1 (s6bo / 播-01 :ARG0 s6st)
        :temporal (s6tn / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限制-01
        :ARG1 (s7f / 范围 :mod (s7b / 广播-01
            :ARG0 (s7wt / company :name (s7wn / name :op1 "世界" :op2 "电视"))))
        :place (s7p / province :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7wt
        :ARG1 (s7cm / 社群 :mod (s7sm / 族裔 :mod (少数))
            :place (s7in / 内 :op1 s7p))
        :medium (s7lg / 语言
            :ARG2-of (include-91
                :ARG1 (s7an / and
                    :op1 (s7ym / language :name (s7ymn / name :op1 "粤语"))
                    :op2 (s7gy / language :name (s7gyn / name :op1 "国语"))
                    :op3 (s7pj / language :name (s7pjn / name :op1 "旁遮普语"))
                    :op4 (s7d / 等))))
        :aspect habitual)
    :op3 (s7sz / 设-01
        :ARG1 (s7zt / 总部)
        :ARG3 (s7rd / road :name (s7rdn / name :op1 "甘比街")
            :part-of (s7ct / city :name (s7ctn / name :op1 "温哥华市")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8ap / 允许-01 :polarity -
        :ARG1 (s8t / 台 :mod (s8g / 该))
        :ARG2 (s8pl / 播放-01 :ARG0 s8t :ARG1 (s8ad / 广告))
        :temporal (s8dy / 当年)
        :aspect state)
    :op2 (s8rs / 收入
        :source (s8fee / 收费-01 :ARG1 (s8hu / 户 :mod (s8dx / 定义))))
    :op3 (s8cx / 取消-01
        :ARG1 (s8lm / 限制 :mod (s8c / 此))
        :temporal (s8yr / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9c / company :name (s9cn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lic / 牌照 :mod (全国性) :mod (中文)
            :mod (s9ss / 电视 :mod (收费)))
        :ARG2 (s9crtc / government-organization :name (s9crn / name :op1 "CRTC"))
        :temporal (s9y1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9l / 批-01
        :ARG0 (s9dq / 当局)
        :ARG1 (s9g / 予-01
            :ARG1 s9lic
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cr / 创办-01
                    :ARG0 (s9cj / individual-person :name (s9cjn / name :op1 "章建国"))
                    :place (s9ci / city :name (s9cin / name :op1 "多伦多")))
                :ARG1-of (identity-91
                    :ARG2 (s9ab / company :name (s9abn / name :op1 "中文" :op2 "电视")))))
        :temporal (s9y2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10j / 处于-01
        :ARG1 (s10ye / 业 :mod (广播)
            :possessor (s10cn / company :name (s10cnn / name :op1 "加拿大" :op2 "中文" :op3 "电视")))
        :ARG2 (s10qj / 阶段 :mod (起步))
        :temporal (s10dn / 当年)
        :aspect state)
    :op2 (s10h / have-reason-91
        :ARG1 (s10jr / 加入-02
            :ARG0 (s10dq / 当局)
            :ARG1 (s10tk / 条款)
            :ARG2 (s10sh / 上 :op1 (s10lc / 牌照 :possessor (s10zh / company :name (s10zhn / name :op1 "中文" :op2 "电视")))))
        :ARG2 (s10rz / 认为-01
            :ARG0 s10dq
            :ARG1 (s10zc / 支持-01
                :ARG0 (s10dz / local-region :name (s10dzn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10ds / 电视台 :quant 2 :unit (s10dg / 间) :mod (中文)
                    :ARG0-of (s10jz / 竞争-01 :mod (s10xh / 相互)))
                :mod (s10nd / 难以)
                :aspect state))
        :aspect state)
    :op3 (s10ll / 限制-02
        :ARG0 s10tk
        :ARG1 (s10cs / 台 :mod (s10gx / 该))
        :ARG2 (s10lb / 落地-01 :polarity -
            :ARG1 s10cs
            :place (s10pv / province :name (s10pvn / name :op1 "卑诗省"))
            :temporal (s10nw / 内 :op1 (temporal-quantity :quant 2 :unit (s10nu / 年)))
            :mod (s10bu / 不能))
        :aspect habitual)
    :op4 (s10ra / 让-02
        :ARG0 s10ll
        :ARG1 (s10wt / 世界 :mod (s10wx / 电视))
        :ARG2 (s10wz / 维持-01
            :ARG0 s10wt
            :ARG1 (s10dd / 地位 :mod (唯一)
                :ARG1-of (identity-91
                    :ARG2 (s10dz2 / 电视台 :mod (中文) :mod (唯一)
                        :place (s10in / 内 :op1 s10pv))))
            :aspect state)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 宣布-01
        :ARG0 (s11and / and
            :op1 (s11g / company
                :name (s11gn / name :op1 "新" :op2 "时代集团")
                :possessor (s11f / individual-person
                    :name (s11fn / name :op1 "冯永发")
                    :ARG1-of (identity-91
                        :ARG2 (s11ms / 商人 :mod (华裔)
                            :place (s11vc / city :name (s11vcn / name :op1 "温哥华")))))))
            :op2 (s11tv / company :name (s11tvn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11sy / 收购-01
            :ARG0 s11and
            :ARG1 (s11zc / 资产 :possessor (s11cw / company :name (s11cwn / name :op1 "中文" :op2 "电视")))
            :instrument (s11mm / monetary-quantity :quant 9250000 :unit (s11jr / 加元)))
        :temporal (s11yr / date-entity :year 1992)
        :aspect performance)
    :op2 (s11sn / 收购-01
        :ARG0 s11and
        :ARG1 (s11gt / company :name (s11gtn / name :op1 "国泰" :op2 "电视"))
        :instrument (s11mo / monetary-quantity :quant 380 :unit (s11wy / 万元))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12c / government-organization :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12j / 交易 :quant 2 :unit (s12y / 项))
        :temporal (s12t / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12f / 分别)
        :aspect performance)
    :op2 (s12q / 改组-01
        :ARG1 (s12ls / 牌照 :mod (地区性) :mod (电视)
            :possessor (s12gu / company :name (s12gun / name :op1 "国泰" :op2 "电视"))
            :end-state (s12cs / company :name (s12csn / name :op1 "城市" :op2 "电视")))
        :temporal (s12sj / 随后)
        :mod (s12yi / 亦)
        :aspect performance)
    :op3 (s12r / 改组-01
        :ARG1 (s12lu / 牌照 :mod (全国性)
            :possessor (s12zs / company :name (s12zsn / name :op1 "中文" :op2 "电视")))
        :end-state (s12xs / company :name (s12xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :mod (s12ze / 则)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13g / 广播-01
            :ARG0 (s13st / company :name (s13sn / name :op1 "城市" :op2 "电视"))
            :place (s13in / 内 :op1 (s13pv / province :name (s13pvn / name :op1 "卑诗省")))
            :temporal (s13af / 后 :op1 (s13rf / 改组-01 :ARG1 s13st))
            :mod (s13jx / 继续)
            :aspect habitual)
        :op2 (s13v / 服务-01
            :ARG0 s13st
            :medium (s13lg / and
                :op1 (s13yy / language :name (s13yyn / name :op1 "粤语"))
                :op2 (s13pt / language :name (s13ptn / name :op1 "普通话")))
            :mod (s13zy / 主要)
            :aspect habitual)
        :op3 (s13k / 开始-01
            :ARG1 (s13b2 / 播放-01
                :ARG0 s13st
                :ARG1 (s13yx / 节目
                    :possessor (s13ys / company :name (s13ysn / name :op1 "亚洲" :op2 "电视")))))
        :aspect state)
    :ARG2 (s13m / 制作-01
        :ARG0 s13st
        :ARG1 (s13jd / 节目 :quant (s13yxi / 一些) :mod (本地))
        :mod (s13ye / 也)
        :mod (s13hu / 会)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14c / company :name (s14cn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14c
        :ARG1 (s14st / company :name (s14sn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14lz / company :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团")))
    :purpose (s14fz / 发展-05
        :ARG0 s14c
        :ARG1 (s14nw / company :name (s14nwn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14jz / 集中))
    :temporal (s14y / date-entity :year 1995)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15l / company :name (s15ln / name :op1 "罗渣士"))
        :ARG1 (s15z / 转型-03
            :ARG1 (s15t / thing :refer-number singular :refer-person 3rd)
            :source (s15tv / 台 :mod (s15ty / 电视 :mod (有线)))
            :end-state (s15fq / 频道 :mod (地面) :mod (广播))
            :aspect performance)
        :temporal (s15dn / 当时)
        :aspect state)
    :op2 (s15j / 加入-02
        :ARG0 s15l
        :ARG1 (s15dy / 电视节目
            :medium (s15y / 语言 :quant 11 :unit (s15yu / 种)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG1 (s16c / 改变-01
        :ARG0 (s16n / company :name (s16nn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16ch / 初衷)
        :temporal (s16hl / 后来)
        :aspect performance)
    :ARG2 (s16h / have-reason-91
        :ARG1 (s16g / 告吹-01 :ARG1 (s16pl / 计划))
        :ARG2 (s16bb / 表示-01
            :ARG0 s16n
            :ARG1 (s16fg / 放弃-01 :polarity -
                :ARG0 s16n
                :ARG1 (s16pa / 牌照 :possessor (s16cx / company :name (s16cxn / name :op1 "城市" :op2 "电视")))
                :quote s16bb
                :aspect performance)
            :place (s16lz / 听证会 :mod (s16cr / government-organization :name (s16crn / name :op1 "CRTC")))
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17h / have-reason-91
        :ARG1 (s17g / and
            :op1 (s17gg / 改革-01
                :ARG0 (s17st / company :name (s17sn / name :op1 "城市" :op2 "电视"))
                :mod (s17zd / 再度))
            :op2 (s17zh / 转型-03
                :ARG1 s17st
                :end-state (s17pt / 频道 :quant 1 :unit (s17ge / 个) :mod (全)
                    :medium (s17lg / language :name (s17lgn / name :op1 "普通话")))
                :temporal (s17dt / date-entity :year 1998 :month 6 :day 1)
                :aspect performance)
            :op3 (s17zy / 转移-01
                :ARG1 (s17dx / 对象)
                :source (s17mi / 移民 :ARG0-of (s17y / 讲-01 :ARG1 (s17yy / language :name (s17yyn / name :op1 "粤语")))
                    :mod (s17hk / city :name (s17hkn / name :op1 "香港")))
                :end-state (s17ml / 移民 :ARG0-of (s17y2 / 讲-01 :ARG1 (s17pth / language :name (s17pthn / name :op1 "普通话")))
                    :mod (s17cn / country-region :name (s17cnn / name :op1 "中国大陆")))
                :aspect performance))
        :ARG2 (s17zl / 增加-01
            :ARG1 (s17ym / 移民
                :source (s17an / and
                    :op1 (s17cr / country-region :name (s17crn / name :op1 "中国"))
                    :op2 (s17tw / country-region :name (s17twn / name :op1 "台湾")))
                :ARG0-of (s17cao / 操-01 :ARG1 (s17pth2 / language :name (s17pthn2 / name :op1 "普通话"))))
            :mod (s17zj / 逐渐)
            :aspect process)
        :aspect performance)
    :op2 (s17bo / 播放-01
        :ARG0 s17st
        :ARG1 (s17jm / 节目
            :ARG1-of (制作-01
                :ARG0 (s17an2 / and
                    :op1 (s17zg / country-region :name (s17zgn / name :op1 "中国大陆"))
                    :op2 (s17tv / 电视台 :place (s17tw2 / country-region :name (s17twn2 / name :op1 "台湾"))))))
        :mod (s17bi / 并)
        :aspect habitual))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18r / 顶替-01
        :ARG1 (s18nt / company :name (s18nn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18mk / 市场 :mod (电视)
            :possessor (s18im / 移民 :mod (s18hk / city :name (s18hkn / name :op1 "香港"))
                :ARG0-of (s18yy / 讲-01 :ARG1 (s18ye / language :name (s18yen / name :op1 "粤语")))))
        :aspect state)
    :op2 (s18b / 播放-01
        :ARG0 s18nt
        :ARG1 (s18jm / 节目 :quant (s18xb / 小部分)
            :possessor (s18ya / company :name (s18yan / name :op1 "亚洲" :op2 "电视")
                :place (s18yc / city :name (s18ycn / name :op1 "香港"))))
        :mod (s18yi / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19st / company :name (s19sn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改变-01
        :ARG1 (s19lic / 牌照 :possessor s19st)
        :source (s19ly / 电视 :mod (收费) :mod (地区性))
        :end-state (s19qy / 电视 :mod (收费) :mod (全国性)))
    :ARG2 (s19c / government-organization :name (s19cn / name :op1 "CRTC"))
    :temporal (s19y / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 批-01
        :ARG1 (s20c / 申请-01)
        :temporal (s20y / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20d / 开始-01
        :ARG1 (s20p / 播放-01
            :ARG0 (s20st / company :name (s20sn / name :op1 "城市" :op2 "电视"))
            :place (s20q / 全国))
        :mod (s20yi / 亦)
        :temporal (s20f / 秋季 :mod (同年))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁-01
        :ARG1 (s21hq / 总部
            :possessor (s21tv / 台 :mod (s21g / 该))
            :mod (country-region :name (s21gn / name :op1 "加西"))
            :place (s21wh / city :name (s21whn / name :op1 "温哥华")))
        :source (s21js / 旧址
            :mod (s21bl / road :name (s21bln / name :op1 "百老汇" :op2 "西街")
                :part-of (s21cy / city :name (s21cyn / name :op1 "温哥华市"))))
        :goal (s21sc / market :name (s21scn / name :op1 "列治文" :op2 "时代坊")
            :possessor (s21xr / company :name (s21xrn / name :op1 "新" :op2 "时代集团")))
        :companion (s21ce / company :name (s21cen / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21y / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21aa / 采用-01
        :ARG0 s21tv
        :ARG1 (s21ut / 用具 :mod (摄影)
            :mod (s21ds / 制式 :mod (数码)))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 申请-01
        :ARG0 (s22st / company :name (s22sn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22c / 创办-01
            :ARG0 s22st
            :ARG1 (s22ch / 频道 :mod (另) :quant 1 :unit (条) :mod (全国性) :mod (收费)))
        :manner (s22n / 名义 :mod (s22tv / company :name (s22tvn / name :op1 "Talentvision" :op2 "II")))
        :ARG2 (s22cr / government-organization :name (s22crn / name :op1 "CRTC"))
        :temporal (s22y / date-entity :year 2008)
        :aspect performance)
    :op2 (s22p / 播放-01
        :ARG0 s22ch
        :ARG1 (s22pt / 节目 :medium (s22pl / language :name (s22pln / name :op1 "普通话")))
        :mod (s22zy / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23b / 批-01
        :ARG1 (s23c / 申请-01)
        :temporal (s23y / date-entity :year 2009)
        :mod (s23z / 曾)
        :aspect performance)
    :ARG2 (s23d / 启-01 :polarity -
        :ARG0 (s23t / 台 :mod (s23g / 该))
        :ARG1 (s23p / 播-01 :ARG0 s23t)
        :mod (s23w / 未能)
        :mod (s23yc / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24ap / 申请-01
        :ARG0 (s24c / company :name (s24cn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24tv / 创办-01
            :ARG0 s24c
            :ARG1 (s24tn / company :name (s24tnn / name :op1 "Talentvision" :op2 "II")))
        :temporal (s24y / date-entity :year 2012 :month 6)
        :mod (s24zz / 重新)
        :aspect performance)
    :op2 (s24bb / 批-01
        :ARG1 s24ap
        :temporal (s24y2 / date-entity :year 2013 :month 2)
        :mod (s24zc / 再次)
        :aspect performance)
    :op3 (s24qq / 启-01
        :ARG0 (s24ch / company :name (s24chn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :manner (s24mg / 名义 :mod s24ch)
        :temporal (s24y3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25c / 频道 :mod (主)
            :possessor (s25st / company :name (s25sn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25d / 电视剧 :quant 3 :unit (s25u / 套))
        :mod (s25zh / 重点)
        :temporal (s25x / 现时)
        :frequency (s25r / rate-entity-91 :ARG1 1
            :ARG2 (s25t / temporal-quantity :quant 1 :unit (s25tu / 天)))
        :aspect habitual)
    :op2 (s25g / 购-01
        :ARG1 s25d
        :ARG2 (s25h / and
            :op1 (s25hn / country-region :name (s25hnn / name :op1 "中国大陆"))
            :op2 (s25hm / country-region :name (s25hmn / name :op1 "台湾")))
        :mod (s25zy / 主要)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧 :mod (该) :quant 3 :unit (s26u / 文件))
    :mod (s26yi / 亦)
    :frequency (s26r / rate-entity-91 :ARG1 2
        :ARG2 (s26t / temporal-quantity :quant 1 :unit (s26tu / 天)))
    :purpose (s26x / and
        :op1 (s26pa / 配合-01 :ARG1 (s26tt / 台 :mod (s26g / 该)))
        :op2 (s26fg / 覆盖-01
            :ARG0 s26tt
            :ARG1 (s26ra / 岸 :quant 2 :mod (东西))
            :instrument (s26sg / 讯号 :mod (单一))
            :aspect habitual)
        :op3 (s26yh / 迎合-01
            :ARG1 (s26b / 观众 :mod (不同) :mod (s26tz / 时区)))))

# ::snt 27
# sentence level graph:
(subtract-91
    :ARG1 (s27h / have-91
        :ARG1 (s27c / company :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s27y / 节目 :mod (自制) :mod (电视))
        :mod (s27yi / 亦)
        :purpose (s27sf / 满足-01
            :ARG0 s27c
            :ARG1 (s27tk / 条款 :mod (本地) :mod (制作)
                :ARG1-of (s27ds / 定下-01 :ARG0 (s27cr / government-organization :name (s27crn / name :op1 "CRTC"))))
            :ARG2 s27cr
            :aspect state)
        :aspect state)
    :ARG2 (s27gr / 购入-01
        :ARG0 s27c
        :ARG1 (s27tj / 节目 :mod (电视))
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG0 (s28c / company :name (s28cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s28sh / show :name (s28shn / name :op1 "晚间" :op2 "新闻") :mod (自制))
        :time (s28t / h7m30)
        :temporal (s28x / 现时)
        :aspect habitual)
    :op2 (s28len / 长度
        :possessor (s28wd / 节目 :mod (工作日))
        :ARG1-of (s28hv / have-value-91
            :ARG2 (s28ho / temporal-quantity :quant 1 :unit (s28hu / 小时))))
    :op3 (s28len2 / 长度
        :possessor s28sh
        :mod (s28ze / 则)
        :ARG1-of (s28hv2 / have-value-91
            :ARG2 (s28ho2 / temporal-quantity :quant 0.5 :unit (s28hu2 / 小时)))
        :mod (s28wk / 周末))
    :op4 (s28bb / 回放-00
        :ARG0 s28c
        :ARG1 s28sh
        :temporal (s28tt / and
            :op1 (s28d1 / date-entity :day (当晚) :time (h11m30))
            :op2 (s28d2 / date-entity :weekday (星期六) :time (h11m40))
            :op3 (s28d3 / date-entity :weekday (星期日) :time (h11m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29m / 制作-01
        :ARG1 (s29n / 节目)
        :place (s29z / 直播室 :place (s29mk / market :name (s29mkn / name :op1 "列治文" :op2 "时代坊")))
        :aspect performance)
    :op2 (s29t / 担任-01
        :ARG0 (s29e / and
            :op1 (s29p1 / individual-person :name (s29p1n / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person :name (s29p2n / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person :name (s29p3n / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :mod (s29lz / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30st / company :name (s30sn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30nw / 节目 :mod (新闻)
            :possessor (s30tv / and
                :op1 (s30ca / company :name (s30can / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30tb / company :name (s30tbn / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30jx / 技术 :mod (卫星))
        :mod (s30yi / 亦)
        :aspect performance)
    :op2 (s30bo / 播出-01
        :ARG0 s30st
        :ARG1 s30nw
        :temporal (s30sj / 时间 :mod (下列))
        :aspect performance)
    :op3 (s30zz / 制作-01
        :ARG0 s30st
        :ARG1 (s30kn / 节目 :mod (其它) :mod (种类)
            :ARG0-of (s30bk / 包括-01
                :ARG1 (s30ls / and
                    :op1 (s30s1 / show :name (s30n1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30s2 / show :name (s30n2 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30s3 / show :name (s30n3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30s4 / show :name (s30n4 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30s5 / show :name (s30n5 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30s6 / show :name (s30n6 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30s7 / show :name (s30n7 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30s8 / show :name (s30n8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30yj / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j / 介乎-00
        :ARG1 (s31t / 时段
            :mod (s31ko / 节目 :medium (s31kr / language :name (s31krn / name :op1 "韩语")))
            :possessor (s31st / company :name (s31sn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s31b / between
            :op1 (date-entity :time (h10m00))
            :op2 (date-entity :time (h12m00)))
        :aspect state)
    :op2 (s31pb / 播放-01
        :ARG1 (s31v / 节目 :medium (s31vn / language :name (s31vnn / name :op1 "越南语")))
        :temporal (s31k / between
            :op1 (date-entity :time (h1m30))
            :op2 (date-entity :time (h4m00)))
        :mod (s31ze / 则)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1se)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2sz)
               (s2i :overlap s2e)
               (document-creation-time :overlap s3h)
               (s3h :overlap s3i)
               (s3h :overlap s3r)
               (s3h :overlap s3p)
               (s3h :overlap s3q)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4p)
               (s4d :overlap s4n)
               (present-reference :overlap s5t)
               (document-creation-time :before s6c)
               (s6c :before s6h)
               (s6h :overlap s6k)
               (s6h :overlap s6fa)
               (s6c :after s7l)
               (s7l :overlap s7sv)
               (s7l :overlap s7b)
               (s7l :overlap s7sz)
               (s7l :after s8ap)
               (s8ap :overlap s8pl)
               (s8ap :overlap s8cx)
               (s8ap :after s9a)
               (document-creation-time :before s9y1)
               (s9y1 :overlap s9a)
               (s9a :before s9l)
               (s9y2 :overlap s9l)
               (s8ap :after s9a)
               (s9a :after s10h)
               (s10h :overlap s10jr)
               (s10h :after s11d)
               (s11d :overlap s11sy)
               (s11yr :overlap s11d)
               (s11d :after s12p)
               (s12p :overlap s12q)
               (s12p :after s13g)
               (s13g :overlap s13v)
               (s13g :after s14p)
               (s14p :overlap s14s)
               (s14y :overlap s14p)
               (s14p :after s15p)
               (s15p :overlap s15j)
               (s15p :after s16c)
               (s16c :overlap s16bb)
               (s16c :after s17h)
               (s17h :overlap s17zh)
               (s17h :after s18r)
               (s18r :overlap s18b)
               (s18r :after s19a)
               (s19a :overlap s19g)
               (s19y :overlap s19a)
               (s19a :after s20b)
               (s20y :overlap s20b)
               (s20b :overlap s20d)
               (s20b :after s21m)
               (s21y :overlap s21m)
               (s21m :overlap s21aa)
               (s21m :after s22a)
               (s22y :overlap s22a)
               (s22a :overlap s22p)
               (s22a :after s23b)
               (s23y :overlap s23b)
               (s23b :overlap s23d)
               (s23b :after s24ap)
               (s24y :overlap s24ap)
               (s24y2 :overlap s24bb)
               (s24y3 :overlap s24qq)
               (document-creation-time :overlap s25p)
               (s25p :overlap s25g)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s27h)
               (document-creation-time :overlap s28p)
               (document-creation-time :overlap s29m)
               (document-creation-time :overlap s30i)
               (s30i :overlap s30bo)
               (present-reference :overlap s31j)
               (present-reference :overlap s31pb))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1se)
            (author :full-affirmative s2i)
            (author :full-affirmative s2sz)
            (author :full-affirmative s2e)
            (author :full-affirmative s3h)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3p)
            (author :full-affirmative s3q)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4n)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6h)
            (author :full-affirmative s6fa)
            (author :full-affirmative s6k)
            (author :full-affirmative s7l)
            (author :full-affirmative s7b)
            (author :full-affirmative s7sv)
            (author :full-affirmative s7sz)
            (author :full-negative s8ap)
            (author :full-affirmative s8pl)
            (author :full-affirmative s8cx)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9g)
            (author :full-affirmative s9cr)
            (author :full-affirmative s10j)
            (author :full-affirmative s10h)
            (author :full-affirmative s10jr)
            (author :full-affirmative s10rz)
            (author :full-affirmative s10zc)
            (author :full-affirmative s10jz)
            (author :full-affirmative s10ll)
            (author :full-negative s10lb)
            (author :full-affirmative s10ra)
            (author :full-affirmative s10wz)
            (author :full-affirmative s11d)
            (author :full-affirmative s11sy)
            (author :full-affirmative s11sn)
            (author :full-affirmative s12p)
            (author :full-affirmative s12q)
            (author :full-affirmative s12r)
            (author :full-affirmative s13g)
            (author :full-affirmative s13v)
            (author :full-affirmative s13k)
            (author :full-affirmative s13b2)
            (author :full-affirmative s13m)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14fz)
            (author :full-affirmative s15p)
            (author :full-affirmative s15z)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16h)
            (author :full-affirmative s16g)
            (author :full-affirmative s16bb)
            (author :full-negative s16fg)
            (author :full-affirmative s17h)
            (author :full-affirmative s17gg)
            (author :full-affirmative s17zh)
            (author :full-affirmative s17zy)
            (author :full-affirmative s17zl)
            (author :full-affirmative s17y)
            (author :full-affirmative s17cao)
            (author :full-affirmative s17bo)
            (author :full-affirmative s18r)
            (author :full-affirmative s18b)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20b)
            (author :full-affirmative s20c)
            (author :full-affirmative s20d)
            (author :full-affirmative s20p)
            (author :full-affirmative s21m)
            (author :full-affirmative s21aa)
            (author :full-affirmative s22x)
            (author :full-affirmative s22c)
            (author :full-affirmative s22p)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-negative s23d)
            (author :full-affirmative s24ap)
            (author :full-affirmative s24tv)
            (author :full-affirmative s24bb)
            (author :full-affirmative s24qq)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26pa)
            (author :full-affirmative s26fg)
            (author :full-affirmative s26yh)
            (author :full-affirmative s27h)
            (author :full-affirmative s27sf)
            (author :full-affirmative s27gr)
            (author :full-affirmative s28p)
            (author :full-affirmative s28bb)
            (author :full-affirmative s29m)
            (author :full-affirmative s29t)
            (author :full-affirmative s30i)
            (author :full-affirmative s30bo)
            (author :full-affirmative s30zz)
            (author :full-affirmative s31j)
            (author :full-affirmative s31pb))
    :coref ((s1c :same-entity s2tt)
            (s2tt :same-entity s3t)
            (s3t :same-entity s4ct)
            (s4ct :same-entity s5c)
            (s5c :same-entity s6st)
            (s6st :same-entity s8t)
            (s8t :same-entity s10cs)
            (s10cs :same-entity s13st)
            (s13st :same-entity s14st)
            (s14st :same-entity s15t)
            (s15t :same-entity s17st)
            (s17st :same-entity s19st)
            (s19st :same-entity s20st)
            (s20st :same-entity s21tv)
            (s21tv :same-entity s22st)
            (s22st :same-entity s23t)
            (s23t :same-entity s25st)
            (s25st :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30st)
            (s30st :same-entity s31st)
            (s5w :same-entity s7wt)
            (s7wt :same-entity s9c)
            (s9c :same-entity s10wt)
            (s9dq :same-entity s10dq)
            (s14c :same-entity s16n)
            (s14lz :same-entity s15l)
            (s6g2 :same-entity s9crtc)
            (s9crtc :same-entity s12c)
            (s12c :same-entity s16cr)
            (s16cr :same-entity s19c)
            (s19c :same-entity s22cr)
            (s22cr :same-entity s27cr)
            (s25d :same-entity s26d)
            (s19a :same-event s20c)
            (s22x :same-event s23c))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1d / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1sf / 收费)
            :place (s1k / country
                :name (s1kn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :temporal (s1t / 时段
            :quant (s1m / 大部分))
        :aspect habitual)
    :op3 (s1h / 设有-01
        :ARG0 s1c
        :ARG1 (s1ts / 时段
            :mod (s1jm / 节目
                :medium (s1and / and
                    :op1 (s1ko / language :name (s1kn2 / name :op1 "韩语"))
                    :op2 (s1vi / language :name (s1vn / name :op1 "越南语")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :possessor (s2t / 台 :mod (该))
            :mod (s2mx / 最大))
        :ARG2 (s2c2 / company
            :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :part-of (s2g / company
                :name (s2n3 / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2e / 设于-00
        :ARG1 (s2hq / 总部 :possessor s2t)
        :place (s2lz / city
            :name (s2ln / name :op1 "列治文")
            :part-of (s2lr / local-region
                :name (s2lrn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2bc / province
                    :name (s2bn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2h / 设有-01
        :ARG0 s2t
        :ARG1 (s2fb / 分部)
        :place (s2lm / city
            :name (s2lmn / name :op1 "列治文山")
            :part-of (s2dt / local-region
                :name (s2dtn / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2an / province
                    :name (s2ann / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h / 设有-01
        :ARG0 (s3t / 台 :mod (该))
        :ARG1 (s3f / 频道 :quant 2 :unit (s3u / 条))
        :temporal (s3n / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 (s3ma / 频道
            :mod (主)
            :ARG1-of (s3p / 播放-01
                :manner (s3bq / 标清)
                :aspect state))
        :ARG2 (s3c / company
            :name (s3cn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
            :ARG1-of (s3q / 播放-01
                :manner (s3gq / 高清)
                :aspect state))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3ma
        :place (s3qc / 全国)
        :instrument (s3ai / and
            :op1 (s3e1 / 电视 :mod (有线))
            :op2 (s3e2 / 电视 :mod (宽带))
            :op3 (s3e3 / 电视 :mod (卫星)))
        :aspect performance)
    :op4 (s3pl / 播放-01
        :ARG1 s3c
        :place (s3sys / 系统
            :possessor (s3bell / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司"))
            :mod (s3bb / 电视 :mod (宽带)))
        :temporal (s3ch / 初期
            :op1 (s3ks / 启-01
                :ARG0 s3c
                :ARG1 (s3kb / 播-01 :ARG0 s3c)))
        :mod (s3z / 则)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4g / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4c / company
                :name (s4cn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4f / 频道
            :mod (主)
            :possessor (s4o / company
                :name (s4on / name :op1 "新" :op2 "时代" :op3 "电视")))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG1 s4g
        :place (s4q / 全国)
        :manner (s4x / 讯号 :mod (s4y / 同一))
        :mod (s4z / 各自)
        :aspect habitual)
    :op3 (s4s / 设有-01
        :polarity -
        :ARG0 s4c
        :ARG1 (s4dd / and
            :op1 (s4v1 / 版 :mod (s4e1 / country-region :name (s4e1n / name :op1 "加东")))
            :op2 (s4v2 / 版 :mod (s4e2 / country-region :name (s4e2n / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5wc / city
            :name (s5wcn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6pn / name :op1 "刘天均"))
        :ARG1 (s6t / 台 :mod (该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod (地区性)
            :topic (s6e / 电视 :mod (收费))
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6v / government-organization
                    :name (s6vn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6i / identity-91
                        :ARG2 (s6o / organization
                            :name (s6on / name :op1 "CRTC")))))) 
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG0 s6t
        :ARG1 (s6br / 播-01 :ARG0 s6t)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod (广播)
            :possessor (s7w / company
                :name (s7wn / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7v / 服务-01
        :ARG0 s7w
        :ARG1 (s7cm / 社群
            :mod (s7m / 族裔 :mod (少数)))
        :place (s7in / 内
            :op1 (s7pb / province :name (s7pbn / name :op1 "卑诗省")))
        :medium (s7lg / 语言
            :ARG2-of (s7inc / include-91
                :ARG1 (s7and / and
                    :op1 (s7l1 / language :name (s7l1n / name :op1 "粤语"))
                    :op2 (s7l2 / language :name (s7l2n / name :op1 "国语"))
                    :op3 (s7l3 / language :name (s7l3n / name :op1 "旁遮普语"))
                    :op4 (s7d / 等))))
        :aspect habitual)
    :op3 (s7h / 设于-00
        :ARG1 (s7hq / 总部 :possessor s7w)
        :place (s7rd / road
            :name (s7rdn / name :op1 "市甘比街")
            :place (s7ct / city
                :name (s7ctn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 允许-01
        :polarity -
        :ARG1 (s8t / 台 :mod (该))
        :ARG2 (s8p / 播放-01
            :ARG0 s8t
            :ARG1 (s8ad / 广告))
        :temporal (s8y / 当年)
        :aspect state)
    :op2 (s8in / 收入
        :source (s8f / 收费-01
            :ARG1 (s8hu / 户 :mod (定义)))
        :aspect state)
    :op3 (s8c / 取消-01
        :ARG1 (s8lm / 限制 :mod (此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9b / 申请-01
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lc / 牌照
            :mod (全国性)
            :topic (s9zh / 电视 :mod (中文) :mod (收费)))
        :ARG2 (s9crtc / government-organization
            :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9bp / 批-01
        :ARG0 (s9dj / 当局)
        :ARG1 (s9yu / 予-01
            :ARG1 (s9ci / 牌照 :mod (此))
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cr / 创办-01
                    :ARG0 (s9zj / individual-person
                        :name (s9zjn / name :op1 "章建国")
                        :ARG1-of (have-rel-role-91
                            :ARG2 (s9xj / individual-person
                                :name (s9xjn / name :op1 "章小蕙"))
                            :ARG3 (s9fu / 父亲)))
                    :place (s9dt / city
                        :name (s9dtn / name :op1 "多伦多")))))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 处于-01
        :ARG0 (s10b / 业 :mod (广播) :place (s10cy / country :name (s10cyn / name :op1 "加拿大")))
        :ARG1 (s10st / 阶段 :mod (起步))
        :temporal (s10dd / 当年)
        :aspect state)
    :op2 (s10c / 认为-01
        :ARG0 (s10j / 当局)
        :ARG1 (s10d / 难以-01
            :ARG1 (s10sp / 支持-01
                :ARG0 (s10lr / local-region
                    :name (s10lrn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10dt / 电视台
                    :quant 2
                    :unit (s10cu / 间)
                    :mod (中文)
                    :ARG1-of (s10cm / 竞争-01 :mod (s10xx / 相互)))))
        :aspect state)
    :op3 (s10jr / 加入-02
        :ARG0 s10j
        :ARG1 (s10tk / 条款)
        :ARG2 (s10lic / 牌照
            :possessor (s10cn / company
                :name (s10cnn / name :op1 "中文" :op2 "电视")))
        :reason (s10r / thing :refer-number singular :refer-person 3rd)
        :aspect performance)
    :op4 (s10l / 限制-02
        :ARG0 s10tk
        :ARG1 (s10tt / 台 :mod (该))
        :ARG2 (s10lo / 落地-01
            :polarity -
            :mod (s10neng / 能)
            :place (s10pr / province :name (s10prn / name :op1 "卑诗省"))
            :temporal (s10nei / 内
                :op1 (s10ten / temporal-quantity :quant 2 :unit (s10nian / 年))))
        :aspect state)
    :op5 (s10ling / 让-02
        :ARG0 s10tk
        :ARG1 (s10wt / company
            :name (s10wtn / name :op1 "世界" :op2 "电视"))
        :ARG2 (s10wd / 维持-01
            :ARG0 s10wt
            :ARG1 (s10dz / 地位
                :mod (唯一)
                :topic (s10zt / 电视台
                    :mod (中文)
                    :place (s10pp / province :name (s10ppn / name :op1 "卑诗省")))))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 宣布-01
        :ARG0 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团"))
        :ARG1 (s11ev / 收购-01
            :ARG0 s11g
            :ARG1 (s11zi / 资产
                :possessor (s11cw / company
                    :name (s11cwn / name :op1 "中文" :op2 "电视")))
            :extent (s11mq / monetary-quantity
                :quant 9250000
                :unit (s11yuan / 加元)))
        :temporal (s11d1 / date-entity :year 1992)
        :aspect performance)
    :op2 (s11ev2 / 收购-01
        :ARG0 s11g
        :ARG1 (s11gt / company
            :name (s11gtn / name :op1 "国泰" :op2 "电视"))
        :extent (s11m2 / monetary-quantity
            :quant 380
            :unit (s11yw / 万元))
        :mod (s11tm / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12c / government-organization
            :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12x / 交易 :quant 2 :unit (s12u / 项))
        :temporal (s12fb / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12bf / 分别)
        :aspect performance)
    :op2 (s12g / 改组-01
        :ARG1 (s12l / 牌照
            :mod (地区性)
            :possessor (s12gt / company
                :name (s12gtn / name :op1 "国泰" :op2 "电视")))
        :end-state (s12c2 / company
            :name (s12c2n / name :op1 "城市" :op2 "电视"))
        :temporal (s12sh / 随后)
        :mod (s12yi / 亦)
        :aspect performance)
    :op3 (s12h / 改组-01
        :ARG1 (s12m / 牌照
            :mod (全国性)
            :possessor (s12zt / company
                :name (s12ztn / name :op1 "中文" :op2 "电视")))
        :end-state (s12n / company
            :name (s12nn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :mod (s12z / 则)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13c / 限于-01
            :ARG0 (s13cc / company
                :name (s13ccn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13in / 以内
                :op1 (s13p / province :name (s13pn / name :op1 "卑诗省")))
            :temporal (s13h / 后
                :op1 (s13gg / 改组-01 :ARG1 s13cc))
            :mod (s13jx / 继续)
            :aspect state)
        :op2 (s13s / 服务-01
            :ARG0 s13cc
            :ARG1 (s13lg / and
                :op1 (s13l1 / language :name (s13l1n / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13l2n / name :op1 "普通话")))
            :mod (s13zy / 主要)
            :aspect habitual)
        :op3 (s13k / 开始-01
            :ARG0 s13cc
            :ARG1 (s13pl / 播放-01
                :ARG0 s13cc
                :ARG1 (s13ny / 节目
                    :possessor (s13ya / company
                        :name (s13yan / name :op1 "亚洲" :op2 "电视"))))
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13cc
        :ARG1 (s13jm / 节目
            :mod (本地)
            :quant (s13yx / 一些))
        :mod (s13hui / 会)
        :mod (s13ye / 也)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14c / company
        :name (s14cn / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14c
        :ARG1 (s14ct / company
            :name (s14ctn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14lz / company
            :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团")))
    :temporal (s14d / date-entity :year 1995)
    :purpose (s14f / 发展-05
        :ARG0 s14c
        :ARG1 (s14nt / company
            :name (s14ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14jz / 集中))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15l / company
            :name (s15ln / name :op1 "罗渣士"))
        :ARG1 (s15t / 转型-01
            :ARG0 (s15z / thing :refer-number singular :refer-person 3rd)
            :source (s15ts / 台
                :mod (电视 :mod (有线)))
            :end-state (s15ch / 频道
                :mod (s15dm / 地面)
                :ARG1-of (s15gb / 广播-01)))
        :temporal (s15dd / 当时)
        :aspect performance)
    :op2 (s15j / 加入-02
        :ARG0 s15l
        :ARG1 (s15tv / 电视节目
            :medium (s15lg / 语言
                :quant 11
                :unit (s15uu / 种)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG1 (s16and / and
        :op1 (s16c / 改变-01
            :ARG0 (s16n / company
                :name (s16nn / name :op1 "新" :op2 "时代"))
            :ARG1 (s16ch / 初衷)
            :temporal (s16hl / 后来)
            :aspect performance)
        :op2 (s16b / 表示-01
            :ARG0 s16n
            :ARG1 (s16f / 放弃-01
                :polarity -
                :ARG0 s16n
                :ARG1 (s16pl / 牌照
                    :possessor (s16cc / company
                        :name (s16cn / name :op1 "城市" :op2 "电视")))
                :quote s16b)
            :place (s16hr / 听证会
                :mod (s16crtc / government-organization
                    :name (s16crn / name :op1 "CRTC")))
            :aspect performance))
    :ARG2 (s16k / 告吹-01
        :ARG0 (s16jh / 计划)
        :reason (s16r / thing :refer-number singular :refer-person 3rd)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / have-reason-91
    :ARG1 (s17r / and
        :op1 (s17j / 进行-01
            :ARG0 (s17c / company
                :name (s17cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17g / 改革-01 :ARG0 s17c)
            :mod (s17zai / 再度)
            :aspect performance)
        :op2 (s17t / 转型-01
            :ARG0 s17c
            :end-state (s17f / 频道
                :quant 1
                :unit (s17fu / 个)
                :mod (s17qb / 全)
                :medium (s17lg / language
                    :name (s17lgn / name :op1 "普通话")))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17m / 转移-01
            :ARG1 (s17o / 对象)
            :source (s17pa / 移民
                :mod (s17hk / 香港)
                :ARG0-of (s17jj / 讲-01
                    :ARG1 (s17gy / language :name (s17gyn / name :op1 "粤语"))))
            :goal (s17and / and
                :op1 (s17ma / 移民
                    :mod (s17zg / country :name (s17zgn / name :op1 "中国"))
                    :ARG0-of (s17jp / 讲-01
                        :ARG1 (s17pt / language :name (s17ptn / name :op1 "普通话"))))
                :op2 (s17mb / 移民
                    :mod (s17tw / country-region :name (s17twn / name :op1 "台湾"))
                    :ARG0-of (s17jq / 讲-01
                        :ARG1 (s17pu / language :name (s17pun / name :op1 "普通话")))))
            :aspect performance)
        :op4 (s17x / 改为-01
            :ARG0 s17c
            :ARG2 (s17bo / 播放-01
                :ARG0 s17c
                :ARG1 (s17jz / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17tv / and
                            :op1 (s17tv1 / 台 :mod (电视) :place (s17cr1 / country-region :name (s17cr1n / name :op1 "中国大陆")))
                            :op2 (s17tv2 / 台 :mod (电视) :place (s17cr2 / country-region :name (s17cr2n / name :op1 "台湾"))))))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17v / 增加-01
        :ARG1 (s17mm / 移民
            :source (s17sr / and
                :op1 (s17sr1 / country :name (s17sr1n / name :op1 "中国"))
                :op2 (s17sr2 / country-region :name (s17sr2n / name :op1 "台湾")))
            :ARG0-of (s17cz / 操-01
                :ARG1 (s17pv / language :name (s17pvn / name :op1 "普通话"))))
        :mod (s17zj / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18r / 顶替-01
        :ARG1 (s18nt / company
            :name (s18ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (电视)
            :possessor (s18pe / 移民
                :mod (香港)
                :ARG0-of (s18ju / 讲-01
                    :ARG1 (s18gy / language :name (s18gyn / name :op1 "粤语")))))
        :mod (s18ze / 则)
        :aspect performance)
    :op2 (s18d / 掉-01
        :ARG1 (s18p / 节目
            :quant (s18q / 部分 :mod (小))
            :possessor (s18ya / company
                :name (s18yan / name :op1 "亚洲" :op2 "电视")
                :place (s18hk / city :name (s18hkn / name :op1 "香港"))))
        :goal s18nt
        :mod (s18yi / 亦)
        :aspect performance)
    :op3 (s18bo / 播放-01
        :ARG0 s18nt
        :ARG1 s18p
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照 :possessor s19c)
        :ARG2 (s19n / 电视
            :mod (全国性)
            :mod (收费))
        :source (s19z / 电视
            :mod (地区性)
            :mod (收费)))
    :ARG2 (s19crtc / government-organization
        :name (s19crtn / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 批-01
        :ARG1 (s20c / 申请-01)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20e / 开始-01
        :ARG0 (s20cc2 / company
            :name (s20cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20f / 播放-01
            :ARG0 s20cc2
            :place (s20qq / 全国))
        :mod (s20y / 亦)
        :temporal (s20g / 秋季
            :mod (s20h / 同年))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG0 (s21t / 台 :mod (该))
        :ARG1 (s21hq / 总部
            :possessor s21t
            :mod (s21cc / country-region
                :name (s21ccn / name :op1 "加西" :op2 "温哥华")))
        :companion (s21xx / company
            :name (s21xxn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :source (s21old / 旧址
            :place (s21st / street
                :name (s21stn / name :op1 "百老汇" :op2 "西街")
                :place (s21ct / city
                    :name (s21ctn / name :op1 "温哥华" :op2 "市"))))
        :goal (s21mk / market
            :name (s21mkn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :possessor (s21gp / company
                :name (s21gpn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21u / 采用-01
        :ARG0 s21t
        :ARG1 (s21eq / 用具
            :mod (摄影)
            :medium (s21sys / 制式 :mod (数码)))
        :mod (s21qq / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 申请-01
        :ARG0 (s22c / company
            :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22cr / 创办-01
            :ARG0 s22c
            :ARG1 (s22f / 频道
                :quant 1
                :unit (s22ua / 条)
                :mod (s22ling / 另)
                :mod (全国性)
                :mod (收费)))
        :ARG2 (s22cc / government-organization
            :name (s22ccn / name :op1 "CRTC"))
        :manner (s22nm / 名义
            :topic (s22tv / company
                :name (s22tvn / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22d / date-entity :year 2008)
        :aspect performance)
    :op2 (s22p / 播放-01
        :ARG0 s22f
        :ARG1 (s22pt / 节目
            :medium (s22pl / language :name (s22pln / name :op1 "普通话")))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23b / 批-01
        :ARG1 (s23c / 申请-01)
        :temporal (s23d / date-entity :year 2009)
        :mod (s23e / 曾)
        :aspect performance)
    :ARG2 (s23f / 启-01
        :ARG0 (s23t / 台 :mod (该))
        :ARG1 (s23g / 播-01 :ARG0 s23t)
        :polarity -
        :mod (s23n / 能)
        :temporal (s23yz / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 申请-01
        :ARG0 (s24c / company
            :name (s24cn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24ct / 创办-01
            :ARG0 s24c
            :ARG1 (s24tv / company
                :name (s24tvn / name :op1 "Talentvision" :op2 "II")))
        :mod (s24ch / 重新)
        :temporal (s24d1 / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24bb / 批-01
        :ARG1 (s24b2 / 申请-01 :ARG0 s24c)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :mod (s24zz / 再次)
        :aspect performance)
    :op3 (s24sx / 启-01
        :ARG0 (s24ct2 / company
            :name (s24ctn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :ARG1 (s24bo / 播-01 :ARG0 s24ct2)
        :manner (s24mg / 名义 :topic s24ct2)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25c / 频道
            :mod (主)
            :possessor (s25cc / company
                :name (s25cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25tv / 电视剧
            :quant 3
            :unit (s25u / 套))
        :mod (s25z / 重点)
        :temporal (s25x / 现时)
        :frequency (s25r / rate-entity-91
            :ARG2 (s25t / temporal-quantity :quant 1 :unit (s25tt / 天)))
        :aspect habitual)
    :op2 (s25b / 购自-01
        :ARG0 s25c
        :ARG1 s25tv
        :ARG2 (s25k / and
            :op1 (s25k1 / country-region :name (s25kn1 / name :op1 "中国大陆"))
            :op2 (s25k2 / country-region :name (s25kn2 / name :op1 "台湾")))
        :mod (s25m / 主要)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / 播放-01
    :ARG1 (s26tv / 电视剧
        :mod (该)
        :quant 3
        :unit (s26u / 文件))
    :mod (s26yi / 亦)
    :frequency (s26f / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity :quant 1 :unit (s26tu / 天)))
    :purpose (s26and / and
        :op1 (s26pc / 配合-01
            :ARG0 (s26st / 台 :mod (该))
            :ARG1 (s26cv / 覆盖-01
                :ARG0 s26st
                :ARG1 (s26sh / 岸
                    :mod (东西)
                    :quant 2)
                :manner (s26dx / 讯号 :mod (单一))))
        :op2 (s26ym / 迎合-01
            :ARG1 (s26gv / 观众
                :mod (s26tz / 时区 :mod (不同)))))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27j / 购入-01
        :ARG1 (s27tv / 节目 :mod (电视))
        :source (s27hw / 海外))
    :op2 (s27y / 有-03
        :ARG0 (s27c / company
            :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27z / 节目
            :mod (自制)
            :mod (电视))
        :purpose (s27ms / 满足-01
            :ARG0 s27c
            :ARG1 (s27ck / 条款
                :mod (本地)
                :mod (制作)
                :ARG1-of (s27dx / 定下-01
                    :ARG0 (s27cc / government-organization
                        :name (s27ccn / name :op1 "CRTC")))))
        :mod (s27yi / 亦)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28sh / show
            :name (s28shn / name :op1 "晚间" :op2 "新闻")
            :possessor (s28cc / company
                :name (s28ccn / name :op1 "城市" :op2 "电视"))
            :mod (s28zi / 自制))
        :temporal (s28x / 现时)
        :temporal (s28td / date-entity
            :dayperiod (s28ev / 晚)
            :time (s28t1 / h19m30))
        :aspect habitual)
    :op2 (s28wd / 为-01
        :ARG0 (s28lg / 长度
            :possessor (s28pr / 节目 :mod (工作日)))
        :ARG1 (s28l1 / temporal-quantity :quant (一) :unit (s28hh / 小时))
        :aspect state)
    :op3 (s28wk / 为-01
        :ARG0 (s28lw / 长度
            :possessor (s28pw / 节目 :mod (周末)))
        :ARG1 (s28l2 / temporal-quantity :quant (半) :unit (s28hh2 / 小时))
        :mod (s28ze / 则)
        :aspect state)
    :op4 (s28hs / 回放-00
        :ARG1 s28sh
        :temporal (s28d2 / date-entity :day (s28dd / 当晚) :time (s28t2 / h23m30))
        :temporal (s28d3 / date-entity :weekday (s28wk2 / 星期六) :time (s28t3 / h23m40))
        :temporal (s28d4 / date-entity :weekday (s28wk3 / 星期日) :time (s28t4 / h23m50))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29n / 节目)
        :place (s29st / 直播室
            :part-of (s29mk / market
                :name (s29mkn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")))
        :aspect habitual)
    :op2 (s29dn / 担任-01
        :ARG0 (s29pp / and
            :op1 (s29a1 / individual-person :name (s29a1n / name :op1 "邱荣"))
            :op2 (s29a2 / individual-person :name (s29a2n / name :op1 "叶一滔"))
            :op3 (s29a3 / individual-person :name (s29a3n / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :mod (s29lu / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30ya / 引入-01
        :ARG0 (s30c / company
            :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30nw / 节目
            :mod (新闻)
            :possessor (s30and / and
                :op1 (s30zh / company
                    :name (s30zhn / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30tv / company
                    :name (s30tvn / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30ts / 技术 :mod (卫星))
        :aspect performance)
    :op2 (s30bc / 播出-01
        :ARG1 s30nw
        :temporal (s30sh / 时间 :mod (下列))
        :aspect performance)
    :op3 (s30zi / 制作-01
        :ARG0 s30c
        :ARG1 (s30ot / 节目 :mod (其它))
        :mod (s30yi / 亦)
        :aspect performance)
    :op4 (s30bq / 包括-01
        :ARG0 s30ot
        :ARG1 (s30lst / and
            :op1 (s30n1 / show :name (s30n1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
            :op2 (s30n2 / show :name (s30n2n / name :op1 "城市" :op2 "大" :op3 "视界"))
            :op3 (s30n3 / show :name (s30n3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
            :op4 (s30n4 / show :name (s30n4n / name :op1 "枫华" :op2 "博览"))
            :op5 (s30n5 / show :name (s30n5n / name :op1 "都市" :op2 "有约"))
            :op6 (s30n6 / show :name (s30n6n / name :op1 "新" :op2 "枫采"))
            :op7 (s30n7 / show :name (s30n7n / name :op1 "家国" :op2 "纵横"))
            :op8 (s30n8 / show :name (s30n8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 介乎-01
        :ARG0 (s31ks / 时段
            :mod (s31kk / 节目
                :medium (s31kl / language :name (s31kln / name :op1 "韩语")))
            :possessor (s31cc / company
                :name (s31ccn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31and / and
            :op1 (s31d1 / date-entity :time (s31t1 / h10m00))
            :op2 (s31d2 / date-entity :time (s31t2 / h12m00)))
        :aspect state)
    :op2 (s31p / 播放-01
        :ARG1 (s31vn / 节目
            :medium (s31vl / language :name (s31vln / name :op1 "越南语"))
            :possessor s31cc)
        :temporal (s31i / 介乎-01
            :ARG0 s31vn
            :ARG1 (s31and2 / and
                :op1 (s31d3 / date-entity :time (s31t3 / h01m30))
                :op2 (s31d4 / date-entity :time (s31t4 / h04m00))))
        :mod (s31ze / 则)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s4d)
               (present-reference :overlap s5t)
               (document-creation-time :before s6c)
               (document-creation-time :before s6d)
               (s6d :overlap s6g)
               (document-creation-time :overlap s7l)
               (document-creation-time :before s8c)
               (document-creation-time :before s8d)
               (s8d :overlap s8c)
               (document-creation-time :before s9d)
               (s9d :overlap s9b)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9bp)
               (document-creation-time :before s10x)
               (document-creation-time :before s11d1)
               (s11d1 :overlap s11d)
               (document-creation-time :before s12d1)
               (s12d1 :overlap s12p)
               (s12d2 :overlap s12p)
               (document-creation-time :overlap s13c)
               (document-creation-time :before s14d)
               (s14d :overlap s14a)
               (document-creation-time :before s15dd)
               (document-creation-time :before s16c)
               (document-creation-time :before s17d)
               (s17d :contained s17t)
               (document-creation-time :before s19d)
               (s19d :overlap s19a)
               (document-creation-time :before s20d)
               (s20d :overlap s20b)
               (document-creation-time :before s21d)
               (s21d :overlap s21m)
               (document-creation-time :before s22d)
               (s22d :overlap s22b)
               (document-creation-time :before s23d)
               (s23d :overlap s23b)
               (document-creation-time :before s24d1)
               (s24d1 :overlap s24ct)
               (s24d2 :overlap s24bb)
               (s24d3 :contained s24sx)
               (document-creation-time :overlap s25p)
               (document-creation-time :overlap s26a)
               (document-creation-time :overlap s27y)
               (document-creation-time :overlap s28p)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s30ya)
               (document-creation-time :overlap s31b)
               (s6c :after s8c)
               (s8c :after s9b)
               (s9b :after s9bp)
               (s9bp :after s10c)
               (s10c :after s11ev)
               (s11d :after s12p)
               (s12p :after s14a)
               (s14a :after s15p)
               (s15p :after s16b)
               (s16b :after s17j)
               (s17j :after s18r)
               (s18r :after s19a)
               (s19a :after s20b)
               (s20b :after s21m)
               (s21m :after s22b)
               (s22b :after s23b)
               (s23b :after s24b))
    :modal ((root :modal author)
            (author :neutral-affirmative s3r)
            (author :neutral-affirmative s5t)
            (author :full-negative s4s)
            (author :full-negative s8b)
            (author :full-negative s10lo)
            (author :full-negative s16f)
            (author :full-negative s23f)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1h)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2h)
            (author :full-affirmative s3h)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p)
            (author :full-affirmative s3pl)
            (author :full-affirmative s3ks)
            (author :full-affirmative s3kb)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6q)
            (author :full-affirmative s6br)
            (author :full-affirmative s7l)
            (author :full-affirmative s7v)
            (author :full-affirmative s7h)
            (author :full-affirmative s8c)
            (author :full-affirmative s8p)
            (author :full-affirmative s9b)
            (author :full-affirmative s9bp)
            (author :full-affirmative s9yu)
            (author :full-affirmative s10x)
            (author :full-affirmative s10c)
            (author :full-affirmative s10d)
            (author :full-affirmative s10sp)
            (author :full-affirmative s10jr)
            (author :full-affirmative s10l)
            (author :full-affirmative s10ling)
            (author :full-affirmative s10wd)
            (author :full-affirmative s11d)
            (author :full-affirmative s11ev)
            (author :full-affirmative s11ev2)
            (author :full-affirmative s12p)
            (author :full-affirmative s12g)
            (author :full-affirmative s12h)
            (author :full-affirmative s13c)
            (author :full-affirmative s13s)
            (author :full-affirmative s13k)
            (author :full-affirmative s13pl)
            (author :full-affirmative s13zz)
            (author :full-affirmative s13gg)
            (author :full-affirmative s14a)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16b)
            (author :full-affirmative s16k)
            (author :full-affirmative s17j)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s17m)
            (author :full-affirmative s17x)
            (author :full-affirmative s17bo)
            (author :full-affirmative s17v)
            (author :full-affirmative s18r)
            (author :full-affirmative s18d)
            (author :full-affirmative s18bo)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20b)
            (author :full-affirmative s20c)
            (author :full-affirmative s20e)
            (author :full-affirmative s20f)
            (author :full-affirmative s21m)
            (author :full-affirmative s21u)
            (author :full-affirmative s22b)
            (author :full-affirmative s22cr)
            (author :full-affirmative s22p)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s24b)
            (author :full-affirmative s24ct)
            (author :full-affirmative s24bb)
            (author :full-affirmative s24b2)
            (author :full-affirmative s24sx)
            (author :full-affirmative s24bo)
            (author :full-affirmative s25p)
            (author :full-affirmative s25b)
            (author :full-affirmative s26a)
            (author :full-affirmative s26pc)
            (author :full-affirmative s26cv)
            (author :full-affirmative s26ym)
            (author :full-affirmative s27j)
            (author :full-affirmative s27y)
            (author :full-affirmative s27ms)
            (author :full-affirmative s28p)
            (author :full-affirmative s28wd)
            (author :full-affirmative s28wk)
            (author :full-affirmative s28hs)
            (author :full-affirmative s29p)
            (author :full-affirmative s29dn)
            (author :full-affirmative s30ya)
            (author :full-affirmative s30bc)
            (author :full-affirmative s30zi)
            (author :full-affirmative s30bq)
            (author :full-affirmative s31b)
            (author :full-affirmative s31p)
            (author :full-affirmative s31i))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s5w :same-entity s7w)
            (s6t :same-entity s8t)
            (s6v :same-entity s9crtc)
            (s7w :same-entity s9w)
            (s8t :same-entity s10tt)
            (s9w :same-entity s10wt)
            (s9dj :same-entity s10j)
            (s10tt :same-entity s12c2)
            (s12c2 :same-entity s13cc)
            (s13cc :same-entity s14ct)
            (s14ct :same-entity s15z)
            (s15z :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s23t)
            (s23t :same-entity s25cc)
            (s25cc :same-entity s26st)
            (s26st :same-entity s27c)
            (s27c :same-entity s28cc)
            (s28cc :same-entity s30c)
            (s30c :same-entity s31cc)
            (s11g :same-entity s14c)
            (s14c :same-entity s16n)
            (s14lz :same-entity s15l)
            (s9crtc :same-entity s12c)
            (s12c :same-entity s19crtc)
            (s19crtc :same-entity s22cc)
            (s16n :same-entity s24c))
    )

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i2 / identity-91
        :ARG1 (s1c / company
            :name (s1n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s1x / 电视台
            :mod (s1x2 / 收费-01
                :aspect state)
            :quant 1
            :unit (s1x3 / 间)
            :place (s1c2 / country
                :name (s1n2 / name
                    :op1 "加拿大")))
        :aspect state)
    :op2 (s1x4 / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name
                :op1 "普通话"))
        :temporal (s1x10 / 时段
            :mod (s1x11 / 大部分))
        :aspect habitual)
    :op3 (s1x5 / 设-01
        :ARG1 (s1a2 / and
            :op1 (s1x6 / 时段
                :mod (s1x7 / 节目)
                :medium (s1l2 / language
                    :name (s1n4 / name
                        :op1 "韩语")))
            :op2 (s1x8 / 时段
                :mod (s1x9 / 节目)
                :medium (s1l3 / language
                    :name (s1n5 / name
                        :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i2 / identity-91
        :ARG1 (s2x / 股东
            :ARG2-of (s2h2 / have-org-role-91
                :ARG1 (s2x3 / 台
                    :mod (s2x4 / 该)))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2x2 / 大)
                :ARG3 (s2x9 / 最)))
        :ARG2 (s2c / company
            :name (s2n / name
                :op1 "新"
                :op2 "时代"
                :op3 "传媒"
                :op4 "集团")
            :ARG1-of (s2i3 / identity-91
                :ARG2 (s2x10 / 公司
                    :mod (s2x11 / 子)
                    :part (s2c5 / company
                        :name (s2n9 / name
                            :op1 "新"
                            :op2 "时代"
                            :op3 "集团")))))
        :aspect state)
    :op2 (s2x5 / 设-01
        :ARG1 (s2x6 / 总部)
        :ARG3 (s2c3 / city
            :name (s2n3 / name
                :op1 "列治文")
            :part-of (s2l / local-region
                :name (s2n4 / name
                    :op1 "大"
                    :op2 "温哥华"
                    :op3 "地区")
                :part-of (s2p / province
                    :name (s2n7 / name
                        :op1 "卑诗省"))))
        :aspect performance)
    :op3 (s2x7 / 设-01
        :ARG1 (s2x8 / 分部)
        :ARG3 (s2c4 / city
            :name (s2n5 / name
                :op1 "列治文山")
            :part-of (s2l2 / local-region
                :name (s2n6 / name
                    :op1 "大"
                    :op2 "多伦多"
                    :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name
                        :op1 "安大略省"))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 设有-01
        :ARG0 (s3x3 / 台
            :mod (s3x4 / 该))
        :ARG1 (s3x5 / 频道
            :quant 2
            :unit (s3x6 / 条)
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3a2 / and
                    :op1 (s3x12 / 频道
                        :mod (s3x13 / 主)
                        :ARG1-of (s3i5 / identity-91
                            :ARG2 (s3x11 / 台
                                :ord (s3o2 / ordinal-entity
                                    :value 1)))
                        :ARG0-of (s3x9 / 播放-01
                            :manner (s3x10 / 标清)
                            :aspect habitual))
                    :op2 (s3b2 / broadcast-program
                        :name (s3n / name
                            :op1 "城市"
                            :op2 "2"
                            :op3 "高清"
                            :op4 "台")
                        :ARG0-of (s3x7 / 播放-01
                            :aspect habitual
                            :manner (s3x8 / 高清))))
                :aspect state))
        :temporal (s3x2 / 现时)
        :aspect state)
    :op2 (s3x14 / 接收-01
        :ARG1 s3x12
        :place (s3x15 / 全国)
        :medium (s3o / or
            :op1 (s3x16 / 电视
                :mod (s3x17 / 有线))
            :op2 (s3x18 / 电视
                :mod (s3x19 / 宽带))
            :op3 (s3x20 / 电视
                :mod (s3x21 / 卫星)))
        :aspect habitual)
    :op3 (s3x22 / 播放-01
        :ARG1 s3b2
        :temporal (s3x23 / 初期
            :op1 (s3x24 / 启-01
                :ARG1 (s3x29 / 播-01
                    :aspect habitual)
                :aspect performance))
        :medium (s3x25 / 系统
            :mod (s3x26 / 电视
                :mod (s3x27 / 宽带))
            :possessor (s3x28 / 公司
                :name (s3n2 / name
                    :op1 "贝尔")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 不同-01
        :ARG0 (s4a2 / and
            :op1 (s4x5 / 频道
                :part (s4c / company
                    :name (s4n / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "电视"))
                :mod (s4x6 / 主)
                :ARG1-of (s4i3 / identity-91
                    :ARG2 (s4x4 / 姊妹台
                        :possessor s4c2)))
            :op2 (s4x7 / 频道
                :quant 2
                :unit (s4x8 / 条)
                :part-of (s4c2 / company
                    :name (s4n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :aspect state)
    :op2 (s4x2 / 播放-01
        :ARG0 s4x7
        :place (s4x9 / 全国)
        :medium (s4x10 / 讯号
            :mod (s4x11 / 同一))
        :aspect habitual)
    :op3 (s4x3 / 设-01
        :ARG0 s4x7
        :ARG1 (s4a3 / and
            :op1 (s4x12 / 版
                :mod (s4c3 / country-region
                    :name (s4n3 / name
                        :op1 "加东")))
            :op2 (s4x13 / 版
                :mod (s4c4 / country-region
                    :name (s4n4 / name
                        :op1 "加西"))))
        :aspect state
        :polarity -))

# ::snt 5
# sentence level graph:
(s5x / 追溯-02
    :ARG0 (s5x2 / 历史
        :mod (s5c / company
            :name (s5n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s5c2 / company
        :name (s5n3 / name
            :op1 "世界"
            :op2 "电视")
        :mod (s5c3 / city
            :name (s5n2 / name
                :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 创办-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "刘天均"))
        :ARG1 (s6x2 / 台
            :mod (s6x3 / 该))
        :aspect performance)
    :op2 (s6x4 / 获-01
        :ARG0 s6x2
        :ARG1 (s6x5 / 牌照
            :mod (s6x6 / 电视
                :mod (s6x7 / 收费))
            :mod (s6x8 / 地区性)
            :ARG1-of (s6x9 / 发放-01
                :ARG0 (s6g / government-organization
                    :name (s6n2 / name
                        :op1 "加拿大"
                        :op2 "视讯"
                        :op3 "委员会")
                    :ARG1-of (s6i3 / identity-91
                        :ARG2 (s6o2 / organization
                            :name (s6n3 / name
                                :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6x10 / 启-02
        :ARG0 s6x2
        :ARG1 (s6x11 / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7x4 / 广播-01
            :ARG0 (s7c / company
                :name (s7n / name
                    :op1 "世界"
                    :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province
            :name (s7n2 / name
                :op1 "卑诗省"))
        :aspect state)
    :op2 (s7x2 / 服务-01
        :ARG0 s7c
        :ARG1 (s7x5 / 社群
            :part (s7x6 / 族裔
                :mod (s7x7 / 少数))
            :place (s7x8 / 省内))
        :medium (s7x9 / 语言
            :ARG2-of (s7i2 / include-91
                :ARG1 (s7a2 / and
                    :op1 (s7l / language
                        :name (s7n3 / name
                            :op1 "粤语"))
                    :op2 (s7l2 / language
                        :name (s7n4 / name
                            :op1 "国语"))
                    :op3 (s7l3 / language
                        :name (s7n5 / name
                            :op1 "旁遮普语"))
                    :op4 (s7x10 / 等))))
        :aspect habitual)
    :op3 (s7x3 / 设-01
        :ARG1 (s7x11 / 总部)
        :ARG3 (s7r / road
            :name (s7n6 / name
                :op1 "甘比街")
            :place (s7c2 / city
                :name (s7n7 / name
                    :op1 "温哥华"
                    :op2 "市")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 允许-01
        :ARG1 (s8x2 / 台
            :mod (s8x3 / 该))
        :ARG2 (s8x4 / 播放-01
            :ARG0 s8x2
            :ARG1 (s8x5 / 广告)
            :aspect process)
        :polarity -
        :temporal (s8x6 / 当年)
        :aspect state)
    :op2 (s8x7 / 来自-01
        :ARG0 (s8x8 / 收入)
        :ARG1 (s8x9 / 收费-01
            :ARG3 (s8x10 / 定义户))
        :aspect state)
    :op3 (s8x11 / 取消-01
        :ARG1 (s8x12 / 限制
            :mod (s8x13 / 此))
        :temporal (s8d / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 申请-01
        :ARG0 (s9c / company
            :name (s9n / name
                :op1 "世界"
                :op2 "电视"))
        :ARG1 (s9x2 / 牌照
            :mod (s9x3 / 电视
                :medium (s9l2 / language
                    :name (s9n2 / name
                        :op1 "中文"))
                :ARG0-of (s9x16 / 收费-01))
            :mod (s9x8 / 全国性))
        :ARG2 (s9g / government-organization
            :name (s9n3 / name
                :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9x6 / 批-01
        :ARG0 (s9x7 / 当局)
        :ARG1 (s9x4 / 予-01
            :ARG0 s9x7
            :ARG1 (s9x5 / 牌照
                :mod (s9x9 / 此))
            :ARG2 (s9c2 / company
                :name (s9n4 / name
                    :op1 "加拿大"
                    :op2 "中文"
                    :op3 "电视"
                    :op4 "有限"
                    :op5 "公司")
                :ARG1-of (s9x10 / 创办-01
                    :ARG0 (s9i2 / individual-person
                        :name (s9n6 / name
                            :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-91
                            :ARG2 (s9i3 / individual-person
                                :name (s9n7 / name
                                    :op1 "章小蕙"))
                            :ARG3 (s9x11 / 父)))
                    :place (s9p / province
                        :name (s9n5 / name
                            :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9x13 / 简称-01
                    :ARG2 (s9n8 / name
                        :op1 (s9x14 / 中文)
                        :op2 (s9x15 / 电视))
                    :aspect state))
            :temporal (s9d2 / date-entity
                :year (s9x12 / 1984))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10a2 / and
        :op1 (s10x13 / 加入-02
            :ARG0 s10x12
            :ARG1 (s10x14 / 条款)
            :ARG2 (s10x15 / 牌照
                :mod (s10x16 / 电视
                    :medium (s10l4 / language
                        :name (s10n5 / name
                            :op1 "中文"))))
            :aspect performance)
        :op2 (s10x18 / 限制-02
            :ARG0 s10x12
            :ARG1 s10c
            :ARG2 (s10x20 / 落地-01
                :ARG0 s10c
                :place (s10p / province
                    :name (s10n6 / name
                        :op1 "卑诗省"))
                :aspect performance
                :range (s10x24 / 内
                    :op1 (s10t / temporal-quantity
                        :quant 2
                        :unit (s10x25 / 年))))
            :aspect state)
        :ARG2-of (s10h2 / have-reason-91
            :ARG1 (s10x7 / 维持-01
                :ARG1 (s10c2 / company
                    :name (s10n7 / name
                        :op1 "世界"
                        :op2 "电视"))
                :ARG2 (s10x10 / 地位
                    :mod (s10x11 / 电视台
                        :medium (s10l3 / language
                            :name (s10n4 / name
                                :op1 "中文"))
                        :mod (s10x17 / 唯一)
                        :place (s10x21 / 省内))
                    :possessor s10c)
                :aspect activity)))
    :ARG2 (s10a / and
        :op1 (s10x8 / 见-01
            :ARG0 (s10x12 / 当局)
            :ARG1 (s10x9 / 处于-01
                :ARG0 (s10c / company
                    :name (s10n3 / name
                        :op1 "加拿大"
                        :op2 "中文"
                        :op3 "电视"
                        :op4 "广播"))
                :ARG1 (s10x22 / 阶段
                    :temporal-of (s10x23 / 起步-01
                        :ARG0 s10c
                        :aspect state))
                :aspect state)
            :aspect state)
        :op2 (s10x / 认为-01
            :ARG0 s10x12
            :ARG1 (s10x2 / 支持-01
                :ARG0 (s10l / local-region
                    :name (s10n2 / name
                        :op1 "温哥华"
                        :op2 "地区"))
                :ARG1 (s10x3 / 电视台
                    :ARG0-of (s10x4 / 竞争-01
                        :mod (s10x5 / 相互)
                        :aspect endeavor)
                    :unit (s10x6 / 间)
                    :quant 2
                    :medium (s10l2 / language
                        :name (s10n / name
                            :op1 "中文")))
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11a2 / and
        :op1 (s11c / company
            :name (s11n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "集团")
            :mod (s11x2 / 旗下)
            :possessor (s11i2 / individual-person
                :name (s11n2 / name
                    :op1 "冯永发")
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11x3 / 商人
                        :mod (s11x4 / 华裔)
                        :place (s11c2 / city
                            :name (s11n / name
                                :op1 "温哥华"))))))
        :op2 (s11c5 / company
            :name (s11n6 / name
                :op1 "电视"
                :op2 "广播"
                :op3 "国际"
                :op4 "有限"
                :op5 "公司")))
    :ARG1 (s11a / and
        :op1 (s11x5 / 斥资-01
            :ARG1 (s11x7 / 收购-01
                :ARG1 (s11x8 / 资产
                    :possessor (s11c3 / company
                        :name (s11n4 / name
                            :op1 "中文"
                            :op2 "电视")))
                :aspect process)
            :ARG2 (s11m / monetary-quantity
                :unit (s11x6 / 加元)
                :quant 9250000)
            :aspect performance)
        :op2 (s11x9 / 收购-01
            :ARG1 (s11c4 / company
                :name (s11n5 / name
                    :op1 "国泰"
                    :op2 "电视"))
            :aspect performance
            :temporal (s11x10 / 同时)
            :instrument (s11m2 / monetary-quantity
                :quant 3800000)))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x5 / 批准-01
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "CRTC"))
        :ARG1 (s12x2 / 交易
            :unit (s12x3 / 项)
            :quant 2)
        :mod (s12x4 / 分别)
        :temporal (s12a2 / and
            :op1 (s12d2 / date-entity
                :month 10
                :year 1993)
            :op2 (s12d / date-entity
                :month 12
                :year 1993))
        :aspect performance)
    :op2 (s12x6 / 改组-01
        :ARG0 (s12x9 / 台
            :quant 2)
        :temporal (s12x7 / 随后)
        :mod (s12x8 / 亦)
        :aspect performance)
    :op3 (s12x10 / 改组-01
        :ARG1 (s12x11 / 牌照
            :mod (s12x12 / 电视)
            :mod (s12x13 / 地区性)
            :ARG0-of (s12x14 / 属-02
                :ARG1 (s12c / company
                    :name (s12n2 / name
                        :op1 "国泰"
                        :op2 "电视"))
                :mod (s12x15 / 原)
                :aspect state))
        :aspect performance
        :end-state (s12c3 / company
            :name (s12n4 / name
                :op1 "城市"
                :op2 "电视")))
    :op4 (s12x16 / 改组-01
        :ARG1 (s12x17 / 牌照
            :mod (s12x18 / 电视)
            :mod (s12x19 / 全国性)
            :ARG0-of (s12x20 / 属-02
                :ARG1 (s12c2 / company
                    :name (s12n3 / name
                        :op1 "中文"
                        :op2 "电视"))
                :mod (s12x21 / 原)
                :aspect state))
        :end-state (s12c4 / company
            :name (s12n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x19 / 继续-01
        :ARG1 (s13x20 / 限于-02
            :ARG0 (s13c3 / company
                :name (s13n5 / name
                    :op1 "城市"
                    :op2 "电视"))
            :ARG1 (s13x5 / 以内
                :op1 (s13p / province
                    :name (s13n2 / name
                        :op1 "卑诗省")))
            :ARG2 (s13x21 / 广播-01
                :ARG0 s13c3
                :aspect habitual)
            :aspect state)
        :aspect state
        :temporal (s13x17 / 后
            :op1 (s13x18 / 改组-01
                :aspect performance)))
    :op2 (s13i2 / identity-91
        :ARG1 (s13x2 / 语言
            :medium-of (s13x6 / 服务-01
                :aspect habitual)
            :mod (s13x7 / 主要))
        :ARG2 (s13a2 / and
            :op1 (s13l / language
                :name (s13n3 / name
                    :op1 "粤语"))
            :op2 (s13l2 / language
                :name (s13n / name
                    :op1 "普通话")))
        :aspect state)
    :op3 (s13x9 / 开始-01
        :ARG0 (s13c / company)
        :ARG1 (s13x10 / 播放-01
            :ARG0 s13c
            :ARG1 (s13x11 / 节目
                :possessor (s13c2 / company
                    :name (s13n4 / name
                        :op1 "亚洲"
                        :op2 "电视")))
            :aspect habitual)
        :aspect state)
    :op4 (s13b / but-91
        :ARG1 (s13x12 / 制作-01
            :ARG0 s13c
            :ARG1 (s13x14 / 节目
                :place (s13x15 / 本地)
                :quant (s13x16 / 一些))
            :mod (s13x13 / 也)
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 计划-01
    :ARG0 (s14c3 / company
        :name (s14n3 / name
            :op1 "新"
            :op2 "时代集团"))
    :ARG1 (s14x2 / 售-01
        :ARG0 s14c3
        :ARG1 (s14c / company
            :name (s14n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s14c2 / company
            :name (s14n2 / name
                :op1 "罗渣士"
                :op2 "通讯"
                :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor
    :purpose (s14x5 / 发展-05
        :ARG0 s14c3
        :ARG1 (s14c4 / company
            :name (s14n4 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect process
        :manner (s14x4 / 集中)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 计划-01
        :ARG0 (s15c / company
            :name (s15n / name
                :op1 "罗渣士"))
        :ARG1 (s15a2 / and
            :op1 (s15x7 / 转型-01
                :ARG0 (s15t / thing
                    :refer-person 3rd
                    :refer-number singular)
                :source (s15x11 / 电视台
                    :mod (s15x12 / 有线))
                :end-state (s15x8 / 频道
                    :mod (s15x9 / 广播
                        :mod (s15x10 / 地面)))
                :aspect process)
            :op2 (s15x2 / 加入-02
                :ARG0 s15c
                :ARG2 (s15x3 / 节目
                    :medium (s15x4 / 语言
                        :unit (s15x5 / 种)
                        :quant 11)
                    :mod (s15x6 / 电视))
                :aspect process))
        :aspect endeavor
        :temporal (s15x13 / 当时)))

# ::snt 16
# sentence level graph:
(s16h / have-reason-91
    :ARG1 (s16x9 / 告吹-00
        :ARG0 (s16x10 / 计划)
        :aspect state)
    :ARG2 (s16a / and
        :op1 (s16x / 改变-01
            :ARG0 (s16c / company
                :name (s16n / name
                    :op1 "新"
                    :op2 "时代"))
            :ARG1 (s16x2 / 初衷)
            :temporal (s16x3 / 后来)
            :aspect performance)
        :op2 (s16x4 / 表示-01
            :ARG0 s16c
            :ARG1 (s16x5 / 无意-01
                :ARG0 s16c
                :ARG1 (s16x6 / 放弃-01
                    :ARG0 s16c
                    :ARG1 (s16x7 / 牌照
                        :possessor (s16c2 / company
                            :name (s16n2 / name
                                :op1 "城市"
                                :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16x8 / 听证会
                :place (s16g / government-organization
                    :name (s16n3 / name
                        :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17x6 / 改革-01
            :ARG1 (s17c3 / company
                :name (s17n4 / name
                    :op1 "城市"
                    :op2 "电视"))
            :mod (s17x10 / 再度)
            :aspect performance)
        :op2 (s17x7 / 转型-01
            :ARG0 s17c3
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :end-state (s17x11 / 频道
                :quant 1
                :unit (s17x12 / 个)
                :mod (s17x13 / 全)
                :medium (s17l2 / language
                    :name (s17n5 / name
                        :op1 "普通话")))
            :aspect performance)
        :op3 (s17x8 / 转移-01
            :ARG1 (s17x14 / 对象)
            :ARG2 (s17x15 / 移民
                :mod (s17c4 / country-region
                    :name (s17n6 / name
                        :op1 "香港"))
                :ARG0-of (s17x16 / 讲-01
                    :ARG1 (s17l3 / language
                        :name (s17n7 / name
                            :op1 "粤语"))
                    :aspect state))
            :ARG3 (s17a4 / and
                :op1 (s17x17 / 移民
                    :mod (s17c5 / country
                        :name (s17n8 / name
                            :op1 "中国")))
                :op2 (s17x18 / 移民
                    :mod (s17c6 / country-region
                        :name (s17n9 / name
                            :op1 "台湾")))
                :ARG0-of (s17x19 / 讲-01
                    :ARG1 (s17l4 / language
                        :name (s17n10 / name
                            :op1 "普通话"))
                    :aspect state))
            :aspect performance)
        :op4 (s17x9 / 改为-01
            :ARG2 (s17x20 / 播放-01
                :ARG1 (s17x21 / 节目
                    :ARG1-of (s17x22 / 制作-01
                        :ARG0 (s17a5 / and
                            :op1 (s17x23 / 电视台
                                :place (s17c7 / country-region
                                    :name (s17n11 / name
                                        :op1 "中国"
                                        :op2 "大陆")))
                            :op2 (s17x24 / 电视台
                                :place (s17c8 / country-region
                                    :name (s17n12 / name
                                        :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17x / 增加-01
        :ARG1 (s17x3 / 移民
            :ARG0-of (s17a2 / and)
            :ARG0-of (s17x5 / 操-01
                :ARG1 (s17l / language
                    :name (s17n / name
                        :op1 "普通话"))
                :reason (s17x4 / 来自-01
                    :ARG0 s17x3
                    :ARG1 (s17a3 / and
                        :op1 (s17c / country
                            :name (s17n2 / name
                                :op1 "中国"))
                        :op2 (s17c2 / country-region
                            :name (s17n3 / name
                                :op1 "台湾")))
                    :aspect state)
                :aspect state))
        :manner (s17x2 / 逐渐)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 顶替-01
        :ARG1 (s18c / company
            :name (s18n / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :ARG2 (s18x3 / 市场
            :mod (s18x4 / 电视)
            :mod (s18x5 / 移民
                :mod (s18c2 / city
                    :name (s18n2 / name
                        :op1 "香港"))
                :medium (s18l / language
                    :name (s18n3 / name
                        :op1 "粤语"))))
        :aspect performance)
    :op2 (s18x2 / 调往-01
        :ARG1 (s18x6 / 节目
            :quant (s18x7 / 部分
                :mod (s18x8 / 小))
            :possessor (s18c3 / company
                :name (s18n4 / name
                    :op1 "香港"
                    :op2 "亚洲"
                    :op3 "电视")))
        :ARG2 (s18c4 / company
            :name (s18n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG0-of (s18x10 / 播放-01
                :ARG1 s18x6
                :aspect habitual))
        :mod (s18x9 / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19x / 申请-01
    :ARG0 (s19c / company
        :name (s19n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s19x2 / 改为-01
        :ARG1 (s19x9 / 牌照
            :possessor s19c)
        :ARG2 (s19x4 / 牌照
            :mod (s19x5 / 电视
                :place (s19x6 / 全国性)
                :mod (s19x7 / 收费)))
        :aspect process
        :source (s19x8 / 电视
            :place (s19x10 / 地区性)
            :mod (s19x11 / 收费)))
    :ARG2 (s19g / government-organization
        :name (s19n2 / name
            :op1 "CRTC")
        :ARG2 (s19x3 / 牌照))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x2 / 批-01
        :ARG1 (s20x3 / 申请)
        :aspect performance
        :temporal (s20d / date-entity
            :month 5
            :year 2001))
    :op2 (s20x4 / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s20x5 / 播放-01
            :ARG0 s20c
            :place (s20x6 / 全国)
            :aspect habitual)
        :mod (s20x7 / 亦)
        :temporal (s20d2 / date-entity
            :year 2001
            :season (s20x8 / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 迁至-01
        :ARG1 (s21x2 / 总部
            :place (s21c / city
                :name (s21n / name
                    :op1 "温哥华")
                :place (s21c2 / country-region
                    :name (s21n2 / name
                        :op1 "加西")))
            :possessor (s21x3 / 该台))
        :ARG2 (s21b / building
            :name (s21n4 / name
                :op1 "列治文"
                :op2 "时代坊"
                :op3 "商场"))
        :companion (s21c3 / company
            :name (s21n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG1-of (s21x4 / 属-02
                :ARG0 (s21c4 / company
                    :name (s21n5 / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "集团"))
                :aspect state
                :mod (s21x5 / 同)))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :source (s21x6 / 旧址
            :place (s21r / road
                :name (s21n6 / name
                    :op1 "百老汇"
                    :op2 "西街")
                :place (s21c5 / city
                    :name (s21n7 / name
                        :op1 "温哥华"
                        :op2 "市"))))
        :aspect performance)
    :op2 (s21x7 / 采用-01
        :ARG1 (s21x8 / 用具
            :instrument-of (s21x9 / 摄影)
            :mod (s21x10 / 数码制式))
        :mod (s21x11 / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 申请-01
    :ARG0 (s22c / company
        :name (s22n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s22x4 / 创办-01
        :ARG1 (s22x5 / 频道
            :mod (s22x6 / 电视
                :mod (s22x7 / 收费))
            :mod (s22x8 / 全国性)
            :mod (s22x9 / 另一条)
            :ARG0-of (s22x2 / 播放-01
                :ARG1 (s22x11 / 节目
                    :medium (s22l / language
                        :name (s22n4 / name
                            :op1 "普通话")))
                :aspect habitual
                :mod (s22x10 / 主要)))
        :aspect process)
    :ARG2 (s22g / government-organization
        :name (s22n2 / name
            :op1 "CRTC"))
    :aspect performance
    :mod (s22x3 / 名义
        :name (s22n / name
            :op1 (s22t / talentvision-ii)))
    :temporal (s22d / date-entity
        :year 2008))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23x2 / 批-01
        :ARG1 (s23x3 / 申请)
        :aspect performance
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23x / 曾))
    :ARG2 (s23x4 / 启-01
        :ARG0 (s23x6 / 该台)
        :ARG1 (s23x5 / 播-01
            :aspect process)
        :mod (s23x7 / 一直)
        :aspect performance
        :polarity -))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 申请-01
        :ARG0 (s24c / company
            :name (s24n2 / name
                :op1 "新"
                :op2 "时代"))
        :ARG1 (s24x2 / 创办-01
            :ARG0 s24c
            :ARG1 (s24b / broadcast-program
                :name (s24n / name
                    :op1 "Talentvision"
                    :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :mod (s24x3 / 重新)
        :aspect performance
        :mod (s24x12 / 遂))
    :op2 (s24x13 / 批-01
        :aspect performance
        :mod (s24x6 / 再次)
        :temporal (s24d2 / date-entity
            :month 2
            :year 2013))
    :op3 (s24x7 / 启-01
        :ARG1 (s24x8 / 播-01
            :aspect habitual)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :mod (s24x9 / 名义
            :name (s24n3 / name
                :op1 (s24x10 / 城市2)
                :op2 (s24x11 / 高清台)))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 播放-01
    :ARG0 (s25x2 / 频道
        :mod (s25x3 / 主)
        :possessor (s25c / company
            :name (s25n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s25x6 / 电视剧
        :quant 3
        :unit (s25x7 / 套)
        :ARG1-of (s25x9 / 购自-01
            :ARG2 (s25a / and
                :op1 (s25c3 / country-region
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "大陆"))
                :op2 (s25c2 / country-region
                    :name (s25n2 / name
                        :op1 "台湾")))
            :aspect performance
            :mod (s25x10 / 主要)))
    :temporal (s25x4 / 现时)
    :frequency (s25x5 / 每天)
    :mod (s25x8 / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26x / 播放-01
    :ARG2 (s26x11 / 电视剧
        :quant 3
        :unit (s26x12 / 件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26x2 / 天)))
    :purpose (s26x3 / 配合-01
        :ARG1 (s26x4 / 该台
            :ARG0-of (s26x5 / 覆盖-01
                :ARG1 (s26x6 / 岸
                    :quant 2
                    :example (s26a / and
                        :op1 (s26x7 / 东)
                        :op2 (s26x8 / 西)))
                :medium (s26x9 / 讯号
                    :mod (s26x10 / 单一))
                :aspect state))
        :aspect performance)
    :mod (s26x13 / 亦)
    :purpose (s26x14 / 迎合-01
        :ARG1 (s26x15 / 观众
            :place (s26x16 / 时区
                :mod (s26x17 / 不同)))
        :aspect performance)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27x / 自制-01
        :ARG0 (s27c / company
            :name (s27n2 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s27x8 / 节目
            :mod (s27x9 / 电视))
        :purpose (s27x2 / 满足-01
            :ARG2 (s27x3 / 条款
                :ARG1-of (s27x4 / 定下-01
                    :ARG0 (s27g / government-organization
                        :name (s27n / name
                            :op1 "CRTC"))
                    :aspect performance)
                :mod (s27x5 / 制作-01
                    :place (s27x6 / 本地)
                    :aspect performance))
            :aspect performance)
        :mod (s27x7 / 亦)
        :aspect performance)
    :ARG2 (s27x10 / 购入-01
        :ARG1 (s27x12 / 节目
            :mod (s27x13 / 电视))
        :place (s27x11 / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 播放-01
        :ARG1 (s28s / show
            :name (s28n / name
                :op1 "晚间"
                :op2 "新闻")
            :ARG1-of (s28i4 / identity-91
                :ARG2 (s28x3 / 节目
                    :mod (s28x4 / 新闻)
                    :ARG1-of (s28x5 / 自制-01
                        :ARG0 (s28c / company
                            :name (s28n2 / name
                                :op1 "城市"
                                :op2 "电视"))
                        :aspect performance))))
        :temporal (s28x6 / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d / date-entity
                :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28i2 / identity-91
        :ARG1 (s28x7 / 长度
            :duration-of (s28x8 / 节目))
        :ARG2 (s28t / temporal-quantity
            :quant 1
            :unit (s28x10 / 小时))
        :temporal (s28x9 / 工作日)
        :aspect state)
    :op3 (s28i3 / identity-91
        :ARG1 s28x7
        :ARG2 (s28t2 / temporal-quantity
            :quant 0.5
            :unit (s28x11 / 小时))
        :temporal (s28x12 / 周末)
        :aspect state)
    :op4 (s28x2 / 回放-00
        :ARG1 s28s
        :temporal (s28a2 / and
            :op1 (s28d2 / date-entity
                :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity
                :weekday (s28x13 / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity
                :weekday (s28x14 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29x / 制作-01
        :ARG0 (s29x2 / 直播室
            :place (s29b / building
                :name (s29n / name
                    :op1 "时代坊")
                :place (s29c / city
                    :name (s29n2 / name
                        :op1 "列治文"))))
        :ARG1 (s29x3 / 节目)
        :aspect performance)
    :op2 (s29x4 / 担任-01
        :ARG0 (s29a2 / and
            :op1 (s29i2 / individual-person
                :name (s29n3 / name
                    :op1 "邱荣"))
            :op2 (s29i3 / individual-person
                :name (s29n4 / name
                    :op1 "叶一滔"))
            :op3 (s29i4 / individual-person
                :name (s29n5 / name
                    :op1 "成松子")))
        :ARG1 (s29x6 / 主播)
        :manner (s29x5 / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30x / 引入-01
        :ARG0 (s30c5 / company
            :name (s30n5 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s30a2 / and
            :op1 (s30x2 / 节目
                :mod (s30x3 / 新闻)
                :possessor (s30c / company
                    :name (s30n / name
                        :op1 "中央"
                        :op2 "电视台")
                    :place (s30c2 / country
                        :name (s30n2 / name
                            :op1 "中国"))))
            :op2 (s30x4 / 节目
                :mod (s30x5 / 新闻)
                :possessor (s30c3 / company
                    :name (s30n3 / name
                        :op1 "TVBS")
                    :place (s30c4 / country-region
                        :name (s30n4 / name
                            :op1 "台湾")))))
        :instrument (s30x6 / 技术
            :mod (s30x7 / 卫星))
        :mod (s30x8 / 亦)
        :aspect performance)
    :op2 (s30x9 / 自制-01
        :ARG0 s30c5
        :ARG1 (s30x10 / 节目
            :mod (s30x11 / 种类
                :mod (s30x12 / 其它))
            :ARG0-of (s30x14 / 包括-01
                :ARG1 (s30a3 / and
                    :op1 (s30b8 / broadcast-program
                        :name (s30n13 / name
                            :op1 "《"
                            :op2 "在"
                            :op3 "加"
                            :op4 "学"
                            :op5 "英语"
                            :op6 "》"))
                    :op2 (s30b7 / broadcast-program
                        :name (s30n12 / name
                            :op1 "《"
                            :op2 "城市"
                            :op3 "大"
                            :op4 "视界"
                            :op5 "》"))
                    :op3 (s30b6 / broadcast-program
                        :name (s30n11 / name
                            :op1 "《"
                            :op2 "专家"
                            :op3 "来"
                            :op4 "开讲"
                            :op5 "》"))
                    :op4 (s30b5 / broadcast-program
                        :name (s30n10 / name
                            :op1 "《"
                            :op2 "枫华"
                            :op3 "博览"
                            :op4 "》"))
                    :op5 (s30b4 / broadcast-program
                        :name (s30n9 / name
                            :op1 "《"
                            :op2 "都市"
                            :op3 "有约"
                            :op4 "》"))
                    :op6 (s30b3 / broadcast-program
                        :name (s30n8 / name
                            :op1 "《"
                            :op2 "新"
                            :op3 "枫采"
                            :op4 "》"))
                    :op7 (s30b2 / broadcast-program
                        :name (s30n7 / name
                            :op1 "《"
                            :op2 "家国"
                            :op3 "纵横"
                            :op4 "》"))
                    :op8 (s30b / broadcast-program
                        :name (s30n6 / name
                            :op1 "《"
                            :op2 "两岸"
                            :op3 "三地"
                            :op4 "加国"
                            :op5 "情"
                            :op6 "》")))
                :aspect state))
        :mod (s30x13 / 亦)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 介乎-01
        :ARG0 (s31x2 / 时段
            :temporal-of (s31x3 / 节目
                :medium (s31l / language
                    :name (s31n / name
                        :op1 "韩语"))
                :possessor (s31c / company
                    :name (s31n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :ARG1 (s31r / range
            :op1 (s31d / date-entity
                :time (s31h / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31x4 / 介乎-01
        :ARG0 (s31x5 / 节目
            :ARG1-of (s31x6 / 播放-01
                :aspect habitual)
            :medium (s31l2 / language
                :name (s31n3 / name
                    :op1 "越南语")))
        :ARG1 (s31r2 / range
            :op1 (s31d4 / date-entity
                :time (s31h3 / h01m30))
            :op2 (s31d3 / date-entity
                :time (s31h4 / h04m00))))
    :aspect state)

# document level relations:
(d / document
    :temporal ((s1i2 :overlap s1x2)
        (s1x2 :overlap s1x4)
        (s1x4 :overlap s1x5)
        (document-creation-time :overlap s1i2)
        (s1i2 :overlap s2i2)
        (s2i2 :overlap s2x5)
        (s2x5 :overlap s2x7)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (s3x :overlap s3x9)
        (s3x :overlap s3x7)
        (s3x :overlap s3x14)
        (s3x14 :before s3x22)
        (s3x22 :overlap s3x24)
        (s3x24 :overlap s3x29)
        (document-creation-time :overlap s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x3)
        (document-creation-time :overlap s5x)
        (document-creation-time :before s6x)
        (s6x :after s6x4)
        (s6d :overlap s6x4)
        (s6x4 :overlap s6x10)
        (s6d :overlap s6x10)
        (s6x10 :overlap s6x11)
        (document-creation-time :overlap s6d)
        (document-creation-time :before s7x)
        (s7x :overlap s7x4)
        (s7x :overlap s7x2)
        (s7x2 :overlap s7x3)
        (s8x6 :after s8d)
        (s6d :overlap s8x6)
        (document-creation-time :before s8x6)
        (s8x6 :overlap s8x)
        (s8x :overlap s8x4)
        (s8x :overlap s8x7)
        (s8d :overlap s8x11)
        (document-creation-time :before s8d)
        (s9d :overlap s9x)
        (s9d2 :overlap s9x6)
        (s9x6 :overlap s9x4)
        (s9x4 :before s9x10)
        (s9x4 :overlap s9x13)
        (document-creation-time :before s9d)
        (document-creation-time :before s10x13)
        (s10x13 :overlap s10x18)
        (s10x18 :overlap s10x20)
        (s10x20 :overlap s10x7)
        (s10x13 :before s10x8)
        (s10x8 :overlap s10x9)
        (s10x9 :overlap s10x23)
        (s10x8 :overlap s10x)
        (s10x :overlap s10x2)
        (s10x2 :overlap s10x4)
        (s11x :overlap s11x5)
        (s11x5 :overlap s11x7)
        (s11x :overlap s11x9)
        (s12a2 :overlap s12x5)
        (s12x5 :after s12x6)
        (s12x6 :overlap s12x10)
        (s12x6 :overlap s12x16)
        (document-creation-time :before s12d)
        (document-creation-time :before s12d2)
        (s13x19 :overlap s13x20)
        (s13x19 :before s13x18)
        (s13x19 :overlap s13i2)
        (s13i2 :overlap s13x6)
        (s13i2 :overlap s13x9)
        (s13x9 :overlap s13x10)
        (s13x9 :overlap s13x12)
        (s14d :overlap s14x)
        (s14x :overlap s14x2)
        (s14x2 :overlap s14x5)
        (document-creation-time :before s14d)
        (s14x :overlap s15x)
        (s15x :overlap s15x7)
        (s15x :overlap s15x2)
        (s14d :overlap s15x13)
        (s15x :after s16x9)
        (s16x9 :before s16x)
        (s16x :overlap s16x4)
        (s16x4 :overlap s16x5)
        (s16x5 :overlap s16x6)
        (document-creation-time :before s17d)
        (s17x6 :overlap s17x7)
        (s17x7 :overlap s17d)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x16)
        (s17x8 :overlap s17x19)
        (s17x8 :overlap s17x9)
        (s17x9 :overlap s17x20)
        (s17x20 :before s17x22)
        (s17x9 :before s17x)
        (s17x :overlap s17x5)
        (s17x :overlap s17x4)
        (s18x :overlap s18x2)
        (s18x2 :overlap s18x10)
        (s19d :overlap s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s19d)
        (s20d :overlap s20x2)
        (s20d2 :overlap s20x4)
        (s20x4 :overlap s20x5)
        (document-creation-time :before s20d)
        (s21d :overlap s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (document-creation-time :before s21d)
        (s22d :overlap s22x)
        (s22x :overlap s22x2)
        (document-creation-time :overlap s22d)
        (s23d :overlap s23x2)
        (s23x2 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (document-creation-time :overlap s23d)
        (s24d :overlap s24x)
        (s24x :overlap s24x2)
        (s24d2 :overlap s24x13)
        (s24d3 :overlap s24x7)
        (s24x7 :overlap s24x8)
        (document-creation-time :overlap s24d)
        (document-creation-time :depends-on s25x4)
        (s25x5 :overlap s25x)
        (s25x :before s25x9)
        (s25x :overlap s26x)
        (s26x :overlap s26x3)
        (s26x3 :overlap s26x5)
        (s26x :overlap s26x14)
        (document-creation-time :before s27x)
        (s27x :overlap s27x2)
        (s27x :overlap s27x5)
        (s27x :overlap s27x10)
        (document-creation-time :before s28x)
        (s28x :before s28x5)
        (s28x :overlap s28i2)
        (s28x :overlap s28i3)
        (s28x :overlap s28x2)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x9)
        (s30x9 :overlap s30x14)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2h)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2i2)
        (root :modal author)
        (author :full-affirmative s3x10)
        (author :full-affirmative s3x12)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x14)
        (author :full-affirmative s3x29)
        (author :full-affirmative s3x24)
        (author :full-affirmative s3x22)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x7)
        (author :full-affirmative s3i4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x2)
        (author :full-negative s4x3)
        (root :modal author)
        (author :neutral-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x10)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x11)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-negative s8x)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x11)
        (s8x2 :full-affirmative s8x)
        (s8x :unspecified s8x4)
        (author :full-negative s8x2)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x8)
        (author :full-affirmative s10x4)
        (author :partial-negative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x13)
        (author :full-negative s10x20)
        (author :partial-negative s10x7)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x9)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x5)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x16)
        (root :modal author)
        (author :full-affirmative s13x21)
        (author :full-affirmative s13x20)
        (author :full-affirmative s13x19)
        (author :full-affirmative s13x18)
        (author :full-affirmative s13x6)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x12)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (root :modal author)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x5)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (s16x10 :full-affirmative s16x5)
        (s16x5 :unspecified s16x6)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (root :modal author)
        (author :full-affirmative s17c3)
        (s17c3 :full-affirmative s17x9)
        (s17x9 :unspecified s17x20)
        (author :full-affirmative s17c3)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x2)
        (root :modal author)
        (author :full-affirmative s19x2)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x4)
        (root :modal author)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x7)
        (root :modal author)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x6)
        (s23x6 :full-affirmative s23x4)
        (s23x4 :unspecified s23x5)
        (author :full-negative s23x6)
        (root :modal author)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (s24c :full-affirmative s24x7)
        (s24x7 :unspecified s24x8)
        (author :full-affirmative s24c)
        (root :modal author)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x10)
        (root :modal author)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x)
        (author :full-affirmative s28i2)
        (author :full-affirmative s28i3)
        (author :full-affirmative s28x2)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x14)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x6)
        (author :full-affirmative s31a))
    :coref ((s1c :same-entity s2x3)
        (s2x3 :same-entity s3x3)
        (s3x3 :same-entity s4c2)
        (s4c2 :same-entity s5c)
        (s5c :same-entity s6x2)
        (s6x2 :same-entity s7c)
        (s2p :same-entity s7p)
        (s5c3 :same-entity s7c2)
        (s8x :same-event s8x12)
        (s7c :same-entity s8x2)
        (s5c2 :same-entity s9c)
        (s9x2 :same-entity s9x5)
        (s6o2 :same-entity s9g)
        (s9g :same-entity s9x7)
        (s9c2 :same-entity s10c)
        (s9c :same-entity s10c2)
        (s9g :same-entity s10x12)
        (s5c3 :same-entity s11c2)
        (s10c :same-entity s11c3)
        (s11x4 :subset-of s12x2)
        (s11x9 :subset-of s12x2)
        (s11c2 :subset-of s12x9)
        (s11c4 :subset-of s12x9)
        (s6o2 :same-entity s12g)
        (s12x10 :same-event s13x18)
        (s12c3 :same-entity s13c3)
        (s10p :same-entity s13p)
        (s12c4 :same-entity s14c4)
        (s11c :same-entity s14c3)
        (s12c3 :same-entity s14c)
        (s14c2 :same-entity s15c)
        (s14c :same-entity s15t)
        (s14c3 :same-entity s16c)
        (s15t :same-entity s16c2)
        (s9g :same-entity s16g)
        (s16c2 :same-entity s17c3)
        (s12c4 :same-entity s18c)
        (s18c :same-entity s18c4)
        (s13c2 :same-entity s18c3)
        (s16g :same-entity s19g)
        (s16c2 :same-entity s19c)
        (s19x :same-event s20x3)
        (s19c :same-entity s20c)
        (s20c :same-entity s21x3)
        (s16c :same-entity s21c4)
        (s18c4 :same-entity s21c3)
        (s21x3 :same-entity s22c)
        (s19g :same-entity s22g)
        (s22x :same-event s23x3)
        (s22c :same-entity s23x6)
        (s21c4 :same-entity s24c)
        (s23x6 :same-entity s25c)
        (s25c :same-entity s26x4)
        (s26x4 :same-entity s27c)
        (s19g :same-entity s27g)
        (s27c :same-entity s28c)
        (s27c :same-entity s30c5)
        (s30c5 :same-entity s31c)))

### Differences between run 1 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部 ... (2 more)
  you have, the gold does not: 股东 :possessor 台; company :mod 子公司; 子公司; company :part 子公司; 设-01 :aspect state; and :op3 exist-91; exist-91; exist-91 :ARG1 city; exist-91 :ARG2 分部; exist-91 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 频道; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :aspect habitual; and :op2 broadcast-program ... (29 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 台; have-91 :ARG2 频道; have-91 :temporal 现时; have-91 :aspect state; and :op2 identity-91; identity-91 :mod 分别; 分别; 播放-01 :ARG1 频道; and :op2 company; company; company :name name; 播放-01 :ARG1 company ... (28 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and; 版 :mod country-region ... (5 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; 播放-01 :mod 各自; 各自; 播放-01 :instrument 讯号; 版 :mod None; None; None :name name; None :name name; 版 :mod None
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 获-01 :ARG1 牌照; 电视 :mod 收费; 收费; 牌照 :mod 地区性; 地区性; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; 发放-01 :aspect performance; and :op3 启-02 ... (6 more)
  you have, the gold does not: 获-01 :ARG1 发放-01; 牌照 :mod None; None; 电视 :mod None; None; 发放-01 :ARG2 台; and :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 广播-01 :aspect habitual; 限于-01 :ARG1 province; 限于-01 :aspect state; 社群 :part 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; include-91 :ARG2 语言; include-91; include-91 :ARG1 and ... (3 more)
  you have, the gold does not: and :op1 限制-01; 限制-01; 限制-01 :ARG1 范围; 范围; 范围 :mod 广播-01; 限制-01 :place province; 限制-01 :aspect state; 社群 :mod 族裔; 族裔 :mod None; None; 社群 :place 内; 内; 内 :op1 province; None :ARG2 语言 ... (4 more)
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01 :ARG3 定义户; 定义户; 来自-01 :aspect state
  you have, the gold does not: and :op2 收入; 收入 :source 收费-01; 收费-01 :ARG1 户; 户; 户 :mod 定义; 定义
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; 牌照 :mod 全国性; 全国性; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person ... (22 more)
  you have, the gold does not: 牌照 :mod None; None; 牌照 :mod None; None; 电视 :mod None; None; 创办-01 :place city; city; city :name name; None :ARG1 company; None; None :ARG2 company; company; company :name name ... (2 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG2 牌照; 牌照 :mod 电视; 电视 :medium language; language; language :name name; 加入-02 :aspect performance; and :op2 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内 ... (46 more)
  you have, the gold does not: and :op1 处于-01; 处于-01 :ARG1 业; 业; 业 :mod None; None; 业 :possessor company; 处于-01 :ARG2 阶段; 阶段 :mod None; None; 处于-01 :temporal 当年; 当年; and :op2 have-reason-91; have-reason-91 :ARG1 加入-02; 加入-02 :ARG2 上 ... (46 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: name :op2 "时代"; name :op3 "集团"; company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人 :mod 华裔; 华裔; and :op2 company; 宣布-01 :ARG1 and; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01 ... (17 more)
  you have, the gold does not: and :op1 宣布-01; name :op2 "时代集团"; None :ARG1 individual-person; None; None :ARG2 商人; 商人 :mod None; None; 宣布-01 :op2 company; and :ARG1 收购-01; 收购-01 :ARG0 and; and :temporal date-entity; date-entity; date-entity :year 1992; and :aspect performance
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 改组-01 :ARG0 台; 台; 台 :quant 2; 牌照 :mod 电视; 电视; 牌照 :mod 地区性; 地区性; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company; 属-02 :mod 原; 原; 属-02 :aspect state; and :op4 改组-01 ... (13 more)
  you have, the gold does not: 牌照 :mod None; None; 牌照 :mod None; None; 牌照 :possessor company; 牌照 :end-state company; 牌照 :mod None; None; 牌照 :possessor company; 改组-01 :mod 则; 则
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 改组-01 :aspect performance; and :op2 identity-91 ... (16 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 广播-01; 广播-01 :place 内; 内; 内 :op1 province; 广播-01 :temporal 后; 改组-01 :ARG1 company; 广播-01 :mod 继续; 继续; and :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :medium and; 服务-01 :mod 主要; and :aspect state ... (6 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 售-01 :aspect process; 计划-01 :aspect endeavor; 发展-05 :aspect process
  you have, the gold does not: 计划-01 :aspect performance
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 有线; 转型-01 :end-state 频道; 频道 :mod 广播; 广播; 广播 :mod 地面; 地面 ... (7 more)
  you have, the gold does not: 计划-01 :ARG1 转型-03; 转型-03; 转型-03 :ARG1 thing; 转型-03 :source 台; 台; 台 :mod 电视; 电视 :mod None; None; 转型-03 :end-state 频道; 频道 :mod None; None; 频道 :mod None; None; 转型-03 :aspect performance ... (5 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; and :op2 表示-01; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process; 无意-01 :aspect state ... (1 more)
  you have, the gold does not: but-91; but-91 :ARG1 改变-01; but-91 :ARG2 have-reason-91; have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG1 计划; have-reason-91 :ARG2 表示-01; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :quote 表示-01; 放弃-01 :aspect performance; 听证会 :mod government-organization; have-reason-91 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :ARG1 company; 改革-01 :aspect performance; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :mod 全; 全; 转型-01 :aspect performance; 转移-01 :ARG2 移民; 讲-01 :aspect state; 转移-01 :ARG3 and; and :op1 移民 ... (37 more)
  you have, the gold does not: and :op1 have-reason-91; 改革-01 :ARG0 company; and :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :end-state 频道; 频道 :mod None; None; 转型-03 :temporal date-entity; 转型-03 :aspect performance; 转移-01 :source 移民; 移民 :mod city; city; city :name name ... (17 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 电视; 电视; 市场 :mod 移民; 移民 :medium language; 顶替-01 :aspect performance; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name :op2 "亚洲"; name :op3 "电视" ... (9 more)
  you have, the gold does not: 市场 :mod None; None; 市场 :possessor 移民; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 顶替-01 :aspect state; and :op2 播放-01; 节目 :quant 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视"; company :place city; city ... (3 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 全国性; 电视 :mod 收费; 收费; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; 地区性 ... (4 more)
  you have, the gold does not: 申请-01 :ARG1 改变-01; 改变-01; 改变-01 :ARG1 牌照; 改变-01 :source 电视; 电视 :mod None; None; 电视 :mod None; None; 改变-01 :end-state 电视; 电视 :mod None; 电视 :mod None; None
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 开始-01 :ARG0 company; 播放-01 :aspect habitual; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 开始-01 :temporal 秋季; 秋季 :mod None; None
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: and :op1 迁至-01; 迁至-01; 迁至-01 :ARG1 总部; city :place country-region; country-region; country-region :name name; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; name :op3 "商场"; 迁至-01 :companion company; 属-02 :ARG1 company ... (18 more)
  you have, the gold does not: and :op1 迁-01; 迁-01; 迁-01 :ARG1 总部; 总部 :possessor 台; 台; 台 :mod 该; 该; 总部 :mod None; None; None :name name; 迁-01 :source 旧址; 旧址 :mod road; city :part road; name :op1 "温哥华市" ... (15 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 全国性; 全国性; 频道 :mod 另一条; 另一条; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :mod None; None; 频道 :quant 1; 频道 :unit None; None; 频道 :mod None; None; 频道 :mod None; None; 申请-01 :manner 名义; 名义 :mod company ... (5 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 启-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :ARG0 台; 启-01 :mod 未能; 未能; 启-01 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; 申请-01 :mod 遂; 遂; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台 ... (1 more)
  you have, the gold does not: 创办-01 :ARG1 company; company; company :name name; 批-01 :ARG1 申请-01; 启-01 :ARG0 company; company; company :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 启-01 :manner 名义; 名义 :mod company
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 频道 :mod 主; 主; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; name :op1 "中国"; name :op2 "大陆"; 购自-01 :aspect performance; 购自-01 :mod 主要; 播放-01 :frequency 每天; 每天
  you have, the gold does not: and :op1 播放-01; 频道 :mod None; None; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; and :op2 购-01; 购-01; 购-01 :ARG1 电视剧 ... (5 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 岸 :example and; and :op1 东; 东; and :op2 西; 西; 覆盖-01 :medium 讯号; 讯号 :mod 单一 ... (9 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod None; None; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 台; 台; 台 :mod s26x该; s26x该; and :op2 覆盖-01; 覆盖-01 :ARG0 台; 岸 :mod None ... (9 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 本地 ... (8 more)
  you have, the gold does not: None; None :ARG1 have-91; have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 节目 :mod None; None; 节目 :mod None; None; have-91 :mod 亦; have-91 :purpose 满足-01; 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod None ... (10 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; date-entity :time h19m30; h19m30 ... (26 more)
  you have, the gold does not: 播放-01 :ARG0 company; show :mod None; None; 播放-01 :time h7m30; h7m30; and :op2 长度; 长度 :possessor 节目; 节目 :mod None; None; have-value-91 :ARG1 长度; have-value-91; have-value-91 :ARG2 temporal-quantity; and :op3 长度; 长度 ... (20 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; name; 担任-01 :manner 轮流
  you have, the gold does not: 制作-01 :place 直播室; 直播室 :place market; market; market :name name; name :op2 "时代坊"; 担任-01 :mod 轮流
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company ... (82 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :mod None; None; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 技术 :mod None; None; and :op2 播出-01; 播出-01; 播出-01 :ARG0 company ... (62 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and :op1 介乎-01; 介乎-01; 介乎-01 :ARG0 时段; 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity; date-entity :time h12m00 ... (16 more)
  you have, the gold does not: and :op1 介乎-00; 介乎-00; 介乎-00 :ARG1 时段; 时段 :mod 节目; 时段 :possessor company; 介乎-00 :ARG2 between; between; between :op1 None; None; None :time None; None; None :time None; None; None :time None ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (播放-01(s4) :overlap 设-01(s4)); (document-creation-time :overlap 追溯-02(s5)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)) ... (213 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (identity-91(s2) :overlap exist-91(s2)); (author :full-affirmative exist-91(s2)); (document-creation-time :overlap have-91(s3)); (have-91(s3) :overlap identity-91(s3)); (have-91(s3) :overlap 接收-01(s3)); (have-91(s3) :overlap 播放-01(s3)); (have-91(s3) :overlap 启-01(s3)); (author :full-affirmative have-91(s3)); (不同-01(s4) :overlap 设-01(s4)); (present-reference :overlap 追溯-02(s5)); (创办-01(s6) :before 获-01(s6)); (获-01(s6) :overlap 启-01(s6)); (获-01(s6) :overlap 发放-01(s6)); (author :full-affirmative 启-01(s6)); (创办-01(s6) :after 限制-01(s7)); (限制-01(s7) :overlap 服务-01(s7)); (限制-01(s7) :overlap 广播-01(s7)); (限制-01(s7) :overlap 设-01(s7)); (author :full-affirmative 限制-01(s7)); (company(s5) :same-entity company(s7)); (限制-01(s7) :after 允许-01(s8)); (允许-01(s8) :overlap 取消-01(s8)); (台(s6) :same-entity 台(s8)); (允许-01(s8) :after 申请-01(s9)); (申请-01(s9) :before 批-01(s9)); (company(s7) :same-entity company(s9)) ... (89 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; and :op3 设-01; 设-01; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language ... (1 more)
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设有-01 :aspect state
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台 :mod 该; 该; have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司 ... (14 more)
  you have, the gold does not: 股东 :possessor 台; 台 :mod None; None; 股东 :mod 最大; 最大; company :part company; and :op2 设于-00; 设于-00; 设于-00 :ARG1 总部; 总部 :possessor 台; 设于-00 :place city; 设于-00 :aspect state; and :op3 设有-01; 设有-01 ... (4 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 台 :mod 该; 该; identity-91 :ARG2 and; and :op1 频道; 频道 :mod 主; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道 ... (30 more)
  you have, the gold does not: 台 :mod None; None; and :op2 identity-91; 频道 :mod None; None; 播放-01 :ARG1 频道; 播放-01 :aspect state; identity-91 :ARG2 company; company; company :name name; 播放-01 :ARG1 company; 播放-01 :aspect state; and :op3 接收-01; 接收-01 :instrument and ... (23 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; 频道 :mod 主; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 播放-01 :ARG0 频道; 播放-01 :medium 讯号 ... (7 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :mod None; None; 频道 :possessor company; 播放-01 :ARG1 频道; 播放-01 :manner 讯号; 播放-01 :mod 各自; 各自; and :op3 设有-01; 设有-01; 设有-01 :polarity -; 设有-01 :ARG0 company ... (2 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 台 :mod 该; 该; 牌照 :mod 电视; 电视 :mod 收费; 收费; 牌照 :mod 地区性; 地区性; 发放-01 :aspect performance; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity ... (1 more)
  you have, the gold does not: 台 :mod None; None; 牌照 :mod None; None; 牌照 :topic 电视; 电视 :mod None; None; and :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 启-01 :temporal 同年; 同年 ... (1 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; and :op3 设-01; 设-01; 设-01 :ARG1 总部; 设-01 :ARG3 road; name :op1 "甘比街" ... (2 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod None; None; 范围 :possessor company; 社群 :mod 族裔; 族裔 :mod None; None; 服务-01 :place 内; 内; 内 :op1 province; province; province :name name; name :op1 "卑诗省" ... (8 more)
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 台 :mod 该; 该; 播放-01 :aspect process; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01 :ARG3 定义户; 定义户; 来自-01 :aspect state; 限制 :mod 此; 此
  you have, the gold does not: 台 :mod None; None; and :op2 收入; 收入 :source 收费-01; 收费-01 :ARG1 户; 户; 户 :mod None; None; 收入 :aspect state; 限制 :mod None; None
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 牌照 :mod 全国性; 全国性; 予-01 :ARG0 当局; 牌照 :mod 此; 此; have-rel-role-91 :ARG1 individual-person; have-rel-role-91 ... (20 more)
  you have, the gold does not: 牌照 :mod None; None; 牌照 :topic 电视; 电视 :mod None; None; 电视 :mod None; None; 牌照 :mod None; None; None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG3 父亲; 父亲 ... (4 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 加入-02; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内 ... (40 more)
  you have, the gold does not: and :op1 处于-01; 处于-01 :ARG0 业; 业; 业 :mod None; None; 业 :place country; country; country :name name; 阶段 :mod None; None; 处于-01 :temporal 当年; 当年; 认为-01 :ARG1 难以-01; 难以-01 ... (37 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; company :possessor individual-person; individual-person; individual-person :name name; name :op1 "冯永发"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔 ... (26 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 收购-01 :extent monetary-quantity; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; 收购-01 :extent monetary-quantity; monetary-quantity :quant 380; monetary-quantity :unit 万元; 万元; 收购-01 :mod 同时
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 改组-01 :ARG0 台; 台; 台 :quant 2; 牌照 :mod 电视; 电视; 牌照 :mod 地区性; 地区性; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company; 属-02 :mod 原; 原; 属-02 :aspect state; and :op4 改组-01 ... (12 more)
  you have, the gold does not: 牌照 :mod None; None; 牌照 :possessor company; 牌照 :mod None; None; 牌照 :possessor company; 改组-01 :mod 则; 则
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 改组-01 :aspect performance ... (15 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 以内; 限于-01 :temporal 后; 改组-01 :ARG1 company; 限于-01 :mod 继续; 继续; 限于-01 :aspect state; and :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :ARG1 and; 服务-01 :mod 主要 ... (6 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 售-01 :aspect process; 计划-01 :aspect endeavor; 发展-05 :aspect process
  you have, the gold does not: name :op3 "集团"; name :op2 "时代"; 计划-01 :aspect performance
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 有线; 频道 :mod 广播; 广播; 广播 :mod 地面; 转型-01 :aspect process; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言 ... (4 more)
  you have, the gold does not: 计划-01 :ARG1 转型-01; 转型-01 :source 台; 台; 台 :mod None; None; None :mod None; None; 频道 :mod 地面; 广播-01 :ARG1 频道; 广播-01; 计划-01 :aspect performance; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :medium 语言 ... (1 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process; 无意-01 :aspect state; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG1 and; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :quote 表示-01; 听证会 :mod government-organization; but-91 :ARG2 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; 告吹-01 :reason thing; thing; thing :refer-number singular; thing :refer-person 3rd; 告吹-01 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01 :ARG1 company; 改革-01 :mod 再度; 改革-01 :aspect performance; 转移-01 :ARG2 移民; name :op1 "香港"; 讲-01 :aspect state; 转移-01 :ARG3 and; 移民 :mod country-region; 讲-01 :ARG0 and; 讲-01 :aspect state; and :op1 电视台; 电视台; 电视台 :place country-region ... (18 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革-01; 改革-01 :ARG0 company; 进行-01 :mod 再度; 进行-01 :aspect performance; 转移-01 :source 移民; 移民 :mod 香港; 香港; 转移-01 :goal and; 讲-01 :ARG0 移民; 讲-01 :ARG0 移民; 讲-01 ... (19 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 电视; 电视; 市场 :mod 移民; 移民 :mod city; 移民 :medium language; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 部分 :mod 小; 小; name :op1 "香港"; name :op2 "亚洲"; name :op3 "电视"; 调往-01 :ARG2 company ... (8 more)
  you have, the gold does not: 市场 :mod None; None; 市场 :possessor 移民; 移民 :mod None; None; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 顶替-01 :mod 则; 则; and :op2 掉-01; 掉-01; 掉-01 :ARG1 节目; 部分 :mod None ... (8 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 全国性; 电视 :mod 收费; 收费; 改为-01 :aspect process; 电视 :place 地区性; 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG2 电视; 电视 :mod None; None; 电视 :mod None; None; 电视 :mod None; None; 电视 :mod None
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 播放-01 :aspect habitual; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 开始-01 :temporal 秋季; 秋季 :mod 同年; 同年
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同; 旧址 :place road ... (11 more)
  you have, the gold does not: 迁至-01 :ARG0 台; 台; 台 :mod None; None; 总部 :possessor 台; 总部 :mod country-region; name :op2 "温哥华"; 旧址 :place street; street; street :name name; street :place city; 迁至-01 :goal market; market; market :name name ... (8 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 全国性; 全国性; 频道 :mod 另一条; 另一条; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 频道 :mod None; None; 频道 :mod None; None; 申请-01 :manner 名义; 名义 :topic company ... (5 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :mod 一直
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 启-01 :ARG0 台; 台; 台 :mod None; None; 播-01 :ARG0 台; 启-01 :mod 能; 能; 启-01 :temporal 一直
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; 申请-01 :mod 遂; 遂; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 创办-01 :ARG1 company; company; company :name name; 批-01 :ARG1 申请-01; 申请-01; 申请-01 :ARG0 company; 启-01 :ARG0 company; company; company :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 播-01 :ARG0 company ... (2 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 频道 :mod 主; 主; name :op1 "中国"; name :op2 "大陆"; 购自-01 :aspect performance; 播放-01 :frequency 每天; 每天
  you have, the gold does not: and :op1 播放-01; 频道 :mod None; None; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; and :op2 购自-01; 购自-01 :ARG0 频道; and; name :op1 "中国大陆" ... (1 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 岸 :example and; and :op1 东; 东; and :op2 西; 西; 覆盖-01 :medium 讯号; 讯号 :mod 单一 ... (9 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod None; None; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG0 台; 台; 台 :mod None; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 岸 :mod None; None ... (8 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 本地 ... (9 more)
  you have, the gold does not: and; and :op1 购入-01; 节目 :mod None; None; 购入-01 :source 海外; and :op2 有-03; 有-03; 有-03 :ARG0 company; 有-03 :ARG1 节目; 节目 :mod None; None; 节目 :mod None; 有-03 :purpose 满足-01; 满足-01 :ARG0 company ... (7 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; and :op2 identity-91; identity-91 ... (21 more)
  you have, the gold does not: show :possessor company; show :mod 自制; 自制; 播放-01 :temporal date-entity; date-entity :dayperiod 晚; 晚; and :op2 为-01; 为-01; 为-01 :ARG0 长度; 长度 :possessor 节目; 节目 :mod None; None; 为-01 :ARG1 temporal-quantity; temporal-quantity :quant None ... (21 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name; 担任-01 :manner 轮流
  you have, the gold does not: 制作-01 :place 直播室; market :part 直播室; market; market :name name; name :op2 "时代坊"; name :op3 "商场"; 制作-01 :aspect habitual; 担任-01 :mod 轮流
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company ... (83 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :mod None; None; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 技术 :mod None; None; and :op2 播出-01; 播出-01; 播出-01 :ARG1 节目 ... (60 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 介乎-01 :ARG1 range; range; range :op1 date-entity; range :op2 date-entity; and :op2 介乎-01; 介乎-01 :ARG1 range; range; range :op1 date-entity; range :op2 date-entity; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 时段 :possessor company; 介乎-01 :ARG1 and; and; and :op1 date-entity; and :op2 date-entity; and :op2 播放-01; 播放-01 :temporal 介乎-01; 介乎-01 :ARG1 and; and; and :op1 date-entity; and :op2 date-entity; 播放-01 :mod 则; 则
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播放-01(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (author :full-negative 设-01(s4)); (document-creation-time :overlap 追溯-02(s5)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)) ... (207 more)
  you have, the gold does not: (author :full-affirmative 设有-01(s1)); (author :full-affirmative 设于-00(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (author :full-negative 设有-01(s4)); (present-reference :overlap 追溯-02(s5)); (document-creation-time :before date-entity(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (author :full-affirmative 设于-00(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 取消-01(s8)); (创办-01(s6) :after 取消-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before date-entity(s9)); (取消-01(s8) :after 申请-01(s9)); (申请-01(s9) :after 批-01(s9)); (government-organization(s6) :same-entity government-organization(s9)); (company(s7) :same-entity company(s9)); (document-creation-time :before 处于-01(s10)); (批-01(s9) :after 认为-01(s10)); (author :full-affirmative 难以-01(s10)); (author :full-affirmative 支持-01(s10)); (author :full-affirmative 限制-02(s10)); (author :full-affirmative 让-02(s10)); (author :full-affirmative 维持-01(s10)); (台(s8) :same-entity 台(s10)); (当局(s9) :same-entity 当局(s10)) ... (74 more)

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
