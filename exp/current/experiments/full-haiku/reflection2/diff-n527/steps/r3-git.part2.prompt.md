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
- A money amount used as the denomination of a coin, note or stamp (3 美元 金币, 2.5 美元 金币, 3 美分 邮票, 银质 3 美分 硬币) → (金币 :quant 3 :unit (美元)) on the noun itself, as in the doc t0008 gold. have-value-91 is only for a price stated with 定价 / 价格 为 / 售卖. Never put have-value-91 on a denomination.
- 首款 / 首部 and numbered names such as 一号 (中央 一号 文件) stay whole as :mod: (装置 :mod (首款)), (文件 :mod (中央) :mod (一号)). Never ordinal-entity for these. Only 首次 / 第 N + classifier get :ord.
- Product, festival and facility names keep their head noun inside the name: M2 处理器 → (product :name (name :op1 "M2" :op2 "处理器")); likewise R1 处理器 and Mac 电脑 → product "Mac" "电脑"; 连花清瘟 胶囊 → product "连花清瘟" "胶囊"; 竹篙湾 检疫 中心 → one named facility with all three tokens. 圣诞 / 元旦 → (festival :name (name :op1 "圣诞")). Never write (处理器 :mod (M2)) or a plain 圣诞 node.
- A side or position word before 刻有 / 有 / 是 goes on the event as :place, and the whole object is the argument: 硬币 正面 刻有 X → (刻有-01 :ARG1 (硬币) :ARG2 X :place (正面)); 周围 有 花环 → (有-03 :ARG1 硬币 :ARG2 (花环) :place (周围)); 背面 的 中间 是 X → (identity-91 :ARG1 硬币 :ARG2 X :place (背面 :part (中间))). An object 存在 versions or kinds (这种 硬币 存在 多种 版本) → (have-91 :ARG1 硬币 :ARG2 版本). Never write 硬币 :part 正面, (周围 :op1 …) or exist-91 here.
- Opinion and claim verbs (认为-01, 指-02, 视-02) take :aspect state, not performance. These are the t0008 and t0009 golds.

## Edits so far (most recent last)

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
- applied add: Run 2 put have-value-91 on every coin; gold used :quant/:unit
- applied modify: Three golds used a 时 node; the old 'no 时 node' rule lost these triples
- applied modify: Gold wrote 部分 as :mod in 3 of 4 cases
- applied add: Both runs wrote ordinal-entity for 首款 and 一号
- applied add: Runs split product and festival names into :mod; gold named them
- applied add: Doc t0008 sentences 2 and 10: runs used :part, :op1, exist-91 and 存在-01
- applied add: Runs gave performance to 认为 and 指; gold gave state
- applied modify: Docs t0009 and t0012 again lost nodes written bare

The practice material is given to you in 11 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 5 (zh-t0013)

The document, one sentence per line: the sentence number, a tab, its words.

1	2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。
2	据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， 震源 深度 为 15.5 千米 ， 并 在 花莲 县 秀林 乡 和平 村 观测 到 中央 气象署 地震 分级 中 最大 烈度 6 强 的 地震 和 麦加利 地震 烈度 表 中 的 8 （VIII） 度 。
3	地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。
4	截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 2 人 失联 ， 另有 多 栋 房屋 倒塌 或 半倒 ， 许多 道路 、 桥梁 、 维生 流水线 、 学校 等 基建 受到 不同 程度 的 损毁 ， 其中 又 以 台湾 东部 的 灾情 最为 严重 。
5	另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时 接驳 疏运 通勤 人潮 。
6	中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。
7	过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。
8	争议 ：
9	中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只好 与 妻子 花莲 县长 徐榛蔚 外宿 。
10	视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 媒体 访问 时 表示 “ 自古 以来 大灾 大难 ， 我们 要 惜福 ， 才能 息灾 ， 造 任何 口业 ， 都 会 祸延 子孙 。”
11	新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。
12	台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元 的 金额 真的 是 太 离谱 了 ！” 其 发言 其后 广受 公众 质疑 为 道德 勒索 ， 更有 网民 引用 其 党 主席 柯文哲 过往 于 台北市长 任内 之 言论 批评 ： “ 最 讨厌 遇到 地震 等 灾难 就要 捐 一个月 的 薪水 ， ‘ 我 又 没 贪污 ， 我 怎么 （ 有 ） 那么 多 钱 ？ ’ ” 。
13	张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人 大家 一心 。 ”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG1 (s1q / 地震
        :mod (s1x / 逆冲))
    :place (s1y / 近海
        :op1 (s1c / county
            :name (s1n / name :op1 "花莲" :op2 "县")
            :part-of (s1k / country-region
                :name (s1k2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024 :month 4 :day 3
        :dayperiod (s1dp / 上午)
        :time (s1t / h7m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2d / 显示-01
    :ARG0 (s2r / 资料
        :mod (s2ob2 / 观测)
        :poss (s2g / government-organization
            :name (s2gn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2p / 位于-01
            :ARG0 (s2e / 震中)
            :ARG1 (s2l / and
                :op1 (s2b / 北纬 :quant 23.77 :unit (s2bu / 度))
                :op2 (s2c / 东经 :quant 121.66 :unit (s2cu / 度)))
            :aspect state)
        :op2 (s2t / 达到-01
            :ARG0 (s2eq / 地震
                :mod (s2ri / 里氏)
                :poss s2e)
            :ARG1 (s2mg / 震级
                :quant 7.2
                :unit (s2mu / 级)
                :scale (s2ml / ML))
            :aspect state)
        :op3 (s2f / 为-01
            :ARG0 (s2dp / 深度
                :mod (s2zy / 震源))
            :ARG1 (s2km / distance-quantity :quant 15.5 :unit (s2kmu / 千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :ARG0 s2g
            :ARG1 (s2j / and
                :op1 (s2k / 地震
                    :ARG1-of (s2k2 / 分级-01
                        :mod (s2k3 / 中央 :op1 (s2k4 / 气象署)))
                    :mod (s2k5 / 最大)
                    :degree-of? (s2k6 / 烈度 :quant 6 :mod (s2k7 / 强)))
                :op2 (s2m / 地震
                    :mod (s2m2 / 麦加利)
                    :mod (s2m3 / 烈度 :quant 8 :unit (s2m4 / 度))))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3p / 发布-01
    :ARG0 (s3t / 台 :mod (s3q / 全))
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3g / 国家)
        :mod (s3j / 级))
    :temporal (s3c / 期间
        :op1 (s3e / 地震))
    :temporal (s3a / and
        :op1 (s3d / date-entity :dayperiod (s3dp / 上午) :time (s3h / h7m58s18))
        :op2 (s3d2 / date-entity :time (s3h2 / h7m58s24))
        :mod (s3fb / 分别))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / 造成-01
    :ARG0 (s4e / 地震
        :mod (s4g / 该)
        :mod (s4h / 次)
        :place (s4t / 台 :mod (s4q / 全)))
    :ARG1 (s4a / and
        :op1 (s4r / 罹难-01 :ARG0 (s4p / 人 :quant 17))
        :op2 (s4w / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155))
        :op3 (s4l / 留置-01 :ARG1 (s4p3 / 人 :quant 37))
        :op4 (s4lo / 失联-00 :ARG1 (s4p4 / 人 :quant 2))
        :op5 (s4bu / 倒塌-01 :ARG1 (s4f / 房屋 :quant (s4f2 / 多) :unit (s4f3 / 栋)) :mod (s4f4 / 另有))
        :op6 (s4ds / 损毁-01
            :ARG1 (s4d / and
                :op1 (s4d1 / 道路 :quant (s4d2 / 许多))
                :op2 (s4d3 / 桥梁)
                :op3 (s4d4 / 流水线 :mod (s4d5 / 维生))
                :op4 (s4d6 / 学校)
                :op5 (s4d7 / 基建))
            :degree (s4dg / 不同 :mod (s4d8 / 程度))))
    :temporal (s4date / 截至 :op1 (s4d9 / date-entity :year 2024 :month 4 :day 13 :time (s4tm / h11m45)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5s / 停驶-00
        :ARG1 (s5r / and
            :op1 (railway-line :name (s5rn / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5h / 高铁)
            :op3 (s5sy / 系统 :mod (s5j / 捷运) :mod (s5k / 各)))
        :cause (s5e / 地震)
        :temporal (s5g / 适逢-00
            :ARG0 (s5e2 / 发生-01 :ARG1 s5e)
            :ARG1 (s5tm / 时段 :mod (s5tc / 通勤) :mod (s5hp / 高峰)))
        :mod (s5y / 一度)
        :mod (s5z / 全面)
        :aspect performance)
    :op2 (s5b / 启动-01
        :ARG0 (s5n / 业者 :quant (s5nq / 多家) :mod (s5cb / 客运))
        :ARG1 (s5lp / 接驳-01 :mod (s5ln / 临时))
        :ARG2 (s5sh / 疏运-00 :ARG1 (s5rs / 人潮 :mod (s5tg / 通勤)))
        :temporal (s5h2 / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6m / 均)
    :cause (s6i / 影响-01 :ARG0 (s6e / 地震))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG1 (s7q / 地震
            :quant 7
            :unit (s7u / 次)
            :ARG1-of (s7d / 达-01
                :ARG0 (s7m / 规模)
                :ARG1 (s7o / 以上 :op1 (s7mg / 规模 :quant 7.0))))
        :temporal (s7p / 期间
            :op1 (s7pa / 过去 :op1 (s7y / temporal-quantity :quant 50 :unit (s7yu / 年))))
        :mod (s7g / 共)
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7l / 地震
            :mod (s7la / 最近)
            :quant 1
            :unit (s7lu / 次)
            :ARG1-of (s7lv / 达-01
                :ARG0 (s7lm / 震级)
                :ARG1 (s7lo / 以上 :op1 (s7lg / 震级 :quant 7.0))))
        :ARG2 (s7eq / earthquake
            :name (s7en / name :op1 "恒春" :op2 "地震")
            :temporal (s7ed / date-entity :year 2006)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / 争议)

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9b / 贴出-01
        :ARG0 (s9f / individual-person
            :name (s9fn / name :op1 "傅崐萁")
            :mod (s9p / political-party :name (s9pn / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9hr / have-org-role-91
                :ARG2 (s9g / government-organization :name (s9gn / name :op1 "立法院"))
                :ARG3 (s9w / 委员 :place (s9co / county :name (s9cn / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9st / 状况
            :mod (s9z / 灾情)
            :possessor s9f
            :mod (s9zi / 自家))
        :ARG2 (s9pf / cultural-artifact :name (s9pfn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9and / and
        :op1 (s9sc / 散落-01
            :ARG1 (s9dy / 地 :quant 1)
            :place (s9wz / 中 :op1 (s9wu / 屋))
            :ARG0 (s9wp / 物品))
        :op2 (s9ws / 外宿-00
            :ARG0 (s9he / person :refer-person 3rd :refer-number singular)
            :companion (s9xu / individual-person
                :name (s9xn / name :op1 "徐榛蔚")
                :ARG1-of (s9xr / have-org-role-91
                    :ARG2 s9co
                    :ARG3 (s9xl / 县长)))
            :mod (s9ol / 只好)
            :aspect performance)))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10b / 批评-01
        :ARG0 (s10n / 网友 :quant (s10dq / 大批))
        :ARG1 (s10v / 视频
            :ARG1-of (s10pb / 发布-01
                :temporal? (s10hu / 后)))
        :ARG2 (s10q / and
            :op1 (s10sh / 手软-01
                :ARG1 (s10sa / 收礼-01 :ARG0 s9f :quote s10b))
            :op2 (s10mq / identity-91
                :ARG1 s10v
                :ARG2 (s10mj / 民脂民膏)))
        :aspect performance)
    :op2 (s10m / 移除-00
        :ARG0 s9f
        :ARG1 s10v
        :temporal (s10sb / 随后)
        :aspect performance)
    :op3 (s10t / 表示-01
        :ARG0 s9f
        :ARG1 (s10ac / and
            :op1 (s10ag / 惜福-01 :ARG0 s9f :aspect activity :quote s10t)
            :op2 (s10ah / 息灾-01 :ARG0 (s10ai / 造 :ARG0 s9f) :aspect activity :quote s10t)
            :op3 (s10ao / 祸延-01 :ARG1 (s10aj / 子孙) :quote s10t))
        :temporal (s10ac2 / 访问-01 :ARG1 (s10md / 媒体) :temporal (s10dd / date-entity :day 6))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11l / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG2-of (s11ic / include-91
            :ARG1 (s11and / and
                :op1 (s11w / individual-person
                    :name (s11wn / name :op1 "张维倩")
                    :ARG1-of (s11wr / have-org-role-91
                        :ARG2 (s11wo / government-organization :name (s11won / name :op1 "新北市" :op2 "议会"))
                        :ARG3 (s11wt / 总召 :mod (s11wp / 党团))))
                :op2 (s11etc / 等))))
    :ARG1 (s11j / 捐出-01
        :ARG0 s11l
        :ARG1 (s11x / 薪资 :quant 2000 :unit (s11y / 元))
        :mod (s11e / 每人)
        :quant (s11m / monetary-quantity :quant 5.6 :unit (s11mu / 万元))
        :aspect performance)
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 进行-01
        :ARG0 (s12w / individual-person
            :name (s12wn / name :op1 "王如意")
            :ARG1-of (s12wr / have-org-role-91
                :ARG2 (s12gv / government-organization :name (s12gvn / name :op1 "国会" :op2 "办公室"))
                :ARG3 (s12wm / 主任)))
        :ARG1 (s12d / 对比-01
            :ARG1 (s12x / 捐-01
                :ARG0 (s12y / 职员 :mod (s12yq / 全体)
                    :mod (s12yz / 议会 :place (s12yp / county :name (s12ypn / name :op1 "金门县"))))
                :ARG1 (s12xi / 薪资 :quant (s12xq / 一日) :ARG1-of (s12xs / 所得-01)))
            :ARG2 (s12ss / 等))
        :aspect performance)
    :op2 (s12st / 称-02
        :ARG0 s12w
        :ARG1 (s12ms / identity-91
            :ARG1 (s12am / 金额 :quant 5.6 :unit (s12amu / 万元))
            :ARG2 (s12fd / 离谱-01 :ARG1 s12am :degree intensifier :quote s12st))
        :aspect performance)
    :op3 (s12fy / 广受-01
        :ARG1 (s12fz / 发言 :poss s12w)
        :ARG2 (s12ds / 质疑-01
            :ARG0 (s12gp / 公众)
            :ARG1 (s12dl / 为-01
                :ARG1 (s12dm / 勒索 :mod (s12dn / 道德)))
            :aspect activity)
        :aspect performance)
    :op4 (s12yn / 引用-01
        :ARG0 (s12md / 网民)
        :ARG1 (s12kq / 言论
            :poss (s12cw / individual-person :name (s12cwn / name :op1 "柯文哲"))
            :temporal (s12gq / 任内 :op1 (s12tp / 台北市长))
            :ARG1-of (s12bp / 批评-01 :ARG0 s12md :ARG1 s12kq))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 称-02
    :ARG0 (s13z / individual-person
        :name (s13zn / name :op1 "张启楷")
        :ARG1-of (s13zz / 本人))
    :ARG1 (s13c / and
        :op1 (s13cc / 捐-01
            :ARG0 (s13ya / 人 :mod (s13yb / 每个))
            :quantity? (s13xi / 多少)
            :mod (s13mo / 都)
            :ARG1-of (s13id / identity-91 :ARG2 (s13m / 心意 :quant 1 :unit (s13um / 份)))
            :temporal (s13g / 在 :op1 (s13jz / 救灾 :mod (s13jj / 这) :mod (s13jn / 节骨眼)))
            :aspect performance)
        :op2 (s13q / 问题
            :mod (s13qu / 没有 :mod (s13qv / 多少))
            :ARG1-of (s13qq / identity-91 :ARG2 (s13qz / 物质 :op1 (s13qs / 精神)))
            :aspect state)
        :op3 (s13ea / 一心-01
            :ARG0 (s13ut / 咱 :mod (s13tp / 台湾人))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1f)
               (s1f :overlap s2d)
               (s2d :after s1f)
               (document-creation-time :before s3p)
               (s3p :after s2d)
               (s4c :after s3p)
               (s5s :after s4c)
               (s6c :after s5s)
               (document-creation-time :before s7f)
               (s7f :overlap s9b)
               (s9b :before s10b)
               (s10b :after s9b)
               (s11a :after s10b)
               (s12c :after s11a)
               (s13a :after s12c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2d)
            (author :full-affirmative s2p)
            (author :full-affirmative s2t)
            (author :full-affirmative s2f)
            (author :full-affirmative s2ob)
            (author :full-affirmative s3p)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r)
            (author :full-affirmative s4w)
            (author :full-affirmative s4l)
            (author :full-affirmative s4bu)
            (author :full-affirmative s5s)
            (author :full-affirmative s5b)
            (author :full-affirmative s6c)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s9b)
            (author :full-affirmative s9sc)
            (author :full-affirmative s9ws)
            (author :full-affirmative s10b)
            (author :full-affirmative s10m)
            (author :full-affirmative s10t)
            (author :full-affirmative s11a)
            (author :full-affirmative s11j)
            (author :full-affirmative s12c)
            (author :full-affirmative s12st)
            (author :full-affirmative s12yn)
            (author :full-affirmative s13a)
            (author :full-affirmative s13cc)
            (author :partial-affirmative s12bp))
    :coref ((s1q :same-event s4e)
            (s9f :same-entity s10v)
            (s9he :same-entity s9f)
            (s9f :same-entity s12w)
            (s12cw :same-entity s12w))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1e / 地震 :aspect performance :mod (s1r / 逆冲) :place (s1o / 近海 :part-of (s1c / county :name (s1cn / name :op1 "花莲" :op2 "县") :part-of (s1t / country-region :name (s1tn / name :op1 "台湾")))) :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1dp / 上午) :time (s1tm / h7m58m09s)))

# ::snt 2
# sentence level graph:
(s2r / 显示-01 :aspect performance :ARG0 (s2d / 资料 :mod (s2o / 观测) :possessor (s2g / government-organization :name (s2gn / name :op1 "中央" :op2 "气象署"))) :ARG1 (s2a / and :op1 (s2p / 位于-01 :aspect state :ARG0 (s2q / 震中) :ARG1 (s2co / and :op1 (s2n / 北纬 :quant 23.77 :unit (s2du / 度)) :op2 (s2e / 东经 :quant 121.66 :unit (s2du2 / 度)))) :op2 (s2ds / 达到-01 :aspect performance :ARG0 (s2mag / 震级 :mod (里氏) :possessor (s2ea / thing :refer-number singular :refer-person 3rd)) :ARG1 (s2mv / 震级 :quant 7.2 :unit (s2lv / 级) :mod (s2ml / ML))) :op3 (s2idx / identity-91 :aspect state :ARG1 (s2dp / 深度 :possessor (s2src / 震源)) :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2km / 千米))) :op4 (s2oo / 观测-01 :aspect performance :ARG0 s2g :ARG1 (s2a2 / and :op1 (s2eq2 / 地震 :ARG1-of (identity-91 :aspect state :ARG2 (s2in / 烈度 :quant 6 :mod (强)))) :op2 (s2eq3 / 地震 :ARG1-of (identity-91 :aspect state :ARG2 (s2in2 / 烈度 :quant 8 :unit (s2du3 / 度) :mod (s2vi / VIII))))) :place (s2vil / city-district :name (s2vn / name :op1 "和平" :op2 "村") :part-of (s2xl / human-settlement :name (s2xn / name :op1 "秀林" :op2 "乡") :part-of (s2cn / county :name (s2cnn / name :op1 "花莲" :op2 "县"))))))

# ::snt 3
# sentence level graph:
(s3a / and :op1 (s3p / 发布-01 :aspect performance :ARG0 (s3t / country-region :name (s3tn / name :op1 "台") :mod (s3q / 全)) :ARG1 (s3w / 警报 :quant 2 :unit (s3ud / 则) :mod (s3g / 国家) :mod (s3j / 级)) :mod (s3gong / 共) :temporal (s3pd / 期间 :op1 (s3eq / 地震))) :op2 (s3id / identity-91 :aspect state :ARG1 s3w :ARG2 (s3and / and :op1 (s3dt / date-entity :year 2024 :month 4 :day 3 :dayperiod (s3dp / 上午) :time (s3h1 / h7m58m18s)) :op2 (s3h2 / h7m58m24s)) :mod (s3fb / 分别)))

# ::snt 4
# sentence level graph:
(s4a / and :temporal (s4j / 截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time (s4h / h11m45))) :op1 (s4b / 造成-01 :aspect performance :ARG0 (s4e / 地震 :mod (该) :mod (次)) :ARG1 (s4and / and :op1 (s4lnan / 罹难-01 :aspect performance :ARG0 (s4p1 / 人 :quant 17)) :op2 (s4sh / 受伤-01 :aspect performance :ARG0 (s4p2 / 人 :quant 1155)) :op3 (s4lz / 留置-01 :aspect performance :ARG1 (s4p3 / 人 :quant 37)) :op4 (s4sl / 失联-00 :aspect performance :ARG1 (s4p4 / 人 :quant 2))) :place (s4ta / country-region :name (s4tan / name :op1 "台") :mod (s4qq / 全))) :op2 (or :op1 (s4c / 倒塌-01 :aspect performance :ARG1 (s4hs / 房屋 :quant (多) :unit (s4dong / 栋))) :op2 (s4q / 倒-01 :aspect performance :ARG1 s4hs :mod (半))) :op3 (s4f / 损毁-01 :aspect performance :ARG1 (s4inf / 基建 :ARG2-of (include-91 :ARG1 (and :op1 (s4rd / 道路 :quant (许多)) :op2 (s4bq / 桥梁) :op3 (s4wl / 流水线 :mod (维生)) :op4 (s4sc / 学校) :op5 (s4deng / 等)))) :extent (s4dg2 / 程度 :mod (不同))) :op4 (s4g / 严重-01 :aspect state :ARG1 (s4gz / 灾情 :place (s4dz / 东部 :part-of (s4ttw / country-region :name (s4tnn / name :op1 "台湾")))) :degree intensifier :mod (最为) :mod (又)))

# ::snt 5
# sentence level graph:
(s5c / consecutive :mod (另外) :op1 (s5st / 停驶-00 :aspect performance :ARG1 (and :op1 (s5r / 北回线 :mod (台铁)) :op2 (s5h / 高铁) :op3 (s5sys / 系统 :mod (捷运) :quant (各))) :mod (一度) :mod (全面) :temporal (s5e / 地震)) :op2 (s5qi / 启动-01 :aspect performance :ARG0 (s5k / 业者 :mod (客运) :quant (多家) :mod (后续)) :ARG1 (and :op1 (s5jie / 接驳-00 :aspect performance :ARG1 (s5pp / 人潮 :mod (通勤)) :mod (临时)) :op2 (s5shu / 疏运-00 :aspect performance :ARG1 s5pp))))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01 :aspect performance :ARG1 (s6and / and :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路")) :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路")) :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改"))) :mod (均) :cause (s6ii / 影响-01 :aspect performance :ARG0 (s6q / 地震)))

# ::snt 7
# sentence level graph:
(s7a / and :op1 (s7f / 发生-01 :aspect performance :ARG1 (s7e / 地震 :quant 7 :unit (s7ci / 次) :ARG1-of (达到-01 :aspect performance :ARG1 (s7sc / 规模 :quant 7.0 :mod (以上)))) :mod (共) :place (s7t / country-region :name (s7tn / name :op1 "台湾")) :temporal (s7pd / 期间 :op1 (temporal-quantity :quant 50 :unit (s7nian / 年) :mod (过去)))) :op2 (s7id / identity-91 :aspect state :ARG1 (s7l / 地震 :mod (最近) :quant 1 :unit (s7ci2 / 次) :ARG1-of (达到-01 :aspect performance :ARG1 (s7sc2 / 震级 :quant 7.0 :mod (以上)))) :ARG2 (s7b / 地震 :mod (s7cy / city :name (s7cyn / name :op1 "恒春")) :temporal (s7dy / date-entity :year 2006))))

# ::snt 8
# sentence level graph:
(s8c / 争议)

# ::snt 9
# sentence level graph:
(s9a / and :op1 (s9t / 贴出-01 :aspect performance :ARG0 (s9f / individual-person :name (s9fn / name :op1 "傅崐萁") :ARG1-of (have-org-role-91 :ARG2 (s9pp / political-party :name (s9pn / name :op1 "中国" :op2 "国民党")) :ARG3 (s9w / 委员 :mod (立法) :place (s9cn / county :name (s9cnn / name :op1 "花莲" :op2 "县")))) ) :ARG1 (s9st / 状况 :mod (自家) :mod (灾情)) :place (s9fb / product :name (s9fbn / name :op1 "Facebook")) :temporal (s9d / date-entity :month 4 :day 5)) :op2 (s9s / 散落-01 :aspect performance :ARG1 (s9wp / 物品 :place (s9zh / 中 :op1 (s9wu / 屋))) :place (s9yd / 地 :quant 1)) :op3 (s9o / 外宿-00 :aspect performance :ARG0 (and :op1 (s9p / person :refer-person 3rd :refer-number singular) :op2 (s9j / individual-person :name (s9jn / name :op1 "徐榛蔚") :ARG1-of (have-rel-role-91 :ARG2 s9f :ARG3 (s9sp / 妻子)) :ARG1-of (have-org-role-91 :ARG3 (s9xz / 县长)))) :mod (只好)))

# ::snt 10
# sentence level graph:
(s10c / consecutive :op1 (s10b / 批评-01 :aspect performance :ARG0 (s10w / 网友 :quant (大批)) :ARG1 (and :op1 (s10r / 收礼-00 :aspect state :ARG0 (s10p / person :refer-person 3rd :refer-number singular)) :op2 (identity-91 :aspect state :ARG1 s10p :ARG2 (s10dm / 民脂民膏))) :temporal (后 :op1 (s10pb / 发布-01 :aspect performance :ARG1 (s10vid / 视频)))) :op2 (s10yc / 移除-00 :aspect performance :ARG0 (s10f / individual-person :name (s10fn / name :op1 "傅崐萁")) :ARG1 (s10vd / 视频) :temporal (s10sui / 随后)) :op3 (s10rr / 表示-01 :aspect performance :ARG0 s10f :ARG1 (and :op1 (s10gxf / 惜福-01 :aspect performance :ARG0 (s10wm / person :refer-person 1st :refer-number plural) :mod (要) :temporal (以来 :op1 (s10ag / 自古)) :quote s10rr) :op2 (s10xj / 息灾-00 :aspect performance :mod (才能) :quote s10rr) :op3 (s10zao / 造-01 :aspect performance :ARG1 (s10kye / 口业 :mod (任何)) :quote s10rr) :op4 (s10hy / 祸延-00 :aspect performance :ARG1 (s10zi / 子孙) :quote s10rr)) :temporal (s10jsh / 接受-01 :aspect performance :ARG0 s10f :ARG1 (s10fw / 访问-01 :aspect performance :ARG0 (s10mm / 媒体) :ARG1 s10f) :temporal (s10dd / date-entity :day 6))))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01 :aspect performance :ARG0 (s11yi / 议员 :quant 28 :unit (s11wei / 位) :ARG2-of (include-91 :ARG1 (and :op1 (s11zw / individual-person :name (s11zwn / name :op1 "张维倩") :ARG1-of (have-org-role-91 :ARG2 (s11dj / political-party :name (s11dn / name :op1 "民主" :op2 "进步" :op3 "党")) :ARG3 (s11zj / 总召))) :op2 (s11etc / 等)))) :ARG1 (and :op1 (s11d1 / 捐出-01 :aspect performance :ARG0 (s11ren / 人 :mod (每)) :ARG1 (monetary-quantity :quant 2000 :unit (s11yuan / 元))) :op2 (s11d2 / 捐出-01 :aspect performance :ARG0 s11yi :ARG1 (monetary-quantity :quant 5.6 :unit (s11wy / 万元)) :mod (共))) :temporal (s11dd / date-entity :month 4 :day 5))

# ::snt 12
# sentence level graph:
(s12a / and :op1 (s12d / 对比-01 :aspect performance :ARG0 (s12wr / individual-person :name (s12wrn / name :op1 "王如意") :ARG1-of (have-org-role-91 :ARG2 (s12go / government-organization :name (s12gn / name :op1 "国会") :mod (办公室)) :ARG3 (s12ch / 主任))) :ARG1 (s12c / 捐-01 :aspect performance :ARG0 (s12jw / 职员 :mod (全体) :place (s12yi / 议会 :place (s12kz / county :name (s12kzn / name :op1 "金门" :op2 "县")))) :ARG1 (s12sl / 薪资 :mod (一日) :ARG1-of (s12de / 得-01)) :mod (等)) :mod (则)) :op2 (s12ch2 / 称-02 :aspect performance :ARG0 s12wr :ARG1 (s12df / 离谱-01 :aspect state :ARG1 (s12ms / 金额 :mod (monetary-quantity :quant 5.6 :unit (s12wy / 万元))) :degree intensifier :mod (太) :mod (真的))) :op3 (s12zy / 质疑-01 :aspect performance :ARG0 (s12gg / 公众 :mod (广受)) :ARG1 (s12id / identity-91 :aspect state :ARG1 (s12fy / 发言 :possessor s12wr) :ARG2 (s12dq / 勒索-01 :mod (道德))) :temporal (s12qh / 其后)) :op4 (s12yy / 引用-01 :aspect performance :ARG0 (s12wy2 / 网民 :quant (有)) :ARG1 (s12yan / 言论 :possessor (s12kw / individual-person :name (s12kwn / name :op1 "柯文哲") :ARG1-of (have-org-role-91 :ARG3 (s12zz2 / 主席 :mod (党)))) :temporal (s12gw / 过往) :temporal (s12rz / 任内 :op1 (s12tp / 市长 :place (city :name (s12cn / name :op1 "台北")))))) :op5 (s12pp / 批评-01 :aspect performance :ARG0 s12wy2 :ARG1 (s12kq / 讨厌-01 :aspect state :ARG0 s12kw :degree intensifier :mod (最) :ARG1 (s12yu / 遇到-01 :aspect performance :ARG0 s12kw :ARG1 (s12zai / 灾难 :mod (地震) :mod (等)))))

# ::snt 13
# sentence level graph:
(s13c / 称-02 :aspect performance :ARG0 (s13z / individual-person :name (s13zn / name :op1 "张启楷") :mod (本人)) :ARG1 (s13a / and :op1 (identity-91 :aspect state :ARG1 (s13d / 捐-01 :aspect performance :ARG0 (s13r / 人 :mod (每个)) :ARG1 (s13m / thing :mod (多少)) :quote s13c) :ARG2 (s13x / 心意 :quant 1 :unit (s13fen / 份)) :mod (都)) :op2 (s13ex / exist-91 :polarity - :aspect state :ARG2 (s13q / 问题 :mod (多少)) :quote s13c) :op3 (s13y / 一心-01 :aspect state :ARG0 (s13p / person :refer-person 1st :refer-number plural :mod (s13tw / country-region :name (s13twn / name :op1 "台湾"))) :topic (s13v / and :op1 (s13wu / 物质) :op2 (s13jing / 精神)) :quote s13c :mod (大家))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1e)
               (s1e :overlap s2r)
               (s1e :overlap s3p)
               (s1e :overlap s4b)
               (s1e :overlap s5st)
               (s1e :overlap s6c)
               (document-creation-time :before s3dt)
               (s3dt :contained s3p)
               (s3p :overlap s3id)
               (s2r :overlap s2ds)
               (s2r :overlap s2p)
               (s2r :overlap s2idx)
               (s2r :overlap s2oo)
               (document-creation-time :before s4d)
               (s4d :overlap s4b)
               (s4b :overlap s4c)
               (s4b :overlap s4q)
               (s4b :overlap s4f)
               (s4b :overlap s4g)
               (s4b :overlap s4lnan)
               (s4b :overlap s4sh)
               (s4b :overlap s4lz)
               (s4b :overlap s4sl)
               (s5st :overlap s5qi)
               (s5st :overlap s5jie)
               (s5st :overlap s5shu)
               (s6c :overlap s6ii)
               (present-reference :overlap s7f)
               (s7f :overlap s7id)
               (document-creation-time :before s9d)
               (s9d :contained s9t)
               (s9t :overlap s9s)
               (s9t :overlap s9o)
               (s9t :after s10b)
               (s10b :overlap s10pb)
               (s10b :overlap s10yc)
               (s10b :overlap s10rr)
               (s10rr :overlap s10jsh)
               (s10rr :overlap s10gxf)
               (s10rr :overlap s10xj)
               (s10rr :overlap s10zao)
               (s10rr :overlap s10hy)
               (s10rr :overlap s10fw)
               (document-creation-time :before s10dd)
               (s10dd :contained s10jsh)
               (s10b :after s11a)
               (document-creation-time :before s11dd)
               (s11dd :contained s11a)
               (s11a :overlap s11d1)
               (s11a :overlap s11d2)
               (s11a :after s12d)
               (s12d :overlap s12c)
               (s12d :overlap s12ch2)
               (s12d :overlap s12zy)
               (s12d :overlap s12yy)
               (s12d :overlap s12pp)
               (s12d :overlap s12df)
               (s12d :overlap s12kq)
               (s12d :overlap s12id)
               (s12d :after s13c)
               (s13c :overlap s13d)
               (s13c :overlap s13ex)
               (s13c :overlap s13y))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s2r)
            (author :full-affirmative s2p)
            (author :full-affirmative s2ds)
            (author :full-affirmative s2idx)
            (author :full-affirmative s2oo)
            (author :full-affirmative s3p)
            (author :full-affirmative s3id)
            (author :full-affirmative s4b)
            (author :full-affirmative s4lnan)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4lz)
            (author :full-affirmative s4sl)
            (author :full-affirmative s4c)
            (author :full-affirmative s4q)
            (author :full-affirmative s4f)
            (author :full-affirmative s4g)
            (author :full-affirmative s5st)
            (author :full-affirmative s5qi)
            (author :full-affirmative s5jie)
            (author :full-affirmative s5shu)
            (author :full-affirmative s6c)
            (author :full-affirmative s6ii)
            (author :full-affirmative s7f)
            (author :full-affirmative s7id)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9o)
            (author :full-affirmative s10b)
            (author :full-affirmative s10pb)
            (author :full-affirmative s10yc)
            (author :full-affirmative s10rr)
            (author :full-affirmative s10gxf)
            (author :full-affirmative s10xj)
            (author :full-affirmative s10zao)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10jsh)
            (author :full-affirmative s10fw)
            (author :full-affirmative s11a)
            (author :full-affirmative s11d1)
            (author :full-affirmative s11d2)
            (author :full-affirmative s12d)
            (author :full-affirmative s12c)
            (author :full-affirmative s12ch2)
            (author :full-affirmative s12df)
            (author :full-affirmative s12zy)
            (author :full-affirmative s12id)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12pp)
            (author :full-affirmative s12kq)
            (author :full-affirmative s13c)
            (author :full-affirmative s13d)
            (author :full-affirmative s13y)
            (author :full-negative s13ex))
    :coref ((s1e :same-event s2ea)
            (s1e :same-event s3eq)
            (s1e :same-event s4e)
            (s1e :same-event s5e)
            (s1e :same-event s6q)
            (s1t :same-entity s3tn-ref)
            (s1t :same-entity s7t)
            (s1t :same-entity s13tw)
            (s1c :same-entity s2cn)
            (s1c :same-entity s9cn)
            (s9f :same-entity s9p)
            (s9f :same-entity s10f)
            (s12wr :same-entity s13z))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发生-01
    :ARG1 (s1x2 / 地震-01
        :mod (s1x3 / 逆冲))
    :place (s1x4 / 近海
        :part-of (s1c2 / county
            :name (s1n2 / name
                :op1 "台湾"
                :op2 "花莲"
                :op3 "县")))
    :aspect performance
    :time (s1d2 / date-entity
        :year 2024
        :month 4
        :day 3
        :time "7h58m09s")
    :mod (s1x6 / 上午))

# ::snt 2
# sentence level graph:
(s2a3 / and
    :op1 (s2x17 / 显示-01
        :ARG0 (s2x2 / 资料
            :mod (s2x3 / 观测
                :possessor (s2g / government-organization
                    :name (s2n / name
                        :op1 "中央"
                        :op2 "气象署"))))
        :ARG1 (s2a / and
            :op1 (s2h / have-place-91
                :ARG1 (s2x16 / 震中)
                :ARG2 (s2a2 / and
                    :op1 (s2l2 / location
                        :direction (s2x14 / 北)
                        :unit (s2x15 / 度)
                        :quant 23.77)
                    :op2 (s2l / location
                        :direction (s2x12 / 东)
                        :unit (s2x13 / 度)
                        :quant 121.66)))
            :op2 (s2x7 / 达到-01
                :ARG0 (s2x9 / 震级
                    :mod (s2x10 / 里氏)
                    :mod (s2x11 / 地震))
                :ARG1 (s2s / seismic-quantity
                    :unit (s2x8 / 级)
                    :quant 7.2)
                :aspect state)
            :op3 (s2i2 / identity-91
                :ARG1 (s2x5 / 深度
                    :possessor (s2x6 / 震源))
                :ARG2 (s2d / distance-quantity
                    :unit (s2x4 / 千米)
                    :quant 15.5)))
        :aspect state)
    :op2 (s2x / 观测
        :ARG1 (s2a4 / and
            :op1 (s2i3 / identity-91
                :ARG1 (s2e / earthquake
                    :name (s2n2 / name
                        :op1 "地震")
                    :possessor (s2x18 / 烈度
                        :mod (s2x20 / 最大)))
                :ARG2 (s2s2 / seismic-quantity
                    :quant 6
                    :unit (s2x19 / 强)))
            :op2 (s2i4 / identity-91
                :ARG2 (s2s3 / seismic-quantity
                    :quant 8)
                :unit (s2x23 / 度)
                :place (s2x21 / 表
                    :mod (s2x22 / 烈度
                        :possessor (s2e2 / earthquake
                            :name (s2n3 / name
                                :op1 "麦加利"
                                :op2 "地震"))))))
        :aspect performance)
    :place (s2c3 / county
        :name (s2n4 / name
            :op1 "花莲"
            :op2 "县"
            :op3 "秀林"
            :op4 "乡"
            :op5 "和平"
            :op6 "村")))

# ::snt 3
# sentence level graph:
(s3x / 发布-01
    :ARG0 (s3r / region
        :name (s3n / name
            :op1 "全"
            :op2 "台"))
    :ARG1 (s3x5 / 警报
        :quant 2
        :unit (s3x6 / 则)
        :mod (s3x7 / 国家级))
    :aspect performance
    :temporal (s3x8 / 期间
        :op1 (s3x9 / 地震))
    :time (s3a / and
        :op1 (s3d2 / date-entity
            :time (s3h2 / h7m58s18))
        :op2 (s3d / date-entity
            :time (s3h / h7m58s24))))

# ::snt 4
# sentence level graph:
(s4x / 造成-01
    :ARG0 (s4x2 / 地震
        :place (s4r / region
            :name (s4n / name
                :op1 "全"
                :op2 "台")))
    :ARG1 (s4a / and
        :op1 (s4x3 / 罹难-01
            :ARG1 (s4x9 / 人
                :quant 17)
            :aspect performance)
        :op2 (s4x4 / 受伤-01
            :ARG1 (s4x10 / 人
                :quant 1155)
            :aspect performance)
        :op3 (s4x5 / 留置-01
            :ARG1 (s4x11 / 人
                :quant 37)
            :aspect performance)
        :op4 (s4x6 / 失联-01
            :ARG1 (s4x12 / 人
                :quant 2)
            :aspect performance))
    :ARG2 (s4a2 / and
        :op1 (s4x7 / 倒塌-01
            :ARG1 (s4x13 / 房屋)
            :aspect performance)
        :op2 (s4x8 / 半倒-01
            :ARG1 s4x13
            :aspect performance)
        :op3 (s4x14 / 损毁-01
            :ARG1 (s4a3 / and
                :op1 (s4x15 / 道路)
                :op2 (s4x16 / 桥梁)
                :op3 (s4x17 / 流水线
                    :mod (s4x27 / 维生))
                :op4 (s4x18 / 学校))
            :ARG3-of (s4h / have-degree-92
                :ARG1 (s4x20 / 灾情)
                :ARG2 (s4x21 / 严重
                    :mod (s4x24 / 最为))
                :aspect state
                :place (s4r2 / region
                    :name (s4n2 / name
                        :op1 "台湾")
                    :mod (s4x19 / 东部)))
            :aspect performance
            :mod (s4x25 / 程度
                :mod (s4x26 / 不同))))
    :temporal (s4x22 / 截至
        :op1 (s4d2 / date-entity
            :year 2024
            :month 4
            :day 13
            :time (s4x23 / 11h45s)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a3 / and
    :op1 (s5x7 / 停驶-01
        :ARG1 (s5a2 / and
            :op1 (s5r / railway-line
                :name (s5n / name
                    :op1 "台铁"
                    :op2 "北回线"))
            :op2 (s5x12 / 高铁)
            :op3 (s5x10 / 系统
                :mod (s5x11 / 捷运)
                :mod (s5x22 / 各)))
        :aspect performance
        :mod (s5x8 / 全面)
        :mod (s5x9 / 一度))
    :op2 (s5x14 / 启动-01
        :ARG0 (s5x15 / 业者
            :mod (s5x16 / 客运)
            :quant (s5x17 / 多家))
        :ARG1 (s5a4 / and
            :op1 (s5x24 / 接驳-01
                :ARG1 (s5x19 / 人潮
                    :mod (s5x20 / 通勤))
                :aspect performance)
            :op2 (s5x25 / 疏运
                :ARG1 s5x19
                :aspect performance))
        :mod (s5x21 / 临时)
        :aspect performance
        :mod (s5x23 / 后续))
    :cause (s5x40 / 适逢-01
        :ARG1 (s5x36 / 时段
            :mod (s5x37 / 高峰
                :mod (s5x38 / 通勤)))
        :temporal (s5x41 / 时
            :op1 (s5x34 / 发生-01
                :ARG0 (s5x35 / 地震)
                :aspect activity))
        :aspect activity))

# ::snt 6
# sentence level graph:
(s6x / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r / road
            :name (s6n / name
                :op1 "中横公路"))
        :op2 (s6r2 / road
            :name (s6n2 / name
                :op1 "苏花公路"))
        :op3 (s6r3 / road
            :name (s6n3 / name
                :op1 "苏花改")))
    :cause (s6x5 / 影响-01
        :ARG0 (s6x6 / 地震)
        :aspect performance)
    :aspect performance
    :mod (s6x2 / 均))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 发生-01
        :ARG1 (s7x2 / 地震
            :mod (s7s2 / seismic-quantity
                :quant 7.0
                :scale (s7x10 / 以上)))
        :aspect performance
        :mod (s7f / frequency-quantity
            :unit (s7x3 / 次)
            :quant 7)
        :place (s7r / region
            :name (s7n2 / name
                :op1 "台湾"))
        :temporal (s7x5 / 过去50年间))
    :op2 (s7i2 / identity-91
        :ARG1 (s7x4 / 地震
            :mod (s7x7 / 最近)
            :unit (s7x8 / 次)
            :quant (s7x9 / 1)
            :mod (s7s / seismic-quantity
                :quant 7.0
                :scale (s7x12 / 以上)))
        :ARG2 (s7e / earthquake
            :name (s7n / name
                :op1 "恒春"
                :op2 "地震")
            :temporal (s7d / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 贴出-01
        :ARG0 (s9i / individual-person
            :name (s9n / name
                :op1 "傅崐萁")
            :ARG1-of (s9h / have-org-role-91
                :ARG2 (s9x5 / 委员
                    :ARG0 (s9p / political-party
                        :name (s9n2 / name
                            :op1 "国民党")
                        :part-of (s9x3 / 中国))
                    :place (s9c / county
                        :name (s9n3 / name
                            :op1 "花莲"))
                    :mod (s9x4 / 立法))
                :aspect state))
        :ARG1 (s9s / 状况
            :mod (s9d / 灾情))
        :place (s9l / platform
            :name (s9n4 / name
                :op1 "Facebook"))
        :time (s9d2 / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9x2 / 外宿-01
        :ARG0 s9i
        :ARG1 (s9i2 / individual-person
            :name (s9n5 / name
                :op1 "徐榛蔚")
            :ARG1-of (s9h2 / have-org-role-91
                :ARG2 (s9r2 / 县长
                    :part-of s9c))
            :ARG1-of (s9h3 / have-rel-role-91
                :ARG2 s9i
                :ARG4 (s9x10 / 妻子)))
        :reason (s9e / 散落-01
            :ARG1 (s9t / thing
                :place (s9x7 / 中
                    :op1 (s9x8 / 屋)))
            :place (s9x6 / 一地)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10x / 批评-01
        :ARG0 (s10x2 / 网友)
        :ARG1 (s10a2 / and
            :op1 (s10x9 / 收礼-01
                :ARG0 (s10i2 / individual-person
                    :name (s10n2 / name
                        :op1 "其")
                    :refer-person 3rd
                    :refer-number plural)
                :mod (s10x28 / 收到
                    :mod (s10x17 / 手软))
                :aspect performance)
            :op2 (s10i3 / identity-91
                :ARG2 (s10x27 / 民脂民膏)
                :mod (s10x26 / 都)))
        :aspect performance
        :temporal (s10x6 / 后
            :op1 (s10x7 / 发布-01
                :ARG1 (s10x8 / 视频)
                :aspect performance)))
    :op2 (s10x4 / 移除-01
        :ARG0 (s10i / individual-person
            :name (s10n / name
                :op1 "傅崐萁"))
        :ARG1 (s10x3 / 视频)
        :aspect performance)
    :op3 (s10x5 / 表示-01
        :ARG0 s10i
        :ARG1 (s10a / and
            :op1 (s10x14 / 大灾-大难
                :temporal (s10x15 / 以来
                    :op1 (s10x16 / 自古)))
            :op2 (s10h / have-condition-91
                :ARG1 (s10x18 / 惜福
                    :ARG0 (s10p / person
                        :name (s10n3 / name
                            :op1 "我们")
                        :refer-number plural
                        :refer-person 1st)
                    :aspect imperfective
                    :mode imperative)
                :ARG2 (s10x19 / 息灾
                    :ARG1 s10p)
                :aspect habitual)
            :op3 (s10h2 / have-cause-91
                :ARG1 (s10x20 / 造-01
                    :ARG1 (s10x21 / 口业
                        :mod (s10x24 / 任何))
                    :aspect process)
                :ARG2 (s10x22 / 祸延
                    :ARG1 (s10x23 / 子孙)
                    :mod (s10x25 / 都)
                    :aspect process)
                :aspect habitual))
        :aspect performance
        :time (s10d / date-entity
            :day 6)
        :temporal (s10x10 / 时
            :op1 (s10x11 / 接受-01
                :ARG0 s10i
                :ARG1 (s10x12 / 访问-01
                    :ARG0 (s10x13 / 媒体)
                    :aspect activity)
                :aspect activity))))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11x2 / 议员
        :quant 28
        :example (s11p3 / person
            :name (s11n5 / name
                :op1 "张维倩")
            :ARG0-of (s11i2 / identity-91
                :ARG1 (s11x8 / 总召
                    :part-of (s11x9 / 党团))))
        :possessor (s11p4 / political-party
            :name (s11n / name
                :op1 "民主"
                :op2 "进步"
                :op3 "党")
            :part-of (s11p2 / political-organization
                :name (s11n4 / name
                    :op1 "议会")
                :possessor (s11c / city
                    :name (s11n3 / name
                        :op1 "新北市")))))
    :ARG1 (s11x3 / 捐出-01
        :ARG1 (s11x5 / 薪资
            :quant 2000
            :unit (s11u / 元))
        :manner (s11x4 / 每人)
        :aspect process
        :ARG1-of (s11i3 / identity-91
            :ARG2 (s11m / monetary-quantity
                :quant 5.6
                :unit (s11x6 / 万元))))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 称-02
        :ARG0 (s12a2 / and
            :op1 (s12i2 / individual-person
                :name (s12n6 / name
                    :op1 "张启楷")
                :ARG1-of (s12h4 / have-org-role-91
                    :ARG2 (s12p6 / political-organization
                        :name (s12n9 / name
                            :op1 "台湾"
                            :op2 "民众"
                            :op3 "党"
                            :op4 "立法"
                            :op5 "委员"))))
            :op2 (s12i3 / individual-person
                :name (s12n7 / name
                    :op1 "王如意")
                :ARG1-of (s12h7 / have-org-role-91
                    :ARG2 (s12p5 / political-organization
                        :name (s12n8 / name
                            :op1 "国会"
                            :op2 "办公室"
                            :op3 "主任"))))
            :manner (s12x25 / 捐-01
                :ARG0 (s12p3 / person
                    :name (s12n4 / name
                        :op1 "职员")
                    :possessor (s12g / government-organization
                        :name (s12n5 / name
                            :op1 "金门县"
                            :op2 "议会")))
                :ARG1 (s12x26 / 薪资
                    :quant (s12x27 / 1)
                    :unit (s12x28 / 日))
                :purpose (s12x29 / 进行-01
                    :ARG1 (s12x30 / 对比)
                    :aspect process)
                :aspect performance))
        :ARG1 (s12x4 / 离谱-01
            :ARG0 (s12x5 / 金额
                :quant 5.6
                :unit (s12x6 / 万元))
            :degree intensifier)
        :aspect performance)
    :op2 (s12x7 / 质疑-01
        :ARG0 (s12x8 / 公众)
        :ARG1 (s12i4 / identity-91
            :ARG1 (s12x9 / 发言-01
                :possessor s12a2
                :aspect performance)
            :ARG2 (s12x10 / 勒索
                :mod (s12x31 / 道德)))
        :aspect performance
        :temporal (s12x32 / 后
            :op1 s12x9))
    :op3 (s12x2 / 批评-01
        :ARG0 (s12p / person
            :name (s12n / name
                :op1 "网民")
            :ARG1-of (s12x11 / 引用-01
                :ARG1 (s12x3 / 言论
                    :possessor (s12p2 / person
                        :name (s12n2 / name
                            :op1 "柯文哲")
                        :ARG1-of (s12h / have-org-role-91
                            :ARG2 (s12x12 / 党-主席))
                        :ARG0-of (s12x14 / 任内
                            :ARG1 (s12x15 / 市长
                                :possessor (s12c / city
                                    :name (s12n10 / name
                                        :op1 "台北")))
                            :aspect performance
                            :temporal (s12x33 / 过往)))
                    :purpose (s12x13 / 批评-02
                        :ARG0 (s12s / s12p2)
                        :ARG2 (s12a3 / and
                            :op1 (s12x16 / 讨厌-01
                                :ARG1 (s12x17 / 捐-01
                                    :ARG1 (s12x18 / 薪水
                                        :quant (s12x19 / 一)
                                        :unit (s12x20 / 月))
                                    :temporal (s12x21 / 遇到-01
                                        :ARG1 (s12x22 / 地震)
                                        :aspect activity)
                                    :aspect activity)
                                :aspect state)
                            :op2 (s12x23 / 贪污-01
                                :ARG0 (s12i5 / individual-person
                                    :name (s12n3 / name
                                        :op1 "我"))
                                :polarity -
                                :cause-of (s12h3 / have-91
                                    :ARG0 s12i5
                                    :ARG1 (s12x24 / 钱)
                                    :polarity -
                                    :aspect state)
                                :aspect process))))
                :aspect performance))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 称-02
    :ARG0 (s13p / person
        :name (s13n / name
            :op1 "张启楷")
        :mod (s13m / 本人))
    :ARG1 (s13a / and
        :op1 (s13x3 / 是-01
            :ARG1 (s13x2 / 捐-01
                :ARG0 (s13p2 / person
                    :mod "每个"
                    :unit (s13x6 / 个))
                :ARG1 (s13x7 / 多少)
                :temporal (s13x12 / 节骨眼
                    :op1 (s13x13 / 救灾)))
            :ARG2 (s13x4 / 心意
                :quant 1
                :unit (s13x5 / 份))
            :aspect state)
        :op2 (s13h / have-91
            :ARG1 (s13x8 / 问题
                :mod (s13x9 / 多少))
            :aspect state)
        :op3 (s13x10 / 一心-00
            :ARG0 (s13p3 / person
                :mod (s13x11 / 台湾)
                :refer-number plural
                :refer-person incl)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1d2 :overlap s1x)
        (s2x17 :before s2x7)
        (document-creation-time :before s2x17)
        (s2x17 :overlap s2x3)
        (s2x17 :contained s2x)
        (s3x8 :contained s3x)
        (s3x :overlap s3a)
        (s4x22 :before s4x)
        (s4x7 :overlap s4x8)
        (s4x :overlap s4a2)
        (document-creation-time :before s4x)
        (s4x3 :overlap s4x4)
        (s4x4 :overlap s4x5)
        (s4x5 :overlap s4x6)
        (s4x6 :overlap s4x7)
        (s4x7 :overlap s4x14)
        (s5x40 :contained s5x7)
        (s5x7 :after s5x14)
        (document-creation-time :before s5x7)
        (s5x14 :contained s5x24)
        (s5x14 :contained s5x25)
        (s6x5 :after s6x)
        (document-creation-time :before s6x)
        (s7x5 :contained s7x)
        (document-creation-time :before s7x)
        (s9e :after s9x)
        (s9e :after s9x2)
        (document-creation-time :before s9x)
        (s9x :after s9x2)
        (s10x :after s10x4)
        (s10x11 :after s10x5)
        (s10x7 :after s10x)
        (document-creation-time :before s10x)
        (s10x :before s10x9)
        (s10x4 :after s10x12)
        (s10x12 :overlap s10x5)
        (s10x5 :after s10x18)
        (s10x20 :after s10x22)
        (s10x18 :after s10x19)
        (s11x :after s11x3)
        (document-creation-time :after s11x)
        (document-creation-time :after s12x)
        (s12x :after s12x7)
        (s12x7 :contained s12x2)
        (s12x2 :contained s12x11)
        (s12x25 :after s12x29)
        (s12x30 :after s12x)
        (s12x30 :after s12x4)
        (s12x9 :after s12x7)
        (s12x11 :overlap s12x2)
        (s12x23 :after s12h3)
        (document-creation-time :after s13x)
        (s13h :overlap s13x10)
        (s13x :overlap s13x10))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x17)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x17)
        (author :full-affirmative s2x)
        (root :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x)
        (root :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x25)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x34)
        (author :full-affirmative s5x40)
        (author :full-affirmative s5x14)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7a)
        (root :modal author)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9h)
        (author :full-affirmative s9e)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x2)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x20)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10h2)
        (author :full-affirmative s10x5)
        (author :neutral-affirmative s10x12)
        (author :full-affirmative s10x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x29)
        (author :full-affirmative s12x25)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x7)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x21)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12h3)
        (author :full-affirmative s12x23)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x3)
        (author :full-negative s13h)
        (author :full-affirmative s13h)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x)))

### Differences between run 1 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 近海 :op1 county; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h7m58s09; h7m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (60 more)
  you have, the gold does not: 资料 :poss government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (38 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 警报 :mod 国家; 国家; 警报 :mod 级; 级; 发布-01 :temporal and; date-entity :dayperiod 上午; 上午; and :mod 分别; 分别
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 罹难-01 :aspect performance; 受伤-01 :ARG1 人; 受伤-01 :aspect performance; 留置-01 :aspect performance; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人 ... (31 more)
  you have, the gold does not: 地震 :mod 该; 该; 地震 :mod 次; 次; 地震 :place 台; 台; 台 :mod 全; 全; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op4 失联-00; 失联-00; 失联-00 :ARG1 人; and :op5 倒塌-01 ... (15 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; railway-line; railway-line :name name; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 启动-01 :ARG1 and; and; and :op1 接驳-01 ... (18 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; and :op1 None; None; None :name name; 停驶-00 :cause 地震; 停驶-00 :temporal 适逢-00; 适逢-00; 适逢-00 :ARG0 发生-01; 发生-01 :ARG1 地震; 适逢-00 :ARG1 时段; 时段 :mod 通勤 ... (10 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 影响-01 :aspect performance
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; name :op1 "台湾"; 发生-01 :temporal 过去50年间; 过去50年间 ... (7 more)
  you have, the gold does not: 地震 :quant 7; 达-01 :ARG1 地震; 达-01; 达-01 :ARG0 规模; 规模; 达-01 :ARG1 以上; 以上 :op1 规模; 规模; 规模 :quant 7.0; 发生-01 :temporal 期间; 期间; 期间 :op1 过去; 过去; 过去 :op1 temporal-quantity ... (16 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :mod 立法; 立法; have-org-role-91 :aspect state; 贴出-01 :place platform; platform; platform :name name; 贴出-01 :time date-entity; and :op2 外宿-01 ... (18 more)
  you have, the gold does not: consecutive; consecutive :op1 贴出-01; individual-person :mod political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "立法院"; have-org-role-91 :ARG3 委员; name :op2 "县"; 状况 :possessor individual-person; 状况 :mod 自家; 自家 ... (25 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance ... (65 more)
  you have, the gold does not: 网友 :quant 大批; 大批; 批评-01 :ARG1 视频; 发布-01 :temporal? 后; 批评-01 :ARG2 and; and :op1 手软-01; 手软-01; 手软-01 :ARG1 收礼-01; 收礼-01 :ARG0 s9f; 收礼-01 :quote 批评-01; identity-91 :ARG1 视频; consecutive :op2 移除-00; 移除-00; 移除-00 :ARG0 s9f ... (24 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party ... (13 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name ... (13 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; name :op1 "张启楷"; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "台湾"; name :op2 "民众"; name :op3 "党"; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person ... (103 more)
  you have, the gold does not: and :op1 进行-01; 进行-01 :ARG0 individual-person; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 主任; 主任; 进行-01 :ARG1 对比-01; 对比-01; 对比-01 :ARG1 捐-01; 捐-01 :ARG0 职员; 职员; 职员 :mod 全体; 全体; 职员 :mod 议会; 议会 ... (38 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼 ... (17 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; 本人 :ARG1 individual-person; and :op1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :quantity? 多少; 捐-01 :mod 都; 都; identity-91 :ARG1 捐-01; identity-91 ... (26 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (author :full-affirmative 损毁-01(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)) ... (77 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (发生-01(s1) :overlap 显示-01(s2)); (显示-01(s2) :after 发生-01(s1)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative 为-01(s2)); (author :full-affirmative 观测-01(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :after 显示-01(s2)); (造成-01(s4) :after 发布-01(s3)); (地震(s1) :same-event 地震(s4)); (停驶-00(s5) :after 造成-01(s4)); (author :full-affirmative 停驶-00(s5)); (封闭-01(s6) :after 停驶-00(s5)); (author :full-affirmative 达-01(s7)); (发生-01(s7) :overlap 贴出-01(s9)); (author :full-affirmative 外宿-00(s9)); (person(s9) :same-entity individual-person(s9)); (贴出-01(s9) :before 批评-01(s10)); (批评-01(s10) :after 贴出-01(s9)); (author :full-affirmative 移除-00(s10)); (individual-person(s9) :same-entity 视频(s10)); (宣布-01(s11) :after 批评-01(s10)); (进行-01(s12) :after 宣布-01(s11)); (author :partial-affirmative 批评-01(s12)); (individual-person(s9) :same-entity individual-person(s12)); (individual-person(s12) :same-entity individual-person(s12)); (称-02(s13) :after 进行-01(s12)) ... (1 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01; 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :aspect performance; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 地震; 地震 :aspect performance; 地震 :mod 逆冲; 地震 :place 近海; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 地震 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h7m58m09s; h7m58m09s
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (55 more)
  you have, the gold does not: 显示-01 :aspect performance; 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :aspect state; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66 ... (52 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; and :op2 date-entity; date-entity; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: and :op1 发布-01; 发布-01 :ARG0 country-region; country-region; country-region :name name; name :op1 "台"; country-region :mod 全; 全; 警报 :mod 国家; 国家; 警报 :mod 级; 级; 发布-01 :mod 共; 共; and :op2 identity-91 ... (16 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; and :op2 受伤-01; 受伤-01 :ARG1 人; and :op3 留置-01; and :op4 失联-01; 失联-01 ... (36 more)
  you have, the gold does not: s4andx; s4andx :temporal 截至; date-entity :time h11m45; h11m45; s4andx :op1 造成-01; 地震 :mod None; None; 地震 :mod None; None; 造成-01 :ARG1 s4andx; s4andx; s4andx :op1 罹难-01; 罹难-01 :ARG0 人; s4andx :op2 受伤-01 ... (58 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and; and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; and :op2 高铁; and :op3 系统; 系统 :mod 捷运 ... (44 more)
  you have, the gold does not: consecutive; consecutive :mod None; None; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :aspect performance; 停驶-00 :ARG1 None; None; None :op1 北回线; 北回线; 北回线 :mod None; None; None :op2 高铁; None :op3 系统 ... (29 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :mod 均; 均
  you have, the gold does not: 封闭-01 :mod None; None
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (13 more)
  you have, the gold does not: 地震 :quant 7; None :ARG1 地震; None; None :aspect performance; None :ARG1 规模; 规模; 规模 :quant 7.0; 规模 :mod None; None; None :ARG1 地震; None :aspect performance; None :ARG1 震级; 震级; 震级 :quant 7.0 ... (24 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :mod 立法; 立法; have-org-role-91 :aspect state; 状况 :mod 灾情; 灾情 ... (23 more)
  you have, the gold does not: s9and; s9and :op1 贴出-01; None :ARG1 individual-person; None; None :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; None :ARG3 委员; 委员 :mod None; None; name :op2 "县"; None :ARG1 individual-person; None :ARG3 县长; 状况 :mod None ... (30 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; and :op2 identity-91 ... (55 more)
  you have, the gold does not: 网友 :quant None; None; 批评-01 :ARG1 None; None; None :op1 收礼-00; 收礼-00; 收礼-00 :aspect state; 收礼-00 :ARG0 person; person :refer-person 3rd; person :refer-number singular; None :op2 None; None; None :aspect state; None :ARG1 person ... (44 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name; name :op1 "议会" ... (19 more)
  you have, the gold does not: 议员 :unit 位; 位; None :ARG2 议员; None; None :ARG1 None; None; None :op1 individual-person; individual-person; individual-person :name name; None :ARG1 individual-person; None; None :ARG2 political-party; None :ARG3 总召; None :op2 等 ... (25 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "台湾"; name :op2 "民众"; name :op3 "党"; name :op4 "立法" ... (101 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :aspect performance; 对比-01 :ARG0 individual-person; None :ARG1 individual-person; None; None :ARG2 government-organization; government-organization :mod None; None; None :ARG3 主任; 主任; None :ARG1 individual-person; None :ARG3 主席; 主席 ... (74 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 多少 ... (20 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod None; None; and :op1 None; None; None :aspect state; None :ARG1 捐-01; 捐-01 :aspect performance; 捐-01 :ARG0 人; 人; 人 :mod None; None ... (34 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)) ... (70 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 地震(s1)); (author :full-affirmative 地震(s1)); (地震(s1) :overlap 显示-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap s2identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative s2identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event thing(s2)); (county(s1) :same-entity county(s2)); (地震(s1) :overlap 发布-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (地震(s1) :same-event 地震(s3)); (地震(s1) :overlap 造成-01(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)) ... (72 more)

## Practice document 6 (zh-t0014)

The document, one sentence per line: the sentence number, a tab, its words.

1	天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。
2	不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手势 。
3	教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。
4	梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的 一部分 ， 也 不 应 与 民事 结合 或 婚礼 联系 起来 。
5	教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在 各种 情况 下 可能 通过 简单 的 祝福 寻求 上帝 帮助 的 人 。 ”
6	梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出 决定 。
7	梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。
8	教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 仍然 坚定 。
9	根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。
10	梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。
11	在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然 天主教堂 没有 改变 其 基本 立场 ， 但 这 表明 天主教堂 在 这个 问题 上 的 立场 有 了 一定 的 缓和 。
12	方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。
13	例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1r / have-reason-91
    :ARG1 (s1a / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1o / religious-organization :name (s1on / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1b / 祝福-01
            :ARG0 (s1q / 神父)
            :ARG1 (s1pa / 伴侣 :mod (s1t / 同性))
            :mod (s1k / 可以)
            :aspect performance)
        :aspect performance)
    :ARG2 (s1c / 认为-01
        :ARG0 s1p
        :ARG1 (s1x / 受到-02
            :ARG0 (s1pe / person :refer-person 3rd :refer-number plural)
            :ARG1 (s1kz / 考究-01 :ARG1 (s1dd / 道德))
            :temporal (s1g / 获得-01
                :ARG0 s1pe
                :ARG1 (s1en / and
                    :op1 (s1en1 / 恩典 :mod (s1sh / 上帝))
                    :op2 (s1ci / 慈爱))
                :aspect performance)
            :polarity -
            :mod (s1ying / 应)
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG1 (s2r / 重申-01
        :ARG0 (s2p / individual-person :name (s2n / name :op1 "方济各"))
        :ARG1 (s2i / identity-91
            :ARG1 (s2mr / 婚姻)
            :ARG2 (s2z / 之间
                :op1 (and
                    :op1 (s2n1 / 男 :quant (一))
                    :op2 (s2n2 / 女 :quant (一))))
            :mod (s2o / 只能))
        :aspect performance)
    :ARG2 (s2a / and
        :op1 (s2j / 进行-01
            :ARG1 (s2bl / 仪式 :mod (s2zh / 祝福-01 :aspect performance))
            :temporal (s2jh / 结合-01
                :ARG1 (s2mx / 民事)
                :aspect performance)
            :polarity -
            :mod (s2y / 应)
            :aspect performance)
        :op2 (s2c / 出现-01
            :ARG1 (s2and / and
                :op1 (s2fs / 服饰 :possessor (s2wd / 婚礼))
                :op2 (s2sy / 手势 :possessor s2wd))
            :mod (s2bu / 亦)
            :mod (s2bk / 不可)
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 宣布-01
        :ARG0 (s3p / individual-person :name (s3n / name :op1 "方济各"))
        :ARG1 (s3al / 允许-01
            :ARG1 (s3ps / 神父)
            :ARG2 (s3bl / 祝福-01
                :ARG0 s3ps
                :ARG1 (s3pa / 伴侣 :mod (s3t / 同性))
                :place (s3x / 下 :op1 (s3y / 情况 :mod (s3q / 某些)))
                :aspect performance)
            :mod (s3w / 将)
            :aspect performance)
        :aspect performance)
    :op2 (s3ha / 具有-01
        :ARG0 (s3th / 这)
        :ARG1 (s3ym / 意义 :mod (s3zh / 重要))
        :affectee (s3sc / 社区
            :mod (s3tq / 同性恋)
            :possessor (s3ch / religious-organization
                :name (s3nn / name :op1 "天主教会")
                :place (s3rm / city :name (s3rmn / name :op1 "罗马"))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / 表示-01
    :ARG0 (s4v / country :name (s4vn / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4al / 允许-01
            :ARG1 (s4ps / 神父)
            :ARG2 (s4bl / 祝福-01
                :ARG0 s4ps
                :ARG1 (s4an / and
                    :op1 (s4pa / 伴侣 :mod (s4t / 同性))
                    :op2 (s4pb / 伴侣 :mod (s4np / 传统 :polarity -)))
                :place (s4x / 下 :op1 (s4y / 情况 :mod (s4q / 某些)))
                :quote s4r
                :aspect performance)
            :mod (s4k / 可以)
            :quote s4r
            :aspect performance)
        :ARG2 (and
            :op1 (s4c / 成为-01
                :ARG0 (s4tt / thing :refer-number singular :refer-person 3rd)
                :ARG1 (s4bf / 一部分
                    :part-of (s4lj / 仪式
                        :mod (s4zs / 正式)
                        :possessor (s4jt / 教堂)))
                :polarity -
                :mod (s4yy / 应)
                :quote s4r
                :aspect state)
            :op2 (s4e / 联系-01
                :ARG0 s4tt
                :ARG1 (s4or / or
                    :op1 (s4jh / 结合-01 :ARG1 (s4mn / 民事) :quote s4r :aspect performance)
                    :op2 (s4wl / 婚礼))
                :polarity -
                :mod (s4ye / 也)
                :mod (s4yy2 / 应)
                :quote s4r
                :aspect performance)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / and
    :op1 (s5a / 批准-01
        :ARG0 (s5p / individual-person :name (s5n / name :op1 "方济各"))
        :ARG1 (s5f / 文件 :quant (一) :unit (份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5vg / country :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5sx / 宣布-01
        :ARG0 s5p
        :ARG1 (and
            :op1 (s5ch / 变化 :mod (s5zh / 这) :quant (一))
            :op2 (s5ja / 阻止-01
                :ARG0 (s5rp / 人们)
                :ARG1 (s5jc / 接触-01
                    :ARG0 (s5jh / 教会)
                    :ARG1 (s5zp / 人
                        :ARG0-of (s5xq / 寻求-01
                            :ARG1 (s5ud / 帮助 :ARG0 (s5sd / 上帝))
                            :instrument (s5ps / 祝福-01 :mod (s5jj / 简单) :aspect performance)
                            :aspect performance))
                    :aspect performance)
                :polarity -
                :mod (s5ys / 应该)
                :quote s5sx
                :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6t / 表示-01
        :ARG0 (s6v / country :name (s6vn / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6z / thing :refer-number singular :refer-person 3rd)
            :ARG1 (s6b2 / 标志
                :topic (and
                    :op1 (s6e / 欢迎-01
                        :ARG0 (s6g / 上帝)
                        :ARG1 (s6s / 人 :mod (s6ss / 所有))
                        :quote s6t
                        :aspect performance)
                    :op2 (s6h / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 (s6u / 人 :mod (s6us / 所有))
                        :quote s6t
                        :aspect performance)))
            :quote s6t
            :aspect state)
        :aspect performance)
    :ARG2 (s6p / 指出-01
        :ARG0 (s6f / 文件 :mod (s6wg / 该))
        :ARG1 (s6m / 必须-01
            :ARG0 (s6pr / 神父)
            :ARG1 (s6dc / 做出-01
                :ARG0 s6pr
                :ARG1 (s6d / 决定-01 :ARG0 s6pr :aspect performance)
                :place (s6sj / 上 :op1 (s6jc / 基础 :mod (s6zh / 逐案)))
                :aspect performance)
            :aspect state)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / 表示-01
    :ARG0 (s7v / country :name (s7vn / name :op1 "梵蒂冈"))
    :ARG1 (s7v2 / 视-02
        :ARG0 s7v
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7z / 之间
            :op1 (and
                :op1 (s7n1 / 男 :quant (一))
                :op2 (s7n2 / 女 :quant (一))))
        :mod (s7rl / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 (s8bz / 部长))
        :ARG1-of (s8h2 / have-org-role-91
            :ARG2 s8o
            :ARG3 (s8zj / 主教 :mod (s8zg / 总))))
    :ARG1 (s8sg / 坚定-01
        :ARG0 (s8sx / 声明 :mod (s8xn / 新))
        :ARG1 (s8ac / 教义
            :mod (s8cz / 传统)
            :topic (s8mm / 婚姻)
            :possessor (s8jh / 教会))
        :mod (s8rl / 仍然)
        :quote s8r
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9g / 根据-02
    :ARG1 (s9s / 声明 :mod (s9t / 这) :unit (s9u / 份))
    :ARG2 (s9q / 要求-02
        :ARG1 (s9p / 人 :mod (s9nx / 那些) :ARG0-of (s9j / 接受-01 :ARG1 (s9b / 祝福-01 :aspect performance) :aspect performance))
        :ARG2 (s9d / 达到-01
            :ARG0 s9p
            :ARG1 (and
                :op1 (s9ps / 完美 :topic (s9dm / 道德))
                :op2 (s9fx / 分析-01 :ARG1 (s9dm2 / 道德) :mod (s9cd / 彻底) :aspect performance))
            :temporal (s9sx / 事先)
            :aspect performance)
        :polarity -
        :mod (s9yg / 应该)
        :aspect state)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10v / 表示-01
        :ARG0 (s10vg / country :name (s10vn / name :op1 "梵蒂冈"))
        :ARG1 (s10b / 祝福-01
            :ARG0 (s10p / 神父)
            :ARG1 (s10m / 婚姻 :mod (s10tq / 同性))
            :mod (s10n / 能)
            :polarity -
            :quote s10v
            :aspect performance)
        :temporal (s10y / date-entity :year 2021)
        :aspect performance)
    :ARG2 (s10c / 祝福-01
        :ARG0 (s10g / 上帝)
        :ARG1 (s10sn / 罪恶)
        :mod (s10n2 / 能)
        :polarity -
        :quote s10v
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11id / identity-91
        :ARG1 (s11bz / 祝福-01
            :place (s11ch / 教堂 :mod (s11ct / 天主教))
            :aspect habitual)
        :ARG2 (s11rt / 仪式
            :mod (s11lb / 礼拜
                :mod (s11hz / or :op1 (s11qd / 祈祷-01 :aspect performance) :op2 (s11qq / 祈求-01 :aspect performance)))))
    :op2 (s11ex / 执行-01
        :ARG0 (s11sp / 神父)
        :ARG1 s11bz
        :mod (s11tc / 通常)
        :aspect habitual)
    :op3 (s11qr / 请求-01
        :ARG0 s11sp
        :ARG1 (s11sg / 上帝)
        :ARG2 (s11bs / 表示-01
            :ARG0 s11sg
            :ARG1 (s11ry / 仁慈)
            :ARG2 (or
                :op1 (s11rr / 人 :ARG1-of (s11bl / 祝福-01 :aspect performance))
                :op2 (s11pl / 人民))
            :aspect performance)
        :aspect performance)
    :op4 (s11b / but-91
        :ARG1 (s11c / 改变-01
            :ARG0 s11ch
            :ARG1 (s11jb / 立场 :mod (s11jk / 基本))
            :polarity -
            :aspect performance)
        :ARG2 (s11m / 表明-01
            :ARG0 (s11z / thing :refer-number singular :refer-person 3rd)
            :ARG1 (s11ms / 缓和-01
                :ARG1 (s11ls / 立场
                    :possessor s11ch
                    :place (s11wt / 上 :op1 (s11wq / 问题 :mod (s11zh / 这个)))
                    :mod (s11yd / 一定))
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 当选-01
        :ARG0 (s12p / individual-person :name (s12n / name :op1 "方济各"))
        :ARG1 (s12jz / 教宗)
        :temporal (s12y / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12p
        :mod (s12yi / 一直)
        :ARG1 (s12x / 吸引-02
            :ARG0 s12p
            :ARG1 (s12qz / 群体 :mod (s12sh / 少数) :mod (s12xg / 性))
            :ARG2 (s12jj / 进入-01
                :ARG1 s12qz
                :goal (s12jh / 教会))
            :manner (s12gc / 改变-01
                :ARG0 s12p
                :ARG1 (s12dd / 教义 :mod (s12dq / 道德) :quant (某些))
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13i / implicit-argument
    :example (s13b / but-91
        :ARG1 (s13j / 教导-01
            :ARG0 (s13c / 教会)
            :ARG1 (s13z / 者 :mod (s13tq / 同性恋))
            :ARG2 (s13id / identity-91
                :ARG1 (s13x / 吸引-01 :mod (s13tq2 / 同性) :aspect state)
                :ARG2 (s13y / 罪)
                :polarity -)
            :aspect habitual)
        :ARG2 (s13q / identity-91
            :ARG1 (s13p / 性行为 :mod (s13tq3 / 同性))
            :ARG2 (s13w / 罪)
            :mod (s13que / 却))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1a :overlap s1c)
               (s1a :overlap s1b)
               (s1c :overlap s1x)
               (s1x :overlap s1g)
               (s1a :after s2r)
               (s2r :after s3s)
               (s3s :after s4r)
               (s4r :after s5a)
               (document-creation-time :before s5d)
               (s5d :contained s5a)
               (s5a :after s6t)
               (s6t :after s7r)
               (s7r :after s8r)
               (s8r :after s9q)
               (s9q :after s10v)
               (document-creation-time :before s10y)
               (s10y :overlap s10v)
               (s10v :after s11m)
               (s11m :after s12d)
               (document-creation-time :before s12y)
               (s12y :overlap s12d)
               (s12d :after s13j)
               (present-reference :overlap s13j))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1c)
            (author :neutral-affirmative s1b)
            (author :full-negative s1x)
            (author :full-affirmative s2r)
            (author :full-negative s2j)
            (author :full-affirmative s2c)
            (author :full-affirmative s3s)
            (author :full-affirmative s3al)
            (author :neutral-affirmative s3bl)
            (author :full-affirmative s3ha)
            (author :full-affirmative s4r)
            (author :neutral-affirmative s4al)
            (author :full-affirmative s4bl)
            (author :full-negative s4c)
            (author :full-negative s4e)
            (author :full-affirmative s5a)
            (author :full-affirmative s5sx)
            (author :full-affirmative s6t)
            (author :full-affirmative s6c)
            (author :partial-affirmative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s7r)
            (author :full-affirmative s7v2)
            (author :full-affirmative s8r)
            (author :full-affirmative s8sg)
            (author :full-negative s9q)
            (author :full-affirmative s9d)
            (author :full-affirmative s9b)
            (author :full-affirmative s10v)
            (author :full-negative s10b)
            (author :full-negative s10c)
            (author :full-affirmative s11m)
            (author :full-negative s11c)
            (author :full-affirmative s12d)
            (author :full-affirmative s12t)
            (author :full-affirmative s12x)
            (author :full-affirmative s13j))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s1q :same-entity s3ps)
            (s3ps :same-entity s4ps)
            (s4ps :same-entity s10p)
            (s4v :same-entity s5vg)
            (s5vg :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s8sx)
            (s3pa :same-entity s4pa)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1x / 批准-01
        :ARG0 (s1f / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1r / have-org-role-91
                :ARG2 (s1o / religious-organization :name (s1on / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1p / 祝福-01
            :ARG0 (s1sh / 神父)
            :ARG1 (s1b / 伴侣
                :mod (s1m / 同性)
                :ARG0-of (s1jh / 结合-01 :aspect performance))
            :mod (s1mo / 可以)
            :aspect performance)
        :aspect performance)
    :op2 (s1y / 受到-01
        :ARG0 s1b
        :ARG1 (s1d / 考究-01 :mod (s1dd / 道德) :aspect performance)
        :polarity -
        :mod (s1yi / 应)
        :temporal (s1t / 认为-01
            :ARG0 s1b
            :ARG1 (s1g / 获得-01
                :ARG0 s1b
                :ARG1 (s1en / and
                    :op1 (s1e / 恩典 :possessor (s1gd / 上帝))
                    :op2 (s1l / 慈爱 :possessor s1gd))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / but-91
    :ARG1 (s2r / 重申-01
        :ARG0 (s2f / individual-person :name (s2n / name :op1 "方济各"))
        :ARG1 (s2and / and
            :op1 (s2m / identity-91
                :ARG1 (s2h / 婚姻)
                :ARG2 (s2z / 之间
                    :op1 (s2band / and
                        :op1 (s2nan / 男 :quant (一))
                        :op2 (s2nv / 女 :quant (一))))
                :mod (s2o / 只能))
            :op2 (s2jx / 进行-01
                :polarity -
                :mod (s2yy / 应)
                :ARG1 (s2bl / 仪式 :topic (s2zf / 祝福-01 :aspect performance))
                :temporal (s2jh / 结合-01 :ARG1 (s2mj / 民事) :aspect performance)
                :aspect performance)
            :op3 (s2cx / 出现-01
                :polarity -
                :mod (s2ya / 亦)
                :mod (s2yb / 可)
                :ARG1 (s2fs / and
                    :op1 (s2fu / 服饰 :possessor (s2hl / 婚礼))
                    :op2 (s2sh / 手势 :possessor s2hl))
                :aspect performance))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3f / individual-person :name (s3n / name :op1 "方济各"))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3sh / 神父)
            :ARG2 (s3z / 祝福-01
                :ARG0 s3sh
                :ARG1 (s3bl / 伴侣 :mod (同性))
                :place (s3xa / 下 :op1 (s3qk / 情况 :mod (某些)))
                :mod (s3j / 将)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s3v / 具有-01
        :ARG0 (s3th / thing :refer-number singular :refer-person 3rd)
        :ARG1 (s3yi / 意义 :mod (重要))
        :affectee (s3sq / 社区
            :mod (同性恋)
            :part-of (s3cc / religious-organization :name (s3cn / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4g / country :name (s4gn / name :op1 "梵蒂冈"))
    :ARG1 (s4bu / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4sh / 神父)
            :ARG2 (s4z / 祝福-01
                :ARG0 s4sh
                :ARG1 (s4and / and
                    :op1 (s4bl / 伴侣 :mod (同性))
                    :op2 (s4bl2 / 伴侣 :mod (s4ft / 传统 :polarity -)))
                :place (s4xq / 下 :op1 (s4qk / 情况 :mod (某些)))
                :mod (可以)
                :aspect performance)
            :aspect performance)
        :ARG2 (s4and2 / and
            :op1 (s4c / 成为-01
                :polarity -
                :mod (应)
                :ARG0 (s4zh / thing :refer-number singular :refer-person 3rd)
                :ARG1 (s4bf / 部分 :part-of (s4yi / 仪式 :mod (正式) :possessor (s4jt / 教堂)))
                :aspect state)
            :op2 (s4l / 联系-01
                :polarity -
                :mod (应)
                :mod (也)
                :ARG1 (s4or / or
                    :op1 (s4jh / 结合-01 :ARG1 (s4mx / 民事) :aspect performance)
                    :op2 (s4hl / 婚礼))
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 批准-01
        :ARG0 (s5f / individual-person :name (s5n / name :op1 "方济各"))
        :ARG1 (s5wj / 文件
            :quant 1
            :unit (份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5gw / country :name (s5gwn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5y / 宣布-01
        :ARG0 s5f
        :ARG1 (s5ch / and
            :op1 (s5bh / 变化 :mod (这) :quant 1)
            :op2 (s5q / 阻止-01
                :polarity -
                :mod (应该)
                :ARG0 (s5pe / 人们)
                :ARG1 (s5jq / 接触-01
                    :ARG0 (s5jh / 教会)
                    :quote s5y
                    :aspect performance)
                :quote s5y
                :aspect performance)
            :op3 (s5h / 寻求-01
                :ARG0 (s5rn / 人)
                :ARG1 (s5bz / 帮助-01
                    :ARG0 (s5sd / 上帝)
                    :quote s5y
                    :aspect performance)
                :quote s5y
                :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 表示-01
    :ARG0 (s6g / country :name (s6gn / name :op1 "梵蒂冈"))
    :ARG1 (s6bu / but-91
        :ARG1 (s6c / 成为-01
            :mod (应该)
            :ARG0 (s6th / thing :refer-number singular :refer-person 3rd)
            :ARG1 (s6bz / 标志
                :topic (s6and / and
                    :op1 (s6hu / 欢迎-01 :ARG0 (s6sd / 上帝) :ARG1 (s6pl / 人 :mod (所有)) :aspect performance)
                    :op2 (s6jn / 接纳-01 :ARG0 (s6tj / 天主) :ARG1 (s6pp / 人 :mod (所有)) :aspect performance)))
            :aspect state)
        :ARG2 (s6z / 指出-01
            :ARG0 (s6wj / 文件 :mod (该))
            :ARG1 (s6bi / 必须-01
                :ARG1 (s6zo / 做出-01
                    :ARG0 (s6sh / 神父)
                    :ARG1 (s6jd / 决定-01 :ARG0 s6sh :aspect performance)
                    :place (s6sy / 上 :op1 (s6ji / 基础 :mod (s6zj / 逐案)))
                    :aspect performance)
                :aspect state)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7g / country :name (s7gn / name :op1 "梵蒂冈"))
    :ARG1 (s7v / 视-02
        :ARG0 s7g
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7z / 之间 :op1 (s7and / and :op1 (s7nan / 男 :quant (一)) :op2 (s7nv / 女 :quant (一))))
        :mod (仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8f / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8r / have-org-role-91
            :ARG2 (s8o / government-organization :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 (s8m / 部长))
        :ARG1-of (s8r2 / have-org-role-91
            :ARG2 (s8c / religious-organization :name (s8cn / name :op1 "天主教"))
            :ARG3 (s8j / 主教 :mod (总))))
    :ARG1 (s8xn / 坚定-01
        :ARG1 (s8sm / 声明 :mod (新))
        :topic (s8ff / 方面 :op1 (s8jy / 教义 :mod (传统) :topic (s8hn / 婚姻) :possessor (s8jh / 教会)))
        :mod (仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9q / 要求-02
    :polarity -
    :mod (应该)
    :ARG1 (s9p / 人
        :mod (那些)
        :ARG0-of (s9j / 接受-01
            :ARG1 (s9bl / 祝福-01 :aspect performance)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (s9and / and
            :op1 (s9w / 完美 :topic (s9dd / 道德))
            :op2 (s9fx / 分析-01 :mod (彻底) :mod (道德) :aspect performance))
        :temporal (s9sx / 事先)
        :aspect state)
    :source (s9s / 声明 :mod (这份))
    :aspect state)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10g / country :name (s10gn / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10r / have-reason-91
        :ARG1 (s10a / 祝福-01
            :polarity -
            :mod (能)
            :ARG0 (s10sh / 神父)
            :ARG1 (s10m / 婚姻 :mod (同性))
            :aspect state)
        :ARG2 (s10b / 祝福-01
            :polarity -
            :mod (能)
            :ARG0 (s10sd / 上帝)
            :ARG1 (s10sin / 罪恶)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11bl / 祝福-01 :aspect state)
        :ARG2 (s11ys / 仪式
            :quant 1
            :unit (种)
            :mod (礼拜)
            :topic (s11or / or
                :op1 (s11qd / 祈祷-01 :aspect performance)
                :op2 (s11qq / 祈求-01 :aspect performance)))
        :place (s11jt / 天主教堂))
    :op2 (s11zx / 执行-01
        :ARG0 (s11sh / 神父)
        :ARG1 s11bl
        :mod (通常)
        :aspect habitual)
    :op3 (s11q / 请求-01
        :ARG0 s11sh
        :ARG1 (s11sd / 上帝)
        :ARG2 (s11bx / 表示-01
            :ARG0 s11sd
            :ARG1 (s11ren / 仁慈)
            :aspect performance)
        :aspect performance)
    :op4 (s11b / but-91
        :ARG1 (s11c / 改变-01
            :polarity -
            :ARG0 s11jt
            :ARG1 (s11lz / 立场 :mod (基本) :possessor s11jt)
            :aspect performance)
        :ARG2 (s11m / 表明-01
            :ARG0 (s11dt / thing :refer-number singular :refer-person 3rd)
            :ARG1 (s11ff / 缓和-01
                :ARG1 (s11lx / 立场 :possessor s11jt :place (s11up / 上 :op1 (s11wt / 问题 :mod (这个))))
                :mod (一定)
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 当选-01
        :ARG0 (s12f / individual-person :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12f
        :ARG1 (s12in / 吸引-02
            :ARG0 (s12gb / 改变-01
                :ARG0 s12f
                :ARG1 (s12ds / 教义 :quant (某些) :mod (道德))
                :aspect performance)
            :ARG1 (s12qz / 群体 :mod (少数) :mod (性))
            :ARG2 (s12jn / 进入-01
                :ARG0 s12qz
                :ARG1 (s12jh / 教会)
                :aspect performance)
            :aspect performance)
        :mod (一直)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13i / implicit-argument
    :example (s13j / 教导-01
        :ARG0 (s13ch / 教会)
        :ARG1 (s13zh / 者 :mod (同性恋))
        :ARG2 (s13bu / but-91
            :ARG1 (s13id / identity-91
                :ARG1 (s13xi / 吸引 :mod (同性))
                :ARG2 (s13sin / 罪)
                :polarity -)
            :ARG2 (s13cu / identity-91
                :ARG1 (s13xb / 性行为 :mod (同性))
                :ARG2 (s13sn / 罪)
                :mod (却)))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (document-creation-time :before s2r)
               (document-creation-time :before s3x)
               (document-creation-time :before s4x)
               (document-creation-time :before s5d)
               (s5d :contained s5x)
               (document-creation-time :before s6x)
               (document-creation-time :overlap s7v)
               (document-creation-time :before s8x)
               (document-creation-time :before s9q)
               (document-creation-time :before s10d)
               (s10d :overlap s10x)
               (present-reference :overlap s11m)
               (document-creation-time :before s12d)
               (s12d :overlap s12x)
               (present-reference :overlap s13j)
               (s1x :overlap s1p)
               (s1x :overlap s1y)
               (s1x :overlap s1t)
               (s1x :overlap s1g)
               (s1x :overlap s1d)
               (s2r :overlap s2jx)
               (s2r :overlap s2cx)
               (s3x :overlap s3y)
               (s3x :overlap s3z)
               (s3x :overlap s3v)
               (s4x :overlap s4y)
               (s4x :overlap s4z)
               (s4x :overlap s4c)
               (s5x :overlap s5y)
               (s5x :overlap s5w)
               (s6x :overlap s6c)
               (s6x :overlap s6z)
               (s8x :overlap s8xn)
               (s9q :overlap s9d)
               (s12x :overlap s12t))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :neutral-affirmative s1p)
            (author :full-affirmative s1jh)
            (author :full-affirmative s1t)
            (author :full-affirmative s1g)
            (author :full-affirmative s1d)
            (author :full-affirmative s1y)
            (author :full-negative s1y)
            (author :full-affirmative s2r)
            (author :full-affirmative s2jh)
            (author :full-affirmative s2zf)
            (author :full-affirmative s2jx)
            (author :full-negative s2jx)
            (author :full-affirmative s2cx)
            (author :full-negative s2cx)
            (author :full-affirmative s3x)
            (author :full-affirmative s3y)
            (author :full-affirmative s3z)
            (author :full-affirmative s3v)
            (author :full-affirmative s4x)
            (author :full-affirmative s4y)
            (author :neutral-affirmative s4z)
            (author :full-affirmative s4jh)
            (author :full-affirmative s4c)
            (author :full-negative s4c)
            (author :full-affirmative s4l)
            (author :full-negative s4l)
            (author :full-affirmative s5x)
            (author :full-affirmative s5w)
            (author :full-affirmative s5y)
            (author :full-affirmative s5q)
            (author :full-negative s5q)
            (author :full-affirmative s5jq)
            (author :full-affirmative s5h)
            (author :full-affirmative s5bz)
            (author :full-affirmative s6x)
            (author :full-affirmative s6c)
            (author :full-affirmative s6hu)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6z)
            (author :full-affirmative s6bi)
            (author :partial-affirmative s6zo)
            (author :partial-affirmative s6jd)
            (author :full-affirmative s7x)
            (author :full-affirmative s7v)
            (author :full-affirmative s8x)
            (author :full-affirmative s8xn)
            (author :full-affirmative s9q)
            (author :full-negative s9q)
            (author :full-affirmative s9d)
            (author :full-affirmative s9j)
            (author :full-affirmative s9fx)
            (author :full-affirmative s9bl)
            (author :full-affirmative s10x)
            (author :neutral-negative s10a)
            (author :neutral-negative s10b)
            (author :full-affirmative s11bl)
            (author :full-affirmative s11zx)
            (author :full-affirmative s11q)
            (author :full-affirmative s11bx)
            (author :full-affirmative s11c)
            (author :full-negative s11c)
            (author :full-affirmative s11m)
            (author :full-affirmative s11ff)
            (author :full-affirmative s12x)
            (author :full-affirmative s12t)
            (author :full-affirmative s12in)
            (author :full-affirmative s12gb)
            (author :full-affirmative s12jn)
            (author :full-affirmative s13j))
    :coref ((s1f :same-entity s3f)
            (s3f :same-entity s5f)
            (s5f :same-entity s12f)
            (s1b :same-entity s3bl)
            (s3bl :same-entity s4bl)
            (s1sh :same-entity s3sh)
            (s3sh :same-entity s4sh)
            (s4sh :same-entity s6sh)
            (s6sh :same-entity s10sh)
            (s10sh :same-entity s11sh)
            (s4g :same-entity s5gw)
            (s5gw :same-entity s6g)
            (s6g :same-entity s7g)
            (s7g :same-entity s10g)
            (s1gd :same-entity s6sd)
            (s6sd :same-entity s10sd)
            (s10sd :same-entity s11sd)
            (s3cc :same-entity s12jh)
            (s12jh :same-entity s13ch)
            (s5wj :same-entity s6wj)
            (s2h :same-entity s7m)
            (s8sm :same-entity s9s)
            (s1p :same-event s3z)
            (s3z :same-event s4z))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a3 / and
    :op1 (s1x / 批准-01
        :ARG0 (s1p2 / person
            :name (s1n / name
                :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name
                        :op1 (s1x17 / 天主教)))
                :ARG3 (s1x18 / 教宗)))
        :ARG1 (s1x2 / 祝福-01
            :ARG0 (s1x6 / 神父)
            :ARG1 (s1x3 / 结合-01
                :ARG1 (s1x4 / 伴侣
                    :mod (s1x5 / 同性)))
            :aspect performance)
        :aspect performance)
    :op2 (s1x7 / 认为-01
        :ARG0 s1p2
        :ARG1 (s1x9 / 受到-01
            :ARG1 (s1x10 / 考究
                :topic (s1x11 / 道德))
            :polarity -
            :aspect state
            :temporal (s1x8 / 获得-01
                :ARG1 (s1a / and
                    :op1 (s1x13 / 恩典
                        :possessor-of (s1x14 / 上帝))
                    :op2 (s1x12 / 慈爱
                        :possessor-of (s1s / s1x16)))
                :aspect performance))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2x / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name
                :op1 "方济各"))
        :ARG1 (s2c / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2x2 / 之间
                    :op1 (s2a / and
                        :op1 (s2x16 / 男
                            :quant (s2x17 / 一))
                        :op2 (s2x7 / 女
                            :quant (s2x15 / 一))))
                :ARG2 (s2x19 / 婚姻)
                :mod (s2x14 / 只能)
                :aspect state)
            :ARG2 (s2a4 / and
                :op1 (s2x3 / 进行-01
                    :ARG0 (s2x8 / 仪式
                        :mod (s2x9 / 祝福))
                    :temporal (s2x4 / 同时)
                    :ARG0 (s2x5 / 结合
                        :mod (s2x6 / 民事))
                    :polarity -
                    :aspect state)
                :op2 (s2x10 / 出现-01
                    :ARG0 s2x8
                    :ARG1 (s2a2 / and
                        :op1 (s2x12 / 服饰
                            :mod (s2x13 / 婚礼))
                        :op2 (s2x11 / 手势
                            :mod s2x13))
                    :aspect state
                    :polarity -)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name
            :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3x2 / 教宗)))
    :ARG1 (s3x3 / 允许-01
        :ARG1 (s3x4 / 祝福-01
            :ARG0 (s3x5 / 神父)
            :ARG1 (s3x6 / 伴侣
                :mod (s3x7 / 同性))
            :condition (s3x8 / 情况
                :mod (s3x9 / 某些))
            :aspect performance)
        :ARG0-of (s3x10 / 具有-01
            :ARG1 (s3x15 / 意义
                :mod (s3x16 / 重要))
            :aspect state
            :affectee (s3x11 / 社区
                :part (s3x12 / 天主教会
                    :place (s3x13 / 罗马))
                :mod (s3x14 / 同性恋)))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4c2 / country
        :name (s4n / name
            :op1 (s4x2 / 梵蒂冈)))
    :ARG1 (s4a / and
        :op1 (s4x3 / 允许-01
            :ARG1 (s4x4 / 祝福-01
                :ARG0 (s4x5 / 神父)
                :ARG1 (s4a2 / and
                    :op1 (s4x6 / 伴侣
                        :mod (s4x7 / 同性))
                    :op2 (s4x8 / 伴侣
                        :mod (s4x9 / 非
                            :mod (s4x10 / 传统))))
                :condition (s4x11 / 情况
                    :mod (s4x12 / 某些))
                :aspect habitual)
            :aspect habitual)
        :op2 (s4b / but-91
            :ARG1 (s4x13 / 成为-01
                :ARG1 (s4x14 / 部分
                    :quant 1
                    :mod (s4x15 / 教堂
                        :mod (s4x16 / 正式)
                        :ARG1-of (s4x17 / 仪式-01)))
                :aspect habitual)
            :ARG2 (s4c / contact-01
                :ARG1 (s4a3 / or
                    :op1 (s4x18 / 结合-01
                        :ARG1 (s4x19 / 民事)
                        :aspect habitual)
                    :op2 (s4x20 / 婚礼))
                :aspect habitual))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 批准-02
        :ARG0 (s5p / person
            :name (s5n2 / name
                :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5x25 / 教宗)))
        :ARG1 (s5x22 / 文件
            :ARG1-of (s5x23 / 发布-01
                :ARG0 (s5c / country
                    :name (s5n / name
                        :op1 "梵蒂冈")))
            :unit (s5x24 / 份)
            :quant 1)
        :aspect performance
        :temporal (s5d / date-entity
            :day 18
            :month 12))
    :op2 (s5x2 / 宣布-01
        :ARG0 s5p
        :ARG1 (s5a2 / and
            :op1 (s5x20 / 变化
                :mod (s5x21 / 这)
                :quant 1))
        :aspect performance)
    :op3 (s5i2 / implicit-predicate
        :ARG0 s5p
        :ARG1 (s5o / or
            :op1 (s5x4 / 阻止-02
                :ARG0 (s5x16 / 人们)
                :ARG1 (s5x15 / 教会)
                :ARG2 (s5x5 / 接触-01
                    :ARG0 (s5s3 / s5x15)
                    :ARG0 (s5x6 / 人
                        :ARG0-of (s5x7 / 寻求-01
                            :ARG1 (s5x13 / 帮助-01
                                :ARG0 (s5x14 / 上帝))
                            :mod (s5x8 / 在-下
                                :op1 (s5x18 / 情况
                                    :mod (s5x17 / 各种)))
                            :manner (s5x9 / 通过-04
                                :ARG1 (s5x11 / 祝福
                                    :mod (s5x12 / 简单-的))
                                :mod (s5x10 / 可能)))))
                :aspect state
                :polarity -
                :quote s5i2)
            :op2 (s5x3 / 禁止-01
                :ARG0 (s5s2 / s5x27)
                :ARG1 (s5s / s5x29)
                :aspect state
                :polarity -
                :quote s5i2))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6x / 表示-01
        :ARG0 (s6c / country
            :name (s6n / name
                :op1 (s6x2 / 梵蒂冈)))
        :ARG1 (s6x3 / 成为-01
            :ARG0 (s6x19 / 这)
            :ARG1 (s6x4 / 标志
                :mod (s6a / and
                    :op1 (s6x5 / 欢迎-01
                        :ARG0 (s6x6 / 上帝)
                        :ARG1 (s6x7 / 人
                            :quant (s6x8 / 所有)))
                    :op2 (s6x9 / 接纳-01
                        :ARG0 (s6x10 / 天主)
                        :ARG1 s6x7)))
            :aspect state)
        :aspect state)
    :ARG2 (s6x11 / 指出-01
        :ARG0 (s6x12 / 文件
            :mod (s6x13 / 该))
        :ARG1 (s6x14 / 决定-01
            :ARG0 (s6x15 / 神父)
            :place (s6x17 / 基础
                :mod (s6x18 / 逐案))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7c / country
        :name (s7n / name
            :op1 (s7x2 / 梵蒂冈)))
    :ARG1 (s7x3 / 视-01
        :ARG0 s7c
        :ARG1 (s7x4 / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7x5 / 之间
                :op1 (s7a / and
                    :op1 (s7x6 / 男
                        :quant (s7x9 / 一))
                    :op2 (s7x7 / 女
                        :quant (s7x10 / 一)))))
        :mod (s7x8 / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name
                    :op1 (s8x2 / 教义-部)))
            :ARG3 (s8a2 / and
                :op1 (s8x3 / 部长)
                :op2 (s8x4 / 总-主教)))
        :ARG1-of (s8i2 / identity-91
            :ARG2 (s8p2 / person
                :name (s8n3 / name
                    :op1 (s8v / víctor)
                    :op2 (s8m / manuel)
                    :op3 (s8f / fernández)))))
    :ARG1 (s8a / 坚定-01
        :ARG1 (s8d / 声明
            :mod (s8d2 / 新))
        :topic (s8y / 教义
            :mod (s8y2 / 传统)
            :topic (s8x5 / 婚姻)
            :possessor-of (s8x6 / 教会))
        :aspect state
        :mod (s8x7 / 仍然)))

# ::snt 9
# sentence level graph:
(s9x / 要求-02
    :ARG1 (s9x4 / 人
        :ARG0-of (s9x5 / 接受-01
            :ARG1 (s9x6 / 祝福)
            :aspect performance)
        :mod (s9x7 / 那些))
    :ARG2 (s9a / and
        :op1 (s9x8 / 达到-01
            :ARG0 s9x4
            :ARG1 (s9x13 / 完美
                :place (s9x14 / 道德))
            :temporal (s9x9 / 事先)
            :aspect performance)
        :op2 (s9i2 / implicit-predicate
            :ARG1 (s9x10 / 分析
                :mod (s9x11 / 道德)
                :mod (s9x12 / 彻底))
            :aspect performance))
    :place (s9x2 / 声明
        :mod (s9x3 / 这份))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c / country
        :name (s10n / name
            :op1 (s10x2 / 梵蒂冈)))
    :ARG1 (s10x3 / 祝福-01
        :ARG0 (s10x4 / 神父)
        :ARG1 (s10x5 / 婚姻
            :mod (s10x6 / 同性))
        :polarity -
        :aspect performance
        :cause (s10x7 / 祝福-01
            :ARG0 (s10x8 / 上帝)
            :ARG1 (s10x9 / 罪恶)
            :polarity -
            :aspect performance
            :quote (s10q / quote
                :content "祝福罪恶")))
    :temporal (s10d / date-entity
        :year 2021))

# ::snt 11
# sentence level graph:
(s11m / and
    :snt1 (s11a / and
        :op1 (s11i2 / identity-91
            :ARG1 (s11x15 / 祝福
                :place (s11x16 / 教堂
                    :mod (s11x17 / 天主)))
            :ARG2 (s11x / 仪式
                :mod (s11x2 / 礼拜)
                :mod (s11o2 / or
                    :op1 (s11x5 / 祈祷)
                    :op2 (s11x4 / 祈求)))
            :aspect state)
        :op2 (s11x3 / 执行-01
            :ARG0 (s11x8 / 神父)
            :ARG1 s11x15
            :mod (s11x7 / 通常))
        :op3 (s11x6 / 请求-01
            :ARG0 (s11s4 / s11x8)
            :ARG1 (s11x11 / 上帝)
            :ARG2 (s11x10 / 表示-01
                :ARG0 s11x11
                :ARG1 (s11x9 / 仁慈)
                :ARG2 (s11o / or
                    :op1 (s11x13 / 人)
                    :op2 (s11x12 / 人民)
                    :ARG1-of (s11x14 / 祝福-01
                        :ARG0 s11x11)))))
    :snt2 (s11b / but-91
        :ARG1 (s11x26 / 改变-01
            :ARG0 (s11x24 / 教堂
                :mod (s11x25 / 天主))
            :ARG1 (s11x22 / 立场
                :mod (s11x23 / 基本)
                :possessor-of (s11s3 / s11x24))
            :polarity -
            :aspect state)
        :ARG2 (s11x27 / 表明-01
            :ARG0 (s11x28 / 这)
            :ARG1 (s11e / exist-91
                :ARG1 (s11x29 / 立场
                    :topic (s11x19 / 问题
                        :mod (s11x20 / 这个))
                    :possessor-of (s11s / s11x24))
                :ARG2 (s11x30 / 缓和
                    :mod (s11x31 / 一定-的)))
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name
                :op1 "方济各"))
        :ARG1 (s12x4 / 教宗)
        :time (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12x2 / 试图-01
        :ARG0 s12p
        :ARG1 (s12x3 / 吸引-01
            :ARG1 (s12x5 / 群体
                :mod (s12s / 性
                    :mod (s12s2 / 少数))
                :ARG0-of (s12e / 进入-01
                    :ARG1 (s12x6 / 教会)
                    :aspect performance))
            :manner (s12c2 / 改变-01
                :ARG1 (s12d2 / 教义
                    :mod (s12m / 道德)
                    :mod (s12q / 某些))
                :aspect performance)
            :aspect habitual)
        :temporal (s12t / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG2 (s13x / 教导-01
        :ARG0 (s13x7 / 教会)
        :ARG2 (s13c / contrast-91
            :ARG1 (s13i2 / identity-91
                :ARG1 (s13a / and
                    :op1 (s13x5 / 者
                        :mod (s13x6 / 同性恋))
                    :op2 (s13x3 / 吸引
                        :mod (s13x4 / 同性)))
                :ARG2 (s13x2 / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i3 / identity-91
                :ARG1 (s13x8 / 性行为
                    :mod (s13x9 / 同性))
                :ARG2 (s13x10 / 罪)
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :modal ((root :modal author)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (author :full-negative s1x9)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)))

### Differences between run 1 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: and :op1 批准-01; 批准-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; and :op2 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 受到-01; 受到-01; 受到-01 :ARG1 考究 ... (9 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 伴侣; 祝福-01 :mod 可以; 可以; have-reason-91 :ARG2 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 受到-02; 受到-02 ... (13 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一; 一 ... (28 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 之间 :op1 None; None; None :op1 男; 男 :quant None; None; None :op2 女 ... (28 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马 ... (1 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 下; 下; 下 :op1 情况; 允许-01 :mod 将; 将; 允许-01 :aspect performance; and :op2 具有-01 ... (12 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :ARG1 and; and; and :op1 伴侣; and :op2 伴侣; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况 ... (17 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :ARG1 s4and; s4and; s4and :op1 伴侣; s4and :op2 伴侣; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 下; 下; 下 :op1 情况 ... (38 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and; and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 批准-02 :ARG1 文件; 文件 :unit 份; 份; 文件 :quant 1 ... (51 more)
  you have, the gold does not: s5and; s5and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; 批准-01 :ARG1 文件; 文件 :quant None; None; 文件 :unit None; None; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance ... (27 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; and; and :op1 欢迎-01; 人 :quant 所有; and :op2 接纳-01; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01 :place 基础; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 标志 :topic None; None; None :op1 欢迎-01; 人 :mod 所有; 欢迎-01 :quote 表示-01; 欢迎-01 :aspect performance; None :op2 接纳-01; 人; 人 :mod 所有 ... (18 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一; 一 ... (6 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 之间 :op1 None; None; None :op1 男; 男 :quant None; None; None :op2 女; 女 :quant None; 视-02 :mod 仍然 ... (2 more)
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教; identity-91 :ARG1 person; identity-91; identity-91 :ARG2 person ... (12 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; have-org-role-91 :ARG3 主教; 主教; 主教 :mod 总; 总 ... (5 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 要求-02 :ARG2 and; and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 分析 :mod 彻底; implicit-predicate :aspect performance ... (4 more)
  you have, the gold does not: 根据-02; 根据-02 :ARG1 声明; 声明 :mod 这; 这; 声明 :unit 份; 份; 根据-02 :ARG2 要求-02; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 None; None; None :op1 完美 ... (10 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :cause 祝福-01; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 表示-01; name :op1 "梵蒂冈"; 祝福-01 :mod 能; 能; 祝福-01 :quote 表示-01; 表示-01 :aspect performance; have-reason-91 :ARG2 祝福-01; 祝福-01 :mod 能; 能; 祝福-01 :quote 表示-01
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂 :mod 天主; 天主; 仪式 :mod or; or; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; identity-91 :aspect state ... (29 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :place 教堂; 教堂 :mod 天主教; 天主教; 祝福-01 :aspect habitual; 礼拜 :mod s11or; s11or; s11or :op1 祈祷-01; 祈祷-01; 祈祷-01 :aspect performance; s11or :op2 祈求-01; 祈求-01; 祈求-01 :aspect performance; 执行-01 :ARG1 祝福-01 ... (28 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 教义 :mod 某些 ... (4 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :mod 一直; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 进入-01 :ARG1 群体; 进入-01 :goal 教会 ... (6 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; and :op2 吸引; 吸引; 吸引 :mod 同性; identity-91 :aspect state; contrast-91 :ARG2 identity-91; identity-91 :aspect state ... (1 more)
  you have, the gold does not: implicit-argument; implicit-argument :example but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引-01; 吸引-01; 吸引-01 :mod 同性; 吸引-01 :aspect state; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1)); (author :full-affirmative 获得-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (认为-01(s1) :overlap 受到-02(s1)); (受到-02(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-negative 受到-02(s1)); (批准-01(s1) :after 重申-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (重申-01(s2) :after 宣布-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :neutral-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (宣布-01(s3) :after 表示-01(s4)); (root :modal author); (author :full-affirmative 表示-01(s4)); (author :neutral-affirmative 允许-01(s4)); (author :full-affirmative 祝福-01(s4)); (author :full-negative 成为-01(s4)); (author :full-negative 联系-01(s4)) ... (56 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01 :ARG1 伴侣; and :op2 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 受到-01; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德 ... (4 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 伴侣; 结合-01 :ARG0 伴侣; 结合-01 :aspect performance; 祝福-01 :mod 可以; 可以; and :op2 受到-01; 受到-01 :ARG0 伴侣; 受到-01 :ARG1 考究-01; 考究-01 ... (10 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻 ... (18 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant None; None; 女 :quant None; identity-91 :mod 只能; and :op2 进行-01 ... (19 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 允许-01 :ARG1 祝福-01; 伴侣 :mod 同性; 同性; 祝福-01 :condition 情况; 情况 :mod 某些; 某些; 具有-01 :ARG0 允许-01 ... (9 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod None; None; 祝福-01 :place 下; 下; 下 :op1 情况; 情况 :mod None; None ... (18 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 同性; 同性; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 情况 :mod 某些; 某些; 祝福-01 :aspect habitual ... (15 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod None; None; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 下; 下; 下 :op1 情况; 情况 :mod None; None ... (29 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 批准-02 :ARG1 文件; 文件 :unit 份; 份; 批准-02 :aspect performance; 批准-02 :temporal date-entity ... (43 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; 批准-01 :ARG1 文件; 文件 :unit None; None; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 变化 :mod None; None ... (17 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 标志 :mod and; 人 :quant 所有; 所有; 表示-01 :aspect state; 文件 :mod 该; 该; 指出-01 :ARG1 决定-01; 决定-01 :place 基础 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :mod None; None; 成为-01 :ARG0 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 标志 :topic and; 人 :mod None; None; 欢迎-01 :aspect performance; 人 ... (17 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (3 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant None; None; 女 :quant None; 视-02 :mod None; None; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教 ... (19 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; religious-organization ... (17 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析 ... (9 more)
  you have, the gold does not: 要求-02 :mod None; None; 人 :mod None; None; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :topic s9x道德; s9x道德; and :op2 分析-01; 分析-01 ... (10 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 婚姻 :mod 同性; 同性; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :mod None; None; 婚姻 :mod None; None; 祝福-01 :aspect state; have-reason-91 :ARG2 祝福-01; 祝福-01 :mod None; 祝福-01 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 仪式 :mod 礼拜; 礼拜; 仪式 :mod or; or :op1 祈祷; 祈祷; or :op2 祈求 ... (40 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect state; 仪式 :quant 1; 仪式 :unit None; None; 仪式 :mod None; None; 仪式 :topic or; or :op1 祈祷-01; 祈祷-01; 祈祷-01 :aspect performance; or :op2 祈求-01; 祈求-01; 祈求-01 :aspect performance ... (32 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性; 性 :mod 少数; 少数; 吸引-01 :manner 改变-01; 教义 :mod 道德 ... (7 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 改变-01; 改变-01 :ARG0 individual-person; 教义 :quant None; None; 教义 :mod None; None; 吸引-02 :ARG1 群体 ... (9 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; 吸引 :mod 同性; 同性; identity-91 :aspect state ... (4 more)
  you have, the gold does not: implicit-argument; implicit-argument :example 教导-01; 教导-01 :ARG1 者; 者 :mod None; None; 教导-01 :ARG2 but-91; but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 吸引; 吸引 :mod None; None; but-91 :ARG2 identity-91; 性行为 :mod None; identity-91 :mod None ... (1 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 受到-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :overlap 获得-01(s1)); (批准-01(s1) :overlap 考究-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-affirmative 考究-01(s1)); (author :full-affirmative 受到-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative 结合-01(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-affirmative 进行-01(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 出现-01(s2)); (author :full-negative 出现-01(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (宣布-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)) ... (108 more)

## Practice document 7 (zh-t0015)

The document, one sentence per line: the sentence number, a tab, its words.

1	随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。
2	面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。
3	随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。
4	面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。
5	部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。
6	有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。
7	冬至 广州 温 3.3 °C 至 12 °C 。
8	广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。
9	面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。
10	教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。
11	强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。
12	广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 宜 提供 学生 热饮 以 避寒 ，
13	宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。
14	专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。
15	而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。
16	教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。
17	泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。
18	专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1x / 袭击-01
        :ARG0 (s1h / 寒潮
            :mod (s1j / 罕见)
            :ARG1-of (s1b / 带来-01
                :ARG0 (s1d / 当日
                    :mod (s1i / 冬至))))
        :ARG1 (s1g / province
            :name (s1gn / name :op1 "广东"))
        :temporal (s1w / 随着
            :op1 s1b)
        :aspect performance)
    :op2 (s1y / 下跌-02
        :ARG0 (s1t / 气温
            :possessor (s1c / city
                :name (s1cn / name :op1 "广州" :op2 "市")))
        :ARG1 (s1tq / temperature-quantity
            :quant 3.3
            :unit (s1u / 度))
        :manner (s1j2 / 急骤)
        :aspect performance)
    :op3 (s1p / 打破-01
        :ARG0 s1h
        :ARG1 (s1r / 纪录
            :mod (s1n2 / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2m / 面对-01
        :ARG1 (s2s / 学生
            :ARG0-of (s2r0 / 返校-01
                :ord (s2o / ordinal-entity :value 1)
                :place (s2e / 环境
                    :mod (s2n / 严寒))))
        :aspect performance)
    :op2 (s2r / 引发-01
        :ARG0 (s2q / 强制-01
            :ARG0 (s2x / 学校
                :quant (s2yo / 有))
            :ARG1 (s2z / 学生)
            :ARG2 (s2w / 穿-01
                :ARG0 s2z
                :ARG1 (s2v / 校服)
                :place (s2p / 下
                    :op1 (s2c / 寒潮))
                :aspect performance)
            :aspect performance)
        :ARG1 (s2g / 关注-01
            :mod (s2b / 广泛))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3r / 迎来-01
    :ARG0 (s3d / 地
        :ARG2-of (s3i / include-91
            :ARG1 (s3a / and
                :op1 (s3pv / province
                    :name (s3pn / name :op1 "广东"))
                :op2 (s3c / city
                    :name (s3cn / name :op1 "广州"))
                :op3 (s3e / 等))))
    :ARG1 (s3t / 温
        :mod (s3m / 最低))
    :temporal (s3y / 今年)
    :temporal (s3w / 随着
        :op1 (s3b / 带来-01
            :ARG0 (s3j / 积雪)
            :ARG1 (s3h / 寒潮
                :mod (s3nn / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4f0 / 面对-01
        :ARG1 (s4s / 学生
            :ARG0-of (s4r0 / 返校-01
                :ord (s4o / ordinal-entity :value 1)
                :place (s4e / 天气
                    :mod (s4n / 寒冷))))
        :aspect performance)
    :op2 (s4fa / 发出-01
        :ARG0 (s4b / 部门
            :mod (s4ed / 教育)
            :possessor (s4d / 地
                :mod (s4dd / 多)))
        :ARG1 (s4p / 提醒-01
            :ARG2 (s4q / 要求-02
                :ARG0 s4b
                :ARG1 (s4sc / 学校)
                :ARG2 (s4f / 强迫-01
                    :ARG0 s4sc
                    :ARG1 (s4st / 学生)
                    :ARG2 (s4w / 穿-01
                        :ARG0 s4st
                        :ARG1 (s4v / 校服)
                        :aspect habitual)
                    :mod (s4bn / 不能)
                    :aspect habitual)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s4z / 重视-01
        :ARG0 s4b
        :ARG1 (s4an / 安全
            :possessor (s4ss / 学生))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5q / 强制-01
        :polarity -
        :ARG0 (s5xc / 小学
            :quant (s5bf / 部分))
        :ARG1 (s5xf / 校服)
        :ARG2 (s5wx / 穿-01
            :ARG1 s5xf
            :manner (s5ww / 外)
            :aspect habitual)
        :aspect habitual)
    :op2 (s5b / but-91
        :ARG1 (s5p / 提供-01
            :ARG0 (s5x / 校
                :quant (s5yx / 有))
            :ARG1 (s5w / 保暖服)
            :aspect performance)
        :ARG2 (s5i / 投诉-01
            :ARG0 (s5f / 家长
                :quant (s5yy / 有)
                :possessor (s5zs / 中学生))
            :mod (s5al / 也)
            :aspect performance))
    :op3 (s5r / 强制-01
        :ARG0 (s5cz / 初中)
        :ARG1 (s5wq / 外套)
        :ARG2 (s5yq / 穿-01
            :ARG1 (s5xx / 校服)
            :mod (s5yo / 要)
            :aspect habitual)
        :aspect habitual)
    :op4 (s5hd / 难-01
        :ARG1 (s5k / 保暖-00)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6f / 发-01
        :ARG0 (s6s / 学生
            :quant (s6yo / 有))
        :ARG1 (s6v / 视频)
        :aspect performance)
    :op2 (s6p / 表示-01
        :ARG0 s6s
        :ARG1 (s6r / 要求-02
            :ARG0 (s6sc / 学校)
            :ARG2 (s6w / 穿-01
                :ARG1 (s6j / 外套
                    :mod (s6x / 校服))
                :manner (s6wy / 外)
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op3 (s6k / resemble-91
        :ARG1 (s6ks / 学生
            :quant (许多))
        :ARG2 (s6t / 人
            :mod (s6tl / 轮胎))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7w / weather-91
    :ARG1 (s7c / city
        :name (s7cn / name :op1 "广州"))
    :ARG2 (s7vi / value-interval
        :op1 (s7t1 / temperature-quantity
            :quant 3.3
            :unit (s7u1 / °C))
        :op2 (s7t2 / temperature-quantity
            :quant 12
            :unit (s7u2 / °C)))
    :temporal (s7d / 冬至)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8e / 教育局
        :place (s8c / city
            :name (s8cn / name :op1 "广州" :op2 "市")))
    :ARG1 (s8q / 强制-01
        :polarity -
        :mod (s8bu / 不要)
        :ARG0 s8e
        :ARG1 (s8st / 学生)
        :ARG2 (s8w / 穿-01
            :ARG0 s8st
            :ARG1 (s8v / 校服)
            :mod (s8u / 统一)
            :temporal (s8r / 返校-01
                :ARG0 s8st
                :aspect performance)
            :aspect habitual)
        :aspect habitual)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 回应-01
    :ARG0 (s9e / 教育局
        :place (s9c / city
            :name (s9cn / name :op1 "广州" :op2 "市")))
    :ARG1 (s9q / 情况
        :mod (s9ci / 此))
    :ARG2 (s9i / and
        :op1 (s9p / 提醒-01
            :ARG0 s9e
            :ARG1 (s9x / 学校)
            :ARG2 (s9y / 重视-01
                :ARG0 s9x
                :ARG1 (s9an / 安全)
                :mod (s9mm / 要)
                :aspect state)
            :mod (s9yi / 已)
            :aspect performance)
        :op2 (s9t / instead-of-91
            :ARG1 (s9z / 促进-01
                :ARG0 s9e
                :ARG1 (s9zz / 做-01
                    :ARG0 (s9l / 学生)
                    :ARG1 (s9b / 保暖-00
                        :ARG1 s9l
                        :mod (s9f / 防寒)))
                :aspect habitual)
            :ARG2 (s9n / 强制-01
                :polarity -
                :ARG0 s9e
                :ARG1 (s9v / 校服)
                :aspect habitual)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10e / 专家
        :mod (s10ed / 教育))
    :ARG1 (s10and / and
        :op1 (s10v / 壮观-01
            :ARG1 (s10f / 下跌-02
                :ARG0 (s10t / 气温
                    :possessor (s10r / 地区
                        :mod (s10nf / 南方)))
                :mod (s10g / 幅度)
                :temporal (s10y / 今年)
                :aspect performance)
            :aspect state)
        :op2 (s10sc / 感冒-01
            :ARG0 (s10rs / 返校生
                :ord (s10o / ordinal-entity :value 1))
            :mod (s10ye / 易)
            :aspect habitual))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11o / or
        :op1 (s11f / 强制-01
            :ARG1 (s11v / 校服)
            :aspect habitual)
        :op2 (s11g / 影响-01
            :ARG0 s11f
            :ARG1 (s11sf / 安全)
            :aspect habitual))
    :op2 (s11i / 指引-01
        :ARG0 (s11d / 部门
            :mod (s11ed / 教育))
        :ARG1 (s11xu / 学校)
        :ARG2 (s11l / 至上-01
            :ARG1 (s11life / 生命))
        :aspect performance)
    :op3 (s11z / 着重-00
        :ARG0 s11d
        :ARG1 (s11ex / 体验-01
            :ARG0 (s11st / 学生)
            :ARG1 (s11sa / 安全)
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12j / 教育局
        :place (s12c / city
            :name (s12cn / name :op1 "广州")))
    :temporal (s12d / date-entity
        :day 22)
    :ARG1 (s12b / and
        :op1 (s12p / 提醒-01
            :ARG0 s12j
            :ARG1 (s12x / 学校
                :quant (s12ge / 各))
            :temporal (s12tt / 通知-01
                :ARG0 s12x
                :ARG1 (s12rt / 返校-01
                    :ARG0 (s12st / 学生)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s12c2 / instead-of-91
            :ARG1 (s12p2 / 提醒-01
                :ARG0 s12j
                :ARG1 s12st
                :ARG2 (s12y2 / 注意-01
                    :ARG0 s12st
                    :ARG1 (s12bb / 保暖-00
                        :ARG1 s12st))
                :mod (s12ying / 应)
                :aspect habitual)
            :ARG2 (s12q / 强制-01
                :polarity -
                :ARG0 s12j
                :ARG1 s12st
                :ARG2 (s12w / 穿-01
                    :ARG0 s12st
                    :ARG1 (s12xf / 校服)
                    :mod (s12bi / 必须)
                    :aspect habitual)
                :aspect habitual))
        :op3 (s12e / 提供-01
            :ARG1 (s12hd / 饮
                :mod (s12re / 热))
            :ARG2 s12st
            :purpose (s12av / 避寒-01
                :ARG1 s12st
                :aspect performance)
            :mod (s12yi / 宜)
            :aspect performance))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :ARG0 (s13x / 学校
        :quant (s13duo / 多)
        :unit (s13so / 所)
        :place (s13c / city
            :name (s13cn / name :op1 "宁波")))
    :ARG1 (s13p / 穿-01
        :polarity -
        :ARG0 (s13st / 学生)
        :ARG1 (s13v / 校服)
        :mod (s13k / 可以)
        :temporal (s13t / 近期)
        :temporal (s13sk / 上下课)
        :aspect performance)
    :mod (s13tong / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14e / 专家)
    :ARG1 (s14and / and
        :op1 (s14ya / 异常-01
            :ARG1 (s14s / 速度
                :mod (s14j / 降温-01
                    :ARG0 (s14d / 地区
                        :mod (s14nf / 南方))
                    :temporal (s14y / 今年)))
            :aspect state)
        :op2 (s14gl / 感冒-01
            :ARG0 (s14g / 学生
                :ARG0-of (s14tx / 体验-01
                    :ARG1 (s14wd / 寒冬)
                    :aspect performance)
                :ord (s14o / ordinal-entity
                    :value 1
                    :unit (s14ub / 批)))
            :mod (s14r / 容易)
            :aspect habitual))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15r / 令-01
    :ARG0 (s15h / 强制-01
        :ARG0 (s15m / 中学
            :quant (s15bf / 部分))
        :ARG2 (s15w / 穿-01
            :ARG1 (s15xf / 校服)
            :aspect habitual)
        :temporal (s15p / 过去)
        :aspect habitual)
    :ARG1 (s15st / 学生)
    :ARG2 (s15hd / 保暖-00
        :ARG1 s15st
        :place (s15tq / 天气
            :mod (s15yx / 严寒))
        :mod (s15nan / 难以))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16p / 提醒-01
    :ARG0 (s16d / 部门
        :mod (s16ed / 教育))
    :ARG1 (s16sc / 学校)
    :ARG2 (s16z / 作为-02
        :ARG0 s16sc
        :ARG1 (s16t / 任务
            :mod (s16sh / 首要))
        :ARG2 (s16sf / 安全
            :possessor (s16st / 学生))
        :temporal (s16xia / 下
            :op1 (s16an / 安排-01
                :ARG0 s16sc
                :aspect performance))
        :mod (s16ying / 应)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17d / 下达-01
        :ARG0 (s17e / 教育局
            :place (s17c / city
                :name (s17cn / name :op1 "泉州")))
        :ARG1 (s17n / 通知)
        :mod (s17al / 也)
        :aspect performance)
    :op2 (s17p / 禁止-01
        :ARG0 s17e
        :ARG1 (s17f / 强迫-01
            :ARG0 (s17xf / 校方)
            :ARG1 (s17x / 学生)
            :ARG2 (s17w / 穿-01
                :ARG0 s17x
                :ARG1 (s17v / 校服)
                :aspect habitual)
            :aspect habitual)
        :aspect habitual)
    :op3 (s17g / 保障-01
        :ARG0 (s17th / thing
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s17k / 做-01
            :ARG0 s17x
            :ARG1 (s17fh / 防护-00)
            :mod (s17j / 及时)
            :aspect performance)
        :temporal (s17xia / 下
            :op1 (s17c2 / 情况
                :ARG1-of (s17e2 / 经历-01
                    :ARG0 s17x
                    :ARG1 (s17cz / 寒潮)
                    :mod (s17jj / 久未)
                    :aspect performance)))
        :mod (s17jj2 / 将)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18g / 建议-01
        :ARG0 (s18e / 专家)
        :ARG1 (s18o / or
            :op1 (s18ex / 延后-01
                :ARG0 (s18sc / 学校)
                :ARG1 (s18d / 日期
                    :mod (s18r0 / 返校-01
                        :aspect performance))
                :mod (s18ts / 适度)
                :aspect performance)
            :op2 (s18an / 安排-01
                :ARG0 s18sc
                :ARG1 (s18rf / 返校-01
                    :mod (s18fp / 分批))
                :aspect performance))
        :aspect performance)
    :op2 (s18yl / 有利于-01
        :ARG0 s18o
        :ARG1 (s18sy / 适应-01
            :ARG0 (s18st / 学生)
            :aspect state)
        :mod (s18jun / 均)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :overlap s1y)
               (s1x :overlap s1p)
               (s1d :contained s1x)
               (s12d :contained s12a)
               (document-creation-time :before s12d)
               (s7d :contained s7w)
               (s3y :overlap s3r)
               (s10y :overlap s10f)
               (s14y :overlap s14j)
               (s13t :overlap s13p)
               (s15p :overlap s15h)
               (s1x :after s2r)
               (s2r :after s3r)
               (s3r :after s4fa)
               (s4fa :after s5p)
               (s5p :after s6p)
               (s6p :after s7w)
               (s7w :after s8a)
               (s8a :after s9r)
               (s9r :after s10a)
               (s10a :after s11i)
               (s11i :after s12a)
               (s12a :after s13a)
               (s13a :after s14a)
               (s14a :after s15r)
               (s15r :after s16p)
               (s16p :after s17d)
               (s17d :after s18g))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1b)
            (author :full-affirmative s1y)
            (author :full-affirmative s1p)
            (author :full-affirmative s2m)
            (author :full-affirmative s2r0)
            (author :full-affirmative s2r)
            (author :full-affirmative s2q)
            (author :full-affirmative s2w)
            (author :full-affirmative s2g)
            (author :full-affirmative s3r)
            (author :full-affirmative s3b)
            (author :full-affirmative s4f0)
            (author :full-affirmative s4r0)
            (author :full-affirmative s4fa)
            (author :partial-affirmative s4p)
            (author :partial-affirmative s4q)
            (author :partial-negative s4f)
            (author :full-affirmative s4w)
            (author :full-affirmative s4z)
            (author :full-negative s5q)
            (author :full-affirmative s5wx)
            (author :full-affirmative s5p)
            (author :full-affirmative s5i)
            (author :full-affirmative s5r)
            (author :full-affirmative s5yq)
            (author :full-affirmative s5hd)
            (author :full-affirmative s6f)
            (author :full-affirmative s6p)
            (author :partial-affirmative s6r)
            (author :full-affirmative s6w)
            (author :full-affirmative s6k)
            (author :full-affirmative s7w)
            (author :full-affirmative s8a)
            (author :full-negative s8q)
            (author :full-affirmative s8w)
            (author :full-affirmative s8r)
            (author :full-affirmative s9r)
            (author :full-affirmative s9p)
            (author :full-affirmative s9y)
            (author :full-affirmative s9z)
            (author :full-affirmative s9zz)
            (author :full-negative s9n)
            (author :full-affirmative s10a)
            (author :full-affirmative s10v)
            (author :full-affirmative s10f)
            (author :full-affirmative s10sc)
            (author :full-affirmative s11f)
            (author :full-affirmative s11g)
            (author :full-affirmative s11i)
            (author :full-affirmative s11z)
            (author :full-affirmative s11ex)
            (author :full-affirmative s12a)
            (author :full-affirmative s12tt)
            (author :full-affirmative s12p)
            (author :partial-affirmative s12p2)
            (author :full-negative s12q)
            (author :partial-affirmative s12w)
            (author :full-affirmative s12e)
            (author :neutral-affirmative s13a)
            (author :full-negative s13p)
            (author :full-affirmative s14a)
            (author :full-affirmative s14ya)
            (author :full-affirmative s14j)
            (author :full-affirmative s14gl)
            (author :full-affirmative s14tx)
            (author :full-affirmative s15r)
            (author :full-affirmative s15h)
            (author :full-affirmative s15hd)
            (author :full-affirmative s15w)
            (author :full-affirmative s16p)
            (author :partial-affirmative s16z)
            (author :full-affirmative s16an)
            (author :full-affirmative s17d)
            (author :partial-negative s17p)
            (author :full-negative s17f)
            (author :full-affirmative s17w)
            (author :full-affirmative s17g)
            (author :full-affirmative s17k)
            (author :full-affirmative s17e2)
            (author :partial-affirmative s18g)
            (author :full-affirmative s18ex)
            (author :full-affirmative s18an)
            (author :full-affirmative s18rf)
            (author :full-affirmative s18yl)
            (author :full-affirmative s18sy))
    :coref ((s2s :same-entity s4s)
            (s4b :same-entity s11d)
            (s11d :same-entity s16d)
            (s8e :same-entity s9e)
            (s9e :same-entity s12j)
            (s12st :same-entity s13st)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1x / 袭击-01 :aspect performance
        :ARG0 (s1c / 寒潮 :mod (s1r / 罕见))
        :ARG1 (s1g / province :name (s1gn / name :op1 "广东"))
        :temporal (s1z / 随着 :op1 (s1l / 带来-01 :aspect performance
            :ARG0 (s1d / 当日 :mod (s1dz / 冬至))
            :ARG1 s1c)))
    :op2 (s1b / 打破-01 :aspect performance
        :ARG0 (s1y / 下跌-01 :aspect performance
            :ARG0 (s1q / 气温 :possessor (s1cc / city :name (s1cn / name :op1 "广州" :op2 "市")))
            :ARG1 (s1t / temperature-quantity :quant 3.3 :unit (s1du / 度))
            :mod (s1jj / 急骤))
        :ARG1 (s1jl / 纪录 :mod (s1jn / 近年))))

# ::snt 2
# sentence level graph:
(s2r / 引发-01 :aspect performance
    :ARG0 (s2f / 强制-01 :aspect habitual
        :ARG0 (s2xu / 学校 :quant (s2yy / 有))
        :ARG1 (s2st / 学生)
        :ARG2 (s2w / 穿-01 :aspect habitual
            :ARG0 s2st
            :ARG1 (s2xx / 校服)
            :place (s2xa / 下 :op1 (s2hc / 寒潮))))
    :ARG1 (s2g / 关注-01 :aspect performance :mod (s2gw / 广泛))
    :temporal (s2m / 面对-01 :aspect performance
        :ARG1 (s2sx / 学生 :ARG0-of (s2rx / 返校-00 :aspect performance
            :ord (s2o / ordinal-entity :value 1)
            :place (s2e / 环境 :mod (s2yan / 严寒)))))

# ::snt 3
# sentence level graph:
(s3a / 迎来-01 :aspect performance
    :ARG0 (s3d / 地 :ARG2-of (s3i / include-91
        :ARG1 (s3and / and
            :op1 (s3p / province :name (s3pn / name :op1 "广东"))
            :op2 (s3c / city :name (s3cn / name :op1 "广州"))
            :op3 (s3dn / 等))))
    :ARG1 (s3t / 温 :mod (s3m / 最低) :temporal (s3y / 今年))
    :temporal (s3z / 随着 :op1 (s3l / 带来-01 :aspect performance
        :ARG0 (s3sn / 积雪)
        :ARG1 (s3cc / 寒潮 :mod (s3nf / 南方)))))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4m / 面对-01 :aspect performance
        :ARG1 (s4st / 学生 :ARG0-of (s4rx / 返校-00 :aspect performance
            :ord (s4o / ordinal-entity :value 1)
            :place (s4tq / 天气 :mod (s4lh / 寒冷)))))
    :op2 (s4f / 发出-01 :aspect performance
        :ARG0 (s4d / 部门 :mod (s4e / 教育) :place (s4z / 地 :mod (s4mm / 多)))
        :ARG1 (s4t / 提醒-01 :aspect performance :ARG0 s4d))
    :op3 (s4q / 要求-02 :aspect performance
        :ARG0 s4d
        :ARG1 (s4r / 强迫-01 :aspect habitual :mod (s4bn / 不能)
            :ARG0 (s4xx / 学校)
            :ARG1 (s4xs / 学生)
            :ARG2 (s4w / 穿-01 :aspect habitual :ARG0 s4xs :ARG1 (s4xo / 校服))))
    :op4 (s4z2 / 重视-01 :aspect habitual
        :ARG0 s4d
        :ARG1 (s4an / 安全 :possessor (s4xs2 / 学生))))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5q / 强制-01 :aspect habitual :polarity -
            :ARG0 (s5x / 小学 :quant (s5bf / 部分))
            :ARG2 (s5w / 穿-01 :aspect habitual
                :ARG1 (s5z / 校服)
                :manner (s5wo / 外)))
        :op2 (s5p / 提供-01 :aspect performance
            :ARG0 (s5xx / 校 :quant (s5yy / 有))
            :ARG1 (s5bn / 保暖服)))
    :ARG2 (s5c / and
        :op1 (s5j / 投诉-01 :aspect performance
            :ARG0 (s5jz / 家长 :quant (s5yo / 有) :mod (s5zh / 中学生)))
        :op2 (s5k / 强制-01 :aspect habitual
            :ARG0 (s5cz / 初中)
            :ARG1 (s5wt / 外套)
            :ARG2 (s5w2 / 穿-01 :aspect habitual
                :ARG1 (s5wj / 校服)
                :mod (s5yao / 要)))
        :op3 (s5nan / 难-01 :aspect state
            :ARG1 (s5bw / 保暖-00 :aspect state))))

# ::snt 6
# sentence level graph:
(s6a / 表示-01 :aspect performance
    :ARG0 (s6s / 学生 :quant (s6yy / 有))
    :manner (s6f / 发-02 :aspect performance
        :ARG0 s6s
        :ARG1 (s6v / 视频))
    :ARG1 (s6c / and
        :op1 (s6q / 要求-02 :aspect habitual :quote s6a
            :ARG0 (s6xu / 学校)
            :ARG1 (s6w / 着-01 :aspect habitual
                :ARG1 (s6j / 外套 :mod (s6x / 校服))
                :manner (s6wy / 外)))
        :op2 (s6k / 酷似-01 :aspect state :quote s6a
            :ARG1 (s6ks / 学生 :quant (s6xk / 许多))
            :ARG2 (s6t / 人 :mod (s6tt / 轮胎)))))

# ::snt 7
# sentence level graph:
(s7h / have-mod-91 :aspect state
    :ARG1 (s7c / city :name (s7n / name :op1 "广州"))
    :ARG2 (s7b / between
        :op1 (s7t1 / temperature-quantity :quant 3.3 :unit (s7u1 / °C))
        :op2 (s7t2 / temperature-quantity :quant 12 :unit (s7u2 / °C)))
    :temporal (s7d / 冬至))

# ::snt 8
# sentence level graph:
(s8q / 强调-01 :aspect performance
    :ARG0 (s8o / government-organization :name (s8on / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8t / 强制-01 :aspect habitual :polarity -
        :ARG0 s8o
        :ARG1 (s8xs / 学生)
        :ARG2 (s8w / 穿-01 :aspect habitual
            :ARG0 s8xs
            :ARG1 (s8xo / 校服)
            :mod (s8tn / 统一)
            :temporal (s8rx / 返校-00 :aspect habitual :ARG0 s8xs))))

# ::snt 9
# sentence level graph:
(s9r / 回应-01 :aspect performance
    :ARG0 (s9o / government-organization :name (s9on / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :reason (s9q / 情况 :mod (s9t / 此))
    :ARG1 (s9b / and
        :op1 (s9p / 提醒-01 :aspect performance
            :ARG0 s9o
            :mod (s9yi / 已)
            :ARG1 (s9xx / 学校)
            :ARG2 (s9zh / 重视-01 :aspect habitual
                :mod (s9yao / 要)
                :ARG0 s9xx
                :ARG1 (s9an / 安全)))
        :op2 (s9bu / but-91
            :ARG1 (s9j / 强制-01 :aspect habitual :polarity -
                :ARG0 s9o
                :ARG1 (s9xf / 校服))
            :ARG2 (s9cu / 促进-01 :aspect habitual
                :ARG0 s9o
                :ARG1 (s9zz / 做好-01 :aspect habitual
                    :ARG0 (s9xs / 学生)
                    :ARG1 (s9bn / 保暖-00 :aspect habitual
                        :mod (s9fh / 防寒-00 :aspect habitual)))))))

# ::snt 10
# sentence level graph:
(s10p / 指出-01 :aspect performance
    :ARG0 (s10e / 专家 :mod (s10ed / 教育))
    :ARG1 (s10a / and
        :op1 (s10d / 下跌-01 :aspect performance
            :ARG0 (s10q / 气温 :temporal (s10y / 今年)
                :possessor (s10dq / 地区 :mod (s10nf / 南方)))
            :ARG1 (s10m / 幅度 :mod (s10zg / 壮观)))
        :op2 (s10g / 感冒-01 :aspect state
            :ARG0 (s10rs / 返校生 :mod (s10sp / 首批))
            :mod (s10yi / 易))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 影响-01 :aspect habitual
        :mod (s11hu / 或)
        :ARG0 (s11q / 强制-01 :aspect habitual :ARG1 (s11u / 校服))
        :ARG1 (s11an / 安全))
    :op2 (s11zi / 指引-01 :aspect performance
        :ARG0 (s11bu / 部门 :mod (s11jy / 教育))
        :ARG1 (s11x / 学校)
        :ARG2 (s11zh / 至上-01 :aspect state :ARG1 (s11sh / 生命)))
    :op3 (s11cz / 着重-00 :aspect performance
        :ARG0 s11bu
        :ARG1 (s11ty / 体验-01 :aspect performance
            :ARG0 (s11xs / 学生)
            :ARG1 (s11aa / 安全))))

# ::snt 12
# sentence level graph:
(s12s / 表示-01 :aspect performance
    :ARG0 (s12o / government-organization :name (s12on / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12a / and
        :op1 (s12p / 提醒-01 :aspect performance :quote s12s
            :ARG0 s12o
            :ARG1 (s12x / 学校 :quant (s12g / 各))
            :temporal (s12t / 通知-01 :aspect performance :quote s12s
                :ARG1 (s12rt / 返校-00 :aspect performance :quote s12s)))
        :op2 (s12r / 提醒-01 :aspect performance :quote s12s
            :mod (s12yi2 / 应)
            :ARG0 s12o
            :ARG1 (s12xs / 学生)
            :ARG2 (s12n / 注意-01 :aspect performance :quote s12s
                :ARG0 s12xs
                :ARG1 (s12bn / 保暖-00 :aspect state :quote s12s)))
        :op3 (s12k / 强制-01 :aspect habitual :polarity - :quote s12s
            :ARG0 s12o
            :ARG2 (s12z / 穿-01 :aspect habitual :quote s12s
                :ARG0 (s12xw / 学生)
                :ARG1 (s12xo / 校服)
                :mod (s12bx / 必须)))
        :op4 (s12j / 提供-01 :aspect performance :quote s12s
            :mod (s12ye / 也)
            :mod (s12yi / 宜)
            :ARG0 (s12xy / 学校)
            :ARG1 (s12hy / 热饮)
            :ARG2 (s12xs2 / 学生)
            :purpose (s12bh / 避寒-00 :aspect performance :quote s12s :ARG0 s12xs2))))

# ::snt 13
# sentence level graph:
(s13h / 呼吁-01 :aspect performance
    :mod (s13tn / 同样)
    :ARG0 (s13x / 学校 :quant (s13dq / 多) :unit (s13sx2 / 所)
        :place (s13c / city :name (s13nn / name :op1 "宁波")))
    :ARG1 (s13w / 穿-01 :aspect habitual :polarity - :mod (s13ky / 可以)
        :ARG0 (s13xs / 学生)
        :ARG1 (s13xo / 校服)
        :temporal (s13jq / 近期)
        :ARG2 (s13sk / 上课-01 :aspect habitual :ARG0 s13xs)))

# ::snt 14
# sentence level graph:
(s14p / 指出-01 :aspect performance
    :ARG0 (s14e / 专家)
    :ARG1 (s14a / and
        :op1 (s14d / 降温-01 :aspect performance
            :ARG1 (s14dq / 地区 :mod (s14nf / 南方))
            :temporal (s14y / 今年)
            :manner (s14sp / 速度 :ARG1-of (s14yc / 异常-01 :aspect state)))
        :op2 (s14g / 感冒-01 :aspect state
            :ARG0 (s14xs / 学生
                :ARG0-of (s14tv / 体验-01 :aspect performance :ARG1 (s14hd / 寒冬))
                :ord (s14o / ordinal-entity :value 1))
            :mod (s14ry / 容易))))

# ::snt 15
# sentence level graph:
(s15l / 令-02 :aspect state
    :mod (s15hu / 或)
    :ARG0 (s15x / 习惯-01 :aspect habitual
        :ARG0 (s15z / 中学 :quant (s15bf / 部分))
        :ARG1 (s15q / 强制-01 :aspect habitual :ARG1 (s15k / 校服))
        :temporal (s15g / 过去))
    :ARG1 (s15s / 学生)
    :ARG2 (s15n / 难-01 :aspect state
        :ARG1 (s15b / 保暖-00 :aspect performance :ARG1 s15s)
        :place (s15t / 天气 :mod (s15yan / 严寒))))

# ::snt 16
# sentence level graph:
(s16r / 提醒-01 :aspect performance
    :ARG0 (s16d / 部门 :mod (s16j / 教育))
    :ARG1 (s16w / 为-02 :aspect state :mod (s16ying / 应)
        :ARG0 (s16a / 安全 :possessor (s16xs / 学生))
        :ARG1 (s16t / 任务 :mod (s16sy / 首要))
        :place (s16xa / 下 :op1 (s16an / 安排-01 :aspect performance
            :ARG0 (s16x / 学校)))))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17d / 下达-01 :aspect performance
        :mod (s17ye / 也)
        :ARG0 (s17o / government-organization :name (s17on / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17tz / 通知 :ARG0-of (s17jy / 禁止-01 :aspect habitual
            :ARG1 (s17qq / 强迫-01 :aspect habitual
                :ARG0 (s17xf / 校方)
                :ARG1 (s17xs / 学生)
                :ARG2 (s17w / 穿-01 :aspect habitual
                    :ARG0 s17xs
                    :ARG1 (s17xo / 校服))))))
    :op2 (s17bz / 保障-01 :aspect process
        :ARG0 (s17th / thing :refer-person 3rd :refer-number singular)
        :mod (s17jj / 将)
        :ARG1 (s17xs2 / 学生)
        :place (s17xa / 下 :op1 (s17q / 情况
            :ARG1 (s17jl / 经历-01 :aspect performance
                :ARG0 s17xs2
                :ARG1 (s17hc / 寒潮)
                :temporal (s17jw / 久未))))
        :ARG2 (s17zh / 做好-01 :aspect performance
            :ARG0 s17xs2
            :ARG1 (s17fh / 防护-00 :aspect performance)
            :mod (s17ji / 及时))))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18j / 建议-01 :aspect performance
        :ARG0 (s18e / 专家)
        :ARG1 (s18o / or
            :op1 (s18y / 延后-01 :aspect process
                :mod (s18sd / 适度)
                :ARG0 (s18xs / 学校)
                :ARG1 (s18d / 日期 :mod (s18rx / 返校-00 :aspect performance)))
            :op2 (s18an / 安排-01 :aspect process
                :ARG0 s18xs
                :ARG1 (s18fh / 返校-00 :aspect process :mod (s18fb / 分批)))))
    :op2 (s18yl / 有利-01 :aspect state
        :mod (s18jun / 均)
        :ARG1 s18o
        :ARG2 (s18sx / 适应-01 :aspect state :ARG0 (s18xsz / 学生))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :overlap s1l)
               (s1x :overlap s1b)
               (s1x :after s2r)
               (s2r :after s3a)
               (s3a :after s4f)
               (s4f :after s5p)
               (s5p :after s6a)
               (s6a :after s7h)
               (s7h :after s8q)
               (s8q :after s9r)
               (s9r :after s10p)
               (s10p :after s11y)
               (s11y :after s12s)
               (document-creation-time :before s12d)
               (s12d :contained s12s)
               (s12s :after s13h)
               (s13h :after s14p)
               (s14p :after s15l)
               (s15l :after s16r)
               (s16r :after s17d)
               (s17d :after s18j))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1l)
            (author :full-affirmative s1y)
            (author :full-affirmative s1b)
            (author :full-affirmative s2r)
            (author :full-affirmative s2f)
            (author :full-affirmative s2w)
            (author :full-affirmative s2g)
            (author :full-affirmative s2m)
            (author :full-affirmative s2rx)
            (author :full-affirmative s3a)
            (author :full-affirmative s3l)
            (author :full-affirmative s4m)
            (author :full-affirmative s4rx)
            (author :full-affirmative s4f)
            (author :full-affirmative s4t)
            (author :full-affirmative s4q)
            (author :full-affirmative s4r)
            (author :full-affirmative s4w)
            (author :full-affirmative s4z2)
            (author :full-negative s5q)
            (author :full-affirmative s5w)
            (author :full-affirmative s5p)
            (author :full-affirmative s5j)
            (author :full-affirmative s5k)
            (author :partial-affirmative s5w2)
            (author :full-affirmative s5nan)
            (author :full-affirmative s5bw)
            (author :full-affirmative s6a)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6w)
            (author :full-affirmative s6k)
            (author :full-affirmative s7h)
            (author :full-affirmative s8q)
            (author :full-negative s8t)
            (author :full-affirmative s8w)
            (author :full-affirmative s8rx)
            (author :full-affirmative s9r)
            (author :full-affirmative s9p)
            (author :partial-affirmative s9zh)
            (author :full-negative s9j)
            (author :full-affirmative s9cu)
            (author :full-affirmative s9zz)
            (author :full-affirmative s9bn)
            (author :full-affirmative s9fh)
            (author :full-affirmative s10p)
            (author :full-affirmative s10d)
            (author :full-affirmative s10g)
            (author :full-affirmative s11y)
            (author :full-affirmative s11q)
            (author :full-affirmative s11zi)
            (author :full-affirmative s11cz)
            (author :full-affirmative s11ty)
            (author :full-affirmative s11zh)
            (author :full-affirmative s12s)
            (author :full-affirmative s12p)
            (author :partial-affirmative s12r)
            (author :full-affirmative s12t)
            (author :full-affirmative s12rt)
            (author :full-affirmative s12n)
            (author :full-affirmative s12bn)
            (author :full-negative s12k)
            (author :full-affirmative s12z)
            (author :partial-affirmative s12j)
            (author :full-affirmative s12bh)
            (author :full-affirmative s13h)
            (author :full-negative s13w)
            (author :full-affirmative s13sk)
            (author :full-affirmative s14p)
            (author :full-affirmative s14d)
            (author :full-affirmative s14yc)
            (author :full-affirmative s14g)
            (author :full-affirmative s14tv)
            (author :full-affirmative s15l)
            (author :full-affirmative s15x)
            (author :full-affirmative s15q)
            (author :full-affirmative s15n)
            (author :full-affirmative s15b)
            (author :full-affirmative s16r)
            (author :partial-affirmative s16w)
            (author :full-affirmative s16an)
            (author :full-affirmative s17d)
            (author :full-affirmative s17jy)
            (author :partial-negative s17qq)
            (author :full-affirmative s17w)
            (author :full-affirmative s17bz)
            (author :full-affirmative s17jl)
            (author :full-affirmative s17zh)
            (author :full-affirmative s17fh)
            (author :full-affirmative s18j)
            (author :full-affirmative s18y)
            (author :full-affirmative s18an)
            (author :full-affirmative s18fh)
            (author :full-affirmative s18rx)
            (author :full-affirmative s18yl)
            (author :full-affirmative s18sx))
    :coref ((s1cc :same-entity s3c)
            (s3c :same-entity s7c)
            (s4d :same-entity s11bu)
            (s11bu :same-entity s16d)
            (s8o :same-entity s9o)
            (s9o :same-entity s12o)
            (s10e :same-entity s14e)
            (s14e :same-entity s18e)
            (s17tz :same-entity s17th)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 急骤-01
    :ARG1 (s1x3 / 气温
        :ARG1-of (s1x4 / 至-02
            :ARG2 (s1x5 / 度
                :quant 3.3
                :cause-of (s1x6 / 打破-01
                    :ARG1 (s1x7 / 纪录
                        :mod (s1x8 / 近年))
                    :aspect performance))
            :aspect state)
        :place (s1c / city
            :name (s1n2 / name
                :op1 "广州市")))
    :aspect performance
    :temporal (s1x2 / 随着
        :op1 (s1x10 / 袭击-01
            :ARG1 (s1x11 / 寒潮
                :ARG1-of (s1x12 / 带来-01
                    :ARG0 (s1x14 / 冬至
                        :temporal (s1x15 / 当日))
                    :aspect performance)
                :mod (s1x16 / 罕见))
            :ARG2 (s1p / province
                :name (s1n / name
                    :op1 "广东"))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x21 / 强制-01
        :ARG0 (s2x4 / 学校
            :quant (s2x2 / 有))
        :ARG1 s2x20
        :ARG2 (s2x8 / 穿-01
            :ARG1 (s2x9 / 校服)
            :aspect state)
        :aspect performance
        :force (s2x7 / 寒潮))
    :op2 (s2x15 / 引发-01
        :ARG1 (s2x10 / 关注-01
            :extent (s2x3 / 广泛)
            :aspect performance)
        :aspect performance)
    :condition (s2x / 面对-01
        :ARG1 (s2x20 / 学生
            :ARG0-of (s2x14 / 返校-01
                :place (s2x17 / 环境
                    :mod (s2x18 / 寒
                        :extent (s2x19 / 严)))
                :aspect performance)
            :unit (s2x12 / 次
                :ord (s2x13 / 首)))
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 迎来-01
    :ARG0 (s3h / have-li-91
        :op1 (s3c / city
            :name (s3n / name
                :op1 "广州")
            :part (s3p / province
                :name (s3n2 / name
                    :op1 "广东"))))
    :ARG1 (s3x2 / 温
        :temporal (s3x4 / 今年)
        :mod (s3x10 / 低
            :degree (s3x11 / 最)))
    :temporal (s3x5 / 随着
        :op1 (s3x6 / 带来-01
            :ARG0 (s3x7 / 积雪)
            :ARG1 (s3x8 / 寒潮
                :source (s3x9 / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 发出-01
    :ARG0 (s4x2 / 部门
        :unit (s4x3 / 地
            :quant (s4x4 / 多))
        :mod (s4x5 / 教育))
    :ARG1 (s4x6 / 提醒)
    :temporal (s4x16 / 面对-01
        :ARG1 (s4x8 / 学生
            :ARG0-of (s4x19 / 返校-01
                :mod (s4x10 / 天气
                    :mod (s4x11 / 寒冷))
                :unit (s4x17 / 次
                    :ord (s4x18 / 首))
                :aspect process))
        :aspect activity)
    :purpose (s4x7 / 要求-02
        :ARG1 (s4x21 / 学校)
        :ARG2 (s4a / and
            :op1 (s4x14 / 强迫-01
                :ARG1 s4x8
                :ARG2 (s4x15 / 穿-01
                    :ARG1 (s4x20 / 校服))
                :polarity -
                :aspect habitual)
            :op2 (s4x12 / 重视-01
                :ARG2 (s4x13 / 安全
                    :possessor s4x8)
                :aspect habitual))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5x18 / 强制-01
            :ARG0 (s5x4 / 小学
                :mod (s5x5 / 部分))
            :ARG1 (s5x19 / 穿-01
                :ARG1 (s5x2 / 校服))
            :polarity -
            :aspect habitual)
        :op2 (s5x6 / 提供-01
            :ARG0 (s5x7 / 学校
                :quant (s5x21 / 有))
            :ARG1 (s5x / 服
                :mod (s5x3 / 保暖))
            :aspect process))
    :ARG2 (s5x14 / 投诉-01
        :ARG0 (s5x16 / 家长
            :mod (s5x17 / 中学生)
            :quant (s5x20 / 有))
        :ARG1 (s5x9 / 强制-01
            :ARG0 (s5x8 / 初中)
            :ARG1 (s5x10 / 穿-01
                :ARG1 (s5x11 / 外套
                    :ARG0-of (s5x12 / 保暖-01
                        :aspect state
                        :polarity -)
                    :ARG0-of (s5i2 / identity-91
                        :ARG1 (s5x22 / 校服)))
                :aspect process))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x14 / 发-01
    :ARG0 (s6x2 / 学生
        :quant (s6x8 / 有))
    :ARG1 (s6x16 / 视频)
    :purpose (s6x17 / 表示-01
        :ARG1 (s6x9 / 要求-01
            :ARG0 (s6x13 / 学校)
            :ARG1 (s6x / 着-01
                :ARG1 (s6x11 / 外套
                    :mod (s6x12 / 校服))
                :manner (s6x10 / 外)
                :aspect state)
            :cause-of (s6x18 / 酷似-01
                :ARG0 (s6x6 / 学生
                    :quant (s6x7 / 许多))
                :ARG1 (s6x4 / 人
                    :mod (s6x5 / 轮胎))
                :aspect state)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 温
        :place (s7c / city
            :name (s7n / name
                :op1 "广州"))
        :temporal (s7x3 / 冬至))
    :ARG2 (s7r / range-entity
        :op1 (s7d2 / degree-entity
            :unit "°C"
            :value 3.3)
        :op2 (s7d3 / degree-entity
            :unit "°C"
            :value 12))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 强调-01
    :ARG0 (s8x2 / 教育局
        :place (s8x3 / 市
            :name (s8n / name
                :op1 "广州")))
    :ARG1 (s8x4 / 要求-01
        :ARG1 (s8x6 / 穿-01
            :ARG0 (s8x7 / 学生)
            :ARG1 (s8x8 / 校服)
            :mod (s8x5 / 统一)
            :purpose (s8x9 / 返校-01
                :aspect process)
            :aspect state)
        :mod (s8x11 / 强制))
    :aspect performance
    :ARG0 (s8g / government-organization
        :name (s8n2 / name
            :op1 "广州市"
            :op2 "教育局")))

# ::snt 9
# sentence level graph:
(s9x / 回应-01
    :ARG0 (s9x2 / 教育局
        :place (s9c2 / city
            :name (s9n2 / name
                :op1 "广州"
                :op2 "市")))
    :ARG2 (s9x19 / 提醒-01
        :ARG0 s9x2
        :ARG1 (s9x4 / 学校)
        :ARG2 (s9a3 / and
            :op1 (s9x20 / 重视-01
                :ARG0 s9x4
                :ARG1 (s9x22 / 安全)
                :aspect habitual)
            :op2 (s9a4 / and-but
                :op1 (s9x7 / 要求-02
                    :ARG1 (s9x6 / 校服)
                    :aspect habitual
                    :manner (s9x3 / 强制)
                    :polarity -)
                :op2 (s9x8 / 促进-01
                    :ARG0 s9x2
                    :ARG1 (s9x5 / 做好-01
                        :ARG0 (s9x14 / 学生)
                        :ARG1 (s9a2 / and
                            :op1 (s9x13 / 防寒)
                            :op2 (s9x12 / 保暖))
                        :aspect habitual))))
        :mod (s9x10 / 已)
        :aspect performance)
    :condition (s9x16 / 面对-01
        :ARG1 (s9x17 / 情况
            :quant (s9x18 / 此)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 专家
        :mod (s10x3 / 教育))
    :ARG1 (s10x15 / 下跌-01
        :ARG1 (s10x5 / 气温
            :place (s10x7 / 地区
                :direction (s10x8 / 南方))
            :temporal (s10x14 / 今年))
        :ARG2 (s10x9 / 幅度
            :extent (s10x10 / 壮观))
        :aspect performance
        :cause-of (s10x4 / 感冒-01
            :ARG0 (s10x12 / 返校生
                :unit (s10x6 / 批
                    :ord (s10x17 / 首)))
            :ARG0-of (s10x13 / 易-01
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a3 / and
    :op1 (s11o / or
        :op1 (s11x20 / 强制-01
            :ARG1 (s11x / 校服)
            :aspect habitual)
        :op2 (s11x21 / 影响-01
            :ARG1 (s11x23 / 安全)
            :aspect process)
        :mode interrogative)
    :op2 (s11x24 / 指引-01
        :ARG0 (s11x6 / 部门
            :mod (s11x7 / 教育))
        :ARG1 (s11x8 / 学校)
        :ARG2 (s11a2 / and
            :op1 (s11h / have-manner-91
                :ARG1 (s11x19 / 生命-至上)
                :aspect habitual)
            :op2 (s11x15 / 着重-01
                :ARG0 (s11i2 / implicit-argument)
                :ARG2 (s11x16 / 安全
                    :mod (s11x17 / 体验-01
                        :ARG0 (s11x18 / 学生)
                        :aspect process))
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 表示-01
        :ARG0 (s12x2 / 教育局
            :place (s12l / city
                :name (s12n / name
                    :op1 "广州")))
        :ARG1 (s12a1 / and
            :op1 (s12x3 / 提醒-01
                :ARG0 s12x2
                :ARG1 (s12x4 / 学校
                    :quant (s12x5 / 各))
                :ARG2 (s12x8 / 提醒-01
                    :ARG0 s12x2
                    :ARG1 (s12x9 / 学生
                        :ARG0-of (s12x10 / 注意-01
                            :ARG1 (s12x11 / 保暖-01
                                :aspect state)
                            :aspect activity))
                    :temporal (s12x17 / 通知-01
                        :ARG0 s12x4
                        :ARG1 (s12x7 / 返校-01
                            :ARG0 (s12i2 / implicit-argument))
                        :aspect activity)
                    :aspect habitual)
                :aspect performance)
            :op2 (s12x13 / 要求-01
                :ARG0 s12x2
                :ARG1 (s12x14 / 穿-01
                    :ARG0 s12x9
                    :ARG1 (s12x15 / 校服)
                    :aspect state)
                :manner (s12x16 / 强制)
                :polarity -
                :aspect habitual)
            :degree intensifier)
        :temporal (s12d / date-entity
            :day 22)
        :aspect performance)
    :op2 (s12x6 / 宜-01
        :ARG1 (s12x12 / 提供-01
            :ARG0 (s12i3 / implicit-argument)
            :ARG1 (s12x18 / 饮
                :mod (s12x20 / 热))
            :ARG2 (s12x19 / 学生)
            :purpose (s12x22 / 避寒-01
                :ARG0 (s12i4 / implicit-argument)
                :aspect state)
            :aspect habitual)
        :aspect state)
    :degree (s12e / equal))

# ::snt 13
# sentence level graph:
(s13x9 / 呼吁-01
    :ARG0 (s13x / 学校
        :unit (s13x10 / 所)
        :quant (s13x3 / 多)
        :place (s13c / city
            :name (s13n / name
                :op1 "宁波")))
    :ARG1 (s13x4 / 可以-01
        :ARG0 (s13x6 / 必-01
            :ARG1 (s13x7 / 穿-01
                :ARG0 (s13x13 / 学生)
                :ARG1 (s13x11 / 校服)
                :aspect habitual
                :temporal (s13x8 / 上下课
                    :aspect habitual))
            :polarity -)
        :temporal (s13x5 / 近期))
    :mod (s13x20 / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x / 指出-01
    :ARG0 (s14x2 / 专家)
    :ARG1 (s14x16 / 异常-01
        :ARG1 (s14x4 / 速度
            :mod (s14x5 / 降温-01
                :ARG0 (s14x7 / 地区
                    :mod (s14x8 / 南方))
                :aspect performance))
        :aspect state
        :cause-of (s14x17 / 容易-01
            :ARG0 (s14x9 / 学生
                :unit (s14x11 / 批
                    :ord (s14x12 / 第一))
                :ARG1-of (s14x13 / 体验-01
                    :ARG1 (s14x14 / 寒冬)))
            :ARG1 (s14x10 / 感冒-01
                :aspect state)
            :aspect habitual)
        :temporal (s14x3 / 年
            :quant (s14x6 / 今))))

# ::snt 15
# sentence level graph:
(s15c / or-91
    :op1 (s15x / 习惯-01
        :ARG0 (s15x2 / 中学
            :quant (s15x13 / 部分))
        :ARG1 (s15x4 / 强制-01
            :ARG1 (s15i2 / implicit-predicate
                :ARG1 (s15x3 / 校服))
            :aspect habitual)
        :temporal (s15x6 / 过去)
        :aspect habitual)
    :op2 (s15x7 / 令-01
        :ARG0 s15x2
        :ARG1 (s15x5 / 学生)
        :ARG2 (s15x8 / 保暖-01
            :place (s15x11 / 天气
                :mod (s15x12 / 寒
                    :extent (s15x9 / 严)))
            :polarity -
            :aspect performance)
        :aspect habitual))

# ::snt 16
# sentence level graph:
(s16x / 提醒-01
    :ARG0 (s16x2 / 部门
        :mod (s16x3 / 教育))
    :ARG1 (s16x12 / 安排-01
        :ARG0 (s16x5 / 学校)
        :mod (s16h / have-manner-91
            :op1 (s16i2 / identity-91
                :ARG1 (s16x9 / 安全-01
                    :ARG0-of (s16x13 / 学生)
                    :aspect state)
                :ARG2 (s16x14 / 任务
                    :extent (s16x15 / 首要))
                :aspect state)
            :aspect habitual)
        :aspect activity)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 下达-01
    :ARG0 (s17x2 / 教育局
        :place (s17l / 泉州))
    :ARG1 (s17x3 / 通知
        :content (s17x4 / 禁止-01
            :ARG1 (s17x5 / 强迫-01
                :ARG0 (s17x6 / 校方)
                :ARG1 (s17x7 / 学生
                    :ARG0-of (s17x8 / 穿-01
                        :ARG1 (s17x9 / 校服)
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :mod (s17x10 / 也)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 建议-01
    :ARG0 (s18x2 / 专家)
    :ARG1 (s18a / and
        :op1 (s18x3 / 延后-01
            :ARG0 (s18x7 / 学校)
            :ARG1 (s18x4 / 日期
                :mod (s18x5 / 返校))
            :manner (s18x6 / 适度)
            :aspect performance)
        :op2 (s18x8 / 安排-01
            :ARG0 s18x7
            :ARG1 (s18x9 / 返校
                :mod (s18x10 / 分批))
            :aspect performance))
    :purpose (s18x11 / 适应-01
        :ARG0 (s18x12 / 学生)
        :beneficiary s18x12
        :aspect habitual)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1x :before s1x10)
        (document-creation-time :before s1x)
        (s1x :overlap s1x6)
        (s2x21 :after s2x15)
        (s2x :depends-on s2x14)
        (s2x15 :depends-on s2x10)
        (s1x :depends-on s3x)
        (s3x :overlap s3x6)
        (document-creation-time :before s4x)
        (s4x :after s4x19)
        (s4x :overlap s4x16)
        (s4x7 :after s4x14)
        (s4x7 :after s4x12)
        (s4x14 :after s4x15)
        (s2a :depends-on s5b)
        (s5b :depends-on s5x18)
        (s5x18 :depends-on s5x19)
        (s5b :depends-on s5x6)
        (s5x6 :overlap s5x8)
        (s5x14 :before s5x9)
        (s5x9 :depends-on s5x10)
        (s5x10 :contained s5x12)
        (s2a :depends-on s6x14)
        (s6x14 :depends-on s6x17)
        (s6x14 :before s6x9)
        (s6x9 :depends-on s6x)
        (s6x :depends-on s6x18)
        (s2a :after s8x)
        (s8x :depends-on s8x4)
        (s8x4 :depends-on s8x6)
        (s2a :after s9x)
        (document-creation-time :before s9x)
        (s9x19 :depends-on s9x20)
        (s9x20 :overlap s9a4)
        (s9a4 :depends-on s9x7)
        (s9a4 :depends-on s9x8)
        (s1x :after s10x)
        (s10x :before s10x15)
        (s10x15 :after s10x4)
        (s10x4 :depends-on s10x13)
        (document-creation-time :before s12a)
        (s12x :depends-on s12x13)
        (s12x8 :overlap s12x17)
        (s12x :depends-on s12x3)
        (s12x3 :after s12x8)
        (s12x8 :depends-on s12x10)
        (s12x10 :depends-on s12x11)
        (s12x3 :after s12x17)
        (s12x17 :after s12x7)
        (s12a :overlap s13x9)
        (s13x9 :depends-on s13x4)
        (s13x4 :depends-on s13x6)
        (s13x6 :depends-on s13x7)
        (document-creation-time :before s14x)
        (s14x :overlap s14x16)
        (s14x16 :before s14x5)
        (s14x16 :after s14x17)
        (s14x17 :depends-on s14x10)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x7)
        (s15x7 :depends-on s15x8)
        (document-creation-time :before s16x)
        (s16x :after s16x12)
        (s16x12 :depends-on s16h)
        (document-creation-time :before s17x)
        (s17x :depends-on s17x4)
        (s17x4 :depends-on s17x5)
        (s17x5 :depends-on s17x8)
        (s16x :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :depends-on s18x3)
        (s18x :depends-on s18x8)
        (s18x :after s18x11))
    :modal ((author :full-affirmative s1x6)
        (author :full-affirmative s1x4)
        (root :modal author)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x10)
        (author :full-affirmative s2x15)
        (root :modal author)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x14)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x19)
        (author :full-affirmative s4x16)
        (author :full-negative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x21)
        (author :full-negative s5x18)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (author :full-affirmative s5x12)
        (author :full-affirmative s5x10)
        (author :full-affirmative s5x14)
        (author :full-negative s5x18)
        (root :modal author)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x14)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x18)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x9)
        (root :modal author)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-negative s8x4)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s9x19)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s9x20)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x5)
        (author :full-affirmative s9x20)
        (root :modal author)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x20)
        (author :full-affirmative s11x21)
        (author :full-affirmative s11h)
        (author :full-affirmative s11x17)
        (author :full-affirmative s11x15)
        (author :full-affirmative s11x24)
        (author :full-affirmative s11x24)
        (root :modal author)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x14)
        (author :full-negative s12x13)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x22)
        (author :full-affirmative s12x12)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x6)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (author :full-negative s13x6)
        (root :modal author)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x5)
        (author :full-negative s13x8)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x4)
        (author :full-affirmative s14x17)
        (root :modal author)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x16)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x10)
        (root :modal author)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x7)
        (root :modal author)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16i2)
        (author :full-affirmative s16h)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x8)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x))
    :coref ((s1x :same-entity s3x8)
        (s6x6 :subset-of s6x2)
        (s11x8 :same-entity s11i2)
        (s12x9 :same-entity s12x19)))

### Differences between run 1 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 :op1 袭击-01; 袭击-01 :ARG1 寒潮 ... (4 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :ARG0 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; 袭击-01 :temporal 随着; 随着 :op1 带来-01; and :op2 下跌-02; 下跌-02; 下跌-02 :ARG0 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市" ... (9 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and :op1 强制-01; 穿-01 :aspect state; 强制-01 :force 寒潮; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 返校-01 :aspect performance; 学生 :unit 次; 次; 次 :ord 首 ... (2 more)
  you have, the gold does not: and :op1 面对-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 环境 :mod 严寒; 严寒; 面对-01 :aspect performance; 引发-01 :ARG0 强制-01; 学生; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :op1 寒潮; 穿-01 :aspect performance ... (1 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :temporal 今年; 温 :mod 低; 低; 低 :degree 最; 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :ARG1 and; and; and :op1 province; and :op2 city; and :op3 等; 等; 温 :mod 最低; 最低; 迎来-01 :temporal 今年; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地 :quant 多; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and ... (5 more)
  you have, the gold does not: and :op1 面对-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 返校-01 :place 天气; 面对-01 :aspect performance; and :op2 发出-01; 部门 :possessor 地; 地 :mod 多; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG2 要求-02; 要求-02 :ARG0 部门; 要求-02 :ARG2 强迫-01 ... (12 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91 :ARG1 and; 小学 :mod 部分; 强制-01 :ARG1 穿-01; and :op2 提供-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :mod 中学生; 投诉-01 :ARG1 强制-01 ... (10 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG1 校服; 强制-01 :ARG2 穿-01; 穿-01 :manner 外; 外; 穿-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 提供-01; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance ... (16 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 酷似-01; 酷似-01 :ARG0 学生; 学生 :quant 许多; 许多 ... (4 more)
  you have, the gold does not: and; and :op1 发-01; and :op2 表示-01; 表示-01 :ARG0 学生; 表示-01 :ARG1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 穿-01; 穿-01; 穿-01 :ARG1 外套; 穿-01 :manner 外; 穿-01 :aspect state; 要求-02 :aspect performance; 表示-01 :aspect performance ... (7 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温; 温 :place city; 温 :temporal 冬至; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C" ... (2 more)
  you have, the gold does not: weather-91; weather-91 :ARG1 city; weather-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C ... (2 more)
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; 强调-01 :ARG0 government-organization; government-organization; government-organization :name name ... (3 more)
  you have, the gold does not: 教育局 :place city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :polarity -; 强制-01 :mod 不要; 不要; 强制-01 :ARG0 教育局; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :temporal 返校-01; 返校-01 :ARG0 学生 ... (3 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制; 要求-02 :polarity -; and-but :op2 促进-01 ... (13 more)
  you have, the gold does not: 回应-01 :ARG1 情况; 情况 :mod 此; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :mod 要; 要; 重视-01 :aspect state; and :op2 instead-of-91; instead-of-91; instead-of-91 :ARG1 促进-01; 促进-01 :ARG1 做-01; 做-01; 做-01 :ARG0 学生 ... (11 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首 ... (5 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-01; 壮观-01; 壮观-01 :ARG1 下跌-02; 下跌-02; 下跌-02 :ARG0 气温; 气温 :possessor 地区; 地区 :mod 南方; 下跌-02 :mod 幅度; 下跌-02 :temporal 今年; 下跌-02 :aspect performance; 壮观-01 :aspect state; and :op2 感冒-01 ... (6 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; and :op2 着重-01; 着重-01; 着重-01 :ARG0 implicit-argument; implicit-argument; 着重-01 :ARG2 安全 ... (3 more)
  you have, the gold does not: 影响-01 :ARG0 强制-01; 影响-01 :aspect habitual; 指引-01 :ARG2 至上-01; 至上-01; 至上-01 :ARG1 生命; 生命; and :op3 着重-00; 着重-00; 着重-00 :ARG0 部门; 着重-00 :ARG1 体验-01; 体验-01 :ARG1 安全; 体验-01 :aspect performance; 着重-00 :aspect performance
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; and; 提醒-01 :ARG2 提醒-01; 注意-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :aspect state; 注意-01 :aspect activity; 返校-01 :ARG0 implicit-argument; implicit-argument; 通知-01 :aspect activity; and :op2 要求-01; 要求-01; 要求-01 :ARG0 教育局; 要求-01 :ARG1 穿-01 ... (19 more)
  you have, the gold does not: 返校-01 :ARG0 学生; 返校-01 :aspect performance; 通知-01 :aspect performance; and :op2 instead-of-91; instead-of-91; instead-of-91 :ARG1 提醒-01; 提醒-01 :ARG2 注意-01; 注意-01 :ARG1 保暖-00; 保暖-00; 保暖-00 :ARG1 学生; 提醒-01 :mod 应; 应; instead-of-91 :ARG2 强制-01; 强制-01 ... (14 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期; 呼吁-01 :mod 同样; 呼吁-01 :aspect performance
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :mod 可以; 可以; 穿-01 :temporal 近期; 穿-01 :aspect performance; 呼吁-02 :mod 同样; 呼吁-02 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 降温-01 :aspect performance; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual; 异常-01 :temporal 年; 年 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 降温-01 :temporal 今年; 今年; and :op2 感冒-01; 感冒-01 :ARG0 学生; 体验-01 :ARG0 学生; 体验-01 :aspect performance; 学生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 批; 感冒-01 :mod 容易 ... (3 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 习惯-01; 习惯-01 :ARG0 中学; 习惯-01 :ARG1 强制-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :temporal 过去; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 令-01 :ARG2 保暖-01; 保暖-01 ... (8 more)
  you have, the gold does not: 令-01 :ARG0 强制-01; 强制-01 :ARG0 中学; 强制-01 :ARG2 穿-01; 穿-01; 穿-01 :ARG1 校服; 穿-01 :aspect habitual; 强制-01 :temporal 过去; 令-01 :ARG2 保暖-00; 保暖-00; 保暖-00 :ARG1 学生; 保暖-00 :place 天气; 天气 :mod 严寒; 严寒; 保暖-00 :mod 难以 ... (2 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 作为-02; 作为-02; 作为-02 :ARG0 学校; 作为-02 :ARG1 任务; 任务 :mod 首要; 作为-02 :ARG2 安全; 安全; 安全 :possessor 学生; 作为-02 :temporal 下; 下; 下 :op1 安排-01; 安排-01 :aspect performance; 作为-02 :mod 应 ... (2 more)
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance; 禁止-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 教育局 :place city; city; city :name name; name; name :op1 "泉州"; and :op2 禁止-01; 禁止-01 :ARG0 教育局; 强迫-01 :ARG2 穿-01; 穿-01 :aspect habitual; 强迫-01 :aspect habitual; 禁止-01 :aspect habitual; and :op3 保障-01 ... (28 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :manner 适度; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; 延后-01 :mod 适度; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :mod 分批; and :op2 有利于-01; 有利于-01 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-negative 强迫-01(s4)); (author :full-affirmative 要求-02(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)) ... (111 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 下跌-02(s1)); (袭击-01(s1) :overlap 打破-01(s1)); (当日(s1) :contained 袭击-01(s1)); (author :full-affirmative 下跌-02(s1)); (袭击-01(s1) :after 引发-01(s2)); (今年(s3) :overlap 迎来-01(s3)); (引发-01(s2) :after 迎来-01(s3)); (迎来-01(s3) :after 发出-01(s4)); (author :partial-affirmative 提醒-01(s4)); (author :partial-affirmative 要求-02(s4)); (author :partial-negative 强迫-01(s4)); (author :full-affirmative 穿-01(s4)); (学生(s2) :same-entity 学生(s4)); (发出-01(s4) :after 提供-01(s5)); (author :full-affirmative 强制-01(s5)); (author :full-affirmative 穿-01(s5)); (author :full-affirmative 难-01(s5)); (提供-01(s5) :after 表示-01(s6)); (author :partial-affirmative 要求-02(s6)); (author :full-affirmative 穿-01(s6)); (author :full-affirmative resemble-91(s6)); (冬至(s7) :contained weather-91(s7)); (表示-01(s6) :after weather-91(s7)); (author :full-affirmative weather-91(s7)); (weather-91(s7) :after 强调-01(s8)); (author :full-negative 强制-01(s8)); (强调-01(s8) :after 回应-01(s9)) ... (44 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 :op1 袭击-01; 袭击-01 :ARG1 寒潮 ... (3 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 袭击-01 :ARG1 province; 袭击-01 :temporal 随着; 随着 :op1 带来-01; 带来-01 :ARG0 当日; 当日 :mod 冬至; and :op2 打破-01; 打破-01 :ARG0 下跌-01; 下跌-01; 下跌-01 :aspect performance; 下跌-01 :ARG0 气温; 气温 :possessor city ... (8 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :aspect performance; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; and :condition 面对-01; 返校-01 :ARG0 学生; 返校-01; 返校-01 :place 环境; 环境 :mod 寒; 寒; 寒 :extent 严 ... (7 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 强制-01 :aspect habitual; 穿-01 :aspect habitual; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :op1 寒潮; 关注-01 :mod 广泛; 引发-01 :temporal 面对-01; 面对-01 :aspect performance; 学生; 返校-00 :ARG0 学生; 返校-00; 返校-00 :aspect performance ... (6 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低; 低 :degree 最; 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :ARG1 and; and; and :op1 province; and :op2 city; and :op3 等; 等; 温 :mod 最低; 最低; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地 :quant 多; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :ARG0 学生; 返校-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity ... (7 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :aspect performance; 返校-00 :ARG0 学生; 返校-00; 返校-00 :aspect performance; 返校-00 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 返校-00 :place 天气; and :op2 发出-01; 部门 :place 地; 地 :mod 多; 发出-01 :ARG1 提醒-01; 提醒-01 ... (15 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 强制-01 :ARG1 穿-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; but-91 :ARG2 投诉-01; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01; 穿-01 :ARG1 外套 ... (8 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :aspect habitual; 穿-01 :manner 外; 外; 提供-01 :aspect performance; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; but-91 :ARG2 and; and; and :op1 投诉-01 ... (14 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01; 发-01 :ARG0 学生; 发-01 :ARG1 视频; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :aspect state; 酷似-01 :cause 要求-01; 酷似-01 :ARG0 学生; 酷似-01 :ARG1 人; 要求-01 :aspect process; 表示-01 :aspect process ... (1 more)
  you have, the gold does not: 表示-01 :aspect performance; 表示-01 :ARG0 学生; 表示-01 :manner 发-02; 发-02; 发-02 :aspect performance; 发-02 :ARG0 学生; 发-02 :ARG1 视频; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :aspect habitual; 要求-02 :quote 表示-01; 要求-02 :ARG0 学校 ... (6 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温; 温 :place city; 温 :temporal 冬至; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C" ... (2 more)
  you have, the gold does not: have-mod-91; have-mod-91 :aspect state; have-mod-91 :ARG1 city; have-mod-91 :ARG2 between; between; between :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; between :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C ... (2 more)
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :purpose 返校-01; 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制 ... (3 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :aspect habitual; 强制-01 :polarity -; 强制-01 :ARG0 government-organization; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 返校-00; 返校-00; 返校-00 :aspect habitual; 返校-00 :ARG0 学生
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服 ... (16 more)
  you have, the gold does not: 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :reason 情况; 情况 :mod 此; 回应-01 :ARG1 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :mod 要; 要; and :op2 but-91; but-91 ... (15 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01; 易-01 :aspect state
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 下跌-01 :ARG0 气温; 气温 :possessor 地区; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 幅度 :mod 壮观; and :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :mod 易; 易
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; and :op2 着重-01 ... (7 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :aspect habitual; 影响-01 :mod 或; 或; 影响-01 :ARG0 强制-01; 指引-01 :ARG2 至上-01; 至上-01; 至上-01 :aspect state; 至上-01 :ARG1 生命; 生命; and :op3 着重-00; 着重-00; 着重-00 :aspect performance; 着重-00 :ARG0 部门 ... (3 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :aspect state; 注意-01 :aspect activity ... (35 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :quote 表示-01; 提醒-01 :ARG0 government-organization; 通知-01 :aspect performance; 通知-01 :quote 表示-01; 通知-01 :ARG1 返校-00; 返校-00; 返校-00 :aspect performance; 返校-00 :quote 表示-01; and :op2 提醒-01; 提醒-01 :aspect performance ... (39 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期
  you have, the gold does not: 呼吁-01 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :mod 可以; 可以; 穿-01 :temporal 近期; 穿-01 :ARG2 上课-01; 上课-01; 上课-01 :aspect habitual; 上课-01 :ARG0 学生
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 速度 :mod 降温-01; 降温-01 :ARG0 地区; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 容易-01 :aspect habitual; 异常-01 :temporal 年 ... (3 more)
  you have, the gold does not: 指出-01 :aspect performance; 指出-01 :ARG1 and; and; and :op1 降温-01; 降温-01 :ARG1 地区; 降温-01 :temporal 今年; 今年; 降温-01 :manner 速度; and :op2 感冒-01; 感冒-01 :ARG0 学生; 体验-01 :ARG0 学生; 体验-01 :aspect performance; 学生 :ord ordinal-entity; ordinal-entity ... (3 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 保暖-01; 保暖-01 :place 天气; 天气 :mod 寒; 寒 ... (5 more)
  you have, the gold does not: 令-02; 令-02 :aspect state; 令-02 :mod 或; 或; 令-02 :ARG0 习惯-01; 强制-01 :ARG1 校服; 令-02 :ARG1 学生; 令-02 :ARG2 难-01; 难-01; 难-01 :aspect state; 难-01 :ARG1 保暖-00; 保暖-00; 保暖-00 :aspect performance; 保暖-00 :ARG1 学生 ... (3 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 为-02; 为-02; 为-02 :aspect state; 为-02 :mod 应; 应; 为-02 :ARG0 安全; 安全; 安全 :possessor 学生; 为-02 :ARG1 任务; 任务 :mod 首要; 为-02 :place 下; 下; 下 :op1 安排-01; 安排-01 :aspect performance
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance; 禁止-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; 禁止-01 :ARG0 通知; 禁止-01 :aspect habitual; 强迫-01 :aspect habitual; 强迫-01 :ARG2 穿-01; 穿-01 :aspect habitual; and :op2 保障-01 ... (31 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :manner 适度; 延后-01 :aspect performance; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 延后-01 :aspect process; 延后-01 :mod 适度; 日期 :mod 返校-00; 返校-00; 返校-00 :aspect performance; or :op2 安排-01; 安排-01 :aspect process; 安排-01 :ARG1 返校-00; 返校-00; 返校-00 :aspect process ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 返校-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)); (author :full-negative 强迫-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)) ... (107 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (袭击-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 下跌-01(s1)); (袭击-01(s1) :after 引发-01(s2)); (author :full-affirmative 返校-00(s2)); (引发-01(s2) :after 迎来-01(s3)); (city(s1) :same-entity city(s3)); (迎来-01(s3) :after 发出-01(s4)); (author :full-affirmative 返校-00(s4)); (author :full-affirmative 提醒-01(s4)); (author :full-affirmative 强迫-01(s4)); (author :full-affirmative 穿-01(s4)); (发出-01(s4) :after 提供-01(s5)); (author :full-affirmative 强制-01(s5)); (author :partial-affirmative 穿-01(s5)); (author :full-affirmative 难-01(s5)); (author :full-affirmative 保暖-00(s5)); (提供-01(s5) :after 表示-01(s6)); (author :full-affirmative 发-02(s6)); (author :full-affirmative 要求-02(s6)); (表示-01(s6) :after have-mod-91(s7)); (author :full-affirmative have-mod-91(s7)); (city(s3) :same-entity city(s7)); (have-mod-91(s7) :after 强调-01(s8)); (author :full-negative 强制-01(s8)); (author :full-affirmative 返校-00(s8)); (强调-01(s8) :after 回应-01(s9)) ... (47 more)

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
