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
- 因此 between two clauses, 由于 / 因为 … 所以, and A 致使 B, when the cause physically brings the result about → (have-cause-91 :ARG1 result :ARG2 cause). But when 导致 is the main verb of a simple clause (X 的 袭击 导致 数万 人 被 驱逐) → (导致-01 :ARG1 cause :ARG2 result :aspect performance), as in the t0017 gold. When an agent acts or decides because of something (当局 认为 X ， 因此 加入 条款; 有见于 X ， 公司 改革; a plan that falls through because a party changed its mind), use (have-reason-91 :ARG1 result :ARG2 motive) as the root. 由于 … 缘故 → :cause (缘故 …) on the main event.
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
- Timeless or habitual facts (五百年 一 遇; 一 河 之 隔; 位于 罗湖) → (present-reference :overlap e). Otherwise never use root, past-reference or future-reference. Never link an event to itself.
- Coreference:
  - Add a :coref triple for every pronoun, every 此 / 该 / 其 noun, and every repeated mention of a central entity: each named character in each sentence, the game (此 游戏), recurring places.
  - Chaining to the previous mention is fine. Use :subset-of for a member versus the group, e.g. 二人 or 他们 ⊂ a larger group.
  - Events corefer too (:same-event).
  - Both ends must be defined entity or event nodes: never a name node, never an and node, never a node to itself.
- EVERY node needs its own variable, leaves included: `:unit (s1u / 美元)`, `(s2a / and …)`, `:name (s3n / name :op1 "阿耀")`, `:mod (s5z / 这)`. A node written as `(美元)` or `(and` with no variable scores as nothing, and so does every triple attached to it. This still lost more points than anything else. The forms seen bare in practice were `(and`, `(or`, `(but-91`, `(consecutive`, `(have-reason-91`, `(exist-91`, `(multi-sentence`, `(subtract-91`, `(instead-of-91`, `(have-degree-91`, `(between`, `(date-entity`, `:unit (位)`, `:unit (科)`, `:unit (个)`, `:unit (月)`, `:quant (所有)`, `:quant (许多)`, `:mod (笔记本)`, `(后 :op1 …)`, `:dayperiod (上午)` and `:mod (逆冲)`. Before finishing, check that every `(` is followed by `s<number><letters> /`. Variables are always s + sentence number + letters: never `c4` or `x1`.
- Prices: 定价 3,499 美元 / 价格 为 3,499 美元 → (thing :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))) on the priced thing, not 定价-01 and not identity-91.
- Event venues: 在 活动 上 / 在 大会 上 → :place (活动) / :place (大会). Drop 上 here. Keep 上 / 中 / 下 with :op1 only for physical positions (海滩 上, 小屋 中).
- Modal and auxiliary words stay as :mod nodes on their event: 只能 → :mod (只能), 无法 → :mod (无法), 要 → :mod (要), 将 → :mod (将), 不得不 → :mod (不得不), 应当 → :mod (应当). Never drop them and never turn them into :polarity.
- More single tokens that stay whole: 此前 → :temporal (此前); 婚后 → :temporal (婚后); 次年 → :temporal (次年); 今日 → :temporal (今日); 人们 → (人们); 两年 后 → (后 :op1 (两年)). Whole-word verbs: 刻有-01, 头戴-01, 称为-01, 配有-01, 重考-01. 二度 → :frequency 2.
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
- PERIOD 有 N 位 X V … (本季 有 16 位 设计师 争取 冠军 头衔) → V is the root, with X as its agent and :temporal (本季). No have-91 or exist-91 here. A clause opening with 结果 → (consecutive :op1 first :op2 (second :mod (结果))). 鉴于 X (的 关系) → :reason X on the main event.
- Modality of reported, unverified claims (tabloid stories, rumours, X 引用 报导, 据传, 传, 称 that an odd thing happened): the reporting events (引用-01, 报导-01) are (author :full-affirmative e). Each event of the reported content gets (author :partial-affirmative e), plus (source :partial-affirmative e), where the source is the reporting newspaper or person node. A claim the text presents as false → full-negative.
- X 引用 报导 ， CONTENT → (引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 CONTENT)), or (consecutive :op1 (引用-01 :ARG0 X :ARG1 (implicit-argument)) :op2 (报导-01 :ARG0 X :ARG1 CONTENT)). Several sources → :ARG0 (and :op1 … :op2 …), with (等) as the last op when written. 据 X 报导 → (据-02 :ARG1 (报导-01 :ARG0 X)). Online news sites (新华网, 凤凰网, 环球网, 新浪网) → newspaper.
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
- News reports AND encyclopedia / Wikipedia-style articles (anything that is not a narrated fiction plot): give the main event of EVERY sentence its own (document-creation-time :before e), and chain only events inside the same sentence. NEVER write a triple that links two different sentences (s1x :after s2y, s5f :after s6st …): the t0013, t0015, t0016 and t0017 golds have none, and runs that wrote them lost every one. In t0017 the gold even linked embedded events straight to DCT: (document-creation-time :before e).
- In news reports, events under 要求 / 提醒 / 应 / 宜 / 可以 get (author :full-affirmative e), or :full-negative when the event carries :polarity -. Never partial- or neutral- for them (t0015 gold).
- 开始 / 继续 + verb: the started or continued event is the head and 开始 / 继续 hangs under it: 反对派 开始 联合 → (联合-01 :ARG0 (反对派) :ARG1-of (开始-01 :aspect performance)); 缅军 开始 面临 问题 → (面临-01 … :ARG1-of (开始-01)); 继续 进行 → (进行-01 :ARG1-of (继续-01)). Never make 开始-01 / 继续-01 the root with the verb as its ARG1. 政变 is always the event 政变-01, never a plain noun.
- Forms from t0016: 各区 is one token → (各区 :part (city 香港)), never (区 :mod 各). 送院 → one predicate 送院-00. 无需 / 不必 + V → (V :polarity -) with no 需要 node. A need with no needer (站点 需要 关闭) → (需要-01 :ARG1 (关闭-01 …) :aspect state). 降 暴雨 / 下 暴雨 → 降-01 / 下-05. 恰逢 X → :temporal (恰逢 :op1 X), never 恰逢-00.
- A verb + 着 / 著 that describes a scene (洪水 浸泡 著 电梯; 漂浮 着 杂物), and being trapped (被 困 于 站内), take :aspect state, not activity or performance.
- A list ending in 等 under a broad category word (孟加拉 、 印度 和 泰国 等 邻国; 谬杭 等 地区) → (邻国 :example (and :op1 … :op3 …)), with no 等 node, as in the t0017 gold. Keep include-91 with (等) for 等 人 / 等 语言 lists.

## Edits so far (most recent last)

- applied add: Runs gave performance to 认为 and 指; gold gave state
- applied modify: Docs t0009 and t0012 again lost nodes written bare
- applied add: One-line graphs in t0013/t0014 run 2 lost most nodes as bare
- applied add: Runs wrote -00 for ten verbs; gold wrote -01 for all
- applied modify: t0014/t0015 gold wrote :condition 情况 and :force, never a 下 node, for abstract 下
- applied add: t0014 gold used exist-91 twice; both runs wrote identity-91
- applied add: t0015 gold wrote 要求 :manner 强制 three times; runs wrote 强制-01
- applied add: Run 2 named the bureaus; gold kept them plain; 全台 and 保暖服 forms
- applied add: Runs chained sentences; gold anchored each main event to DCT
- applied add: Run 1 of t0015 used partial/neutral values; gold used full
- applied modify: t0014 gold used have-example-91 :ARG2 for 例如; both runs wrote implicit-argument
- applied modify: Runs again chained s1→s2→… in t0016 and t0017; gold never does
- applied add: t0017 gold used ARG1-of 开始/继续 three times; both runs made them the root and wrote 政变 as a noun
- applied modify: t0017 gold used have-concession-91 / :concession for a trailing 尽管; runs wrote but-91
- applied modify: t0017 gold kept 导致-01 as a verb; the runs followed the old ban
- applied modify: t0017 gold used military for 缅军 and other armed groups; runs wrote armed-organization or 军队+country
- applied add: Both t0016/t0017 runs split 各区 and 送院, kept 需要 for 无需, and wrote 降-03 and 恰逢-00
- applied add: t0016 gold gave state to these; runs gave activity or performance
- applied modify: Both t0016 runs converted 一亿五千万 to digits; gold kept it as written
- applied add: t0017 gold used :example twice; runs wrote include-91 with 等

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
(s1a / and
    :op1 (s1r / identity-91
        :ARG1 (s1c / 案
            :ARG1-of (s1y / 遇袭-01
                :ARG1 (s1v / 车队
                    :possessor (s1o / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))))
        :ARG2 (s1e / 空袭-01
            :ARG0 (s1m / armed-organization
                :name (s1mn / name :op1 "国防军")
                :possessor (s1k / country
                    :name (s1kn / name :op1 "以色列")))
            :ARG1 s1v
            :instrument (s1u / 无人机)
            :quant 3
            :unit (s1w / 次)
            :mod (s1l / 连续)
            :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1p / 晚))
            :aspect performance))
    :op2 (s1t / 提供-01
        :ARG0 s1v
        :ARG1 (s1f / 援助-01
            :ARG1 (s1g / 粮食
                :mod (s1h / 人道)))
        :temporal (s1q / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2c / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :possessor (s2v / 车队)
            :mod (s2h / 人道)
            :quant 7
            :unit (s2u / 名))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2x / 袭击-01
        :ARG1 s2v
        :mod (s2j / 这)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3y / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3h / 援助-01
                :ARG0 s3o
                :mod (s3j / 人道)
                :place (s3g / local-region
                    :name (s3gn / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3f / 后
            :op1 (s3ev / 发生-01
                :ARG1 (s3e / 事件)))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3o
        :ARG1 (s3q / 饶恕-01
            :polarity -
            :mod (s3bu / 不可)
            :ARG1 (s3b / 行为
                :mod (s3an / and
                    :op1 (s3w / 作为-02
                        :ARG0 (s3gr / 粮食)
                        :ARG1 (s3wp / 武器
                            :mod (s3zh / 战争)))
                    :op2 (s3ak / 袭击-01
                        :ARG1 (s3ag / 者
                            :ARG0-of (s3yy / 援助-01
                                :mod (s3yj / 人道))))))
            :aspect state)
        :aspect performance)
    :op3 (s3t1 / 表示-01
        :ARG0 (s3l / 领袖
            :mod (s3wg / 世界)
            :mod (s3gg / 各国))
        :ARG1 (s3sh / 震惊-01
            :ARG1 s3l
            :aspect state)
        :aspect performance)
    :op4 (s3c / 谴责-01
        :ARG0 s3l
        :ARG1 s3e
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / 以色列)
            :ARG1 (s4r / 责任)
            :mod (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 (s4y / 方
            :possessor (s4ic / country
                :name (s4in / name :op1 "以色列")))
        :ARG1 (s4id / identity-91
            :ARG1 (s4air / 空袭-01
                :mod (s4th / 这次))
            :ARG2 (s4bd / 意外
                :mod (s4bu / 不幸)
                :ARG1-of (s4cs / 导致-01
                    :ARG0 (s4mx / 认为-02
                        :ARG0 s4y
                        :mod (s4wu / 误)
                        :ARG1 (s4mix / 混入-01
                            :ARG1 (s4mb / 成员
                                :mod (s4wj / 武装)
                                :possessor (s4ha / organization
                                    :name (s4han / name :op1 "哈马斯")))
                            :place (s4ch / 中
                                :op1 (s4cv / 车队))))))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5d / 发动-01
        :ARG0 (s5h / organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5w / war
            :name (s5wn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5dt / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5r / 反击-01
        :ARG0 (s5y / 方
            :possessor (s5ic / country
                :name (s5in / name :op1 "以色列")))
        :ARG1 s5h
        :temporal (s5sj / 随即)
        :aspect performance)
    :op3 (s5g / 宣战-01
        :ARG0 s5y
        :ARG1 s5h
        :aspect performance)
    :op4 (s5x / 爆发-01
        :ARG1 (s5ww / war
            :name (s5wwn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 面临-01
    :ARG0 (s6g / local-region
        :name (s6gn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6h / 饥荒
        :mod (s6rn / 人为)
        :mod (s6da / 大))
    :cause (s6z / 封锁-01
        :ARG0 (s6i / country
            :name (s6in / name :op1 "以色列"))
        :ARG1 s6g
        :mod (s6dd / 等)
        :aspect performance)
    :temporal (s6t / 此后)
    :mod (s6n / 正)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7h / have-91
    :ARG1 (s7org / international-organization
        :name (s7on / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
        :ARG0-of (s7p / 提供-01
            :ARG1 (s7yy / 援助
                :mod (s7rj / 人道主义))
            :ARG2 (s7pp / 平民
                :place (s7g / local-region
                    :name (s7gn / name :op1 "加沙")))))
    :ARG2 (s7d / 身亡-01
        :ARG0 (s7w / 人员
            :ARG0-of (s7wk / 工作-01)
            :quant 173
            :unit (s7u / 名))
        :place (s7zh / 中
            :op1 (s7x / 行动))
        :mod (s7y / 已)
        :temporal (s7t / 至
            :op1 (s7dt / date-entity :year 2024 :month 4 :day 2))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8t / 通过-01
        :ARG0 (s8j / 法官
            :mod (s8yi / 一致)
            :part-of (s8ic / 法院
                :name (s8icn / name :op1 "联合国" :op2 "国际法院")))
        :ARG1 (s8r / 裁决
            :mod (s8lin / 临时))
        :temporal (s8q / temporal-quantity
            :quant 3
            :unit (s8d / 天)
            :mod (s8pr / 前
                :op1 (s8ev / 事发-01)))
        :aspect performance)
    :op2 (s8c / 参与-01
        :ARG0 s8j
        :ARG1 (s8sh / 审理-01
            :ARG1 (s8sue / 诉-01
                :ARG0 (s8sa / country :name (s8san / name :op1 "南非"))
                :ARG2 (s8is / 以色列)
                :ARG1 (s8cr / 犯下-01
                    :ARG0 s8is
                    :ARG1 (s8zz / 罪
                        :mod (s8zh / 种族)
                        :mod (s8mx / 灭绝)))))
        :aspect performance)
    :op3 (s8yq / 要求-02
        :ARG0 s8j
        :ARG1 s8is
        :ARG2 (s8bz / 保证-01
            :ARG0 s8is
            :ARG1 (s8and / and
                :op1 (s8jr / 进入-01
                    :ARG1 (s8wz / 物资
                        :mod (s8jz / 救援))
                    :goal s8g2
                    :mod (s8nl / 能够)
                    :manner (s8zz2 / 不受
                        :ARG1 (s8rw / 阻碍
                            :mod (s8ren / 任何))))
                :op2 (s8gs / 供应-01
                    :ARG1 (s8sw / 水电)
                    :ARG2 (s8gl / 生活
                        :mod (s8jb / 基本)
                        :mod (s8sd / 所需)
                        :mod (s8gg2 / 加沙 地带)))))
        :aspect state)
    :op4 (s8zk / 展开-01
        :ARG0 s8is
        :ARG1 (s8hr / 救援
            :mod (s8hm / 人道主义))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9j / 裁决
        :mod (s9lp / 临时))
    :ARG1 (s9b / but-91
        :ARG1 (s9id / identity-91
            :polarity -
            :ARG1 (s9g / local-region
                :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9c / 危机
                :ARG1-of (s9m / 面临-01
                    :ARG0 s9g
                    :ARG1 (s9f / 饥荒
                        :mod (s9da / 大))
                    :mod (s9z / 正)
                    :quote s9w)))
        :ARG2 (s9e / 发生-01
            :ARG1 (s9f2 / 饥荒
                :mod (s9da2 / 大))
            :aspect activity
            :quote s9w))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 据-02
    :ARG1 (s10r / 报告-01
        :ARG0 (s10o / 观察员
            :possessor (s10u / international-organization
                :name (s10un / name :op1 "联合国")))
        :ARG1 (s10c / and
            :op1 (s10d / 死亡-01
                :ARG1 (s10p / 人
                    :quant 31)
                :cause (s10n / or
                    :op1 (s10nj / 营养
                        :mod (s10x / 良
                            :polarity -))
                    :op2 (s10t / 脱水-01))
                :aspect performance
                :quote s10r)
            :op2 (s10k / identity-91
                :ARG1 (s10kk / 人
                    :quant 27
                    :part-of s10p)
                :ARG2 (s10ch / 儿童)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11i / identity-91
    :ARG1 (s11o / international-organization
        :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11g / 组织
        :mod (s11rd / 人道主义)
        :ARG1-of (s11c / 创办-01
            :ARG0 (s11p / individual-person
                :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                :ARG1-of (s11t / identity-91
                    :ARG2 (s11a / and
                        :op1 (s11k / 厨师
                            :mod (s11z / 著名))
                        :op2 (s11l / 老板
                            :possessor (s11rs / 餐馆))))))
        :ARG0-of (s11v / 致力于-01
            :ARG1 (s11q / 提供-01
                :ARG0 s11o
                :ARG1 (s11f / 援助
                    :mod (s11fd / 食品))
                :ARG2 (s11h / and
                    :op1 (s11hh / 灾民
                        :ARG1-of (s11e / 影响-01
                            :ARG0 (s11en / or
                                :op1 (s11dz / 灾害
                                    :mod (s11zr / 自然))
                                :op2 (s11wq / 冲突
                                    :mod (s11wz / 武装)))))
                    :op2 (s11hd / 难民
                        :ARG1-of s11e)
                    :place (s11di / 地
                        :mod (s11sw / 世界)))))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12j / 狙击手
            :possessor (s12m / armed-organization
                :name (s12mn / name :op1 "国防军")
                :possessor (s12mc / country
                    :name (s12mcn / name :op1 "以色列"))))
        :ARG2 (s12c / 汽车
            :possessor (s12o / international-organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / temporal-quantity
            :quant (s12two / 两)
            :unit (s12d / 天)
            :mod (s12p / 前
                :op1 (s12ev / 事发-01)))
        :mod (s12z / 曾)
        :aspect performance)
    :op2 (s12i / 投诉-01
        :ARG0 (s12oo / international-organization
            :name (s12oon / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s12ii / country
            :name (s12iin / name :op1 "以色列"))
        :mod (s12l / 立刻)
        :aspect performance)
    :op3 (s12r / 要求-02
        :ARG0 s12oo
        :ARG1 s12ii
        :ARG2 (s12b / 保障-01
            :ARG0 s12ii
            :ARG1 (s12an / 安全
                :possessor (s12w / 人员
                    :ARG0-of (s12wk / 工作-01)
                    :mod (s12hu / 人道))))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13q / 约
            :op1 100)
        :unit (s13u / 公吨)
        :purpose (s13r / 救援-01
            :mod (s13h / 人道)
            :mod (s13zy / 主义)))
    :source (s13b / 货船
        :place (s13p / 港口
            :mod (s13n / 北部)
            :place (s13ch / local-region
                :name (s13cn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13t / temporal-quantity
        :quant (s13y / 一)
        :unit (s13w / 小时)
        :mod (s13pr / 前
            :op1 (s13ev / 发生-01
                :ARG1 (s13x / 空袭-01))))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 前往-01
    :ARG0 (s14t / 货车
        :quant 1
        :unit (s14u / 辆)
        :ARG0-of (s14yn / 运送-01
            :ARG1 (s14wz / 物资
                :mod (s14jz / 救援)))
        :possessor (s14o / 组织
            :mod (s14g / 该)))
    :goal (s14wh / 仓库
        :place (s14dz / city
            :name (s14dzn / name :op1 "代尔拜莱赫"))
        :purpose (s14cc / 存放-01
            :ARG1 (s14lf / 粮食
                :mod (s14jr / 救援))))
    :manner (s14xy / 下
        :op1 (s14hs / 护送-01
            :ARG0 (s14cx / 车队
                :ARG1-of (s14zc / 组成-01
                    :ARG1 (s14cq / 汽车
                        :quant 3
                        :unit (s14cl / 辆))))
            :ARG1 s14t))
    :temporal (s14er / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / 命中-01
        :ARG0 (s15d / 无人机
            :possessor (s15m / 军队
                :possessor (s15k / country
                    :name (s15kn / name :op1 "以色列"))))
        :ARG1 (s15c / 汽车
            :ord (ordinal-entity :value 1 :unit (s15u / 辆)))
        :instrument (s15p / 导弹
            :mod (s15x / 小型)
            :mod (s15j / 精确)
            :mod (s15zz / 制导))
        :mod (s15z / 首先)
        :temporal (s15b / 后
            :op1 (s15y / and
                :op1 (s15f / 卸下-01
                    :ARG0 (s15g / 车队)
                    :ARG1 (s15i / 粮食))
                :op2 (s15q / 离开-01
                    :ARG1 (s15w / 仓库))))
        :aspect performance)
    :op2 (s15r / 移动-01
        :ARG1 (s15s / 人员
            :ARG1-of (s15e / 存活-01))
        :goal (s15t / 上
            :op1 (s15v / 车
                :ord (ordinal-entity :value 2 :unit (s15vu / 辆))))
        :aspect performance)
    :op3 (s15l / 逃跑-01
        :ARG0 s15s
        :aspect performance)
    :op4 (s15n / 呼救-01
        :ARG0 s15s
        :ARG2 (s15o / 上级)
        :instrument (s15ol / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 命中-01
        :ARG1 (s16c / 车
            :ord (ordinal-entity :value 2 :unit (s16cu / 辆)))
        :instrument (s16d / 导弹)
        :temporal (s16e / 后
            :op1 (s16f / 行驶-01
                :ARG1 s16c
                :duration (s16g / temporal-quantity
                    :quant (s16h / 数十)
                    :unit (s16i / 秒钟))))
        :mod (s16j / 也)
        :aspect performance)
    :op2 (s16k / have-mod-91
        :ARG1 (s16l / 位置
            :ARG1-of (s16m / 击毁-01
                :ARG1 (s16n / 汽车
                    :ord (ordinal-entity :value 1 :unit (s16nu / 辆)))))
        :ARG2 (s16o / distance-quantity
            :quant (s16p / 约
                :op1 900)
            :unit (s16q / 米))
        :mod (s16r / 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17b / and
        :op1 (s17c / 移动-01
            :ARG1 (s17d / 者
                :ARG0-of (s17e / 幸存-01))
            :goal (s17f / 上
                :op1 (s17g / 车
                    :ord (ordinal-entity :value 3 :unit (s17h / 辆))))
            :aspect performance)
        :op2 (s17i / 逃命-01
            :ARG0 s17d
            :mod (s17j / 继续)
            :aspect performance))
    :ARG2 (s17k / 遭到-01
        :ARG1 (s17l / 袭击-01
            :ARG0 (s17m / 无人机)
            :ord (ordinal-entity :value 3)
            :ARG1 (s17n / 车队
                :possessor (s17o / international-organization
                    :name (s17on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :temporal (s17p / 后
                :op1 (s17q / 驶离-01
                    :ARG1 (s17r / 车
                        :ord (ordinal-entity :value 2 :unit (s17ru / 辆)))
                    :distance (s17s / distance-quantity :quant 1.6 :unit (s17t / 公里)))))
        :result (s17u / 身亡-01
            :ARG0 (s17v / 工作者
                :possessor s17n
                :mod (s17w / 人道)
                :quant 7
                :unit (s17x / 名))
            :mod (s17y / 全员))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 长-01
        :ARG1 (s18c / 距离
            :mod (s18d / 整个)
            :ARG1-of (s18e / 逃离-01))
        :ARG2 (s18f / distance-quantity :quant 2.43 :unit (s18g / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18i / 车
            :mod (s18j / 每)
            :quant 1
            :unit (s18k / 辆))
        :manner (s18l / 精确)
        :place (s18m / 中
            :op1 (s18n / 过程))
        :mod (s18o / 几乎)
        :aspect performance)
    :op3 (s18p / 命中-01
        :ARG1 (s18q / 车
            :ord (ordinal-entity :value 2 :unit (s18r / 辆))
            :part-of s18i)
        :mod (s18s / 更)
        :manner (s18t / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / but-91
    :ARG1 (s19b / 称-02
        :ARG0 (s19c / 情报)
        :ARG1 (s19d / 发现-01
            :ARG0 (s19j / 军队
                :possessor (s19k / country
                    :name (s19kn / name :op1 "以色列")))
            :ARG1 (s19e / 人员
                :quant 1
                :unit (s19f / 名)
                :ARG1-of (s19g / 武装-01)
                :ARG0-of (s19h / 持有-01
                    :ARG1 (s19i / 枪械)))
            :temporal (s19t / 当时)
            :aspect performance
            :quote s19b))
    :ARG2 (s19l / and
        :op1 (s19m / 离开-01
            :ARG0 (s19n / 车队
                :possessor (s19o / international-organization
                    :name (s19on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 (s19p / 仓库)
            :manner (s19q / 按照
                :op1 (s19r / 批准-01
                    :ARG0 s19j
                    :ARG1 (s19s / 路线
                        :ARG1-of (s19u / 获得-01
                            :ARG1 s19j
                            :temporal (s19v / 事先))))))
        :op2 (s19w / 下达-01
            :ARG0 (s19x / 部门
                :ARG0-of (s19y / 负责-01
                    :ARG1 (s19z / 安全
                        :mod (s19z2 / 确保)
                        :topic (s19z3 / 路线
                            :mod (s19z4 / 行驶)
                            :possessor s19n))))
            :ARG1 (s19z5 / 命令
                :ARG1-of? s19zz
                :mod (s19z6 / 攻击))
            :ARG2 (s19z7 / 操作员
                :mod (s19z8 / 无人机))
            :mod (s19z9 / 还是)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20a / but-91
    :ARG1 (s20b / 指出-01
        :ARG0 (s20o / international-organization
            :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s20c / 印有-01
            :ARG0 (s20d / 汽车
                :possessor s20e)
            :ARG1 (s20f / 标志
                :possessor (s20g / 团体
                    :mod (s20h / 该)))
            :mod (s20i / 清楚)
            :mod (s20j / 即使)
            :aspect state))
    :ARG2 (s20k / 发动-01
        :ARG0 (s20l / 军队
            :possessor (s20m / country
                :name (s20mn / name :op1 "以色列")))
        :ARG1 (s20n / 袭击
            :ARG1 s20e)
        :place (s20p / 地带
            :mod (s20q / 去)
            :mod (s20r / 冲突)
            :ARG1-of (s20s / 控制-01
                :ARG0 (s20th / person
                    :refer-person 3rd
                    :refer-number plural)))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 报导-01
        :ARG0 (s21c / organization
            :name (s21cn / name :op1 "啤令猫"))
        :ARG1 (s21d / 具有-01
            :ARG0 (s21e / 空袭-01
                :mod (s21f / 这次))
            :ARG1 (s21g / 特征
                :ARG1-of (s21h / identity-91
                    :ARG2 (s21i / 精准
                        :mod (s21j / 空袭-01
                            :ARG1 (s21k / 以色列)))))
            :aspect state
            :quote s21b)
        :aspect performance)
    :op2 (s21l / 进行-01
        :ARG0 s21c
        :ARG1 (s21m / 分析-01
            :ARG1 (s21n / 影像))
        :aspect performance)
    :op3 (s21o / identity-91
        :ARG1 (s21p / 坐标
            :ord (ordinal-entity :value 1)
            :mod (s21q / 全球)
            :mod (s21r / 定位)
            :part-of (s21s / 空袭-01
                :ord (ordinal-entity :value 1)))
        :ARG2 (s21t / string-entity :value "北纬 31.4118 ° 东经 34.3231 °"))
    :op4 (s21u / identity-91
        :ARG1 (s21v / 坐标
            :ord (ordinal-entity :value 2))
        :ARG2 (s21w / string-entity :value "北纬 31.4168 ° 东经 34.3290 °"))
    :op5 (s21x / identity-91
        :ARG1 (s21y / 坐标
            :ord (ordinal-entity :value 3))
        :ARG2 (s21z / string-entity :value "北纬 31.4005 ° 东经 34.3115 °")))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-01
        :ARG1 (s22c / 位置
            :ARG1-of (s22d / 发生-01
                :ARG1 (s22e / 空袭-01
                    :ord (ordinal-entity :value 2))))
        :ARG2 (s22f / 位置
            :ARG1-of (s22g / 发生-01
                :ARG1 (s22h / 空袭-01
                    :ord (ordinal-entity :value 1))))
        :distance (s22i / distance-quantity :quant 800 :unit (s22j / 米))
        :aspect state)
    :op2 (s22k / 隔-01
        :ARG1 (s22l / 位置
            :ord (ordinal-entity :value 3))
        :ARG2 (s22m / 位置
            :ord (ordinal-entity :value 2))
        :distance (s22n / distance-quantity :quant 1.6 :unit (s22o / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 据-02
        :ARG1 (s23c / 指定-01
            :ARG0 (s23d / country
                :name (s23e / name :op1 "以色列"))
            :ARG1 (s23f / 道路
                :mod (s23g / 头)
                :quant (s23h / 两)
                :ARG1-of (s23i / 遇袭-01
                    :ARG1 (s23j / 地点)))
            :ARG2 (s23k / 道路
                :mod (s23l / 人道主义)
                :mod (s23m / 援助)
                :mod (s23n / 可用)
                :ARG1-of (s23o / 接近-01))
            :aspect state)
        :source (s23p / international-organization
            :name (s23q / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")))
    :op2 (s23r / 位于-01
        :ARG1 (s23s / 地点
            :ord (ordinal-entity :value 3)
            :ARG1-of (s23t / 遇袭-01))
        :place (s23u / 旁边
            :op1 (s23v / 公路
                :mod (s23w / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 移送-01
        :ARG0 (s24c / armed-organization
            :name (s24cn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24d / 工作者
            :quant 7
            :unit (s24e / 名)
            :possessor (s24f / international-organization
                :name (s24fn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1-of (s24g / 穿-01
                :ARG1 (s24h / 装备
                    :mod (s24i / 保护)))
            :mod (s24j / 人道))
        :goal (s24k / 医院
            :name (s24kn / name :op1 "舒哈达" :op2 "阿克萨")
            :place (s24l / city
                :name (s24ln / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24m / 抢救-01
            :ARG1 s24d)
        :aspect performance)
    :ARG2 (s24n / 身亡-01
        :ARG0 s24d
        :temporal (s24o / 最终)
        :mod (s24p / 全员)
        :mod (s24q / 不治)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 运-01
    :ARG1 (s25b / 遗体)
    :goal (s25c / 医院
        :place (s25d / 南部
            :part-of (s25e / local-region
                :name (s25en / name :op1 "加沙")))
        :aspect state)
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / but-91
    :ARG1 (s26b / 运回-01
        :ARG1 (s26c / 遗体
            :quant 6
            :unit (s26d / 名)
            :mod (s26e / 外籍)
            :possessor (s26f / 人员
                :ARG0-of (s26g / 工作-01)))
        :path (s26h / country
            :name (s26i / name :op1 "埃及"))
        :goal (s26j / 国家
            :mod (s26k / 原居)
        )
        :temporal (s26l / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26m / 葬-01
        :ARG1 (s26n / 雇员
            :mod (s26o / 巴勒斯坦))
        :place (s26p / local-region
            :name (s26q / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / identity-91
        :ARG1 (s27c / 人
            :quant 1
            :part-of (s27v / 遇难者))
        :ARG2 (s27d / 人
            :mod (s27e / 巴勒斯坦)
            :ARG1-of (s27f / 居-01
                :location (s27g / 南部)
                :place (s27h / city
                    :name (s27hn / name :op1 "拉法" :op2 "市"))))
        :aspect state)
    :op2 (s27i / 来自-01
        :ARG1 (s27j / 人
            :quant 1
            :part-of s27v)
        :source (s27k / country
            :name (s27kn / name :op1 "波兰")))
    :op3 (s27l / 来自-01
        :ARG1 (s27m / 人
            :quant 1
            :part-of s27v)
        :source (s27n / country
            :name (s27nn / name :op1 "澳大利亚")))
    :op4 (s27o / have-91
        :ARG1 (s27p / 人
            :quant 1
            :part-of s27v)
        :ARG2 (s27q / 国籍
            :mod (s27r / 双重)
            :mod (s27s / country
                :name (s27sn / name :op1 "美国"))
            :mod (s27t / country
                :name (s27tn / name :op1 "加拿大"))))
    :op5 (s27u / 来自-01
        :ARG1 (s27v2 / 人
            :quant 3
            :mod (s27w / 另外)
            :part-of s27v)
        :source (s27x / country
            :name (s27xn / name :op1 "英国")))
    :op6 (s27y / 服役-01
        :ARG0 (s27z / 工作者
            :mod (s27aa / 人道)
            :quant (s27ab / 两)
            :unit (s27ac / 名)
            :part-of s27v
            :ARG1-of (s27ad / 遇难-01)
            :mod (s27ae / country
                :name (s27af / name :op1 "英国")))
        :ARG2 (s27ag / armed-organization
            :name (s27ah / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27ai / 曾)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 要求-02
        :ARG0 (s28c / 家属
            :possessor (s28d / 工作者
                :mod (s28e / 人道)
                :mod (s28f / country
                    :name (s28fn / name :op1 "澳大利亚"))))
        :ARG1 (s28g / 工作者
            :mod (s28gh / 人道))
        :ARG2 (s28h / 涉及-01
            :ARG0 (s28i / 事件)
            :ARG1 (s28j / 罪行
                :mod (s28k / 战争)))
        :aspect performance)
    :op2 (s28l / 拒绝-01
        :ARG0 (s28m / 家属
            :possessor (s28n / 工作者
                :mod (s28o / 人道)
                :mod (s28p / 美加)))
        :ARG1 (s28q / 接受-01
            :ARG0 s28m
            :ARG1 (s28r / 道歉-01
                :ARG0 (s28s / country
                    :name (s28sn / name :op1 "以色列")))
            :mod (s28t / 则))
        :aspect performance)
    :op3 (s28u / 要求-02
        :ARG0 s28m
        :ARG2 (s28v / and
            :op1 (s28w / 展开-01
                :ARG0 s28m
                :ARG1 (s28x / 调查-01
                    :mod (s28y / 独立)))
            :op2 (s28z / 要求-02
                :ARG0 s28m
                :ARG1 (s28aa / country
                    :name (s28ab / name :op1 "美国"))
                :ARG2 (s28ac / 停止-01
                    :ARG0 s28aa
                    :ARG1 (s28ad / 提供-01
                        :ARG0 s28aa
                        :ARG1 (s28ae / 武器)
                        :ARG2 (s28af / country
                            :name (s28ag / name :op1 "以色列")))))))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29o / international-organization
            :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29c / 协调-01
            :ARG0 s29o
            :ARG1 (s29s / 供应-01
                :ARG0 s29o
                :ARG1 (s29f / 粮食
                    :quant 340
                    :unit (s29u / 公吨))
                :ARG2 (s29pz / 平民
                    :place (s29g / local-region
                        :name (s29gn / name :op1 "加沙")))))
        :mod (s29yb / 原本)
        :aspect state)
    :ARG2 (s29r / 折返-01
        :ARG1 (s29fl / 船队
            :ord (ordinal-entity :value 2 :unit (s29ud / 队))
            :ARG0-of (s29qq / 前往-01
                :goal s29g
                :purpose (s29yy / 运送-01
                    :ARG1 (s29gl / 粮食
                        :mod (s29ju / 救援)))))
        :goal (s29cy / country
            :name (s29cyn / name :op1 "塞浦路斯"))
        :temporal (s29dt / date-entity :month 4 :day 3)
        :temporal (s29af / 后
            :op1 (s29xc / 宣布-01
                :ARG0 s29o
                :ARG1 (s29zt / 暂停-01
                    :ARG0 s29o
                    :ARG1 (s29hu / 行动
                        :mod (s29hm / 人道主义)
                        :place (s29gq / local-region
                            :name (s29gy / name :op1 "加沙")))))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1e)
               (s1e :overlap s2d)
               (s2d :after s3y)
               (s3y :after s4k)
               (document-creation-time :before s5dt)
               (s5dt :contained s5d)
               (document-creation-time :overlap s6f)
               (document-creation-time :before s7d)
               (s8ev :before s8t)
               (s8ev :same-event s1e)
               (document-creation-time :overlap s9w)
               (document-creation-time :before s10r)
               (document-creation-time :overlap s11i)
               (document-creation-time :before s12k)
               (s12k :after s13a)
               (s13a :after s14a)
               (s14a :after s15h)
               (s15h :after s16b)
               (s16b :after s17k)
               (s17k :after s18h)
               (s18h :after s19b)
               (document-creation-time :overlap s20b)
               (s20b :after s21b)
               (s21b :after s22b)
               (s22b :after s23b)
               (s23b :after s24b)
               (s24b :after s25a)
               (s25a :after s26b)
               (s26b :after s27a)
               (s27a :after s28a)
               (s28a :after s29r)
               (s29r :overlap s29p))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s1y)
            (author :full-affirmative s1t)
            (author :full-affirmative s2d)
            (author :full-affirmative s2x)
            (author :full-affirmative s3y)
            (author :full-affirmative s3p)
            (author :full-affirmative s3z)
            (author :full-affirmative s3q)
            (author :full-affirmative s3t1)
            (author :full-affirmative s3c)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4air)
            (author :full-affirmative s4mx)
            (author :full-affirmative s5d)
            (author :full-affirmative s5r)
            (author :full-affirmative s5g)
            (author :full-affirmative s5x)
            (author :full-affirmative s6f)
            (author :full-affirmative s6z)
            (author :full-affirmative s7d)
            (author :full-affirmative s7h)
            (author :full-affirmative s8t)
            (author :full-affirmative s8c)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8ev)
            (author :full-affirmative s9w)
            (author :full-affirmative s9e)
            (author :full-affirmative s9m)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s11c)
            (author :full-affirmative s11q)
            (author :full-affirmative s12k)
            (author :full-affirmative s12i)
            (author :full-affirmative s12r)
            (author :full-affirmative s13a)
            (author :full-affirmative s13r)
            (author :full-affirmative s14a)
            (author :full-affirmative s14cc)
            (author :full-affirmative s14hs)
            (author :full-affirmative s15h)
            (author :full-affirmative s15r)
            (author :full-affirmative s15l)
            (author :full-affirmative s15n)
            (author :full-affirmative s16b)
            (author :full-affirmative s16f)
            (author :full-affirmative s17c)
            (author :full-affirmative s17i)
            (author :full-affirmative s17k)
            (author :full-affirmative s17l)
            (author :full-affirmative s18h)
            (author :full-affirmative s18p)
            (author :full-affirmative s19b)
            (author :full-affirmative s19d)
            (author :full-affirmative s19m)
            (author :full-affirmative s19w)
            (author :full-affirmative s20b)
            (author :full-affirmative s20k)
            (author :full-affirmative s21b)
            (author :full-affirmative s21l)
            (author :full-affirmative s22b)
            (author :full-affirmative s22k)
            (author :full-affirmative s23b)
            (author :full-affirmative s24b)
            (author :full-affirmative s24n)
            (author :full-affirmative s25a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26m)
            (author :full-affirmative s27y)
            (author :full-affirmative s28b)
            (author :full-affirmative s28u)
            (author :full-affirmative s29p)
            (author :full-affirmative s29r)
            (author :full-negative s29yb)
            (author :partial-affirmative s21g))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s20o)
            (s20o :same-entity s24f)
            (s24f :same-entity s29o)
            (s1v :same-entity s2v)
            (s2v :same-entity s14cx)
            (s14cx :same-entity s17n)
            (s17n :same-entity s19n)
            (s1e :same-event s3e)
            (s3e :same-event s8ev)
            (s1g :same-entity s3g)
            (s3g :same-entity s7g)
            (s7g :same-entity s29g)
            (s4y :same-entity s19j)
            (s19j :same-entity s20l)
            (s19pl :same-entity s19j)
            (s20th :same-entity s20l)
            (s27v :same-entity s24d)
            (s28m :same-entity s28c)
            (s28s :same-entity s4ic)
            (s29s :same-event s29yy))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1r / and
    :op1 (s1i / identity-91
        :ARG1 (s1a / 案
            :ARG1-of (s1y / 遇袭-01
                :ARG1 (s1c / 车队
                    :possessor (s1o / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))))
        :ARG2 (s1k / 空袭-01
            :ARG0 (s1d / armed-organization
                :name (s1dn / name :op1 "国防军")
                :possessor (s1is / country :name (s1isn / name :op1 "以色列")))
            :instrument (s1u / 无人机)
            :frequency 3
            :mod (s1cx / 连续)
            :aspect performance)
        :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1w / 晚)))
    :op2 (s1p / 提供-01
        :ARG0 s1c
        :ARG1 (s1g / 粮食 :mod (s1rj / 人道))
        :place (s1l / city
            :name (s1ln / name :op1 "代尔拜莱赫")
            :part-of (s1m / local-region
                :name (s1mn / name :op1 "加沙" :op2 "地带")
                :mod (s1zh / 中部)))
        :temporal (s1t / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2d / 身亡-01
    :ARG0 (s2w / 工作者
        :quant 7
        :unit (s2u / 名)
        :mod (s2r / 人道)
        :possessor (s2c / 车队))
    :mod (s2q / 全员)
    :cause (s2x / 袭击-01
        :mod (s2t / 这))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3h / 行动
                :mod (s3ha / 人道)
                :mod (s3hb / 援助))
            :place (s3l / local-region
                :name (s3ln / name :op1 "加沙" :op2 "地带"))
            :temporal (s3f / 后
                :op1 (s3e / 发生-01
                    :ARG0 (s3ev / 事件)))
            :aspect performance)
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3o
        :ARG1 (s3q / identity-91
            :ARG1 (s3bh / 行为
                :ARG1-of (s3ac / and
                    :op1 (s3w / 作为-02
                        :ARG0 (s3g / 粮食)
                        :ARG1 (s3wu / 武器 :mod (s3wz / 战争)))
                    :op2 (s3k / 袭击-01
                        :ARG1 (s3ha2 / 援助者 :mod (s3hb2 / 人道)))))
            :ARG2 (s3bu / 饶恕-01 :polarity - :mod (s3bk / 不可)))
        :aspect performance)
    :op3 (s3z / 表示-01
        :ARG0 (s3pl / 领袖 :mod (s3wj / 世界) :mod (s3gj / 各国))
        :ARG1 (s3ua / and
            :op1 (s3js / 震惊-01 :ARG1 s3pl :aspect state :quote s3z)
            :op2 (s3tz / 谴责-01
                :ARG0 s3pl
                :ARG1 (s3kx / 空袭-01 :mod (s3xq / 这) :aspect performance)
                :quote s3z))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country :name (s4in / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :mod (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 (s4f / 方 :possessor s4i)
        :ARG1 (s4e / identity-91
            :ARG1 (s4ai / 空袭-01 :mod (s4th / 这次))
            :ARG2 (s4x / 意外 :mod (s4bu / 不幸))
            :cause (s4cz / 认为-02
                :ARG1 (s4ml / 混入-01
                    :ARG1 (s4mb / 成员
                        :mod (s4hm / 武装)
                        :ARG1-of (s4hk / identity-91
                            :ARG2 (s4hm2 / 哈马斯)))
                    :place (s4cl / 车队))
                :ARG2 (s4mk / 误 :polarity +)
                :aspect state))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发动-01
        :ARG0 (s5h / 哈马斯 :name? )
        :ARG1 (s5f / war :name (s5fn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5dt / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5c / 反击-01
        :ARG0 (s5is / country :name (s5isn / name :op1 "以色列"))
        :ARG1 s5h
        :temporal (s5sj / 随即)
        :aspect performance)
    :op3 (s5d / 宣战-01
        :ARG0 s5is
        :ARG1 s5h
        :aspect performance)
    :op4 (s5e / 爆发-01
        :ARG1 (s5w / war :name (s5wn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 面临-01
    :ARG0 (s6g / local-region :name (s6gn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6h / 饥荒 :mod (s6hm / 人为) :mod (s6hd / 大))
    :temporal (s6t / 此后)
    :cause (s6c / 封锁-01
        :ARG0 (s6is / country :name (s6isn / name :op1 "以色列"))
        :ARG1 s6g
        :mod (s6dl / 等))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7p / 人员
        :ARG0-of (s7w / 工作-01)
        :quant 173
        :unit (s7u / 名)
        :part-of (s7o / international-organization
            :name (s7on / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")))
    :temporal (s7z / 截至
        :op1 (s7t / date-entity :year 2024 :month 4 :day 2))
    :mod (s7m / 已)
    :place (s7ac / 行动)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 通过-01
    :ARG0 (s8j / 法官
        :mod (s8jt / 联合国)
        :part-of (s8ct / international-organization
            :name (s8cn / name :op1 "联合国" :op2 "国际法院")))
    :ARG1 (s8r / 裁决 :mod (s8lt / 临时))
    :temporal (s8f / 前
        :op1 (s8e / temporal-quantity :quant 3 :unit (s8dz / 天) :mod (s8zz / 前 :op1 (s8ev / 事发-01))))
    :mod (s8yi / 一致)
    :aspect performance
    :op2 (s8q / 要求-02
        :ARG0 s8j
        :ARG1 (s8is / country :name (s8isn / name :op1 "以色列"))
        :ARG2 (s8g / 保证-01
            :ARG0 s8is
            :ARG1 (s8and / and
                :op1 (s8e2 / 进入-01 :ARG1 (s8sw / 物资 :mod (s8jy / 救援)) :manner (s8zs / 不受 :op1 (s8zr / 阻碍)) :place s8gaza)
                :op2 (s8e3 / 供应-01 :ARG1 (s8sd / 水电) :ARG2 s8gaza)
            :mod (s8bu / 必须)
        :mod (s8nd / 能够))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9t / 裁决 :mod (s9tl / 临时))
    :ARG1 (s9b / but-91
        :ARG1 (s9i / identity-91
            :ARG1 (s9l / local-region :name (s9ln / name :op1 "加沙" :op2 "地带"))
            :ARG2 (s9c / 危机
                :ARG1-of (s9f / 面临-01
                    :ARG0 s9l
                    :ARG1 (s9dh / 饥荒 :mod (s9dh2 / 大)))
                :quote s9w)
            :polarity -
            :quote s9w)
        :ARG2 (s9fa / 发生-01
            :ARG1 (s9dh3 / 饥荒 :mod (s9dh4 / 大))
            :aspect activity
            :quote s9w))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 据-02
    :ARG1 (s10b / 报告-01
        :ARG0 (s10o / 观察员
            :possessor (s10u / international-organization
                :name (s10un / name :op1 "联合国")))
        :ARG1 (s10a / and
            :op1 (s10d / 死亡-01
                :ARG1 (s10p / 人 :quant 31)
                :cause (s10x / or
                    :op1 (s10n / 营养 :mod (s10nb / 不良))
                    :op2 (s10dh / 脱水))
                :mod (s10jj / 已经)
                :aspect performance
                :quote s10b)
            :op2 (s10i / identity-91
                :ARG1 (s10r / 人 :quant 27 :mod (s10ql / 其中))
                :ARG2 (s10k / 儿童)
                :quote s10b)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11z / 致力于-01
    :ARG0 (s11o / international-organization
        :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房")
        :ARG1-of (s11i / identity-91
            :ARG2 (s11g / 组织 :mod (s11h / 人道主义)
                :ARG1-of (s11c / 创办-01
                    :ARG0 (s11p / individual-person
                        :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                        :ARG1-of (s11id / identity-91
                            :ARG2 (s11ch / and
                                :op1 (s11cf / 厨师 :mod (s11zf / 著名))
                                :op2 (s11lb / 老板 :mod (s11ct / 餐馆)))))))))
    :ARG1 (s11x / 提供-01
        :ARG0 s11o
        :ARG1 (s11fd / 援助 :mod (s11fd2 / 食品))
        :ARG2 (s11gh / 灾民 :mod (s11g2 / 受到)
            :ARG1-of (s11yi / 影响-01
                :ARG0 (s11or / or
                    :op1 (s11dz / 灾害 :mod (s11zr / 自然))
                    :op2 (s11wc / 冲突 :mod (s11wm / 武装)))))
        :aspect activity)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12o / 开火-01
    :ARG0 (s12d / armed-organization
        :name (s12dn / name :op1 "国防军")
        :possessor (s12is / country :name (s12isn / name :op1 "以色列")))
    :ARG1 (s12c / 汽车 :possessor s11o2)
    :temporal (s12t / temporal-quantity :quant (两) :unit (天) :mod (s12f / 前 :op1 (s12ev / 事发-01)))
    :mod (s12z / 曾)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13u / 卸下-01
    :ARG0 (s13o / international-organization :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13q2 / 约 :op1 100)
        :unit (s13un / 公吨)
        :purpose (s13r / 救援-01 :mod (s13jw / 人道主义)))
    :source (s13sh / 货船
        :place (s13pt / 港口
            :mod (s13nb / 北部)
            :part-of (s13lo / local-region :name (s13ln / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13tq / temporal-quantity :quant (一) :unit (小时)
        :mod (s13f / 前 :op1 (s13k / 发生-01 :ARG0 (s13x / 空袭-01))))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14f / 前往-01
    :ARG0 (s14t / 货车 :quant 1 :unit (辆)
        :mod (s14tt / 运送-01 :ARG1 (s14sw / 物资 :mod (s14jy / 救援))))
    :ARG1 (s14w / 仓库
        :place (s14c / city :name (s14cn / name :op1 "代尔拜莱赫"))
        :purpose (s14st / 存放-01
            :ARG1 (s14gr / 粮食 :mod (s14jy2 / 救援))))
    :manner (s14g / 护送-01
        :ARG0 (s14cx / 车队 :quant 3 :unit (辆))
        :ARG1 s14t)
    :temporal (s14e / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15c / 命中-01
        :ARG1 (s15cr / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))
        :ARG0 (s15m / 军队 :possessor (s15is / country :name (s15isn / name :op1 "以色列")))
        :instrument (s15dy / 导弹 :mod (s15xx / 小型) :mod (s15jz / 精确) :ARG1-of (s15zd / 制导-01))
        :temporal (s15hh / 后 :op1 (s15lk / 离开-01
            :ARG0 (s15cc / 车队)
            :ARG1 (s15cw / 仓库))))
    :op2 (s15y / 移动-01
        :ARG1 (s15rs / 人员 :ARG1-of (s15cx2 / 存活-01))
        :goal (s15tw / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :aspect performance)
    :op3 (s15rn / 逃跑-01 :ARG0 s15rs :aspect performance)
    :op4 (s15hj / 呼救-01
        :ARG0 s15rs
        :ARG1 (s15sh / 上级)
        :instrument (s15wx / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16c / 命中-01
        :ARG1 (s16cc / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :ARG0 (s16dy / 导弹)
        :temporal (s16h / 后 :op1 (s16x / 行驶-01
            :ARG1 s16cc
            :duration (s16sc / temporal-quantity :quant (数十) :unit (秒钟))))
        :mod (s16al / 也)
        :aspect performance)
    :op2 (s16id / identity-91
        :ARG1 (s16p / 位置
            :ARG1-of (s16jb / 击毁-01
                :ARG1 (s16jc / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))))
        :ARG2 (s16dq / distance-quantity :quant (约 :op1 900) :unit (米))
        :mod (s16jj / 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17a / and
        :op1 (s17mv / 移动-01
            :ARG0 (s17sy / 幸存者)
            :ARG1 (s17cr / 汽车 :ord (ordinal-entity :value 3 :unit (辆)))
            :purpose (s17lm / 逃跑-01 :ARG0 s17sy)
            :aspect performance)
        :op2 (s17ds / 遭到-01
            :ARG0 s17sy
            :ARG1 (s17yj / 袭击-01
                :ARG0 (s17wr / 无人机)
                :frequency (s17cb / 次 :ord (ordinal-entity :value 3))
                :temporal (s17hb / 后 :op1 (s17ld / 驶离-01
                    :ARG1 (s17ca / 车 :ord (ordinal-entity :value 2 :unit (辆)))
                    :distance (distance-quantity :quant 1.6 :unit (公里))))
                :aspect performance)
            :aspect performance))
    :ARG2 (s17d / 身亡-01
        :ARG0 (s17w / 工作者 :quant 7 :unit (名) :mod (s17r / 人道)
            :possessor (s17c / 车队)
            :mod (s17q / 全员))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18l / 长-01
    :ARG1 (s18d / 距离
        :mod (s18w / 整个)
        :ARG1-of (s18e / 逃离-01
            :ARG1 (s18g / 追杀 :ARG0-of? )))
    :extent (distance-quantity :quant 2.43 :unit (公里))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19c / 称-02
        :ARG0 (s19m / 军队 :possessor (s19is / country :name (s19isn / name :op1 "以色列")))
        :ARG1 (s19d / 发现-01
            :ARG0 s19m
            :ARG1 (s19e / 人员 :quant 1 :unit (名)
                :ARG1-of (s19hk / 持有-01 :ARG1 (s19gn / 枪械))
                :location (s19lc / 货车 :mod (s19gb / 该)))
            :aspect performance)
        :aspect state)
    :ARG2 (s19f / 下达-01
        :ARG0 (s19gu / 部门 :ARG0-of? )
        :ARG1 (s19ga / 攻击-01 :ARG1 s19cw :aspect performance)
        :ARG2 (s19op / 操作员 :mod (s19dr / 无人机))
        :mod (s19hu / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20b / 指出-01
    :ARG0 (s20o / international-organization :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20c / but-91
        :ARG1 (s20x / 印有-01
            :ARG0 (s20cd / 车顶 :part-of (s20cz / 汽车 :possessor s20q))
            :ARG1 (s20bz / 标志 :possessor (s20g / 团体 :mod (s20gx / 该)))
            :mod (s20qq / 清楚)
            :aspect state)
        :ARG2 (s20y / 袭击-01
            :ARG0 (s20mm / 军队 :possessor (s20is / country :name (s20isn / name :op1 "以色列")))
            :ARG1 (s20cc / 车队)
            :place (s20zn / zone
                :name (s20zz / name :op1 "去" :op2 "冲突" :op3 "地带")
                :ARG1-of (s20kz / 控制-01 :ARG0 s20mm))
            :mod (s20jj / 还是)
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21r / and
    :op1 (s21p / 分析-01
        :ARG0 (s21g / organization :name (s21gn / name :op1 "啤令猫") :mod (s21tg / 调查 :ARG0-of? ))
        :ARG1 (s21im / 影像)
        :aspect performance)
    :op2 (s21x / 报导-01
        :ARG0 s21g
        :ARG1 (s21cc / have-mod-91
            :ARG1 (s21ky / 空袭-01 :mod (s21th / 这次))
            :ARG2 (s21f / 特征 :mod (s21pz / 精准) :possessor (s21is / country :name (s21isn / name :op1 "以色列"))))
        :aspect performance)
    :op3 (s21co / identity-91
        :ARG1 (s21ct / 坐标 :ord (ordinal-entity :value 1))
        :ARG2 (s21c1 / and
            :op1 (angle-quantity :quant 31.4118 :unit (度) :mod (s21n1 / 北纬))
            :op2 (angle-quantity :quant 34.3231 :unit (度) :mod (s21e1 / 东经))))
    :op4 (s21co2 / identity-91
        :ARG1 (s21ct2 / 坐标 :ord (ordinal-entity :value 2))
        :ARG2 (s21c2 / and
            :op1 (angle-quantity :quant 31.4168 :unit (度) :mod (s21n2 / 北纬))
            :op2 (angle-quantity :quant 34.3290 :unit (度) :mod (s21e2 / 东经))))
    :op5 (s21co3 / identity-91
        :ARG1 (s21ct3 / 坐标 :ord (ordinal-entity :value 3))
        :ARG2 (s21c3 / and
            :op1 (angle-quantity :quant 31.4005 :unit (度) :mod (s21n3 / 北纬))
            :op2 (angle-quantity :quant 34.3115 :unit (度) :mod (s21e3 / 东经)))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-01
        :ARG1 (s22p / 位置
            :ARG1-of (s22e / 发生-01
                :ARG0 (s22ev / 空袭-01 :ord (ordinal-entity :value 2))))
        :ARG2 (s22q / 位置
            :ARG1-of (s22f / 发生-01
                :ARG0 (s22ew / 空袭-01 :ord (ordinal-entity :value 1))))
        :extent (s22d / distance-quantity :quant 800 :unit (米))
        :aspect state)
    :op2 (s22g / 相隔-01
        :ARG1 (s22h / 位置 :ord (ordinal-entity :value 3))
        :ARG2 (s22i / 位置 :ord (ordinal-entity :value 2))
        :extent (s22j / distance-quantity :quant 1.6 :unit (公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23r / 据-02
    :ARG1 (s23i / 指定-01
        :ARG0 (s23ms / 署 :possessor? )
        :ARG1 (s23dr / 道路 :quant (两) :mod (头))
        :ARG2 (s23as / road :name (s23an / name :op1 "人道主义" :op2 "援助" :op3 "可用" :op4 "道路"))
        :aspect performance)
    :op2 (s23jx / have-place-91
        :ARG1 (s23dd / 地点 :ord (ordinal-entity :value 3) :ARG1-of (s23fv / 遇袭-01))
        :ARG2 (s23pb / 旁边 :op1 (s23gg / 公路 :mod (s23tt / 这条)))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24rc / international-organization :name (s24rn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者 :quant 7 :unit (名)
            :possessor (s24wo / international-organization :name (s24wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :mod (s24pr / 穿-01 :ARG1 (s24eq / 装备 :mod (s24bh / 保护)))
            :mod (s24rh / 人道))
        :goal (s24h / 医院 :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨")
            :place (s24c / city :name (s24cn / name :op1 "代尔拜莱赫")))
        :purpose (s24jz / 抢救-01 :ARG1 s24w)
        :aspect performance)
    :ARG2 (s24d / 身亡-01
        :ARG0 s24w
        :mod (s24tz / 全员)
        :manner (s24zf / 治-01 :polarity -)
        :temporal (s24zz / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-01
    :ARG1 (s25yi / 遗体)
    :goal (s25h / 医院
        :place (s25n / local-region
            :name (s25nn / name :op1 "加沙")
            :mod (s25nb / 南部)))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26r / and
    :temporal (s26dt / date-entity :month 4 :day 3)
    :op1 (s26u / 运回-01
        :ARG1 (s26p / 人员 :quant 6 :unit (名) :mod (s26w / 外籍) :ARG0-of (s26g / 工作-01) :ARG1-of (s26y / 遗体-01))
        :path (s26e / country :name (s26en / name :op1 "埃及"))
        :goal (s26o / 国 :mod (s26yj / 原居))
        :aspect performance)
    :op2 (s26v / 葬-01
        :ARG1 (s26pl / 雇员 :mod (s26qk / 巴勒斯坦))
        :place (s26lc / local-region :name (s26lo / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27r / and
    :op1 (identity-91
        :ARG1 (s27a / 人 :quant 1 :part-of (s27w / 遇难者))
        :ARG2 (s27b / 人 :mod (s27pa / country :name (s27pan / name :op1 "巴勒斯坦"))
            :place (s27c / city :name (s27cn / name :op1 "拉法")
                :part-of (s27s / local-region :name (s27sn / name :op1 "加沙" :op2 "南部"))))
        :aspect state)
    :op2 (s27d / 人 :quant 1 :source (s27e / country :name (s27en / name :op1 "波兰")))
    :op3 (s27f / 人 :quant 1 :source (s27g / country :name (s27gn / name :op1 "澳大利亚")))
    :op4 (have-91
        :ARG1 (s27h / 人 :quant 1)
        :ARG2 (s27hn / 国籍 :mod (s27hd / 双重)
            :mod (s27hx / and :op1 (s27ha / country :name (s27han / name :op1 "美国")) :op2 (s27hb / country :name (s27hbn / name :op1 "加拿大")))))
    :op5 (s27i / 人 :quant 3 :mod (s27j / 另外) :source (s27k / country :name (s27kn / name :op1 "英国")))
    :op6 (s27sv / 服役-01
        :ARG0 (s27l / 人 :quant 2 :mod (s27lm / 英国) :ARG0-of (s27lk / 工作-01) :ARG1-of (s27lz / 遇难-01))
        :location (s27lr / armed-organization
            :name (s27ln / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27lx / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28r / and
    :op1 (s28q / 要求-02
        :ARG0 (s28f / 家属 :possessor (s28p / 工作者 :mod (s28pp / 人道) :mod (s28ai / country :name (s28an / name :op1 "澳大利亚"))))
        :ARG1 (s28d / 调查-01
            :ARG1 (s28e / 事件)
            :ARG2 (s28z / 涉及-01 :ARG0 s28e :ARG1 (s28w / 罪行 :mod (s28wz / 战争)) :aspect performance))
        :aspect performance)
    :op2 (s28g / 拒绝-01
        :ARG0 (s28h / 家属 :possessor (s28hh / 工作者 :mod (s28hm / 人道) :mod (s28ac / and :op1 (s28am / country :name (s28amn / name :op1 "美国")) :op2 (s28ad / country :name (s28adn / name :op1 "加拿大")))))
        :ARG1 (s28j / 接受-01
            :ARG0 s28h
            :ARG1 (s28k / 道歉-01 :ARG0 (s28is / country :name (s28isn / name :op1 "以色列"))))
        :mod (s28rd / 则)
        :aspect performance)
    :op3 (s28n / 要求-02
        :ARG0 s28h
        :ARG1 (s28o / 调查-01 :mod (s28ob / 独立) :aspect performance)
        :ARG2 (s28x / 停止-01
            :ARG0 (s28ua / country :name (s28uan / name :op1 "美国"))
            :ARG1 (s28uw / 提供-01
                :ARG0 s28ua
                :ARG1 (s28wp / 武器)
                :ARG2 s28is
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29p / but-91
    :ARG1 (s29pl / 计划-01
        :ARG0 (s29o / international-organization :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29s / 供应-01
            :ARG0 s29o
            :ARG1 (s29g / 粮食 :quant 340 :unit (公吨))
            :ARG2 (s29pc / 平民 :mod (s29gz / 加沙))
            :mod (s29yb / 协调)
            :aspect performance)
        :mod (s29yu / 原本)
        :aspect performance)
    :ARG2 (s29ap / and
        :op1 (s29fz / 折返-01
            :ARG0 (s29bb / 船队 :mod (s29dq / 第二) :ARG0-of (s29fx / 运送-01 :ARG1 (s29tf / 粮食 :mod (s29rj / 救援))))
            :goal (s29sp / country :name (s29spn / name :op1 "塞浦路斯"))
            :temporal (s29tt / date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (s29id / identity-91
            :ARG1 (s29bt / 粮食 :quant 240 :unit (公吨) :ARG1-of (s29xz / 运载-01 :ARG0 (s29jx / 船队 :mod (s29ld / 该))))
            :ARG2 (s29ec / 批 :ord (ordinal-entity :value 2) :mod (s29xf / 援助))
            :aspect state)
        :op3 (s29ie / identity-91
            :ARG1 (s29cy / 批次 :ord (ordinal-entity :value 1) :quant 100 :unit (公吨))
            :ARG2 (s29fg / 批 :mod (s29hw / 那) :mod (s29yx / 一) :ARG1-of (s29xv / 卸下-01 :ARG0? :mod (s29ur / 前)))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :contained s1k)
               (s5dt :overlap s5b)
               (document-creation-time :before s7t)
               (s7t :overlap s7d)
               (document-creation-time :before s26dt)
               (s26dt :contained s26u)
               (s1k :after s2d)
               (s2d :after s3b)
               (s3b :after s4k)
               (s4k :after s5b)
               (s5b :after s6f)
               (s6f :after s7d)
               (s7d :after s8t)
               (s8t :after s9w)
               (s9w :after s10z)
               (s10z :after s11z)
               (s11z :after s12o)
               (s12o :after s13u)
               (s13u :after s14f)
               (s14f :after s15c)
               (s15c :after s16c)
               (s16c :after s17d)
               (s17d :after s18l)
               (s18l :after s19c)
               (s19c :after s20b)
               (s20b :after s21x)
               (s21x :after s22b)
               (s22b :after s23i)
               (s23i :after s24m)
               (s24m :after s25y)
               (s25y :after s26u)
               (s26u :after s27sv)
               (s27sv :after s28q)
               (s28q :after s29p))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s2d)
            (author :full-affirmative s3b)
            (author :full-affirmative s3p)
            (author :full-affirmative s3z)
            (author :full-affirmative s4k)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-affirmative s5d)
            (author :full-affirmative s5e)
            (author :full-affirmative s6f)
            (author :full-affirmative s6c)
            (author :full-affirmative s7d)
            (author :full-affirmative s8t)
            (author :full-affirmative s8q)
            (author :full-affirmative s8g)
            (author :full-affirmative s9w)
            (author :full-affirmative s9i)
            (author :neutral-affirmative s9i)
            (author :full-negative s9i)
            (author :full-affirmative s10z)
            (author :full-affirmative s10b)
            (author :full-affirmative s11z)
            (author :full-affirmative s11x)
            (author :full-affirmative s12o)
            (author :full-affirmative s13u)
            (author :full-affirmative s14f)
            (author :full-affirmative s15c)
            (author :full-affirmative s16c)
            (author :full-affirmative s17d)
            (author :full-affirmative s18l)
            (author :full-affirmative s19c)
            (author :full-affirmative s20b)
            (author :full-affirmative s21x)
            (author :full-affirmative s22b)
            (author :full-affirmative s23i)
            (author :full-affirmative s24m)
            (author :full-negative s24d)
            (author :full-affirmative s25y)
            (author :full-affirmative s26u)
            (author :full-affirmative s27sv)
            (author :full-affirmative s28q)
            (author :full-affirmative s29p)
            (author :full-affirmative s29s))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s20o)
            (s20o :same-entity s29o)
            (s1c :same-entity s2c)
            (s1is :same-entity s4i)
            (s1k :same-event s2x)
            (s2x :same-event s3kx)
            (s2w :same-entity s17w)
            (s6g :same-entity s9l)
            (s12o :same-event s15c)
            (s1s :same-entity s5is))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :place local-region; local-region; local-region :name name; name :op1 "加沙"; 遇袭-00 :aspect performance; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01 ... (42 more)
  you have, the gold does not: and; and :op1 identity-91; 遇袭-01 :ARG1 案; 遇袭-01; 遇袭-01 :ARG1 车队; 车队 :possessor international-organization; identity-91 :ARG2 空袭-01; armed-organization :possessor country; 空袭-01 :quant 3; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4 ... (7 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :possessor 车队; 工作者 :unit 名; 名; 身亡-01 :mod 全员; 全员; 袭击-01 :ARG1 车队; 袭击-01 :mod 这; 这
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :aspect state; 袭击-01 :ARG1 援助者; 援助者; 援助者 :mod 人道 ... (18 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 暂停-01 :ARG1 援助-01; 援助-01 :ARG0 international-organization; 援助-01 :mod 人道; 援助-01 :place local-region; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 饶恕-01 :mod 不可; 不可; 行为 :mod and; 袭击-01 :ARG1 者; 者; 援助-01 :ARG0 者; 援助-01 ... (10 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :ARG0 country; 承认-01 :temporal 立刻; 道歉-01 :ARG0 country; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 空袭-01 :aspect performance; 导致-01 :ARG0 以为-01; 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 混入-01 :ARG0 成员; 成员 :mod 武装-01 ... (13 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :ARG0 以色列; 以色列; 承认-01 :mod 立刻; 道歉-01 :ARG0 以色列; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 方; 方; 方 :possessor country; 导致-01 :ARG0 认为-02; 认为-02; 认为-02 :ARG0 方; 认为-02 :mod 误 ... (13 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 发动-01 :ARG1 event; event; event :name name; consecutive :op2 and; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance ... (4 more)
  you have, the gold does not: and :op1 发动-01; 发动-01 :ARG0 organization; organization; organization :name name; 发动-01 :ARG1 war; and :op2 反击-01; 反击-01 :ARG0 方; 方; 方 :possessor country; 反击-01 :ARG1 organization; 反击-01 :temporal 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG0 方 ... (4 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: 面临-01 :cause 封锁-01; 封锁-01 :mod 等; 等; 面临-01 :temporal 此后; 此后; 面临-01 :mod 正; 正
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道主义; 提供-01 :aspect activity; 身亡-01 :temporal 行动-01; 行动-01; 行动-01 :aspect activity
  you have, the gold does not: have-91; have-91 :ARG1 international-organization; 提供-01 :ARG1 援助; 援助; 援助 :mod 人道主义; have-91 :ARG2 身亡-01; 身亡-01 :place 中; 中; 中 :op1 行动; 行动
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; 通过-01; 通过-01 :ARG0 法官; 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name; name :op1 "联合国"; name :op2 "国际法院"; 参与-01 :ARG0 法官 ... (97 more)
  you have, the gold does not: empty
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01 ... (3 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 but-91; but-91; but-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 面临-01 :mod 正 ... (9 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; include-91 :ARG2 人; include-91; include-91 :ARG1 人; identity-91 :aspect state; 死亡-01 :place local-region; local-region; local-region :name name ... (2 more)
  you have, the gold does not: 据-02; 据-02 :ARG1 报告-01; 观察员 :possessor international-organization; 报告-01 :ARG1 and; and; and :op1 死亡-01; 死亡-01 :cause or; or :op1 营养; 营养; 营养 :mod 良; 良; 良 :polarity -; 死亡-01 :quote 报告-01; and :op2 identity-91 ... (1 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and :mod 著名; 创办-01 :aspect performance; identity-91 :aspect state; and :op2 致力于-01; 致力于-01 :ARG0 international-organization; 提供-01 :ARG1 援助-01; 援助-01 ... (16 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 致力于-01 :ARG0 组织; 提供-01 :ARG0 international-organization; 提供-01 :ARG1 援助; 援助; 援助 :mod 食品; and :op1 灾民; 影响-01 :ARG1 灾民 ... (10 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; country :possessor armed-organization; 开火-01 :ARG1 汽车; international-organization :possessor 汽车; 事发-01 :aspect performance; and :op2 and; and; and :op1 投诉-01; and :op2 要求-01; 要求-01; 要求-01 :ARG0 international-organization; 要求-01 :ARG1 country; 要求-01 :ARG2 保障-01; 人员 :possessor 安全 ... (4 more)
  you have, the gold does not: 狙击手 :possessor armed-organization; armed-organization :possessor country; 开火-01 :ARG2 汽车; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; and :op2 投诉-01; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; name; 投诉-01 :mod 立刻 ... (10 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 主义 :topic 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01; 空袭-01 :aspect performance; 发生-01 :aspect performance
  you have, the gold does not: 粮食 :purpose 救援-01; 救援-01 :mod 人道; 港口 :mod 北部; 港口 :place local-region; local-region; local-region :name name; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 前往-01 :ARG1 仓库; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 用以-01 :ARG0 仓库; 用以-01 ... (14 more)
  you have, the gold does not: 物资 :mod 救援; 救援; 货车 :possessor 组织; 前往-01 :goal 仓库; 仓库 :place city; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援; 前往-01 :manner 下; 下; 下 :op1 护送-01; 组成-01 :ARG1 车队; 护送-01 :ARG1 货车; 前往-01 :temporal 尔后 ... (2 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; 卸下-01 :aspect performance; 离开-01 :ARG0 车队; 离开-01 :aspect performance; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; country :possessor 军队; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (17 more)
  you have, the gold does not: and :op1 命中-01; 命中-01 :ARG0 无人机; 无人机 :possessor 军队; 军队 :possessor country; 汽车 :ord None; None; None :value 1; None :unit 辆; None :value 2; None :unit 辆; 命中-01 :instrument 导弹; 导弹 :mod 精确; 命中-01 :mod 首先; 首先 ... (15 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 命中-01 :ARG0 导弹; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; and :op2 离-02; 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置; 击毁-01 :place 位置; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆 ... (4 more)
  you have, the gold does not: 车 :ord None; None; None :value 2; None :unit 辆; None :value 1; None :unit 辆; 命中-01 :instrument 导弹; 行驶-01 :ARG1 车; 命中-01 :mod 也; 也; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 位置; 击毁-01 :ARG1 位置 ... (5 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 幸存者; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 :aspect endeavor ... (30 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :ARG1 者; 者; 幸存-01 :ARG0 者; 幸存-01; 移动-01 :goal 上; 上; 上 :op1 车; 车 :ord None; None; None :value 3 ... (29 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中 ... (5 more)
  you have, the gold does not: and :op1 长-01; 长-01; 长-01 :ARG1 距离; 逃离-01 :ARG1 距离; 长-01 :ARG2 distance-quantity; 长-01 :aspect state; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 车 :part 车; 命中-01 :place 中; 命中-01 :mod 几乎; 车 :ord None ... (6 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; country :possessor 军队; 得到-01 :ARG1 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 持有-01 :aspect state ... (63 more)
  you have, the gold does not: but-91 :ARG1 称-02; 称-02; 称-02 :ARG0 情报; 称-02 :ARG1 发现-01; 发现-01 :ARG0 军队; 军队 :possessor country; 发现-01 :ARG1 人员; 武装-01 :ARG1 人员; 发现-01 :quote 称-02; but-91 :ARG2 and; and :op1 离开-01; 车队 :possessor international-organization; 离开-01 :manner 按照; 按照 ... (19 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91 :ARG1 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; and; and :op1 车顶; 车顶; and :op2 侧面; 侧面; 汽车 :possessor and; 车队 :part 汽车; 车队; 印有-01 :manner 清楚 ... (16 more)
  you have, the gold does not: but-91 :ARG1 指出-01; 指出-01 :ARG1 印有-01; 印有-01 :ARG0 汽车; 汽车 :possessor s20e; 印有-01 :ARG1 标志; 标志 :possessor 团体; 印有-01 :mod 清楚; 印有-01 :mod 即使; 即使; 军队 :possessor country; 发动-01 :ARG1 袭击; 袭击; 袭击 :ARG1 s20e; 发动-01 :place 地带 ... (10 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; and :op2 报导-01; 报导-01 :aspect process; 分析-01 :aspect performance; and :op2 报导-01 ... (47 more)
  you have, the gold does not: and :op1 报导-01; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; identity-91 :ARG2 精准; 精准 :mod 空袭-01; 空袭-01 :ARG1 以色列; 以色列; 具有-01 :aspect state; 具有-01 :quote 报导-01; and :op2 进行-01; 进行-01; 进行-01 :ARG0 organization ... (36 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity ... (14 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG1 位置; 发生-01 :ARG1 位置; 发生-01; 发生-01 :ARG1 空袭-01; 空袭-01 :ord None; None; None :value 2; None :value 1; None :value 3; None :value 2; 相隔-01 :ARG2 位置; 位置 ... (18 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 遇袭-00 :aspect performance; 获-01 :ARG1 指定-01 ... (34 more)
  you have, the gold does not: and :op1 据-02; 据-02; 据-02 :ARG1 指定-01; 道路 :mod 头; 头; 道路 :quant 两; 两; 遇袭-01 :ARG1 道路; 遇袭-01; 遇袭-01 :ARG1 地点; 道路 :mod 人道主义; 道路 :mod 援助; 援助; 道路 :mod 可用 ... (19 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG0 organization; organization; organization :name name; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility ... (11 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 移送-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 工作者 :possessor international-organization; 穿-01 :ARG1 工作者; 穿-01; 穿-01 :ARG1 装备; 装备 :mod 保护; 保护; 移送-01 :goal 医院; 医院; 医院 :name name; 医院 :place city ... (12 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: 运-01; 运-01 :ARG1 遗体; 运-01 :goal 医院; 医院 :place 南部; local-region :part 南部; 医院 :aspect state; 运-01 :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 运回-01; 遗体 :quant 6; 遗体 :unit 名; 遗体 :mod 外籍; 遗体 :possessor 人员; 运回-01 :goal 国家; 国家; 国家 :mod 原居; 原居; 运回-01 :temporal date-entity; but-91 :ARG2 葬-01; 葬-01; 葬-01 :ARG1 雇员 ... (4 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and :op1 person; person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; local-region; local-region :name name ... (46 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; 遇难者 :part 人; 遇难者 :part 人; 遇难者 :part 工作者; identity-91 :ARG2 人; 人; 人 :mod 巴勒斯坦; 巴勒斯坦; 居-01 :ARG1 人; 居-01 ... (46 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :aspect state; 调查-01 :aspect performance; 要求-01 :aspect performance ... (26 more)
  you have, the gold does not: 家属 :possessor 工作者; 工作者 :mod country; 要求-02 :ARG1 工作者; 要求-02 :ARG2 涉及-01; and :op2 拒绝-01; 家属 :possessor 工作者; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod 美加; 美加; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; 接受-01 :mod 则 ... (11 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance; 折返-01 :ARG0 船队 ... (82 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :place local-region; 计划-01 :aspect state; 折返-01 :ARG1 船队; 船队 :ord None; None; None :value 2; None :unit 队; 队; 前往-01 :ARG0 船队 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-negative 饶恕-01(s3)); (author :full-affirmative 空袭-01(s3)) ... (336 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (author :full-affirmative 遇袭-01(s1)); (空袭-01(s1) :overlap 身亡-01(s2)); (车队(s1) :same-entity 车队(s2)); (身亡-01(s2) :after 宣布-01(s3)); (author :full-affirmative 饶恕-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (空袭-01(s1) :same-event 事件(s3)); (粮食(s1) :same-entity local-region(s3)); (宣布-01(s3) :after 坚持-01(s4)); (author :full-affirmative 认为-02(s4)); (document-creation-time :overlap 面临-01(s6)); (document-creation-time :before 身亡-01(s7)); (author :full-affirmative have-91(s7)); (local-region(s3) :same-entity local-region(s7)); (document-creation-time :overlap 写道-01(s9)); (author :full-affirmative 面临-01(s9)); (document-creation-time :overlap identity-91(s11)); (international-organization(s3) :same-entity international-organization(s11)); (document-creation-time :before 开火-01(s12)); (author :full-affirmative 要求-02(s12)); (international-organization(s11) :same-entity international-organization(s12)); (开火-01(s12) :after 卸下-01(s13)); (international-organization(s12) :same-entity international-organization(s13)); (卸下-01(s13) :after 前往-01(s14)); (车队(s2) :same-entity 车队(s14)); (前往-01(s14) :after 命中-01(s15)) ... (38 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :place local-region; 遇袭-00 :aspect performance; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; country :possessor armed-organization; 空袭-01 :ARG1 车队; 车队 ... (36 more)
  you have, the gold does not: and; and :op1 identity-91; 遇袭-01 :ARG1 案; 遇袭-01; 遇袭-01 :ARG1 车队; 车队 :possessor international-organization; identity-91 :ARG2 空袭-01; armed-organization :possessor country; 空袭-01 :mod 连续; identity-91 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1 ... (9 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 袭击-01 :mod 这场; 这场; 袭击-01 :aspect performance
  you have, the gold does not: 工作者 :unit 名; 名; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; 身亡-01 :cause 袭击-01; 袭击-01 :mod 这; 这
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 指出-01 :ARG1 饶恕-01; 饶恕-01 :ARG1 行为; identity-91 :ARG2 and; 作为-02 :aspect state; 袭击-01 :aspect performance; 饶恕-01 :aspect state ... (14 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 暂停-01 :ARG1 行动; 行动; 行动 :mod 人道; 行动 :mod 援助; 援助; 暂停-01 :place local-region; 暂停-01 :temporal 后; 指出-01 :ARG1 identity-91; and :ARG1 行为; identity-91 :ARG2 饶恕-01; 饶恕-01 :mod 不可; 不可; and :op3 表示-01 ... (13 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 空袭-01 :aspect performance; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 混入-01 :ARG0 成员; 成员 :mod 武装-01 ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 方; 方; 方 :possessor country; identity-91 :cause 认为-02; 认为-02; 认为-02 :ARG1 混入-01; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; identity-91 :ARG1 成员 ... (6 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "哈马斯"; 发动-01 :ARG1 event; event; event :name name; consecutive :op2 and; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01 ... (5 more)
  you have, the gold does not: and :op1 发动-01; 发动-01 :ARG0 哈马斯; 哈马斯; 哈马斯 :name? None; 发动-01 :ARG1 war; and :op2 反击-01; 反击-01 :ARG0 country; 反击-01 :ARG1 哈马斯; 反击-01 :temporal 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG1 哈马斯; and :op4 爆发-01; war ... (1 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: 面临-01 :temporal 此后; 此后; 面临-01 :cause 封锁-01; 封锁-01 :mod 等; 等; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG0 international-organization; 提供-01; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道主义; 人道主义; 提供-01 :ARG2 平民 ... (13 more)
  you have, the gold does not: international-organization :part 人员; 身亡-01 :temporal 截至; 截至; 截至 :op1 date-entity; 身亡-01 :place 行动; 行动
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; name :op1 "南非"; 诉-00 :ARG1 country; country ... (64 more)
  you have, the gold does not: 法官 :mod 联合国; 联合国; international-organization :part 法官; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 通过-01 :temporal 前; 前 :op1 temporal-quantity; 前; 通过-01 :op2 要求-02; 要求-02 :ARG2 保证-01; 保证-01 :ARG0 country; 保证-01 :ARG1 and ... (16 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01 ... (3 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 but-91; but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 local-region; name :op2 "地带"; identity-91 :ARG2 危机; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 危机 :quote 写道-01 ... (9 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; include-91 :ARG2 人; include-91; include-91 :ARG1 人; identity-91 :aspect state; 死亡-01 :place local-region ... (5 more)
  you have, the gold does not: 据-02; 据-02 :ARG1 报告-01; 观察员 :possessor international-organization; 报告-01 :ARG1 and; and; and :op1 死亡-01; 死亡-01 :cause or; or :op1 营养; 营养; 营养 :mod 不良; 不良; or :op2 脱水; 脱水; 死亡-01 :mod 已经 ... (7 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; 老板 :possessor 餐馆; and :mod 著名; 创办-01 :aspect performance; identity-91 :aspect state; and :op2 致力于-01; 提供-01 :ARG1 援助-01 ... (20 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; 提供-01 :ARG0 international-organization; 提供-01 :ARG1 援助; 援助; 援助 :mod 食品; 提供-01 :ARG2 灾民; 灾民 :mod 受到 ... (8 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 开火-01 :ARG0 狙击手; 狙击手; 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 事发-01 :aspect performance ... (32 more)
  you have, the gold does not: 开火-01 :ARG0 armed-organization; armed-organization :possessor country; 汽车 :possessor s11o2; temporal-quantity :quant None; None; temporal-quantity :unit None; None; 开火-01 :mod 曾; 曾
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 空袭-01 :aspect performance ... (5 more)
  you have, the gold does not: 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 港口 :mod 北部; local-region :part 港口; local-region; local-region :name name; temporal-quantity :quant None; None; temporal-quantity :unit None; None
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 货车 :unit 辆; 辆; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 运送-01 :ARG0 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库 ... (24 more)
  you have, the gold does not: 货车 :unit None; None; 货车 :mod 运送-01; 物资 :mod 救援; 救援; 仓库 :place city; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援; 车队 :quant 3; 车队 :unit None; 护送-01 :ARG1 货车; 前往-01 :temporal 尔后; 尔后 ... (1 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and :op1 卸下-01; 卸下-01; 卸下-01 :ARG0 车队; 卸下-01 :ARG1 粮食; 粮食; 卸下-01 :aspect performance; and :op2 离开-01; 离开-01 :aspect performance; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 无人机; 无人机 ... (27 more)
  you have, the gold does not: and :op1 命中-01; 汽车 :ord None; None; None :value 1; None :unit None; None; None :value 2; None :unit None; 命中-01 :ARG0 军队; 军队 :possessor country; 命中-01 :instrument 导弹; 导弹 :mod 精确; 制导-01 :ARG1 导弹; 制导-01 ... (11 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; temporal-quantity :quant 数十; 数十; temporal-quantity :unit 秒钟; 秒钟; and :op2 离-02; 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置 ... (14 more)
  you have, the gold does not: 车 :ord None; None; None :value 2; None :unit None; None; None :value 1; None :unit None; 行驶-01 :ARG1 车; temporal-quantity :quant None; None; temporal-quantity :unit None; None; 命中-01 :mod 也; 也 ... (14 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity ... (32 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :ARG1 汽车; 汽车 :ord None; None; None :value 3; None :unit None; None; None :value 3; None :value 2; None :unit None; 移动-01 :purpose 逃跑-01 ... (20 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and; and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; distance-quantity; distance-quantity :quant 2.43; distance-quantity :unit 公里; 公里 ... (29 more)
  you have, the gold does not: 长-01; 长-01 :ARG1 距离; 逃离-01 :ARG1 距离; 逃离-01 :ARG1 追杀; 追杀; 追杀 :ARG0-of? None; 长-01 :extent None; None; None :quant 2.43; None :unit None; None; 长-01 :aspect state
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; country :possessor 军队; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and; and :op1 混-03; 混-03 ... (87 more)
  you have, the gold does not: but-91 :ARG1 称-02; 称-02; 称-02 :ARG0 军队; 军队 :possessor country; 称-02 :ARG1 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 人员; 人员 :unit None; None; 持有-01 :ARG1 人员; 人员 :location 货车; 称-02 :aspect state; but-91 :ARG2 下达-01; 部门 :ARG0-of? None ... (4 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; and; and :op1 车顶; and :op2 侧面; 侧面; 汽车 :possessor and; 车队 :part 汽车; 印有-01 :manner 清楚; but-91 :ARG2 发动-01; 发动-01; 发动-01 :ARG0 军队; country :possessor 军队 ... (11 more)
  you have, the gold does not: 印有-01 :ARG0 车顶; 汽车 :part 车顶; 汽车 :possessor s20q; 印有-01 :ARG1 标志; 标志 :possessor 团体; 印有-01 :mod 清楚; but-91 :ARG2 袭击-01; 袭击-01 :ARG0 军队; 军队 :possessor country; 袭击-01 :place zone; zone; zone :name name; name; name :op1 "去" ... (5 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01 ... (40 more)
  you have, the gold does not: organization :mod 调查; 调查; 调查 :ARG0-of? None; 报导-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 空袭-01; have-mod-91 :ARG2 特征; 特征 :mod 精准; 特征 :possessor country; and :op3 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :ord None; None ... (48 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity ... (16 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG1 位置; 发生-01 :ARG1 位置; 发生-01; 发生-01 :ARG0 空袭-01; 空袭-01 :ord None; None; None :value 2; None :value 1; None :value 3; None :value 2; 相隔-01 :ARG2 位置; 位置 ... (20 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 遇袭-00 :aspect performance ... (47 more)
  you have, the gold does not: 据-02; 据-02 :ARG1 指定-01; 指定-01 :ARG0 署; 署; 署 :possessor? None; 道路 :quant None; None; 道路 :mod None; None; 指定-01 :ARG2 road; road; road :name name; name :op1 "人道主义"; name :op2 "援助" ... (12 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG0 organization; organization; organization :name name; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 工作者 :unit 名; 名 ... (12 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 移送-01 :ARG0 international-organization; 工作者 :unit None; None; 工作者 :possessor international-organization; international-organization; international-organization :name name; 工作者 :mod 穿-01; 穿-01; 穿-01 :ARG1 装备; 装备 :mod 保护; 保护; 移送-01 :goal 医院; 医院 ... (12 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: 运-01; 运-01 :ARG1 遗体; 运-01 :goal 医院; 医院 :place local-region; local-region :mod 南部; 运-01 :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01 :ARG1 遗体; 遗体; 人员 :possessor 遗体; 工作-01 :aspect performance; 人员 :unit 名; 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00; 葬-00 :ARG0 雇员 ... (7 more)
  you have, the gold does not: and; and :temporal date-entity; and :op1 运回-01; 运回-01 :ARG1 人员; 人员 :unit None; None; 遗体-01 :ARG1 人员; 遗体-01; 运回-01 :goal 国; 国; 国 :mod 原居; 原居; and :op2 葬-01; 葬-01 ... (5 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部; 南部 :part local-region; 居-02 :mod 原; 原 ... (49 more)
  you have, the gold does not: and :op1 None; None; None :ARG1 人; 人; 人 :quant 1; 遇难者 :part 人; None :ARG2 人; 人; 人 :mod country; 人 :place city; local-region :part city; name :op2 "南部"; None :aspect state; and :op2 人 ... (38 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :aspect state; 要求-01 :aspect performance; and :op2 and ... (23 more)
  you have, the gold does not: 家属 :possessor 工作者; 工作者 :mod country; 要求-02 :ARG1 调查-01; 调查-01 :ARG1 事件; 调查-01 :ARG2 涉及-01; 涉及-01 :aspect performance; and :op2 拒绝-01; 家属 :possessor 工作者; and :op1 country; and :op2 country; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; country; country :name name ... (8 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "加沙" ... (83 more)
  you have, the gold does not: 计划-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit None; None; 平民 :mod 加沙; 加沙; 供应-01 :mod 协调; 协调; 供应-01 :aspect performance; but-91 :ARG2 and; and :op1 折返-01; 船队 :mod 第二; 第二; 粮食 :mod 救援 ... (29 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-negative 饶恕-01(s3)); (author :full-affirmative 指出-01(s3)); (author :full-affirmative 空袭-01(s3)) ... (355 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (空袭-01(s1) :after 身亡-01(s2)); (车队(s1) :same-entity 车队(s2)); (身亡-01(s2) :after 宣布-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (袭击-01(s2) :same-event 空袭-01(s3)); (宣布-01(s3) :after 坚持-01(s4)); (country(s1) :same-entity country(s4)); (date-entity(s5) :overlap 发动-01(s5)); (坚持-01(s4) :after 发动-01(s5)); (发动-01(s5) :after 面临-01(s6)); (date-entity(s7) :overlap 身亡-01(s7)); (面临-01(s6) :after 身亡-01(s7)); (身亡-01(s7) :after 通过-01(s8)); (通过-01(s8) :after 写道-01(s9)); (author :full-affirmative identity-91(s9)); (author :neutral-affirmative identity-91(s9)); (author :full-negative identity-91(s9)); (local-region(s6) :same-entity local-region(s9)); (写道-01(s9) :after 据-02(s10)); (author :full-affirmative 据-02(s10)); (据-02(s10) :after 致力于-01(s11)); (international-organization(s3) :same-entity international-organization(s11)); (致力于-01(s11) :after 开火-01(s12)); (开火-01(s12) :after 卸下-01(s13)); (卸下-01(s13) :after 前往-01(s14)); (前往-01(s14) :after 命中-01(s15)) ... (24 more)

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
(s1a / and
    :op1 (s1i / identity-91 :aspect state
        :ARG1 (s1b / 牌坊 :mod (s1z / 贞孝) :mod (s1y / 节烈))
        :ARG2 (s1c / 牌坊 :quant 1 :unit (s1k / 种)))
    :op2 (s1j / identity-91 :aspect state
        :ARG1 s1b
        :ARG2 (s1d / 产物 :mod (s1e / 文化) :era (s1f / 古代) :place (s1g / country :name (s1n / name :op1 "中国")))))

# ::snt 2
# sentence level graph:
(s2a / identity-91 :aspect state
    :ARG1 (s2b / 牌坊 :mod (s2z / 贞孝) :mod (s2y / 节烈))
    :ARG2 (s2p / 产物 :ARG1-of (s2d / 衍生-01 :aspect performance
        :cause (s2r / 制度 :mod (s2q / 贞节) :mod (s2t / 旌表-00)
            :place (s2g / 社会 :mod (s2f / 封建) :place (s2c / country :name (s2n / name :op1 "中国"))))))

# ::snt 3
# sentence level graph:
(s3a / have-reason-91 :aspect state
    :ARG1 (s3i / identity-91 :aspect state :mod (s3m / 则)
        :ARG1 (s3b / 牌坊 :mod (s3z / 贞孝) :mod (s3y / 节烈))
        :ARG2 (s3g / 奖励 :purpose (s3u / 表扬-01 :aspect performance
            :ARG1 (s3h / 行为 :mod (s3x / 女性) :mod (s3j / 守节-01 :ARG0 s3x :aspect performance) :mod (s3v / 守孝-00 :ARG0 s3x)))))
    :ARG2 (s3k / 看重-01 :aspect state :degree intensifier
        :ARG0 (s3s / 社会 :place (s3c / country :name (s3n / name :op1 "中国")) :temporal (s3t / 时代 :mod (s3f / 封建)))
        :ARG1 (s3e / and :op1 (s3q / 贞操 :possessor (s3w / 妇女)) :op2 (s3o / 孝义)))

# ::snt 4
# sentence level graph:
(s4a / have-reason-91 :aspect state
    :ARG1 (s4b / 区分-02 :aspect performance :mod (s4x / 亦) :mod (s4w / 会)
        :ARG1 (s4c / 牌坊 :mod (s4z / 贞孝) :mod (s4y / 节烈))
        :ARG2 (s4d / and
            :op1 (s4e / 牌坊 :mod (s4f / 贞节))
            :op2 (s4g / 牌坊 :mod (s4h / 贞寿))
            :op3 (s4i / 牌坊 :mod (s4j / 贞烈))
            :op4 (s4k / 牌坊 :mod (s4l / 节孝))
            :op5 (s4m / 牌坊 :mod (s4n / 节烈))
            :op6 (s4o / 等)))
    :ARG2 (s4p / have-mod-91 :aspect state
        :ARG1 (s4q / 事迹 :mod (s4r / 生平)
            :possessor (s4s / 人士 :mod (每个) :ARG1-of (s4t / 表扬-01 :aspect performance)))
        :ARG2 (s4u / 不同-01 :aspect state :mod (均))))

# ::snt 5
# sentence level graph:
(s5a / but-91 :aspect state
    :ARG1 (s5b / 存在-01 :aspect state :mod (s5h / 就) :mod (s5i / 已经)
        :ARG1 (s5c / 制度 :mod (s5d / 贞节) :mod (s5e / 旌表-00))
        :temporal (s5f / 早于-00 :op1 (s5g / 秦代)))
    :ARG2 (s5j / and
        :op1 (s5k / 追溯-02 :aspect performance :mod (s5t / 则)
            :ARG0 (s5l / 记载-01 :aspect state :mod (s5p / 最早)
                :ARG1 (s5m / 牌坊 :mod (s5n / 贞孝) :mod (s5o / 节烈)))
            :ARG1 (s5r / 明代))
        :op2 (s5u / 得到-01 :aspect performance :mod (s5z / 亦)
            :ARG0 s5m
            :ARG1 (s5v / 保证-01 :aspect state :mod (s5w / 法制))
            :temporal (s5x / 年间 :op1 (s5y / 明代)))))

# ::snt 6
# sentence level graph:
(s6a / 兴建-01 :aspect performance :mod (s6i / 大肆)
    :ARG1 (s6b / 牌坊 :mod (s6c / 贞孝) :mod (s6d / 节烈))
    :era (s6e / 明清 :quant (二) :unit (代))
    :place (s6f / 地 :mod (s6j / 各) :part-of (s6g / country :name (s6h / name :op1 "中国"))))

# ::snt 7
# sentence level graph:
(s7a / identity-91 :aspect state :era (s7b / 清代)
    :ARG1 (s7c / 拨发-01 :aspect performance
        :ARG0 (s7d / 当局 :mod (s7e / 政府))
        :ARG1 (s7f / 银两)
        :purpose (s7g / 兴建-01 :aspect performance
            :ARG1 (s7h / 牌坊 :mod (s7i / 贞孝) :mod (s7j / 节烈))))
    :ARG2 (s7k / 方法 :quant (一) :mod (s7l / 其中)
        :part-of (s7m / 方法 :quant 3 :unit (s7r / 种)
            :purpose (s7n / 表扬-01 :aspect performance
                :ARG0 (s7o / 朝廷)
                :ARG1 (s7p / 贞节 :mod (s7q / 旌表-00)))))

# ::snt 8
# sentence level graph:
(s8a / have-reason-91 :aspect state
    :ARG1 (s8b / 设立-01 :aspect performance
        :ARG0 (s8c / 当局 :era (s8d / 清代))
        :ARG1 (s8f / 节孝祠)
        :temporal (s8e / 最后)
        :place (s8g / 地 :mod (s8h / 各) :part-of (s8i / country :name (s8j / name :op1 "中国"))))
    :ARG2 (s8k / 达-01 :polarity - :aspect state
        :ARG1 (s8l / 效果 :mod (s8m / 彰显-01 :aspect performance))
        :cause (s8p / 有限-01 :aspect state :ARG1 (s8q / 数目 :mod (s8r / 银两))))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9b / 建立-01 :aspect performance :ARG1 (s9c / country :name (s9cn / name :op1 "中华民国")))
    :op2 (s9d / 实行-01 :aspect performance
        :ARG0 (s9p / government-organization :name (s9n / name :op1 "北洋" :op2 "政府"))
        :ARG1 (s9e / 旌表-00 :ARG1 (s9f / 贞节))
        :mod (s9g / 仍)
        :temporal (s9h / 后 :op1 s9b)))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10b / 冲击-01 :aspect performance
        :ARG1 (s10c / 风俗 :mod (s10d / 习惯)
            :ARG1-of (s10e / 要求-02 :aspect state
                :ARG1 (s10f / 女性)
                :ARG2 (s10g / 恪守-01 :aspect state :ARG0 s10f :ARG1 (s10h / 贞节))))
        :cause (s10i / 引发-01 :aspect performance
            :ARG0 (s10j / 运动 :mod (s10k / 新文化))
            :ARG1 (s10l / 倡议-01 :aspect performance
                :ARG1 (s10m / and
                    :op1 (s10n / 解放-01 :ARG1 (s10o / 女性))
                    :op2 (s10p / 平等-01 :ARG1 (s10q / 男女)))))
        :temporal (s10r / 不久)
        :mod (s10s / 即)))

# ::snt 11
# sentence level graph:
(s11a / consecutive
    :op1 (s11b / 执政-01 :aspect performance :ARG0 (s11c / government-organization :name (s11n / name :op1 "国民政府")))
    :op2 (s11d / 废除-01 :aspect performance :ARG0 s11c :ARG1 (s11e / 旌表-00 :ARG1 (s11f / 贞节)))
    :temporal (s11g / 后 :op1 s11b))

# ::snt 12
# sentence level graph:
(s12a / 发现-01 :aspect performance
    :ARG0 (s12g / government-organization :name (s12n / name :op1 "文物局")
        :place (s12c / county :name (s12cn / name :op1 "衡阳县")
            :place (s12p / province :name (s12pn / name :op1 "湖南省")
                :place (s12c2 / country :name (s12c3 / name :op1 "中华人民共和国"))))
    :ARG1 (s12e / 牌坊 :quant 1 :unit (座) :mod (s12f / 贞孝) :mod (s12h / 节烈) :mod (s12j / 最后)
        :ARG1-of (s12k / 存在-01 :aspect state :mod (s12l / 现)
            :place (s12z / country :name (s12zn / name :op1 "中国"))))
    :temporal (s12m / date-entity :year 2015)
    :manner (s12o / 考查-01 :aspect performance :ARG0 s12g :ARG1 s12e))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 位于-01 :aspect state
        :ARG0 (s13c / 牌坊 :mod (s13d / 这) :quant 1 :unit (s13e / 座))
        :ARG1 (s13f / city-district :name (s13g / name :op1 "台源" :op2 "镇" :op3 "柳树" :op4 "村")
            :part-of (s13h / county :mod (s13i / 该))))
    :op2 (s13k / 建-01 :aspect performance
        :ARG0 (s13l / 村民 :mod (当地))
        :ARG1 s13c
        :affectee (s13m / individual-person :name (s13n / name :op1 "廖黄氏")
            :ARG1-of (s13o / identity-91 :aspect state :ARG2 (s13p / 寡妇)))
        :purpose (s13r / 守节-01 :aspect performance :ARG0 s13m)
        :temporal (s13q / date-entity :year 1921)))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 放上-01 :aspect performance
        :ARG1 (s14c / 石匾)
        :place (s14d / 上 :op1 (s14e / 牌坊)))
    :op2 (s14f / 刻有-01 :aspect state :mod (s14g / 则)
        :ARG1 (s14h / 石匾 :place (s14i / 上 :op1 s14c))
        :ARG2 (s14j / 字 :quant (四)
            :ARG1-of (s14k / 题写-01 :aspect performance
                :ARG0 (s14l / individual-person :name (s14m / name :op1 "徐世昌")
                    :ARG1-of (s14n / have-org-role-91
                        :ARG2 (s14o / country :name (s14p / name :op1 "中华民国"))
                        :ARG3 (s14q / 总统 :mod (s14r / 大)
                            :ord (s14t / ordinal-entity :value 2 :unit (s14u / 任)))))
            :ARG1-of (s14v / identity-91 :aspect state
                :ARG2 (s14x / string-entity :value "节励松筠")))))

# ::snt 15
# sentence level graph:
(s15a / but-91
    :ARG1 (s15b / 不同-01 :aspect state
        :ARG1 (s15c / 形式 :mod (s15d / 建筑))
        :mod (s15e / 略有)
        :cause (s15f / 因应-00 :ARG0 s15c :ARG1 (s15g / 地区 :quant (各))))
    :ARG2 (s15h / and
        :op1 (s15i / identity-91 :aspect state :mod (s15j / 一般)
            :ARG1 s15c
            :ARG2 (s15k / 形式 :mod (s15l / 牌楼)))
        :op2 (s15m / identity-91 :aspect state :mod (s15n / 则)
            :ARG1 (s15o / 形式 :quant (少数))
            :ARG2 (s15p / 形式 :mod (s15q / 墓碑)))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / identity-91 :aspect state :mod (s16h / 等)
        :ARG1 (s16c / 字 :quant (四) :mod (s16d / 大) :mod (s16e / 常用) :place (s16f / 上面))
        :ARG2 (s16g / string-entity :value "钦旌节孝"))
    :op2 (s16i / or
        :op1 (s16j / 记载-01 :aspect performance :mod (s16k / 可能)
            :place (s16l / 下 :op1 s16c)
            :ARG1 (s16m / 事迹 :mod (s16n / 资料 :mod (s16o / 节妇))))
        :op2 (s16p / 附-00 :aspect state
            :ARG1 (s16q / 对联 :mod (s16r / 诗句) :mod (s16s / 相关))
            :place (s16t / 侧 :quant (两)))))

# ::snt 17
# sentence level graph:
(s17a / have-condition-91 :aspect state :mod (s17g / 必须)
    :ARG1 (s17b / 兴建-01 :aspect performance :mod (s17j / 才能)
        :ARG1 (s17c / 牌坊 :mod (s17d / 贞孝) :mod (s17e / 节烈)))
    :ARG2 (s17f / 得到-01 :aspect performance
        :ARG0 s17c
        :ARG1 (s17h / 准许-01 :aspect performance :ARG0 (s17i / 官方))))

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 掌控-01 :aspect state
        :ARG0 (s18c / 官 :mod (s18d / 地方))
        :ARG1 (s18e / 程序 :mod (s18f / 建造-01 :aspect performance :ARG1 (s18g / 牌坊))))
    :op2 (s18h / 报告-01 :aspect performance
        :ARG0 s18c
        :ARG2 (s18i / 督抚 :mod (s18j / 直省))
        :temporal (s18k / 后 :op1 (s18l / 查访-00 :aspect performance :ARG0 s18c)))
    :op3 (s18m / 上报-01 :aspect performance
        :ARG0 s18c
        :ARG2 (s18n / government-organization :name (s18o / name :op1 "礼部"))
        :ARG1 (s18p / 奏请-00 :aspect performance :ARG0 s18c :ARG1 (s18q / 旌表-00))))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01 :aspect habitual
        :ARG0 (s19c / government-organization :name (s19d / name :op1 "政府"))
        :era (s19e / 时期 :mod (s19f / government-organization :name (s19g / name :op1 "北洋" :op2 "政府")))
        :ARG1 (s19h / and
            :op1 (s19i / 人 :ARG1-of (s19j / 褒扬-01 :aspect performance))
            :op2 (s19k / 家属)
            :op3 (s19l / 同乡))
        :ARG2 (s19m / and
            :op1 (s19n / 建-01 :aspect performance :ARG0 s19l :ARG1 (s19o / 坊))
            :op2 (s19p / 立碑-01 :aspect performance :ARG0 s19l :ARG1 (s19q / 碑))
            :affectee s19i))
    :op2 (s19r / 撰写-01 :aspect habitual
        :ARG0 (s19s / 官员 :mod (s19t / 地方))
        :ARG1 (s19u / 碑文)
        :mod (s19v / 亦) :mod (s19w / 会) :mod (s19x / 亲)))

# ::snt 20
# sentence level graph:
(s20a / implicit-argument
    :example (s20b / 撰写-01 :aspect performance
        :ARG0 (s20c / individual-person :name (s20d / name :op1 "黄绶")
            :ARG1-of (s20e / have-org-role-91
                :ARG2 (s20f / government-organization :name (s20g / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20h / 检察长)))
        :ARG1 (s20i / 碑文)
        :affectee (s20j / individual-person :name (s20k / name :op1 "牛萧福贞")
            :ARG1-of (s20l / identity-91 :aspect state
                :ARG2 (s20m / 寡妇 :ARG1-of (s20n / 惨死-01 :aspect performance
                    :place (s20o / city :name (s20p / name :op1 "成都"))))))
        :temporal (s20q / date-entity :era (s20r / 民国) :year (s20t / 十三) :month (s20u / 十一))))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / exist-91 :aspect state
        :ARG1 (s21c / 内 :op1 (s21d / local-region :name (s21e / name :op1 "台金" :op2 "地区")))
        :ARG2 (s21f / 牌坊 :quant (至少 :op1 10) :unit (s21x / 座) :mod (s21g / 贞孝) :mod (s21h / 节烈)))
    :op2 (s21i / 列为-01 :aspect state :mod (s21j / 更)
        :ARG1 (s21k / 节孝坊 :name (s21n / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :place (s21o / county :name (s21p / name :op1 "金门县")))
        :ARG2 (s21q / 古迹 :mod (s21r / 国定))))

# ::snt 22
# sentence level graph:
(s22a / have-example-91 :aspect state
    :ARG1 (s22b / implicit-predicate)
    :ARG2 (s22c / 包括-01 :aspect state
        :ARG0 (s22d / 牌坊 :mod (s22e / 其他) :mod (s22f / 有名) :mod (s22g / 贞孝) :mod (s22h / 节烈))
        :ARG1 (s22i / and
            :op1 (s22j / 坊 :name (s22k / name :op1 "林氏" :op2 "贞孝坊")
                :ARG1-of (s22l / 位于-01 :aspect state
                    :ARG2 (s22m / city-district :name (s22n / name :op1 "大甲区")
                        :part-of (s22o / city :name (s22p / name :op1 "台中市")))))
            :op2 (s22q / 坊 :name (s22r / name :op1 "黄氏" :op2 "节孝坊")
                :ARG1-of (s22s / 位于-01 :aspect state
                    :ARG2 (s22t / 内 :op1 (s22u / park :name (s22v / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22w / city :name (s22x2 / name :op1 "台北市"))))))))

# ::snt 23
# sentence level graph:
(s23a / 据-02 :aspect performance
    :ARG1 (s23b / 报道-01 :aspect performance
        :ARG0 (s23c / newspaper :name (s23d / name :op1 "厦门" :op2 "晚报"))
        :ARG1 (s23e / and
            :op1 (s23f / exist-91 :aspect state :temporal (s23w / 现在) :mod (s23g / 还)
                :ARG1 (s23i / 内 :op1 (s23j / city :name (s23k / name :op1 "厦门市")
                    :place (s23l / province :name (s23m / name :op1 "福建省"))))
                :ARG2 (s23n / 牌坊 :quant 11 :unit (s23o / 座) :mod (s23p / 贞孝) :mod (s23q / 节烈) :mod (总共)))
            :op2 (s23r / exist-91 :aspect state
                :ARG1 (s23s / province :name (s23t / name :op1 "湖南省"))
                :ARG2 (s23u / 牌坊 :quant (至少 :op1 1) :unit (s23v / 座))))))

# ::snt 24
# sentence level graph:
(s24a / 认为-01 :aspect state :mod (s24b / 普遍)
    :ARG0 (s24c / 社会 :mod (s24d / 现代))
    :ARG1 (s24e / and
        :op1 (s24f / 束缚-01 :aspect state
            :ARG0 (s24g / 牌坊 :mod (s24h / 贞节))
            :ARG1 (s24i / 自由 :possessor (s24j / 女子)))
        :op2 (s24k / identity-91 :aspect state
            :ARG1 s24g
            :ARG2 (s24l / 糟粕 :possessor (s24m / 社会 :mod (s24n / 封建))))))

# ::snt 25
# sentence level graph:
(s25a / 认为-01 :aspect state :mod (s25b / 亦)
    :ARG0 (s25c / 学者 :quant (有) :mod (s25d / 现代))
    :ARG1 (s25e / and
        :op1 (s25f / identity-91 :aspect state :mod (s25g / 其实)
            :ARG1 (s25h / 牌坊 :mod (s25i / 贞节))
            :ARG2 (s25j / 工具 :purpose (s25k / 炫耀-01 :aspect performance
                :ARG0 (s25l / 人家 :mod (s25m / 大户) :ARG1-of (s25n / 富有-01 :aspect state))
                :ARG1 (s25o / 地位 :mod (s25p / 显赫) :possessor s25l))))
        :op2 (s25r / 进行-01 :aspect performance :polarity - :mod (s25s / 并未) :mod (s25t / 真正)
            :ARG0 s25l
            :ARG1 (s25u / 关怀-00 :ARG1 (s25v / 妇女 :ARG0-of (s25w / 守节-01 :aspect performance))))))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
        (present-reference :overlap s1j)
        (present-reference :overlap s2a)
        (present-reference :overlap s2d)
        (present-reference :overlap s3k)
        (document-creation-time :before s3a)
        (present-reference :overlap s4a)
        (present-reference :overlap s4b)
        (document-creation-time :before s5b)
        (document-creation-time :before s5k)
        (s5k :overlap s5u)
        (document-creation-time :before s6a)
        (document-creation-time :before s7a)
        (document-creation-time :before s8b)
        (s8b :overlap s8k)
        (document-creation-time :before s9b)
        (s9b :before s9d)
        (document-creation-time :before s10b)
        (s10b :overlap s10i)
        (document-creation-time :before s11b)
        (s11b :before s11d)
        (document-creation-time :before s12m)
        (s12m :overlap s12a)
        (present-reference :overlap s13b)
        (document-creation-time :before s13k)
        (document-creation-time :before s13q)
        (s13q :overlap s13k)
        (document-creation-time :before s14b)
        (s14b :overlap s14f)
        (present-reference :overlap s15b)
        (present-reference :overlap s16b)
        (present-reference :overlap s17a)
        (present-reference :overlap s18b)
        (document-creation-time :before s19b)
        (document-creation-time :before s20b)
        (document-creation-time :before s20q)
        (s20q :overlap s20b)
        (present-reference :overlap s21b)
        (present-reference :overlap s22c)
        (document-creation-time :before s23b)
        (present-reference :overlap s24a)
        (present-reference :overlap s25a))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1j)
        (author :full-affirmative s2a)
        (author :full-affirmative s2d)
        (author :full-affirmative s3a)
        (author :full-affirmative s3i)
        (author :full-affirmative s3k)
        (author :full-affirmative s3u)
        (author :full-affirmative s4a)
        (author :full-affirmative s4b)
        (author :full-affirmative s4p)
        (author :full-affirmative s4t)
        (author :full-affirmative s4u)
        (author :full-affirmative s5b)
        (author :full-affirmative s5k)
        (author :full-affirmative s5l)
        (author :full-affirmative s5u)
        (author :full-affirmative s6a)
        (author :full-affirmative s7a)
        (author :full-affirmative s7c)
        (author :full-affirmative s7g)
        (author :full-affirmative s8b)
        (author :full-negative s8k)
        (author :full-affirmative s8p)
        (author :full-affirmative s9b)
        (author :full-affirmative s9d)
        (author :full-affirmative s10b)
        (author :full-affirmative s10e)
        (author :full-affirmative s10g)
        (author :full-affirmative s10i)
        (author :full-affirmative s10l)
        (author :full-affirmative s11b)
        (author :full-affirmative s11d)
        (author :full-affirmative s12a)
        (author :full-affirmative s12k)
        (author :full-affirmative s12o)
        (author :full-affirmative s13b)
        (author :full-affirmative s13k)
        (author :full-affirmative s13r)
        (author :full-affirmative s14b)
        (author :full-affirmative s14f)
        (author :full-affirmative s14k)
        (author :full-affirmative s15b)
        (author :full-affirmative s15i)
        (author :full-affirmative s15m)
        (author :full-affirmative s16b)
        (author :neutral-affirmative s16j)
        (author :full-affirmative s16p)
        (author :full-affirmative s17a)
        (author :full-affirmative s17b)
        (author :full-affirmative s17f)
        (author :full-affirmative s18b)
        (author :full-affirmative s18h)
        (author :full-affirmative s18m)
        (author :full-affirmative s19b)
        (author :full-affirmative s19j)
        (author :full-affirmative s19r)
        (author :full-affirmative s20b)
        (author :full-affirmative s21b)
        (author :full-affirmative s21i)
        (author :full-affirmative s22c)
        (author :full-affirmative s23b)
        (author :full-affirmative s23f)
        (author :full-affirmative s24a)
        (author :full-affirmative s25a)
        (author :full-affirmative s25f)
        (author :full-affirmative s25k)
        (author :full-negative s25r))
    :coref ((s1b :same-entity s2b)
        (s2b :same-entity s3b)
        (s3b :same-entity s4c)
        (s4c :same-entity s5m)
        (s5m :same-entity s6b)
        (s6b :same-entity s7h)
        (s12e :same-entity s13c)
        (s13c :same-entity s14e)
        (s9c :same-entity s14o)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊 :mod (s1g / 贞孝) :mod (s1j / 节烈))
        :ARG2 (s1k / 牌坊 :quant (一) :unit (种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物 :mod (s1w / 文化) :era (s1e / 古代) :place (s1co / country :name (s1cn / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊 :mod (s2g / 贞孝) :mod (s2j / 节烈))
    :ARG2 (s2c / 产物 :ARG1-of (s2y / 衍生-01 :aspect performance
        :cause (s2z / 制度 :mod (s2f / 贞节) :mod (s2t / 旌表)
            :place (s2sh / 社会 :mod (s2fe / 封建) :place (s2co / country :name (s2cn / name :op1 "中国")))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊 :mod (s3g / 贞孝) :mod (s3j / 节烈))
        :ARG2 (s3o / 奖励 :purpose (s3k / 表扬-01 :aspect habitual
            :ARG1 (s3b / 行为 :mod (s3q / 守节-01 :aspect state :ARG0 (s3w / 女性)) :mod (s3z / 守孝-00 :aspect state :ARG0 s3w))))
        :mod (s3ze / 则)
        :aspect state)
    :ARG2 (s3kz / 看重-01 :aspect state :degree intensifier
        :ARG0 (s3s / 社会 :place (s3co / country :name (s3cn / name :op1 "中国")) :era (s3e / 时代 :mod (s3f / 封建)))
        :ARG1 (s3and / and :op1 (s3m / 贞操 :possessor (s3mw / 妇女)) :op2 (s3xy / 孝义))))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4d / 区分-02 :aspect habitual :mod (s4hui / 会) :mod (s4yi / 亦)
        :ARG1 (s4p / 牌坊 :mod (s4gp / 贞孝节烈))
        :ARG2 (s4cat / 牌坊 :ARG2-of (include-91 :ARG1 (s4and / and
            :op1 (s4k1 / 贞节) :op2 (s4k2 / 贞寿) :op3 (s4k3 / 贞烈) :op4 (s4k4 / 节孝) :op5 (s4k5 / 节烈) :op6 (s4k6 / 等)))))
    :ARG2 (s4bu / 不同-01 :aspect state :mod (s4jun / 均)
        :ARG1 (s4sj / 事迹 :mod (s4sh / 生平)
            :possessor (s4rs / 人士 :ARG1-of (s4bp / 表扬-01 :aspect state) :quant (s4mg / 每个)))))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5c / 存在-01 :aspect state :mod (s5j / 就) :mod (s5yj / 已经)
        :temporal (s5zao / 早 :op1 (s5qin / 秦代))
        :ARG1 (s5z / 制度 :mod (s5tb / 旌表) :mod (s5tg / 贞节)))
    :ARG2 (s5a / and
        :op1 (s5t / 追溯-02 :aspect performance :mod (s5ze / 则)
            :ARG0 (s5j2 / 记载-01 :aspect performance
                :ARG1 (s5p / 牌坊 :mod (s5g / 贞孝) :mod (s5h / 节烈))
                :mod (s5zu / 最) :mod (s5zz / 早))
            :ARG1 (s5ming / 明代))
        :op2 (s5d / 得到-01 :aspect performance :mod (s5yi / 亦)
            :ARG0 s5p
            :ARG1 (s5bz / 保证 :mod (s5fz / 法制))
            :temporal (s5nj / 年间 :op1 s5ming))))

# ::snt 6
# sentence level graph:
(s6a / 兴建-01 :aspect performance :mod (s6dz / 大肆)
    :ARG1 (s6p / 牌坊 :mod (s6g / 贞孝节烈))
    :temporal (s6m / 明清 :quant (二) :unit (代))
    :place (s6di / 地 :mod (s6ge / 各) :part-of (s6c / country :name (s6cn / name :op1 "中国"))))

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7j / 拨发-01 :aspect performance
        :ARG0 (s7d / government-organization :name (s7gn / name :op1 "政府") :mod (s7ds / 当局))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01 :aspect performance :ARG1 (s7p / 牌坊 :mod (s7g2 / 贞孝) :mod (s7n / 节烈)))
        :era (s7q / 清代))
    :ARG2 (s7o / 方法 :quant (一) :unit (种)
        :part-of (s7m / 方法 :quant (三) :unit (种)
            :mod (s7b / 表扬-01 :aspect habitual :ARG0 (s7c / 朝廷) :ARG1 (s7k / 旌表 :mod (s7kk / 贞节)))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-reason-91
    :ARG1 (s8s / 设立-01 :aspect performance
        :ARG0 (s8c / 当局 :era (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8d / 地 :mod (s8ge / 各) :part-of (s8co / country :name (s8cn / name :op1 "中国"))))
    :ARG2 (s8f / 达到-01 :polarity - :aspect state :temporal (s8zh / 最后)
        :ARG1 (s8x / 效果 :ARG1-of (s8zh2 / 彰显-01 :aspect state
            :ARG1 (s8and / and :op1 (s8sj / 守节-01 :aspect state) :op2 (s8sx / 守孝-00 :aspect state))))
        :cause (s8yx / 有限-01 :aspect state
            :ARG1 (s8sm / 数目 :possessor (s8yin / 银两
                :ARG1-of (s8bf / 拨发-01 :aspect performance
                    :purpose (s8jb / 建-01 :aspect performance :ARG1 (s8pai / 牌坊))))))))

# ::snt 9
# sentence level graph:
(s9e / 实行-01 :aspect habitual :mod (s9r / 仍)
    :ARG0 (s9g / government-organization :name (s9gn / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9t / 旌表 :mod (s9q / 贞节))
    :temporal (s9h / 后 :op1 (s9j / 建立-01 :aspect performance
        :ARG1 (s9z / country :name (s9n / name :op1 "中华民国")))))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10m / 遭到-01 :aspect performance :mod (s10jj / 即) :temporal (s10bj / 不久)
        :ARG0 (s10fs / 习惯 :mod (s10fg / 风俗)
            :ARG0-of (s10yq / 要求-02 :aspect habitual
                :ARG1 (s10f / 女性)
                :ARG2 (s10k / 恪守-01 :aspect habitual :ARG0 s10f :ARG1 (s10c / 贞节))))
        :ARG1 (s10cj / 冲击-01 :aspect performance
            :ARG0 (s10ky / 倡议-01 :aspect performance
                :ARG1 (s10and / and
                    :op1 (s10jf / 解放-01 :aspect performance :ARG1 s10f)
                    :op2 (s10pd / 平等-01 :aspect state :ARG1 (s10nm / 男女)))
                :ARG1-of (s10yy / 引发-01 :aspect performance :ARG0 (s10xw / 运动 :mod (s10xw2 / 新文化))))
            :ARG1 s10fs)))

# ::snt 11
# sentence level graph:
(s11e / 废除-01 :aspect performance
    :ARG0 (s11g / government-organization :name (s11gn / name :op1 "国民政府"))
    :ARG1 (s11t / 旌表 :mod (s11q / 贞节))
    :temporal (s11h / 后 :op1 (s11x / 执政-01 :aspect performance :ARG0 s11g)))

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12k / 考查-01 :aspect performance
        :ARG0 (s12gov / government-organization :name (s12gn / name :op1 "文物局")
            :place (s12cty / county :name (s12cn / name :op1 "衡阳县")
                :place (s12pv / province :name (s12pn / name :op1 "湖南省")
                    :place (s12ct / country :name (s12cu / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :op2 (s12f / 发现-01 :aspect performance :ARG0 s12gov
        :ARG1 (s12p / 牌坊 :quant (一) :unit (座) :mod (s12ls / 最后) :mod (s12gp / 贞孝) :mod (s12jl / 节烈)
            :ARG1-of (s12cz / 现存-01 :aspect state :place (s12cn2 / country :name (s12cn3 / name :op1 "中国")))
            :ARG1-of (s12kz / 考证-01 :aspect state :mod (s12ke / 可) :ARG1 (s12sj / 时间)))
        :temporal (s12yr / date-entity :year 2015)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13wz / 位于-01 :aspect state
        :ARG0 (s13p / 牌坊 :mod (s13zh / 这) :unit (座))
        :ARG1 (s13v / city-district :name (s13vn / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement :name (s13tn / name :op1 "台源" :op2 "镇")
                :part-of (s13c / county :mod (s13g / 该)))))
    :op2 (s13j / 建-01 :aspect performance
        :ARG0 (s13vl / 村民 :mod (s13dd / 当地))
        :ARG1 s13p
        :affectee (s13w / individual-person :name (s13wn / name :op1 "廖黄氏")
            :ARG1-of (s13id / identity-91 :aspect state
                :ARG2 (s13wd / 寡妇 :ARG0-of (s13sj / 守节-01 :aspect state))))
        :temporal (s13yr / date-entity :year 1921)))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14fa / 放上-01 :aspect performance
        :ARG1 (s14sf / 石匾)
        :place (s14sh / 上 :op1 (s14pb / 牌坊)))
    :op2 (s14ke / 刻有-01 :aspect state :mod (s14ze / 则)
        :ARG1 (s14sf2 / 上 :op1 s14sf)
        :ARG2 (s14zi / 字 :quant (四)
            :ARG1-of (s14tx / 题写-01 :aspect performance
                :ARG0 (s14xu / individual-person :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14hr / have-org-role-91
                        :ARG2 (s14ct / country :name (s14cn / name :op1 "中华民国"))
                        :ARG3 (s14zt / 总统 :mod (s14da / 大) :ord (s14od / ordinal-entity :value 2 :unit (任))))))
            :ARG1-of (s14id / identity-91 :aspect state
                :ARG2 (s14sv / string-entity :value "节励 松筠")))))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01 :aspect state :mod (s15lu / 略)
        :ARG1 (s15f / 形式 :mod (s15jz / 建筑))
        :cause (s15y / 因应-00 :aspect state :ARG1 (s15dq / 地区 :mod (s15ge / 各))))
    :ARG2 (s15a / and
        :op1 (s15i1 / identity-91 :aspect state :mod (s15yb / 一般)
            :ARG1 s15f
            :ARG2 (s15k / 形式 :mod (s15pl / 牌楼)))
        :op2 (s15i2 / identity-91 :aspect state :mod (s15zt / 则)
            :ARG1 (s15sh / 形式 :quant (少数))
            :ARG2 (s15mb / 形式 :mod (s15mu / 墓碑)))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91 :aspect state
        :ARG1 (s16zi / 字 :quant (四) :place (s16sm / 上面)
            :ARG1-of (s16cy / 常用-01 :aspect habitual))
        :ARG2 (s16l / and :op1 (s16n1 / 钦) :op2 (s16n2 / 旌) :op3 (s16n3 / 节) :op4 (s16n4 / 孝) :op5 (s16n5 / 等)))
    :op2 (s16or / or
        :op1 (s16j / 记载-01 :aspect habitual :mod (s16k / 可能)
            :place (s16xa / 下 :op1 (s16tx / thing :refer-number singular :refer-person 3rd))
            :ARG1 (s16ar / and
                :op1 (s16zl / 资料 :mod (s16jf / 节妇) :mod (s16xi / 相))
                :op2 (s16sj / 事迹 :mod (s16jf2 / 节妇))))
        :op2 (s16f / 附-01 :aspect performance
            :ARG1 (s16sh / 诗句 :mod (s16dl / 对联) :mod (s16xg / 相关))
            :place (s16cs / 侧 :quant (两)))))

# ::snt 17
# sentence level graph:
(s17m / 必须-01 :aspect state
    :ARG1 (s17g / 得到-01 :aspect performance
        :ARG0 (s17p / 牌坊 :mod (s17gj / 贞孝节烈))
        :ARG1 (s17z / 准许-01 :aspect performance
            :ARG0 (s17o / 官方)
            :ARG1 s17p
            :ARG2 (s17b / 兴建-01 :aspect performance :ARG1 s17p :mod (s17cn / 才能)))))

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01 :aspect habitual
        :ARG0 (s18off / 官 :mod (s18dfg / 地方))
        :ARG1 (s18pr / 程序 :topic (s18jz / 建造-01 :aspect performance)))
    :op2 (s18bg / 报告-01 :aspect performance
        :ARG0 s18off
        :ARG2 (s18dz / 督抚 :mod (s18zj / 直省))
        :temporal (s18hz / 后 :op1 (s18cz / 查访-01 :aspect performance :ARG0 s18off)))
    :op3 (s18sh / 上报-01 :aspect performance
        :ARG0 s18off
        :ARG2 (s18li / government-organization :name (s18lin / name :op1 "礼部"))
        :ARG1 (s18sm / 奏请-00 :aspect performance :ARG0 s18off :ARG1 (s18ft / 旌表))))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19yx / 允许-01 :aspect habitual
        :ARG0 (s19g / government-organization :name (s19gn / name :op1 "北洋" :op2 "政府"))
        :era (s19t / 时期 :mod s19g)
        :ARG1 (s19ar / and
            :op1 (s19ren / 人 :ARG1-of (s19bp / 褒扬-01 :aspect state))
            :op2 (s19jf / 家属)
            :op3 (s19tx / 同乡))
        :ARG2 (s19ab / and
            :op1 (s19jb / 建-01 :aspect habitual :ARG0 s19tx :ARG1 (s19fg / 坊) :affectee s19ren)
            :op2 (s19lb / 立-01 :aspect habitual :ARG0 s19tx :ARG1 (s19bei / 碑) :affectee s19ren)))
    :op2 (s19xc / 撰写-01 :aspect habitual :mod (s19yi / 亦) :mod (s19hu / 会) :mod (s19qin / 亲)
        :ARG0 (s19ofi / 官员 :mod (s19dfg2 / 地方))
        :ARG1 (s19by / 碑文)))

# ::snt 20
# sentence level graph:
(s20i / implicit-argument
    :example (s20w / 撰写-01 :aspect performance
        :ARG0 (s20hz / individual-person :name (s20hn / name :op1 "黄绶")
            :ARG1-of (s20hr / have-org-role-91
                :ARG2 (s20gv / government-organization :name (s20gn / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20cj / 检察长)))
        :ARG1 (s20by / 碑文)
        :affectee (s20nj / individual-person :name (s20nn / name :op1 "牛萧福贞")
            :ARG1-of (s20id / identity-91 :aspect state
                :ARG2 (s20cs / 寡妇 :ARG0-of (s20sd / 死-01 :aspect performance
                    :place (s20cd / 成都) :manner (s20cx / 惨)))))
        :era (s20ea / 民国 :quant (十三) :unit (年))
        :temporal (s20yy / 月 :quant (十一))))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21ex / exist-91 :aspect state
        :ARG1 (s21i / 内 :op1 (s21lr / local-region :name (s21ln / name :op1 "台金" :op2 "地区")))
        :ARG2 (s21b / 牌坊 :quant (至少 :op1 10) :unit (座) :mod (s21g1 / 贞孝) :mod (s21g2 / 节烈)))
    :op2 (s21l / 列为-01 :aspect performance :mod (s21gg / 更)
        :ARG1 (s21j / work-of-art :name (s21jn / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :part-of s21b
            :ARG0-of (s21wz / 位于-01 :aspect state
                :ARG1 (s21c / county :name (s21cn / name :op1 "金门" :op2 "县"))))
        :ARG2 (s21gu / 古迹 :mod (s21gd / 国定))))

# ::snt 22
# sentence level graph:
(s22bh / 包括-01 :aspect state
    :ARG0 (s22p / 牌坊 :mod (s22o / 其他) :mod (s22yn / 有名) :mod (s22g / 贞孝) :mod (s22jl / 节烈))
    :ARG1 (s22and / and
        :op1 (s22a / work-of-art :name (s22an / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22wa / 位于-01 :aspect state
                :ARG1 (s22cd / city-district :name (s22cdn / name :op1 "大甲区")
                    :part-of (s22c / city :name (s22cn / name :op1 "台中市")))))
        :op2 (s22b / work-of-art :name (s22bn / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22wb / 位于-01 :aspect state
                :ARG1 (s22in / 内 :op1 (s22pk / park :name (s22pn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :place (s22tp / city :name (s22tpn / name :op1 "台北市")))))))

# ::snt 23
# sentence level graph:
(s23a / 据-02 :aspect state
    :ARG1 (s23bd / 报道-01 :aspect performance
        :ARG0 (s23nw / newspaper :name (s23nn / name :op1 "厦门" :op2 "晚报"))
        :temporal (s23yr / date-entity :year 2013)
        :ARG1 (s23and / and
            :op1 (s23ex / exist-91 :aspect state :temporal (s23xx / 现在) :mod (s23hai / 还)
                :ARG1 (s23xm / 内 :op1 (s23xmc / city :name (s23xn / name :op1 "厦门市")
                    :place (s23fj / province :name (s23fn / name :op1 "福建省"))))
                :ARG2 (s23b / 牌坊 :quant (总共 :op1 11) :unit (座) :mod (s23g / 贞孝) :mod (s23h / 节烈)))
            :op2 (s23ex2 / exist-91 :aspect state :mod (s23ze / 则)
                :ARG1 (s23hu / province :name (s23hun / name :op1 "湖南省"))
                :ARG2 (s23wd / 牌坊 :quant (至少 :op1 1) :unit (座))))))

# ::snt 24
# sentence level graph:
(s24a / 认为-01 :aspect state :mod (s24pu / 普遍)
    :ARG0 (s24p / 社会 :era (s24m / 现代))
    :ARG1 (s24i / identity-91 :aspect state
        :ARG1 (s24b / 束缚-01 :aspect state
            :ARG0 (s24ct / 牌坊 :mod (s24gd / 贞节))
            :ARG1 (s24zy / 自由 :possessor (s24nz / 女子)))
        :ARG2 (s24zao / 糟粕 :possessor (s24sh / 社会 :mod (s24fj / 封建)))))

# ::snt 25
# sentence level graph:
(s25a / 认为-01 :aspect state :mod (s25yi / 亦)
    :ARG0 (s25xz / 学者 :quant (有) :mod (s25xd / 现代))
    :ARG1 (s25and / and
        :op1 (s25i / identity-91 :aspect state :mod (s25qs / 其实)
            :ARG1 (s25pa / 牌坊 :mod (s25gt / 贞节))
            :ARG2 (s25gj / 工具 :purpose (s25xy / 炫耀-01 :aspect performance
                :ARG0 (s25r / 人家 :mod (s25dh / 大户) :ARG1-of (s25fy / 富有-01 :aspect state))
                :ARG1 (s25dw / 地位 :mod (s25xh / 显赫) :possessor s25r))))
        :op2 (s25jx / 进行-01 :aspect performance :polarity - :mod (s25bing / 并) :mod (s25zz / 真正)
            :ARG0 s25r
            :ARG1 (s25gh / 关怀-01 :aspect state :ARG0 s25r
                :ARG1 (s25fn / 妇女 :ARG0-of (s25sh / 守节-01 :aspect state)))))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
               (present-reference :overlap s1i2)
               (present-reference :overlap s2i)
               (present-reference :overlap s2y)
               (present-reference :overlap s3i)
               (present-reference :overlap s3k)
               (present-reference :overlap s3q)
               (present-reference :overlap s3z)
               (document-creation-time :before s3kz)
               (present-reference :overlap s4d)
               (present-reference :overlap s4bu)
               (document-creation-time :before s5c)
               (s5c :overlap s5t)
               (s5c :overlap s5j2)
               (s5c :overlap s5d)
               (document-creation-time :before s6a)
               (document-creation-time :before s7a)
               (s7a :overlap s7j)
               (s7a :overlap s7x)
               (s7a :overlap s7b)
               (document-creation-time :before s8s)
               (s8s :overlap s8f)
               (s8s :overlap s8zh2)
               (s8s :overlap s8sj)
               (s8s :overlap s8sx)
               (s8s :overlap s8yx)
               (s8s :overlap s8bf)
               (s8s :overlap s8jb)
               (document-creation-time :before s9e)
               (s9e :overlap s9j)
               (document-creation-time :before s10m)
               (s10m :overlap s10yq)
               (s10m :overlap s10k)
               (s10m :overlap s10cj)
               (s10m :overlap s10ky)
               (s10m :overlap s10jf)
               (s10m :overlap s10pd)
               (s10m :overlap s10yy)
               (document-creation-time :before s11e)
               (s11e :overlap s11x)
               (document-creation-time :before s12yr)
               (s12yr :overlap s12f)
               (s12f :overlap s12k)
               (s12f :overlap s12cz)
               (s12f :overlap s12kz)
               (present-reference :overlap s13wz)
               (document-creation-time :before s13yr)
               (s13yr :overlap s13j)
               (present-reference :overlap s13id)
               (present-reference :overlap s13sj)
               (document-creation-time :before s14fa)
               (s14fa :overlap s14ke)
               (s14fa :overlap s14tx)
               (present-reference :overlap s14id)
               (present-reference :overlap s15d)
               (present-reference :overlap s15y)
               (present-reference :overlap s15i1)
               (present-reference :overlap s15i2)
               (present-reference :overlap s16i)
               (present-reference :overlap s16cy)
               (present-reference :overlap s16j)
               (present-reference :overlap s16f)
               (present-reference :overlap s17m)
               (present-reference :overlap s17g)
               (present-reference :overlap s17z)
               (present-reference :overlap s17b)
               (present-reference :overlap s18k)
               (document-creation-time :before s18bg)
               (s18bg :overlap s18cz)
               (s18bg :overlap s18sh)
               (s18bg :overlap s18sm)
               (present-reference :overlap s19yx)
               (present-reference :overlap s19jb)
               (present-reference :overlap s19lb)
               (present-reference :overlap s19xc)
               (document-creation-time :before s20w)
               (s20w :overlap s20sd)
               (s20w :overlap s20id)
               (present-reference :overlap s21ex)
               (present-reference :overlap s21wz)
               (document-creation-time :before s21l)
               (present-reference :overlap s22bh)
               (present-reference :overlap s22wa)
               (present-reference :overlap s22wb)
               (document-creation-time :before s23yr)
               (s23yr :overlap s23bd)
               (present-reference :overlap s23a)
               (present-reference :overlap s23ex)
               (present-reference :overlap s23ex2)
               (present-reference :overlap s24a)
               (present-reference :overlap s24i)
               (present-reference :overlap s24b)
               (present-reference :overlap s25a)
               (present-reference :overlap s25i)
               (document-creation-time :before s25xy)
               (s25xy :overlap s25jx)
               (present-reference :overlap s25gh)
               (present-reference :overlap s25sh))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2y)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3kz)
            (author :full-affirmative s3q)
            (author :full-affirmative s3z)
            (author :full-affirmative s4d)
            (author :full-affirmative s4bu)
            (author :full-affirmative s5c)
            (author :full-affirmative s5t)
            (author :full-affirmative s5j2)
            (author :full-affirmative s5d)
            (author :full-affirmative s6a)
            (author :full-affirmative s7a)
            (author :full-affirmative s7j)
            (author :full-affirmative s7x)
            (author :full-affirmative s7b)
            (author :full-affirmative s8s)
            (author :full-negative s8f)
            (author :full-affirmative s8zh2)
            (author :full-affirmative s8sj)
            (author :full-affirmative s8sx)
            (author :full-affirmative s8yx)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8jb)
            (author :full-affirmative s9e)
            (author :full-affirmative s9j)
            (author :full-affirmative s10m)
            (author :full-affirmative s10yq)
            (author :full-affirmative s10k)
            (author :full-affirmative s10cj)
            (author :full-affirmative s10ky)
            (author :full-affirmative s10jf)
            (author :full-affirmative s10pd)
            (author :full-affirmative s10yy)
            (author :full-affirmative s11e)
            (author :full-affirmative s11x)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12cz)
            (author :neutral-affirmative s12kz)
            (author :full-affirmative s13wz)
            (author :full-affirmative s13j)
            (author :full-affirmative s13id)
            (author :full-affirmative s13sj)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14ke)
            (author :full-affirmative s14tx)
            (author :full-affirmative s14id)
            (author :full-affirmative s15d)
            (author :full-affirmative s15y)
            (author :full-affirmative s15i1)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :full-affirmative s16cy)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16f)
            (author :full-affirmative s17m)
            (author :full-affirmative s17g)
            (author :full-affirmative s17z)
            (author :full-affirmative s17b)
            (s17m :unspecified s17g)
            (author :full-affirmative s18k)
            (author :full-affirmative s18bg)
            (author :full-affirmative s18cz)
            (author :full-affirmative s18sh)
            (author :full-affirmative s18sm)
            (author :full-affirmative s19yx)
            (author :full-affirmative s19jb)
            (author :full-affirmative s19lb)
            (author :full-affirmative s19xc)
            (author :full-affirmative s20w)
            (author :full-affirmative s20sd)
            (author :full-affirmative s20id)
            (author :full-affirmative s21ex)
            (author :full-affirmative s21l)
            (author :full-affirmative s21wz)
            (author :full-affirmative s22bh)
            (author :full-affirmative s22wa)
            (author :full-affirmative s22wb)
            (author :full-affirmative s23a)
            (author :full-affirmative s23bd)
            (author :full-affirmative s23ex)
            (author :full-affirmative s23ex2)
            (author :full-affirmative s24a)
            (author :full-affirmative s24i)
            (author :full-affirmative s24b)
            (author :full-affirmative s25a)
            (author :full-affirmative s25i)
            (author :full-affirmative s25xy)
            (author :full-negative s25jx)
            (author :full-affirmative s25gh)
            (author :full-affirmative s25sh))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8pai)
            (s12p :same-entity s13p)
            (s13p :same-entity s14pb)
            (s1co :same-entity s2co)
            (s2co :same-entity s3co)
            (s3co :same-entity s6c)
            (s6c :same-entity s8co)
            (s9g :same-entity s19g)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; 牌坊 :quant 1; and :op2 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 产物 :place country
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 制度 :mod 旌表; 旌表; 旌表 :mod 贞节
  you have, the gold does not: identity-91 :aspect state; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :mod 旌表-00; 旌表-00
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝 ... (2 more)
  you have, the gold does not: have-reason-91; have-reason-91 :aspect state; have-reason-91 :ARG1 identity-91; identity-91 :aspect state; identity-91 :mod 则; 则; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 女性; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性 ... (8 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦 ... (13 more)
  you have, the gold does not: have-reason-91; have-reason-91 :aspect state; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :aspect performance; 区分-02 :mod 亦; 区分-02 :mod 会; 会; 区分-02 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 区分-02 :ARG2 and; and :op1 牌坊 ... (28 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈 ... (13 more)
  you have, the gold does not: but-91 :aspect state; but-91 :ARG1 存在-01; 存在-01 :mod 就; 就; 存在-01 :ARG1 制度; 制度 :mod 旌表-00; 旌表-00; 存在-01 :temporal 早于-00; 早于-00; 早于-00 :op1 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :mod 则 ... (22 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆
  you have, the gold does not: 兴建-01 :mod 大肆; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :era 明清; 明清 :quant None; None; 明清 :unit None; None; 兴建-01 :place 地; 地; 地 :mod 各; 各 ... (1 more)
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三" ... (3 more)
  you have, the gold does not: identity-91 :aspect state; 拨发-01 :aspect performance; 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; identity-91 :ARG2 方法; 方法 :quant None; None; 方法 :mod 其中; 方法 :part 方法 ... (7 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01 :place country; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01 :ARG0 数目; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01; 建-01; 建-01 :ARG1 牌坊 ... (16 more)
  you have, the gold does not: have-reason-91; have-reason-91 :aspect state; have-reason-91 :ARG1 设立-01; 设立-01 :temporal 最后; 设立-01 :place 地; 地 :mod 各; country :part 地; have-reason-91 :ARG2 达-01; 达-01; 达-01 :polarity -; 达-01 :aspect state; 达-01 :ARG1 效果; 效果 :mod 彰显-01; 达-01 :cause 有限-01 ... (1 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: consecutive; consecutive :op1 建立-01; 建立-01 :ARG1 country; consecutive :op2 实行-01; 实行-01 :aspect performance; 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :ARG1 贞节 ... (2 more)
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 风俗; 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; and; and :op1 平等-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 冲击-01; 冲击-01 :ARG1 风俗; 风俗 :mod 习惯; 要求-02 :ARG1 风俗; 要求-02 :aspect state; 恪守-01 :ARG0 女性; 冲击-01 :cause 引发-01; 引发-01 :ARG1 倡议-01; and :op2 平等-01; 冲击-01 :temporal 不久; 冲击-01 :mod 即; 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: consecutive; consecutive :op1 执政-01; 执政-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; consecutive :op2 废除-01; 废除-01 :ARG0 government-organization; 废除-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :ARG1 贞节; consecutive :temporal 后; 后 :op1 执政-01
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op1 "中华"; name :op2 "人民"; name :op3 "共和国"; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG1 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (19 more)
  you have, the gold does not: 发现-01 :aspect performance; name :op1 "文物局"; government-organization :place county; county; county :name name; name; name :op1 "衡阳县"; county :place province; province; province :name name; name; name :op1 "湖南省"; province :place country; country ... (29 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county :name name; name :op1 "县"; county :quant 该 ... (8 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :quant 1; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "台源"; name :op2 "镇"; name :op3 "柳树"; name :op4 "村"; county :part city-district; county :mod 该; and :op2 建-01; 村民 :mod None ... (13 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 放上-01 :place 牌坊; 牌坊 :direction 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state; 刻-01 :ARG1 四字 ... (5 more)
  you have, the gold does not: 放上-01 :place 上; 上 :op1 牌坊; and :op2 刻有-01; 刻有-01; 刻有-01 :aspect state; 刻有-01 :mod 则; 则; 刻有-01 :ARG1 石匾; 石匾 :place 上; 上; 上 :op1 石匾; 刻有-01 :ARG2 字; 字; 字 :quant None ... (18 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; contrast-01 :ARG2 and-contrast ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :aspect state; 不同-01 :ARG1 形式; 不同-01 :mod 略有; 不同-01 :cause 因应-00; 因应-00; 因应-00 :ARG0 形式; 因应-00 :ARG1 地区; 地区 :quant None; None; but-91 :ARG2 and; and ... (10 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (23 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :mod 等; 等; 字 :quant None; None; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :mod 可能 ... (18 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须
  you have, the gold does not: have-condition-91; have-condition-91 :aspect state; have-condition-91 :mod 必须; have-condition-91 :ARG1 兴建-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00 ... (4 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect performance; 建造-01 :ARG1 牌坊; 牌坊; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :aspect performance; 查访-00 :ARG0 官; consecutive :op3 上报-01; 上报-01 :ARG0 官 ... (4 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG0 政府; 政府; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state ... (20 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :aspect habitual; 允许-01 :ARG0 government-organization; name :op1 "政府"; 允许-01 :era 时期; 时期; 时期 :mod government-organization; government-organization; government-organization :name name; name; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :aspect performance ... (19 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; individual-person :mod 寡妇; individual-person :place city ... (4 more)
  you have, the gold does not: implicit-argument; implicit-argument :example 撰写-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :aspect state; identity-91 :ARG2 寡妇; 惨死-01 :ARG1 寡妇; 惨死-01 :aspect performance ... (6 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name ... (6 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 内; 内 :op1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; 牌坊 :quant None; None; None :op1 10; and :op2 列为-01; 列为-01 :aspect state; 列为-01 :mod 更 ... (7 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊; 节孝坊; 节孝坊 :mod individual-person; individual-person; individual-person :name name ... (3 more)
  you have, the gold does not: have-example-91 :aspect state; and :op1 坊; 坊; 坊 :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 坊; 位于-01; 位于-01 :aspect state; 位于-01 :ARG2 city-district; city-district; city-district :name name; city :part city-district; and :op2 坊; 坊 ... (11 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 总共; 总共; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state ... (13 more)
  you have, the gold does not: 据-02; 据-02 :aspect performance; 据-02 :ARG1 报道-01; 报道-01; 报道-01 :aspect performance; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :ARG1 内 ... (14 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 束缚-01 :aspect state; 自由 :possessor 女子; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; and-contrast :ARG2 关怀-01; 关怀-01; 关怀-01 :ARG1 妇女; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 关怀-01 :mod 真正 ... (5 more)
  you have, the gold does not: 学者 :quant None; None; 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 富有-01 :ARG1 人家; 富有-01; 富有-01 :aspect state ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)) ... (122 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (present-reference :overlap 看重-01(s3)); (document-creation-time :before have-reason-91(s3)); (author :full-affirmative have-reason-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (present-reference :overlap have-reason-91(s4)); (present-reference :overlap 区分-02(s4)); (author :full-affirmative have-reason-91(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative have-mod-91(s4)); (author :full-affirmative 表扬-01(s4)); (author :full-affirmative 不同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (author :full-affirmative 记载-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)) ... (39 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 牌坊 :unit 种; 种; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant None; None; 牌坊 :unit None; None; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; 衍生-01 :cause 制度; 制度 :mod 贞节; 产物 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝 ... (3 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 表扬-01 :aspect habitual; 行为 :mod 守节-01; 守节-01; 守节-01 :aspect state; 守节-01 :ARG0 女性; 行为 :mod 守孝-00; 守孝-00; 守孝-00 :aspect state ... (8 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 表扬-01 :aspect performance; 人士 :quant 每 ... (6 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :aspect habitual; 区分-02 :mod 会; 会; 区分-02 :mod 亦; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; None :ARG2 牌坊; None; None :ARG1 and; and :op6 等; 等 ... (9 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (7 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :mod 就; 就; 存在-01 :temporal 早; 早 :op1 秦代; 存在-01 :ARG1 制度; 制度 :mod 旌表; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :mod 则; 则; 追溯-02 :ARG0 记载-01; 记载-01 ... (15 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 明清 :quant 二; 二; 明清 :unit 代; 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆
  you have, the gold does not: 兴建-01 :mod 大肆; 明清 :quant None; None; 明清 :unit None; None; 兴建-01 :place 地; 地; 地 :mod 各; 各; country :part 地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"; 方法 :purpose 表扬-01; 表扬-01 :aspect performance; identity-91 :era 清代
  you have, the gold does not: 拨发-01 :aspect performance; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :era 清代; identity-91 :ARG2 方法; 方法 :quant None; None; 方法 :unit None; None; 方法 :part 方法; 方法; 方法 :quant None ... (5 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01 :place country; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 :mod 彰显-01 ... (6 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 设立-01 :place 地; 地 :mod 各; country :part 地; have-reason-91 :ARG2 达到-01; 达到-01 :aspect state; 达到-01 :temporal 最后; 彰显-01 :ARG1 效果; 彰显-01 :aspect state; and :op1 守节-01; 守节-01; 守节-01 :aspect state; and :op2 守孝-00 ... (6 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :aspect habitual; 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :cause and; 女性; 引发-01 :ARG1 解放-01; and :op2 倡议-01; and; and :op1 平等-01; but-91 :temporal 不久
  you have, the gold does not: but-91 :ARG1 遭到-01; 遭到-01 :mod 即; 即; 遭到-01 :temporal 不久; 要求-02 :ARG0 习惯; 要求-02 :aspect habitual; 恪守-01 :aspect habitual; 恪守-01 :ARG0 女性; 冲击-01 :ARG0 倡议-01; and :op2 平等-01; 引发-01 :ARG1 倡议-01
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :unit 座; 座 ... (8 more)
  you have, the gold does not: consecutive; consecutive :op1 考查-01; 考查-01; 考查-01 :aspect performance; 考查-01 :ARG0 government-organization; name :op1 "文物局"; government-organization :place county; county; county :name name; name; name :op1 "衡阳县"; county :place province; province; province :name name ... (27 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 牌坊 :unit 座; 座; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county :name name ... (8 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :unit None; None; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part city-district; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇" ... (15 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 放上-01 :place 牌坊; 牌坊 :direction 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state ... (7 more)
  you have, the gold does not: 放上-01 :place 上; 上 :op1 牌坊; and :op2 刻有-01; 刻有-01; 刻有-01 :aspect state; 刻有-01 :mod 则; 则; 刻有-01 :ARG1 上; 上; 上 :op1 石匾; 刻有-01 :ARG2 字; 字; 字 :quant None; None ... (18 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :aspect state; 不同-01 :mod 略; 略; 不同-01 :ARG1 形式; 不同-01 :cause 因应-00; 因应-00; 因应-00 :aspect state; 因应-00 :ARG1 地区; 地区 :mod 各; but-91 :ARG2 and; and ... (10 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :mod 大; 大; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or ... (17 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant None; None; 字 :place 上面; identity-91 :ARG2 and; and :op1 钦; 钦; and :op2 旌; 旌; and :op3 节; 节; and :op4 孝; 孝; and :op5 等 ... (27 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须
  you have, the gold does not: 必须-01; 必须-01 :aspect state; 必须-01 :ARG1 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 上报-01 :mod 在; 在
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect habitual; 程序 :topic 建造-01; 建造-01; 建造-01 :aspect performance; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG1 奏请-00; 奏请-00 :ARG0 官
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG0 政府; 政府; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人 ... (20 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :aspect habitual; 允许-01 :ARG0 government-organization; 允许-01 :era 时期; 时期; 时期 :mod government-organization; 褒扬-01 :aspect state; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :aspect habitual; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊 ... (16 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇 ... (11 more)
  you have, the gold does not: implicit-argument; implicit-argument :example 撰写-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :aspect state; identity-91 :ARG2 寡妇; 死-01 :ARG0 寡妇; 死-01 ... (14 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :unit 座; 座; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊 ... (3 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 内; 内 :op1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; 牌坊 :quant None; None; None :op1 10; 牌坊 :unit None; None; 牌坊 :part work-of-art ... (9 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (8 more)
  you have, the gold does not: and :op1 work-of-art; work-of-art; work-of-art :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 work-of-art; 位于-01; 位于-01 :aspect state; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; and :op2 work-of-art; work-of-art; work-of-art :name name ... (11 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :quant 11; 牌坊 :unit 座; 座; 牌坊 :mod 总共; 总共 ... (18 more)
  you have, the gold does not: 据-02; 据-02 :aspect state; 据-02 :ARG1 报道-01; 报道-01; 报道-01 :aspect performance; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; 报道-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :aspect state ... (23 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 社会 :mod 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: 社会 :era 现代; 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 束缚-01 :aspect state; 自由 :possessor 女子; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 关怀-01 :mod 真正; 关怀-01 :aspect process ... (3 more)
  you have, the gold does not: 学者 :quant None; None; 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 富有-01 :ARG1 人家; 富有-01; 富有-01 :aspect state ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)) ... (111 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (present-reference :overlap identity-91(s3)); (present-reference :overlap 表扬-01(s3)); (present-reference :overlap 守节-01(s3)); (present-reference :overlap 守孝-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (present-reference :overlap 区分-02(s4)); (present-reference :overlap 不同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :overlap 追溯-02(s5)); (存在-01(s5) :overlap 记载-01(s5)); (存在-01(s5) :overlap 得到-01(s5)); (author :full-affirmative 记载-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)) ... (117 more)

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
