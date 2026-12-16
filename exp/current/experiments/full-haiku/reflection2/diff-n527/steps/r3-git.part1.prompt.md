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
- 当 X 时 / 在 X 时 / X 时 / X 同时 → :temporal X directly on the main event (no 时, 同时 or 当 node). 之后 / 随即 / 最终 / 最后 / 当晚 alone → :temporal with THAT word: :temporal (最终), :temporal (随即), :temporal (最后). Never replace them with 之后, and never also add :mod (最终).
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
- Narrated plots (doc 18): link each sentence's main event to the previous sentence's main event as (previous-main :after current-main), e.g. (s3x :after s4x). That is the form the gold and the guidelines use. Never write the reversed (current :before previous), which scores nothing. Give (document-creation-time :before e) only to the first event of the plot and to events that start a new section (e.g. 'in the Conan ending').
- A title token written after a character's name belongs to the name: 阿笠 博士 → name "阿笠" "博士"; 熊田 巡警 → "熊田" "巡警"; 三井 镇长 → "三井" "镇长". No :mod or have-org-role-91 for these. Split names only at the spaces: 箍 山彻 → "箍" "山彻", never "箍山" "彻".
- have-91 takes only :ARG1 (possessor) and :ARG2 (possessum); never :possessor / :possessum inside it. 事件 有 两个 犯人 (an event has culprits) → (exist-91 :ARG1 (事件) :ARG2 (犯人 :quant 2 :unit (个))).
- Game mechanics: events embedded under 让-02 / 需要-02 / 能 (沟通, 移动, 调查, 检查, 选择, 放置, 出示) are :aspect performance, not activity or process. Only events named as the purpose of a command or a game type, such as (指令 :purpose (对话-01)) or (游戏 :topic (拆除-01)), are process. Senses: 抢 到手 → 抢-04; 下跌 至 X → (下跌-02 :ARG1 X); 破解 / 解破 案件 → 破解-01; 捡回来 → 捡回-01.
- Doc 18 again: run 1 opened with a preface, run 2 wrote nearly every non-root node bare and wrote `:ARG1-of? ` / `:purpose? `, and both runs pointed coref triples at variables that do not exist (s4s, s24, s32jn, s48w) or at a node itself. Before writing the coref list, copy each variable from the finished graphs. Chain every mention of each named character (柯南, 金田一, 日冲 龙平 …) across sentences.

## Edits so far (most recent last)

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
- applied modify: Doc 18 gold used single-argument but-91 for sentence-initial 但; runs used :ARG2 or a filler
- applied modify: Both runs read the old line as 'write 之后' for 最终/随即; runs also wrote 时/同时/当 nodes
- applied add: Run 2 chained with reversed :before triples and lost them all; run 1 gave only dct links
- applied add: Doc 18: runs put titles outside the name and moved token boundaries
- applied add: Run 1 invented have-91 :possessor/:possessum; gold used exist-91
- applied modify: Doc 18 gold used identity-91 for 形式 X; runs wrote :mod/:topic
- applied add: Doc 18: runs gave activity/process to embedded mechanics events and wrote 下降, 解破-00, 抢-01, 捡-01
- applied add: Structural losses and undefined coref variables repeated in doc 18

The practice material is given to you in 11 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0008)

The document, one sentence per line: the sentence number, a tab, its words.

1	3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 1853 年 2 月 21 日 获得 授权 ， 于 1854 至 1889 年 间 生产 的 一种 金币 。
2	硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草 组成 的 花环 。
3	1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 分币 。
4	两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。
5	部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。
6	朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 是 别具一格 。
7	金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。
8	虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷入 动荡 后 ， 3 美元 金币 基本上 在 东部 的 商品 交易 中 难得 一见 ， 并且 此后 再也 没有 出现 过 大范围 流通 。
9	3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。
10	这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1870-S 版 ， 确认 存在 的 仅有 一枚 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / 金币
            :mod (s1m / monetary-quantity :quant 3 :unit (s1u / 美元))
            :ARG1-of (s1d / 设计-01
                :ARG0 (s1p / individual-person
                    :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                    :ARG1-of (s1h / have-org-role-91
                        :ARG2 (s1o / government-organization :name (s1on / name :op1 "美国" :op2 "铸币局"))
                        :ARG3 (s1r / 雕刻师 :mod (s1f / 首席))))
                :aspect performance))
        :ARG2 (s1k / 金币 :quant 1 :unit (s1g / 种)
            :ARG1-of (s1pr / 生产-01
                :duration (s1t / 间 :op1 (s1y1 / date-entity :year 1854) :op2 (s1y2 / date-entity :year 1889))
                :aspect performance))
        :aspect state)
    :op2 (s1ac / 获得-01
        :ARG1 (s1au / 授权-01 :ARG1 s1c :aspect performance)
        :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2c / 硬币 :part (s2f / 正面))
        :ARG2 (s2h / 头像
            :ARG1-of (s2w / 头戴-01
                :ARG0 (s2l / 女神 :mod (s2z / 自由))
                :ARG1 (s2t / 头饰 :possessor (s2q / 公主 :mod (s2y / 原住民 :mod (s2am / 美洲))))
                :aspect state))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2m / 中间 :part-of (s2b / 背面))
        :ARG2 (s2and / and :op1 (s2v / 面值) :op2 (s2nyr / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2zz / 周围 :op1 s2m)
        :ARG2 (s2hh / 花环
            :material (s2mt / and :op1 (s2c1 / 玉米) :op2 (s2c2 / 小麦) :op3 (s2c3 / 棉花) :op4 (s2c4 / 烟草)))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3co / 硬币
            :material (s3sz / 银质)
            :mod (s3mq / monetary-quantity :quant 3 :unit (s3u / 美分)))
        :aspect performance)
    :temporal (s3y / date-entity :year 1851)
    :purpose (s3nd / 需要-02
        :ARG0 (s3pp / 人们)
        :ARG2 (s3sy / 使用-01
            :ARG0 s3pp
            :ARG1 (s3ff / 分币
                :material (s3tz / 铜质)
                :ARG1-of (s3bu / 不得人心-01 :degree intensifier :aspect state))
            :aspect performance)
        :temporal (s3bb / 购买-01
            :ARG0 s3pp
            :ARG1 (s3st / 邮票 :mod (s3sm / monetary-quantity :quant 3 :unit (s3su / 美分)))
            :mod (s3jh / 今后)
            :aspect habitual)
        :mod (s3zai / 再)
        :polarity -
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization :name (s4n / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4e / 发行-01
                :ARG1 (s4cc / 金币 :mod (s4m / monetary-quantity :quant 3 :unit (s4u / 美元)))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后 :op1 (s4y / temporal-quantity :quant (s4q / 两) :unit (s4yr / 年)))
    :mod (s4z / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5j / 认为-01
    :ARG0 (s5s / 来源 :quant (s5bf / 部分))
    :ARG1 (s5g / 金币 :mod (s5zh / 这) :unit (s5z / 种)
        :purpose (s5f / 方便-01
            :ARG1 (s5r / 人们)
            :ARG2 (s5b / 购买-01
                :ARG0 s5r
                :ARG1 (s5st / 邮票)
                :mod (s5dl / 大量)
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6t / 想-04
    :ARG0 (s6p / individual-person :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6m / 办法 :quant (s6duo / 多种)
        :purpose (s6e / 确保-01
            :ARG1 (s6y / 有-03
                :ARG0 (s6a / and
                    :op1 (s6nc / 新币)
                    :op2 (s6jj / 金币 :mod (s6mq / monetary-quantity :quant 2.5 :unit (s6u2 / 美元))))
                :ARG1 (s6r / 区别 :mod (s6sx / 显著))
                :aspect state)
            :aspect performance)
        :example (s6ex / and
            :op1 (s6bp / 薄-01
                :ARG1 (s6pb / 坯饼 :ARG1-of (s6cy / 采用-01 :ARG0 s6p :aspect performance))
                :mod (s6geng / 更)
                :aspect state)
            :op2 (s6bl / 别具一格-01
                :ARG1 (s6tu / 图案 :ARG1-of (s6sj / 设计-01 :ARG0 s6p :aspect performance))
                :mod (s6ye / 也)
                :aspect state)))
    :temporal (s6d / 设计-01
        :ARG0 s6p
        :ARG1 (s6g / 金币)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7p / 出产-01
        :ARG1 (s7mm / 金币 :quant (s7mt / more-than :op1 100000) :unit (s7mei / 枚))
        :temporal (s7y / 年
            :ord (s7od / ordinal-entity :value 1)
            :temporal (s7hou / 后 :op1 (s7tc / 投产-01 :ARG1 (s7gc / 金币) :aspect performance)))
        :aspect performance)
    :ARG2 (s7lx / 有限-01
        :ARG1 (s7d / 程度 :topic (s7l / 流通-01 :ARG0 s7gc :aspect state))
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :ARG0 (s8r / 地区 :quant (s8bf / 部分)
                :part-of (s8w / 西岸 :part-of (s8us / country :name (s8un / name :op1 "美国"))))
            :ARG1 (s8p / 纸币)
            :polarity -
            :aspect state)
        :op2 (s8sy / 使用-01
            :ARG0 s8r
            :ARG1 (s8and2 / and :op1 (s8jb / 金币) :op2 (s8yb / 银币))
            :mod (s8zh / 只能)
            :aspect performance))
    :ARG2 (s8c / and
        :op1 (s8bt / 不同-01
            :ARG1 (s8qk / 情况 :possessor (s8dong / 东部))
            :degree intensifier
            :aspect state)
        :op2 (s8rr / 难得一见-01
            :ARG1 (s8cc / 金币 :mod (s8mq / monetary-quantity :quant 3 :unit (s8u / 美元)))
            :place (s8zhong / 中 :op1 (s8jy / 交易 :mod (s8sp / 商品) :place s8dong))
            :temporal (s8hou / 后 :op1 (s8lu / 陷入-01
                :ARG0 (s8jj / 经济)
                :ARG1 (s8dd / 动荡)
                :cause (s8bj / 爆发-01 :ARG1 (s8nz / 内战))
                :aspect performance))
            :mod (s8jb2 / 基本上)
            :mod (s8te / 特别)
            :aspect state)
        :op3 (s8cx / 出现-01
            :ARG1 (s8lx2 / 流通-01 :mod (s8dfw / 大范围))
            :polarity -
            :temporal (s8gh / 此后)
            :mod (s8zai2 / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG1 (s9c / 金币 :mod (s9m / monetary-quantity :quant 3 :unit (s9u / 美元)))
        :temporal (s9y / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization :name (s9gn / name :op1 "国会"))
        :ARG1 (s9q / 授权-01
            :ARG1 (s9fa / 发行-01 :ARG1 s9c :aspect performance)
            :aspect performance)
        :temporal (s9ci / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10e / 存在-01
        :ARG0 (s10h / 硬币 :mod (s10zh / 这) :unit (s10z / 种))
        :ARG1 (s10v / 版本 :quant (s10duo / 多种) :mod (s10ny / 年份))
        :aspect state)
    :op2 (s10b / but-91
        :ARG1 (s10sh / 少-01
            :ARG1 (s10zt / 铸造量 :possessor (s10v2 / 版本 :quant (s10xu / 许多)))
            :mod (s10du / 都)
            :degree intensifier
            :aspect state)
        :ARG2 (s10i / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (have-degree-91
                    :ARG2 (s10rr / 罕见-01 :aspect state)
                    :ARG3 (s10zu / 最)
                    :aspect state))
            :ARG2 (s10d / 版 :name (s10n / name :op1 "1870-S")
                :ARG1-of (s10dd / 打造-01
                    :ARG0 (s10o / government-organization
                        :name (s10on / name :op1 "铸币局")
                        :place (s10c / city :name (s10cn / name :op1 "旧金山")))
                    :temporal (s10yr / date-entity :year 1870)
                    :aspect performance))
            :mod (s10hs / 还是)
            :aspect state))
    :op3 (s10k / 确认-01
        :ARG1 (s10ex / 存在-01
            :ARG1 (s10e2 / 硬币 :quant 1 :unit (s10mei / 枚) :mod (s10jj / 仅有))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1pr)
               (document-creation-time :before s1ac)
               (document-creation-time :before s1dt)
               (s1dt :contained s1ac)
               (s1ac :overlap s1au)
               (s1pr :overlap s1t)
               (present-reference :overlap s1i)
               (present-reference :overlap s2k)
               (s2k :overlap s2w)
               (present-reference :overlap s2i)
               (present-reference :overlap s2e)
               (document-creation-time :before s3a)
               (document-creation-time :before s3y)
               (s3y :overlap s3a)
               (s3a :overlap s3f)
               (s3a :after s3nd)
               (s3nd :overlap s3sy)
               (s3nd :overlap s3bb)
               (s3sy :overlap s3bu)
               (document-creation-time :before s4t)
               (s3a :after s4t)
               (s4t :overlap s4a)
               (s4a :overlap s4e)
               (document-creation-time :before s5j)
               (s5j :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6d)
               (s6t :overlap s6e)
               (s6e :overlap s6y)
               (s6t :overlap s6sj)
               (s6t :overlap s6cy)
               (s6cy :overlap s6bp)
               (s6sj :overlap s6bl)
               (document-creation-time :before s7tc)
               (s7tc :after s7p)
               (s7p :overlap s7lx)
               (s7lx :overlap s7l)
               (present-reference :overlap s8j)
               (s8j :overlap s8sy)
               (present-reference :overlap s8bt)
               (s8bt :overlap s8rr)
               (s8rr :before s8lu)
               (s8lu :overlap s8bj)
               (s8rr :overlap s8cx)
               (document-creation-time :before s9t)
               (document-creation-time :before s9y)
               (s9y :contained s9t)
               (s9t :after s9z)
               (s9z :overlap s9ci)
               (s9z :overlap s9q)
               (s9q :overlap s9fa)
               (present-reference :overlap s10e)
               (present-reference :overlap s10sh)
               (present-reference :overlap s10i)
               (document-creation-time :before s10dd)
               (s10yr :overlap s10dd)
               (present-reference :overlap s10rr)
               (present-reference :overlap s10k)
               (present-reference :overlap s10ex))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1pr)
            (author :full-affirmative s1ac)
            (author :full-affirmative s1au)
            (author :full-affirmative s2k)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3nd)
            (author :full-affirmative s3sy)
            (author :full-affirmative s3bu)
            (author :full-affirmative s3bb)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4e)
            (author :full-affirmative s5j)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6t)
            (author :full-affirmative s6d)
            (author :full-affirmative s6e)
            (author :full-affirmative s6y)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6bp)
            (author :full-affirmative s6bl)
            (author :full-affirmative s7p)
            (author :full-affirmative s7tc)
            (author :full-affirmative s7lx)
            (author :full-affirmative s7l)
            (author :full-negative s8j)
            (author :neutral-affirmative s8sy)
            (author :full-affirmative s8bt)
            (author :full-affirmative s8rr)
            (author :full-affirmative s8lu)
            (author :full-affirmative s8bj)
            (author :full-negative s8cx)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9fa)
            (author :full-affirmative s9q)
            (author :full-affirmative s10e)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10i)
            (author :full-affirmative s10dd)
            (author :full-affirmative s10rr)
            (author :full-affirmative s10k)
            (author :full-affirmative s10ex))
    :coref ((s1c :same-entity s2c)
            (s1c :same-entity s4cc)
            (s1c :same-entity s5g)
            (s1c :same-entity s6nc)
            (s1c :same-entity s6g)
            (s1c :same-entity s7gc)
            (s1c :same-entity s8cc)
            (s1c :same-entity s9c)
            (s9c :same-entity s10h)
            (s1p :same-entity s6p)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s3pp :same-entity s5r)
            (s10v2 :subset-of s10v)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / 金币
            :ARG1-of (s1hv / have-value-91
                :ARG2 (s1m / monetary-quantity :quant 3 :unit (s1u / 美元)))
            :ARG1-of (s1ds / 设计-01 :aspect performance
                :ARG0 (s1p / individual-person
                    :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                    :ARG1-of (s1id / identity-91
                        :ARG2 (s1r / 雕刻师 :mod (s1f / 首席)
                            :place (s1mint / government-organization
                                :name (s1mn / name :op1 "铸币局")
                                :place (s1us / country :name (s1usn / name :op1 "美国")))))))
            :ARG1-of (s1pr / 生产-01 :aspect activity
                :duration (s1j / 间
                    :op1 (s1y1 / date-entity :year 1854)
                    :op2 (s1y2 / date-entity :year 1889))))
        :ARG2 (s1k / 金币 :quant (s1o / 一) :unit (s1t / 种)))
    :op2 (s1ga / 获得-01 :aspect performance
        :temporal (s1dd / date-entity :year 1853 :month 2 :day 21)
        :ARG1 (s1au / 授权-01 :aspect performance :ARG1 s1c)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01 :aspect state
        :ARG1 (s2f / 正面 :part-of (s2c / 硬币))
        :ARG2 (s2hx / 头像
            :mod (s2g / 女神 :mod (s2z / 自由)
                :ARG0-of (s2wd / 头戴-01 :aspect state
                    :ARG1 (s2tf / 头饰
                        :mod (s2pr / 公主 :mod (s2yy / 原住民 :mod (s2am / 美洲)))))))
    :op2 (s2id / identity-91
        :ARG1 (s2mm / 中间 :part-of (s2bm / 背面 :part-of s2c))
        :ARG2 (s2and / and :op1 (s2mv / 面值) :op2 (s2yr / 年份)))
    :op3 (s2ex / exist-91 :aspect state
        :ARG1 (s2zw / 周围 :op1 s2c)
        :ARG2 (s2hw / 花环
            :ARG1-of (s2zc / 组成-01 :aspect state
                :ARG1 (s2yl / and :op1 (s2ym / 玉米) :op2 (s2xm / 小麦) :op3 (s2mh / 棉花) :op4 (s2yc / 烟草)))))) 

# ::snt 3
# sentence level graph:
(s3a / 授权-01 :aspect performance
    :ARG0 (s3g / government-organization :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01 :aspect performance
        :ARG1 (s3c / 硬币 :material (s3ag / 银质)
            :ARG1-of (s3hv / have-value-91
                :ARG2 (s3m / monetary-quantity :quant 3 :unit (s3u / 美分))))
    :temporal (s3dy / date-entity :year 1851)
    :purpose (s3nd / 需要-02 :aspect state :polarity - :mod (s3z / 再)
        :ARG0 (s3pp / 人们)
        :ARG2 (s3us / 使用-01 :aspect performance :ARG0 s3pp
            :ARG1 (s3d / 分币 :material (s3tq / 铜质)
                :ARG1-of (s3bd / 不得人心-01 :aspect state :degree intensifier)))
        :temporal (s3b / 购买-01 :aspect activity :ARG0 s3pp
            :ARG1 (s3ps / 邮票
                :ARG1-of (s3pv / have-value-91
                    :ARG2 (s3mm / monetary-quantity :quant 3 :unit (s3mu / 美分))))
            :temporal (s3j / 今后))))

# ::snt 4
# sentence level graph:
(s4a / 通过-01 :aspect performance :mod (s4xu / 又)
    :ARG0 (s4g / government-organization :name (s4gn / name :op1 "国会"))
    :ARG1 (s4bl / 法案
        :ARG0-of (s4au / 授权-01 :aspect performance
            :ARG1 (s4fa / 发行-01 :aspect performance
                :ARG1 (s4c / 金币
                    :ARG1-of (s4hv / have-value-91
                        :ARG2 (s4m / monetary-quantity :quant 3 :unit (s4u / 美元)))))))
    :temporal (s4h / 后 :op1 (s4y / 两年)))

# ::snt 5
# sentence level graph:
(s5a / 认为-01 :aspect performance
    :ARG0 (s5s / 来源 :quant (s5b / 部分))
    :ARG1 (s5pur / 方便-01 :aspect state
        :ARG0 (s5c / 金币 :mod (s5z / 这) :unit (s5t / 种))
        :ARG1 (s5r / 人们)
        :ARG2 (s5bb / 购买-01 :aspect activity :ARG0 s5r
            :ARG1 (s5ps / 邮票)
            :mod (s5dl / 大量))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 想-01 :aspect performance
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6hb / 办法 :quant (s6dz / 多种)
            :ARG0-of (s6ec / 确保-01 :aspect performance
                :ARG1 (s6d / 区别-01 :aspect state :mod (s6xj / 显著)
                    :ARG1 (s6and / and
                        :op1 (s6nb / 新币)
                        :op2 (s6g / 金币
                            :ARG1-of (s6hv / have-value-91
                                :ARG2 (s6m / monetary-quantity :quant 2.5 :unit (s6u / 美元)))))))
        :temporal (s6ds / 设计-01 :aspect performance :ARG0 s6p
            :ARG1 (s6jb / 金币)))
    :op2 (s6e / 薄-01 :aspect state :mod (s6gg / 更)
        :ARG1 (s6pb / 坯饼 :ARG1-of (s6cc / 采用-01 :aspect performance)))
    :op3 (s6f / 别具一格-01 :aspect state :mod (s6yr / 也)
        :ARG1 (s6pt / 图案 :ARG1-of (s6ds2 / 设计-01 :aspect performance))))

# ::snt 7
# sentence level graph:
(s7a / but-91
    :ARG1 (s7p / 出产-01 :aspect performance :mod (s7jx / 就)
        :ARG1 (s7n / 金币 :quant (s7o / more-than :op1 100000) :unit (s7mei / 枚))
        :temporal (s7y / 年 :ord (s7od / ordinal-entity :value 1)
            :temporal (s7hh / 后 :op1 (s7tc / 投产-01 :aspect performance :ARG1 s7n))))
    :ARG2 (s7lm / 有限-01 :aspect state :degree intensifier
        :ARG0 (s7d / 程度
            :topic (s7cr / 流通-01 :aspect state :ARG0 s7n))))

# ::snt 8
# sentence level graph:
(s8a / but-91
    :ARG1 (s8x / and
        :op1 (s8e / 接受-01 :polarity - :aspect performance
            :ARG0 (s8r / 地区 :quant (s8b / 部分)
                :mod (s8w / 西岸 :part-of (s8us / country :name (s8usn / name :op1 "美国"))))
            :ARG1 (s8p / 纸币))
        :op2 (s8u / 使用-01 :aspect performance :ARG0 s8r
            :mod (s8zn / 只能)
            :ARG1 (s8ao / and :op1 (s8gb / 金币) :op2 (s8yb / 银币))))
    :ARG2 (s8and / and
        :op1 (s8d / 截然不同-01 :aspect state
            :ARG0 (s8q / 情况 :place (s8dd / 东部)))
        :op2 (s8h / 难得一见-01 :aspect state :mod (s8te / 特别) :mod (s8mj / 基本上)
            :ARG0 (s8jg / 金币
                :ARG1-of (s8jv / have-value-91
                    :ARG2 (s8jm / monetary-quantity :quant 3 :unit (s8jk / 美元))))
            :place (s8sc / 交易 :mod (s8sp / 商品) :place (s8dx / 东部))
            :temporal (s8hh / 后 :op1 (s8cz / 陷入-01 :aspect state
                :ARG0 (s8jj / 经济)
                :ARG1 (s8ddz / 动荡)
                :cause (s8bf / 爆发-01 :aspect performance :ARG1 (s8nw / 内战)))))
        :op3 (s8c / 出现-01 :aspect performance :polarity - :mod (s8zk / 再也)
            :temporal (s8ci / 此后)
            :ARG1 (s8lx / 流通-01 :aspect state :mod (s8dw / 大范围))))) 

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9p / 停产-01 :aspect performance
        :ARG0 (s9c / 金币
            :ARG1-of (s9hv / have-value-91
                :ARG2 (s9m / monetary-quantity :quant 3 :unit (s9u / 美元))))
        :temporal (s9d / date-entity :year 1889))
    :op2 (s9x / 中止-01 :aspect performance
        :ARG0 (s9g / government-organization :name (s9gn / name :op1 "国会"))
        :ARG1 (s9au / 授权-01 :aspect performance
            :ARG1 (s9fa / 发行-01 :aspect performance :ARG1 s9c))
        :temporal (s9ci2 / 次年)))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10e / 存在-01 :aspect state
        :ARG0 (s10h / 硬币 :mod (s10z / 这) :unit (s10t / 种))
        :ARG1 (s10v / 版本 :quant (s10dz / 多种) :mod (s10nf / 年份)
            :part (s10mv / 版本 :quant (s10xu / 许多))))
    :op2 (s10bu / but-91
        :ARG1 (s10mm / 少-01 :aspect state :degree intensifier :mod (s10dd / 都)
            :ARG1 (s10lt / 铸造量 :possessor s10mv))
        :ARG2 (s10id / identity-91 :mod (s10hy / 还是)
            :ARG1 (s10pz / 品种
                :ARG1-of (s10hd / have-degree-91
                    :ARG2 (s10rr / 罕见-01 :aspect state)
                    :ARG3 (s10zz / 最)))
            :ARG2 (s10vn / 版 :name (s10vnn / name :op1 "1870-S")
                :ARG1-of (s10dk / 打造-01 :aspect performance
                    :ARG0 (s10mint / government-organization
                        :name (s10mn / name :op1 "铸币局")
                        :place (s10sf / city :name (s10sfn / name :op1 "旧金山")))
                    :temporal (s10y / date-entity :year 1870)))))
    :op3 (s10cf / 确认-01 :aspect performance
        :ARG1 (s10ex / 存在-01 :aspect state
            :ARG1 (s10c1 / 硬币 :quant (s10yi / 一) :unit (s10mei2 / 枚) :mod (s10jn / 仅有)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1ds)
               (document-creation-time :overlap s2k)
               (document-creation-time :before s3a)
               (s3dy :overlap s3a)
               (s3a :after s1ga)
               (s1dd :contained s1ga)
               (s1ga :after s4a)
               (s4a :after s7p)
               (s7p :after s8h)
               (s8h :after s9p)
               (s9p :after s9x)
               (s9d :overlap s9p)
               (document-creation-time :overlap s10e))
    :modal ((root :modal author)
            (author :full-affirmative s1ds)
            (author :full-affirmative s1ga)
            (author :full-affirmative s1pr)
            (author :full-affirmative s1au)
            (author :full-affirmative s2k)
            (author :full-affirmative s2wd)
            (author :full-affirmative s2zc)
            (author :full-affirmative s2ex)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3nd)
            (author :full-affirmative s3us)
            (author :full-affirmative s3b)
            (author :full-affirmative s4a)
            (author :full-affirmative s4au)
            (author :full-affirmative s4fa)
            (author :full-affirmative s5a)
            (author :full-affirmative s5pur)
            (author :full-affirmative s5bb)
            (author :full-affirmative s6t)
            (author :full-affirmative s6ec)
            (author :full-affirmative s6d)
            (author :full-affirmative s6ds)
            (author :full-affirmative s6e)
            (author :full-affirmative s6f)
            (author :full-affirmative s6cc)
            (author :full-affirmative s6ds2)
            (author :full-affirmative s7p)
            (author :full-affirmative s7cr)
            (author :full-affirmative s7lm)
            (author :full-affirmative s7tc)
            (author :full-negative s8e)
            (author :neutral-affirmative s8u)
            (author :full-affirmative s8d)
            (author :full-affirmative s8h)
            (author :full-negative s8c)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8cz)
            (author :full-affirmative s9p)
            (author :full-affirmative s9x)
            (author :full-affirmative s9fa)
            (author :full-affirmative s9au)
            (author :full-affirmative s10e)
            (author :full-affirmative s10mm)
            (author :full-affirmative s10rr)
            (author :full-affirmative s10cf)
            (author :full-affirmative s10ex)
            (author :full-affirmative s10dk))
    :coref ((s1c :same-entity s2c)
            (s1c :same-entity s4c)
            (s1c :same-entity s5c)
            (s1c :same-entity s6jb)
            (s1c :same-entity s7n)
            (s1c :same-entity s8jg)
            (s1c :same-entity s9c)
            (s1c :same-entity s10h)
            (s1p :same-entity s6p)
            (s1us :same-entity s8us)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 设计-01
    :ARG0 (s1x2 / 雕刻师
        :name (s1n / name
            :op1 "詹姆斯"
            :op2 "巴顿"
            :op3 "朗埃克")
        :ARG1-of (s1h / have-rel-role-91
            :ARG2 (s1x7 / 首席
                :possessor (s1g / government-organization
                    :name (s1n3 / name
                        :op1 "铸币局")
                    :possessor (s1c / country
                        :name (s1n2 / name
                            :op1 "美国"))))))
    :ARG1 (s1x4 / 金币
        :name (s1t / three-dollar-piece)
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1x3 / 美元))
        :ARG0-of (s1x8 / 获得-01
            :ARG1 (s1x9 / 授权)
            :time (s1d / date-entity
                :year 1853
                :month 2
                :day 21)
            :aspect performance)
        :ARG1-of (s1x6 / 生产-01
            :year2 (s1d2 / date-interval
                :op1 1853
                :op2 1889)
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2x2 / 头像
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2x3 / 女神
                    :mod (s2x4 / 自由)
                    :ARG0-of (s2x13 / 头戴-01
                        :ARG1 (s2x14 / 头饰
                            :possessor (s2x6 / 公主
                                :ARG1-of (s2h / have-rel-role-91
                                    :ARG2 (s2x8 / 原住民
                                        :place (s2x5 / 美洲)))))))))
        :aspect state
        :place (s2x7 / 正面))
    :op2 (s2i4 / identity-91
        :ARG1 s2c
        :ARG2 (s2a3 / and
            :op1 (s2x12 / 年份)
            :op2 (s2x9 / 面值))
        :place (s2x10 / 背面
            :part (s2x11 / 中间))
        :aspect state)
    :op3 (s2x15 / 有-03
        :ARG1 (s2s2 / s2c)
        :ARG2 (s2w / 花环
            :ARG0-of (s2x17 / 组成-01
                :ARG1 (s2a2 / and
                    :op1 (s2x21 / 玉米)
                    :op2 (s2x20 / 小麦)
                    :op3 (s2x19 / 棉花)
                    :op4 (s2x18 / 烟草))))
        :aspect state
        :place (s2x16 / 周围)))

# ::snt 3
# sentence level graph:
(s3x / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name
            :op1 "联邦"
            :op2 "国会"))
    :ARG1 (s3x2 / 发行-01
        :ARG1 (s3x3 / 硬币
            :unit (s3x4 / 美分)
            :quant 3
            :material (s3x15 / 银质))
        :aspect performance)
    :aspect performance
    :time (s3d / date-entity
        :year 1851)
    :purpose (s3x10 / 需要-01
        :ARG0 (s3x5 / 人们)
        :ARG1 (s3x14 / 使用-01
            :ARG1 (s3x7 / 分币
                :material (s3x12 / 铜质)
                :mod (s3x13 / 不得人心))
            :aspect endeavor
            :temporal (s3x6 / 时
                :op1 (s3x9 / 购买-01
                    :ARG0 s3x5
                    :ARG1 (s3x19 / 邮票
                        :quant 3
                        :unit (s3x20 / 美分))
                    :temporal (s3x16 / 今后)
                    :aspect activity)))))

# ::snt 4
# sentence level graph:
(s4x / 发行-01
    :ARG0 (s4g / government-organization
        :name (s4n / name
            :op1 "国会"))
    :ARG1 (s4x7 / 金币
        :quant 3
        :unit (s4x8 / 美元))
    :temporal (s4x2 / 后
        :op1 (s4x3 / 两年))
    :aspect performance
    :manner (s4x5 / 授权-01
        :ARG0 (s4x6 / 法案)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5x / 认为-01
    :ARG0 (s5x2 / 来源
        :mod (s5x3 / 部分))
    :ARG1 (s5i2 / identity-91
        :ARG1 (s5x4 / 金币
            :mod (s5x5 / 这)
            :unit (s5x11 / 种))
        :purpose (s5x6 / 方便-01
            :ARG0 (s5x7 / 人们)
            :ARG1 (s5x8 / 购买-01
                :ARG1 (s5x9 / 邮票)
                :mod (s5x10 / 大量)
                :aspect process)
            :aspect habitual))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-01
    :ARG0 (s6p / person
        :name (s6n / name
            :op1 "朗埃克"))
    :ARG1 (s6x11 / 办法
        :purpose (s6e / 确保-01
            :ARG1 (s6e2 / exist-91
                :ARG1 (s6a2 / and
                    :op1 (s6x8 / 新币)
                    :op2 (s6x9 / 金币
                        :quant 2.5
                        :unit (s6x10 / 美元)))
                :ARG2 (s6x6 / 区别
                    :mod (s6x7 / 显著)))
            :aspect state)
        :quant (s6x3 / 多)
        :unit (s6x4 / 种)
        :ARG1-of (s6i2 / identity-91
            :ARG2 (s6a / and
                :op1 (s6x12 / 薄-01
                    :ARG0 (s6x13 / 坯饼)
                    :aspect state)
                :op2 (s6x14 / 别具一格-01
                    :ARG0 (s6x15 / 图案
                        :part-of (s6x16 / 设计))
                    :aspect state))))
    :aspect performance
    :temporal (s6t / 时
        :op1 (s6d2 / 设计-01
            :ARG0 s6p
            :ARG1 (s6x2 / 金币))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7x / 出产-01
        :ARG1 (s7x1 / 金币
            :ARG1-of (s7x9 / 超过
                :unit (s7x10 / 枚)
                :quant "10万"
                :aspect performance))
        :aspect performance
        :temporal (s7x3 / 后
            :op1 (s7x4 / 投产-01
                :ARG1 s7x1
                :temporal (s7t2 / temporal-quantity
                    :unit (s7x6 / 年)
                    :ord (s7o / ordinal-entity
                        :value (s7x5 / 1)))
                :aspect performance)))
    :op2 (s7x7 / 有限-01
        :ARG0 (s7x11 / 流通-01
            :part (s7x2 / 程度))
        :degree (s7x8 / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b2 / but-91
    :op1 (s8a / and
        :op1 (s8x4 / 接受-01
            :ARG0 (s8x3 / 地区
                :mod (s8x8 / 部分)
                :place (s8x5 / 西岸
                    :part-of (s8c / country
                        :name (s8n / name
                            :op1 "美国"))))
            :ARG1 (s8x10 / 纸币)
            :aspect state)
        :op2 (s8x2 / 使用-01
            :ARG1 (s8a2 / and
                :op1 (s8x11 / 金币)
                :op2 (s8x12 / 银币))
            :mod (s8x6 / 只能)
            :aspect state))
    :op2 (s8j / 不同
        :ARG0 (s8k / 情况
            :place (s8c2 / country-region
                :name (s8n4 / name
                    :op1 "东部")))
        :aspect state
        :example (s8a3 / and
            :op1 (s8x17 / 一见
                :ARG1 (s8x18 / 金币
                    :quant 3
                    :unit (s8x19 / 美元))
                :place (s8c3 / country-region
                    :name (s8n3 / name
                        :op1 "东部")
                    :part-of (s8s / s8c))
                :aspect habitual
                :mod (s8x23 / 难得))
            :op2 (s8x24 / 出现-01
                :ARG1 (s8x15 / 流通
                    :ARG0 s8x18
                    :mod (s8x16 / 大范围))
                :aspect performance
                :mod (s8x14 / 再也))
            :temporal (s8x9 / 后
                :op1 (s8x13 / 陷入-01
                    :ARG0 (s8x21 / 经济)
                    :ARG1 (s8x7 / 动荡)
                    :reason (s8x20 / 爆发-01
                        :ARG0 (s8x22 / 内战))
                    :aspect performance)
                :mod (s8x / 特别)))))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 停产-01
        :ARG0 (s9x2 / 金币
            :quant 3
            :unit (s9x3 / 美元))
        :temporal (s9x4 / date-entity
            :year 1889)
        :aspect performance)
    :op2 (s9x5 / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name
                :op1 "国会"))
        :ARG1 (s9x9 / 授权-01
            :ARG1-of (s9x10 / 发行-01
                :ARG1 s9x2)
            :aspect performance)
        :aspect performance
        :temporal (s9x8 / 次年)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10x8 / 硬币
                :unit (s10x9 / 种)
                :mod (s10x10 / 这))
            :ARG2 (s10x2 / 版本
                :mod (s10x3 / 年份
                    :mod (s10x4 / 多种)))
            :aspect state)
        :op2 (s10x5 / 少-01
            :ARG1 (s10x6 / 铸造量
                :possessor (s10x7 / 版本
                    :quant (s10x16 / 许多)
                    :mod (s10x17 / 其中)))
            :aspect state))
    :op2 (s10a2 / and
        :op1 (s10i3 / identity-91
            :ARG1 (s10x11 / 品种
                :mod (s10x12 / 罕见
                    :degree intensifier))
            :ARG2 (s10p / product
                :name (s10n2 / name
                    :op1 "1870-S"
                    :op2 "版")
                :ARG1-of (s10x13 / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n / name
                            :op1 "铸币局")
                        :possessor (s10x14 / 旧金山))
                    :aspect performance)
                :ARG1-of (s10x18 / 存在-01
                    :aspect activity)))
        :op2 (s10h3 / have-quant-91
            :ARG1 s10p
            :ARG2 (s10x15 / 一枚
                :quant 1
                :unit (s10x / 枚))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1x)
        (s1x :after s1x6)
        (document-creation-time :before s2x)
        (document-creation-time :before s2i4)
        (present-reference :overlap s2x)
        (present-reference :overlap s2i4)
        (present-reference :overlap s2x15)
        (s3x :after s3x14)
        (document-creation-time :after s3x)
        (s3x6 :overlap s3x14)
        (s3x :after s3x2)
        (s3x :after s3x9)
        (s3x9 :overlap s3x14)
        (s3d :after s4x3)
        (s4x :after s4x2)
        (s4x :after s4x5)
        (document-creation-time :before s5x)
        (s5x6 :overlap s5x8)
        (s5x :after s5x6)
        (document-creation-time :before s6x)
        (s6x :after s6i2)
        (s6x :after s6e)
        (s6d2 :overlap s6x)
        (s6x12 :overlap s6x14)
        (document-creation-time :before s7x)
        (s7x :after s7x7)
        (s8x4 :contained s8x2)
        (s8x20 :after s8x13)
        (s8x13 :overlap s8x23)
        (s8x13 :after s8x24)
        (document-creation-time :before s8x4)
        (s8x20 :after s8x15)
        (s8x13 :after s8x17)
        (s9x :after s9x5)
        (document-creation-time :before s9x)
        (s9x5 :after s9x9)
        (s9x9 :after s9x10)
        (s10h :contained s10i3)
        (s10h :contained s10x13)
        (s10x13 :overlap s10x18)
        (present-reference :overlap s10x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x15)
        (author :full-affirmative s2i4)
        (author :full-affirmative s3x)
        (author :full-negative s3x14)
        (root :modal author)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x9)
        (author :partial-affirmative s3x9)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x)
        (root :partial-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x)
        (root :partial-affirmative s5x8)
        (author :full-affirmative s6x)
        (author :full-affirmative s6e2)
        (root :modal author)
        (author :full-affirmative s6e)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6x14)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x12)
        (root :modal author)
        (author :full-affirmative s7x9)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-negative s8x4)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8j)
        (author :partial-negative s8x17)
        (author :full-negative s8x24)
        (author :full-affirmative s8x13)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x9)
        (author :full-affirmative s9x5)
        (root :modal author)
        (author :full-affirmative s10a)
        (root :modal author)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h3)
        (author :full-affirmative s10x16))
    :coref ((s1x4 :same-entity s2c)
        (s4x7 :same-entity s5x4)
        (s9x2 :same-entity s10x8)))

### Differences between run 1 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (9 more)
  you have, the gold does not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 金币; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization ... (23 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面; and :op3 有-03; 有-03 ... (8 more)
  you have, the gold does not: 硬币 :part 正面; 头戴-01 :ARG1 头像; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91; exist-91 :ARG1 周围; 周围 :op1 中间; exist-91 :ARG2 花环; 花环 :material and ... (1 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :unit 美分; 硬币 :quant 3; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 时; 时 :op1 购买-01; 邮票 :quant 3 ... (3 more)
  you have, the gold does not: 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 授权-01 :temporal date-entity; 授权-01 :purpose 需要-02; 需要-02; 需要-02 :ARG0 人们; 需要-02 :ARG2 使用-01; 使用-01 :ARG0 人们; 不得人心-01 :ARG1 分币; 不得人心-01; 不得人心-01 :degree intensifier; 不得人心-01 :aspect state ... (12 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 两; 两; temporal-quantity :unit 年 ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 方便-01 :aspect habitual; 认为-01 :aspect state
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 金币; 金币 :purpose 方便-01; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 方便-01 :aspect state; 认为-01 :aspect performance
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 确保-01 :aspect state; 办法 :quant 多; 多 ... (14 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :ARG1 有-03; 有-03; 有-03 :ARG0 and; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 2.5; monetary-quantity :unit 美元 ... (22 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant more-than; more-than; more-than :op1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; but-91 :ARG2 有限-01; 有限-01 :ARG1 程度; 程度 :topic 流通-01; 流通-01 :ARG0 金币; 流通-01 :aspect state ... (1 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state; 不同 :example and ... (24 more)
  you have, the gold does not: but-91 :ARG1 and; 地区 :quant 部分; 西岸 :part 地区; 接受-01 :polarity -; 使用-01 :ARG0 地区; 使用-01 :aspect performance; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG1 情况; 情况 :possessor 东部; 东部; 不同-01 :degree intensifier; 不同-01 :aspect state ... (28 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 停产-01 :ARG0 金币; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; 停产-01 :ARG1 金币; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 版本 :mod 其中; 其中; but-91 :op2 and; and; and :op1 identity-91; 品种 :mod 罕见 ... (19 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多种; 存在-01 :aspect state; and :op2 but-91; but-91 :ARG1 少-01; 少-01 :mod 都; 都; 少-01 :degree intensifier; but-91 :ARG2 identity-91; None :ARG1 品种; None; None :ARG2 罕见-01 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (root :partial-affirmative 购买-01(s5)); (金币(s4) :same-entity 金币(s5)); (document-creation-time :before 想-01(s6)); (想-01(s6) :after identity-91(s6)) ... (32 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before 生产-01(s1)); (document-creation-time :before 获得-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 获得-01(s1)); (获得-01(s1) :overlap 授权-01(s1)); (生产-01(s1) :overlap 间(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (刻有-01(s2) :overlap 头戴-01(s2)); (present-reference :overlap exist-91(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative exist-91(s2)); (document-creation-time :before 授权-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (授权-01(s3) :after 需要-02(s3)); (需要-02(s3) :overlap 使用-01(s3)); (需要-02(s3) :overlap 购买-01(s3)); (使用-01(s3) :overlap 不得人心-01(s3)); (author :full-negative 需要-02(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 不得人心-01(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before 通过-01(s4)); (授权-01(s3) :after 通过-01(s4)) ... (63 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization :possessor country; 金币 :name three-dollar-piece; three-dollar-piece; 金币 :mod monetary-quantity; 获得-01 :ARG0 金币; 获得-01 :ARG1 授权 ... (7 more)
  you have, the gold does not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 金币; have-value-91 :ARG1 金币; have-value-91; have-value-91 :ARG2 monetary-quantity; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克" ... (27 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; and :op2 identity-91; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值 ... (10 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 头戴-01 :aspect state; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 刻有-01 :op2 identity-91; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份; 刻有-01 :op3 exist-91; exist-91 ... (6 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :unit 美分; 硬币 :quant 3; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 时; 时 :op1 购买-01; 邮票 :quant 3 ... (1 more)
  you have, the gold does not: have-value-91 :ARG1 硬币; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 发行-01 :temporal date-entity; 发行-01 :purpose 需要-02; 需要-02; 需要-02 :aspect state; 需要-02 :polarity -; 需要-02 :mod 再; 再; 需要-02 :ARG0 人们 ... (14 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :aspect performance; 通过-01 :mod 又; 又; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; have-value-91 :ARG1 金币; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 通过-01 :temporal 后
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual; 认为-01 :aspect state
  you have, the gold does not: 认为-01 :aspect performance; 来源 :quant 部分; 认为-01 :ARG1 方便-01; 方便-01 :aspect state; 方便-01 :ARG0 金币; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :aspect activity; 购买-01 :ARG0 人们
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01 :ARG0 person; person; person :name name; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 区别; 区别 :mod 显著; 确保-01 :aspect state; 办法 :quant 多 ... (16 more)
  you have, the gold does not: and :op1 想-01; 想-01 :ARG0 individual-person; individual-person; individual-person :name name; 办法 :quant 多种; 多种; 确保-01 :ARG0 办法; 确保-01 :aspect performance; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :aspect state; 区别-01 :mod 显著; 区别-01 :ARG1 and; have-value-91 :ARG1 金币 ... (22 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :mod 就; 就; 金币 :quant more-than; more-than; more-than :op1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; but-91 :ARG2 有限-01; 有限-01 :degree intensifier; 有限-01 :ARG0 程度; 程度 :topic 流通-01 ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; 接受-01 :aspect state; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state ... (26 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 接受-01 :aspect performance; 地区 :quant 部分; 地区 :mod 西岸; 使用-01 :aspect performance; 使用-01 :ARG0 地区; but-91 :ARG2 and; and :op1 截然不同-01; 截然不同-01; 截然不同-01 :aspect state; 截然不同-01 :ARG0 情况; 情况 :place 东部; 东部 ... (32 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 金币 :quant 3; 金币 :unit 美元; 发行-01 :ARG1 授权-01
  you have, the gold does not: have-value-91 :ARG1 金币; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 版本 :mod 其中; 其中; but-91 :op2 and; and; and :op1 identity-91; 品种 :mod 罕见 ... (19 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :aspect state; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多种; 版本 :part 版本; and :op2 but-91; but-91 :ARG1 少-01; 少-01 :degree intensifier; 少-01 :mod 都; 都; but-91 :ARG2 identity-91; identity-91 :mod 还是; 还是 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative identity-91(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)) ... (39 more)
  you have, the gold does not: (document-creation-time :overlap 设计-01(s1)); (date-entity(s1) :contained 获得-01(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (author :full-affirmative exist-91(s2)); (document-creation-time :before 授权-01(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :after 获得-01(s1)); (author :full-negative 需要-02(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (获得-01(s1) :after 通过-01(s4)); (author :full-affirmative 通过-01(s4)); (金币(s1) :same-entity 金币(s4)); (government-organization(s3) :same-entity government-organization(s4)); (金币(s1) :same-entity 金币(s5)); (author :full-affirmative 区别-01(s6)); (author :full-affirmative 设计-01(s6)); (author :full-affirmative 采用-01(s6)); (author :full-affirmative 设计-01(s6)); (金币(s1) :same-entity 金币(s6)); (individual-person(s1) :same-entity individual-person(s6)); (通过-01(s4) :after 出产-01(s7)); (author :full-affirmative 流通-01(s7)); (金币(s1) :same-entity 金币(s7)); (出产-01(s7) :after 难得一见-01(s8)) ... (17 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1r / 推出-01 :aspect performance
    :ARG0 (s1a / company :name (s1an / name :op1 "苹果"))
    :ARG1 (s1d / 装置 :mod (s1e / 增强) :mod (s1x / 现实) :possessor s1a :ord (s1o / ordinal-entity :value 1) :ARG1-of (s1i / identity-91 :ARG2 (s1p / product :name (s1n / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))) :ARG1-of (s1h / have-value-91 :ARG2 (s1m / monetary-quantity :quant 3499 :unit (s1u / 美元)))))

# ::snt 2
# sentence level graph:
(s2r / 发布-01 :aspect performance
    :ARG0 (s2c / company :name (s2cn / name :op1 "苹果"))
    :ARG1 (s2p / product :name (s2pn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2a / 活动)
    :temporal (s2d / date-entity :weekday (s2wd / 星期一) :timezone (s2tz / 时间 :mod (s2w / 西岸) :mod (s2us / country :name (s2un / name :op1 "美国")))))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3c / 搭载-01 :aspect performance
        :ARG0 (s3h / 显示器 :mod (s3t / 头戴))
        :ARG1 (s3and / and
            :op1 (s3k / 传感器 :quant 5 :unit (s3ku / 个))
            :op2 (s3l / 镜头 :quant 12 :unit (s3lu / 个))))
    :op2 (s3p / 配置-01 :aspect performance :mod (s3g / 各)
        :ARG0 s3h
        :ARG1 (s3sc / 荧幕 :quant 1 :unit (s3scu / 面) :mod (s3k4 / 4K))
        :ARG2 (s3e / 眼睛 :quant 2 :unit (s3eu / 个)))
    :op3 (s3hv / have-91 :ARG1 s3h
        :ARG2 (s3y / 荧幕 :quant 1 :unit (s3yu / 面)
            :ARG0-of (s3z / 展示-01 :aspect performance :mod (s3kk / 可)
                :ARG1 (s3eye / 眼部 :possessor (s3yo / 用家))))
        :place (s3zf / 正面 :part-of s3h)))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 相同-01 :aspect state
        :ARG1 (s4c / 控制-01 :aspect performance :mod (s4kk / 可)
            :ARG1 (s4h / 头盔)
            :instrument (s4tt / 透过-01 :aspect performance
                :ARG1 (s4and / and :op1 (s4e / 眼球) :op2 (s4hd / 手部) :op3 (s4v / 语音))))
        :ARG2 (s4ts / 传闻 :temporal (s4ea / 早前)))
    :op2 (s4x / and
        :op1 (s4l / 连线-01 :aspect performance :ARG0 s4h :mod (s4nn / 能够))
        :op2 (s4o / 操作-01 :aspect performance :ARG0 s4h
            :ARG1 (s4m / 电脑 :mod (s4mac / Mac) :possessor (s4ap / company :name (s4an / name :op1 "苹果")))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / 配有-01 :aspect state
        :ARG0 (s5h / 头盔)
        :ARG1 (s5m / 处理器 :mod (s5m2 / M2) :possessor (s5ap / company :name (s5an / name :op1 "苹果"))))
    :op2 (s5b / 表示-01 :aspect performance
        :ARG0 s5ap
        :ARG1 (s5rr / 减少-01 :aspect performance :quote s5b :mod (s5ke / 可)
            :ARG0 (s5p / 处理器 :mod (s5r1 / R1)
                :ARG1-of (s5rd / 研发-01 :aspect performance :quote s5b :mod (s5xn / 新) :mod (s5zh / 专门)))
            :ARG1 (s5bu / 不适-01 :aspect state :quote s5b :ARG0 (s5yo / 用家)
                :temporal (s5op / 操作-01 :aspect performance :quote s5b :ARG0 s5yo))))

# ::snt 6
# sentence level graph:
(s6r / 指-02 :aspect performance
    :ARG0 (s6c / company :name (s6cn / name :op1 "苹果"))
    :ARG1 (s6l / 上市-01 :aspect process :quote s6r :mod (s6hui / 会)
        :ARG0 (s6h / 显示器 :mod (s6t / 头戴)
            :ARG1-of (s6hv / have-value-91 :ARG2 (s6m / monetary-quantity :quant 3499 :unit (s6u / 美元))))
        :place (s6us / country :name (s6un / name :op1 "美国"))
        :temporal (s6ch / 初 :op1 (s6my / 明年))))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7dom / 主导-01 :aspect state
        :ARG0 (s7meta / company :name (s7mn / name :op1 "Meta")
            :ARG0-of (s7acq / 收购-01 :aspect performance
                :ARG1 (s7oc / company :name (s7ocn / name :op1 "Oculus"))
                :temporal (s7yr / date-entity :year 2014)))
        :ARG1 (s7mk / 市场 :mod (s7vr / VR) :mod (s7ar / AR) :mod (s7hm / 头盔)))
    :op2 (s7sell / 售卖-01 :aspect performance
        :ARG1 (s7q / 头盔 :possessor s7meta :mod (s7j / 级 :mod (s7gd / 高端))
            :ARG1-of (s7id / identity-91 :ARG2 (s7qp / product :name (s7qn / name :op1 "Quest" :op2 "Pro")))
            :ARG1-of (s7hv1 / have-value-91 :ARG2 (s7m1 / monetary-quantity :quant 1500 :unit (s7u1 / 美元))))
        :temporal (s7tm / 推出-01 :aspect performance :ARG1 s7q :mod (s7g / 刚)
            :place (s7us / country :name (s7usn / name :op1 "美国"))))
    :op3 (s7low / 降价-01 :aspect performance :ARG1 s7q
        :end-state (s7m2 / monetary-quantity :quant 999 :unit (s7u2 / 美元))
        :temporal (s7qh / 其后))
    :op4 (s7q3 / 产品 :mod (s7zx / 最新)
        :ARG0-of (s7ab / 针对-01 :aspect state :ARG1 (s7mk2 / 市场 :mod (s7pj / 普及)))
        :ARG1-of (s7id3 / identity-91 :ARG2 (s7q3p / product :name (s7q3n / name :op1 "Quest" :op2 "3")))
        :ARG1-of (s7hv3 / have-value-91 :ARG2 (s7m3 / monetary-quantity :quant 500 :unit (s7u3 / 美元)))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-01 :aspect performance
        :ARG0 (s8stk / 股价 :possessor (s8ap / company :name (s8an / name :op1 "苹果")))
        :source (s8hi / 高位 :temporal (s8dd / 当日)
            :ARG1-of (s8hv / have-value-91 :ARG2 (s8m184 / monetary-quantity :quant 184 :unit (s8u184 / 美元))))
        :temporal (s8hou / 后 :op1 (s8r / 推出-01 :aspect performance
            :ARG1 (s8pv / product :name (s8pvn / name :op1 "Apple" :op2 "Vision" :op3 "Pro")))))
    :op2 (s8b / 报-01 :aspect performance :ARG0 s8stk
        :ARG1 (s8mp / monetary-quantity :quant 179.58 :unit (s8yuan / 元))
        :temporal (s8sh / 收市-00 :aspect performance
            :temporal (s8w / date-entity :weekday (s8wd / 星期一))))
    :op3 (s8j / 跌-01 :aspect performance :ARG0 s8stk
        :ARG1 (s8pc / percentage-entity :value 0.8)
        :ARG2 (s8pd / 前一日)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01 :aspect performance :mod (s9l / 陆续)
        :ARG0 (s9dd / 巨擎 :mod (s9k / 科技)
            :ARG2-of (s9inc / include-91 :ARG1 (s9and / and
                :op1 (s9ms / company :name (s9msn / name :op1 "微软"))
                :op2 (s9g / company :name (s9gn / name :op1 "Google"))
                :op3 (s9d / 等))))
        :ARG1 (s9cz / 竞逐-01 :aspect performance
            :ARG1 (s9p / 平台 :mod (s9dui / 对话) :mod (s9zn / 智能 :mod (s9rg / 人工)))))
    :op2 (s9fa / 发布-01 :aspect performance :polarity - :mod (s9jiu / 就)
        :ARG0 (s9ap / company :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9pr / 产品 :mod (s9xg / 相关) :mod (s9xin / 新))
        :place (s9dh / 大会 :mod (s9ks / 开发商))))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (subtract-91 :ARG1 (s10r / 推出-01 :aspect performance :mod (s10hai / 还)
            :ord (s10o / ordinal-entity :value 1)
            :ARG0 (s10an / company :name (s10ann / name :op1 "苹果"))
            :ARG1 (s10ver / 版本 :mod (s10in / distance-quantity :quant 15 :unit (s10unit / 吋))
                :possessor (s10mb / 电脑 :mod (笔记本) :mod (个人) :mod (轻薄) :mod (s10xing / 型)
                    :ARG1-of (s10id / identity-91 :ARG2 (s10pr / product :name (s10prn / name :op1 "MacBook" :op2 "Air")))))
        :ARG2 (s10u / 更新-01 :aspect habitual
            :ARG1 (s10os / 操作系统 :mod (s10pf / 平台) :mod (s10ge / 各个))
            :mod (s10nd / 年度)))
    :op2 (s10yi / 一样-01 :aspect state
        :ARG1 s10ver
        :ARG2 (s10ot / 产品 :mod (s10qt / 其他) :mod (s10mac / Mac)
            :ARG1-of (s10fa / 发布-01 :aspect performance :mod (s10xin / 新)
                :temporal (s10wd / date-entity :weekday (s10wk / 星期一)))))
    :op3 (instead-of-91 :ARG1 (s10y / 研发-01 :aspect performance :ARG0 s10an :mod (s10zz / 自主)
            :ARG1 (s10cpu / 处理器 :mod (s10qb / 全部)))
        :ARG2 (s10tg / 提供-01 :aspect performance
            :ARG0 (s10in2 / company :name (s10inn / name :op1 "英特尔")
                :ARG0-of (s10mk / 制造-01 :ARG1 s10cpu))
            :ARG1 s10cpu))
    :op4 (s10dx / 下跌-01 :aspect performance
        :ARG0 (s10stk / 股价 :possessor s10in2)
        :ARG1 (s10pct / percentage-entity :value 4.6)
        :temporal (s10dd / 当日)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1r)
               (document-creation-time :before s2d)
               (s2d :contained s2r)
               (document-creation-time :overlap s3c)
               (s3c :overlap s3p)
               (s3c :overlap s3z)
               (document-creation-time :overlap s4s)
               (s4s :overlap s4c)
               (s4c :overlap s4l)
               (s4c :overlap s4o)
               (document-creation-time :before s5b)
               (s5b :overlap s5c)
               (s5b :overlap s5rr)
               (s5b :overlap s5rd)
               (s5b :overlap s5bu)
               (s5b :overlap s5op)
               (document-creation-time :before s6r)
               (s6r :after s6l)
               (document-creation-time :after s6ch)
               (s6ch :contained s6l)
               (document-creation-time :overlap s7dom)
               (document-creation-time :before s7yr)
               (s7yr :overlap s7acq)
               (document-creation-time :before s7sell)
               (s7sell :overlap s7tm)
               (s7sell :after s7low)
               (s7dom :overlap s7sell)
               (document-creation-time :overlap s7ab)
               (document-creation-time :before s8d)
               (s8r :after s8d)
               (s8d :overlap s8b)
               (s8d :overlap s8j)
               (document-creation-time :before s8w)
               (s8w :contained s8sh)
               (document-creation-time :before s9t)
               (s9t :overlap s9cz)
               (s9t :overlap s9fa)
               (document-creation-time :before s10r)
               (s10r :overlap s10u)
               (s10r :overlap s10y)
               (s10r :overlap s10tg)
               (s10r :overlap s10yi)
               (s10r :overlap s10dx)
               (document-creation-time :before s10dd)
               (s10dd :contained s10dx))
    :modal ((root :modal author)
            (author :full-affirmative s1r)
            (author :full-affirmative s2r)
            (author :full-affirmative s3c)
            (author :full-affirmative s3p)
            (author :neutral-affirmative s3z)
            (author :full-affirmative s4s)
            (author :neutral-affirmative s4c)
            (author :full-affirmative s4tt)
            (author :neutral-affirmative s4l)
            (author :full-affirmative s4o)
            (author :full-affirmative s5c)
            (author :full-affirmative s5b)
            (author :neutral-affirmative s5rr)
            (author :full-affirmative s5rd)
            (author :full-affirmative s5bu)
            (author :full-affirmative s5op)
            (author :full-affirmative s6r)
            (author :full-affirmative s6l)
            (author :full-affirmative s7dom)
            (author :full-affirmative s7acq)
            (author :full-affirmative s7sell)
            (author :full-affirmative s7tm)
            (author :full-affirmative s7low)
            (author :full-affirmative s7ab)
            (author :full-affirmative s8d)
            (author :full-affirmative s8r)
            (author :full-affirmative s8b)
            (author :full-affirmative s8sh)
            (author :full-affirmative s8j)
            (author :full-affirmative s9t)
            (author :full-affirmative s9cz)
            (author :full-negative s9fa)
            (author :full-affirmative s10r)
            (author :full-affirmative s10u)
            (author :full-affirmative s10yi)
            (author :full-affirmative s10fa)
            (author :full-affirmative s10y)
            (author :full-affirmative s10tg)
            (author :full-affirmative s10dx))
    :coref ((s1a :same-entity s2c)
            (s2c :same-entity s4ap)
            (s4ap :same-entity s5ap)
            (s5ap :same-entity s6c)
            (s6c :same-entity s8ap)
            (s8ap :same-entity s9ap)
            (s9ap :same-entity s10an)
            (s1d :same-entity s2p)
            (s2p :same-entity s8pv)
            (s3h :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6h)
            (s2a :same-entity s9dh)
            (s1r :same-event s2r)
            (s2r :same-event s8r)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :aspect performance
    :ARG0 (s1p / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / 装置
        :possessor s1p
        :mod (s1r / 现实
            :mod (s1g / 增强))
        :ord (s1o / ordinal-entity :value 1 :unit (s1k / 款))
        :ARG1-of (s1i / identity-91
            :ARG2 (s1pr / product
                :name (s1nn / name :op1 "Apple" :op2 "Vision" :op3 "Pro")))
        :ARG1-of (s1v / have-value-91
            :ARG2 (s1m / monetary-quantity :quant 3499 :unit (s1u / 美元)))))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :aspect performance
    :ARG0 (s2p / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2pr / product
        :name (s2nn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2a / 活动
        :temporal (s2de / date-entity
            :weekday (s2wd / 星期一)
            :timezone (s2tz / 时间
                :mod (s2xa / 西岸
                    :place (s2us / country
                        :name (s2un / name :op1 "美国"))))))

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3s / 搭载-01
        :aspect state
        :ARG0 (s3d / 显示器
            :mod (s3h / 头戴))
        :ARG1 (s3a / and
            :op1 (s3c / 传感器 :quant 5 :unit (s3u1 / 个))
            :op2 (s3j / 镜头 :quant 12 :unit (s3u2 / 个))))
    :op2 (s3pz / 配置-01
        :aspect state
        :ARG0 s3d
        :ARG1 (s3f / 荧幕 :quant 1 :unit (s3u3 / 面) :mod (s3k / 4K))
        :ARG2 (s3e / 眼睛 :quant 2 :unit (s3u4 / 个) :mod (s3g / 各)))
    :op3 (s3hv / have-91
        :ARG1 (s3t / 头盔)
        :ARG2 (s3sc / 荧幕 :quant 1 :unit (s3u5 / 面))
        :place (s3z / 正面
            :possessor s3t))
    :op4 (s3zs / 展示-01
        :aspect state
        :ARG0 s3sc
        :ARG1 (s3ey / 眼部
            :possessor (s3yh / 用家))
        :mod (s3ke / 可)))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4a / 相同-01
        :aspect state
        :ARG1 (s4i / implicit-argument)
        :ARG2 (s4q / 传闻
            :temporal (s4e / 早前)))
    :op2 (s4c / 控制-01
        :aspect state
        :ARG1 (s4h / 头盔)
        :instrument (s4aa / and
            :op1 (s4eye / 眼球)
            :op2 (s4hand / 手部)
            :op3 (s4v / 语音))
        :mod (s4k / 可))
    :op3 (s4l / 连线-01
        :aspect state
        :ARG0 s4h
        :mod (s4nn / 能够))
    :op4 (s4o / 操作-01
        :aspect state
        :ARG0 s4h
        :ARG1 (s4mac / 电脑
            :mod (s4mc / product
                :name (s4mn / name :op1 "Mac"))
            :possessor (s4ap / company
                :name (s4an / name :op1 "苹果")))))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5pe / 配有-01
        :aspect state
        :ARG0 (s5h / 头盔)
        :ARG1 (s5ch / 处理器
            :possessor (s5ap / company
                :name (s5an / name :op1 "苹果"))
            :mod (s5m / M2)))
    :op2 (s5b / 表示-01
        :aspect performance
        :ARG0 s5ap
        :ARG1 (s5x / 减少-01
            :aspect state
            :quote s5b
            :mod (s5ke / 可)
            :ARG0 (s5p / 处理器
                :mod (s5r1 / R1)
                :ARG1-of (s5rd / 研发-01
                    :aspect performance
                    :quote s5b
                    :ARG0 s5ap
                    :mod (s5zj / 专门)
                    :mod (s5xn / 新)))
            :ARG1 (s5bu / 不适
                :temporal (s5op / 操作-01
                    :aspect habitual
                    :quote s5b
                    :ARG0 (s5yj / 用家)))))

# ::snt 6
# sentence level graph:
(s6s / 指-02
    :aspect performance
    :ARG0 (s6p / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6sh / 上市-01
        :aspect process
        :quote s6s
        :mod (s6hui / 会)
        :ARG0 (s6xs / 显示器
            :mod (s6h / 头戴)
            :ARG1-of (s6hv / have-value-91
                :ARG2 (s6mq / monetary-quantity :quant 3499 :unit (s6u / 美元))))
        :place (s6c / country
            :name (s6cn / name :op1 "美国"))
        :temporal (s6y / 明年
            :mod (s6ch / 初))))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7zh / 主导-01
        :aspect state
        :temporal (s7mu / 目前)
        :ARG0 (s7m / company
            :name (s7mn / name :op1 "Meta")
            :ARG0-of (s7acq / 收购-01
                :aspect performance
                :ARG1 (s7oc / company
                    :name (s7on / name :op1 "Oculus"))
                :temporal (s7de / date-entity :year 2014)))
        :ARG1 (s7mk / 市场
            :mod (s7h / 头盔
                :mod (s7and / and
                    :op1 (s7vr / 现实
                        :mod (s7vv / 虚拟)
                        :mod (s7vrs / VR))
                    :op2 (s7ar / 现实
                        :mod (s7ag / 增强)
                        :mod (s7ars / AR))))))
    :op2 (s7sell / 售卖-01
        :aspect performance
        :ARG0 s7m
        :ARG1 (s7q / 头盔
            :possessor s7m
            :mod (s7jd / 级
                :mod (s7gd / 高端))
            :ARG1-of (s7id / identity-91
                :ARG2 (s7pro / product
                    :name (s7pn / name :op1 "Quest" :op2 "Pro")))
            :ARG1-of (s7vl / have-value-91
                :ARG2 (s7mq1 / monetary-quantity :quant 1500 :unit (s7u1 / 美元))))
        :temporal (s7tui / 推出-01
            :aspect performance
            :ARG0 s7m
            :ARG1 s7q
            :place (s7us / country
                :name (s7usn / name :op1 "美国"))
            :mod (s7gang / 刚)))
    :op3 (s7jj / 降-01
        :aspect performance
        :ARG1 (s7jg / 价格
            :possessor s7q)
        :ARG4 (s7m2 / monetary-quantity :quant 999 :unit (s7u2 / 美元))
        :temporal (s7qh / 其后))
    :op4 (s7zd / 针对-01
        :aspect state
        :ARG0 (s7qq / 产品
            :unit (s7kk / 款)
            :mod (s7zui / 最新)
            :ARG1-of (s7id2 / identity-91
                :ARG2 (s7q3 / product
                    :name (s7q3n / name :op1 "Quest" :op2 "3")))
            :ARG1-of (s7vl2 / have-value-91
                :ARG2 (s7m3 / monetary-quantity :quant 500 :unit (s7u3 / 美元))))
        :ARG1 (s7pm / 市场
            :mod (s7pu / 普及))))

# ::snt 8
# sentence level graph:
(s8r / and
    :op1 (s8xia / 下跌-02
        :aspect performance
        :ARG0 (s8g / 股价
            :possessor (s8ap / company
                :name (s8an / name :op1 "苹果")))
        :source (s8gao / 高位
            :temporal (s8dd / 当日)
            :ARG1-of (s8hv / have-value-91
                :ARG2 (s8m1 / monetary-quantity :quant 184 :unit (s8u1 / 美元))))
        :temporal (s8hou / 后
            :op1 (s8tui / 推出-01
                :aspect performance
                :ARG1 (s8avp / product
                    :name (s8avn / name :op1 "Apple" :op2 "Vision" :op3 "Pro")))))
    :op2 (s8bao / 报-01
        :aspect performance
        :ARG1 (s8sh / 收市-00
            :aspect performance
            :ARG1 s8g
            :temporal (s8de / date-entity
                :weekday (s8wd / 星期一))
            :ARG2 (s8m2 / monetary-quantity :quant 179.58 :unit (s8u2 / 元))))
    :op3 (s8die / 跌-01
        :aspect performance
        :ARG0 s8g
        :ARG1 (s8pe / percentage-entity :value 0.8)
        :ARG2 (s8qy / 前一日)))

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9tz / 投入-01
        :aspect activity
        :ARG0 (s9bj / 巨擎
            :mod (s9kj / 科技)
            :ARG2-of (s9inc / include-91
                :ARG1 (s9and / and
                    :op1 (s9ms / company
                        :name (s9msn / name :op1 "微软"))
                    :op2 (s9gg / company
                        :name (s9ggn / name :op1 "Google"))
                    :op3 (s9deng / 等))))
        :mod (s9lx / 陆续)
        :ARG1 (s9jz / 竞逐-01
            :aspect activity
            :ARG0 s9bj
            :ARG1 (s9pt / 平台
                :mod (s9dh / 对话
                    :mod (s9zn / 智能
                        :mod (s9rg / 人工))))))
    :op2 (s9fb / 发布-01
        :aspect performance
        :polarity -
        :ARG0 (s9ap / company
            :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9pd / 产品
            :mod (s9xn / 新)
            :mod (s9xg / 相关))
        :place (s9dh2 / 大会
            :mod (s9kf / 开发商))
        :mod (s9jiu / 就)))

# ::snt 10
# sentence level graph:
(s10m / multi-sentence
    :snt1 (s10sub / subtract-91
        :ARG1 (s10tui / 推出-01
            :aspect performance
            :ord (s10o / ordinal-entity :value 1)
            :ARG0 (s10p / company
                :name (s10pn / name :op1 "苹果"))
            :mod (s10huan / 还)
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10c / 吋)
                :possessor (s10pa / 电脑
                    :mod (s10bj / 笔记本)
                    :mod (s10gr / 个人)
                    :mod (s10xq / 型
                        :mod (s10qg / 轻薄))
                    :ARG1-of (s10id / identity-91
                        :ARG2 (s10mb / product
                            :name (s10mn / name :op1 "MacBook" :op2 "Air"))))))
        :ARG2 (s10gx / 更新-01
            :aspect habitual
            :mod (s10nd / 年度)
            :ARG1 (s10sys / 系统
                :mod (s10op / 操作)
                :mod (s10pl / 平台)
                :mod (s10ge / 各个))))
    :snt2 (s10and / and
        :op1 (s10xg / 相同-01
            :aspect state
            :ARG1 s10pa
            :ARG2 (s10oth / 产品
                :mod (s10qt / 其他)
                :mod (s10mc / Mac)
                :ARG1-of (s10fb / 发布-01
                    :aspect performance
                    :mod (s10xin / 新)
                    :temporal (s10wd / date-entity
                        :weekday (s10wdd / 星期一)))))
        :op2 (s10ins / instead-of-91
            :ARG1 (s10yf / 研发-01
                :aspect performance
                :ARG0 s10p
                :mod (s10zz / 自主)
                :ARG1 (s10cpu / 处理器
                    :mod (s10qb / 全部)))
            :ARG2 (s10ty / 提供-01
                :aspect performance
                :ARG0 (s10in / company
                    :name (s10inn / name :op1 "英特尔")
                    :ARG1-of (s10ss / identity-91
                        :ARG2 (s10zz2 / 制造商
                            :mod (s10cpu2 / 处理器))))
                :ARG1 s10cpu))
        :op3 (s10xia / 下挫-01
            :aspect performance
            :ARG0 (s10gu / 股价
                :possessor s10in
                :temporal (s10dd2 / 当日))
            :ARG1 (s10pc / percentage-entity :value 4.6))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (document-creation-time :before s2de)
               (s2de :contained s2f)
               (document-creation-time :overlap s3s)
               (s3s :overlap s3pz)
               (s3s :overlap s3zs)
               (document-creation-time :overlap s4c)
               (s4c :overlap s4a)
               (s4c :overlap s4l)
               (s4c :overlap s4o)
               (document-creation-time :overlap s5pe)
               (document-creation-time :before s5b)
               (s5b :overlap s5x)
               (s5b :overlap s5rd)
               (s5b :overlap s5op)
               (document-creation-time :before s6s)
               (document-creation-time :before s6y)
               (s6y :overlap s6sh)
               (present-reference :overlap s7zh)
               (document-creation-time :before s7de)
               (s7de :overlap s7acq)
               (document-creation-time :before s7sell)
               (s7sell :after s7jj)
               (s7sell :after s7qh)
               (s7tui :overlap s7sell)
               (document-creation-time :overlap s7zd)
               (document-creation-time :before s8dd)
               (document-creation-time :before s8de)
               (s8de :contained s8sh)
               (s8tui :after s8xia)
               (s8xia :overlap s8die)
               (s8xia :overlap s8bao)
               (document-creation-time :before s9tz)
               (s9tz :overlap s9fb)
               (document-creation-time :before s10tui)
               (s10tui :overlap s10gx)
               (s10tui :overlap s10yf)
               (s10tui :overlap s10xia)
               (document-creation-time :before s10wd)
               (s10wd :contained s10fb)
               (document-creation-time :before s10dd2)
               (s10dd2 :contained s10xia)
               (past-reference :overlap s4e)
               (present-reference :overlap s7mu))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3pz)
            (author :full-affirmative s3zs)
            (author :full-affirmative s4a)
            (author :full-affirmative s4c)
            (author :full-affirmative s4l)
            (author :full-affirmative s4o)
            (author :full-affirmative s5pe)
            (author :full-affirmative s5b)
            (author :full-affirmative s5x)
            (author :full-affirmative s5rd)
            (author :full-affirmative s5op)
            (author :full-affirmative s6s)
            (author :full-affirmative s6sh)
            (author :full-affirmative s7zh)
            (author :full-affirmative s7acq)
            (author :full-affirmative s7sell)
            (author :full-affirmative s7tui)
            (author :full-affirmative s7jj)
            (author :full-affirmative s7zd)
            (author :full-affirmative s8xia)
            (author :full-affirmative s8tui)
            (author :full-affirmative s8sh)
            (author :full-affirmative s8bao)
            (author :full-affirmative s8die)
            (author :full-affirmative s9tz)
            (author :full-affirmative s9jz)
            (author :full-negative s9fb)
            (author :full-affirmative s10tui)
            (author :full-affirmative s10gx)
            (author :full-affirmative s10xg)
            (author :full-affirmative s10yf)
            (author :full-affirmative s10ty)
            (author :full-affirmative s10xia)
            (author :full-affirmative s10fb))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s4ap)
            (s4ap :same-entity s5ap)
            (s5ap :same-entity s6p)
            (s6p :same-entity s8ap)
            (s8ap :same-entity s9ap)
            (s9ap :same-entity s10p)
            (s1pr :same-entity s2pr)
            (s2pr :same-entity s8avp)
            (s1d :same-entity s3d)
            (s3d :same-entity s6xs)
            (s3t :same-entity s4h)
            (s4h :same-entity s5h)
            (s1t :same-event s2f)
            (s2f :same-event s8tui)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 增强 :mod 现实; 装置 :mod 首款; 首款
  you have, the gold does not: 装置 :mod 现实; 装置 :possessor company; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :temporal date-entity; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 发布-01 :temporal date-entity; date-entity :timezone 时间; 时间; 时间 :mod 西岸; 时间 :mod country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 搭载-01 :aspect state; 荧幕 :affectee 眼睛; 配置-01 :aspect state; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: 搭载-01 :aspect performance; 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :aspect performance; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; have-91 :ARG1 显示器; 展示-01 :ARG0 荧幕; 展示-01 :aspect performance; 展示-01 :mod 可; 可; 眼部 :possessor 用家; have-91 :place 正面; 显示器 :part 正面
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 传闻 :mod 早前; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; 控制-01 :aspect state; and :op3 and; 连线-01 :ARG1 product; product; product :name name; name :op1 "Mac"; name :op2 "电脑"; product :possessor company ... (6 more)
  you have, the gold does not: 相同-01 :ARG1 控制-01; 控制-01 :aspect performance; 控制-01 :mod 可; 可; 控制-01 :instrument 透过-01; 透过-01; 透过-01 :aspect performance; 透过-01 :ARG1 and; 相同-01 :ARG2 传闻; 传闻 :temporal 早前; and :op2 and; 连线-01 :aspect performance; 连线-01 :ARG0 头盔; 连线-01 :mod 能够 ... (8 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product; product; product :name name; name ... (15 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :mod M2; M2; 处理器 :possessor company; 表示-01 :aspect performance; 表示-01 :ARG0 company; 减少-01 :aspect performance; 减少-01 :quote 表示-01; 减少-01 :mod 可; 可; 减少-01 :ARG0 处理器; 处理器 ... (16 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 上市-01 :aspect performance; 指-02 :aspect state
  you have, the gold does not: 指-02 :aspect performance; 上市-01 :aspect process; 上市-01 :quote 指-02; 上市-01 :mod 会; 会
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; 头盔 :mod and; and; and :op1 现实; 现实; 现实 :mod 虚拟; 虚拟; identity-91 :ARG1 现实; name :op1 "VR"; and :op2 现实; 现实; 现实 :mod 增强 ... (41 more)
  you have, the gold does not: 主导-01 :aspect state; 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 市场 :mod VR; VR; 市场 :mod AR; AR; 头盔 :possessor company; 级 :mod 高端; identity-91 :ARG1 头盔; have-value-91 :ARG1 头盔; have-value-91; have-value-91 :ARG2 monetary-quantity ... (27 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元; 报-01 :temporal 收市 ... (4 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; have-value-91 :ARG1 高位; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :aspect performance ... (14 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就
  you have, the gold does not: and :op1 投入-01; include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and; and :op3 等; 等; 竞逐-01 :aspect performance; and :op2 发布-01; 发布-01 :mod 就
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 电脑 :mod 笔记本; 笔记本; 笔记本 :mod 个人; 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01 ... (39 more)
  you have, the gold does not: and :op1 None; None; None :ARG1 推出-01; 推出-01 :mod 还; 还; 推出-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 推出-01 :ARG1 版本; 版本 :mod distance-quantity; distance-quantity; distance-quantity :quant 15; distance-quantity :unit 吋; 电脑 :mod None ... (41 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :neutral-affirmative 操作-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)) ... (24 more)
  you have, the gold does not: (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 发布-01(s2)); (company(s1) :same-entity company(s2)); (装置(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap 展示-01(s3)); (author :neutral-affirmative 展示-01(s3)); (document-creation-time :overlap 相同-01(s4)); (相同-01(s4) :overlap 控制-01(s4)); (控制-01(s4) :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (author :full-affirmative 透过-01(s4)); (author :full-affirmative 操作-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :overlap 配有-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (表示-01(s5) :overlap 研发-01(s5)); (表示-01(s5) :overlap 不适-01(s5)); (表示-01(s5) :overlap 操作-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 不适-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)); (头盔(s4) :same-entity 头盔(s5)) ... (39 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; 装置 :mod 首款; 首款
  you have, the gold does not: 装置 :possessor company; 装置 :mod 现实; 现实 :mod 增强; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 款; 款
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :mod 西岸; 西岸 :place country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :mod 各; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; have-91 :place 正面; 正面 :possessor 头盔; and :op4 展示-01; 展示-01 :aspect state; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :mod 可; 可
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 传闻 :mod 早前; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; name :op2 "电脑"; product :possessor company; and :op2 操作-01; 操作-01 :ARG1 product; 操作-01 :instrument s4x17 ... (1 more)
  you have, the gold does not: 相同-01 :ARG1 implicit-argument; implicit-argument; 相同-01 :ARG2 传闻; 传闻 :temporal 早前; 控制-01 :instrument and; 控制-01 :mod 可; 可; and :op3 连线-01; 连线-01 :ARG0 头盔; 连线-01 :mod 能够; 能够; and :op4 操作-01; 操作-01 :ARG0 头盔; 操作-01 :ARG1 电脑 ... (3 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product; product; product :name name; name ... (12 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :possessor company; 处理器 :mod M2; M2; 表示-01 :aspect performance; 表示-01 :ARG0 company; 减少-01 :quote 表示-01; 减少-01 :mod 可; 可; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod R1 ... (11 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 上市-01 :aspect performance; 上市-01 :temporal 初; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 指-02 :aspect performance; 上市-01 :aspect process; 上市-01 :quote 指-02; 上市-01 :mod 会; 会; 上市-01 :temporal 明年; 明年 :mod 初
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; 头盔 :mod name; 头盔 :mod 高端; 售卖-01 :place country; name; 售卖-01 :value money-quantity; money-quantity ... (32 more)
  you have, the gold does not: 主导-01 :aspect state; 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 头盔 :possessor company; 级 :mod 高端; identity-91 :ARG1 头盔; have-value-91 :ARG1 头盔; have-value-91; have-value-91 :ARG2 monetary-quantity ... (36 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01; 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (7 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :aspect performance; 下跌-02 :ARG0 股价; 股价 :possessor company; 下跌-02 :source 高位; have-value-91 :ARG1 高位; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 下跌-02 :temporal 后 ... (17 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; 平台 :mod 智能; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就
  you have, the gold does not: and :op1 投入-01; 投入-01 :aspect activity; include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and; and :op3 等; 等; 竞逐-01 :aspect activity; 竞逐-01 :ARG0 巨擎; 对话 :mod 智能; and :op2 发布-01; 发布-01 :mod 就
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 操作 :mod 平台; 平台 :mod 各个; and :op2 研发-01 ... (23 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 推出-01 :mod 还; 还; 推出-01 :ARG1 版本; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄 ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :neutral-affirmative 连线-01(s4)); (author :neutral-affirmative 操作-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)); (售卖-01(s7) :after 定价-01(s7)) ... (26 more)
  you have, the gold does not: (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap 展示-01(s3)); (author :full-affirmative 展示-01(s3)); (装置(s1) :same-entity 显示器(s3)); (document-creation-time :overlap 控制-01(s4)); (控制-01(s4) :overlap 相同-01(s4)); (控制-01(s4) :overlap 操作-01(s4)); (past-reference :overlap 早前(s4)); (author :full-affirmative 连线-01(s4)); (author :full-affirmative 操作-01(s4)); (company(s2) :same-entity company(s4)); (头盔(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (表示-01(s5) :overlap 研发-01(s5)); (表示-01(s5) :overlap 操作-01(s5)); (author :full-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)); (头盔(s4) :same-entity 头盔(s5)); (document-creation-time :before 明年(s6)) ... (38 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1f / 发布-01
        :ARG0 (s1g / government-organization
            :name (s1n / name :op1 "政府")
            :mod (s1c / country :name (s1n2 / name :op1 "中国")))
        :ARG1 (s1w / 文件
            :temporal (s1y / date-entity :year 2023)
            :mod (s1z / 中央)
            :ord (s1o / ordinal-entity :value 1))
        :temporal (s1d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op2 (s1e / 强调-01
        :ARG0 s1w
        :ARG1 (s1r / 任务
            :topic (s1x / 振兴-01 :ARG1 (s1v / 乡村)))
        :aspect performance)
    :op3 (s1q / 提及-01
        :ARG0 s1w
        :ARG1 (s1t / 整治-01
            :mod (s1o2 / 要)
            :ARG1 (s1k / 问题
                :place (s1j / 农村)
                :topic (s1l / 彩礼 :mod (s1m / 天价)))
            :aspect process)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2e / 发布-01
        :ARG0 (s2g / 政府 :mod (s2p / 地方) :quant (s2q / 部分))
        :ARG1 (s2f / 文件)
        :temporal (s2b / 此前)
        :mod (s2r / 也)
        :aspect performance)
    :op2 (s2h / 禁止-01
        :ARG1 (s2j / 收取-01
            :ARG1 (s2k / 彩礼 :mod (s2l / 天价))
            :aspect habitual)
        :aspect habitual)
    :op3 (s2n / 要求-02
        :ARG0 s2g
        :ARG2 (s2t / 摒弃-01
            :ARG1 (s2u / 习俗 :mod (s2v / 这) :unit (s2x / 种) :ARG0-of (s2w / 落后-01)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3b / 带-03
    :topic (s3z / 专题 :mod (s3y / 新闻) :mod (s3x / 本期))
    :ARG0 (s3r / 记者
        :possessor (s3n / newspaper :name (s3nn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3p / person :refer-person 2nd :refer-number singular)
    :ARG2 (s3u / 了解-01
        :ARG0 s3p
        :ARG1 (s3i / 情况
            :mod (s3a / 实际)
            :topic (s3w / 彩礼 :possessor (s3c / country :name (s3cn / name :op1 "中国")))))
    :mod (s3v / 将)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗 :quant (s4q / 一) :unit (s4u / 种))
        :place (s4m / 民间 :part-of (s4c / country :name (s4n / name :op1 "中国"))))
    :op2 (s4g / 给予-01
        :ARG0 (s4p / 新郎)
        :ARG1 (s4q2 / and
            :op1 (s4f / 财产 :quant (s4r / 一部分))
            :op2 (s4o / 首饰))
        :ARG2 (s4v / 新娘)
        :temporal (s4t / 结婚-01 :ARG0 (s4w / 男女))
        :purpose (s4y / 作为-02
            :ARG0 s4q2
            :ARG1 (s4z / 聘礼 :purpose (s4j / 结婚-01)))
        :aspect performance)
    :op3 (s4k / 称为-01
        :ARG1 s4x
        :ARG2 (s4e / 彩礼)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5p / 人 :mod (s5f / 夫妻) :quant (s5q / 二))
    :temporal (s5h / 婚后)
    :mod (s5g / 通常)
    :purpose (s5u / 用于-01
        :ARG1 s5c
        :ARG2 (s5k / 购置-01
            :ARG1 (s5m / or
                :op1 (s5j / 家具)
                :op2 (s5l / 用品 :mod (s5n / 生活)))))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6e / 一样-01
        :polarity -
        :ARG0 (s6c / 彩礼 :possessor (s6d / 地区 :ARG0-of (s6z / 不同-01)))
        :mod (s6g / 通常)
        :aspect state)
    :op2 (s6h / 决定-01
        :ARG0 (s6f / 女方)
        :ARG1 (s6i / 金额)
        :temporal (s6j / 前 :op1 (s6k / 结婚-01))
        :mod (s6l / 也)
        :mod (s6ab / 会)
        :manner (s6o / 视-01
            :ARG0 s6f
            :ARG1 (s6p / 条件 :possessor (s6q / 男方)))
        :aspect performance)
    :op3 (s6r / 出现-01
        :ARG1 (s6s / 习俗 :mod (s6t / 这) :unit (s6u / 种))
        :place (s6v / 地区
            :quant (s6w / 大部分)
            :part-of (s6x / country :name (s6y / name :op1 "中国")))
        :mod (s6aa / 均)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7h / have-cause-91
        :ARG1 (s7k / 困难-01
            :ARG1 (s7j / 结婚-01
                :place (s7c / country :name (s7n / name :op1 "中国")))
            :degree intensifier
            :aspect state)
        :ARG2 (s7a / and
            :op1 (s7i / 出现-01
                :ARG0 s7c
                :ARG1 (s7p / 现象 :mod (s7q / 萎缩-02 :ARG0 (s7r / 人口)))
                :aspect performance)
            :op2 (s7u / 均匀-01
                :polarity -
                :ARG0 (s7v / 比例 :possessor (s7w / 男女))
                :aspect state))
        :temporal (s7t / 近年)))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 促使-01
        :ARG0 (s8x / 情况 :mod (s8y / 这些))
        :ARG1 (s8f / 费用 :mod (s8fb / 彩礼))
        :ARG2 (s8g / 飙升-01 :ARG0 s8f)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8k / 彩礼 :mod (s8l / 平均) :place (s8m / 地区 :quant (s8mm / 部分)))
        :ARG1 (s8n / monetary-quantity :quant 14 :unit (s8nu / 万元) :mod (s8o / 惊人))
        :aspect performance)
    :op3 (s8r / 出现-01
        :mod (s8s / 甚至)
        :ARG1 (s8t / 情况
            :topic (s8a2 / and
                :op1 (s8u / 要求-02
                    :ARG0 (s8h / 家属 :possessor (s8i / 女方))
                    :ARG1 (s8j / 男方)
                    :ARG2 (s8e / 给予-01
                        :ARG0 s8j
                        :ARG1 (s8w / 钱
                            :mod (s8v / 彩礼)
                            :quant (s8q / at-least
                                :op1 (s8qq / monetary-quantity :quant 50 :unit (s8qu / 万元))))
                        :ARG2 s8i
                        :aspect performance)
                    :aspect performance)
                :op2 (s8ab / have-condition-91
                    :ARG1 (s8ac / 拒绝-01
                        :ARG0 s8h
                        :ARG1 (s8ad / 结婚-01 :ARG0 (s8ae / 双方 :mod (s8af / 男女)))
                        :aspect performance)
                    :ARG2 s8e)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "政府")
            :mod (s9c / country :name (s9cn / name :op1 "中国")))
        :ARG1 (s9p / 彩礼)
        :ARG2 (s9q / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9t / 治理-01 :ARG0 s9g :ARG1 s9p :mod (s9mm / 逐步))
        :mod (s9b / 便)
        :temporal (s9h / 后 :op1 (s9u / 进入-01 :ARG1 (s9y / date-entity :year 2000)))
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :temporal (s9x / date-entity :year 2023)
            :mod (s9z2 / 中央)
            :ord (s9o / ordinal-entity :value 1))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op4 (s9e / 提及-01
        :ARG0 s9w
        :ARG1 (s9r / 整治-01
            :mod (s9j / 要)
            :ARG1 (s9l / 问题
                :place (s9m / 农村)
                :topic (s9n / 彩礼 :mod (s9nn / 天价)))
            :aspect process)
        :mod (s9jj / 就)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10y / 意见
    :source (s10g / government-organization
        :name (s10gn / name :op1 "中共" :op2 "中央" :op3 "国务院"))
    :purpose (s10k / 做好-01
        :ARG1 (s10wk / 工作
            :mod (s10z / 重点)
            :temporal (s10yr / date-entity :year 2023)
            :topic (s10tu / 推进-01
                :mod (s10qq / 全面)
                :ARG1 (s10zx / 振兴-01 :ARG1 (s10zy / 乡村))))
        :aspect performance)
    :topic (s10a / and
        :quote (s10i / implicit-predicate)
        :op1 (s10h / 健全-01
            :quote s10i
            :aspect habitual
            :ARG1 (s10t / 体系
                :mod (s10g2 / 治理-01
                    :quote s10i
                    :place (s10v / 乡村)
                    :ARG0 (s10o / 党组织 :ARG0-of (s10l / 领导-01 :quote s10i)))))
        :op2 (s10j / 加强-01
            :quote s10i
            :aspect habitual
            :ARG1 (s10x / 建设-01
                :quote s10i
                :ARG1 (s10ww / 文明
                    :mod (s10xx / 精神)
                    :place (s10yy / 农村))))
        :op3 (s10m / 带头-01
            :quote s10i
            :aspect habitual
            :ARG0 (s10e / and
                :op1 (s10dang / 党员)
                :op2 (s10gan / 干部))
            :ARG1 (s10sf / 示范-01 :quote s10i :ARG0 s10e))
        :op4 (s10n / 开展-01
            :quote s10i
            :aspect habitual
            :ARG1 (s10p / 治理-01
                :quote s10i
                :mod (s10yz / 专项)
                :ARG1 (s10q / 问题
                    :mod (s10r / 突出)
                    :topic (s10s / and
                        :op1 (s10tt / 彩礼 :mod (s10uu / 高价))
                        :op2 (s10vv / 大操大办))
                    :place (s10ww2 / 领域 :mod (s10xx2 / 重点)))))
        :op5 (s10ab / 推进-01
            :quote s10i
            :aspect habitual
            :ARG1 (s10ac / 改革-01
                :quote s10i
                :ARG1 (s10ad / 习俗
                    :mod (s10ae / 丧葬)
                    :place (s10af / 农村))))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府 :mod (s11h / 地方))
        :ARG1 (s11i / 文件)
        :temporal (s11j / 此前)
        :mod (s11k / 也)
        :aspect performance)
    :op2 (s11l / 举行-01
        :ARG0 s11g
        :ARG1 (s11m / 活动 :mod (s11n / 相关))
        :aspect performance)
    :op3 (s11o / 禁止-01
        :ARG1 (s11p / 收取-01
            :ARG0 (s11q / 女方)
            :ARG1 (s11r / 彩礼 :mod (s11s / 天价))
            :aspect habitual)
        :aspect habitual)
    :op4 (s11t / 举办-01
        :ARG1 (s11u / 婚礼 :mod (s11v / 集体))
        :place (s11w / 体育馆)
        :mod (s11x / 并)
        :aspect performance)
    :op5 (s11y / 要求-02
        :ARG0 s11g
        :ARG1 s11q
        :ARG2 (s11aa / 签署-01
            :ARG0 s11q
            :ARG1 (s11ab / 承诺书 :mod (s11ac / 公开)))
        :aspect performance)
    :purpose (s11ad / 抵制-01
        :ARG1 (s11ae / 彩礼 :mod (s11af / 天价))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12c / 得到-01
            :polarity -
            :ARG0 (s12f / 举措 :mod (s12g / 这) :quant (s12z / 一))
            :ARG1 (s12d / 肯定)
            :aspect performance)
        :op2 (s12h / 回复-01
            :ARG0 (s12i / 网民 :quant (s12j / 大部分))
            :place (s12k / 下方 :op1 (s12l / 留言 :mod (s12m / 相关)))
            :aspect performance)
        :op3 (s12n / 认为-01
            :ARG0 s12i
            :ARG1 (s12o / identity-91
                :ARG1 s12f
                :ARG2 (s12s / 本末倒置))
            :aspect state)
        :op4 (s12t / 管理-01
            :ARG1 (s12u / 思想
                :mod (s12v / 重男轻女)
                :ARG1-of (s12w / 存在-01
                    :place (s12x / 中 :op1 (s12y / 民众))))
            :mod (s12ab / 应当)
            :mod (s12aa / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :overlap s1e)
               (s1f :overlap s1q)
               (s1f :before s2e)
               (s1f :before s11f)
               (document-creation-time :overlap s3b)
               (present-reference :overlap s4h)
               (present-reference :overlap s4g)
               (present-reference :overlap s4k)
               (present-reference :overlap s5a)
               (present-reference :overlap s5u)
               (present-reference :overlap s6e)
               (present-reference :overlap s6h)
               (present-reference :overlap s6r)
               (document-creation-time :overlap s7k)
               (s7k :overlap s7i)
               (document-creation-time :overlap s8d)
               (s8d :overlap s8p)
               (document-creation-time :before s9d)
               (s9d :overlap s9f)
               (s9f :overlap s9e)
               (document-creation-time :overlap s10k)
               (document-creation-time :overlap s12h))
    :modal ((root :modal author)
            (author :partial-affirmative s1t)
            (author :full-affirmative s1f)
            (author :full-affirmative s1e)
            (author :full-affirmative s1x)
            (author :full-affirmative s1q)
            (author :full-affirmative s2e)
            (author :full-affirmative s2h)
            (author :full-affirmative s2j)
            (author :full-affirmative s2n)
            (author :full-affirmative s2t)
            (author :full-affirmative s2w)
            (author :full-affirmative s3b)
            (author :full-affirmative s3u)
            (author :full-affirmative s4h)
            (author :full-affirmative s4g)
            (author :full-affirmative s4t)
            (author :full-affirmative s4y)
            (author :full-affirmative s4j)
            (author :full-affirmative s4k)
            (author :full-affirmative s5a)
            (author :full-affirmative s5u)
            (author :full-affirmative s5k)
            (author :full-negative s6e)
            (author :full-affirmative s6h)
            (author :full-affirmative s6o)
            (author :full-affirmative s6r)
            (author :full-affirmative s6k)
            (author :full-affirmative s7k)
            (author :full-affirmative s7i)
            (author :full-affirmative s7j)
            (author :full-negative s7u)
            (author :full-affirmative s8p)
            (author :full-affirmative s8g)
            (author :full-affirmative s8d)
            (author :full-affirmative s8r)
            (author :full-affirmative s8u)
            (author :full-affirmative s8e)
            (author :full-affirmative s8ac)
            (author :full-affirmative s9v)
            (author :full-affirmative s9k)
            (author :full-affirmative s9t)
            (author :full-affirmative s9f)
            (author :full-affirmative s9e)
            (author :full-affirmative s9r)
            (author :full-affirmative s9u)
            (author :full-affirmative s10h)
            (author :full-affirmative s10j)
            (author :full-affirmative s10m)
            (author :full-affirmative s10n)
            (author :full-affirmative s10ab)
            (author :full-affirmative s10k)
            (author :full-affirmative s10x)
            (author :full-affirmative s10sf)
            (author :full-affirmative s10p)
            (author :full-affirmative s10ac)
            (author :full-affirmative s10l)
            (author :full-affirmative s11f)
            (author :full-affirmative s11l)
            (author :full-affirmative s11o)
            (author :full-affirmative s11p)
            (author :full-affirmative s11t)
            (author :full-affirmative s11y)
            (author :full-affirmative s11aa)
            (author :full-affirmative s11ad)
            (author :full-negative s12c)
            (author :full-affirmative s12h)
            (author :full-affirmative s12n)
            (author :full-affirmative s12t)
            (author :partial-affirmative s12ab))
    :coref ((s1g :same-entity s9g)
            (s1w :same-entity s9w)
            (s1f :same-event s9f)
            (s1q :same-event s9e)
            (s1l :same-entity s2k)
            (s2k :same-entity s4e)
            (s4e :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8k)
            (s8k :same-entity s9p)
            (s9p :same-entity s11r)
            (s2g :same-entity s11g)
            (s2u :same-entity s4x)
            (s4x :same-entity s6s)
            (s1c :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s6x)
            (s6x :same-entity s7c)
            (s7c :same-entity s9c)
            (s6f :same-entity s8i)
            (s8i :same-entity s11q)
            (s6q :same-entity s8j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1f / 发布-01
        :ARG0 (s1g / government-organization
            :name (s1gn / name :op1 "政府")
            :mod (s1c / country
                :name (s1cn / name :op1 "中国")))
        :ARG1 (s1d / 文件
            :mod (s1z / 中央)
            :ord (s1o / ordinal-entity :value 1))
        :temporal (s1dt / date-entity :year 2023 :month 2)
        :aspect performance)
    :op2 (s1q / 强调-01
        :ARG0 s1d
        :ARG1 (s1r / 任务
            :mod (s1v / 振兴-01 :ARG1 (s1x / 乡村)))
        :aspect performance)
    :op3 (s1p / 提及-01
        :ARG0 s1d
        :ARG1 (s1i / 整治-01
            :mod (s1m / 要)
            :ARG1 (s1pb / 问题
                :topic (s1ct / 彩礼 :mod (s1tj / 天价))
                :place (s1ng / 农村))
            :aspect process)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2f / 发布-01
        :ARG0 (s2g / government-organization
            :name (s2gn / name :op1 "政府")
            :mod (s2d / 地方)
            :quant (s2p / 部分))
        :ARG1 (s2w / 文件)
        :temporal (s2b / 此前)
        :mod (s2e / 也)
        :aspect performance)
    :op2 (s2c / 禁止-01
        :ARG0 s2g
        :ARG1 (s2k / 收取-01
            :ARG1 (s2q / 彩礼 :mod (s2t / 天价))
            :aspect performance)
        :aspect performance)
    :op3 (s2r / 要求-02
        :ARG0 s2g
        :ARG2 (s2x / 摒弃-01
            :ARG1 (s2y / 习俗
                :mod (s2z / 这)
                :unit (s2u / 种)
                :ARG1-of (s2o / 落后-01 :aspect state))
            :aspect performance)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3f / 带-03
    :ARG0 (s3j / 记者
        :mod (s3n / newspaper
            :name (s3nn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3y / person :refer-person 2nd)
    :ARG2 (s3l / 了解-01
        :ARG1 (s3q / 情况
            :mod (s3sj / 实际)
            :topic (s3cl / 彩礼
                :place (s3cn / country
                    :name (s3cnn / name :op1 "中国"))))
        :aspect performance)
    :mod (s3jj / 将)
    :topic (s3p / 专题
        :mod (s3b / 本期)
        :mod (s3xn / 新闻))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4m / 民间
            :place (s4c / country
                :name (s4cn / name :op1 "中国")))
        :ARG2 (s4x / 习俗 :quant 1 :unit (s4u / 种))
        :aspect state)
    :op2 (s4g / 给予-01
        :ARG0 (s4xl / 新郎)
        :ARG1 (s4and / and
            :op1 (s4cai / 财产 :quant (s4yb / 一部分))
            :op2 (s4sh / 首饰))
        :ARG2 (s4xn / 新娘)
        :temporal (s4j / 结婚-01
            :ARG0 (s4nn / 男女)
            :aspect performance)
        :purpose (s4zw / 作为-02
            :ARG1 s4cai
            :ARG2 (s4lj / 聘礼 :mod (s4jh / 结婚)))
        :mod (s4jj / 将)
        :aspect performance)
    :op3 (s4ch / 称为-01
        :ARG1 s4x
        :ARG2 (s4cl2 / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5cl / 彩礼)
    :ARG2 (s5r / 人
        :quant 2
        :mod (s5fq / 夫妻))
    :temporal (s5h / 婚后)
    :mod (s5t / 通常)
    :purpose (s5y / 用于-01
        :ARG1 (s5g / 购置-01
            :ARG1 (s5or / or
                :op1 (s5jj / 家具)
                :op2 (s5yp / 用品 :mod (s5sh / 生活)))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :ARG1 (s6cl / 彩礼
            :place (s6dq / 地区 :mod (s6bt / 不同)))
        :mod (s6tt / 通常)
        :polarity -
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6fv / 女方)
        :ARG1 (s6je / 金额)
        :temporal (s6qj / 前
            :op1 (s6jh / 结婚-01
                :ARG0 s6fv
                :aspect performance))
        :manner (s6sh / 视-01
            :ARG0 s6fv
            :ARG1 (s6tj / 条件
                :possessor (s6nf / 男方))
            :aspect performance)
        :mod (s6hu / 也)
        :mod (s6hh / 会)
        :aspect performance)
    :op3 (s6c / 出现-01
        :ARG1 (s6xi / 习俗
            :mod (s6zh / 这)
            :unit (s6zz / 种))
        :place (s6dd / 地区
            :quant (s6dy / 大部分)
            :part-of (s6zg / country
                :name (s6zgn / name :op1 "中国")))
        :mod (s6jj / 均)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7hc / have-cause-91
        :ARG1 (s7k / 困难-01
            :ARG1 (s7j / 结婚-01
                :place (s7c / country
                    :name (s7cn / name :op1 "中国")))
            :degree intensifier
            :temporal (s7jn / 近年)
            :aspect state)
        :ARG2 (s7a / and
            :op1 (s7ch / 出现-01
                :ARG0 s7c
                :ARG1 (s7xx / 现象
                    :ARG1-of (s7wz / 萎缩-01
                        :ARG1 (s7rk / 人口)
                        :aspect state))
                :aspect performance)
            :op2 (s7bl / 均匀-01
                :ARG1 (s7bl2 / 比例 :mod (s7nn / 男女))
                :polarity -
                :mod (s7qie / 且)
                :aspect state))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 促使-01
        :ARG0 (s8q / 情况 :mod (s8z / 这些))
        :ARG1 (s8fe / 费用 :mod (s8cz / 彩礼))
        :ARG2 (s8fs / 飙升-01
            :ARG0 s8fe
            :aspect performance)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8cz2 / 彩礼
            :mod (s8p2 / 平均)
            :place (s8dd / 地区 :quant (s8bf / 部分)))
        :ARG1 (s8mq / monetary-quantity
            :quant 14
            :unit (s8wy / 万元)
            :ARG1-of (s8jr / 惊人-01 :aspect state))
        :aspect performance)
    :op3 (s8ex / 出现-01
        :ARG1 (s8hc / have-condition-91
            :ARG1 (s8rj / 拒绝-01
                :ARG0 (s8nm / 男方)
                :ARG1 (s8jh / 结婚-01
                    :ARG0 (s8sd / 双方 :mod (s8nn / 男女))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s8yq / 要求-02
                :ARG0 (s8jz / 家属
                    :possessor (s8nf / 女方))
                :ARG2 (s8gy / 给予-01
                    :ARG0 s8nm
                    :ARG1 (s8qj / 钱
                        :mod (s8cz3 / 彩礼)
                        :quant (s8zl / 至少 :op1 50)
                        :unit (s8wn / 万元))
                    :aspect performance)
                :aspect performance))
        :mod (s8sh / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9sh / 视-02
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "政府")
            :mod (s9c / country
                :name (s9cn / name :op1 "中国")))
        :ARG1 (s9cl / 彩礼)
        :ARG2 (s9lp / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9z / 治理-01
            :ARG0 s9g
            :ARG1 s9cl
            :mod (s9bu / 逐步)
            :aspect performance)
        :temporal (s9hh / 后
            :op1 (s9jn / 进入-01
                :ARG1 (s9yr / date-entity :year 2000)
                :aspect performance))
        :mod (s9bi / 便)
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9d / 文件
            :mod (s9zh / 中央)
            :ord (s9o / ordinal-entity :value 1))
        :temporal (s9dt / date-entity :year 2023 :month 2)
        :aspect performance)
    :op4 (s9t / 提及-01
        :ARG0 s9d
        :ARG1 (s9i / 整治-01
            :mod (s9mm / 要)
            :ARG1 (s9pb / 问题
                :topic (s9ct / 彩礼 :mod (s9tj / 天价))
                :place (s9ng / 农村))
            :aspect process)
        :mod (s9jj / 就)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10j / 健全-01
        :ARG1 (s10t / 体系
            :mod (s10zl / 治理-01
                :ARG1 (s10lh / 乡村)
                :aspect habitual)
            :ARG1-of (s10ld / 领导-01
                :ARG0 (s10dz / 组织 :mod (s10dg / 党))
                :aspect habitual))
        :aspect habitual
        :quote (s10r / implicit-predicate))
    :op2 (s10m / 加强-01
        :ARG1 (s10jj / 建设-01
            :ARG1 (s10wm / 文明
                :mod (s10jn / 精神)
                :place (s10ng / 农村))
            :aspect habitual)
        :aspect habitual
        :quote s10r)
    :op3 (s10sf / 示范-01
        :ARG0 (s10dy / and
            :op1 (s10dl / 党员)
            :op2 (s10gb / 干部))
        :mod (s10dt / 带头)
        :aspect habitual
        :quote s10r)
    :op4 (s10x / 开展-01
        :ARG1 (s10zz / 治理-01
            :ARG1 (s10wt / 问题
                :mod (s10tu / 突出)
                :place (s10lt / 领域 :mod (s10zg / 重点))
                :topic (s10and / and
                    :op1 (s10cl / 彩礼 :mod (s10gj / 高价))
                    :op2 (s10dc / 大操大办)))
            :mod (s10zj / 专项)
            :aspect habitual)
        :mod (s10jz / 扎实)
        :aspect habitual
        :quote s10r)
    :op5 (s10tj / 推进-01
        :ARG1 (s10gx / 改革-01
            :ARG1 (s10sy / 习俗
                :mod (s10sa / 丧葬)
                :place (s10xc / 农村)))
        :aspect habitual
        :quote s10r)
    :quote s10r)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / government-organization
            :name (s11gn / name :op1 "政府")
            :mod (s11d / 地方))
        :ARG1 (s11w / 文件)
        :temporal (s11b / 此前)
        :mod (s11e / 也)
        :aspect performance)
    :op2 (s11j / 举行-01
        :ARG0 s11g
        :ARG1 (s11hd / 活动 :mod (s11xg / 相关))
        :aspect performance)
    :op3 (s11c / 禁止-01
        :ARG0 s11g
        :ARG1 (s11sq / 收取-01
            :ARG0 (s11fq / 女方)
            :ARG1 (s11q / 彩礼 :mod (s11t / 天价))
            :aspect performance)
        :aspect performance)
    :op4 (s11y / 举办-01
        :ARG1 (s11wd / 婚礼 :mod (s11jt / 集体))
        :place (s11tg / 体育馆)
        :mod (s11bg / 并)
        :aspect performance)
    :op5 (s11r / 要求-02
        :ARG0 s11g
        :ARG2 (s11sz / 签署-01
            :ARG0 s11fq
            :ARG1 (s11cn / 承诺书 :mod (s11gk / 公开))
            :aspect performance)
        :purpose (s11zw / 抵制-01
            :ARG0 s11fq
            :ARG1 s11q
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / but-91
        :ARG1 (s12g / 得到-01
            :ARG1 (s12k / 肯定-01
                :ARG1 (s12j / 举措
                    :mod (s12z / 这)
                    :quant 1)
                :aspect state)
            :polarity -
            :mod (s12bc / 并)
            :aspect performance))
    :op2 (s12m / 回复-03
        :ARG0 (s12n / 网民 :quant (s12dm / 大部分))
        :ARG1 (s12lm / 留言 :mod (s12xg / 相关))
        :place (s12xa / 下方 :op1 s12lm)
        :aspect performance)
    :op3 (s12c / 认为-01
        :ARG0 s12n
        :ARG1 (s12x / 本末倒置-01
            :ARG1 s12j
            :aspect state)
        :aspect state)
    :op4 (s12y / 管理-01
        :ARG1 (s12th / 思想
            :mod (s12zn / 重男轻女)
            :ARG1-of (s12ex / 存在-01
                :place (s12ar / 中
                    :op1 (s12md / 民众))
                :aspect state))
        :mod (s12ap / 应当)
        :mod (s12xn / 先)
        :aspect process))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1p)
               (s1f :after s2f)
               (document-creation-time :overlap s3f)
               (present-reference :overlap s4e)
               (s4e :overlap s4g)
               (present-reference :overlap s5j)
               (present-reference :overlap s6y)
               (s6y :overlap s6j)
               (s6y :overlap s6c)
               (document-creation-time :overlap s7k)
               (document-creation-time :before s8p)
               (s8p :overlap s8ex)
               (document-creation-time :before s9dt)
               (s9dt :overlap s9f)
               (s9f :after s8p)
               (s9f :after s11f)
               (present-reference :overlap s10j)
               (document-creation-time :before s11f)
               (s12g :after s11f))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1p)
            (author :full-affirmative s1i)
            (author :full-affirmative s2f)
            (author :full-affirmative s2c)
            (author :full-affirmative s2k)
            (author :full-affirmative s2r)
            (author :full-affirmative s2x)
            (author :full-affirmative s2o)
            (author :full-affirmative s3f)
            (author :full-affirmative s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4ch)
            (author :full-affirmative s4zw)
            (author :full-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-affirmative s6j)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6c)
            (author :full-affirmative s6jh)
            (author :full-negative s6y)
            (author :full-affirmative s7k)
            (author :full-affirmative s7j)
            (author :full-affirmative s7ch)
            (author :full-affirmative s7wz)
            (author :full-negative s7bl)
            (author :full-affirmative s8p)
            (author :full-affirmative s8fs)
            (author :full-affirmative s8d)
            (author :full-affirmative s8jr)
            (author :full-affirmative s8ex)
            (author :full-affirmative s8rj)
            (author :full-affirmative s8jh)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8gy)
            (author :full-affirmative s9sh)
            (author :full-affirmative s9k)
            (author :full-affirmative s9z)
            (author :full-affirmative s9jn)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9i)
            (author :full-affirmative s10j)
            (author :full-affirmative s10m)
            (author :full-affirmative s10sf)
            (author :full-affirmative s10x)
            (author :full-affirmative s10tj)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11c)
            (author :full-affirmative s11y)
            (author :full-affirmative s11r)
            (author :full-affirmative s11sz)
            (author :full-affirmative s11zw)
            (author :full-negative s12g)
            (author :full-affirmative s12k)
            (author :full-affirmative s12m)
            (author :full-affirmative s12c)
            (author :full-affirmative s12x)
            (author :full-affirmative s12y)
            (author :full-affirmative s12ex))
    :coref ((s1g :same-entity s9g)
            (s1d :same-entity s9d)
            (s1c :same-entity s3cn)
            (s3cn :same-entity s4c)
            (s4c :same-entity s6zg)
            (s6zg :same-entity s7c)
            (s2y :same-entity s4x)
            (s4x :same-entity s6xi)
            (s4cl2 :same-entity s5cl)
            (s5cl :same-entity s6cl)
            (s6cl :same-entity s8cz)
            (s8cz :same-entity s9cl)
            (s9cl :same-entity s10cl)
            (s10cl :same-entity s11q)
            (s6fv :same-entity s8nf)
            (s8nf :same-entity s11fq)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: country :possessor government-organization; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity; 发布-01 :purpose 强调-01; 任务 :mod 振兴-01; 振兴-01 :aspect imperfective ... (1 more)
  you have, the gold does not: and; and :op1 发布-01; government-organization :mod country; 文件 :temporal date-entity; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 发布-01 :temporal date-entity; and :op2 强调-01; 强调-01 :ARG0 文件; 任务 :topic 振兴-01; 强调-01 :aspect performance; and :op3 提及-01; 提及-01 :ARG0 文件 ... (5 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01 ... (9 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :aspect habitual; 禁止-01 :aspect habitual; and :op3 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG2 摒弃-01; 习俗 :mod 这 ... (6 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 了解-01 :aspect process; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd" ... (4 more)
  you have, the gold does not: 带-03; 带-03 :topic 专题; 专题 :mod 本期; 带-03 :ARG0 记者; 记者 :possessor newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :possessor country; 带-03 :mod 将; 带-03 :aspect performance
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: 习俗 :quant 1; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; 给予-01 :purpose 聘礼; 聘礼 :mod 结婚; 结婚; 给予-01 :temporal 时 ... (3 more)
  you have, the gold does not: 习俗 :quant 一; 一; country :part 民间; 给予-01 :ARG1 and; 给予-01 :ARG2 新娘; 给予-01 :temporal 结婚-01; 给予-01 :purpose 作为-02; 作为-02; 作为-02 :ARG0 and; 作为-02 :ARG1 聘礼; 聘礼 :purpose 结婚-01; 结婚-01; 给予-01 :aspect performance; and :op3 称为-01 ... (2 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品; 购置-01 :aspect habitual; 交还-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 人; 人; 人 :mod 夫妻; 人 :quant 二; 二; 交还-01 :mod 通常; 通常; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品; 交还-01 :aspect performance
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01 ... (5 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 彩礼 :possessor 地区; 不同-01 :ARG0 地区; 不同-01; 一样-01 :mod 通常; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 决定-01 :mod 会; 会 ... (11 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; 均匀-01 :ARG1 比例; 比例 :mod 男女; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚 ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 困难-01 :degree intensifier; 困难-01 :aspect state; have-cause-91 :ARG2 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-02; 萎缩-02; 萎缩-02 :ARG0 人口 ... (4 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01; 给予-01 :ARG1 monetary-quantity; monetary-quantity :mod 彩礼 ... (9 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; 出现-01 :mod 甚至; 甚至; 出现-01 :ARG1 情况; 情况 :topic and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 家属 ... (21 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :manner 逐步; 治理-02 :aspect activity; 发布-01 :ARG1 literature ... (11 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 government-organization; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG0 government-organization; 开始-01 :ARG1 治理-01; 治理-01; 治理-01 :ARG0 government-organization; 治理-01 :ARG1 彩礼; 治理-01 :mod 逐步 ... (27 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; 加强-01 :aspect process; and :op3 and; and :op1 带头-01; 带头-01 :ARG1 示范; 示范 ... (34 more)
  you have, the gold does not: 意见 :source government-organization; 意见 :purpose 做好-01; 工作 :temporal date-entity; 工作 :topic 推进-01; 推进-01 :ARG1 振兴-01; 振兴-01; 振兴-01 :ARG1 乡村; 做好-01 :aspect performance; 意见 :topic and; and :quote implicit-predicate; implicit-predicate; 健全-01 :quote implicit-predicate; 健全-01 :aspect habitual; 体系 :mod 治理-01 ... (27 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 禁止-01 :ARG0 政府; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01 ... (6 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 收取-01 :aspect habitual; 禁止-01 :aspect habitual; and :op4 举办-01; 举办-01 :mod 并; 并; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01 ... (3 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 举措 :quant 1; but-91 :ARG2 and; and :op1 回复-01; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance; 下方 :part 留言; and :op2 管理-01; 中 :part 民众 ... (6 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 举措 :quant 一; 一; and :op2 回复-01; 下方 :op1 留言; and :op3 认为-01; 认为-01; 认为-01 :ARG0 网民; 认为-01 :ARG1 identity-91; identity-91 :ARG1 举措; identity-91 :ARG2 本末倒置; 认为-01 :aspect state; and :op4 管理-01 ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 整治-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)) ... (66 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (author :partial-affirmative 整治-01(s1)); (发布-01(s1) :before 发布-01(s2)); (author :full-affirmative 要求-02(s2)); (author :full-affirmative 落后-01(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (author :full-affirmative 带-03(s3)); (country(s1) :same-entity country(s3)); (present-reference :overlap have-91(s4)); (present-reference :overlap 给予-01(s4)); (present-reference :overlap 称为-01(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (author :full-affirmative 结婚-01(s4)); (彩礼(s2) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (country(s3) :same-entity country(s4)); (present-reference :overlap 交还-01(s5)); (present-reference :overlap 用于-01(s5)); (author :full-affirmative 用于-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (present-reference :overlap 决定-01(s6)); (present-reference :overlap 出现-01(s6)); (author :full-affirmative 结婚-01(s6)); (彩礼(s5) :same-entity 彩礼(s6)) ... (38 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: country :possessor government-organization; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity; date-entity; date-entity :year 2023; 发布-01 :purpose 强调-01 ... (2 more)
  you have, the gold does not: and; and :op1 发布-01; government-organization :mod country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 发布-01 :temporal date-entity; and :op2 强调-01; 强调-01 :ARG0 文件; 强调-01 :aspect performance; and :op3 提及-01; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼 ... (3 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01; 习俗 :mod 落后; 落后; 习俗 :mod 这种; 这种; 要求-01 :place s2d; s2d; 要求-01 :aspect performance; and :temporal 此前
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :ARG0 government-organization; 禁止-01 :aspect performance; and :op3 要求-02; 要求-02; 要求-02 :ARG0 government-organization; 要求-02 :ARG2 摒弃-01; 习俗 :mod 这; 这; 习俗 :unit 种; 种; 落后-01 :ARG1 习俗 ... (3 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 了解-01 :aspect process; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd" ... (4 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; 带-03 :ARG2 了解-01; 彩礼 :place country; 了解-01 :aspect performance; 带-03 :mod 将; 带-03 :topic 专题; 专题 :mod 本期; 带-03 :aspect performance
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; 给予-01 :purpose 聘礼 ... (4 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; exist-91 :aspect state; 给予-01 :ARG1 and; 给予-01 :ARG2 新娘; 给予-01 :temporal 结婚-01; 结婚-01 :aspect performance; 给予-01 :purpose 作为-02; 作为-02; 作为-02 :ARG1 财产; 作为-02 :ARG2 聘礼 ... (6 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品; 购置-01 :aspect habitual; 交还-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 人; 人; 人 :quant 2; 人 :mod 夫妻; 交还-01 :mod 通常; 通常; 用于-01 :ARG1 购置-01; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品; 购置-01 :aspect performance; 用于-01 :aspect performance; 交还-01 :aspect performance
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01; 习俗 :mod 这种; 这种; 地区 :mod country; country :mod 大部分 ... (1 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :mod 通常; 一样-01 :polarity -; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :ARG0 女方; 结婚-01 :aspect performance; 条件 :possessor 男方; 视-01 :aspect performance; 决定-01 :mod 会; 会 ... (10 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 困难-01 :degree intensifier; 困难-01 :temporal 近年; 困难-01 :aspect state; have-cause-91 :ARG2 and; 出现-01 :ARG0 country; 萎缩-01 :ARG1 现象; 萎缩-01 ... (5 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01 ... (16 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; 惊人-01 :ARG1 monetary-quantity; 惊人-01; 惊人-01 :aspect state; 出现-01 :ARG1 have-condition-91; have-condition-91; have-condition-91 :ARG1 拒绝-01; 拒绝-01 :ARG0 男方 ... (22 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :manner 逐步; 治理-02 :aspect activity; 发布-01 :ARG1 literature ... (12 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 government-organization; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG0 government-organization; 开始-01 :ARG1 治理-01; 治理-01; 治理-01 :ARG0 government-organization; 治理-01 :ARG1 彩礼; 治理-01 :mod 逐步 ... (27 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; 加强-01 :aspect process; and :op3 and; and :op1 带头-01 ... (55 more)
  you have, the gold does not: 体系 :mod 治理-01; 治理-01 :ARG1 乡村; 治理-01 :aspect habitual; 领导-01 :ARG1 体系; 领导-01 :ARG0 组织; 组织; 组织 :mod 党; 党; 领导-01 :aspect habitual; 健全-01 :aspect habitual; 健全-01 :quote implicit-predicate; implicit-predicate; 建设-01 :ARG1 文明; 文明 :place 农村 ... (22 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 举行-01 :ARG0 政府; 禁止-01 :ARG0 政府; 收取-01 :ARG0 person; person; person :mod 女方; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01 ... (12 more)
  you have, the gold does not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 举行-01 :ARG0 government-organization; 禁止-01 :ARG0 government-organization; 收取-01 :ARG0 女方; 禁止-01 :aspect performance; and :op4 举办-01 ... (11 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: 得到-01 :ARG0 举措; 得到-01 :ARG1 肯定; 肯定; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 ... (13 more)
  you have, the gold does not: and :op1 but-91; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :ARG1 举措; 肯定-01 :aspect state; 得到-01 :mod 并; 并; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :ARG1 留言; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)) ... (70 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (发布-01(s1) :after 发布-01(s2)); (author :full-affirmative 要求-02(s2)); (author :full-affirmative 落后-01(s2)); (document-creation-time :overlap 带-03(s3)); (author :full-affirmative 带-03(s3)); (country(s1) :same-entity country(s3)); (present-reference :overlap exist-91(s4)); (exist-91(s4) :overlap 给予-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (country(s3) :same-entity country(s4)); (习俗(s2) :same-entity 习俗(s4)); (present-reference :overlap 交还-01(s5)); (author :full-affirmative 用于-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (一样-01(s6) :overlap 决定-01(s6)); (一样-01(s6) :overlap 出现-01(s6)); (author :full-affirmative 结婚-01(s6)); (country(s4) :same-entity country(s6)); (习俗(s4) :same-entity 习俗(s6)); (彩礼(s5) :same-entity 彩礼(s6)); (document-creation-time :overlap 困难-01(s7)); (author :full-affirmative 结婚-01(s7)); (author :full-affirmative 萎缩-01(s7)) ... (30 more)

## Practice document 4 (zh-t0012)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 直言 重考 DSE 对 其 压力 很 大 ， 但 其 考入 香港 中文 大学 的 目标 随着 时间 的 推移 只会 愈发 坚定 。
2	阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一个 他 并 不 感兴趣 的 专业 ， 他 对此 感到 十分 痛苦 ， 最后 在 入学 一个 月 后 下定 决心 退学 重考 DSE 。
3	阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ， 他 重新 加入 了 DSE 考生 的 队伍 。
4	提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ， 但 一些 中学 时代 的 老师 听闻 此事 时 感到 错愕 和 不解 ， 对此 阿耀 表示 ： “ 人生 这场 游戏 要 有 大起大落 才 好玩 。”
5	在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊 的 情况 下 仍然 坚持 温书 ， 并 于 元旦 前 康复 。
6	同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。
7	到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE 分卷 、 2012 至 2022 年 的 所有 英文 DSE 分卷 ， 还 做 了 大量 的 模拟 试题 。
8	阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "DSE"))
        :temporal (s1jr / 今日
            :mod (s1d / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 考生
            :quant 1
            :unit (s1u / 位)
            :ARG0-of (s1cj / 参加-01
                :ARG1 s1e
                :frequency 2
                :aspect performance)
            :ARG1-of (s1id / identity-91
                :ARG2 (s1wk / 维基人)))
        :aspect performance)
    :op3 (s1bt / but-91
        :ARG1 (s1zy / 直言-01
            :ARG0 s1p
            :ARG1 (s1ds / 大-01
                :ARG1 (s1ya / 压力
                    :possessor s1p
                    :cause (s1cs / 重考-01
                        :ARG0 s1p
                        :ARG1 s1e
                        :aspect performance))
                :degree intensifier
                :aspect state)
            :aspect performance)
        :ARG2 (s1jg / 坚定-01
            :ARG1 (s1mb / 目标
                :possessor s1p
                :topic (s1kr / 考入-00
                    :ARG0 s1p
                    :ARG1 (s1uu / university
                        :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                    :aspect performance))
            :temporal (s1sui / 随着
                :op1 (s1tui / 推移-01
                    :ARG0 (s1sj / 时间)
                    :aspect performance))
            :mod (s1zz / 只会)
            :mod (s1yf / 愈发)
            :aspect state))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2an / name :op1 "阿耀"))
    :ARG2 (s2n / newspaper
        :name (s2nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2fh / 发挥-01
            :ARG0 s2a
            :ARG1 (s2k / 科 :quant 1 :unit (s2ku / 科))
            :manner (s2sc / 失常-01
                :ARG1 s2a
                :aspect state)
            :aspect performance)
        :op2 (s2ru / 入读-01
            :ARG0 s2a
            :ARG1 (s2zd / university
                :name (s2zn / name :op1 "中大")
                :ARG1-of (s2hx / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :mod (s2wf / 无法)
            :aspect performance)
        :op3 (s2rx / 入读-01
            :ARG0 s2a
            :ARG1 (s2cd / university
                :name (s2cn / name :op1 "城大"))
            :topic (s2m / 专业
                :quant 1
                :unit (s2mu / 个)
                :ARG0-of (s2gx / 感兴趣-01
                    :ARG1 s2a
                    :polarity -
                    :aspect state))
            :mod (s2zn2 / 只能)
            :aspect performance)
        :op4 (s2gq / 感到-01
            :ARG0 s2a
            :ARG1 (s2pk / 痛苦-01
                :ARG0 s2a
                :degree intensifier
                :aspect state)
            :topic (s2this / thing
                :refer-number singular
                :refer-person 3rd)
            :aspect state)
        :op5 (s2xd / 下定决心-01
            :ARG0 s2a
            :temporal (s2hou / 后
                :op1 (s2ry / 入学-01
                    :ARG0 s2a
                    :aspect performance)
                :mod (s2yy / temporal-quantity :quant 1 :unit (s2yu / 月)))
            :mod (s2zj / 最后)
            :ARG1 (s2cc / consecutive
                :op1 (s2tx / 退学-01
                    :ARG0 s2a
                    :aspect performance)
                :op2 (s2cx / 重考-01
                    :ARG0 s2a
                    :ARG1 (s2e / event
                        :name (s2en / name :op1 "DSE")
                        :temporal (s2yr / 去年))
                    :aspect performance))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3bt / but-91
        :ARG1 (s3zy / 直言-01
            :ARG0 (s3a / individual-person
                :name (s3an / name :op1 "阿耀"))
            :ARG1 (s3id / identity-91
                :ARG1 (s3th / thing
                    :refer-number singular
                    :refer-person 3rd)
                :ARG2 (s3dc / 决定
                    :quant 1
                    :unit (s3du2 / 个)
                    :ARG1-of (s3pk / 痛苦-01
                        :aspect state)))
            :aspect performance)
        :ARG2 (s3rg / 让-02
            :ARG0 (s3du / 读-01
                :ARG0 s3a
                :ARG1 (s3zy2 / 专业
                    :ARG1-of (s3lk / 喜欢-01
                        :ARG0 s3a
                        :polarity -
                        :aspect state))
                :place (s3xu / 学校
                    :ARG1-of (s3lk2 / 喜欢-01
                        :ARG0 s3a
                        :polarity -
                        :aspect state))
                :aspect state)
            :ARG1 s3a
            :ARG2 (s3pk2 / 痛苦-01
                :ARG0 s3a
                :aspect state)
            :mod (s3geng / 更)
            :aspect state))
    :op2 (s3jr / 加入-01
        :ARG0 s3a
        :ARG1 (s3dui / 队伍
            :possessor (s3ks / 考生
                :topic (s3e / event
                    :name (s3en / name :op1 "DSE"))))
        :mod (s3cq / 重新)
        :temporal (s3m / date-entity :month 10)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4t / 提到-01
        :ARG0 (s4a / individual-person
            :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4r / 原因
            :ARG1-of (s4cj / 坚持-01
                :ARG0 s4a
                :aspect state))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4a
        :ARG1 (s4bt / but-91
            :ARG1 (s4gi / 给-01
                :ARG0 (s4pp / 人
                    :quant (s4xd / 许多)
                    :ARG1-of (s4id / identity-91
                        :ARG2 (s4mm / and
                            :op1 (s4tc / 同学
                                :place (s4cc / university
                                    :name (s4cn / name :op1 "城大")))
                            :op2 (s4pf / 朋友
                                :place (s4zc / university
                                    :name (s4zn / name :op1 "中大"))))))
                :ARG1 (s4and2 / and
                    :op1 (s4en / 鼓励
                        :mod (s4mo / 莫大))
                    :op2 (s4sp / 支持
                        :mod (s4mo2 / 莫大)))
                :ARG2 s4a
                :mod (s4dou / 都)
                :quote s4b
                :aspect performance)
            :ARG2 (s4gs / 感到-01
                :ARG0 (s4ls / 老师
                    :quant (s4yx / 一些)
                    :temporal (s4sd / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4and3 / and
                    :op1 (s4cuo / 错愕-01
                        :ARG0 s4ls
                        :quote s4b
                        :aspect state)
                    :op2 (s4bu / 不解-01
                        :ARG0 s4ls
                        :quote s4b
                        :aspect state))
                :temporal (s4ting / 听闻-01
                    :ARG0 s4ls
                    :ARG1 (s4cs / 此事)
                    :quote s4b
                    :aspect performance)
                :quote s4b
                :aspect performance))
        :aspect performance)
    :op3 (s4qu / 表示-01
        :ARG0 s4a
        :ARG1 (s4qt / 好玩-01
            :ARG0 (s4gm / 游戏
                :mod (s4rs / 人生)
                :mod (s4zh / 这)
                :unit (s4u / 场))
            :condition (s4hv / have-91
                :ARG1 s4gm
                :ARG2 (s4dd / 大起大落)
                :mod (s4yao / 要)
                :quote s4qu
                :aspect state)
            :quote s4qu
            :aspect state)
        :topic (s4this / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5and / and
    :temporal (s5x / 下
        :op1 (s5yi / 疫情
            :topic (s5cv / disease
                :name (s5cn2 / name :op1 "COVID-19"))
            :mod (s5fz / 反复)))
    :op1 (s5r / 染-02
        :ARG0 (s5a / individual-person
            :name (s5an / name :op1 "阿耀"))
        :ARG1 (s5j / 疫)
        :temporal (s5ny / 底
            :part-of (s5dy / date-entity :year 2022))
        :aspect performance)
    :op2 (s5dk / 渡过-01
        :ARG0 s5a
        :ARG1 (s5sd / 圣诞)
        :place (s5zc / 中心
            :mod (s5jy / 检疫)
            :place (s5zw / city-district
                :name (s5zn / name :op1 "竹篙湾")))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5jc / 坚持-01
        :ARG0 s5a
        :ARG1 (s5wx / 温书-00
            :ARG0 s5a
            :ARG1 (s5sh / 书)
            :aspect performance)
        :companion (s5cp / 胶囊
            :mod (s5lh / product
                :name (s5ln / name :op1 "连花清瘟"))
            :mod (s5zq / 只有))
        :mod (s5rd / 仍然)
        :aspect performance)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5qian / 前
            :op1 (s5yd / 元旦))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6t / and
    :op1 (s6c / 完成-01
        :ARG0 (s6a / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6zw / 作为-02
                :ARG1 (s6ed / 编者
                    :topic (s6wk / publication
                        :name (s6wn / name :op1 "维基百科")))))
        :ARG1 (s6pl / 计划
            :mod (s6mb / 目标)
            :topic (s6zt / 专题
                :topic (s6us / country
                    :name (s6usn / name :op1 "美国"))))
        :mod (s6cs / 成功)
        :purpose (s6hz / 缓解-01
            :ARG0 s6a
            :ARG1 (s6ys / 压力))
        :temporal (s6tg / 同时)
        :aspect performance)
    :op2 (s6lx / 落下-03
        :ARG0 s6a
        :ARG1 (s6gz / 工作
            :place (s6wk2 / publication
                :name (s6wn2 / name :op1 "维基百科")))
        :quant (s6yd2 / 一点)
        :mod (s6ye / 也)
        :polarity -
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7c / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7an / name :op1 "阿耀"))
        :ARG1 (and
            :op1 (s7f1 / 分卷
                :mod (s7sm / 数学)
                :part-of (s7dse1 / event
                    :name (s7dn / name :op1 "DSE"))
                :quant (s7so / 所有)
                :duration (between
                    :op1 (date-entity :year 1980)
                    :op2 (date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7hx / 化学)
                :part-of s7dse1
                :quant (s7so2 / 所有)
                :duration (between
                    :op1 (date-entity :year 1984)
                    :op2 (date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7yw / 英文)
                :part-of s7dse1
                :quant (s7so3 / 所有)
                :duration (between
                    :op1 (date-entity :year 2012)
                    :op2 (date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7cu / 初
            :part-of (s7mo / date-entity :month 4))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7a
        :ARG1 (s7ss / 试题
            :quant (s7dl / 大量)
            :ARG1-of (s7ml / 模拟-01
                :ARG0 s7a
                :aspect performance))
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8sp / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8nw / newspaper
        :name (s8nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8rs / have-reason-91
        :ARG1 (s8id / identity-91
            :ARG1 (s8ys / 压力)
            :ARG2 (s8sh / 事
                :quant 1
                :unit (s8ju / 件)
                :ARG1-of (s8hu / 坏-01
                    :aspect state))
            :polarity -
            :mod (s8yx / 有时)
            :quote s8sp
            :aspect state)
        :ARG2 (s8tu / 推动-01
            :ARG0 (s8ys2 / 压力)
            :ARG1 (s8ren / 人
                :quant 1
                :unit (s8ge / 个))
            :ARG2 (and
                :op1 (s8fa / 发挥-01
                    :ARG0 s8ren
                    :ARG1 (s8li / 力
                        :possessor s8ren
                        :quant (s8sy / 所有))
                    :quote s8sp
                    :aspect performance)
                :op2 (s8bo / 爆发-01
                    :ARG0 s8ren
                    :ARG1 (s8xy / 小宇宙
                        :possessor s8ren)
                    :quote s8sp
                    :aspect performance))
            :mod (s8zh / 只有)
            :mod (s8cai / 才会)
            :quote s8sp
            :aspect habitual))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :contained s1k)
        (s1d :contained s1v)
        (s1v :overlap s1cj)
        (s1v :overlap s1zy)
        (s1zy :overlap s1ds)
        (s1zy :overlap s1jg)
        (s1v :after s2b)
        (s2b :overlap s2fh)
        (s2b :overlap s2ru)
        (s2b :overlap s2rx)
        (s2b :overlap s2gq)
        (s2b :overlap s2xd)
        (s2b :after s3zy)
        (s3zy :overlap s3jr)
        (s3zy :overlap s3rg)
        (s3zy :after s4t)
        (s4t :overlap s4b)
        (s4b :overlap s4gi)
        (s4b :overlap s4gs)
        (s4t :after s5r)
        (s5r :overlap s5dk)
        (s5r :overlap s5jc)
        (s5r :overlap s5kf)
        (s5r :after s6c)
        (s6c :overlap s6lx)
        (s6c :after s7c)
        (s7c :overlap s7z)
        (s7c :after s8sp)
        (s8sp :overlap s8tu)
        (s8sp :overlap s8id))
    :modal ((root :modal author)
        (author :full-affirmative s1k)
        (author :full-affirmative s1v)
        (author :full-affirmative s1cj)
        (author :full-affirmative s1zy)
        (author :full-affirmative s1cs)
        (author :full-affirmative s1ds)
        (author :full-affirmative s1jg)
        (author :full-affirmative s1kr)
        (author :full-affirmative s1tui)
        (author :full-affirmative s2b)
        (author :full-affirmative s2fh)
        (author :full-affirmative s2sc)
        (author :full-affirmative s2ru)
        (author :full-affirmative s2rx)
        (author :full-negative s2gx)
        (author :full-affirmative s2gq)
        (author :full-affirmative s2pk)
        (author :full-affirmative s2xd)
        (author :full-affirmative s2ry)
        (author :full-affirmative s2tx)
        (author :full-affirmative s2cx)
        (author :full-affirmative s2hx)
        (author :full-affirmative s3zy)
        (author :full-affirmative s3pk)
        (author :full-affirmative s3jr)
        (author :full-affirmative s3rg)
        (author :full-affirmative s3du)
        (author :full-negative s3lk)
        (author :full-negative s3lk2)
        (author :full-affirmative s3pk2)
        (author :full-affirmative s4t)
        (author :full-affirmative s4cj)
        (author :full-affirmative s4b)
        (author :full-affirmative s4gi)
        (author :full-affirmative s4gs)
        (author :full-affirmative s4cuo)
        (author :full-affirmative s4bu)
        (author :full-affirmative s4ting)
        (author :full-affirmative s4qu)
        (author :full-affirmative s4qt)
        (author :full-affirmative s4hv)
        (author :full-affirmative s5r)
        (author :full-affirmative s5dk)
        (author :full-affirmative s5jc)
        (author :full-affirmative s5kf)
        (author :full-affirmative s5wx)
        (author :full-affirmative s6c)
        (author :full-affirmative s6hz)
        (author :full-negative s6lx)
        (author :full-affirmative s7c)
        (author :full-affirmative s7z)
        (author :full-affirmative s7ml)
        (author :full-affirmative s8sp)
        (author :full-negative s8id)
        (author :full-affirmative s8tu)
        (author :full-affirmative s8fa)
        (author :full-affirmative s8bo))
    :coref ((s1p :same-entity s2a)
        (s2a :same-entity s3a)
        (s3a :same-entity s4a)
        (s4a :same-entity s5a)
        (s5a :same-entity s6a)
        (s6a :same-entity s7a)
        (s7a :same-entity s8a)
        (s1w :same-entity s2n)
        (s2n :same-entity s8nw)
        (s1e :same-event s2e)
        (s2e :same-event s3e)
        (s2cd :same-entity s4cc)
        (s2zd :same-entity s4zc))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / 考试
            :mod (s1x / 香港) :mod (s1y / 中学) :mod (s1z / 文凭) :mod (s1dse / DSE))
        :temporal (s1d / 今日 :mod (s1dd / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1wn / newspaper :name (s1wnn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生 :quant 1 :unit (位) :mod (s1wj / 维基人)
            :ARG0-of (s1p1 / 参加-01 :ARG1 s1e :frequency 2 :aspect performance))
        :aspect performance)
    :op3 (s1but / but-91
        :ARG1 (s1zj / 直言-00
            :ARG0 (s1h / person :refer-person 3rd :refer-number singular)
            :ARG1 (s1big / 大-01
                :ARG1 (s1pr / 压力 :experiencer s1h :cause (s1ch / 重考-01 :ARG0 s1h :ARG1 s1e :aspect performance))
                :degree intensifier :aspect state)
            :aspect performance)
        :ARG2 (s1g / 坚定-01
            :ARG1 (s1goal / 目标 :possessor s1h
                :purpose (s1ka / 考入-01 :ARG0 s1h
                    :ARG1 (s1uni / university :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                    :aspect performance))
            :temporal (s1sz / 随着 :op1 (s1tp / 推移-01 :ARG0 (s1tm / 时间)))
            :mod (s1zh / 只会) :mod (s1yf / 愈发) :aspect state)))

# ::snt 2
# sentence level graph:
(s2t / 表示-01
    :ARG0 (s2a / individual-person :name (s2n / name :op1 "阿耀") :mod (s2hm / 化名))
    :ARG2 (s2wn / newspaper :name (s2wnn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / consecutive
        :op1 (s2fh / 失常-01
            :ARG1 (s2ke / 科 :quant 1 :unit (科)
                :part-of (s2ex / 考试 :mod (s2dse / DSE) :temporal (s2yr / 去年)))
            :aspect performance :quote s2t)
        :op2 (s2rx / 入读-01 :ARG0 s2a
            :ARG1 (s2zd / university :name (s2zdn / name :op1 "中大") :ARG1-of (s2hx / 希望-01 :ARG0 s2a))
            :mod (s2wf / 无法) :aspect performance :quote s2t)
        :op3 (s2rr / 入读-01 :ARG0 s2a
            :ARG1 (s2prof / 专业 :quant 1 :unit (个) :ARG1-of (s2zp / 感兴趣-01 :ARG0 s2a :polarity -))
            :place (s2cd / university :name (s2cdn / name :op1 "城大"))
            :mod (s2zn / 只能) :aspect performance :quote s2t)
        :op4 (s2fe / 感到-01 :ARG0 s2a
            :ARG1 (s2tk / 痛苦-01 :ARG1 s2a :degree intensifier :topic (s2thi / thing :refer-number singular :refer-person 3rd))
            :aspect performance :quote s2t)
        :op5 (s2jd / 决定-01 :ARG0 s2a
            :ARG1 (s2ret / 退学-01 :ARG0 s2a
                :temporal (s2mq / temporal-quantity :quant 1 :unit (月) :mod (后 :op1 (s2ent / 入学-01 :ARG0 s2a))))
            :temporal (s2zz / 最后) :aspect performance :quote s2t)
        :op6 (s2cz / 重考-01 :ARG0 s2a :ARG1 (s2dse2 / 考试 :mod (s2dse3 / DSE)) :aspect performance :quote s2t)))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b / but-91
        :ARG1 (s3t / 直言-00
            :ARG0 (s3a / individual-person :name (s3n / name :op1 "阿耀"))
            :ARG1 (s3id / identity-91 :ARG1 (s3thi / thing :refer-number singular :refer-person 3rd)
                :ARG2 (s3dec / 决定 :ARG1-of (s3pa / 痛苦-01 :ARG1 s3a)))
            :aspect performance)
        :ARG2 (s3lr / 让-02
            :ARG0 (s3bu / 读-01 :ARG0 s3a
                :ARG1 (s3ma / 专业 :ARG1-of (s3nl / 喜欢-01 :ARG0 s3a :polarity -))
                :place (s3sc / 学校 :ARG1-of (s3nl2 / 喜欢-01 :ARG0 s3a :polarity -))
                :aspect activity)
            :ARG1 s3a
            :ARG2 (s3pt / 痛苦-01 :ARG1 s3a)
            :mod (s3geng / 更)
            :aspect state))
    :op2 (s3j / 加入-01 :ARG0 s3a
        :ARG1 (s3tw / 队伍 :mod (s3ks / 考生 :mod (s3dse / DSE)))
        :temporal (s3m / date-entity :month 10)
        :mod (s3cx / 重新)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4pt / 提到-01
        :ARG0 (s4p / individual-person :name (s4pn / name :op1 "阿耀"))
        :ARG1 (s4rs / 原因 :topic (s4jc / 坚持-01 :ARG0 s4p :aspect state))
        :aspect performance)
    :op2 (s4bs / 表示-01
        :ARG0 s4p
        :ARG1 (s4but / but-91
            :ARG1 (s4and / and
                :op1 (s4en / 鼓励-01 :ARG0 (s4pe / 人 :quant (许多)) :ARG1 s4p :mod (s4da / 都) :quote s4bs :aspect performance)
                :op2 (s4sp / 支持-01 :ARG0 s4pe :ARG1 s4p :quote s4bs :aspect performance))
            :ARG2 (s4gn / 感到-01
                :ARG0 (s4tc / 老师 :quant (一些) :temporal (s4sd / 时代 :mod (s4zx / 中学)))
                :ARG1 (s4and2 / and
                    :op1 (s4cuo / 错愕-01 :ARG0 s4tc :aspect state)
                    :op2 (s4bj / 不解-01 :ARG0 s4tc :aspect state))
                :temporal (s4tg / 听闻-00 :ARG0 s4tc :ARG1 (s4cs / 此事))
                :aspect performance))
        :aspect performance)
    :op3 (s4qt / 表示-01
        :ARG0 s4p
        :ARG1 (s4have / have-condition-91
            :ARG1 (s4hy / 好玩-01
                :ARG0 (s4yx / 游戏 :mod (s4rs2 / 人生) :mod (s4zh / 这) :quant 1 :unit (场))
                :quote s4qt :aspect state)
            :ARG2 (s4yo / 有-03 :ARG0 s4yx :ARG1 (s4dq / 大起大落) :quote s4qt :aspect state)))
    )

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5r / 染疫-00
        :ARG1 (s5p / individual-person :name (s5pn / name :op1 "阿耀"))
        :temporal (s5yd / 底 :part-of (s5dy / date-entity :year 2022))
        :aspect performance)
    :op2 (s5v / 渡过-01 :ARG0 s5p
        :ARG1 (s5xs / 圣诞)
        :place (s5jc / 中心 :mod (s5zg / 竹篙湾) :mod (s5jy / 检疫))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5and / and
        :op1 (s5zj / 坚持-01 :ARG0 s5p
            :ARG1 (s5ws / 温书-01 :ARG0 s5p :aspect activity)
            :mod (s5rr / 仍然)
            :condition (s5qk / 情况 :mod (s5lh / 只有) :topic (s5jn / 胶囊 :mod (s5lh2 / 连花清瘟)))
            :aspect performance)
        :op2 (s5kf / 康复-01 :ARG0 s5p
            :temporal (s5qf / 前 :op1 (s5yd2 / 元旦))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6a1 / 完成-01
        :ARG0 (s6p / person :refer-person 3rd :refer-number singular
            :ARG1-of (s6zc / 作为-02 :ARG1 (s6ed / 编者 :place (s6bk / publication :name (s6bkn / name :op1 "维基百科")))))
        :ARG1 (s6pl / 计划 :mod (s6mb / 目标) :topic (s6zt / 专题 :place (s6us / country :name (s6usn / name :op1 "美国"))))
        :purpose (s6w / 缓解-01 :ARG1 (s6ys / 压力))
        :mod (s6cg / 成功) :mod (s6tb / 同时)
        :aspect performance)
    :op2 (s6n / 落下-03 :ARG0 s6p
        :ARG1 (s6gz / 工作 :place s6bk)
        :mod (s6yy / 也) :mod (s6dd / 一点)
        :polarity -
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7e / 完成-01
        :ARG0 (s7p / individual-person :name (s7pn / name :op1 "阿耀"))
        :ARG1 (s7fj / and
            :op1 (s7f1 / 分卷 :mod (s7m1 / 数学) :mod (s7d1 / DSE) :quant (所有)
                :duration (between :op1 (s7y1 / date-entity :year 1980) :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷 :mod (s7c1 / 化学) :mod (s7d2 / DSE) :quant (所有)
                :duration (between :op1 (s7y3 / date-entity :year 1984) :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷 :mod (s7e1 / 英文) :mod (s7d3 / DSE) :quant (所有)
                :duration (between :op1 (s7y5 / date-entity :year 2012) :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7t / 到了 :op1 (s7ci / 初 :part-of (s7mm / date-entity :month 4)))
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7zz / 做-01 :ARG0 s7p
        :ARG1 (s7sj / 试题 :mod (s7mn / 模拟) :quant (大量))
        :mod (s7hz / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8t / 表示-01
    :ARG0 (s8p / individual-person :name (s8pn / name :op1 "阿耀"))
    :ARG2 (s8wn / newspaper :name (s8wnn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8i / identity-91 :polarity -
            :ARG1 (s8pr / 压力 :mod (s8yx / 有时))
            :ARG2 (s8bd / 事 :quant 1 :unit (件) :ARG1-of (s8hb / 坏-01)))
        :ARG2 (s8tu / 推动-01 :ARG0 s8pr
            :ARG1 (s8pe / 人 :quant 1 :unit (个))
            :ARG2 (s8and / and
                :op1 (s8fa / 发挥-01 :ARG0 s8pe :ARG1 (s8li / 力 :possessor s8pe :quant (所有)) :quote s8t :aspect performance)
                :op2 (s8bq / 爆发-01 :ARG0 s8pe :ARG1 (s8xy / 小宇宙 :possessor s8pe) :quote s8t :aspect performance))
            :mod (s8zh / 只有) :mod (s8cai / 才会)
            :quote s8t :aspect performance))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dd)
               (s1dd :contained s1k)
               (s1k :overlap s1v)
               (document-creation-time :before s2yr)
               (s1k :after s2t)
               (s2t :overlap s2fh)
               (s2t :after s3t)
               (document-creation-time :before s3m)
               (s3m :overlap s3j)
               (s3t :after s4bs)
               (document-creation-time :before s5dy)
               (s5dy :overlap s5r)
               (s4bs :after s5r)
               (s5r :after s6a1)
               (document-creation-time :before s7mm)
               (s7mm :overlap s7e)
               (s6a1 :after s7e)
               (s7e :after s8t))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1p1)
            (author :full-affirmative s1zj)
            (author :full-affirmative s1big)
            (author :full-affirmative s1ch)
            (author :full-affirmative s1g)
            (author :full-affirmative s1ka)
            (author :full-affirmative s1tp)
            (author :full-affirmative s2t)
            (author :full-affirmative s2fh)
            (author :full-affirmative s2rx)
            (author :full-affirmative s2rr)
            (author :full-negative s2zp)
            (author :full-affirmative s2fe)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2jd)
            (author :full-affirmative s2ret)
            (author :full-affirmative s2ent)
            (author :full-affirmative s2cz)
            (author :full-affirmative s2hx)
            (author :full-affirmative s3t)
            (author :full-affirmative s3bu)
            (author :full-affirmative s3lr)
            (author :full-affirmative s3pt)
            (author :full-affirmative s3pa)
            (author :full-affirmative s3j)
            (author :full-negative s3nl)
            (author :full-negative s3nl2)
            (author :full-affirmative s4pt)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4bs)
            (author :full-affirmative s4en)
            (author :full-affirmative s4sp)
            (author :full-affirmative s4gn)
            (author :full-affirmative s4tg)
            (author :full-affirmative s4cuo)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4qt)
            (author :full-affirmative s4hy)
            (author :full-affirmative s4yo)
            (author :full-affirmative s5r)
            (author :full-affirmative s5v)
            (author :full-affirmative s5zj)
            (author :full-affirmative s5ws)
            (author :full-affirmative s5kf)
            (author :full-affirmative s6a1)
            (author :full-affirmative s6w)
            (author :full-negative s6n)
            (author :full-affirmative s7e)
            (author :full-affirmative s7zz)
            (author :full-affirmative s8t)
            (author :full-affirmative s8tu)
            (author :full-affirmative s8fa)
            (author :full-affirmative s8bq))
    :coref ((s1h :same-entity s2a)
            (s1wn :same-entity s2wn)
            (s2a :same-entity s3a)
            (s3a :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s2wn :same-entity s8wn)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and-91
    :op1 (s1x / 开考-01
        :ARG1 (s1x2 / 考试
            :name (s1n / name
                :op1 "香港"
                :op2 "中学"
                :op3 "文凭"
                :op4 "考试"
                :op5 "（DSE）"))
        :temporal (s1x22 / 今日
            :time (s1d / date-entity
                :month 4
                :day 21))
        :aspect performance)
    :op2 (s1x3 / 访问-01
        :ARG0 (s1n3 / newspaper
            :name (s1n4 / name
                :op1 "维基"
                :op2 "新闻"))
        :ARG1 (s1x6 / 人
            :ARG0-of (s1x7 / 参加-01
                :ARG1 s1x2
                :frequency 2
                :aspect performance)
            :mod (s1x12 / 维基人)
            :quant (s1x4 / 一)
            :unit (s1x5 / 位))
        :aspect performance)
    :op3 (s1x24 / 直言-01
        :ARG0 (s1x25 / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :op1 (s1x8 / 重考-01
                :ARG1 (s1t / test
                    :name (s1n2 / name
                        :op1 "DSE"))
                :cause-of (s1x9 / 压力
                    :degree (s1x10 / 大)
                    :affectee (s1x21 / 其
                        :refer-person 3rd
                        :refer-number singular))
                :aspect habitual)
            :op2 (s1x11 / 坚定-01
                :ARG1 (s1x13 / 目标
                    :temporal (s1x14 / 推移-01
                        :ARG1 (s1x15 / 时间)
                        :aspect process)
                    :mod (s1x17 / 考入-01
                        :ARG1 (s1u / university
                            :name (s1n5 / name
                                :op1 "香港"
                                :op2 "中文"
                                :op3 "大学"))
                        :aspect state)
                    :possessor s1x21)
                :aspect state
                :mod (s1x16 / 只)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / 表示-01
    :ARG0 (s2p / person
        :name (s2n / name
            :op1 "阿耀")
        :mod (s2a / 化名))
    :ARG1 (s2a2 / and
        :op1 (s2x2 / 发挥-01
            :ARG0 s2p
            :manner (s2x5 / 失常)
            :aspect performance
            :place (s2t2 / test
                :name (s2n4 / name
                    :op1 "DSE")
                :temporal (s2x20 / 去年)
                :part-of (s2x3 / 科
                    :quant 1)))
        :op2 (s2x6 / 入读-01
            :op1 (s2h / have-cause-91)
            :ARG0 s2p
            :ARG2 (s2u / university
                :name (s2n5 / name
                    :op1 "中大"))
            :aspect performance
            :mod (s2x11 / 无法))
        :op3 (s2x21 / 入读-01
            :ARG1 (s2x7 / 专业
                :ARG1-of (s2x8 / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :degree (s2f / full-affirmative)
                    :aspect state)
                :part (s2u2 / university
                    :name (s2n6 / name
                        :op1 "城大"))
                :unit (s2x22 / 个)
                :quant (s2x23 / 一))
            :mod (s2x18 / 只能)
            :aspect performance)
        :op4 (s2x12 / 痛苦-01
            :ARG0 s2p
            :ARG1 (s2x9 / 此)
            :degree (s2x13 / 十分)
            :aspect state)
        :op5 (s2x14 / 退学-01
            :ARG0 s2p
            :temporal (s2x15 / 后
                :op1 (s2x16 / 入学-01
                    :ARG0 s2p
                    :temporal (s2x10 / 月
                        :quant 1
                        :unit (s2x17 / 个))
                    :aspect performance))
            :purpose (s2x19 / 重考-01
                :ARG1 (s2x4 / DSE)
                :aspect process)
            :aspect performance
            :temporal (s2x24 / 最后)
            :mod (s2x25 / 下定决心)))
    :ARG2 (s2n2 / newspaper
        :name (s2n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b2 / but-91
        :ARG1 (s3x16 / 直言-01
            :ARG0 (s3p / person
                :name (s3n / name
                    :op1 "阿耀"))
            :ARG1 (s3i2 / identity-91
                :ARG1 (s3x20 / 这
                    :refer-number singular)
                :ARG2 (s3x21 / 决定
                    :quant (s3x23 / 一)
                    :unit (s3x24 / 个)
                    :cause-of (s3x17 / 痛苦-01)))
            :aspect performance)
        :ARG2 (s3x18 / 痛苦-01
            :ARG0 (s3x19 / 他
                :refer-person 3rd
                :refer-number singular)
            :cause (s3x22 / 读-01
                :ARG1 (s3x25 / 专业
                    :ARG1-of (s3x26 / 喜欢-01
                        :polarity -
                        :aspect state))
                :place (s3x27 / 学校
                    :ARG1-of (s3x28 / 喜欢-01
                        :polarity -
                        :aspect state))
                :aspect state)
            :aspect state
            :degree (s3x9 / 更)))
    :op2 (s3x / 加入-01
        :ARG0 s3x19
        :ARG1 (s3x3 / 队伍
            :mod (s3x4 / 考生
                :mod (s3d / DSE)))
        :ARG0-of (s3x2 / 重新-01)
        :aspect performance
        :temporal (s3m / month
            :time (s3x6 / 十月)
            :mod (s3x5 / 暑气
                :ARG1-of (s3x8 / 退-01
                    :aspect performance)))))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 表示-01
        :ARG0 (s4p / person
            :name (s4n3 / name
                :op1 "阿耀"))
        :ARG1 (s4x22 / 给-01
            :ARG0 (s4a3 / and
                :op1 (s4x28 / 同学
                    :place (s4u2 / university
                        :name (s4n2 / name
                            :op1 "城大")))
                :op2 (s4x27 / 朋友
                    :place (s4u / university
                        :name (s4n / name
                            :op1 "中大"))))
            :ARG1 (s4a2 / and
                :op1 (s4x25 / 鼓励
                    :mod (s4x26 / 莫大))
                :op2 (s4x24 / 支持))
            :ARG2 (s4x23 / 他
                :refer-number singular
                :refer-person 3rd))
        :topic (s4x2 / 原因
            :mod (s4x3 / 坚持)
            :ARG1-of (s4x4 / 提到-01
                :aspect performance))
        :aspect performance)
    :ARG2 (s4x5 / 感到-01
        :ARG0 (s4x6 / 中学老师
            :quant "一些")
        :ARG1 (s4a / and
            :op1 (s4x7 / 错愕)
            :op2 (s4x8 / 不解))
        :temporal (s4x9 / 听闻-01
            :ARG1 (s4x10 / 事
                :quant (s4x11 / 此
                    :refer-number singular))
            :aspect performance)
        :aspect performance
        :topic-of (s4x12 / 表示-01
            :ARG0 (s4x13 / 阿耀)
            :ARG1 (s4q / quote
                :content (s4x14 / 好玩-01
                    :ARG0 (s4x15 / 人生
                        :ARG1-of (s4i2 / identity-91
                            :ARG2 (s4x16 / 游戏
                                :quant (s4x17 / 这)
                                :unit (s4x18 / 场))))
                    :aspect performance
                    :condition (s4x19 / 大起大落)))
            :aspect performance)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / consecutive
        :op1 (s5x / 染疫-00
            :ARG0 (s5i2 / individual-person
                :name (s5n / name
                    :op1 "阿耀"))
            :year (s5x2 / 2022
                :part-of (s5x3 / 年底))
            :aspect performance)
        :op2 (s5x7 / 渡过-01
            :ARG1 (s5f / festival
                :name (s5n2 / name
                    :op1 "圣诞"))
            :place (s5g / government-organization
                :name (s5n3 / name
                    :op1 "竹篙湾"
                    :op2 "检疫"
                    :op3 "中心"))
            :aspect performance)
        :temporal (s5x4 / 震荡-01
            :ARG0 (s5x6 / 疫情
                :mod (s5c2 / covid-19))
            :mod (s5x5 / 反复)
            :aspect performance)
        :mod (s5x8 / 不得不))
    :op2 (s5a2 / and
        :op1 (s5h / have-condition-91
            :op1 (s5x9 / 温书-00
                :ARG1-of (s5x12 / 坚持-01
                    :mod (s5x13 / 仍然)
                    :aspect state)
                :aspect performance)
            :op2 (s5h2 / have-91
                :ARG2 (s5p / product
                    :name (s5n5 / name
                        :op1 "连花清瘟"
                        :op2 "胶囊"))
                :mod (s5x14 / 只)))
        :op2 (s5x10 / 康复-01
            :temporal (s5x11 / 前
                :op1 (s5f2 / festival
                    :name (s5n4 / name
                        :op1 "元旦")))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 落下-01
        :ARG0 (s6x6 / 他
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6x7 / 编者
                :mod (s6x8 / 维基百科)))
        :ARG1 (s6w2 / 工作
            :mod (s6w3 / 维基百科))
        :degree (s6x2 / 一点)
        :aspect performance)
    :op2 (s6x3 / 完成-01
        :ARG0 s6x6
        :ARG1 (s6g / 计划
            :mod (s6g2 / 目标)
            :topic (s6t / 专题
                :mod (s6c / country
                    :name (s6n / name
                        :op1 "美国"))))
        :manner (s6x4 / 成功)
        :aspect performance)
    :temporal (s6t2 / 同时)
    :purpose (s6x5 / 缓解-01
        :ARG1 (s6y / 压力)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :ARG1 (s7x / 完成-01
        :ARG0 (s7p / person
            :name (s7n / name
                :op1 "阿耀"))
        :ARG1 (s7a2 / and
            :op1 (s7x2 / 分卷
                :ARG1 (s7d3 / date-interval)
                :mod (s7x3 / 数学)
                :mod (s7x4 / DSE)
                :mod (s7x9 / 至-01
                    :ARG1 (s7x10 / 2022年)
                    :ARG2 (s7x16 / 1980年)
                    :quant (s7x17 / 所有)))
            :op2 (s7x5 / 分卷
                :mod (s7d / DSE)
                :mod (s7x6 / 化学)
                :mod (s7x18 / 至-01
                    :ARG1 (s7x19 / 2022年)
                    :ARG2 1984
                    :quant (s7x20 / 所有)))
            :op3 (s7x7 / 分卷
                :mod (s7d2 / DSE)
                :mod (s7x8 / 英文)
                :mod (s7x21 / 至-01
                    :ARG1 (s7x22 / 2022年)
                    :ARG2 (s7x23 / 2012))))
        :aspect performance)
    :ARG2 (s7x12 / 做-01
        :ARG0 s7p
        :ARG1 (s7x13 / 试题
            :mod (s7x14 / 模拟)
            :quant (s7x15 / 大量)))
    :temporal (s7m / month
        :part (s7x11 / 初)
        :quant 4))

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :quote (s8i3 / identity-91
        :ARG1 (s8x18 / 压力)
        :ARG2 (s8x15 / 坏事
            :unit (s8x16 / 件)
            :quant (s8x17 / 一))
        :cause (s8h / have-condition-91
            :ARG1 (s8x2 / 推动-01
                :ARG0 (s8x3 / 压力)
                :ARG1 (s8x4 / 人
                    :quant (s8x5 / 一)
                    :unit (s8x6 / 个))
                :ARG2 (s8a / and
                    :op1 (s8x7 / 发挥-01
                        :ARG1 (s8x8 / 力
                            :mod (s8x9 / 所有)
                            :possessor-of (s8x10 / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8x11 / 爆发-01
                        :ARG0 (s8x12 / 小宇宙
                            :possessor-of (s8s / s8x16))
                        :aspect performance))
                :aspect process)
            :ARG2 (s8x13 / 压力))
        :temporal (s8x14 / 有时)
        :aspect state
        :degree downtoner)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1x11)
        (document-creation-time :before s1x)
        (present-reference :depends-on s1x17)
        (s2x14 :before s2x16)
        (s2x14 :after s2x19)
        (s2x6 :after s2x12)
        (s2x12 :after s2x14)
        (document-creation-time :before s2x)
        (s2x :before s2x2)
        (document-creation-time :overlap s3x18)
        (document-creation-time :depends-on s3x16)
        (document-creation-time :overlap s3x28)
        (document-creation-time :before s3x)
        (document-creation-time :depends-on s3x8)
        (document-creation-time :depends-on s4x14)
        (s3x16 :depends-on s4x4)
        (s4x4 :depends-on s4x)
        (s4x :before s4x22)
        (s4x22 :overlap s4x5)
        (s4x5 :after s4x12)
        (document-creation-time :overlap s5x2)
        (document-creation-time :overlap s5x)
        (s5x :after s5x3)
        (s5x3 :depends-on s5x6)
        (s5x3 :after s5x8)
        (s5x3 :depends-on s6t2)
        (s6t2 :depends-on s6x)
        (s6t2 :depends-on s6x3)
        (s5x8 :after s7x)
        (s7x :overlap s7x12)
        (s2x :depends-on s8x))
    :modal ((root :modal author)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x14)
        (author :full-affirmative s1x17)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x11)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :partial-negative s2x2)
        (author :full-negative s2x6)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x12)
        (author :full-affirmative s2x16)
        (author :full-affirmative s2x19)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x12)
        (root :modal author)
        (author :full-affirmative s3x16)
        (author :full-affirmative s3x18)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x26)
        (author :full-affirmative s3x28)
        (author :full-affirmative s3x22)
        (author :full-negative s3x8)
        (author :full-negative s3x8)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x9)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x8)
        (root :modal author)
        (author :full-negative s6x)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x5)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x12)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8p)
        (author :full-negative s8i3)
        (author :full-negative s8p)
        (s8p :full-affirmative s8x))
    :coref ((s1x6 :same-entity s1x25)
        (s1x6 :same-entity s2p)
        (s1x6 :same-entity s6x6)
        (s8x4 :same-entity s8x10)))

### Differences between run 1 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (35 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; name :op5 "DSE"; 开考-00 :temporal 今日; 今日 :mod date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 1 ... (34 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91 ... (33 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 科; 科 :unit 科; 科; 发挥-01 :manner 失常-01; 失常-01; 失常-01 :ARG1 individual-person; 失常-01 :aspect state; 入读-01 :ARG0 individual-person; 入读-01 :ARG1 university; 希望-01 :ARG1 university ... (42 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: 直言-01 :ARG0 person; person; person :name name; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular ... (17 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 决定 :quant 1; 痛苦-01 :ARG1 决定; but-91 :ARG2 让-02; 让-02; 让-02 :ARG0 读-01; 读-01 :ARG0 individual-person; 喜欢-01 :ARG0 individual-person ... (19 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd; 表示-01 :topic 原因; 原因 :mod 坚持; 坚持; 感到-01 :ARG0 中学老师 ... (23 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人 ... (55 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; 染疫-00 :aspect performance; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name ... (32 more)
  you have, the gold does not: and :temporal 下; 下; 下 :op1 疫情; 疫情 :topic disease; disease; disease :name name; name :op1 "COVID-19"; 疫情 :mod 反复; and :op1 染-02; 染-02; 染-02 :ARG0 individual-person; 染-02 :ARG1 疫; 疫; 染-02 :temporal 底 ... (32 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (7 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 作为-02 :ARG1 individual-person; 作为-02; 作为-02 :ARG1 编者; 编者 :topic publication; publication; publication :name name; name :op1 "维基百科"; 专题 :topic country; name ... (18 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and; and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 完成-01 :ARG1 and; and; and :op1 分卷; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01 ... (31 more)
  you have, the gold does not: s7andx; s7andx :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 完成-01 :ARG1 None; None; None :op1 分卷; event :part 分卷; event; event :name name; name; name :op1 "DSE"; event :part 分卷 ... (39 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 人 :quant 一; 一 ... (17 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 坏-01 :ARG1 事; 坏-01; 坏-01 :aspect state; identity-91 :polarity - ... (22 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)) ... (27 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 开考-00(s1)); (date-entity(s1) :contained 访问-01(s1)); (访问-01(s1) :overlap 参加-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 考入-00(s1)); (访问-01(s1) :after 表示-01(s2)); (表示-01(s2) :overlap 发挥-01(s2)); (表示-01(s2) :overlap 入读-01(s2)); (表示-01(s2) :overlap 入读-01(s2)); (表示-01(s2) :overlap 感到-01(s2)); (表示-01(s2) :overlap 下定决心-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 失常-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)); (author :full-affirmative 希望-01(s2)); (考生(s1) :same-entity individual-person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (event(s1) :same-event event(s2)); (表示-01(s2) :after 直言-01(s3)); (直言-01(s3) :overlap 加入-01(s3)) ... (44 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试 :name name; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人 ... (39 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 考试; 考试 :mod 香港; 香港; 考试 :mod 中学; 中学; 考试 :mod 文凭; 文凭; 考试 :mod DSE; DSE; 开考-00 :temporal 今日; 今日 :mod date-entity ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test ... (49 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 失常-01; 失常-01; 失常-01 :ARG1 s2x科; s2x科; s2x科 :quant 1; s2x科 :unit None; None; 考试 :part s2x科 ... (57 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: but-91 :ARG1 直言-01; 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定 ... (24 more)
  you have, the gold does not: but-91 :ARG1 直言-00; 直言-00; 直言-00 :ARG0 individual-person; individual-person; individual-person :name name; 直言-00 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 痛苦-01 :ARG1 决定; 痛苦-01 :ARG1 individual-person; 直言-00 :aspect performance; but-91 :ARG2 让-02 ... (17 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; 同学; 同学 :place university; university; university :name name; name; name :op1 "城大" ... (52 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-01; 鼓励-01 ... (55 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; 渡过-01 :ARG1 festival; festival; festival :name name; name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization; government-organization :name name ... (38 more)
  you have, the gold does not: 染疫-00 :ARG1 individual-person; 染疫-00 :temporal 底; 底; date-entity :part 底; date-entity; date-entity :year 2022; 渡过-01 :ARG0 individual-person; 渡过-01 :ARG1 圣诞; 圣诞; 渡过-01 :place 中心; 中心; 中心 :mod 竹篙湾; 竹篙湾; 中心 :mod 检疫 ... (21 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (7 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG1 person; 作为-02; 作为-02 :ARG1 编者; 编者 :place publication; publication; publication :name name; name :op1 "维基百科"; 专题 :place country; name ... (13 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 所有 ... (21 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant None; None; 分卷 :duration None; None; None :op1 date-entity; date-entity; date-entity :year 1980; None :op2 date-entity; date-entity; date-entity :year 2022 ... (31 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力 ... (19 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :polarity -; 压力 :mod 有时; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit None; None; 坏-01 :ARG1 事 ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 直言-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 直言-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)) ... (30 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 直言-00(s1)); (author :full-affirmative 大-01(s1)); (document-creation-time :before 去年(s2)); (开考-00(s1) :after 表示-01(s2)); (表示-01(s2) :overlap 失常-01(s2)); (author :full-affirmative 失常-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 决定-01(s2)); (author :full-affirmative 希望-01(s2)); (person(s1) :same-entity individual-person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (表示-01(s2) :after 直言-00(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 加入-01(s3)); (author :full-affirmative 直言-00(s3)); (author :full-affirmative 让-02(s3)); (author :full-affirmative 痛苦-01(s3)); (author :full-negative 喜欢-01(s3)); (author :full-negative 喜欢-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (直言-00(s3) :after 表示-01(s4)); (author :full-affirmative 坚持-01(s4)) ... (28 more)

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
