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
- Write every graph INDENTED, one role per line, never a whole graph on one line. Run 2 of t0013 and run 2 of t0014 wrote one-line graphs and left dozens of nodes bare: (里氏), (该), (同性), (某些), (identity-91 …), (have-org-role-91 …), (include-91 …), (达到-01 …). The runs that wrote indented graphs almost never did. Coref triples use only variables copied from the graphs: never invented ones such as s3tn-ref.
- A verb PropBank lacks, and that cannot be split into verbs it has, still takes -01 in the gold, never -00: 停驶-01, 失联-01, 移除-01, 外宿-01. PropBank verbs seen as -00 in the runs: 返校-01, 保暖-01 (ARG0 the thing that keeps warm), 收礼-01, 着重-01, 避寒-01, 半倒-01 (one predicate; never 倒-01 :mod 半).
- 婚姻 (只能) 是 一 男 一 女 之间 / 视 婚姻 为 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant (一)) :op2 (女 :quant (一)))) :ARG2 (婚姻)), with 只能 as :mod. Never identity-91 here.
- 强制 要求 X / 不 强制 要求 校服 → (要求-01 :ARG1 X :manner (强制) :polarity -). 强制 is 强制-01 only when it is the only verb (强制 学生 穿 校服, 强制 校服).
- A city's bureau or department is a plain noun with its place: 广州 市 教育局 → (教育局 :place (city :name (name :op1 "广州" :op2 "市"))); 泉州 教育局, 教育 部门 likewise. Never a named government-organization. 全 台 → (region :name (name :op1 "全" :op2 "台")). More token splits: 保暖服 → (服 :mod (保暖)); 热饮 → (饮 :mod (热)).
- News reports (not narrated plots): give the main event of EVERY sentence its own (document-creation-time :before e), and chain only events inside the same sentence. Do not chain main events across sentences (s1 :after s2 …): the t0013 and t0015 golds have none of these chains.
- In news reports, events under 要求 / 提醒 / 应 / 宜 / 可以 get (author :full-affirmative e), or :full-negative when the event carries :polarity -. Never partial- or neutral- for them (t0015 gold).

## Edits so far (most recent last)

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
- applied add: One-line graphs in t0013/t0014 run 2 lost most nodes as bare
- applied add: Runs wrote -00 for ten verbs; gold wrote -01 for all
- applied modify: t0014/t0015 gold wrote :condition 情况 and :force, never a 下 node, for abstract 下
- applied add: t0014 gold used exist-91 twice; both runs wrote identity-91
- applied add: t0015 gold wrote 要求 :manner 强制 three times; runs wrote 强制-01
- applied add: Run 2 named the bureaus; gold kept them plain; 全台 and 保暖服 forms
- applied add: Runs chained sentences; gold anchored each main event to DCT
- applied add: Run 1 of t0015 used partial/neutral values; gold used full
- applied modify: t0014 gold used have-example-91 :ARG2 for 例如; both runs wrote implicit-argument

The practice material is given to you in 11 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 8 (zh-t0016)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年 一 遇 ” 。
2	受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。
3	邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 。
4	香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。
5	气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。
6	政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在 暴雨 中 受伤 送院 ， 四人 情况 严重 。
7	天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。
8	一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深圳 开往 多 地 的 列车 要 停驶 。
9	8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。
10	深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。
11	港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多区 水浸 似乎 和 排洪 没有 直接 关系 。
12	港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。
13	政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 我们 无法 如 应对 之前 的 台风 苏拉 般 大幅 提早 预告 。”
14	政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排 ， 直至 早上 七时 许 才 另发 指引 指 不 应 要求 必要 人员 外 的 雇员 返回 工作 地点 。 当局 解释 指引 是 “ 补充 资料 ” ， 又 指 机制 行之有效 ， 没有 正面 回应 为何 不 在 启动 极端 情况 时 一并 作出 要求 。
15	使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 都 知道 下 暴雨 ， 所以 没有 必要 用 紧急 短讯 系统 发信 告知 市民 如此 明显 的 情况 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 重创-01
        :ARG0 (s1r / 暴雨)
        :ARG1 (s1h / and
            :op1 (s1hk / city
                :name (s1hkn / name :op1 "香港"))
            :op2 (s1sz / city
                :name (s1szn / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1ch / 出现-01
        :ARG0 (s1d / 地
            :mod (s1dm / 多))
        :ARG1 (s1o / and
            :op1 (s1sj / 浸-01
                :ARG2 (s1sh / 水)
                :aspect process)
            :op2 (s1qx / 倾泻-01
                :ARG1 (s1sn / 山泥)))
        :aspect performance)
    :op3 (s1q / 启动-01
        :ARG0 s1hk
        :ARG1 (s1jq / 情况
            :mod (s1j / 极端)
            :duration (s1t / temporal-quantity
                :quant 16
                :unit (s1u / 小时)))
        :aspect performance)
    :op4 (s1g / 形容-03
        :ARG0 (s1dg / 当局)
        :ARG1 (s1yj / 雨势)
        :ARG2 (s1yu / 遇-01
            :aspect habitual
            :frequency (s1rt / rate-entity-91
                :ARG1 1
                :ARG3 (s1tq / temporal-quantity
                    :quant 500
                    :unit (s1nn / 年))))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / 降-03
        :ARG1 (s2r / 暴雨)
        :place (s2q / 区
            :mod (s2ge / 各)
            :part-of (s2hk / city
                :name (s2hkn / name :op1 "香港")))
        :temporal (s2qi / 起
            :op1 (s2d / date-entity
                :day 7))
        :mod (s2pu / 普遍)
        :cause (s2y / 影响-01
            :ARG0 (s2yb / 云带
                :possessor (s2fb / natural-disaster
                    :name (s2fbn / name :op1 "风暴" :op2 "海葵"))
                :mod (s2yc / 残留))
            :aspect performance)
        :aspect activity)
    :op2 (s2ch / 涌入-01
        :ARG0 (s2fl / 洪水)
        :ARG1 (s2an / and
            :op1 (s2ht / 大堂
                :possessor (s2zd / station
                    :name (s2zdn / name :op1 "黄大仙" :op2 "站")
                    :possessor (s2gt / company
                        :name (s2gtn / name :op1 "港铁"))))
            :op2 (s2yt / 月台
                :possessor s2zd))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3c / identity-91
        :ARG1 (s3zx / building
            :name (s3zxn / name :op1 "黄大仙" :op2 "中心")
            :mod (s3lj / 邻近))
        :ARG2 (s3hz / 重灾区
            :mod (s3l / 另)
            :quant 1
            :unit (s3g / 个))
        :aspect state)
    :op2 (s3d / 淹没-01
        :ARG1 (s3ct / 餐厅
            :place (s3dc / 底层
                :mod (s3dx / 地下)))
        :temporal (s3dd / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3fl / 洪水)
        :ARG1 (s3tj / 电梯
            :mod (s3fs / 扶手))
        :aspect activity)
    :op4 (s3fp / 漂浮-01
        :ARG0 (s3zw / 杂物
            :ARG2-of (s3inc / include-91
                :ARG1 (s3and / and
                    :op1 (s3zy / 桌椅)
                    :op2 (s3dy / 等))))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 暂停-01
        :ARG1 (s4sv / 服务
            :mod (s4bu / and
                :op1 (s4bs / 巴士)
                :op2 (s4tr / 电车))
            :quant (s4all / 所有)
            :mod (s4jh / 几乎))
        :mod (s4ad / 都)
        :duration (s4dur / temporal-quantity
            :quant (s4sh / 数)
            :unit (s4xs / 小时))
        :aspect performance)
    :op2 (s4hf / 恢复-01
        :ARG0 s4sv
        :temporal (s4zz / 直至
            :op1 (s4xa / date-entity
                :dayperiod (s4xw / 下午)))
        :aspect performance)
    :op3 (s4xu / 需要-02
        :ARG1 (s4mt / 站点
            :quant (s4dq / 多)
            :unit (s4gg / 个)
            :possessor (s4mtr / company
                :name (s4mtrn / name :op1 "港铁")))
        :ARG2 (s4cl / 关闭-01
            :ARG1 s4mt
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5b / 发出-01
        :ARG0 (s5tw / government-organization
            :name (s5twn / name :op1 "天文台")
            :mod (s5qx / 气象))
        :ARG1 (s5sg / and
            :op1 (s5s1 / 信号
                :mod (s5w1 / 暴雨)
                :mod (s5y1 / 黄色))
            :op2 (s5s2 / 信号
                :mod (s5w2 / 暴雨)
                :mod (s5r2 / 红色))
            :op3 (s5s3 / 信号
                :mod (s5w3 / 暴雨)
                :mod (s5b3 / 黑色)
                :ARG1-of (s5hd / have-degree-91
                    :ARG2 (s5g3 / 高)
                    :ARG3 (s5zz / 最))))
        :temporal (s5i / 内
            :op1 (s5t2 / temporal-quantity
                :quant 2
                :unit (s5h / 小时)))
        :mod (s5xl / 相继)
        :aspect performance)
    :op2 (s5mv / 维持-01
        :ARG1 (s5hy / 黑雨)
        :duration (s5ch / 超过
            :op1 (s5t16 / temporal-quantity
                :quant 16
                :unit (s5h2 / 小时)))
        :mod (s5yk / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6q / 启动-01
        :ARG0 (s6gov / government-organization
            :name (s6gn / name :op1 "政府"))
        :ARG1 (s6qj / 情况
            :mod (s6ji / 极端))
        :mod (s6yy / 又)
        :ord (s6ord / ordinal-entity
            :value 1)
        :aspect performance)
    :op2 (s6tk / 停课-01
        :ARG0 (s6xx / 学校
            :place (s6gang / 港
                :mod (s6qa / 全)))
        :aspect performance)
    :op3 (s6xq / 需要-02
        :polarity -
        :ARG0 (s6sh / 上班族
            :quant (s6dp / 大部分))
        :ARG2 (s6sg / 上班-01
            :ARG0 s6sh
            :aspect performance)
        :aspect state)
    :op4 (s6zh / 指-02
        :ARG0 (s6yl / organization
            :name (s6yln / name :op1 "医管局")
            :mod (s6pub / 公立)
            :mod (s6med / 医疗))
        :ARG1 (s6ct / and
            :op1 (s6sy / 受伤-01
                :ARG0 (s6ren / 人
                    :quant 110)
                :place (s6zh2 / 中
                    :op1 (s6bl / 暴雨))
                :temporal (s6dd / date-entity
                    :weekday (s6wd / 星期五)
                    :dayperiod (s6dp2 / 下午))
                :quote s6zh
                :aspect performance)
            :op2 (s6sy2 / 送-01
                :ARG1 s6ren
                :goal (s6hos / 医院)
                :quote s6zh
                :aspect performance)
            :op3 (s6yan / 严重-01
                :ARG1 (s6qing / 情况
                    :possessor (s6four / 人
                        :quant (s6sf / 四)))
                :quote s6zh
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7lu / 录得-01
        :ARG0 (s7t / government-organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / 雨量
            :quant 158.1
            :unit (s7mm / 毫米)
            :ARG1-of (s7ra / rate-entity-91
                :ARG2 (s7hr / temporal-quantity
                    :quant 1
                    :unit (s7xs / 小时))))
        :temporal (s7bt / between
            :op1 (s7dd / date-entity
                :weekday (s7wd / 星期四)
                :dayperiod (s7wan / 晚)
                :time (s7h23 / h23m00))
            :op2 (s7mid / 午夜))
        :aspect performance)
    :op2 (s7cx / 创下-01
        :ARG0 s7r
        :ARG1 (s7jl / 纪录
            :quant (s7you / 有)
            :mod (s7zg / 最高)
            :range (s7yi / 以来
                :op1 (s7dy / date-entity
                    :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 影响-01
        :ARG0 (s8rain / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳")
            :mod (s8g / 隔
                :quant (s8y / 一)
                :unit (s8h / 河)))
        :mod (s8t / 同样)
        :aspect performance)
    :op2 (s8ex / 遭遇-01
        :ARG0 (s8ex2 / 出入口
            :possessor (s8stn / station
                :name (s8sn / name :op1 "深圳" :op2 "火车站")
                :place (s8lh / city-district
                    :name (s8lhn / name :op1 "罗湖"))))
        :ARG1 (s8sj / 浸-01
            :ARG2 (s8sh / 水)
            :aspect process)
        :mod (s8t2 / 同样)
        :aspect performance)
    :op3 (s8kn / 困-01
        :ARG1 (s8rn / 人
            :quant (s8ap / 约
                :op1 100))
        :ARG2 (s8nei / 内
            :op1 s8stn)
        :aspect performance)
    :op4 (s8tg / 停-01
        :ARG1 (s8lc / 列车
            :ARG0-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (s8di / 地
                    :mod (s8duo / 多))
                :aspect performance))
        :mod (s8yao / 要)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9c / 录得-01
        :ARG1 (s9rf / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米)
            :duration (s9tq / temporal-quantity
                :quant 12
                :unit (s9hr / 小时)))
        :temporal (s9d / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9cr / 创下-01
        :ARG0 s9rf
        :ARG1 (s9gao / 高
            :mod (s9xin / 新)
            :range (s9yi / 以来
                :op1 (s9jl / 纪录
                    :quant (s9yo / 有))))
        :place (s9dd / 地
            :mod (s9dang / 当地))
        :mod (s9tn / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city
            :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10c / 开始-01
            :ARG1 (s10p / 排洪-01
                :ARG0 s10sz
                :quote s10b
                :aspect performance)
            :mod (s10m / 会)
            :temporal (s10tt / date-entity
                :time (s10h / h00m15))
            :quote s10b
            :aspect performance)
        :temporal (s10wd / date-entity
            :weekday (s10wk / 星期五)
            :dayperiod (s10wn / 午夜))
        :aspect performance)
    :op2 (s10j / 加大-01
        :ARG0 s10sz
        :ARG1 (s10l / 流量
            :mod (s10pp / 排洪-01
                :ARG0 s10sz
                :aspect performance))
        :temporal (s10hh / 后
            :op1 (s10tq / temporal-quantity
                :quant 3
                :unit (s10hh2 / 小时)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11fy / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11gn / name :op1 "港府"))
        :ARG1 (s11pb / 排洪-01
            :temporal (s11z / date-entity
                :time (s11zh / h00m00))
            :aspect performance)
        :temporal (s11d / date-entity
            :day 7
            :time (s11h / h23m44))
        :aspect performance)
    :op2 (s11zh2 / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11tq / 提早-01
            :ARG1 (s11rc / 接获-01
                :ARG0 s11g
                :ARG1 (s11tg / 通知-01
                    :ARG0 (s11sz / city
                        :name (s11szn / name :op1 "深圳"))
                    :quote s11zh2
                    :aspect performance)
                :quote s11zh2
                :aspect performance)
            :ARG2 (s11mn / temporal-quantity
                :quant 45
                :unit (s11fn / 分钟))
            :quote s11zh2
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11g
        :ARG1 (s11bm / 部门
            :quant (s11ge / 各))
        :ARG2 (s11zb / 准备-01
            :ARG0 s11g
            :aspect performance)
        :aspect performance)
    :op4 (s11yo / 表示-01
        :ARG0 s11g
        :ARG1 (s11yy / 有-03
            :polarity -
            :mod (s11si / 似乎)
            :ARG0 (s11and / and
                :op1 (s11sj2 / 浸-01
                    :ARG2 (s11sh2 / 水)
                    :place (s11qu / 区
                        :mod (s11duo / 多))
                    :aspect process)
                :op2 (s11pl2 / 排洪-01
                    :aspect performance))
            :ARG1 (s11gx / 关系
                :mod (s11zz / 直接))
            :aspect state)
        :mod (s11you / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12g / government-organization
            :name (s12gn / name :op1 "港府"))
        :ARG1 (s12yj / 雨势
            :possessor (s12hk / city
                :name (s12hkn / name :op1 "香港")))
        :ARG2 (s12yu / 遇-01
            :aspect habitual
            :frequency (s12rt / rate-entity-91
                :ARG1 1
                :ARG3 (s12tq / temporal-quantity
                    :quant 500
                    :unit (s12nn / 年))))
        :aspect performance)
    :op2 (s12dg / 达到-01
        :ARG0 (s12gl / 概率
            :quant 0.002
            :source (s12jz / 记载
                :mod (s12gw / 过往)
                :topic (s12yl / 雨量)))
        :ARG1 (s12xs / 雨势
            :mod (s12ru / 如此))
        :frequency (s12mn / rate-entity-91
            :ARG1 1
            :ARG2 (s12yn / temporal-quantity
                :quant 1
                :unit (s12ny / 年)))
        :aspect performance)
    :op3 (s12nan / 难-01
        :ARG1 (s12ti / 提早-01
            :ARG0 s12g
            :ARG1 (s12yd / 应对-01
                :ARG0 s12g
                :ARG1 s12xs
                :aspect performance)
            :mod (s12dr / 大幅)
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13cgj / individual-person
        :name (s13cgn / name :op1 "陈国基")
        :ARG1-of (s13rl / have-org-role-91
            :ARG2 (s13go / government-organization
                :name (s13gn / name :op1 "政务司"))
            :ARG3 (s13sl / 司长)))
    :ARG1 (s13and / and
        :op1 (s13dd / 大-01
            :ARG1 (s13yj / 雨势)
            :topic (s13rain / 雨
                :mod (s13zhe / 这))
            :degree intensifier
            :aspect state
            :quote s13a)
        :op2 (s13ti / 提及-01
            :ARG0 (s13tg / 同事)
            :ARG1 (s13id / identity-91
                :ARG1 (s13it / thing
                    :refer-number singular
                    :refer-person 3rd)
                :ARG2 (s13yu / 遇-01
                    :aspect habitual
                    :frequency (s13rt / rate-entity-91
                        :ARG1 1
                        :ARG3 (s13tq2 / temporal-quantity
                            :quant 500
                            :unit (s13nn / 年)))
                    :quote s13a)
                :aspect state
                :quote s13a)
            :aspect performance
            :quote s13a)
        :op3 (s13and2 / and
            :op1 (s13da / 大-01
                :ARG1 (s13ra / 雨)
                :mod (s13you / 又)
                :aspect state
                :quote s13a)
            :op2 (s13tu / 突然-01
                :ARG1 s13ra
                :mod s13you
                :aspect state
                :quote s13a))
        :op4 (s13lo / 低-01
            :ARG1 (s13cd / 程度
                :ARG1-of (s13yc / 预测-01
                    :mod (s13ke / 可)
                    :ARG1 s13ra
                    :aspect performance
                    :quote s13a))
            :degree intensifier
            :aspect state
            :quote s13a)
        :op5 (s13hr / have-reason-91
            :ARG1 (s13tq3 / 提早-01
                :ARG0 (s13we / person
                    :refer-person 1st
                    :refer-number plural)
                :ARG1 (s13yg / 预告-01
                    :ARG0 s13we
                    :aspect performance
                    :quote s13a)
                :mod (s13wf / 无法)
                :mod (s13dr / 大幅)
                :manner (s13ys / 应对-01
                    :ARG0 s13we
                    :ARG1 (s13tf / natural-disaster
                        :name (s13tfn / name :op1 "台风" :op2 "苏拉")
                        :temporal (s13qi / 之前))
                    :aspect performance
                    :quote s13a)
                :aspect performance
                :quote s13a)
            :ARG2 s13lo)))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14q / 宣布-01
        :ARG0 (s14g / government-organization
            :name (s14gn / name :op1 "政府"))
        :ARG1 (s14st / 启动-01
            :ARG0 s14g
            :ARG1 (s14ds / 状况
                :mod (s14ji / 极端))
            :temporal (s14ts / date-entity
                :dayperiod (s14qc / 清晨)
                :time (s14h5 / h05m30))
            :aspect performance)
        :aspect performance)
    :op2 (s14bu / but-91
        :ARG1 (s14yq / 要求-02
            :ARG0 s14g
            :ARG1 (s14sc / 学校
                :quant (s14ss / 所有))
            :ARG2 (s14tk / 停课-01
                :ARG0 s14sc
                :aspect performance)
            :aspect performance)
        :ARG2 (s14hu / 呼吁-01
            :ARG0 s14g
            :ARG1 (s14em / 雇主)
            :ARG2 (s14rf / 参考-01
                :ARG0 s14em
                :ARG1 (s14tf2 / 情况
                    :mod (s14tu / 台风))
                :ARG2 (s14an / 安排-01
                    :ARG1 (s14wk / 工作
                        :mod (s14tx / 弹性))
                    :aspect performance)
                :mod (s14yao / 要)
                :aspect performance)
            :mod (s14zhi / 只)
            :aspect performance))
    :op3 (s14zh / 发出-01
        :ARG0 s14g
        :ARG1 (s14gy / 指引)
        :mod (s14lm / 另)
        :mod (s14cai / 才)
        :temporal (s14xa / 直至
            :op1 (s14ta / date-entity
                :dayperiod (s14zc / 早上)
                :time (s14h7 / h07m00)))
        :aspect performance)
    :op4 (s14zy / 指-02
        :ARG0 s14gy
        :ARG1 (s14nt / 要求-02
            :polarity -
            :ARG0 s14gy
            :ARG1 (s14yg / 雇员
                :mod (s14wai / 外
                    :op1 (s14bye / 人员
                        :mod (s14bi / 必要))))
            :ARG2 (s14fh / 返回-01
                :ARG0 s14yg
                :goal (s14dz / 地点
                    :mod (s14gz / 工作))
                :quote s14zy
                :aspect performance)
            :mod (s14yi / 应)
            :aspect state
            :quote s14zy)
        :aspect performance)
    :op5 (s14jd / 解释-01
        :ARG0 (s14dj / 当局)
        :ARG1 s14gy
        :ARG3 (s14sh / identity-91
            :ARG1 s14gy
            :ARG2 (s14zl / 资料
                :mod (s14bc / 补充)))
        :aspect performance)
    :op6 (s14yjj / 指-02
        :ARG0 s14dj
        :ARG1 (s14yx / 有效-01
            :ARG1 (s14jz / 机制)
            :aspect state)
        :mod (s14you / 又)
        :aspect performance)
    :op7 (s14hs / 回应-01
        :polarity -
        :ARG0 s14dj
        :ARG1 (s14uk / umr-unknown)
        :ARG2 (s14zz / 作出-01
            :polarity -
            :ARG0 s14g
            :ARG1 (s14yq2 / 要求-02
                :ARG0 s14g
                :aspect performance)
            :temporal s14st
            :reason (s14uk2 / umr-unknown)
            :aspect performance)
        :mod (s14zm / 正面)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15sh / 使用-01
        :polarity -
        :ARG1 (s15sys / 系统
            :mod (s15jj / 紧急)
            :mod (s15dx / 短讯)
            :ARG1-of (s15bu / 搭建-01
                :instrument (s15mo / monetary-quantity
                    :quant 150000000
                    :unit (s15gw / 港元))))
        :place (s15ze / 中
            :op1 (s15bl / 暴雨))
        :aspect performance)
    :op2 (s15sh2 / 说-01
        :ARG0 (s15xy / individual-person
            :name (s15xyn / name :op1 "卓永兴")
            :ARG1-of (s15lh / have-org-role-91
                :ARG2 (s15gg / government-organization
                    :name (s15ggn / name :op1 "政务司"))
                :ARG3 (s15sj / 司长
                    :mod (s15fu / 副))))
        :ARG1 (s15hr / have-reason-91
            :ARG1 (s15bi / 必要-01
                :polarity -
                :ARG1 (s15gao / 告知-01
                    :ARG2 (s15shim / 市民)
                    :ARG1 (s15qn / 情况
                        :mod (s15ru / 如此)
                        :ARG1-of (s15mx / 明显-01
                            :quote s15sh2))
                    :instrument s15sys
                    :manner (s15fx / 发信-01
                        :quote s15sh2)
                    :aspect performance
                    :quote s15sh2)
                :aspect state
                :quote s15sh2)
            :ARG2 (s15rz / 认为-01
                :ARG0 (s15wo / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15zz / 知道-01
                    :ARG0 (s15pub / 公众
                        :quant (s15suo / 所有)
                        :ARG1-of (s15qx / 清醒-01))
                    :ARG1 (s15yl / 降-03
                        :ARG1 (s15bao / 暴雨)
                        :aspect performance
                        :quote s15sh2)
                    :mod (s15du / 都)
                    :aspect state
                    :quote s15sh2)
                :aspect state
                :quote s15sh2))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (s1c :overlap s1ch)
               (s1c :overlap s1sj)
               (s1c :overlap s1qx)
               (s1c :overlap s1q)
               (s1q :overlap s1g)
               (present-reference :overlap s1yu)
               (document-creation-time :before s2d)
               (s2d :overlap s2c)
               (s2c :overlap s2y)
               (s2c :overlap s2ch)
               (document-creation-time :before s3dd)
               (s3dd :contained s3d)
               (s3d :overlap s3p)
               (s3d :overlap s3fp)
               (s3d :overlap s3c)
               (document-creation-time :before s4s)
               (s4s :overlap s4hf)
               (s4s :overlap s4xu)
               (s4xu :overlap s4cl)
               (document-creation-time :before s5b)
               (s5b :overlap s5mv)
               (document-creation-time :before s6dd)
               (s6dd :contained s6sy)
               (s6q :overlap s6tk)
               (s6q :overlap s6xq)
               (s6q :overlap s6zh)
               (s6xq :overlap s6sg)
               (s6zh :overlap s6sy2)
               (s6zh :overlap s6yan)
               (document-creation-time :before s7bt)
               (s7bt :contained s7lu)
               (s7lu :overlap s7cx)
               (document-creation-time :before s8c)
               (s8c :overlap s8ex)
               (s8c :overlap s8kn)
               (s8c :overlap s8tg)
               (s8c :overlap s8sj)
               (s8tg :overlap s8kw)
               (document-creation-time :before s9d)
               (s9d :contained s9c)
               (s9c :overlap s9cr)
               (document-creation-time :before s10wd)
               (s10wd :contained s10b)
               (s10b :overlap s10c)
               (s10c :overlap s10p)
               (s10c :overlap s10tt)
               (s10b :overlap s10j)
               (s10j :overlap s10pp)
               (document-creation-time :before s11d)
               (s11d :contained s11fy)
               (s11fy :overlap s11zh2)
               (s11fy :overlap s11pb)
               (s11zh2 :overlap s11lk)
               (s11zh2 :overlap s11yo)
               (s11zh2 :overlap s11tq)
               (s11tq :overlap s11rc)
               (s11lk :overlap s11zb)
               (s11yo :overlap s11yy)
               (s11yo :overlap s11pl2)
               (s11yo :overlap s11tg)
               (document-creation-time :before s12x)
               (s12x :overlap s12dg)
               (s12x :overlap s12nan)
               (s12nan :overlap s12ti)
               (s12ti :overlap s12yd)
               (document-creation-time :before s13a)
               (s13a :overlap s13dd)
               (s13a :overlap s13ti)
               (s13a :overlap s13lo)
               (s13a :overlap s13tq3)
               (s13a :overlap s13yg)
               (s13a :overlap s13ys)
               (s13a :overlap s13yc)
               (s13a :overlap s13da)
               (s13a :overlap s13tu)
               (document-creation-time :before s14ts)
               (s14ts :contained s14q)
               (document-creation-time :before s14ta)
               (s14ta :contained s14zh)
               (document-creation-time :before s14q)
               (s14q :overlap s14st)
               (s14q :overlap s14yq)
               (s14q :overlap s14tk)
               (s14q :overlap s14hu)
               (s14hu :overlap s14rf)
               (s14q :overlap s14zh)
               (s14q :overlap s14zy)
               (s14zy :overlap s14nt)
               (s14nt :overlap s14fh)
               (s14q :overlap s14jd)
               (s14q :overlap s14yjj)
               (s14yjj :overlap s14yx)
               (s14q :overlap s14hs)
               (s14hs :overlap s14zz)
               (s14zz :overlap s14yq2)
               (document-creation-time :before s15sh2)
               (s15sh2 :overlap s15sh)
               (s15sh2 :overlap s15bi)
               (s15sh2 :overlap s15gao)
               (s15gao :overlap s15fx)
               (s15sh2 :overlap s15rz)
               (s15rz :overlap s15zz)
               (s15zz :overlap s15yl)
               (s15sh :overlap s15bu)
               (s1c :after s2c)
               (s2c :after s3d)
               (s3d :after s4s)
               (s4s :after s5b)
               (s5b :after s6q)
               (s6q :after s7lu)
               (s7lu :after s8c)
               (s8c :after s9c)
               (s9c :after s10b)
               (s10b :after s11fy)
               (s11fy :after s12x)
               (s12x :after s13a)
               (s13a :after s14q)
               (s14q :after s15sh2))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1ch)
            (author :full-affirmative s1sj)
            (author :full-affirmative s1qx)
            (author :full-affirmative s1q)
            (author :full-affirmative s1g)
            (author :full-affirmative s1yu)
            (author :full-affirmative s2c)
            (author :full-affirmative s2y)
            (author :full-affirmative s2ch)
            (author :full-affirmative s3c)
            (author :full-affirmative s3d)
            (author :full-affirmative s3p)
            (author :full-affirmative s3fp)
            (author :full-affirmative s4s)
            (author :full-affirmative s4hf)
            (author :full-affirmative s4xu)
            (author :full-affirmative s4cl)
            (author :full-affirmative s5b)
            (author :full-affirmative s5mv)
            (author :full-affirmative s6q)
            (author :full-affirmative s6tk)
            (author :full-negative s6xq)
            (author :full-affirmative s6sg)
            (author :full-affirmative s6zh)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6sy2)
            (author :full-affirmative s6yan)
            (author :full-affirmative s7lu)
            (author :full-affirmative s7cx)
            (author :full-affirmative s8c)
            (author :full-affirmative s8ex)
            (author :full-affirmative s8kn)
            (author :full-affirmative s8tg)
            (author :full-affirmative s8kw)
            (author :full-affirmative s8sj)
            (author :full-affirmative s9c)
            (author :full-affirmative s9cr)
            (author :full-affirmative s10b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s10pp)
            (author :full-affirmative s11fy)
            (author :full-affirmative s11pb)
            (author :full-affirmative s11zh2)
            (author :full-affirmative s11tq)
            (author :full-affirmative s11rc)
            (author :full-affirmative s11tg)
            (author :full-affirmative s11lk)
            (author :full-affirmative s11zb)
            (author :full-affirmative s11yo)
            (author :full-negative s11yy)
            (author :full-affirmative s11pl2)
            (author :full-affirmative s12x)
            (author :full-affirmative s12dg)
            (author :full-affirmative s12yu)
            (author :full-affirmative s12nan)
            (author :full-affirmative s12ti)
            (author :full-affirmative s12yd)
            (author :full-affirmative s13a)
            (author :full-affirmative s13dd)
            (author :full-affirmative s13ti)
            (author :full-affirmative s13id)
            (author :full-affirmative s13yu)
            (author :full-affirmative s13da)
            (author :full-affirmative s13tu)
            (author :full-affirmative s13lo)
            (author :neutral-affirmative s13yc)
            (author :full-affirmative s13tq3)
            (author :full-affirmative s13yg)
            (author :full-affirmative s13ys)
            (author :full-affirmative s14q)
            (author :full-affirmative s14st)
            (author :full-affirmative s14yq)
            (author :full-affirmative s14tk)
            (author :full-affirmative s14hu)
            (author :full-affirmative s14rf)
            (author :full-affirmative s14zh)
            (author :full-affirmative s14zy)
            (author :full-negative s14nt)
            (author :full-affirmative s14fh)
            (author :full-affirmative s14jd)
            (author :full-affirmative s14yjj)
            (author :full-affirmative s14yx)
            (author :full-negative s14hs)
            (author :full-negative s14zz)
            (author :full-affirmative s14yq2)
            (author :full-negative s15sh)
            (author :full-affirmative s15sh2)
            (author :full-negative s15bi)
            (author :full-affirmative s15gao)
            (author :full-affirmative s15fx)
            (author :full-affirmative s15rz)
            (author :full-affirmative s15zz)
            (author :full-affirmative s15yl)
            (author :full-affirmative s15bu))
    :coref ((s1hk :same-entity s2hk)
            (s2hk :same-entity s12hk)
            (s1yj :same-entity s12yj)
            (s12yj :same-entity s13yj)
            (s13yj :same-entity s13it)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s1dg :same-entity s14dj)
            (s6gov :same-entity s11g)
            (s11g :same-entity s12g)
            (s12g :same-entity s14g)
            (s5tw :same-entity s7tn)
            (s2gt :same-entity s4mtr)
            (s6xx :same-entity s14sc)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1r / 重创-01
        :ARG0 (s1rain / 暴雨)
        :ARG1 (s1a2 / and
            :op1 (s1c / city
                :name (s1n / name
                    :op1 "香港"))
            :op2 (s1c2 / city
                :name (s1n2 / name
                    :op1 "深圳")))
        :aspect performance)
    :op2 (s1o / 出现-01
        :ARG0 (s1d / 地
            :mod (s1d2 / 多))
        :ARG1 (s1a3 / and
            :op1 (s1w / 浸-01
                :ARG2 (s1sh / 水)
                :aspect process)
            :op2 (s1pt / 倾泻-01
                :ARG1 (s1sn / 山泥)
                :aspect performance))
        :aspect performance)
    :op3 (s1q / 启动-01
        :ARG0 s1c
        :ARG1 (s1ql / 情况
            :mod (s1j / 极端))
        :duration (s1t / temporal-quantity
            :quant 16
            :unit (s1u / 小时))
        :aspect performance)
    :op4 (s1x / 形容-03
        :ARG0 (s1g / 当局)
        :ARG1 (s1yu / 雨势)
        :ARG2 (s1y / 遇-01
            :aspect habitual
            :frequency (s1f / rate-entity-91
                :ARG1 1
                :ARG3 (s1tq / temporal-quantity
                    :quant 500
                    :unit (s1ny / 年))))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2j / 降-03
        :ARG1 (s2rain / 暴雨)
        :place (s2q / 区
            :mod (s2z / 各)
            :part-of (s2c / city
                :name (s2n / name
                    :op1 "香港")))
        :temporal (s2b / 起
            :op1 (s2d / date-entity
                :day 7))
        :mod (s2p / 普遍)
        :cause (s2i / 影响-01
            :ARG0 (s2cl / 云带
                :ARG0-of (s2rs / 残留-01)
                :mod (s2st / natural-disaster
                    :name (s2sn / name
                        :op1 "风暴"
                        :op2 "海葵"))))
        :aspect performance)
    :op2 (s2k / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2ag / and
            :op1 (s2t / 大堂
                :part-of (s2sta / station
                    :name (s2sn2 / name
                        :op1 "黄大仙"
                        :op2 "站")
                    :possessor (s2co / company
                        :name (s2cn / name
                            :op1 "港铁"))))
            :op2 (s2m / 月台
                :part-of s2sta))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3b / building
            :name (s3n / name
                :op1 "黄大仙"
                :op2 "中心")
            :ARG1-of (s3j / 邻近-01
                :ARG2 (s3st / 地铁站)))
        :ARG2 (s3k / 重灾区
            :mod (s3ol / 另)
            :quant 1
            :unit (s3g / 个))
        :aspect state)
    :op2 (s3sub / 淹没-01
        :ARG1 (s3r / 餐厅
            :place (s3dp / 底层
                :mod (s3de / 地下)))
        :temporal (s3d / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3f / 浸泡-01
        :ARG0 (s3fl / 洪水)
        :ARG1 (s3e / 电梯
            :mod (s3h / 扶手))
        :aspect performance)
    :op4 (s3fl2 / 漂浮-01
        :ARG0 (s3z / 杂物
            :ARG2-of (s3inc / include-91
                :ARG1 (s3ad / and
                    :op1 (s3tz / 桌椅)
                    :op2 (s3dd / 等))))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 暂停-01
        :ARG1 (s4sv / 服务
            :quant (s4ss / 所有)
            :mod (s4ab / and
                :op1 (s4bus / 巴士)
                :op2 (s4tr / 电车)))
        :mod (s4du / 都)
        :mod (s4al / 几乎)
        :duration (s4dur / temporal-quantity
            :quant (s4sh / 数)
            :unit (s4hr / 小时))
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4sv
        :temporal (s4zh / 直至
            :op1 (s4pm / date-entity
                :dayperiod (s4pmv / 下午)))
        :aspect performance)
    :op3 (s4q / 关闭-01
        :ARG1 (s4sp / 站点
            :quant (s4dg / 多个)
            :possessor (s4co / company
                :name (s4cn / name
                    :op1 "港铁")))
        :mod (s4xy / 需要)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5ob / government-organization
            :name (s5on / name
                :op1 "天文台")
            :mod (s5jg / 机构
                :mod (s5qx / 气象)))
        :ARG1 (s5al / and
            :op1 (s5y / 信号
                :mod (s5ym / 黄色)
                :mod (s5wa / 警告)
                :topic (s5rain / 暴雨))
            :op2 (s5r / 信号
                :mod (s5rd / 红色)
                :mod (s5wa2 / 警告)
                :topic (s5rain2 / 暴雨))
            :op3 (s5b / 信号
                :mod (s5bk / 黑色)
                :topic (s5rain3 / 暴雨)
                :ARG1-of (s5hd / have-degree-91
                    :ARG2 (s5hg / 高)
                    :ARG3 (s5mx / 最))))
        :temporal (s5tp / 内
            :op1 (s5tq / temporal-quantity
                :quant 2
                :unit (s5h / 小时)))
        :mod (s5xj / 相继)
        :aspect performance)
    :op2 (s5m / 维持-01
        :ARG1 (s5hy / 黑雨)
        :duration (s5ch / 超过
            :op1 (s5tq2 / temporal-quantity
                :quant 16
                :unit (s5h2 / 小时)))
        :mod (s5yg / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6st / 启动-01
        :ARG0 (s6gov / government-organization
            :name (s6gn / name
                :op1 "政府"))
        :ARG1 (s6qg / 情况
            :mod (s6jd / 极端))
        :ord (s6ord / ordinal-entity
            :value 1)
        :mod (s6you / 又)
        :aspect performance)
    :op2 (s6t / 停-01
        :ARG1 (s6xx / 学校
            :mod (s6qu / 全)
            :place (s6gang / city
                :name (s6gn2 / name
                    :op1 "香港")))
        :aspect performance)
    :op3 (s6j / 需要-02
        :polarity -
        :ARG0 (s6sh / 上班族
            :quant (s6bf / 大部分))
        :ARG2 (s6sh2 / 上班-01
            :ARG0 s6sh
            :aspect performance)
        :aspect state)
    :op4 (s6zhi / 指-02
        :ARG0 (s6med / government-organization
            :name (s6mn / name
                :op1 "医管局")
            :mod (s6ji / 机构
                :mod (s6gl / 公立)
                :mod (s6yl / 医疗)))
        :ARG1 (s6ss / and
            :op1 (s6sx / 受伤-01
                :ARG0 (s6rn / 人
                    :quant 110)
                :place (s6zh / 中
                    :op1 (s6rain / 暴雨))
                :temporal (s6y / date-entity
                    :weekday (s6wk / 星期五)
                    :dayperiod (s6pm / 下午))
                :aspect performance)
            :op2 (s6sy / 送-02
                :ARG1 s6rn
                :ARG3 (s6hosp / 医院)
                :aspect performance))
        :aspect performance)
    :op5 (s6yan / 严重-01
        :ARG1 (s6qing / 情况
            :possessor (s6four / 人
                :quant 4))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 录-01
        :ARG0 (s7ob / government-organization
            :name (s7on / name
                :op1 "天文台"))
        :ARG1 (s7rr / 雨量
            :quant 158.1
            :unit (s7mm / 毫米)
            :ARG1-of (s7rate / rate-entity-91
                :ARG2 (s7hr / temporal-quantity
                    :quant 1
                    :unit (s7h / 小时))))
        :temporal (s7bt / between
            :op1 (s7d / date-entity
                :weekday (s7w / 星期四)
                :dayperiod (s7n / 晚)
                :time (s7t / 十一时))
            :op2 (s7m / 午夜))
        :aspect performance)
    :op2 (s7z / 创下-01
        :ARG0 s7rr
        :ARG1 (s7nj / 纪录
            :ARG1-of (s7hv / have-degree-91
                :ARG2 (s7g / 高)
                :ARG3 (s7zz / 最)))
        :range (s7yi / 以来
            :op1 (s7y / date-entity
                :year 1884))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8rain / 暴雨)
        :ARG1 (s8sz / city
            :name (s8sn / name
                :op1 "深圳"))
        :mod (s8tong / 同样)
        :aspect performance)
    :op2 (s8wei / 位于-01
        :ARG0 (s8stn / station
            :name (s8stn2 / name
                :op1 "深圳"
                :op2 "火车站"))
        :ARG1 (s8lh / city
            :name (s8lhn / name
                :op1 "罗湖"))
        :aspect state)
    :op3 (s8ex / 遭遇-01
        :ARG0 (s8exit / 出入口
            :part-of s8stn)
        :ARG1 (s8sh / 浸-01
            :ARG2 (s8w / 水)
            :aspect process)
        :mod (s8tong2 / 同样)
        :aspect performance)
    :op4 (s8kun / 困-01
        :ARG1 (s8pp / 人
            :quant (s8ap / 约
                :op1 100))
        :ARG2 (s8nei / 内
            :op1 s8stn)
        :aspect performance)
    :op5 (s8tf / 停-01
        :ARG1 (s8lie / 列车
            :source s8sz
            :goal (s8di / 地
                :mod (s8duo / 多)))
        :mod (s8yao / 要)
        :aspect performance)
    :op6 (s8hm / have-mod-91
        :ARG1 s8sz
        :ARG2 (s8ge / 隔
            :mod (s8he / 河
                :quant (s8yi / 一))))
    )

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9l / 录-01
        :ARG1 (s9rain / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米)
            :duration (s9d / temporal-quantity
                :quant 12
                :unit (s9h / 小时)))
        :temporal (s9dt / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9rain
        :ARG1 (s9g / 高
            :mod (s9x / 新))
        :range (s9yy / 以来
            :op1 (s9j / 纪录))
        :place (s9dd / 当地)
        :mod (s9t / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / 表示-01
    :ARG0 (s10c / city
        :name (s10cn / name
            :op1 "深圳"))
    :ARG1 (s10and / and
        :op1 (s10k / 开始-01
            :ARG0 s10c
            :ARG1 (s10p1 / 排-02
                :ARG0 s10c
                :ARG1 (s10fl / 洪)
                :quote s10r)
            :temporal (s10t / date-entity
                :time (s10tt / h0m15))
            :mod (s10hui / 会)
            :aspect process
            :quote s10r)
        :op2 (s10j / 加大-01
            :ARG0 s10c
            :ARG1 (s10lf / 流量
                :mod s10p1)
            :temporal (s10hou / 后
                :op1 (s10tq / temporal-quantity
                    :quant 3
                    :unit (s10h / 小时)))
            :aspect performance
            :quote s10r))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gw / government-organization
            :name (s11gn / name
                :op1 "港府"))
        :ARG1 (s11pc / 排-02
            :ARG1 (s11fl / 洪)
            :temporal (s11tm / date-entity
                :time (s11t0 / h0m0))
            :aspect process)
        :temporal (s11dd / date-entity
            :day 7
            :time (s11t23 / h23m44))
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11jie / 接-01
            :ARG0 s11off
            :ARG1 (s11tx / 通知-01
                :ARG0 (s11sz / city
                    :name (s11szn / name
                        :op1 "深圳"))
                :ARG2 s11gw
                :aspect performance)
            :temporal (s11qian / temporal-quantity
                :quant 45
                :unit (s11min / 分钟)
                :mod (s11ti / 提早))
            :aspect performance)
        :aspect performance)
    :op3 (s11bing / 联络-01
        :ARG0 s11gw
        :ARG1 (s11bu / 部门
            :mod (s11ge / 各))
        :ARG2 (s11zb / 准备-01
            :ARG0 s11bu
            :aspect performance)
        :aspect performance)
    :op4 (s11bia / 表示-01
        :ARG0 s11gw
        :ARG1 (s11yx / 有-03
            :polarity -
            :ARG0 (s11and / and
                :op1 (s11sh / 浸-01
                    :ARG1 (s11qu / 区
                        :mod (s11du / 多))
                    :ARG2 (s11sh2 / 水)
                    :aspect process)
                :op2 s11pc)
            :ARG1 (s11rg / 关系
                :mod (s11zz / 直接))
            :mod (s11si / 似乎)
            :aspect state)
        :mod (s11you / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12gw / government-organization
            :name (s12gn / name
                :op1 "港府"))
        :ARG1 (s12yu / 雨势
            :possessor (s12c / city
                :name (s12cn / name
                    :op1 "香港")))
        :ARG2 (s12y / 遇-01
            :aspect habitual
            :frequency (s12rate / rate-entity-91
                :ARG1 1
                :ARG3 (s12tq / temporal-quantity
                    :quant 500
                    :unit (s12ny / 年))))
        :aspect performance)
    :op2 (s12d / 达到-01
        :ARG0 (s12pr / 概率
            :quant 0.002)
        :ARG1 (s12ru / 雨势
            :mod (s12ru2 / 如此))
        :manner (s12an / 按照
            :op1 (s12jl / 雨量
                :mod (s12jz / 记载
                    :mod (s12gu / 过往))))
        :mod (s12ji / 即)
        :frequency (s12ym / rate-entity-91
            :ARG1 1
            :ARG2 (s12yt / temporal-quantity
                :quant 1
                :unit (s12yn / 年)))
        :aspect habitual)
    :op3 (s12n / 难-01
        :ARG1 (s12yd / 应对-01
            :ARG0 s12gw
            :ARG1 s12yu
            :mod (s12dd / 大幅)
            :mod (s12tt / 提早)
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13cw / individual-person
        :name (s13cn / name
            :op1 "陈国基")
        :ARG1-of (s13ro / have-org-role-91
            :ARG2 (s13gt / government-organization
                :name (s13gn / name
                    :op1 "政务司"))
            :ARG3 (s13sl / 司长)))
    :topic (s13big / 大雨
        :mod (s13zh / 这)
        :unit (s13ch / 场))
    :ARG1 (s13and / and
        :op1 (s13dd / 大-01
            :ARG1 (s13rs / 雨势)
            :degree intensifier
            :aspect state)
        :op2 (s13tt / 提及-01
            :ARG0 (s13tong / 同事)
            :ARG1 (s13id / identity-91
                :ARG1 (s13it / thing
                    :refer-number singular
                    :refer-person 3rd)
                :ARG2 (s13yu / 遇-01
                    :aspect habitual
                    :frequency (s13ra / rate-entity-91
                        :ARG1 1
                        :ARG3 (s13tq / temporal-quantity
                            :quant 500
                            :unit (s13ny / 年)))))
            :aspect performance)
        :op3 (s13rain / 大-01
            :ARG1 (s13y / 雨)
            :mod (s13you / 又)
            :aspect state)
        :op4 (s13ut / 突然-01
            :ARG1 s13y
            :mod (s13you2 / 又)
            :aspect state)
        :op5 (s13l / 低-01
            :ARG1 (s13cd / 程度
                :ARG1-of (s13kn / 预测-01
                    :ARG1 s13y
                    :mod (s13ke / 可)
                    :aspect state))
            :degree intensifier
            :aspect state)
        :op6 (s13yi / 应对-01
            :ARG0 (s13we / person
                :refer-person 1st
                :refer-number plural)
            :ARG1 (s13tai / 台风
                :name (s13sn / name
                    :op1 "苏拉")
                :temporal (s13zq / 之前))
            :mod (s13wf / 无法)
            :reason s13l
            :aspect performance)
        :op7 (s13yg / 预告-01
            :ARG0 s13we
            :mod (s13dq / 大幅)
            :mod (s13ti / 提早)
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / but-91
        :ARG1 (s14c / and
            :op1 (s14xj / 宣布-01
                :ARG0 (s14gov / government-organization
                    :name (s14gn / name
                        :op1 "政府"))
                :ARG1 (s14q / 启动-01
                    :ARG0 s14gov
                    :ARG1 (s14zt / 状况
                        :mod (s14jd / 极端))
                    :aspect performance)
                :temporal (s14qc / date-entity
                    :dayperiod (s14qq / 清晨)
                    :time (s14w / h5m30))
                :aspect performance)
            :op2 (s14yq / 要求-02
                :ARG0 s14gov
                :ARG1 (s14xx / 学校
                    :quant (s14ss / 所有))
                :ARG2 (s14tg / 停-01
                    :ARG1 s14xx
                    :aspect process)
                :aspect performance))
        :ARG2 (s14hu / 呼吁-01
            :ARG0 s14gov
            :ARG1 (s14ep / 雇主)
            :ARG2 (s14cn / 参考-01
                :ARG0 s14ep
                :ARG1 (s14qi / 情况
                    :mod (s14tf / 台风))
                :purpose (s14an / 安排
                    :mod (s14tx / 弹性)
                    :topic (s14gz / 工作))
                :mod (s14yao / 要)
                :aspect performance)
            :mod (s14zh / 只)
            :aspect performance))
    :op2 (s14fa / 发-01
        :ARG0 s14gov
        :ARG1 (s14gy / 指引)
        :temporal (s14dz / 直至
            :op1 (s14zc / date-entity
                :dayperiod (s14zq / 早上)
                :time (s14h7 / h7m0)
                :mod (s14xu / 许)))
        :mod (s14fu / 另)
        :mod (s14cai / 才)
        :aspect performance)
    :op3 (s14zhi / 指-02
        :ARG0 s14gy
        :ARG1 (s14ywd / 要求-02
            :polarity -
            :mod (s14ying / 应)
            :ARG0 s14gy
            :ARG1 (s14yn / 雇员
                :mod (s14wai / 外
                    :op1 (s14bi / 人员
                        :mod (s14bi2 / 必要))))
            :ARG2 (s14fan / 返回-01
                :ARG1 s14yn
                :goal (s14dd2 / 地点
                    :mod (s14gg / 工作))
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op4 (s14jz / 解释-01
        :ARG0 (s14dj / 当局)
        :ARG1 s14gy
        :ARG3 (s14id / identity-91
            :ARG1 s14gy
            :ARG2 (s14zl / 资料
                :mod (s14bc / 补充)))
        :aspect performance)
    :op5 (s14zhi2 / 指-02
        :ARG0 s14dj
        :ARG1 (s14yx / 有效-01
            :ARG1 (s14jc / 机制)
            :mod (s14xg / 行之)
            :aspect state)
        :mod (s14yz / 又)
        :aspect performance)
    :op6 (s14hz / 回应-01
        :polarity -
        :ARG0 s14dj
        :ARG1 (s14zh2 / 作出-01
            :polarity -
            :ARG0 s14dj
            :ARG1 (s14y1 / 要求)
            :reason (s14we / umr-unknown)
            :temporal s14q
            :mod (s14yi / 一并)
            :aspect performance)
        :mod (s14zx / 正面)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15sx / 使用-01
        :ARG1 (s15money / monetary-quantity
            :quant 150000000
            :unit (s15hk / 港元))
        :ARG2 (s15bj / 搭建-01
            :ARG1 (s15sy / 系统
                :mod (s15jin / 紧急)
                :mod (s15dx / 短讯))
            :aspect performance)
        :aspect performance)
    :op2 (s15ns / 使用-01
        :polarity -
        :ARG1 s15sy
        :place (s15bao / 中
            :op1 (s15rain / 暴雨))
        :aspect performance)
    :op3 (s15sp / 说-01
        :ARG0 (s15zyx / individual-person
            :name (s15zn / name
                :op1 "卓永兴")
            :ARG1-of (s15ro / have-org-role-91
                :ARG2 (s15gt / government-organization
                    :name (s15gn / name
                        :op1 "政务司"))
                :ARG3 (s15sl / 司长
                    :mod (s15fu / 副))))
        :ARG1 (s15and / and
            :op1 (s15yr / 认为-01
                :ARG0 (s15wo / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15zz / 知道-01
                    :ARG0 (s15pub / 公众
                        :mod (s15qk / 清醒)
                        :mod (s15all / 所有))
                    :ARG1 (s15dd / 下-05
                        :ARG0 s15rain)
                    :aspect state
                    :quote s15sp)
                :aspect state
                :quote s15sp)
            :op2 (s15bi / 必要-01
                :polarity -
                :ARG1 (s15sx2 / 使用-01
                    :ARG1 s15sy
                    :ARG2 (s15kao / 告知-01
                        :ARG1 (s15qing2 / 情况
                            :mod (s15ru / 如此)
                            :ARG1-of (s15mx / 明显-01))
                        :ARG2 (s15shi / 市民)
                        :instrument s15sy
                        :quote s15sp
                        :aspect performance)
                    :quote s15sp
                    :aspect performance)
                :reason s15zz
                :quote s15sp
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1r)
        (s1r :overlap s1o)
        (s1r :overlap s1q)
        (s1r :overlap s1x)
        (s1r :overlap s1y)
        (s1o :overlap s1w)
        (s1o :overlap s1pt)
        (s1r :after s2j)
        (document-creation-time :before s2d)
        (s2d :overlap s2j)
        (s2j :overlap s2i)
        (s2j :overlap s2k)
        (s2j :overlap s2rs)
        (s2j :after s3sub)
        (document-creation-time :before s3d)
        (s3d :contained s3sub)
        (s3sub :overlap s3i)
        (s3sub :overlap s3f)
        (s3sub :overlap s3fl2)
        (s3sub :overlap s3j)
        (s3sub :overlap s3inc)
        (s3sub :after s4z)
        (s4z :overlap s4r)
        (s4z :overlap s4q)
        (s4z :after s5f)
        (s5f :overlap s5m)
        (s5f :after s6st)
        (document-creation-time :before s6y)
        (s6y :contained s6sx)
        (s6st :overlap s6t)
        (s6st :overlap s6j)
        (s6st :overlap s6sh2)
        (s6st :overlap s6zhi)
        (s6st :overlap s6sx)
        (s6st :overlap s6sy)
        (s6st :overlap s6yan)
        (s6st :after s7l)
        (document-creation-time :before s7d)
        (s7d :contained s7l)
        (s7l :overlap s7z)
        (s7l :after s8y)
        (s8y :overlap s8wei)
        (s8y :overlap s8ex)
        (s8y :overlap s8sh)
        (s8y :overlap s8kun)
        (s8y :overlap s8tf)
        (s8y :overlap s8hm)
        (present-reference :overlap s8hm)
        (s8y :after s9l)
        (document-creation-time :before s9dt)
        (s9dt :contained s9l)
        (s9l :overlap s9c)
        (s9l :after s10r)
        (s10r :overlap s10k)
        (s10r :overlap s10j)
        (s10r :overlap s10p1)
        (s10t :contained s10k)
        (s10k :before s10j)
        (s10r :after s11yg)
        (document-creation-time :before s11dd)
        (s11dd :contained s11yg)
        (s11dd :contained s11tm)
        (s11yg :overlap s11pc)
        (s11yg :overlap s11zh)
        (s11yg :overlap s11jie)
        (s11yg :overlap s11tx)
        (s11yg :overlap s11bing)
        (s11yg :overlap s11zb)
        (s11yg :overlap s11bia)
        (s11yg :overlap s11yx)
        (s11yg :overlap s11sh)
        (s11yg :after s12x)
        (s12x :overlap s12d)
        (s12x :overlap s12n)
        (s12x :overlap s12yd)
        (s12x :overlap s12y)
        (present-reference :overlap s12y)
        (present-reference :overlap s1y)
        (s12x :after s13a)
        (s13a :overlap s13dd)
        (s13a :overlap s13tt)
        (s13a :overlap s13id)
        (s13a :overlap s13rain)
        (s13a :overlap s13ut)
        (s13a :overlap s13l)
        (s13a :overlap s13kn)
        (s13a :overlap s13yi)
        (s13a :overlap s13yg)
        (s13a :after s14xj)
        (document-creation-time :before s14qc)
        (s14qc :contained s14xj)
        (s14xj :overlap s14q)
        (s14xj :overlap s14yq)
        (s14xj :overlap s14tg)
        (s14xj :overlap s14hu)
        (s14xj :overlap s14cn)
        (s14xj :overlap s14fa)
        (s14xj :overlap s14zhi)
        (s14xj :overlap s14ywd)
        (s14xj :overlap s14fan)
        (s14xj :overlap s14jz)
        (s14xj :overlap s14zhi2)
        (s14xj :overlap s14yx)
        (s14xj :overlap s14hz)
        (s14xj :overlap s14zh2)
        (s14xj :overlap s14id)
        (s14xj :after s15sx)
        (s15sx :overlap s15ns)
        (s15sx :overlap s15bj)
        (s15sx :overlap s15sp)
        (s15sp :overlap s15yr)
        (s15sp :overlap s15zz)
        (s15sp :overlap s15bi)
        (s15sp :overlap s15sx2)
        (s15sp :overlap s15kao))
    :modal ((root :modal author)
        (author :full-affirmative s1r)
        (author :full-affirmative s1o)
        (author :full-affirmative s1w)
        (author :full-affirmative s1pt)
        (author :full-affirmative s1q)
        (author :full-affirmative s1x)
        (author :full-affirmative s1y)
        (author :full-affirmative s2j)
        (author :full-affirmative s2i)
        (author :full-affirmative s2rs)
        (author :full-affirmative s2k)
        (author :full-affirmative s3i)
        (author :full-affirmative s3j)
        (author :full-affirmative s3sub)
        (author :full-affirmative s3f)
        (author :full-affirmative s3fl2)
        (author :full-affirmative s3inc)
        (author :full-affirmative s4z)
        (author :full-affirmative s4r)
        (author :full-affirmative s4q)
        (author :full-affirmative s5f)
        (author :full-affirmative s5m)
        (author :full-affirmative s6st)
        (author :full-negative s6j)
        (author :full-affirmative s6t)
        (author :full-affirmative s6sh2)
        (author :full-affirmative s6zhi)
        (author :full-affirmative s6sx)
        (author :full-affirmative s6sy)
        (author :full-affirmative s6yan)
        (author :full-affirmative s7l)
        (author :full-affirmative s7z)
        (author :full-affirmative s8y)
        (author :full-affirmative s8wei)
        (author :full-affirmative s8ex)
        (author :full-affirmative s8sh)
        (author :full-affirmative s8kun)
        (author :full-affirmative s8tf)
        (author :full-affirmative s8hm)
        (author :full-affirmative s9l)
        (author :full-affirmative s9c)
        (author :full-affirmative s10r)
        (author :full-affirmative s10k)
        (author :full-affirmative s10p1)
        (author :full-affirmative s10j)
        (author :full-affirmative s11yg)
        (author :full-affirmative s11pc)
        (author :full-affirmative s11zh)
        (author :full-affirmative s11jie)
        (author :full-affirmative s11tx)
        (author :full-affirmative s11bing)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bia)
        (author :partial-negative s11yx)
        (author :full-affirmative s11sh)
        (author :full-affirmative s12x)
        (author :full-affirmative s12d)
        (author :full-affirmative s12n)
        (author :full-affirmative s12yd)
        (author :full-affirmative s13a)
        (author :full-affirmative s13dd)
        (author :full-affirmative s13tt)
        (author :full-affirmative s13id)
        (author :full-affirmative s13rain)
        (author :full-affirmative s13ut)
        (author :full-affirmative s13l)
        (author :neutral-affirmative s13kn)
        (author :full-negative s13yi)
        (author :full-affirmative s13yg)
        (author :full-affirmative s14xj)
        (author :full-affirmative s14q)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tg)
        (author :full-affirmative s14hu)
        (author :full-affirmative s14cn)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14zhi)
        (author :full-negative s14ywd)
        (author :full-affirmative s14fan)
        (author :full-affirmative s14jz)
        (author :full-affirmative s14zhi2)
        (author :full-affirmative s14yx)
        (author :full-negative s14hz)
        (author :full-negative s14zh2)
        (author :full-affirmative s14id)
        (author :full-affirmative s15sx)
        (author :full-negative s15ns)
        (author :full-affirmative s15sp)
        (author :full-affirmative s15yr)
        (author :full-affirmative s15zz)
        (author :full-negative s15bi)
        (author :full-affirmative s15sx2)
        (author :full-affirmative s15kao)
        (author :full-affirmative s15bj))
    :coref ((s1c :same-entity s2c)
        (s2c :same-entity s6gang)
        (s6gang :same-entity s12c)
        (s1c2 :same-entity s8sz)
        (s8sz :same-entity s10c)
        (s10c :same-entity s11sz)
        (s1rain :same-entity s2rain)
        (s2rain :same-entity s5rain)
        (s5rain :same-entity s6rain)
        (s6rain :same-entity s8rain)
        (s8rain :same-entity s15rain)
        (s1yu :same-entity s12yu)
        (s12yu :same-entity s13rs)
        (s13rs :same-entity s13it)
        (s2f :same-entity s3fl)
        (s2co :same-entity s4co)
        (s6gov :same-entity s14gov)
        (s5ob :same-entity s7ob)
        (s6xx :same-entity s14xx)
        (s1g :same-entity s12gw)
        (s12gw :same-entity s11gw)
        (s12gw :same-entity s14dj)
        (s13gt :same-entity s15gt)
        (s10fl :same-entity s11fl)
        (s10p1 :same-event s11pc)
        (s1q :same-event s6st)
        (s6st :same-event s14q)
        (s1y :same-event s12y)
        (s12y :same-event s13yu)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1m2 / and
    :snt1 (s1a / and
        :op1 (s1x15 / 重创-01
            :ARG0 (s1x16 / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1c2 / city
                    :name (s1n2 / name
                        :op1 "香港"))
                :op2 (s1c / city
                    :name (s1n / name
                        :op1 "深圳")))
            :aspect performance)
        :op2 (s1x10 / 出现-01
            :ARG0 (s1x13 / 地
                :part s1a2
                :mod (s1x14 / 多))
            :ARG1 (s1a2 / and
                :op1 (s1x12 / 浸-01
                    :ARG2 (s1x18 / 水)
                    :aspect process)
                :op2 (s1x11 / 倾泻-01
                    :ARG1 (s1x17 / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a4 / and
        :op1 (s1x6 / 启动-01
            :ARG0 (s1s / s1c)
            :ARG1 (s1x7 / 情况
                :duration (s1t2 / temporal-quantity
                    :unit (s1x8 / 小时)
                    :quant 16)
                :mod (s1x9 / 极端))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1x5 / 当局)
            :ARG1 (s1x4 / 雨势)
            :ARG2 (s1x2 / 遇-01
                :aspect habitual
                :frequency (s1t / temporal-quantity
                    :unit (s1x3 / 年)
                    :quant 500))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and-91
    :op1 (s2x / 降-01
        :ARG1 (s2x2 / 暴雨)
        :place (s2x3 / 各区
            :part (s2c / city
                :name (s2n4 / name
                    :op1 "香港")))
        :manner (s2x5 / 普遍)
        :cause (s2x6 / 影响-01
            :ARG0 (s2x7 / 云带
                :ARG0-of (s2x4 / 残留-01
                    :cause (s2n2 / natural-disaster
                        :name (s2n3 / name
                            :op1 (s2x9 / 海葵))
                        :ARG1-of (s2i2 / identity-91
                            :ARG2 (s2x8 / 风暴)))))
            :aspect performance)
        :aspect state
        :temporal (s2x10 / 起
            :op1 (s2d / date-entity
                :day 7)))
    :op2 (s2x11 / 涌入-01
        :ARG0 (s2x12 / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2x13 / 大堂)
            :op2 (s2x15 / 月台)
            :part (s2s / station
                :name (s2n / name
                    :op1 "黄大仙"
                    :op2 "站")
                :part (s2x14 / 港铁)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and-91
    :op1 (s3i2 / identity-91
        :ARG1 (s3b / building
            :name (s3n / name
                :op1 "黄大仙"
                :op2 "中心")
            :ARG0-of (s3x / 邻近-01
                :ARG1 (s3x2 / 地铁站)
                :aspect state))
        :ARG2 (s3x6 / 重灾区
            :mod (s3x7 / 另)
            :quant 1
            :unit (s3x8 / 个))
        :aspect state)
    :op2 (s3x9 / 淹没-01
        :ARG1 (s3x10 / 餐厅
            :place (s3x11 / 底层
                :mod (s3x12 / 地下)))
        :aspect performance
        :temporal (s3d / date-entity
            :day 8))
    :op3 (s3x13 / 浸泡-01
        :ARG1 (s3x14 / 电梯
            :mod (s3x15 / 扶手))
        :ARG2 (s3x16 / 洪水)
        :aspect state)
    :op4 (s3x17 / 漂浮-01
        :ARG0 (s3x18 / 杂物
            :ARG2-of (s3i3 / include-91
                :ARG1 (s3a2 / and
                    :op1 (s3x3 / 桌椅)
                    :op2 (s3x4 / 等))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and-91
    :op1 (s4x / 暂停-01
        :ARG1 (s4x2 / 服务-01
            :mod (s4a2 / and
                :op1 (s4x11 / 巴士)
                :op2 (s4x10 / 电车)
                :quant (s4x3 / 所有
                    :mod (s4x4 / 几乎))
                :place (s4c / city
                    :name (s4n / name
                        :op1 "香港"))))
        :duration (s4t / temporal-quantity
            :quant "数"
            :unit (s4u / 小时))
        :mod (s4m / 都)
        :aspect performance)
    :op2 (s4x5 / 恢复-01
        :ARG1 s4x2
        :temporal (s4x6 / 直至
            :op1 (s4t2 / 下午))
        :aspect performance)
    :op3 (s4x7 / 需要-01
        :ARG1 (s4x8 / 关闭-01
            :ARG1 (s4x9 / 站点
                :quant "多"
                :unit (s4x12 / 个)
                :part (s4x13 / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name
                :op1 "天文台")
            :mod (s5x3 / 气象))
        :ARG1 (s5x5 / 信号
            :mod (s5x6 / 警告)
            :mod (s5x7 / 暴雨)
            :mod (s5a2 / and
                :op1 (s5x8 / 黄色)
                :op2 (s5x9 / 红色)
                :op3 (s5x10 / 黑色
                    :ARG1-of (s5i2 / identity-91
                        :ARG2 (s5x11 / 级别
                            :ARG1-of (s5h / have-degree-91
                                :ARG2 (s5x15 / 高)
                                :ARG3 (s5x17 / 最)))))))
        :temporal (s5x12 / 内
            :quant 2
            :unit (s5x13 / 小时))
        :aspect performance
        :manner (s5x16 / 相继))
    :op2 (s5x14 / 维持-01
        :ARG1 (s5n4 / natural-disaster
            :name (s5n5 / name
                :op1 "黑雨"))
        :duration (s5x2 / 超过-01
            :ARG1 (s5t / temporal-quantity
                :unit (s5x4 / 小时)
                :quant 16)
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6s / 情况
            :mod (s6e / 极端))
        :mod (s6a2 / 又)
        :aspect performance
        :cause-of (s6a3 / and
            :op1 (s6x2 / 停课-01
                :ARG0 (s6s2 / 学校
                    :possessor-of (s6x7 / 港
                        :mod (s6x8 / 全)))
                :aspect performance)
            :op2 (s6x3 / 上班-01
                :ARG0 (s6w / 上班族
                    :mod (s6m / 大部分))
                :polarity -
                :aspect state))
        :ord (s6o / ordinal-entity
            :unit (s6x19 / 次)
            :value 1))
    :op2 (s6x4 / 指-02
        :ARG0 (s6g3 / government-organization
            :name (s6n2 / name
                :op1 "医管局")
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x9 / 机构
                    :mod (s6x10 / 公立)
                    :mod (s6x11 / 医疗))))
        :ARG1 (s6a4 / and
            :op1 (s6c / consecutive
                :op1 (s6x5 / 受伤-01
                    :ARG0 (s6x21 / 人
                        :quant 110)
                    :aspect performance
                    :temporal (s6x13 / 暴雨))
                :op2 (s6x6 / 送院-00
                    :ARG0 (s6x14 / 人)
                    :aspect performance))
            :op2 (s6x15 / 严重-01
                :ARG0 (s6x16 / 情况
                    :possessor-of (s6x17 / 人
                        :quant 4))
                :aspect state)
            :temporal (s6d / date-entity
                :weekday (s6x12 / 星期五)
                :dayperiod (s6x20 / 下午)))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name
            :op1 "天文台"))
    :ARG1 (s7x4 / 雨量
        :quant 158.1
        :unit (s7x5 / 毫米)
        :frequency (s7x3 / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7x11 / 高)
            :ARG3 (s7x12 / 最)
            :range (s7x13 / 以来
                :op1 (s7x14 / 纪录
                    :ARG1-of (s7h2 / have-start-91
                        :ARG2 (s7d2 / date-entity
                            :year 1884))))))
    :aspect performance
    :duration (s7r / range-91
        :ARG1 (s7d3 / date-entity
            :time (s7x7 / 23h00m))
        :ARG2 (s7d4 / date-entity
            :dayperiod (s7x2 / 午夜))
        :temporal (s7d / date-entity
            :weekday (s7x6 / 星期四)
            :dayperiod (s7x16 / 晚))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 影响-01
        :ARG0 (s8x5 / 暴雨)
        :ARG1 (s8c / city
            :name (s8n / name
                :op1 "深圳")
            :ARG0-of (s8x3 / 隔-01
                :ARG1 (s8x16 / 河
                    :quant 1)
                :aspect state))
        :mod (s8x6 / 同样)
        :aspect performance)
    :op2 (s8x7 / 遭遇-01
        :ARG0 (s8x8 / 出入口
            :part (s8s / station
                :name (s8n2 / name
                    :op1 "深圳"
                    :op2 "火车站")
                :ARG0-of (s8x2 / 位于-01
                    :ARG1 (s8c2 / city-district
                        :name (s8n3 / name
                            :op1 "罗湖")))))
        :ARG1 (s8x11 / 浸-01
            :ARG2 (s8x19 / 水)
            :aspect process)
        :mod (s8x12 / 同样)
        :aspect performance
        :cause-of (s8a2 / and
            :op1 (s8x17 / 困-01
                :ARG1 (s8x20 / 人
                    :quant (s8x21 / 约
                        :quant 100))
                :ARG2 (s8x18 / 站内
                    :part s8s)
                :aspect state)
            :op2 (s8x4 / 停驶-00
                :ARG1 (s8x9 / 列车
                    :ARG0-of (s8x10 / 开往-01
                        :ARG1 (s8x15 / 深圳)
                        :ARG2 (s8x13 / 地
                            :mod (s8x14 / 多))))
                :aspect state))))

# ::snt 9
# sentence level graph:
(s9x / 录得-01
    :ARG1 (s9x2 / 降雨量
        :quant 465.5
        :unit (s9x3 / 毫米)
        :duration (s9x4 / 小时
            :quant 12)
        :ARG1-of (s9h / have-degree-91
            :ARG2 (s9x5 / 高)
            :ARG3 (s9x6 / 新)
            :range (s9x7 / 以来
                :op1 (s9x8 / 纪录
                    :ARG2-of (s9e / exist-91
                        :ARG1 (s9x9 / 当地))))))
    :temporal (s9d / date-entity
        :day 8)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c2 / city
        :name (s10n / name
            :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10x2 / 排洪-01
            :aspect activity
            :temporal (s10d2 / date-entity
                :time (s10x8 / 00h15m)))
        :op2 (s10x3 / 加大-01
            :ARG1 (s10x4 / 流量
                :mod (s10x5 / 排洪-01)
                :aspect performance)
            :aspect performance
            :temporal (s10x7 / 后
                :op1 (s10t / temporal-quantity
                    :unit (s10x9 / 小时)
                    :quant 3))))
    :temporal (s10d3 / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10x6 / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name
                :op1 "港府"))
        :ARG1 (s11x2 / 排洪-01
            :temporal (s11d / date-entity
                :time (s11x19 / 00h00m))
            :aspect activity)
        :aspect performance
        :temporal (s11d3 / date-entity
            :day 7
            :time (s11x21 / 23h44m)))
    :op2 (s11x3 / 指-02
        :ARG0 (s11x12 / 官员)
        :ARG1 (s11a3 / and
            :op1 (s11x4 / 接获-01
                :ARG0 s11g
                :ARG1 (s11x13 / 通知
                    :source (s11c / city
                        :name (s11n2 / name
                            :op1 "深圳")))
                :temporal (s11x5 / 提早-01
                    :ARG2 (s11t / temporal-quantity
                        :unit (s11x9 / 分钟)
                        :quant 45))
                :aspect performance)
            :op2 (s11x6 / 联络-01
                :ARG0 s11g
                :ARG1 (s11x14 / 部门
                    :mod (s11x15 / 各))
                :ARG2 (s11x7 / 准备-02
                    :ARG0 (s11s / s11x15)
                    :aspect process)
                :aspect performance))
        :aspect state)
    :op3 (s11x8 / 表示-01
        :ARG0 s11g
        :ARG1 (s11e / exist-91
            :ARG1 (s11a2 / and
                :op1 (s11x10 / 浸-01
                    :ARG2 (s11x16 / 水)
                    :aspect process
                    :place (s11x17 / 区
                        :mod (s11x18 / 多)))
                :op2 s11x2)
            :ARG2 (s11x20 / 关系
                :mod (s11x11 / 直接))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / 形容-01
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "港府"))
    :ARG1 (s12r / 雨势
        :possessor-of (s12l2 / city
            :name (s12n2 / name
                :op1 "香港")))
    :ARG2 (s12e / 遇-01
        :frequency (s12r3 / rate-entity-91
            :ARG1 1
            :ARG3 (s12t / temporal-quantity
                :quant 500
                :unit (s12x3 / 年)))
        :aspect habitual)
    :aspect state
    :ARG1-of (s12h2 / have-reason-91
        :ARG2 (s12h3 / have-value-91
            :ARG1 (s12x4 / 概率
                :mod (s12x6 / 达到-01
                    :ARG1 (s12x8 / 雨势
                        :mod (s12x9 / 如此))
                    :frequency (s12r5 / rate-entity-91
                        :ARG3 (s12t2 / temporal-quantity
                            :quant 1
                            :unit (s12x7 / 年)))))
            :ARG2 (s12r2 / rate-entity-91
                :ARG1 (s12x5 / 千分之二))
            :source (s12x10 / 雨量
                :ARG1-of (s12x11 / 记载-01
                    :aspect performance
                    :temporal (s12x12 / 过往)))
            :ARG2-of (s12h4 / have-reason-91
                :ARG1 (s12x2 / 应对-01
                    :aspect state
                    :ARG1-of (s12x13 / 提早-01
                        :ARG2 (s12x14 / 大幅))
                    :polarity -)))))

# ::snt 13
# sentence level graph:
(s13x / 说-01
    :ARG0 (s13i2 / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13n2 / name
                    :op1 "政务司"))
            :ARG3 (s13r / 司长)))
    :ARG1 (s13a2 / and
        :op1 (s13x2 / 大-01
            :ARG0 (s13x17 / 雨势
                :possessor-of (s13x20 / 大雨
                    :mod (s13x15 / 这场))
                :ARG1-of (s13h3 / have-degree-92
                    :ARG2 (s13x14 / 非常)))
            :aspect state)
        :op2 (s13x13 / 提及-01
            :ARG0 (s13x22 / 同事
                :ARG2-of (s13h2 / have-rel-role-91
                    :ARG1 s13i2))
            :ARG1 (s13x23 / 遇-01
                :ARG1 s13x20
                :aspect habitual
                :frequency (s13r2 / rate-entity
                    :ARG1 1
                    :ARG3 (s13t / temporal-quantity
                        :quant 500
                        :unit (s13x12 / 年))))
            :aspect performance
            :mod (s13x5 / 正如))
        :op3 (s13a3 / and
            :op1 (s13x26 / 大-01
                :ARG0 s13x20
                :aspect state)
            :op2 (s13x28 / 突然-01
                :ARG0 s13x20
                :aspect state)
            :ARG2-of (s13h4 / have-reason-91
                :ARG1 (s13x3 / 低-01
                    :ARG0 (s13x16 / 程度
                        :possessor s13x20
                        :mod (s13x18 / 可预测))
                    :aspect state
                    :mod (s13x4 / 很)
                    :ARG2-of (s13h5 / have-reason-91
                        :ARG1 (s13x6 / 预告-01
                            :ARG0 (s13p / person
                                :refer-person 2nd
                                :refer-number plural)
                            :ARG1 s13x20
                            :ARG1-of (s13x7 / 提早-01
                                :ARG2 (s13x8 / 大幅))
                            :example (s13x9 / 应对-01
                                :ARG0 (s13s / s13p)
                                :ARG1 (s13n3 / natural-disaster
                                    :name (s13n4 / name
                                        :op1 "台风"
                                        :op2 "苏拉"))
                                :aspect performance)
                            :polarity -
                            :aspect performance)))))
        :quote s13x)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / and
    :snt1 (s14a3 / and
        :op1 (s14x / 宣布-01
            :ARG0 (s14x9 / 政府)
            :ARG1 (s14x4 / 启动-01
                :ARG1 (s14x7 / 状况
                    :mod (s14x8 / 极端))
                :aspect performance)
            :temporal (s14d / date-entity
                :dayperiod (s14x2 / 清晨)
                :time (s14x3 / 05h30m))
            :aspect performance)
        :op2 (s14b / but-91
            :ARG1 (s14x5 / 要求-01
                :ARG0 s14x9
                :ARG1 (s14x6 / 停课-01
                    :ARG0 (s14x10 / 学校
                        :mod (s14x11 / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14x12 / 呼吁-01
                :ARG0 s14x9
                :ARG1 (s14x47 / 雇主)
                :ARG2 (s14x17 / 参考-01
                    :ARG0 (s14x16 / 雇主)
                    :ARG1 (s14x22 / 情况
                        :possessor-of (s14x23 / 台风))
                    :ARG2 (s14x18 / 作-01
                        :ARG0 s14x16
                        :ARG1 (s14x19 / 安排-01
                            :ARG1 (s14x20 / 工作-01
                                :aspect process)
                            :mod (s14x21 / 弹性)
                            :aspect process)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :op3 (s14x24 / 发-01
            :ARG0 s14x9
            :ARG1 (s14x25 / 指引
                :ARG1-of (s14i3 / identity-91
                    :ARG1 (s14x27 / 要求-02
                        :ARG1 (s14x31 / 雇员
                            :subtraction (s14x32 / 人员
                                :mod (s14x33 / 必要)))
                        :ARG2 (s14x28 / 返回-01
                            :ARG1 (s14x29 / 地点
                                :place-of (s14x26 / 工作-01
                                    :aspect habitual))
                            :aspect performance)
                        :polarity -
                        :aspect state)))
            :aspect performance
            :mod (s14x30 / 另)
            :temporal (s14x48 / 直至
                :op1 (s14d2 / date-entity
                    :time (s14x49 / 许
                        :op1 (s14x50 / 07h00m))
                    :dayperiod (s14x51 / 早上)))))
    :snt2 (s14a4 / and
        :op1 (s14x13 / 解释-01
            :ARG0 (s14x34 / 当局)
            :ARG3 (s14i2 / identity-91
                :ARG1 s14x25
                :ARG2 (s14x36 / 资料
                    :mod (s14x37 / 补充))
                :aspect state)
            :aspect state)
        :op2 (s14x14 / 指-02
            :ARG0 s14x34
            :ARG1 (s14x38 / 行之有效-01
                :ARG0 (s14x39 / 机制)
                :aspect state)
            :aspect state)
        :op3 (s14x15 / 回应-01
            :ARG0 s14x34
            :ARG2 (s14u / umr-unknown
                :ARG2-of (s14h / have-reason-91
                    :ARG1 (s14x35 / 作出-01
                        :ARG1 (s14x45 / 要求-02)
                        :aspect performance
                        :polarity -
                        :temporal (s14x41 / 启动-01
                            :ARG0 s14x34
                            :ARG1 (s14x42 / 情况
                                :mod (s14x43 / 极端))
                            :aspect performance)
                        :manner (s14x44 / 一并))))
            :manner (s14x40 / 正面)
            :polarity -
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a2 / and
    :op1 (s15x / 使用-01
        :ARG1 (s15x6 / 系统
            :mod (s15x8 / 短讯
                :mod (s15x7 / 紧急))
            :ARG1-of (s15x2 / 搭建-01
                :aspect performance
                :manner (s15x12 / 使用-01
                    :ARG1 (s15m / monetary-quantity
                        :unit (s15x3 / 港元)
                        :quant "一亿五千万"))))
        :temporal (s15x4 / 暴雨)
        :polarity -
        :aspect performance)
    :op2 (s15x5 / 说-01
        :ARG0 (s15i3 / individual-person
            :name (s15n2 / name
                :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15n / name
                        :op1 "政务司"))
                :ARG3 (s15x9 / 副司长)))
        :ARG1 (s15x10 / 认为-01
            :ARG0 (s15p / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15x28 / 必要-01
                :ARG0 (s15x29 / 告知-01
                    :ARG1 (s15x18 / 情况
                        :mod (s15x19 / 明显
                            :mod (s15x20 / 如此)))
                    :ARG2 (s15x21 / 市民)
                    :instrument s15x6
                    :aspect performance)
                :polarity -
                :aspect state
                :ARG1-of (s15h2 / have-reason-91
                    :ARG2 (s15x11 / 知道-01
                        :ARG0 (s15x25 / 公众
                            :mod (s15x26 / 所有)
                            :mod (s15x27 / 清醒))
                        :ARG1 (s15x23 / 下-05
                            :ARG0 (s15x24 / 暴雨)
                            :aspect performance)
                        :aspect state))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x15)
        (s1x15 :overlap s1x10)
        (s1x15 :after s1x6)
        (s1x15 :after s1x)
        (s1x10 :overlap s1x12)
        (s1x10 :overlap s1x11)
        (present-reference :overlap s1x2)
        (document-creation-time :before s2x4)
        (s2x4 :overlap s2x)
        (s2x :overlap s2x11)
        (s2x :overlap s2x10)
        (s2x4 :overlap s2x6)
        (s3d :contained s3x9)
        (s3x9 :overlap s3x13)
        (s3x13 :overlap s3x17)
        (s2x11 :after s3d)
        (s4x :after s4x5)
        (document-creation-time :overlap s4x2)
        (s4x2 :overlap s4x)
        (s4x :overlap s4x7)
        (s4x7 :overlap s4x8)
        (document-creation-time :before s5x12)
        (s5x12 :contained s5x)
        (s5x12 :overlap s5x14)
        (s5x14 :overlap s5x2)
        (document-creation-time :before s6x)
        (s6x :after s6x2)
        (s6x :after s6x3)
        (document-creation-time :before s6x4)
        (s6x4 :before s6d)
        (s6d :contained s6x5)
        (s6x5 :after s6x6)
        (s6d :contained s6x6)
        (s6d :overlap s6x15)
        (document-creation-time :before s7r)
        (s7r :contained s7x)
        (s7x :before s7h2)
        (document-creation-time :before s8x)
        (s8x :overlap s8x7)
        (s8x7 :overlap s8x17)
        (s8x7 :overlap s8x10)
        (s8x7 :overlap s8x11)
        (s8x10 :overlap s8x4)
        (present-reference :overlap s8x3)
        (present-reference :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :contained s9x)
        (s9x :before s9e)
        (document-creation-time :before s10d3)
        (s10d3 :contained s10x)
        (s10d3 :after s10d2)
        (s10d2 :overlap s10x2)
        (s10d2 :after s10x7)
        (s10x7 :contained s10x3)
        (s10x2 :overlap s10x7)
        (document-creation-time :before s11d3)
        (s11d3 :after s11d)
        (s11d :overlap s11x2)
        (s11d3 :contained s11x)
        (s11x :overlap s11x3)
        (s11d3 :before s11x5)
        (s11x5 :contained s11x4)
        (s11x4 :after s11x6)
        (s11x6 :after s11x7)
        (s11x3 :after s11x8)
        (s11x8 :after s11x10)
        (s11x8 :after s11e)
        (document-creation-time :before s12x)
        (present-reference :overlap s12e)
        (present-reference :overlap s12x6)
        (s12x :overlap s12x11)
        (s12x :before s12x13)
        (s12x13 :before s12x2)
        (document-creation-time :before s13x)
        (s13x :overlap s13x2)
        (s13x :before s13x13)
        (present-reference :overlap s13x23)
        (s13x :overlap s13x26)
        (s13x :overlap s13x28)
        (s13x :overlap s13x3)
        (s13x13 :before s13x9)
        (s13x13 :before s13x7)
        (s13x7 :overlap s13x6)
        (document-creation-time :before s14d)
        (s14d :contained s14x)
        (s14x :after s14x4)
        (s14x :overlap s14x5)
        (s14x5 :after s14x6)
        (s14x5 :overlap s14x12)
        (s14x12 :after s14x17)
        (s14x17 :after s14x18)
        (s14x18 :after s14x20)
        (s14x18 :overlap s14x19)
        (s14d :after s14d2)
        (s14d2 :contained s14x24)
        (s14x24 :overlap s14x27)
        (s14x27 :overlap s14x26)
        (s14x24 :after s14x28)
        (s14x24 :after s14x13)
        (s14x13 :overlap s14x14)
        (s14x14 :overlap s14x38)
        (s14x14 :overlap s14x15)
        (s14x15 :before s14x41)
        (s14x41 :overlap s14x35)
        (s14x35 :overlap s14x45)
        (document-creation-time :before s15x12)
        (s15x12 :overlap s15x2)
        (s15x2 :after s15x4)
        (s15x4 :contained s15x)
        (s15x :after s15x5)
        (s15x5 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (s15x10 :overlap s15x28)
        (s15x28 :overlap s15x29))
    :modal ((root :modal author)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x17)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4x7)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x14)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-negative s6x3)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x15)
        (author :full-affirmative s6x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x17)
        (author :full-affirmative s8x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x3)
        (author :full-affirmative s10x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x6)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x10)
        (author :neutral-affirmative s11e)
        (author :full-affirmative s11x8)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12e)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x11)
        (author :full-negative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x23)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x26)
        (author :full-affirmative s13x28)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x9)
        (author :full-negative s13x6)
        (author :full-affirmative s13x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x20)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x18)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x12)
        (author :full-affirmative s14x26)
        (author :full-affirmative s14x28)
        (author :full-negative s14x27)
        (author :full-affirmative s14x24)
        (author :full-affirmative s14i2)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x38)
        (author :full-affirmative s14x14)
        (author :full-affirmative s14x35)
        (author :full-negative s14x35)
        (author :full-affirmative s14x41)
        (author :full-negative s14x15)
        (root :modal author)
        (s15i3 :full-affirmative s15x11)
        (root :modal author)
        (author :full-affirmative s15x2)
        (author :full-negative s15x)
        (author :full-affirmative s15x29)
        (author :full-negative s15x28)
        (author :full-affirmative s15x23)
        (author :full-affirmative s15x11)
        (s15i3 :full-negative s15x28))
    :coref ((s8c :same-entity s9x9)
        (s8x5 :same-event s13x20)))

### Differences between run 1 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 地 :part and; and; 倾泻-01 :aspect process; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; and :op2 形容-03; 遇-01 :frequency temporal-quantity
  you have, the gold does not: and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-03; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵 ... (10 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :mod 各; 各; city :part 区; 降-03 :temporal 起; 降-03 :mod 普遍; 降-03 :cause 影响-01; 云带 :possessor natural-disaster; name :op1 "风暴"; name :op2 "海葵" ... (12 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; 漂浮-01 :aspect state
  you have, the gold does not: and :op1 identity-91; building :mod 邻近; 邻近; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; and; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; city; city :name name; name :op1 "香港"; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01 ... (8 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :mod 几乎; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 直至 :op1 date-entity; date-entity; date-entity :dayperiod 下午 ... (11 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: and :op1 发出-01; 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 发出-01 :ARG1 信号; 信号 :mod 警告; 警告; 信号 :mod and; and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色 ... (18 more)
  you have, the gold does not: consecutive; consecutive :op1 发出-01; 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 气象; 发出-01 :ARG1 and; and :op1 信号; 信号 :mod 黄色; and :op2 信号; 信号; 信号 :mod 暴雨; 暴雨; 信号 :mod 红色 ... (20 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :op1 启动-01; 启动-01 :ARG0 政府; 政府; and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :polarity -; 上班-01 :aspect state; ordinal-entity :unit 次; 次; and :op2 指-02 ... (21 more)
  you have, the gold does not: consecutive :op1 启动-01; 启动-01 :ARG0 government-organization; name :op1 "政府"; consecutive :op2 停课-01; 学校 :place 港; consecutive :op3 需要-02; 需要-02; 需要-02 :polarity -; 需要-02 :ARG0 上班族; 上班族 :quant 大部分; 需要-02 :ARG2 上班-01; 上班-01 :aspect performance; 需要-02 :aspect state; consecutive :op4 指-02 ... (25 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录 ... (12 more)
  you have, the gold does not: consecutive; consecutive :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; rate-entity-91 :ARG1 雨量; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时; 录得-01 :temporal between; between ... (15 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河 :quant 1; 隔-01 :aspect state; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; and :cause 遭遇-01; and; and :op1 困-01; 约 :quant 100; 困-01 :ARG2 站内 ... (9 more)
  you have, the gold does not: city :mod 隔; 隔; 隔 :quant 一; 一; 隔 :unit 河; 出入口 :possessor station; station :place city-district; and :op3 困-01; 约 :op1 100; 困-01 :ARG2 内; 内; 内 :op1 station; 困-01 :aspect performance; and :op4 停-01 ... (7 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 高; 高 :mod 新; 高 :range 以来; 纪录 :quant 有; 有 ... (6 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :quote 表示-01; 排洪-01 :aspect performance; 开始-01 :mod 会; 会; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :quote 表示-01; 开始-01 :aspect performance ... (3 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; and :op2 联络-01; 部门 :mod 各; 联络-01 :ARG2 准备-02 ... (13 more)
  you have, the gold does not: date-entity :time h00m00; h00m00; 排洪-01 :aspect performance; date-entity :time h23m44; h23m44; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 通知-01 :quote 指-02; 通知-01 :aspect performance; 接获-01 :quote 指-02; 提早-01 :quote 指-02 ... (21 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; rate-entity-91 :ARG3 temporal-quantity; have-value-91 :ARG2 rate-entity-91 ... (14 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 达到-01; 达到-01 :ARG0 概率; 概率 :quant 0.002; 概率 :source 记载; 记载; 记载 :mod 过往 ... (14 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; 提及-01 :ARG1 遇-01; 遇-01 :ARG1 大雨 ... (27 more)
  you have, the gold does not: 大-01 :ARG1 雨势; 大-01 :topic 雨; 雨; 雨 :mod 这; 这; 大-01 :degree intensifier; 大-01 :quote 说-01; 提及-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; identity-91 :ARG2 遇-01 ... (42 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; 宣布-01 :ARG0 政府; 政府; 宣布-01 :temporal date-entity; date-entity :time 05h30m; 05h30m; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; 呼吁-01 :ARG0 政府 ... (57 more)
  you have, the gold does not: 宣布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; 启动-01 :ARG0 government-organization; 启动-01 :temporal date-entity; date-entity :time h05m30; h05m30; but-91 :ARG1 要求-02; 要求-02 :ARG0 government-organization; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01 ... (61 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 情况 :mod 明显; 明显 ... (9 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :place 中; 中; 中 :op1 暴雨; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :ARG1 have-reason-91; 必要-01 :ARG1 告知-01; 情况 :mod 如此; 明显-01 :ARG1 情况 ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (document-creation-time :before 启动-01(s6)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (document-creation-time :before 指-02(s6)) ... (105 more)
  you have, the gold does not: (重创-01(s1) :overlap 浸-01(s1)); (重创-01(s1) :overlap 倾泻-01(s1)); (重创-01(s1) :overlap 启动-01(s1)); (启动-01(s1) :overlap 形容-03(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-03(s2)); (降-03(s2) :overlap 影响-01(s2)); (降-03(s2) :overlap 涌入-01(s2)); (重创-01(s1) :after 降-03(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before date-entity(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (淹没-01(s3) :overlap identity-91(s3)); (降-03(s2) :after 淹没-01(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (暂停-01(s4) :overlap 需要-02(s4)); (需要-02(s4) :overlap 关闭-01(s4)); (淹没-01(s3) :after 暂停-01(s4)); (author :full-affirmative 需要-02(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (暂停-01(s4) :after 发出-01(s5)); (document-creation-time :before date-entity(s6)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 需要-02(s6)) ... (114 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 地 :part and; and; 倾泻-01 :aspect process; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; and :op2 形容-03; 遇-01 :frequency temporal-quantity
  you have, the gold does not: 倾泻-01 :aspect performance; and :op3 启动-01; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; and :op4 形容-03; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91 ... (9 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :mod 各; 各; city :part 区; 降-03 :temporal 起; 降-03 :mod 普遍; 降-03 :cause 影响-01; 云带 :mod natural-disaster; name :op1 "风暴"; name :op2 "海葵" ... (10 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; 漂浮-01 :aspect state
  you have, the gold does not: and :op1 identity-91; 邻近-01 :ARG1 building; 邻近-01 :ARG2 地铁站; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; and :op4 漂浮-01; and; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; city; city :name name; name :op1 "香港"; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01 ... (10 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :quant 所有; 服务 :mod and; and; 暂停-01 :mod 几乎; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 直至 :op1 date-entity; date-entity; date-entity :dayperiod 下午 ... (9 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 发出-01 :ARG1 信号; 信号 :mod 暴雨; 信号 :mod and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别 ... (14 more)
  you have, the gold does not: 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 机构; 机构; 机构 :mod 气象; 发出-01 :ARG1 and; and :op1 信号; 信号 :mod 黄色; 信号 :topic 暴雨; and :op2 信号; 信号; 信号 :mod 红色; 信号 :mod 警告 ... (22 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 启动-01 :ARG0 政府; 政府; and :cause 启动-01; and :op1 停课-01; 停课-01; 停课-01 :ARG0 学校; 港 :possessor 学校; 港; 港 :mod 全; 停课-01 :aspect performance; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :polarity -; 上班-01 :aspect state ... (20 more)
  you have, the gold does not: 启动-01 :ARG0 government-organization; name :op1 "政府"; and :op2 停-01; 停-01; 停-01 :ARG1 学校; 学校 :mod 全; 学校 :place city; city; city :name name; name; name :op1 "香港"; 停-01 :aspect performance; and :op3 需要-02; 需要-02 ... (25 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01; 录得-01 :ARG0 organization; organization; organization :name name; 录得-01 :ARG1 雨量; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :aspect performance ... (10 more)
  you have, the gold does not: and; and :op1 录-01; 录-01; 录-01 :ARG0 government-organization; government-organization; government-organization :name name; 录-01 :ARG1 雨量; rate-entity-91 :ARG1 雨量; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时 ... (15 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河 :quant 1; 隔-01 :aspect state; and :op2 遭遇-01; 出入口 :part station; 位于-01 :ARG1 city-district; city-district; city-district :name name; and :cause 遭遇-01; and; and :op1 困-01; 约 :quant 100 ... (13 more)
  you have, the gold does not: and :op2 位于-01; 位于-01 :ARG1 city; city; city :name name; 位于-01 :aspect state; and :op3 遭遇-01; station :part 出入口; and :op4 困-01; 约 :op1 100; 困-01 :ARG2 内; 内; 内 :op1 station; 困-01 :aspect performance; and :op5 停-01 ... (15 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 录得-01; 录得-01 :ARG1 降雨量; 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地; 录得-01 :temporal date-entity; 录得-01 :aspect performance
  you have, the gold does not: and; and :op1 录-01; 录-01; 录-01 :ARG1 降雨量; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; 录-01 :temporal date-entity; 录-01 :aspect performance; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 高 ... (6 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 表示-01 :temporal date-entity; date-entity; date-entity :weekday 星期五; 星期五; date-entity :dayperiod 午夜 ... (1 more)
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排-02; 排-02; 排-02 :ARG0 city; 排-02 :ARG1 洪; 洪; 排-02 :quote 表示-01; 开始-01 :temporal date-entity; date-entity :time h0m15; h0m15; 开始-01 :mod 会; 会 ... (5 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG1 排洪-01; 排洪-01; 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知 ... (22 more)
  you have, the gold does not: 预告-01 :ARG1 排-02; 排-02; 排-02 :ARG1 洪; 洪; 排-02 :temporal date-entity; date-entity :time h0m0; h0m0; 排-02 :aspect process; date-entity :time h23m44; h23m44; 指-02 :ARG1 接-01; 接-01; 接-01 :ARG0 官员; 接-01 :ARG1 通知-01 ... (27 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; rate-entity-91 :ARG3 temporal-quantity; have-value-91 :ARG2 rate-entity-91 ... (16 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 达到-01; 达到-01 :ARG0 概率; 概率 :quant 0.002; 达到-01 :manner 按照; 按照; 按照 :op1 雨量 ... (18 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; 提及-01 :ARG1 遇-01; 遇-01 :ARG1 大雨; 遇-01 :frequency rate-entity ... (39 more)
  you have, the gold does not: 说-01 :topic 大雨; 大雨 :mod 这; 这; 大雨 :unit 场; 场; 大-01 :ARG1 雨势; 大-01 :degree intensifier; 提及-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; identity-91 :ARG2 遇-01 ... (38 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 宣布-01 :ARG0 政府; 政府; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 停课-01; 停课-01 :ARG0 学校; 学校 :mod 所有; 停课-01 :aspect performance ... (54 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 and; 宣布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; 启动-01 :ARG0 government-organization; date-entity :time h5m30; h5m30; and :op2 要求-02; 要求-02 :ARG0 government-organization; 要求-02 :ARG1 学校; 学校 :quant 所有 ... (59 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; and :op2 说-01; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 情况 :mod 明显; 明显; 明显 :mod 如此; have-reason-91 :ARG1 必要-01 ... (4 more)
  you have, the gold does not: monetary-quantity :quant 150000000; 使用-01 :ARG2 搭建-01; 系统 :mod 紧急; and :op2 使用-01; 使用-01 :place 中; 中; 中 :op1 暴雨; 使用-01 :aspect performance; and :op3 说-01; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :ARG1 and ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (document-creation-time :before 启动-01(s6)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (document-creation-time :before 指-02(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)) ... (115 more)
  you have, the gold does not: (重创-01(s1) :overlap 启动-01(s1)); (重创-01(s1) :overlap 形容-03(s1)); (重创-01(s1) :overlap 遇-01(s1)); (重创-01(s1) :after 降-03(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-03(s2)); (降-03(s2) :overlap 影响-01(s2)); (降-03(s2) :overlap 涌入-01(s2)); (降-03(s2) :overlap 残留-01(s2)); (author :full-affirmative 降-03(s2)); (author :full-affirmative 残留-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (降-03(s2) :after 淹没-01(s3)); (document-creation-time :before date-entity(s3)); (淹没-01(s3) :overlap identity-91(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (淹没-01(s3) :overlap 邻近-01(s3)); (淹没-01(s3) :overlap include-91(s3)); (author :full-affirmative include-91(s3)); (洪水(s2) :same-entity 洪水(s3)); (淹没-01(s3) :after 暂停-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (暂停-01(s4) :overlap 关闭-01(s4)); (company(s2) :same-entity company(s4)); (暂停-01(s4) :after 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (暴雨(s2) :same-entity 暴雨(s5)) ... (131 more)

## Practice document 9 (zh-t0017)

The document, one sentence per line: the sentence number, a tab, its words.

1	2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 因 2021 年 军事 政变 和 随后 对 反 政变 抗议 活动 的 暴力 镇压 而 大幅 升级 。
2	截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。
3	一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。
4	截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 160 万 人 在 境内 流离失所 ， 超过 55,000 座 民用 建筑 被 摧毁 。
5	联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。
6	政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。
7	到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。
8	在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。
9	2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。
10	独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 主要 人口 中心 。
11	截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分之二 。
12	2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。
13	2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 联盟 在 该 国 西部 发动 大规模 叛军 攻势 ， 即 1027 行动 ； 在 2023 年 11 月 28 日 之前 ， 该 行动 成功 占领 了 80 个 基地 、 220 个 军政府 阵地 和 几个 城镇 。
14	2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 钦 邦 北部 重新 爆发 冲突 。
15	起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 收复 ）， 并 于 2024 年 1 月 上旬 占领 了 果敢 自治区 首府 老街 。
16	1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1w / war
            :name (s1n / name :op1 "缅甸" :op2 "内战")
            :temporal (s1t / 至今 :op1 (s1d / date-entity :year 2021))
            :ARG1-of (s1c / 称为-01
                :ARG2 (s1x / and
                    :op1 (s1x1 / war :name (s1xn / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
                    :op2 (s1x2 / war :name (s1xm / name :op1 "人民" :op2 "保卫战")))
                :aspect performance))
        :ARG2 (s1v / war
            :quant 1
            :unit (s1vu / 场)
            :mod (s1h / 持续)
            :ARG0-of (s1b / 伴随-01
                :ARG1 (s1nl / 内乱
                    :mod (s1cm / 缅甸)
                    :mod (s1lg / 长期))
                :aspect state))
        :aspect state)
    :op2 (s1u / 升级-01
        :ARG1 s1nl
        :mod (s1ds / 大幅)
        :cause (s1cu / and
            :op1 (s1p / 政变 :mod (s1jn / 军事) :temporal (s1py / date-entity :year 2021))
            :op2 (s1ys / 镇压-01
                :ARG1 (s1ac / 活动 :mod (s1zs / 抗议) :ARG1-of (s1fv / 反-01 :ARG1 s1p :aspect state))
                :mod (s1bl / 暴力)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2s / 投降-01
        :ARG1 (s2sol / 士兵 :quant (s2sq / 数千) :unit (s2su / 名))
        :manner (s2zh / 战-01 :polarity - :aspect performance)
        :temporal (s2j / 截至 :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :op2 (s2b / 包括-01
        :ARG0 s2sol
        :ARG1 (s2g / 将军 :quant 6 :unit (s2gu / 名)
            :part-of (s2o / armed-organization
                :name (s2on / name :op1 "国防军")
                :possessor (s2c / country :name (s2cn / name :op1 "缅甸"))
                :mod (s2y / 政权 :mod (s2yg / 该))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家 :quant 1 :unit (s3gu / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG1 (s3m / 军队 :possessor (s3mj / 缅军))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3j / 精良-01 :ARG1 s3m :aspect state)
        :op3 (s3y / 拥有-01
            :ARG0 s3m
            :ARG1 (s3x / and
                :op1 (s3ya / 盟友 :mod (s3xa / 外部))
                :op2 (s3yb / 资源 :mod (s3xb / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4un / international-organization :name (s4unn / name :op1 "联合国"))
    :ARG1 (s4a / and
        :op1 (s4x / exist-91
            :ARG1 (s4c / country :name (s4cn / name :op1 "缅甸"))
            :ARG2 (s4p / 人 :quant 17600000
                :ARG0-of (s4nd / 需要-01
                    :ARG1 (s4h / 援助-01 :mod (s4r / 人道))
                    :aspect state))
            :range (s4yl / 以来 :op1 (s4pz / 政变 :temporal (s4dy / date-entity :year 2021 :month 2)))
            :aspect state)
        :op2 (s4lf / 流离失所-01
            :ARG0 (s4q / 人 :quant 1600000)
            :place (s4in / 境内)
            :aspect state)
        :op3 (s4d / 摧毁-01
            :ARG1 (s4bd / 建筑 :quant (s4ch / 超过 :op1 55000) :unit (s4bu / 座) :mod (s4mj / 民用))
            :aspect performance))
    :temporal (s4tt / 截至 :op1 (s4dd / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 表示-01
    :ARG0 (s5o / international-organization
        :name (s5on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5e / 逃往-01
        :mod (s5yi / 已)
        :ARG0 (s5p / 人 :quant (s5pq / 多 :op1 40000))
        :ARG1 (s5n / 邻国
            :ARG2-of (s5inc / include-91
                :ARG1 (s5and / and
                    :op1 (s5c1 / country :name (s5c1n / name :op1 "孟加拉"))
                    :op2 (s5c2 / country :name (s5c2n / name :op1 "印度"))
                    :op3 (s5c3 / country :name (s5c3n / name :op1 "泰国"))
                    :op4 (s5dd / 等))))
        :quote s5r
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6k / 开始-01
        :ARG1 (s6l / 联合-01
            :ARG1 (s6o / 反对派)
            :place (s6pz / 周围 :op1 (s6g / government-organization
                :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect performance)
        :temporal (s6hh / 后 :op1 (s6p / 政变))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6j / 进攻-01
            :ARG0 s6o
            :ARG1 (s6m / 军政府))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s6o2 / 反对派)
    :ARG1 (s7bt / but-91
        :ARG1 (s7t / 领土 :mod (s7dq / 大片))
        :ARG2 (s7x / 稀少-01 :ARG1 (s7p / 人口) :aspect state))
    :temporal (s7l / 到 :op1 (s7d / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / have-cause-91
    :ARG1 (s8e / 驱逐-01
        :ARG1 (s8p / 人 :quant (s8q / 数万))
        :aspect performance)
    :ARG2 (s8x / 袭击-01
        :ARG0 (s8m / 军政府)
        :place (s8v / and
            :op1 (s8vi / 村庄 :quant (s8qa / 许多))
            :op2 (s8t / 城镇))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9hr / have-org-role-91
            :ARG2 (s9go / government-organization
                :name (s9gn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG0 s9p
            :mod (s9st / 稳定)
            :ARG1 (s9q / 镇区 :quant (s9ov / 超过 :op1 (s9sf / 三分之一)))
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9j / 际 :op1 (s9w / 周年 :quant (s9nq / 两) :mod (s9pz / 政变)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10p / 指出-01
        :ARG0 (s10o / 观察员 :mod (s10ob / 独立))
        :ARG1 (s10h / 高-01
            :ARG1 (s10sh / 数字 :mod (s10st / 实际))
            :mod (s10k / 可能)
            :mod (s10mu / 多)
            :aspect state))
        :aspect performance)
    :op2 (s10b / but-91
        :ARG1 (s10c / 控制-01
            :ARG0 (s10mj / 缅军)
            :ARG1 (s10t / 镇区 :quant 72 :unit (s10tu / 个)
                :part-of (s10zh / 中 :op1 (s10ts / 镇区 :quant 330 :unit (s10su / 个))))
            :mod (s10oy / 只有)
            :mod (s10re / 仍)
            :aspect state)
        :ARG2 (s10i / 包括-01
            :ARG0 (s10zj / 镇区 :mod (s10zx / 这些))
            :ARG1 (s10cn / 中心 :quant (s10qa / 所有) :mod (s10ma / 主要) :mod (s10rk / 人口))
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11k / 控制-01
        :ARG0 (s11mj / 缅军)
        :ARG1 (s11t / 领土
            :quant (s11bu / 不到 :op1 (s11pc / percentage-entity :value 40))
            :possessor (s11g / 国 :mod (s11gg / 该)))
        :temporal (s11tt / 截至 :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect performance)
    :ARG2 (s11c / 坚称-01
        :ARG0 (s11ty / person :refer-person 3rd :refer-number plural)
        :ARG1 (s11k2 / 控制-01
            :ARG0 s11ty
            :ARG1 (s11z / 乡镇 :quant (s11yy / 约 :op1 (s11sg / 三分之二))
                :part-of (s11zw / 乡镇 :quant 330 :unit (s11zu / 个)
                    :possessor (s11g2 / 国 :mod (s11gh / 该))))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12z / 占领-01
        :ARG0 (s12o / armed-organization
            :name (s12on / name :op1 "钦兰" :op2 "国防军")
            :possessor (s12st / state :name (s12stn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区 :quant (s12dq / 大部分)
            :possessor (s12bg / 邦 :mod (s12bb / 该)))
        :temporal (s12h / 下半年 :part-of (s12y / date-entity :year 2023))
        :aspect performance)
    :op2 (s12e / exist-91
        :mod (s12jn / 仅)
        :ARG1 (s12and / and
            :op1 (s12c / 地区 :mod (s12cy / 城市))
            :op2 (s12bd / 沿线 :op1 (s12bi / 边境 :mod (s12im / 印缅))))
        :ARG2 (s12f / 分子 :quant (s12sf / 少数) :mod (s12wk / 顽固))
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :ARG0 (s13mj / 缅军)
        :ARG1 (s13m / 面临-01
            :ARG0 s13mj
            :ARG1 (s13q / 问题 :mod (s13rl / 人力))
            :aspect performance)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13pn / 普遍-01
        :degree intensifier
        :ARG1 (s13qq / 情况 :mod (s13and2 / and
            :op1 (s13kx / 开小差-01 :ARG0 s13mj :aspect performance)
            :op3 (s13lo / 低落-01 :ARG1 (s13sg / 士气) :aspect state)))
        :aspect state)
    :op3 (s13fa / 发动-01
        :ARG0 (s13and / and
            :op1 (s13pd / armed-organization :name (s13pdn / name :op1 "人民" :op2 "防卫军"))
            :op2 (s13tb / armed-organization :name (s13tbn / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13g / 攻势 :mod (s13dm / 大规模) :mod (s13bl / 叛军)
            :ARG1-of (s13id / identity-91
                :ARG2 (s13ac / war :name (s13acn / name :op1 "1027" :op2 "行动"))))
        :place (s13w / 西部 :part-of (s13gn / 国 :mod (s13gg / 该)))
        :aspect performance)
    :op4 (s13ov / 占领-01
        :ARG0 s13ac
        :mod (s13ch / 成功)
        :ARG1 (s13ez / and
            :op1 (s13bs / 基地 :quant 80 :unit (s13bu / 个))
            :op2 (s13ab / 阵地 :quant 220 :unit (s13au / 个) :mod (s13jz / 军政府))
            :op3 (s13ct / 城镇 :quant (s13jg / 几个)))
        :temporal (s13zh / 之前 :op1 (s13dd / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG0 (s14yl / 反攻 :quant (s14yq / 一系列)
        :ARG0-of (s14yb / 包括-01
            :ARG1 (s14and / and
                :op1 (s14wr / war
                    :name (s14wn / name :op1 "1111" :op2 "行动")
                    :topic (s14wj / 围困-01
                        :ARG1 (s14cp / city :name (s14cn / name :op1 "垒固") :mod (s14sy / 首府))
                        :aspect performance))
                :op2 (s14bf / 爆发-01
                    :ARG0 (s14bu / 部队 :ARG0-of (s14fq / 反-01 :ARG1 (s14jh / 军政府)))
                    :ARG1 (s14ct / 冲突)
                    :place (s14pl / and
                        :op1 (s14ry / state :name (s14rn / name :op1 "若开"))
                        :op2 (s14bj / 北部 :part-of (s14kn / state :name (s14kn2 / name :op1 "钦"))))
                    :mod (s14cc / 重新)
                    :aspect performance)))))
    :temporal (s14ax / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15v / 夺取-01
        :ARG0 (s15q / 武装 :ARG0-of (s15fg / 反-01 :ARG1 (s15jz / 军政府)))
        :ARG1 (s15cs / city :name (s15cn / name :op1 "高林") :mod (s15xj / 县级)
            :part-of (s15ld / local-region :name (s15ldn / name :op1 "实皆" :op2 "地区")))
        :cause (s15ap / 攻势 :source (s15w / war :name (s15wn / name :op1 "1027" :op2 "行动")))
        :temporal (s15sh / 上旬 :part-of (s15dt / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s15k / 收复-01
        :ARG0 (s15bs / 部队 :mod (s15mg / 军政府))
        :ARG1 s15cs
        :temporal (s15hh / 后 :op1 s15v)
        :aspect performance)
    :op3 (s15p / 占领-01
        :ARG0 s15q
        :ARG1 (s15ct / city
            :name (s15ctn / name :op1 "老街")
            :mod (s15sy / 首府 :part-of (s15ry / territory :name (s15rn / name :op1 "果敢" :op2 "自治区"))))
        :temporal (s15sj / 上旬 :part-of (s15dd / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16j / 进行-02
        :ARG1 (s16w / war :name (s16wn / name :op1 "1027" :op2 "行动"))
        :temporal (s16hh / 后 :op1 (s16t / 停火-01
            :place (s16bz / 北部 :part-of (s16st / state :name (s16sn / name :op1 "掸邦")))
            :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16di / 地区 :ARG2-of (s16inc / include-91
            :ARG1 (s16and / and
                :op1 (s16cc / city :name (s16cn / name :op1 "谬杭"))
                :op2 (s16d / 等))))
        :ARG1 (s16sh / 手 :possessor (s16ar / armed-organization
            :name (s16an / name :op1 "若开" :op2 "军")
            :mod (s16bu / 部队)))
        :temporal (s16dt / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s2s)
               (s2d :overlap s2s)
               (document-creation-time :before s4e)
               (s4dd :overlap s4e)
               (document-creation-time :before s5r)
               (document-creation-time :before s6k)
               (document-creation-time :before s7c)
               (s7d :overlap s7c)
               (document-creation-time :before s8c)
               (document-creation-time :before s9a)
               (s9d :overlap s9a)
               (document-creation-time :before s10p)
               (document-creation-time :before s11c)
               (s11d :overlap s11k)
               (document-creation-time :before s12z)
               (document-creation-time :before s13k)
               (s13d :overlap s13k)
               (s13dd :overlap s13ov)
               (document-creation-time :before s14f)
               (s14d1 :overlap s14f)
               (document-creation-time :before s15v)
               (s15dt :overlap s15v)
               (document-creation-time :before s16j)
               (s16dt :overlap s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1c)
            (author :full-affirmative s1b)
            (author :full-affirmative s1u)
            (author :full-affirmative s1ys)
            (author :full-affirmative s1fv)
            (author :full-affirmative s2s)
            (author :full-negative s2zh)
            (author :full-affirmative s2b)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3j)
            (author :full-affirmative s3y)
            (author :full-affirmative s4e)
            (author :full-affirmative s4x)
            (author :full-affirmative s4lf)
            (author :full-affirmative s4d)
            (author :full-affirmative s4nd)
            (author :full-affirmative s4h)
            (author :full-affirmative s5r)
            (author :full-affirmative s5e)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6f)
            (author :full-affirmative s6j)
            (author :full-affirmative s7c)
            (author :full-affirmative s7x)
            (author :full-affirmative s8c)
            (author :full-affirmative s8e)
            (author :full-affirmative s8x)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s10p)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10c)
            (author :full-affirmative s10i)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c)
            (author :full-affirmative s11k2)
            (author :full-affirmative s12z)
            (author :full-affirmative s12e)
            (author :full-affirmative s13k)
            (author :full-affirmative s13m)
            (author :full-affirmative s13pn)
            (author :full-affirmative s13lo)
            (author :full-affirmative s13fa)
            (author :full-affirmative s13ov)
            (author :full-affirmative s14f)
            (author :full-affirmative s14bf)
            (author :full-affirmative s14yb)
            (author :full-affirmative s14wj)
            (author :full-affirmative s15v)
            (author :full-affirmative s15k)
            (author :full-affirmative s15p)
            (author :full-affirmative s16j)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s3mj :same-entity s10mj)
            (s10mj :same-entity s11mj)
            (s11mj :same-entity s11ty)
            (s11mj :same-entity s13mj)
            (s1cm :same-entity s2c)
            (s2c :same-entity s4c)
            (s6m :same-entity s8m)
            (s8m :same-entity s14jh)
            (s14jh :same-entity s15jz)
            (s1p :same-event s4pz)
            (s4pz :same-event s6p)
            (s6p :same-event s9pz)
            (s13ac :same-event s15w)
            (s13ac :same-event s16w)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1w / war
            :name (s1n / name :op1 "缅甸" :op2 "内战")
            :temporal (s1t / 至今 :op1 (s1d / date-entity :year 2021))
            :ARG1-of (s1c / 称为-01
                :mod (s1ao / 也)
                :ARG2 (s1cw / and
                    :op1 (s1w2 / war :name (s1n2 / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
                    :op2 (s1w3 / war :name (s1n3 / name :op1 "人民" :op2 "保卫战")))
                :aspect state)))
        :ARG2 (s1x / 内战
            :quant 1
            :unit (s1u / 场)
            :ARG1-of (s1f / 伴随-01
                :ARG2 (s1ni / 内乱
                    :mod (s1lg / 长期)
                    :place (s1co / country :name (s1cn / name :op1 "缅甸")))
                :aspect state)
            :ARG1-of (s1h / 持续-01 :aspect state))
        :aspect state)
    :op2 (s1up / 升级-01
        :ARG0 s1ni
        :mod (s1da / 大幅)
        :cause (s1cz / and
            :op1 (s1ko / 政变 :mod (s1jun / 军事) :temporal s1d)
            :op2 (s1zy / 镇压-01
                :mod (s1bl / 暴力)
                :ARG1 (s1pr / 活动 :ARG1-of (s1an / 抗议-01 :ARG2 s1ko :aspect activity))
                :temporal (s1sb / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2t / 投降-01
    :ARG0 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2n / 名)
        :ARG0-of (s2b / 包括-01
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2gn / 名)
                :possessor (s2o / armed-organization
                    :name (s2on / name :op1 "国防军")
                    :possessor (s2c / country :name (s2cn / name :op1 "缅甸"))
                    :mod (s2rg / 政权 :mod (s2gd / 该)))
                :aspect state)
            :aspect state))
    :manner (s2m / 战-01 :polarity - :aspect performance)
    :aspect performance
    :temporal (s2tt / 截至 :op1 (s2d / date-entity :year 2024 :month 2)))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家 :quant (s3q / 一) :unit (s3g / 群))
    :ARG1 (s3a / and
        :op1 (s3s / 强大-01
            :ARG1 (s3m / 军队 :possessor (s3c / country :name (s3cn / name :op1 "缅甸")))
            :mod (s3r / 仍然)
            :aspect state
            :quote s3w)
        :op2 (s3e / 装备-01
            :ARG1 s3m
            :mod (s3j / 精良)
            :aspect state
            :quote s3w)
        :op3 (s3h / 拥有-01
            :ARG0 s3m
            :ARG1 (s3x / and
                :op1 (s3y / 盟友 :mod (s3yo / 外部))
                :op2 (s3z / 资源 :mod (s3zj / 经济)))
            :aspect state
            :quote s3w))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4un / international-organization :name (s4unn / name :op1 "联合国"))
    :ARG1 (s4a / and
        :op1 (s4ex / exist-91
            :ARG1 (s4c / country :name (s4cn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 17600000
                :unit (s4pu / 人)
                :ARG0-of (s4n / 需要-01
                    :ARG1 (s4aid / 援助 :mod (s4rd / 人道))
                    :aspect state))
            :range (s4yl / 以来 :op1 (s4d3 / date-entity :year 2021 :month 2))
            :aspect state)
        :op2 (s4lf / 流离失所-01
            :ARG0 (s4q / 人 :quant 1600000 :unit (s4qu / 人))
            :place (s4in / 境内 :op1 s4c)
            :aspect state)
        :op3 (s4dm / 摧毁-01
            :ARG1 (s4bd / 建筑
                :quant (s4ch / 超过 :op1 55000)
                :unit (s4zu / 座)
                :mod (s4mu / 民用))
            :aspect performance))
    :temporal (s4tt / 截至 :op1 (s4d2 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5o / international-organization
        :name (s5on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / 人 :quant (s5duo / 多 :op1 40000) :unit (s5pu / 人))
        :ARG1 (s5n / 邻国
            :ARG2-of (s5i / include-91
                :ARG1 (s5and / and
                    :op1 (s5c1 / country :name (s5cn1 / name :op1 "孟加拉"))
                    :op2 (s5c2 / country :name (s5cn2 / name :op1 "印度"))
                    :op3 (s5c3 / country :name (s5cn3 / name :op1 "泰国"))
                    :op4 (s5dd / 等))))
        :mod (s5ad / 已)
        :aspect performance)
    :aspect performance
    :quote s5b)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6j / 开始-01
        :ARG1 (s6u / 联合-03
            :ARG1 (s6o / 反对派)
            :place (s6p / 周围 :op1 (s6g / government-organization
                :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :temporal (s6z / 后 :op1 (s6c / 政变))
            :aspect performance)
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6h / 进攻-01
            :ARG0 s6o
            :ARG1 (s6mil / government-organization :name (s6milN / name :op1 "军政府")))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7da / 大片)
        :ARG1-of (s7x / 稀少-01 :ARG1 (s7p / 人口) :aspect state))
    :temporal (s7d / 到 :op1 (s7y / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8d / 驱逐-01
        :ARG1 (s8p / 人 :quant (s8sw / 数万) :unit (s8pu / 人))
        :aspect performance)
    :ARG2 (s8a / 袭击-01
        :ARG0 (s8g / government-organization :name (s8gn / name :op1 "军政府"))
        :place (s8v / and
            :op1 (s8vc / 村庄 :quant (s8xu / 许多))
            :op2 (s8c / 城镇))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9pn / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-91
            :ARG2 (s9go / government-organization
                :name (s9gn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9c / 控制-01
            :ARG0 s9p
            :ARG1 (s9t / 镇区
                :quant (s9ch / 超过 :op1 (s9sn / 三分之一)))
            :mod (s9st / 稳定)
            :aspect state)
        :aspect state)
    :temporal (s9j / 际 :op1 (s9an / 周年
        :quant (s9lg / 两)
        :mod (s9cz / 政变)
        :temporal (s9d / date-entity :year 2023 :month 2)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10o / 观察员 :mod (s10du / 独立))
    :ARG1 (s10and / and
        :op1 (s10h / 高-01
            :ARG1 (s10d / 数字 :mod (s10sj / 实际))
            :mod (s10ke / 可能)
            :quant (s10duo / 多)
            :aspect state)
        :op2 (s10bu / but-91
            :ARG1 (s10p / 包括-01
                :ARG0 (s10tz / 镇区 :mod (s10zx / 这些))
                :ARG1 (s10zh / 中心
                    :quant (s10su / 所有)
                    :mod (s10zy / 主要)
                    :mod (s10rk / 人口))
                :aspect state)
            :ARG2 (s10c / 控制-01
                :ARG0 (s10j / 军队 :possessor (s10cn / country :name (s10cnn / name :op1 "缅甸")))
                :ARG1 (s10t / 镇区
                    :quant 72
                    :unit (s10tu / 个)
                    :mod (s10zl / 只有)
                    :part-of (s10tt / 镇区 :quant 330 :unit (s10ta / 个)))
                :mod (s10re / 仍)
                :aspect state))))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11k / 坚称-01
        :ARG0 (s11a / 军队 :possessor (s11cn / country :name (s11cnn / name :op1 "缅甸")))
        :ARG1 (s11cc / 控制-01
            :ARG0 s11a
            :ARG1 (s11tn / 乡镇
                :quant (s11yue / 约 :op1 (s11sf / 三分之二))
                :part-of (s11zz / 乡镇
                    :quant 330
                    :unit (s11zu / 个)
                    :part-of (s11gg / 国家 :mod (s11gd / 该))))
            :aspect state)
        :aspect performance)
    :ARG2 (s11c / 控制-01
        :ARG0 s11a
        :ARG1 (s11t / 领土
            :possessor s11gg
            :quant (s11q / 不到 :op1 (s11pe / percentage-entity :value 40)))
        :temporal (s11d / 截至 :op1 (s11dd / date-entity :year 2023 :month 10))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 占领-01
        :ARG0 (s12o / armed-organization
            :name (s12on / name :op1 "钦兰" :op2 "国防军")
            :possessor (s12st / state :name (s12stn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区 :quant (s12dp / 大部分) :part-of s12st)
        :temporal (s12h / 下半年 :part-of (s12y / date-entity :year 2023))
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x / and
            :op1 (s12c / 地区 :mod (s12cy / 城市))
            :op2 (s12z / 沿线 :op1 (s12bo / 边境 :mod (s12ip / 印缅))))
        :ARG2 (s12f / 分子 :quant (s12sq / 少数) :mod (s12gu / 顽固))
        :mod (s12j / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :ARG1 (s13m / 面临-01
            :ARG0 (s13c / 军队 :possessor (s13cn / country :name (s13cnn / name :op1 "缅甸")))
            :ARG1 (s13p / 问题 :mod (s13rl / 人力)))
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13g / 普遍-01
        :ARG1 (s13q / and
            :op1 (s13x / 开小差-00 :aspect activity)
            :op2 (s13y / 低落-01 :ARG1 (s13z / 士气) :aspect state))
        :degree intensifier
        :aspect state)
    :op3 (s13e / 恰逢-00
        :ARG1 (s13fn / 发动-01
            :ARG0 (s13and / and
                :op1 (s13pdf / armed-organization :name (s13pn / name :op1 "人民" :op2 "防卫军"))
                :op3 (s13tb / organization :name (s13tn / name :op1 "三兄弟" :op2 "联盟")))
            :ARG1 (s13o / 攻势
                :mod (s13dm / 大规模)
                :mod (s13lb / 叛军)
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13w / war :name (s13wn / name :op1 "1027" :op2 "行动"))))
            :place (s13wx / 西部 :part-of (s13gu / 国家 :mod (s13gd / 该)))
            :aspect performance)
        :aspect performance)
    :op4 (s13f / 占领-01
        :ARG0 s13w
        :ARG1 (s13and2 / and
            :op1 (s13b / 基地 :quant 80 :unit (s13bu / 个))
            :op2 (s13ar / 阵地
                :quant 220
                :unit (s13au / 个)
                :possessor (s13jf / government-organization :name (s13jn / name :op1 "军政府")))
            :op3 (s13ct / 城镇 :quant (s13jj / 几个)))
        :mod (s13cg / 成功)
        :temporal (s13zq / 之前 :op1 (s13dd / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14i / 包括-01
    :ARG0 (s14r / 反攻-01
        :quant (s14yx / 一系列)
        :temporal (s14and / and
            :op1 (s14d / date-entity :year 2023 :month 10)
            :op2 (s14e / date-entity :year 2023 :month 11))
        :aspect performance)
    :ARG1 (s14a / and
        :op1 (s14x / 围困-01
            :ARG1 (s14c / city
                :name (s14cn / name :op1 "垒固")
                :ARG1-of (s14id / identity-91 :ARG2 (s14hp / 首府 :mod (s14s / 州))))
            :ARG1-of (s14wi / identity-91 :ARG2 (s14wr / war :name (s14wrn / name :op1 "1111" :op2 "行动")))
            :aspect performance)
        :op2 (s14b / 爆发-01
            :ARG0 (s14t / 部队 :ARG1-of (s14fa / 反-01 :ARG1 (s14gv / government-organization :name (s14gn / name :op1 "军政府"))))
            :ARG1 (s14cf / 冲突)
            :place (s14pl / and
                :op1 (s14st / state :name (s14stn / name :op1 "若开"))
                :op2 (s14bf / 北部 :part-of (s14st2 / state :name (s14st2n / name :op1 "钦"))))
            :mod (s14cx / 重新)
            :aspect performance)))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15l / 夺取-01
        :ARG0 (s15w / 武装 :ARG1-of (s15fn / 反-01 :ARG1 (s15gv / government-organization :name (s15gn / name :op1 "军政府"))))
        :ARG1 (s15g / city
            :name (s15gnm / name :op1 "高林")
            :mod (s15xj / 县级)
            :part-of (s15lr / local-region :name (s15lrn / name :op1 "实皆" :op2 "地区")))
        :place (s15xia / 下 :op1 (s15ot / 攻势 :source (s15w2 / war :name (s15w2n / name :op1 "1027" :op2 "行动"))))
        :temporal (s15t / 上旬 :part-of (s15td / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s15r / 收复-01
        :ARG0 (s15sd / 部队 :possessor (s15sg / government-organization :name (s15sgn / name :op1 "军政府")))
        :ARG1 s15g
        :temporal (s15hu / 后 :op1 s15l)
        :aspect performance)
    :op3 (s15o / 占领-01
        :ARG0 s15w
        :ARG1 (s15c / city
            :name (s15cn / name :op1 "老街")
            :ARG1-of (s15id / identity-91
                :ARG2 (s15sh / 首府
                    :part-of (s15ka / local-region :name (s15kan / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15u / 上旬 :part-of (s15d / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :ARG1 (s16j / 进行-02
            :ARG1 (s16w / war :name (s16wn / name :op1 "1027" :op2 "行动"))
            :temporal (s16hu / 后 :op1 (s16t / 停火-01
                :ARG0 s16w
                :place (s16bei / 北部 :part-of (s16sb / state :name (s16sbn / name :op1 "掸邦"))))) 
            :aspect activity)
        :aspect state)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区 :ARG2-of (s16i / include-91
            :ARG1 (s16and / and
                :op1 (s16cy / city :name (s16cyn / name :op1 "谬杭"))
                :op2 (s16dg / 等))))
        :ARG1 (s16h / 手 :possessor (s16ar / armed-organization :name (s16arn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16dt / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1up)
        (s1up :after s2t)
        (s2t :after s3w)
        (s3w :after s4e)
        (s4e :after s5b)
        (s5b :after s6j)
        (s6j :after s7c)
        (s7c :after s8h)
        (s8h :after s9a)
        (s9a :after s10a)
        (s10a :after s11c)
        (s11c :after s12p)
        (s12p :after s13k)
        (s13k :after s14i)
        (s14i :after s15a)
        (s15l :after s16c)
        (document-creation-time :before s2d)
        (s2d :overlap s2t)
        (s4tt :overlap s4e)
        (s1up :overlap s1zy)
        (s1up :overlap s1f)
        (s1up :overlap s1h)
        (s1up :overlap s1an)
        (s3w :overlap s3s)
        (s3w :overlap s3e)
        (s3w :overlap s3h)
        (s4e :overlap s4ex)
        (s4e :overlap s4n)
        (s4e :overlap s4lf)
        (s4e :overlap s4dm)
        (s5b :overlap s5f)
        (s6j :overlap s6u)
        (s6j :overlap s6f)
        (s6f :overlap s6h)
        (s7c :overlap s7x)
        (s8h :overlap s8d)
        (s8h :overlap s8a)
        (s9a :overlap s9l)
        (s9l :overlap s9c)
        (s10a :overlap s10h)
        (s10a :overlap s10c)
        (s10a :overlap s10p)
        (s11c :overlap s11cc)
        (s11k :overlap s11cc)
        (s12p :overlap s12e)
        (s13k :overlap s13m)
        (s13k :overlap s13g)
        (s13e :overlap s13fn)
        (s13e :overlap s13f)
        (s14i :overlap s14r)
        (s14i :overlap s14x)
        (s14i :overlap s14b)
        (s15l :overlap s15r)
        (s15l :overlap s15o)
        (s16c :overlap s16j)
        (s16c :overlap s16l)
        (s16t :after s16j))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1c)
        (author :full-affirmative s1f)
        (author :full-affirmative s1h)
        (author :full-affirmative s1up)
        (author :full-affirmative s1zy)
        (author :full-affirmative s1an)
        (author :full-affirmative s2t)
        (author :full-negative s2m)
        (author :full-affirmative s2b)
        (author :full-affirmative s3w)
        (author :full-affirmative s3s)
        (author :full-affirmative s3e)
        (author :full-affirmative s3h)
        (author :full-affirmative s4e)
        (author :full-affirmative s4ex)
        (author :full-affirmative s4n)
        (author :full-affirmative s4lf)
        (author :full-affirmative s4dm)
        (author :full-affirmative s5b)
        (author :full-affirmative s5f)
        (author :full-affirmative s6j)
        (author :full-affirmative s6u)
        (author :full-affirmative s6f)
        (author :full-affirmative s6h)
        (author :full-affirmative s7c)
        (author :full-affirmative s7x)
        (author :full-affirmative s8h)
        (author :full-affirmative s8d)
        (author :full-affirmative s8a)
        (author :full-affirmative s9a)
        (author :full-affirmative s9l)
        (author :full-affirmative s9c)
        (author :full-affirmative s10a)
        (author :neutral-affirmative s10h)
        (author :full-affirmative s10c)
        (author :full-affirmative s10p)
        (author :full-affirmative s11k)
        (author :full-affirmative s11cc)
        (author :full-affirmative s11c)
        (author :full-affirmative s12p)
        (author :full-affirmative s12e)
        (author :full-affirmative s13k)
        (author :full-affirmative s13m)
        (author :full-affirmative s13g)
        (author :full-affirmative s13e)
        (author :full-affirmative s13fn)
        (author :full-affirmative s13f)
        (author :full-affirmative s14i)
        (author :full-affirmative s14r)
        (author :full-affirmative s14x)
        (author :full-affirmative s14b)
        (author :full-affirmative s15l)
        (author :full-affirmative s15r)
        (author :full-affirmative s15o)
        (author :full-affirmative s16c)
        (author :full-affirmative s16j)
        (author :full-affirmative s16t)
        (author :full-affirmative s16l))
    :coref ((s6mil :same-entity s8g)
        (s6o :same-entity s7o)
        (s4un :same-entity s5o)
        (s3m :same-entity s11a)
        (s11a :same-entity s13c)
        (s13w :same-event s15w2)
        (s13w :same-event s16w)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1w / war
            :name (s1n4 / name
                :op1 "缅甸"
                :op2 "内战")
            :ARG1-of (s1x10 / 称为-01
                :ARG2 (s1a2 / and
                    :op1 (s1x19 / 缅甸春季革命)
                    :op2 (s1x4 / 人民保卫战))
                :aspect state
                :mod (s1x / 也))
            :temporal (s1x7 / 至今-01
                :op1 (s1d / date-entity
                    :year 2021)))
        :ARG2 (s1x2 / 内战
            :ARG0-of (s1x3 / 持续-01
                :aspect activity)
            :unit (s1x8 / 场)
            :quant 1
            :ARG1-of (s1x5 / 伴随-01
                :ARG0 (s1x14 / 内乱
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "缅甸"))
                    :mod (s1x17 / 长期))
                :aspect activity)))
    :ARG2 (s1h / have-cause-91
        :ARG1 (s1x24 / 升级-02
            :ARG0 (s1x18 / 内乱
                :place (s1c2 / country
                    :name (s1n2 / name
                        :op1 "缅甸")))
            :extent (s1x25 / 大幅)
            :aspect performance)
        :ARG2 (s1a5 / and
            :op1 (s1x15 / 政变-01
                :mod (s1x16 / 军事)
                :year 2021
                :aspect performance)
            :op2 (s1x11 / 镇压-01
                :ARG1 (s1x13 / 活动
                    :mod (s1x21 / 抗议)
                    :topic (s1x26 / 反政变))
                :manner (s1x12 / 暴力)
                :aspect performance
                :mod (s1x9 / 随后)))))

# ::snt 2
# sentence level graph:
(s2x / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2x2 / 士兵
            :unit (s2x3 / 名)
            :quant (s2x4 / 数千))
        :op2 (s2h / have-org-role-91
            :ARG1 (s2o / organization
                :name (s2n / name
                    :op1 "缅甸"
                    :op2 "国防军")
                :possessor-of (s2x9 / 政权
                    :mod (s2x6 / 该
                        :refer-person 3rd
                        :refer-number singular)))
            :ARG2 (s2x8 / 将军
                :quant 6
                :unit (s2x7 / 名)))
        :mod (s2x5 / 包括))
    :aspect performance
    :temporal (s2x11 / 截至
        :op1 (s2d2 / date-entity
            :year 2024
            :month 2)))

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3x2 / 观察家
        :unit (s3x3 / 群)
        :quant 1)
    :ARG1 (s3a / and
        :op1 (s3a3 / and
            :op1 (s3x13 / 强大-01
                :ARG0 (s3x5 / 军队
                    :part (s3m2 / military
                        :name (s3n2 / name
                            :op1 "缅军")))
                :aspect state)
            :op2 (s3x14 / 精良-01
                :ARG0-of (s3x15 / 装备)
                :aspect state)
            :mod (s3x4 / 仍然))
        :op2 (s3h2 / have-91
            :ARG0 s3x5
            :ARG1 (s3a2 / and
                :op1 (s3x8 / 盟友
                    :mod (s3x9 / 外部))
                :op2 (s3x10 / 资源
                    :mod (s3x11 / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (s4i2 / international-organization
        :name (s4n / name
            :op1 "联合国"
            :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x2 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4x20 / 1760万)
                :unit (s4x21 / 人))
            :ARG1 (s4x11 / 援助
                :mod (s4x12 / 人道))
            :aspect state)
        :op2 (s4x3 / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4x9 / 160万)
                :unit (s4x10 / 人))
            :place (s4x15 / 境内)
            :aspect state)
        :op3 (s4x4 / 摧毁-01
            :ARG1 (s4x16 / 建筑
                :mod (s4x17 / 民用)
                :unit (s4x18 / 座)
                :quant (s4x5 / 55000
                    :mod (s4x6 / 超过)))
            :aspect performance))
    :temporal (s4x7 / 自
        :time (s4d / date-entity
            :year 2021
            :month 2)
        :temporal-of (s4x8 / 政变-01))
    :temporal (s4x19 / 截至
        :time (s4d2 / date-entity
            :year 2023
            :month 3))
    :aspect performance
    :place (s4c2 / country
        :name (s4n2 / name
            :op1 "缅甸")))

# ::snt 5
# sentence level graph:
(s5x / 表示-01
    :ARG0 (s5i2 / international-organization
        :name (s5n / name
            :op1 "联合国"
            :op2 "人道"
            :op3 "事务"
            :op4 "协调"
            :op5 "厅"
            :op6 "（"
            :op7 "UNOCHA"
            :op8 "）"))
    :ARG1 (s5x2 / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5x4 / 4万多)
            :unit (s5x3 / 人)
            :mod (s5x6 / 已)
            :aspect performance)
        :ARG1 (s5x5 / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name
                        :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name
                        :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name
                        :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

# ::snt 7
# sentence level graph:
(s7x / 控制-01
    :ARG0 (s7x2 / 反对派)
    :ARG1 (s7x3 / 领土
        :mod (s7b / but-91
            :op1 (s7x7 / 大片)
            :op2 (s7x8 / 稀少-01
                :ARG0-of (s7x9 / 人口))))
    :aspect performance
    :temporal (s7x4 / 到
        :op1 (s7d / date-entity
            :year 2022)))

# ::snt 8
# sentence level graph:
(s8x / 导致-01
    :ARG1 (s8x2 / 袭击-01
        :ARG0 (s8x9 / 军政府)
        :place (s8a / and
            :op1 (s8x4 / 村庄)
            :op2 (s8x5 / 城镇)
            :quant (s8x3 / 许多))
        :aspect performance)
    :ARG2 (s8x6 / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8x10 / 数万)
            :unit (s8x11 / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9i / individual-person
        :name (s9n / name
            :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / organization
                :name (s9n2 / name
                    :op1 "国家"
                    :op2 "行政"
                    :op3 "委员会"))
            :ARG3 (s9x2 / 主席)))
    :ARG1 (s9x6 / 失去-01
        :ARG1 (s9x3 / 控制-01
            :ARG1 (s9x7 / 镇区
                :quant (s9x11 / 三分之一
                    :mod (s9x12 / 超过)))
            :aspect performance
            :manner (s9x5 / 稳定))
        :aspect performance)
    :temporal (s9d / date-entity
        :year 2023
        :month 2
        :temporal-of (s9x8 / 政变-01
            :quant 2
            :unit (s9x13 / 周年)
            :mod (s9x4 / 际)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 观察员
        :mod (s10x3 / 独立))
    :ARG1 (s10a / and
        :op1 (s10x4 / 高-02
            :ARG1 (s10x5 / 数字
                :mod (s10x6 / 实际))
            :degree (s10x9 / 得多)
            :aspect state
            :mod (s10x8 / 要)
            :mod (s10x7 / 可能))
        :op2 (s10x10 / 控制-01
            :ARG0 (s10x11 / 缅军)
            :ARG1 (s10x12 / 镇区
                :quant 72
                :unit (s10x13 / 个)
                :mod (s10x16 / 只有)
                :part (s10i2 / implicit-argument
                    :quant 330
                    :unit (s10x14 / 个)))
            :concession (s10x17 / 包括-01
                :ARG1 (s10x18 / 镇区
                    :quant (s10x19 / 这些))
                :ARG2 (s10x20 / 中心
                    :quant (s10x21 / 所有)
                    :mod (s10x22 / 主要)
                    :mod (s10x23 / 人口))
                :aspect state)
            :aspect activity
            :mod (s10x15 / 仍))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11x / 控制-01
        :ARG0 (s11x4 / 缅军)
        :ARG1 (s11x10 / 领土
            :quant (s11x11 / 不到-01
                :ARG0 (s11p / percentage-entity
                    :value 40))
            :possessor-of (s11x12 / 该国
                :refer-number singular))
        :aspect performance
        :temporal (s11x9 / 截至
            :op1 (s11d2 / date-entity
                :year 2023
                :month 10)))
    :ARG2 (s11x2 / 坚称-01
        :ARG0 (s11p2 / person
            :refer-person 3rd
            :refer-number plural
            :mod (s11x7 / 自己))
        :ARG1 (s11x3 / 控制-02
            :ARG1 (s11x5 / 乡镇
                :unit (s11x13 / 个)
                :possessor s11x12
                :quant (s11x6 / 三分之二
                    :ratio-of 330))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name
                :op1 "钦兰"
                :op2 "国防军")
            :possessor-of (s12x4 / 钦邦))
        :ARG1 (s12x5 / 地区
            :quant (s12x6 / 大部分)
            :possessor-of (s12x7 / 该邦
                :refer-number singular))
        :temporal (s12x17 / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x14 / 分子
            :mod (s12x15 / 顽固)
            :quant (s12x16 / 少数))
        :place (s12a2 / and
            :op1 (s12x3 / 城市
                :mod (s12x8 / 地区))
            :op2 (s12x11 / 边境
                :mod (s12x13 / 沿线)
                :possessor-of (s12c2 / country-region
                    :name (s12n3 / name
                        :op1 "印缅"))))
        :aspect state
        :mod (s12x2 / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13a2 / and
        :op1 (s13x / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name
                    :op1 "缅军"))
            :ARG1 (s13x2 / 问题
                :mod (s13x3 / 人力))
            :ARG1-of (s13x4 / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity
                :year 2023
                :month 10)
            :aspect state)
        :op2 (s13x5 / 普遍-01
            :degree (s13x6 / 极为)
            :ARG0-of (s13x7 / 情况
                :mod (s13a3 / and
                    :op1 (s13x8 / 开小差-00)
                    :op2 (s13x9 / 低落-01
                        :ARG0 (s13x10 / 士气))))
            :aspect state)
        :temporal (s13x29 / 恰逢
            :op1 (s13x11 / 发动-01
                :ARG0 (s13a4 / and
                    :op1 (s13m3 / military
                        :name (s13n4 / name
                            :op1 "人民"
                            :op2 "防卫军"
                            :op3 "PDF"))
                    :op2 (s13m2 / military
                        :name (s13n3 / name
                            :op1 "三兄弟"
                            :op2 "联盟")))
                :ARG1 (s13x15 / 攻势
                    :mod (s13x16 / 大规模)
                    :mod (s13x30 / 叛军)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n2 / name
                                :op1 "1027"
                                :op2 "行动"))))
                :aspect activity
                :place (s13x13 / 该国
                    :part-of (s13x14 / 西部)
                    :refer-number singular))))
    :op2 (s13x17 / 占领-01
        :ARG1 (s13a5 / and
            :op1 (s13x23 / 基地
                :quant 80
                :unit (s13x24 / 个))
            :op2 (s13x21 / 阵地
                :quant 220
                :unit (s13x22 / 个)
                :possessor-of (s13x28 / 军政府))
            :op3 (s13x25 / 城镇
                :unit (s13x26 / 个)
                :quant (s13x27 / 几)))
        :duration (s13x18 / 行动
            :mod (s13x19 / 该
                :refer-number singular))
        :manner (s13x20 / 成功)
        :temporal (s13x12 / 之前
            :op1 (s13d3 / date-entity
                :year 2023
                :month 11
                :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14x4 / 一系列)
        :place (s14a3 / and
            :op1 (s14m2 / military
                :name (s14n5 / name
                    :op1 "若开"
                    :op2 "邦"))
            :op2 (s14s2 / state
                :name (s14n6 / name
                    :op1 "钦"
                    :op2 "邦")))
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14a2 / and
                :op1 (s14w / war
                    :name (s14n4 / name
                        :op1 "1111"
                        :op2 "行动")
                    :place (s14c / city
                        :name (s14n2 / name
                            :op1 "垒固")
                        :mod (s14x8 / 首府)
                        :part (s14s3 / state
                            :name (s14n7 / name
                                :op1 "围困"
                                :op2 "州"))))
                :op2 (s14x2 / 爆发-01
                    :ARG0 (s14x6 / 部队
                        :mod (s14x7 / 反军政府))
                    :ARG1 (s14x5 / 冲突)
                    :aspect performance
                    :ARG0-of (s14x3 / 重新-01)))))
    :aspect performance
    :temporal (s14d / date-entity
        :year 2023
        :month (s14a4 / and
            :op1 10
            :op2 11)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15m / military
            :name (s15n4 / name
                :op1 "反"
                :op2 "军政府"
                :op3 "武装"))
        :ARG1 (s15l / 城镇
            :name (s15n / name
                :op1 "高林")
            :place (s15d / 地区
                :name (s15x4 / 实皆))
            :level (s15x3 / 县级)
            :ARG1-of (s15x5 / 收复-01
                :ARG0 (s15x7 / 部队
                    :possessor-of (s15m2 / military
                        :name (s15n2 / name
                            :op1 "军政府")))
                :temporal (s15x6 / 后)))
        :temporal (s15t / date-entity
            :year 2023
            :month 11
            :part-of (s15x8 / 上旬))
        :aspect performance
        :start (s15o / 攻势
            :mod (s15w / war
                :name (s15n5 / name
                    :op1 "1027"
                    :op2 "行动"))
            :mod (s15x9 / 起自)))
    :op2 (s15x2 / 占领-01
        :ARG1 (s15c / 首府
            :name (s15n3 / name
                :op1 "老街")
            :place (s15z / 自治区
                :name (s15x10 / 果敢)))
        :time (s15t2 / date-entity
            :year 2024
            :month 1
            :part-of (s15x11 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i2)
        (document-creation-time :before s1x15)
        (s1x15 :after s1x11)
        (document-creation-time :overlap s2x)
        (document-creation-time :before s3x)
        (document-creation-time :overlap s3x13)
        (document-creation-time :overlap s3x14)
        (document-creation-time :before s4x)
        (document-creation-time :before s4x2)
        (document-creation-time :before s4x3)
        (document-creation-time :before s4x4)
        (document-creation-time :before s5x)
        (document-creation-time :before s5x2)
        (document-creation-time :before s7x)
        (document-creation-time :before s8x)
        (document-creation-time :before s8x2)
        (document-creation-time :before s8x6)
        (s8x2 :after s8x6)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x6)
        (s6x13 :before s9x8)
        (document-creation-time :before s10x)
        (document-creation-time :overlap s10x4)
        (document-creation-time :overlap s10x17)
        (document-creation-time :before s11x2)
        (document-creation-time :before s11x)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x8)
        (document-creation-time :before s13x)
        (document-creation-time :before s13x5)
        (document-creation-time :before s13x11)
        (document-creation-time :before s13x17)
        (s13d :after s13x17)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x2)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x2)
        (s15x :after s15x2)
        (document-creation-time :before s16x2)
        (document-creation-time :before s16x7)
        (s15x2 :after s16x7))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x21)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x5)
        (root :modal author)
        (author :full-negative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :neutral-affirmative s10x4)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x10)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x3)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x8)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x5)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x17)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x2)
        (root :modal author)
        (author :full-affirmative s16x2)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x9))
    :coref ((s6x2 :same-entity s7x2)
        (s8x9 :same-entity s6x16)
        (s4c2 :same-entity s11x9)
        (s4c2 :same-entity s11x12)
        (s11p2 :subset-of s11x7)))

### Differences between run 1 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :aspect state; 称为-01 :mod 也; 也; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; identity-91 :ARG2 内战; 内战; 持续-01 :ARG0 内战 ... (33 more)
  you have, the gold does not: and :op1 identity-91; war :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 war; war; war :name name; name :op2 "春季"; name :op3 "革命"; and :op2 war; war; war :name name; name :op1 "人民"; name :op2 "保卫战" ... (30 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op2 "国防军"; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括 ... (3 more)
  you have, the gold does not: and :op1 投降-01; 投降-01; 投降-01 :ARG1 士兵; 投降-01 :manner 战-01; 战-01; 战-01 :polarity -; 战-01 :aspect performance; 投降-01 :temporal 截至; 投降-01 :aspect performance; and :op2 包括-01; 包括-01; 包括-01 :ARG0 士兵; 包括-01 :ARG1 将军; armed-organization :part 将军 ... (9 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 强大-01 :ARG0 军队; 军队 :part military; military; military :name name; name; name :op1 "缅军"; 装备 :ARG0 精良-01; 装备; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and ... (2 more)
  you have, the gold does not: 强大-01 :ARG1 军队; 军队 :possessor 缅军; 缅军; 强大-01 :mod 仍然; 精良-01 :ARG1 军队; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万 ... (11 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 country; exist-91 :ARG2 人; 人 :quant 17600000; 需要-01 :ARG0 人; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; exist-91 :range 以来; 以来; 以来 :op1 政变; 政变; 政变 :temporal date-entity ... (6 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 邻国 :example and
  you have, the gold does not: 逃往-01 :mod 已; 逃往-01 :ARG0 人; 人 :quant 多; 多; 多 :op1 40000; include-91 :ARG2 邻国; include-91; include-91 :ARG1 and; and :op4 等; 等; 逃往-01 :quote 表示-01
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 联合-01 :aspect activity; consecutive :op2 发起-01; 进攻-01 :aspect performance; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; 后 :op1 政变-01; 政变-01; temporal-quantity :mod 里 ... (5 more)
  you have, the gold does not: and; and :op1 开始-01; 联合-01 :ARG1 反对派; 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :aspect performance; 开始-01 :temporal 后; 后 :op1 政变; 政变; and :op2 发起-01; 进攻-01 :ARG0 反对派
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 控制-01 :ARG1 领土; 领土 :mod but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 控制-01 :ARG1 but-91; but-91 :ARG1 领土; 领土 :mod 大片; but-91 :ARG2 稀少-01; 稀少-01 :ARG1 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; have-cause-91 :ARG2 袭击-01; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 控制-01 :mod 稳定; 镇区 :quant 超过; 超过 :op1 三分之一; 控制-01 :aspect state; 承认-01 :temporal 际; 际 :op1 周年; 周年 :quant 两; 两; 周年 :mod 政变 ... (1 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 指出-01 :ARG1 and; and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; and :op2 控制-01; 控制-01; 控制-01 :ARG0 缅军; 缅军 ... (30 more)
  you have, the gold does not: and :op1 指出-01; 指出-01 :ARG1 高-01; 高-01; 高-01 :ARG1 数字; 高-01 :mod 可能; 高-01 :mod 多; 多; 高-01 :aspect state; and :aspect performance
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; have-concession-91 :ARG2 坚称-01; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02; 控制-02; 控制-02 :ARG1 乡镇 ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 控制-01; 领土 :quant 不到; 不到; 不到 :op1 percentage-entity; 领土 :possessor 国; 国; 国 :mod 该; 该; but-91 :ARG2 坚称-01; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 person; 控制-01 :ARG1 乡镇 ... (12 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境 ... (5 more)
  you have, the gold does not: 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; armed-organization :possessor state; state; state :name name; name :op1 "钦邦"; 地区 :possessor 邦; 邦; 邦 :mod 该; 该; date-entity :part 下半年; date-entity; date-entity :year 2023 ... (8 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :ARG0 military; military; military :name name; name :op1 "缅军"; 面临-01 :temporal date-entity; 面临-01 :aspect state; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; and :op1 开小差-00; 开小差-00; and :op2 低落-01 ... (29 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 缅军; 缅军; 面临-01 :ARG0 缅军; 面临-01 :aspect performance; 开始-01 :temporal date-entity; 普遍-01 :degree intensifier; 普遍-01 :ARG1 情况; and :op1 开小差-01; 开小差-01; 开小差-01 :ARG0 缅军; 开小差-01 :aspect performance; and :op3 低落-01; 低落-01 :ARG1 士气 ... (19 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻 :place and; and :op1 military; military; military :name name; name :op2 "邦"; and :op2 state; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :part state; name ... (14 more)
  you have, the gold does not: 发生-01 :ARG0 反攻; 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; war :topic 围困-01; 围困-01; 围困-01 :ARG1 city; 围困-01 :aspect performance; 反-01 :ARG0 部队; 反-01; 反-01 :ARG1 军政府; 军政府; 爆发-01 :place and; and :op1 state ... (5 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (20 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 反-01 :ARG0 武装; 反-01; 反-01 :ARG1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name; name :op1 "实皆" ... (24 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 继续-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county ... (6 more)
  you have, the gold does not: and; and :op1 进行-02; 进行-02; 进行-02 :ARG1 war; 进行-02 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 进行-02 :aspect activity; and :op2 落入-01; include-91 :ARG2 地区; include-91 ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :before 写道-01(s3)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (反对派(s6) :same-entity 反对派(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)) ... (22 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 反-01(s1)); (document-creation-time :before 投降-01(s2)); (date-entity(s2) :overlap 投降-01(s2)); (author :full-affirmative 投降-01(s2)); (author :full-negative 战-01(s2)); (author :full-affirmative 包括-01(s2)); (缅甸(s1) :same-entity country(s2)); (author :full-affirmative 拥有-01(s3)); (date-entity(s4) :overlap 估计-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 援助-01(s4)); (country(s2) :same-entity country(s4)); (政变(s1) :same-event 政变(s4)); (document-creation-time :before 开始-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 联合-01(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻-01(s6)); (政变(s4) :same-event 政变(s6)); (date-entity(s7) :overlap 控制-01(s7)); (author :full-affirmative 稀少-01(s7)); (document-creation-time :before have-cause-91(s8)); (author :full-affirmative have-cause-91(s8)); (军政府(s6) :same-entity 军政府(s8)); (date-entity(s9) :overlap 承认-01(s9)); (政变(s6) :same-event 政变(s9)) ... (22 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; identity-91 :ARG2 内战; 持续-01 :ARG0 内战; 持续-01 :aspect activity; 伴随-01 :ARG0 内乱; 伴随-01 :aspect activity; and :ARG2 have-cause-91 ... (32 more)
  you have, the gold does not: and :op1 identity-91; war :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 war; war; war :name name; name :op2 "春季"; name :op3 "革命"; and :op2 war; war; war :name name; name :op1 "人民"; name :op2 "保卫战" ... (7 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op2 "国防军"; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军 ... (4 more)
  you have, the gold does not: 投降-01; 投降-01 :ARG0 士兵; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; 将军 :possessor armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; armed-organization :possessor country; country; country :name name; name; armed-organization :mod 政权 ... (8 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 观察家 :quant 1; and :op1 and; 强大-01 :ARG0 军队; 军队 :part military; military; military :name name; name :op1 "缅军"; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91 ... (5 more)
  you have, the gold does not: 观察家 :quant 一; 一; 强大-01 :ARG1 军队; 军队 :possessor country; country; country :name name; name :op1 "缅甸"; 强大-01 :mod 仍然; 强大-01 :quote 写道-01; and :op2 装备-01; 装备-01; 装备-01 :ARG1 军队; 装备-01 :mod 精良; 精良 ... (8 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 建筑 :quant 55000; 55000 ... (8 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 country; exist-91 :ARG2 人; 人 :quant 17600000; 人 :unit 人; 需要-01 :ARG0 人; exist-91 :range 以来; 以来; 以来 :op1 date-entity; exist-91 :aspect state; 流离失所-01 :ARG0 人; 人; 人 :quant 1600000 ... (6 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 邻国 :example and
  you have, the gold does not: 逃往-01 :ARG0 人; 人 :quant 多; 多; 多 :op1 40000; 人 :unit 人; 人; include-91 :ARG2 邻国; include-91; include-91 :ARG1 and; and :op4 等; 等; 逃往-01 :mod 已; 表示-01 :quote 表示-01
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 进攻-01 :ARG1 军政府; 军政府; 进攻-01 :aspect performance; consecutive :duration temporal-quantity; temporal-quantity ... (9 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :temporal 后; 后 :op1 政变; 政变; 联合-03 :aspect performance; and :op2 发起-01; 进攻-01 :ARG0 反对派; 进攻-01 :ARG1 government-organization ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 领土 :mod 大片; 稀少-01 :ARG1 领土; 稀少-01 :ARG1 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; 袭击-01 :ARG0 军政府; 军政府; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; 人 :unit 人; 人; have-cause-91 :ARG2 袭击-01; 袭击-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "军政府"; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 失去-01 :aspect performance; 承认-01 :temporal date-entity; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 镇区 :quant 超过; 超过 :op1 三分之一; 控制-01 :mod 稳定; 控制-01 :aspect state; 失去-01 :aspect state; 承认-01 :temporal 际; 际 :op1 周年; 周年 :quant 两; 两 ... (3 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :part implicit-argument; implicit-argument ... (7 more)
  you have, the gold does not: and :op1 高-01; 高-01; 高-01 :ARG1 数字; 高-01 :mod 可能; 高-01 :quant 多; 多; 高-01 :aspect state; and :op2 but-91; but-91; but-91 :ARG1 包括-01; 包括-01 :ARG0 镇区; 镇区 :mod 这些; 包括-01 :ARG1 中心; but-91 :ARG2 控制-01 ... (12 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person; person :refer-person 3rd ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 坚称-01; 坚称-01 :ARG0 军队; 军队; 军队 :possessor country; country; country :name name; name; name :op1 "缅甸"; 坚称-01 :ARG1 控制-01; 控制-01 :ARG0 军队; 控制-01 :ARG1 乡镇; 乡镇 :quant 约; 约 ... (17 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境 ... (5 more)
  you have, the gold does not: 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; armed-organization :possessor state; state; state :name name; name :op1 "钦邦"; state :part 地区; date-entity :part 下半年; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市 ... (5 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :ARG0 military; military; military :name name; name :op1 "缅军"; 面临-01 :temporal date-entity; 面临-01 :aspect state; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; 情况; 情况 :mod and; 低落-01 :ARG0 士气 ... (28 more)
  you have, the gold does not: and :op1 开始-01; 面临-01 :ARG0 军队; 军队; 军队 :possessor country; country; country :name name; name :op1 "缅甸"; 开始-01 :temporal date-entity; 普遍-01 :ARG1 and; 开小差-00 :aspect activity; 低落-01 :ARG1 士气; 低落-01 :aspect state; 普遍-01 :degree intensifier; and :op3 恰逢-00 ... (24 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01; 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; name :op2 "邦"; and :op2 state; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and ... (15 more)
  you have, the gold does not: 包括-01; 包括-01 :ARG0 反攻-01; 反攻-01; 反攻-01 :quant 一系列; 反攻-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :year 2023; date-entity :month 11; 反攻-01 :aspect performance; 包括-01 :ARG1 and; and :op1 围困-01 ... (24 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (19 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 反-01 :ARG1 武装; 反-01; 反-01 :ARG1 government-organization; government-organization; government-organization :name name; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name ... (33 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 停火-01 :aspect performance; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county ... (5 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 war; 进行-02 :temporal 后; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 进行-02 :aspect activity; 继续-01 :aspect state ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 镇压-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :before 写道-01(s3)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 表示-01(s5)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)) ... (31 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 投降-01(s2)); (author :full-affirmative 投降-01(s2)); (author :full-negative 战-01(s2)); (author :full-affirmative 包括-01(s2)); (投降-01(s2) :after 写道-01(s3)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 装备-01(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative 拥有-01(s3)); (写道-01(s3) :after 估计-01(s4)); (截至(s4) :overlap 估计-01(s4)); (估计-01(s4) :overlap exist-91(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-01(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (author :full-affirmative exist-91(s4)); (估计-01(s4) :after 表示-01(s5)); (表示-01(s5) :overlap 逃往-01(s5)); (international-organization(s4) :same-entity international-organization(s5)); (表示-01(s5) :after 开始-01(s6)); (开始-01(s6) :overlap 联合-03(s6)); (开始-01(s6) :overlap 发起-01(s6)); (发起-01(s6) :overlap 进攻-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 联合-03(s6)) ... (53 more)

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
