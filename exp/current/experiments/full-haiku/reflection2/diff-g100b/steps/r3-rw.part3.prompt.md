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

- Output only the annotation: one `# ::snt N` / `# sentence level graph:` block per sentence, then the document block. Never write prose, notes, "corrections", apologies or a summary saying the work is incomplete. Placeholders also break the parse. These have all been written: `:modal-placeholder-none`, `:name-of-placeholder-none`, `:name?`, `:mod?`, `:op?`, `:ARG0-of? )`, `s34pl2?`, `(用作-02? )`, `保持真我队-role`, `:ARG0-of ...`. So do variables you never defined, like `设计师-s7`, or a variable with no sentence prefix, like `and-x` or `s4and`. If you are unsure, still write a well-formed best guess.
- Never leave a sentence empty and never stop early. Last run left snt 8, 25 and 26 with no graph, and each empty graph loses every triple of its sentence. Each sentence gets exactly ONE rooted graph: never a second top-level graph (run 1 wrote two graphs for snt 35). Close every `(`. If one line holds two sentences, use one root: `multi-sentence` with `:snt1`/`:snt2`, or `and`.
- Every node, without exception, is `(variable / concept)`. This is still the biggest error in every run, and one bad node can make a whole sentence count as empty.
  - It covers `and`, `or`, `identity-91`, `have-org-role-91`, `have-rel-role-91`, `monetary-quantity`, `temporal-quantity`, `ordinal-entity`, `individual-person`, `name` and every bare word, wherever they sit. These were all written wrongly last run:
    - `:ARG1-of (identity-91 :ARG2 (monetary-quantity …))`
    - `:ARG1-of (have-org-role-91 …)`
    - `:example (and …)`
    - `:op1 (individual-person :name …)`
    - `:quant 所有`, `:mod 本`, `:mod 女`, `:unit 度`
    - `(地震)`
    - `(s21s / 花纹 布料)`
  - Write each of them as `(s9i / identity-91 …)`, `(s11u / 度)`, `(s2q / 所有)`. Before you output, check every `:role` line. What follows it must be one of these:
    - `(var / …)`
    - a variable already defined in that sentence
    - a quoted string
    - a number
    - `-` or `+`
  - A node used again in the same sentence is its variable alone. When the same noun is repeated, use one node and re-enter it.
  - Document-level triples may only use variables defined in the graphs. Never use a sentence number, a concept name, or a variable from another sentence's graph inside a graph.
- Use only roles from the spec. These have all been written and are all wrong:
  - `:poss` (use `:possessor`) and `:location` (use `:place`)
  - `:accompanist`, `:actor` on a verb that has a roleset, `:conj`, `:time` outside date-entity
  - `:publication`, `:tool`, `:destination`, `:benefactive`, `:audience`
  - anything ending in `?`
- Never write `有-00`, `有-01`, `是-01`, `能够-00`, `以-00`, `但-01`, `鉴于-00`, `结果-01`, `透过-00`, `重新-00` or `不会` as nodes.
  - Possession 有 → `have-91`. Existence 有 → `exist-91`.
  - 能够 and 可 are not nodes. 以 X 为 灵感 → `为-02`.
  - 但 → `but-91`. 鉴于 → `have-reason-91`.
  - 结果 and 重新 → `:mod`. 不会 → `:polarity -`.
- Put `:aspect` on every event in the graph, but not on have-org-role-91. Never put `:modal-strength` in the graph. Give modality at document level:
  - `(author :full-affirmative X)` for EVERY event, embedded ones included (relative clauses, purposes, identity-91, have-91, include-91, 提供-01 under a noun).
  - `:full-negative` for an event with `:polarity -`.
  - A bare 可/可以 meaning "can, may get, may choose" on an event → `(author :neutral-affirmative event)`. Gold: 冠军 可 得到 …, 可 选择 …, 能够 晋身. The guidelines also give permission neutral strength.
    - Only an event under an overt permission verb (批准 神父 可以 祝福) got `full-affirmative` in the gold.
  - 须 (gold pattern, used in every 须 sentence), with D the ARG0 of 须:
    - `(author :full-affirmative D)`
    - `(D :full-affirmative 须-node)`
    - `(须-node :unspecified E)` for each event E under 须
  - Never give a modal triple to a root `and`/`consecutive`/`but-91`, a person, a name or another non-event.
- Concepts are the Chinese tokens exactly as written, one token per concept.
  - Never translate them (no dollar, committee, earthquake).
  - Never split a single token: 本季 → `(本季)`, not `季 :mod 本`. Likewise 本集, 各季 (`各季 :temporal 以往`), 每队, 每位, 惠普公司 (`name :op1 "惠普公司"`), 美丽佳人 (`name :op1 "美丽佳人"`, not "美丽" "佳人" "杂志").
  - Never merge separate tokens: 团长 :mod 副, 总监 :mod 音乐, 人 :ARG0-of 建议-01, 者 :mod 同性恋, 计算机 :mod 笔记本 (not 笔记本计算机).
  - Recorded splits/merges in the gold:
    - 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod 下一场) :aspect process) :aspect process))`
    - 天主教堂 → `(教堂 :mod (天主))`
    - 非 传统 → `(非 :mod (传统))`
    - 不尊重 → `(尊重 :polarity -)`
    - 一部分 → `(部分 :quant 1)`
    - 优缺点 → `(and :op1 (优点) :op2 (缺点))`
  - A name keeps its tokens as they are: "海蒂·克隆", "提姆·冈恩", "所罗门·R·古根汉美术馆" and "解放军报" are each one `:op1`.
- Heading lines such as "争议 ：" → the bare noun `(s8a / 争议)`, with no sense and no aspect.
- Predicate senses: look the lemma up before writing -00. Senses checked so far:
  - 贴出-01 (not 贴-01; ARG2 the place posted to).
  - 失联-01, 半倒-01, 停驶-01, 外宿-01, 移除-01, 收礼-01 (gold uses -01).
  - 有关-01: 有关 X 的 Y → `(Y :ARG0-of (有关-01 :ARG2 X :aspect state))`.
  - 竞赛 modifying a noun → `竞赛-01`.
  - 剩下 的 X → `(X :ARG0-of (剩下-01 :aspect state))`.
  - 作为: 以 X 作为 材料 → `作为-01 :ARG1 X :ARG2 材料`. "X 作为 制服" (serves as) → `作为-02 :ARG0 X :ARG1 制服`.
  - 告知-01 (ARG1 content, ARG2 person told).
  - 位于 → `have-place-91 :ARG1 entity :ARG2 location`. A latitude is `(location :direction (北) :quant 23.77 :unit (度))`.
  - 进行: 以 X 形式 进行 → `进行-04 :ARG0 thing :manner (形式 :mod 队制)`, aspect performance. 进行 + activity noun → 进行-01 :ARG1 activity.
  - 做出 决定 → just `决定-01`.
  - 来到-01 (ARG0 comer, ARG1 place); 前往-01 and 赴-01 (ARG0, ARG1 goal).
  - 回到-01, 胜出-01, 包含-01 (ARG0 whole, ARG1 part; state), 用作-01 (ARG1 thing, ARG2 use; state), 协助-02 (ARG0 helper, ARG1 person helped, ARG2 task).
  - 有别于 Y → `有别-01 :ARG0 X :ARG1 Y`. 分为 两队 → `分-01 :ARG0 :ARG1 :ARG2 parts`. 争取 X → `争取-01 :ARG0 :ARG2 X`. 取代 Y 在 Z 的 位置 → `取代-01 :ARG0 :ARG1 Y :ARG2 位置`.
  - 称:
    - 称 "…" (says) → `称-02 :ARG0 :ARG1 content`.
    - 称 X 为 "…" (describes X as) → `称-01 :ARG0 :ARG1 X :ARG2`.
  - 认为-01 with ARG1 the clause.
  - 通过:
    - 通过 a test → 通过-03 + plain noun.
    - 通过 a law → 通过-01.
    - 通过 X 来 V → `V :manner X-event` (with 立法: `:medium`).
  - 获评/评为 → 评为-01 (ARG1 person, ARG2 title). 评选 为 → `评选-01 :ARG0 :ARG1 title :ARG2 person`. 评价 → 评价-02.
  - 满-02:
    - 未满 年龄 要求 → `满-02 :ARG0 (年龄) :ARG1 (要求) :polarity -`.
    - 未满 15 岁 的 他 → `他 :ARG0-of (满-02 :ARG1 temporal-quantity :polarity -)`.
  - 立法-01: 为 国歌 立法 → `:affectee 国歌`. 提案 is an event: `提案-01 :ARG0 :ARG1 (立法-01 …)`.
  - 以 X 为主 → `为主-01 :ARG0 whole :ARG1 main part`. 摸索-02, 了解-02, 反映-02, 渗透-01.
  - 最具 X → `具-01 :ARG1 X` (state). 受到 欢迎 → `受到-02 :ARG1 (欢迎 :mod 热烈)`. 理应 → `理应-00 :ARG0 event`.
  - 专访 → `专访-01 :ARG0 magazine :ARG1 person` (杂志 内页 专访 → `:mod (内页 :part (杂志))`).
  - 价值 X → `价值-01 :ARG1 monetary-quantity` (state). 给予-01 (ARG0 giver, ARG2 recipient).
  - 离谱 → `离谱-01 :ARG0 :degree intensifier`. 坚定-01 (state).
  - 不足 一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit 天) :aspect state))`.
  - 批准 a document → 批准-02; 批准 an act → 批准-01. 视 X 为 Y → `视-01 :ARG0 :ARG1 :ARG2`.
  - 阻止 someone from V → `阻止-02 :ARG0 :ARG1 party :ARG2 V`. 祝福 X 结合 → `祝福-01 :ARG1 (结合-01 :ARG1 X)`.
  - A noun use with no verb sense in context (接受 祝福, 有 缓和, 民事 结合) → plain noun.
  - 现任-01, 自办-01, 连任-01, 带队-01, 放到-01, 写下-01, 脱颖而出-01, 经历-01, 存在-01, 喝彩-01, 罹难-01, 受伤-01, 倒塌-01, 接触-00, 吹奏-00, 投选-00, 晋身-00 (ARG1 时装周), 尽显-00, 成长-01, 出生-01 :place.
- 遭/受到 + an event noun of damage or criticism → only that event, with the sufferer as ARG1:
  - 受到 不同 程度 的 损毁 → `(损毁-01 :ARG1 things :mod (程度 :mod 不同))`.
  - 遭 网友 批评 → `批评-01 :ARG0 网友`.
- People:
  - An overt 他 is `(individual-person :refer-person 3rd :refer-number singular)`.
  - 他们/其 referring to an organization or person already in the same sentence → re-enter that variable (结果 他们 选择 了 Michelle → `选择-01 :ARG0` the team node).
  - A dropped subject that is an entity of the same sentence → re-enter it. Otherwise use `(sX / implicit-argument)`. A passive with no agent gets no ARG0.
  - Named persons: `individual-person` in biographies and programme descriptions, `person` in news reports.
  - 我们 → `(person :refer-person 1st :refer-number plural)`; 咱 → `incl`.
  - 评审们 → `(评审 :refer-number plural)`.
  - 上帝, 人们, 老师, 别人 → plain concepts. 那些 人 → `(人 :mod (那些))`.
- Named entities:
  - A multi-token proper name of an organization, event or festival is ONE named entity with every token as an `:opN`:
    - 全国 政协, 中国 音乐家 协会, 全国 艺术 教育 委员会, 国务院
    - 南昌 国际 军乐 节 (festival)
    - Lexus GS 汽车 (vehicle)
    - 《中华 人民 共和国 国歌 法》 (law)
    - 美丽 佳人 杂志 (magazine "美丽" "佳人" "杂志")
    - 美丽佳人 美国版 → magazine "美丽佳人" "美国版"
  - A chain of place tokens is one named entity with all tokens: 台湾 花莲 县, 花莲 县 秀林 乡 和平 村, 全 台 → region. Exception: 山东 日照 → `city 日照 :place province 山东`.
  - A part of a place (近海, 东部) is a plain noun `:part-of` the place: `(近海 :part-of (county "台湾" "花莲" "县"))`.
  - Teams in a show (梦之队, 保持真我队) → `organization`, never `team`.
    - X 的 队员 → `(队员 :part-of org)`.
    - 选择 Y 加入 Z → `选择-01 :ARG1 (Y :ARG0-of (加入-01 :ARG1 Z))`.
    - 梦之队 的 设计师 → `(设计师 :part org)`.
  - A bare common noun stays a plain concept: 军乐团, 教育部, 临县 → `(县 :mod 临)`, 罗马 天主教会 → `(天主教会 :place 罗马)`. 天主教 教宗 方济各 → `have-org-role-91 :ARG2 (religious-organization "天主教") :ARG3 (教宗)`.
  - A sub-unit is a plain noun `:part` of the named body: `(政治部 :mod 总 :part (armed-organization "解放军"))`.
  - Types:
    - magazine, newspaper
    - region (台湾)
    - road
    - company (惠普公司, 欧莱雅, SPiN, 罗德与泰勒)
    - armed-organization (解放军)
    - country
    - university/school
    - museum (美术馆)
    - show (天桥 骄子 第十一季 → `show "天桥" "骄子" :ord (ordinal-entity :value 11 :unit 季)`)
    - festival
    - award (with `:ord` for 第四届)
    - law
    - earthquake (恒春 地震 → "恒春" "地震")
  - A quoted descriptive title is not an award: "德艺双馨 的 名师 名家" → `and` of 名师 and 名家, each `:mod` the one 德艺双馨 node.
  - A foreign name in brackets → `:ARG1-of (identity-91 :ARG2 (person :name …))`.
- Office and role nouns:
  - A post in an organization → `(post :ARG3-of (have-org-role-91 :ARG2 org))`, with no `:ARG1` inside.
  - The gold writes `have-org-role-91` and `have-rel-role-91` (not -92).
  - Spouse: `(X :ARG1-of (have-rel-role-91 :ARG2 husband :ARG4 (妻子)))`.
  - An ordinal of the body goes on the organization (`:ord (ordinal-entity :value 11 :unit 届)`). Several posts of one person → one have-org-role-91 with `:ARG3 (and …)`.
  - 中华 人民 共和国 军旅 指挥家 → `(指挥家 :ARG3-of (have-org-role-91 :ARG2 (军旅 :place country)))`.
- Biography openings: each apposed descriptor is its own `identity-91 :ARG1 X :ARG2 descriptor` (state) as an `:opN` of the root `and`.
  - X 人 → `(人 :place city)`.
  - 陆军 少将 军衔 → `(军衔 :ARG1-of (identity-91 :ARG2 (少将 :mod 陆军)))`.
- Copulas 是/为 → `identity-91 :ARG1 subject :ARG2 predicate`, with aspect state.
  - A noun apposed to a name → `(individual-person :ARG1-of (identity-91 :ARG2 名模))`.
  - "X 是 一个 有关 Y 的 节目，在 date 由 美国 首播" → root `identity-91`. The show carries `:ARG0-of (首播-01 :place (country 美国) :temporal date)`, and the 节目 node has `:quant 1 :unit (个)`.
  - "本次 挑战 是 [A，而 B] 的 生死战" → `(identity-91 :ARG1 挑战 :ARG2 (生死战 :ARG1-of (identity-91 :ARG2 (and :op1 A :op2 B))))`.
  - "本季 最后 一场 挑战" → `(挑战 :ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场)))`.
  - 本集 为 第十一季 回顾 → `(identity-91 :ARG1 本集 :ARG2 (回顾-01 :ARG1 (implicit-argument :ord …)))`.
- Holding posts:
  - 任/担任 → `:ARG1` post. Aspect is state over a span, performance for a single act of serving.
  - 现任 → 现任-01. A list of posts held one after another → `:ARG1 (consecutive …)`.
  - The span is `:duration (间 :op1 :op2)`. 至 X 不再 担任 → `(不再-01 :ARG0 (担任-01 …) :temporal (至 :op1 date))`.
- 联同/与/和 X (一同) V → `V :companion X`, with no 联同 node:
  - 联同 总监 担任 评审 → `担任-01 :companion 总监`.
  - 联同 冠军 设计师 胜出 的 模特儿 → `胜出-01 :companion 设计师`.
  - 联同 其 缝纫 助手 前往 → `前往-01 :companion 助手`.
- The show's setting phrase 本次 挑战 at the start of a clause, with or without 在 … 中 → `:place (挑战 :mod 本次)` on that clause's main event. Never `:temporal`, and never `:mod` on 设计师.
  - 本次 挑战 的 材料/优胜者 → `材料 :place 挑战` / `优胜者 :place 挑战`.
- A design made by X (其 设计, 优胜 设计, 自己 设计 风格) → the event `设计-01 :ARG0 X` (`:mod 优胜`), not a noun with `:possessor`.
- Quantities:
  - A classifier becomes `:unit` on its noun: `(设计师 :quant 16 :unit (位))`. Also 款, 名, 个, 辆, 部, 套, 则, 次, 所, 处, 份, 场. 一个/一位/一辆 → `:quant 1 :unit`.
  - 第 2 次 机会 → `:ord (ordinal-entity :value 2 :unit (次))`.
  - Money as digits plus a unit token stays as written: 5.6 万元 → `:quant 5.6 :unit (万元)`.
  - Money in Chinese numerals inside one token is converted: 五万美元 → `:quant 50000 :unit (美元)`; 一 万美元 → 10000.
  - 一些/许多/所有/几/多家/十余 → `:quant`. 每位/某/这/该/各 → `:mod`. 每队 设计师 → `(设计师 :part (每队))`.
  - Earthquake magnitude → `(seismic-quantity :quant 7.2 :unit (级))`. "7.0 以上" → `(seismic-quantity :quant 7.0 :scale (以上))`.
  - 发生 7 次 → `:mod (frequency-quantity :quant 7 :unit (次))` on the event.
  - Years, days, ages: temporal-quantity. `:age (temporal-quantity :quant 13 :unit 岁)`; 70 多岁 → `:age (多 :op1 70)`.
- "X 会 有 N 美元 的 预算 和 M 天 的 时间 完成 作品" → `(have-91 :ARG1 X :ARG2 (s9a2 / and :op1 (s9b / 预算 :ARG1-of (s9i / identity-91 :ARG2 (s9m / monetary-quantity :quant N :unit (s9u / 美元)) :aspect state)) :op2 (s9t / 时间 :ARG1-of (s9i2 / identity-91 :ARG2 (s9q / temporal-quantity :quant M :unit (s9d / 天)) :aspect state))) :purpose (s9c / 完成-01 :ARG0 X :ARG1 (s9w / 作品) :aspect performance) :aspect state)`.
  - Always have-91, never 有-00. Never make 完成 a separate `:op`.
  - With 预算 购买 Y 和 时间 完成 作品 → two have-91 under `and`, each with its own `:purpose`.
- Existence and properties:
  - 有 meaning "there is Y at X" → `exist-91 :ARG1 location :ARG2 theme`. 只 → `:mod`; 没有 → `:polarity -`.
  - A presentational 有 followed by a verb is not a node ("本季 有 16 位 设计师 争取 …" → `争取-01 :temporal 本季`).
  - An adjective predicate with no PropBank entry (人数 不均, 灾情 严重) → `have-mod-91`. 知名 → 知名-01.
- Subsets: X 当中 的 Y, and "N：A、B、C" naming members → `Y :ARG1-of (include-91 :ARG2 X)`.
- Relative clauses: the modified noun stays the node, with the verb as `:ARGn-of`.
  - 由 惠普公司 提供 的 软件 → `(软件 :ARG1-of (提供-01 :ARG0 company))`. Never make 提供-01 an `:op` of the list where the noun belongs.
  - 机会 to V → `(机会 :ARG1-of (identity-91 :ARG2 V))`.
  - 别人 休息 的 时间 → `时间 :duration-of 休息-01`.
  - X 的 Y: X is `:possessor` (person or organization) or `:mod`/`:topic` (thing).
  - Event nouns modifying a noun become events (国歌 的 使用 → 使用-01).
  - Quoted content after a noun → `(感慨 :ARG1-of (identity-91 :ARG2 content))`.
- Clause links:
  - 因为/由于/鉴于/所以 → `have-reason-91 :ARG1 result :ARG2 reason` (state), or on the main event as `:ARG1-of (have-reason-91 :ARG2 reason)`. Use `:reason` for short phrases.
  - A physical or situational cause → `:cause`:
    - 受 地震 影响 而 封闭 → `封闭-01 :cause (影响-01 :ARG0 地震)`.
    - 因 地震 发生 时 适逢 高峰，A 停驶，B 启动 → `(and :op1 A :op2 B :cause (适逢-01 :ARG1 时段 :temporal (时 :op1 发生-01)))`.
  - 但/虽然…但 joining two main clauses → `but-91 :ARG1 :ARG2`. A sentence-initial 但/不过 contrasting with the previous sentence → `(but-91 :ARG2 main)`.
    - "但 鉴于 …" opening a sentence: the gold has no but-91, only the have-reason-91.
    - A contrast inside reported content → `contrast-91`.
  - Narrative sequences (并, 之后, 随后, 结果, 从此) → `consecutive`. Parallel facts → `and`.
  - 进入 政界 参政 → `进入-01 :purpose 参政-01`. Sentence-initial 例如 → `have-example-91 :ARG2`.
  - 在 某些 情况 下 → `:condition`. 在 X 方面 → `:topic X`.
- Temporal clauses:
  - A clause with 后/之前/期间/截至/内 → `(后 :op1 event)` under `:temporal` on the main event. 工作 期间 → `(期间 :op1 (工作-01 :ARG0 X))`; 四个月内 → `(内 :op1 temporal-quantity)`.
  - 在 X 时 → the event directly under `:temporal`.
  - Time words (翌年, 事先, 早前, 其后, 最后, 后续, 当时) → their own concepts under `:temporal`.
- Time values:
  - The clock time is one quoted string in `:time` (`"7h58m09s"` in the gold).
  - 上午 → `:mod (上午)` on the event, not `:dayperiod`.
- Adverbs:
  - 先后, 曾, 才, 也, 还, 并, 都, 却, 同样, 分别, 只好, 不仅, 均, 结果, 一度, 全面 → `:mod`.
  - 再次, 多次 → `:frequency`.
  - 亲自, 一同 → `:manner`.
  - 开始 V → `开始-01 :ARG1 V`.
- Lists ending in 等: the head noun is the node, with `:example (sX / and :op1 … (sY / 等))`.
- Purpose and causatives:
  - 以 X 为 灵感，设计 Y → `(为-02 :ARG0 X :ARG1 灵感 :purpose 设计-01 :aspect state)`.
  - 以 X 作为 材料，设计 Y → `(作为-01 :ARG1 X :ARG2 材料 :purpose 设计-01)`.
  - 运用 X 设计 Y → `运用-01 :purpose 设计-01`.
  - 前往 X 汲取 灵感 设计 Y → `前往-01 :purpose (and 汲取-01 设计-01)`.
  - 为 X 设计 → `:affectee X`.
  - 让 → `让-02 :ARG1 causee :ARG2 event`. 呼吁 → `:ARG2 action`. 被 允许 V → `允许-01 :ARG1 V`.
- Modal words of the sentence:
  - 须 → `(须-01 :ARG0 subject :ARG1 event :aspect state)`.
  - 必须 → `必须-01 :ARG0 event` in normative text; drop it in reported speech.
  - 可/可以/能/能够/应该/会 are not concepts; 可能 → `:mod`. 不应/不能/不会 → `:polarity -`. 只能 → `:mod`.
- Aspect:
  - A single act is `performance`, even a programme rule ("所有 挑战赛 以 队制 形式 进行") or a prize to be won. Never call a single event `activity`.
  - These are `state`: norms, holding a post, possession, identity, 包含, 用作, 知名, 喜欢.
  - These are `habitual`: repeated acts over years and standing permissions.
  - These are `endeavor`: learning or self-teaching over a period.
- Reported speech (表示, 称, 宣布, 指出): the content is ARG1; no `:quote`.
- Document-level temporal:
  - Link each sentence's main event `(document-creation-time :before main)`. A description of what the programme is (snt 1 identity) is `:overlap`.
  - Link each date-entity to its event `(date :overlap event)`. No `root :contained` triples.
  - Link every other event of the sentence, embedded ones included, to the main event or the previous event with `:overlap`/`:before`/`:after`. Every event needs a temporal parent.
  - Never use entity nodes or `and` nodes as ends of temporal triples.
- Coreference:
  - Chain every entity mentioned again across sentences, always earlier `:same-entity` later, sentence by sentence. Never chain a node to itself, and never write both directions.
  - Cover people, places, organizations, magazines, companies, 本季 (and the show), teams, 评审 and the recurring 设计师 group.
  - Use entity variables only, never a name node.
  - A repeated event (the same 地震) is `:same-event`. A subgroup (剩下 的 十强 设计师) is `:subset-of` the group.

The practice material is given to you in 3 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 4 (zh-t0014)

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
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1o / religious-organization :name (s1on / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1bl / 祝福-01
            :ARG0 (s1sf / 神父)
            :ARG1 (s1ma / 结合-01
                :ARG1 (s1ps / 伴侣 :mod (s1ss / 同性)))
            :aspect habitual)
        :aspect performance)
    :op2 (s1r / 认为-01
        :ARG0 s1p
        :ARG1 (s1k / 考究-00
            :ARG1 s1ps
            :mod (s1d / 道德)
            :polarity -
            :temporal (s1sh / 时
                :op1 (s1gh / 获得-01
                    :ARG0 s1ps
                    :ARG1 (s1ad / and
                        :op1 (s1en / 恩典 :possessor (s1sd / 上帝))
                        :op2 (s1ci / 慈爱 :possessor s1sd))
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2c / 重申-01
        :ARG0 (s2p / person :name (s2n / name :op1 "方济各"))
        :ARG1 (s2and / and
            :op1 (s2ct / contrast-91
                :ARG1 (s2e / exist-91
                    :ARG1 (s2bt / 之间
                        :op1 (s2a / and
                            :op1 (s2m1 / 男 :quant 1)
                            :op2 (s2f1 / 女 :quant 1)))
                    :ARG2 (s2mar / 婚姻)
                    :mod (s2only / 只能)
                    :aspect state)
                :ARG2 (s2j / 进行-01
                    :ARG1 (s2rit / 仪式 :mod (s2bl / 祝福))
                    :companion (s2jh / 结合 :mod (s2mi / 民事))
                    :mod (s2t / 同时)
                    :polarity -
                    :aspect state))
            :op2 (s2ch / 出现-01
                :ARG1 (s2and2 / and
                    :op1 (s2fu / 服饰 :mod (s2wed / 婚礼))
                    :op2 (s2sg / 手势 :mod s2wed))
                :mod (s2yi / 亦)
                :polarity -
                :aspect state)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3p / person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91 :ARG3 (s3j / 教宗)))
        :ARG1 (s3al / 允许-01
            :ARG1 (s3bl / 祝福-01
                :ARG0 (s3sf / 神父)
                :ARG1 (s3ps / 伴侣 :mod (s3ss / 同性))
                :condition (s3q / 情况 :mod (s3sm / 某些))
                :aspect habitual)
            :aspect habitual)
        :aspect performance)
    :op2 (s3hy / 具有-01
        :ARG0 s3al
        :ARG1 (s3yi / 意义 :mod (s3zh / 重要))
        :affectee (s3sh / 社区
            :mod (s3tq / 同性恋)
            :place (s3tc / 天主教会 :place (s3lm / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4t / 表示-01
    :ARG0 (s4v / country :name (s4vn / name :op1 "梵蒂冈"))
    :ARG1 (s4and / and
        :op1 (s4c / contrast-91
            :ARG1 (s4al / 允许-01
                :ARG1 (s4bl / 祝福-01
                    :ARG0 (s4sf / 神父)
                    :ARG1 (s4and2 / and
                        :op1 (s4p1 / 伴侣 :mod (s4ts / 同性))
                        :op2 (s4p2 / 伴侣 :mod (s4fe / 非 :mod (s4cz / 传统))))
                    :condition (s4q / 情况 :mod (s4sm / 某些))
                    :aspect habitual)
                :aspect habitual)
            :ARG2 (s4cy / 成为-01
                :ARG0 s4bl
                :ARG1 (s4bf / 部分 :quant 1
                    :part-of (s4yi / 仪式 :mod (s4jt / 教堂 :mod (s4zs / 正式))))
                :polarity -
                :aspect state))
        :op2 (s4lx / 联系-02
            :ARG1 (s4or / or
                :op1 (s4jh / 结合 :mod (s4mi / 民事))
                :op2 (s4hl / 婚礼))
            :mod (s4ye / 也)
            :polarity -
            :aspect state))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-02
        :ARG0 (s5p / person
            :name (s5n / name :op1 "教宗" :op2 "方济各")
            :ARG1-of (s5h / have-org-role-91 :ARG3 (s5j / 教宗)))
        :ARG1 (s5wj / 文件 :quant 1 :unit 份
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5v / country :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5c / 宣布-01
        :ARG0 s5p
        :ARG1 (s5chg / 变化 :mod (s5zh / 这) :quant 1)
        :aspect performance)
    :op3 (s5or / or
        :op1 (s5r / 阻止-02
            :ARG0 (s5rp / 人们)
            :ARG1 (s5jh / 教会)
            :ARG2 (s5jc / 接触-01
                :ARG0 s5jh
                :ARG1 (s5ren / 人
                    :ARG0-of (s5xj / 寻求-01
                        :ARG1 (s5bz / 帮助-01 :ARG0 (s5sd / 上帝) :aspect state)
                        :manner (s5jd / 祝福-01 :mod (s5jm / 简单) :aspect performance)
                        :condition (s5qk / 情况 :mod (s5gz / 各种))
                        :mod (s5ky / 可能)
                        :aspect performance))
                :aspect performance)
            :polarity -
            :aspect state)
        :op2 (s5f / 禁止-01
            :ARG0 s5rp
            :ARG1 s5jc
            :polarity -
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6bt / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6v / country :name (s6vn / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6z / 变化 :mod (s6zh / 这))
            :ARG1 (s6bz / 标志
                :mod (s6yy / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6sd / 上帝)
                        :ARG1 (s6rn / 人 :mod (s6suo / 所有))
                        :aspect state)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tc / 天主)
                        :ARG1 s6rn
                        :aspect state)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6zh2 / 指出-01
        :ARG0 (s6wj / 文件 :mod (s6gai / 该))
        :ARG1 (s6jd / 决定-01
            :ARG0 (s6sf / 神父)
            :place (s6ji / 基础 :mod (s6zan / 逐案))
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7t / 表示-01
    :ARG0 (s7v / country :name (s7vn / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视-01
        :ARG0 s7v
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7b / 之间
                :op1 (s7and / and
                    :op1 (s7nm / 男 :quant 1)
                    :op2 (s7nf / 女 :quant 1)))
            :ARG2 s7m
            :aspect state)
        :mod (s7rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization :name (s8on / name :op1 "教义部"))
            :ARG3 (s8and / and
                :op1 (s8bz / 部长)
                :op2 (s8zj / 主教 :mod (s8zo / 总))))
        :ARG1-of (s8id / identity-91
            :ARG2 (s8fp / person :name (s8fn / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))
            :aspect state))
    :ARG1 (s8ds / 坚定-01
        :ARG1 (s8sn / 声明 :mod (s8xin / 新))
        :topic (s8jy / 教义
            :possessor (s8jh / 教会)
            :mod (s8cz / 传统)
            :topic (s8mar / 婚姻))
        :mod (s8zj2 / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9t / 要求-02
    :ARG1 (s9p / 人 :mod (那些)
        :ARG0-of (s9ac / 接受-01
            :ARG1 (s9bl / 祝福)
            :aspect performance))
    :ARG2 (s9ba / 达到-01
        :ARG0 s9p
        :ARG1 (s9and / and
            :op1 (s9wc / 完美 :place (s9dl / 道德))
            :op2 (s9fx / 分析 :mod (s9cd / 彻底) :mod (s9dl2 / 道德)))
        :temporal (s9sq / 事先)
        :aspect performance)
    :place (s9sm / 声明 :mod (s9zf / 这份))
    :polarity -
    :aspect state)

# ::snt 10
# sentence level graph:
(s10t / 表示-01
    :ARG0 (s10v / country :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10bl / 祝福-01
        :ARG0 (s10sf / 神父)
        :ARG1 (s10ma / 婚姻 :mod (s10ts / 同性))
        :polarity -
        :cause (s10gz / 祝福-01
            :ARG0 (s10sd / 上帝)
            :ARG1 (s10zz / 罪恶)
            :polarity -
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (s11a / and
        :op1 (s11id / identity-91
            :ARG1 (s11bl / 祝福)
            :ARG2 (s11yi / 仪式
                :mod (s11lb / 礼拜)
                :purpose (s11or1 / or
                    :op1 (s11qd / 祈祷-01 :aspect performance)
                    :op2 (s11qq / 祈求-01 :aspect performance)))
            :place (s11jt / 教堂 :mod (s11tian / 天主))
            :aspect state)
        :op2 (s11ex / 执行-01
            :ARG0 (s11sf / 神父)
            :ARG1 s11bl
            :mod (s11tg / 通常)
            :aspect habitual)
        :op3 (s11rq / 请求-01
            :ARG0 s11sf
            :ARG1 (s11sd / 上帝)
            :ARG2 (s11bd / 表示-01
                :ARG0 s11sd
                :ARG1 (s11rc / 仁慈)
                :ARG2 (s11or2 / or
                    :op1 (s11rn / 人 :ARG1-of (s11bb / 祝福-01 :aspect performance))
                    :op2 (s11pe / 人民)))
            :aspect performance))
    :snt2 (s11b / but-91
        :ARG1 (s11gb / 改变-01
            :ARG0 s11jt
            :ARG1 (s11li / 立场 :mod (s11jb / 基本) :possessor s11jt)
            :polarity -
            :aspect performance)
        :ARG2 (s11bi / 表明-01
            :ARG2 (s11sh / 事情 :mod (s11zh / 这))
            :ARG1 (s11ye / exist-91
                :ARG1 (s11ls / 立场
                    :possessor s11jt
                    :topic (s11wt / 问题 :mod (s11zg / 这个)))
                :ARG2 (s11hn / 缓和 :mod (s11yq / 一定))
                :aspect state)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12dd / 当选-01
        :ARG0 (s12p / person :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12y / date-entity :year 2013)
        :aspect performance)
    :op2 (s12tr / 试图-01
        :ARG0 (s12h / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s12x / 吸引-01
            :ARG0 s12h
            :ARG1 (s12grp / 群体
                :mod (s12x1 / 性)
                :mod (s12sh / 少数)
                :ARG0-of (s12jr / 进入-01
                    :ARG1 (s12jh / 教会)
                    :aspect performance))
            :manner (s12gg / 改变-01
                :ARG0 s12h
                :ARG1 (s12jy / 教义 :mod (s12dz / 道德) :mod (s12mz / 某些))
                :aspect performance)
            :aspect habitual)
        :temporal (s12yz / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13e / have-example-91
    :ARG2 (s13t / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG1 (s13z / 者 :mod (s13tq / 同性恋))
        :ARG2 (s13ct / contrast-91
            :ARG1 (s13i1 / identity-91
                :ARG1 (s13xi / 吸引 :mod (s13tn / 同性))
                :ARG2 (s13zz / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i2 / identity-91
                :ARG1 (s13xx / 性行为 :mod (s13tn2 / 同性))
                :ARG2 s13zz
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1bl)
               (s1b :overlap s1ma)
               (s1b :overlap s1r)
               (s1b :overlap s1k)
               (s1b :overlap s1gh)
               (document-creation-time :before s2c)
               (s2c :overlap s2e)
               (s2c :overlap s2j)
               (s2c :overlap s2ch)
               (document-creation-time :before s3b)
               (s3b :overlap s3al)
               (s3b :overlap s3hy)
               (s3al :overlap s3bl)
               (document-creation-time :before s4t)
               (s4t :overlap s4al)
               (s4t :overlap s4cy)
               (s4t :overlap s4lx)
               (s4al :overlap s4bl)
               (document-creation-time :before s5b)
               (s5d :overlap s5b)
               (root :contained s5d)
               (s5b :overlap s5c)
               (s5b :overlap s5fb)
               (s5b :overlap s5r)
               (s5b :overlap s5f)
               (s5r :overlap s5jc)
               (s5b :overlap s5xj)
               (s5b :overlap s5jd)
               (s5b :overlap s5bz)
               (document-creation-time :before s6b)
               (s6b :overlap s6c)
               (s6b :overlap s6zh2)
               (s6zh2 :overlap s6jd)
               (s6c :overlap s6hy)
               (s6c :overlap s6jn)
               (document-creation-time :before s7t)
               (s7t :overlap s7sh)
               (s7sh :overlap s7e)
               (document-creation-time :before s8t)
               (s8t :overlap s8ds)
               (s8t :overlap s8id)
               (document-creation-time :overlap s9t)
               (s9t :overlap s9ba)
               (s9t :overlap s9ac)
               (document-creation-time :before s10t)
               (s10d :overlap s10t)
               (root :contained s10d)
               (s10t :overlap s10bl)
               (s10bl :overlap s10gz)
               (document-creation-time :overlap s11id)
               (s11id :overlap s11ex)
               (s11id :overlap s11rq)
               (s11rq :overlap s11bd)
               (s11rq :overlap s11bb)
               (s11id :overlap s11qd)
               (s11id :overlap s11qq)
               (s11id :overlap s11gb)
               (s11id :overlap s11bi)
               (s11bi :overlap s11ye)
               (document-creation-time :before s12dd)
               (s12y :overlap s12dd)
               (root :contained s12y)
               (s12dd :overlap s12tr)
               (s12tr :overlap s12x)
               (s12tr :overlap s12gg)
               (s12x :overlap s12jr)
               (document-creation-time :overlap s13t)
               (s13t :overlap s13i1)
               (s13t :overlap s13i2))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1bl)
            (author :full-affirmative s1ma)
            (author :full-affirmative s1r)
            (author :full-affirmative s1gh)
            (author :full-negative s1k)
            (author :full-affirmative s2c)
            (author :full-affirmative s2e)
            (author :full-negative s2j)
            (author :full-negative s2ch)
            (author :full-affirmative s3b)
            (author :full-affirmative s3al)
            (author :full-affirmative s3bl)
            (author :full-affirmative s3hy)
            (author :full-affirmative s4t)
            (author :full-affirmative s4al)
            (author :full-affirmative s4bl)
            (author :full-negative s4cy)
            (author :full-negative s4lx)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-affirmative s5fb)
            (author :full-affirmative s5jc)
            (author :full-affirmative s5xj)
            (author :full-affirmative s5jd)
            (author :full-affirmative s5bz)
            (author :full-negative s5r)
            (author :full-negative s5f)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6hy)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6zh2)
            (author :full-affirmative s6jd)
            (author :full-affirmative s7t)
            (author :full-affirmative s7sh)
            (author :full-affirmative s7e)
            (author :full-affirmative s8t)
            (author :full-affirmative s8ds)
            (author :full-affirmative s8id)
            (author :full-negative s9t)
            (author :full-affirmative s9ba)
            (author :full-affirmative s9ac)
            (author :full-affirmative s10t)
            (author :full-negative s10bl)
            (author :full-negative s10gz)
            (author :full-affirmative s11id)
            (author :full-affirmative s11ex)
            (author :full-affirmative s11rq)
            (author :full-affirmative s11bd)
            (author :full-affirmative s11bb)
            (author :full-affirmative s11qd)
            (author :full-affirmative s11qq)
            (author :full-negative s11gb)
            (author :full-affirmative s11bi)
            (author :full-affirmative s11ye)
            (author :full-affirmative s12dd)
            (author :full-affirmative s12tr)
            (author :full-affirmative s12x)
            (author :full-affirmative s12gg)
            (author :full-affirmative s12jr)
            (author :full-affirmative s13t)
            (author :full-negative s13i1)
            (author :full-affirmative s13i2))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s1sf :same-entity s3sf)
            (s3sf :same-entity s4sf)
            (s4sf :same-entity s6sf)
            (s6sf :same-entity s10sf)
            (s10sf :same-entity s11sf)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s8sn :same-entity s9sm)
            (s5chg :same-entity s6z)
            (s5wj :same-entity s6wj)
            (s2mar :same-entity s7m)
            (s1sd :same-entity s5sd)
            (s5sd :same-entity s6sd)
            (s6sd :same-entity s10sd)
            (s10sd :same-entity s11sd)
            (s3tc :same-entity s5jh)
            (s5jh :same-entity s12jh)
            (s12jh :same-entity s13jh)
            (s4jt :same-entity s11jt)
            (s1ps :same-entity s3ps)
            (s3ps :same-entity s4p1)
            (s1bl :same-event s3bl)
            (s3bl :same-event s4bl)
            (s3al :same-event s4al)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1o / religious-organization
                    :name (s1on / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1z / 祝福-01
            :ARG0 (s1f / 神父)
            :ARG1 (s1jh / 结合-01
                :ARG1 (s1pt / 伴侣
                    :mod (s1t / 同性))
                :aspect performance)
            :aspect habitual)
        :aspect performance)
    :op2 (s1r / 认为-01
        :ARG0 s1p
        :ARG1 (s1sf / 受到-01
            :ARG0 s1pt
            :ARG1 (s1k / 考究-01
                :mod (s1d / 道德)
                :aspect state)
            :temporal (s1sh / 时
                :op1 (s1g / 获得-01
                    :ARG0 s1pt
                    :ARG1 (s1en / and
                        :op1 (s1en1 / 恩典
                            :mod (s1gd / 上帝))
                        :op2 (s1ci / 慈爱))
                    :aspect performance))
            :polarity -
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2r / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2c / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2z / 之间
                    :op1 (s2a / and
                        :op1 (s2m / 男
                            :quant (s2y / 一))
                        :op2 (s2f / 女
                            :quant (s2y2 / 一))))
                :ARG2 (s2h / 婚姻)
                :mod (s2o / 只能)
                :aspect state)
            :ARG2 (s2ad / and
                :op1 (s2jj / 进行-02
                    :ARG1 (s2yi / 仪式
                        :mod (s2zh / 祝福))
                    :companion (s2jh / 结合
                        :mod (s2mi / 民事))
                    :temporal (s2tg / 同时)
                    :polarity -
                    :aspect state)
                :op2 (s2cx / 出现-01
                    :ARG1 (s2and / and
                        :op1 (s2fs / 服饰
                            :mod (s2wed / 婚礼))
                        :op2 (s2sy / 手势
                            :mod s2wed))
                    :mod (s2yy / 亦)
                    :polarity -
                    :aspect state)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3b / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3j / 教宗)))
    :ARG1 (s3y / 允许-01
        :ARG1 (s3z / 祝福-01
            :ARG0 (s3sh / 神父)
            :ARG1 (s3pt / 伴侣
                :mod (s3tx / 同性))
            :aspect habitual)
        :condition (s3qq / 情况
            :mod (s3sm / 某些))
        :ARG0-of (s3a / 具有-01
            :ARG1 (s3yi / 意义
                :mod (s3zh / 重要))
            :affectee (s3sj / 社区
                :mod (s3ld / 同性恋)
                :place (s3tc / 天主教会
                    :place (s3rm / 罗马)))
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / 表示-01
    :ARG0 (s4c / country
        :name (s4cn / name :op1 "梵蒂冈"))
    :ARG1 (s4c2 / contrast-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4bl / 祝福-01
                :ARG0 (s4sh / 神父)
                :ARG1 (s4and / and
                    :op1 (s4pt / 伴侣
                        :mod (s4tx / 同性))
                    :op2 (s4pt2 / 伴侣
                        :mod (s4fx / 非
                            :mod (s4tr / 传统))))
                :aspect habitual)
            :condition (s4qq / 情况
                :mod (s4sm / 某些))
            :aspect state)
        :ARG2 (s4a / and
            :op1 (s4cg / 成为-01
                :ARG0 s4bl
                :ARG1 (s4bu / 部分
                    :quant 1
                    :part-of (s4yi / 仪式
                        :mod (s4jt / 教堂
                            :mod (s4zs / 正式))))
                :polarity -
                :aspect state)
            :op2 (s4lk / 联系-02
                :ARG0 s4bl
                :ARG1 (s4jx / or
                    :op1 (s4jh / 结合
                        :mod (s4mj / 民事))
                    :op2 (s4hl / 婚礼))
                :mod (s4ye / 也)
                :polarity -
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5ap / 批准-02
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5wj / 文件
            :quant 1
            :unit 份
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5vg / country
                    :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5sb / 宣布-01
        :ARG0 s5p
        :ARG1 (s5bh / 变化
            :mod (s5zh / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5or / or
        :op1 (s5zu / 阻止-02
            :ARG0 (s5rr / 人们)
            :ARG1 (s5ch / 教会)
            :ARG2 (s5jc / 接触-01
                :ARG0 s5ch
                :ARG1 (s5p3 / 人
                    :ARG0-of (s5ss / 寻求-01
                        :ARG1 (s5hp / 帮助-01
                            :ARG0 (s5go / 上帝)
                            :aspect performance)
                        :manner (s5sj / 祝福-01
                            :mod (s5jd / 简单)
                            :aspect performance)
                        :mod (s5ky / 可能)
                        :condition (s5cs / 情况
                            :mod (s5gz / 各种))
                        :aspect performance))
                :aspect performance)
            :polarity -
            :aspect state)
        :op2 (s5jj / 禁止-01
            :ARG0 s5rr
            :ARG1 s5jc
            :polarity -
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6p / 表示-01
        :ARG0 (s6c / country
            :name (s6cn / name :op1 "梵蒂冈"))
        :ARG1 (s6cg / 成为-01
            :ARG0 (s6t / thing
                :mod (s6zh / 这))
            :ARG1 (s6bz / 标志
                :mod (s6and / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6go / 上帝)
                        :ARG1 (s6r / 人
                            :quant (s6so / 所有))
                        :aspect state)
                    :op2 (s6jj / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 s6r
                        :aspect state)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6z / 指出-01
        :ARG0 (s6w / 文件
            :mod (s6ga / 该))
        :ARG1 (s6jd / 决定-01
            :ARG0 (s6sf / 神父)
            :place (s6jc / 基础
                :mod (s6zu / 逐案))
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7c / country
        :name (s7cn / name :op1 "梵蒂冈"))
    :ARG1 (s7v / 视-01
        :ARG0 s7c
        :ARG1 (s7h / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7z / 之间
                :op1 (s7a / and
                    :op1 (s7m / 男
                        :quant (s7y / 一))
                    :op2 (s7f / 女
                        :quant (s7y2 / 一))))
            :ARG2 s7h
            :aspect state)
        :mod (s7rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8i / identity-91
            :ARG2 (s8p2 / person
                :name (s8n2 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))
            :aspect state)
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8on / name :op1 "教义部"))
            :ARG3 (s8r / and
                :op1 (s8bz / 部长)
                :op2 (s8zj / 主教
                    :mod (s8zg / 总)))))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8sm / 声明
            :mod (s8xn / 新))
        :topic (s8jy / 教义
            :mod (s8cz / 传统)
            :possessor (s8jh / 教会)
            :topic (s8hh / 婚姻))
        :mod (s8rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9y / 要求-02
    :place (s9sm / 声明
        :mod (s9zh / 这份))
    :ARG1 (s9p / 人
        :mod (s9nx / 那些)
        :ARG0-of (s9j / 接受-01
            :ARG1 (s9zf / 祝福)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (s9and / and
            :op1 (s9wm / 完美
                :place (s9dd / 道德))
            :op2 (s9fx / 分析
                :mod (s9qc / 彻底)
                :mod (s9dd2 / 道德)))
        :temporal (s9sx / 事先)
        :aspect performance)
    :polarity -
    :aspect state)

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10c / country
        :name (s10cn / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity
        :year 2021)
    :ARG1 (s10z / 祝福-01
        :ARG0 (s10sh / 神父)
        :ARG1 (s10hy / 婚姻
            :mod (s10tx / 同性))
        :polarity -
        :cause (s10c2 / 祝福-01
            :ARG0 (s10gd / 上帝)
            :ARG1 (s10zn / 罪恶)
            :polarity -
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (s11a / and
        :op1 (s11i / identity-91
            :ARG1 (s11bz / 祝福)
            :ARG2 (s11lx / 仪式
                :quant 1
                :unit 种
                :mod (s11lb / 礼拜
                    :mod (s11ad / or
                        :op1 (s11qd / 祈祷)
                        :op2 (s11qq / 祈求))))
            :place (s11jt / 教堂
                :mod (s11tt / 天主))
            :aspect state)
        :op2 (s11e / 执行-01
            :ARG0 (s11sh / 神父)
            :ARG1 s11bz
            :mod (s11tn / 通常)
            :aspect habitual)
        :op3 (s11q / 请求-01
            :ARG0 s11sh
            :ARG1 (s11gd / 上帝)
            :ARG2 (s11bs / 表示-01
                :ARG0 s11gd
                :ARG1 (s11rd / 仁慈)
                :ARG2 (s11or / or
                    :op1 (s11rr / 人
                        :ARG1-of (s11bz2 / 祝福-01
                            :aspect performance))
                    :op2 (s11pp / 人民))
                :aspect performance)
            :aspect performance))
    :snt2 (s11bu / but-91
        :ARG1 (s11c / 改变-01
            :ARG0 s11jt
            :ARG1 (s11lc / 立场
                :mod (s11jb / 基本)
                :possessor s11jt)
            :polarity -
            :aspect performance)
        :ARG2 (s11m2 / 表明-01
            :ARG1 (s11x / exist-91
                :ARG1 (s11lz / 立场
                    :possessor s11jt
                    :topic (s11wt / 问题
                        :mod (s11zh2 / 这个)))
                :ARG2 (s11yz / 缓和
                    :mod (s11yd / 一定))
                :aspect state)
            :ARG2 (s11e2 / thing
                :mod (s11zg / 这))
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12jz / 教宗)
        :temporal (s12y / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12sh / 试图-01
        :ARG0 s12p
        :ARG1 (s12jr / 吸引-01
            :ARG0 s12p
            :ARG1 (s12qz / 群体
                :mod (s12sn / 少数
                    :mod (s12xg / 性))
                :ARG0-of (s12jn / 进入-01
                    :ARG1 (s12jh / 教会)
                    :aspect performance))
            :manner (s12gh / 改变-01
                :ARG0 s12p
                :ARG1 (s12jd / 教义
                    :mod (s12md / 道德)
                    :mod (s12mq / 某些))
                :aspect performance)
            :aspect habitual)
        :temporal (s12yy / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG2 (s13t / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG1 (s13z / 者
            :mod (s13tq / 同性恋))
        :ARG2 (s13c / contrast-91
            :ARG1 (s13i / identity-91
                :ARG1 (s13and / and
                    :op1 s13z
                    :op2 (s13xi / 吸引
                        :mod (s13tn / 同性)))
                :ARG2 (s13zz / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i2 / identity-91
                :ARG1 (s13xx / 性行为
                    :mod (s13tx / 同性))
                :ARG2 (s13zz2 / 罪)
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
        (s1b :overlap s1z)
        (s1b :overlap s1r)
        (s1z :overlap s1jh)
        (s1r :overlap s1sf)
        (s1sf :overlap s1k)
        (s1sf :overlap s1g)
        (document-creation-time :before s2r)
        (s2r :overlap s2e)
        (s2r :overlap s2jj)
        (s2r :overlap s2cx)
        (document-creation-time :before s3b)
        (s3b :overlap s3y)
        (s3y :overlap s3z)
        (s3y :overlap s3a)
        (document-creation-time :before s4r)
        (s4r :overlap s4y)
        (s4y :overlap s4bl)
        (s4r :overlap s4cg)
        (s4r :overlap s4lk)
        (document-creation-time :before s5ap)
        (root :contained s5d)
        (s5ap :overlap s5fb)
        (s5ap :before s5sb)
        (s5sb :overlap s5zu)
        (s5zu :overlap s5jc)
        (s5zu :overlap s5jj)
        (s5jc :overlap s5ss)
        (s5ss :overlap s5hp)
        (s5ss :overlap s5sj)
        (document-creation-time :before s6p)
        (s6p :overlap s6cg)
        (s6cg :overlap s6hy)
        (s6cg :overlap s6jj)
        (s6p :overlap s6z)
        (s6z :overlap s6jd)
        (document-creation-time :before s7b)
        (s7b :overlap s7v)
        (s7v :overlap s7e)
        (document-creation-time :before s8b)
        (s8b :overlap s8j)
        (s8b :overlap s8i)
        (document-creation-time :before s9y)
        (s9y :overlap s9d)
        (s9y :overlap s9j)
        (document-creation-time :before s10b)
        (root :contained s10d)
        (s10b :overlap s10z)
        (s10z :overlap s10c2)
        (document-creation-time :overlap s11i)
        (s11i :overlap s11e)
        (s11i :overlap s11q)
        (s11q :overlap s11bs)
        (s11bs :overlap s11bz2)
        (s11c :overlap s11m2)
        (s11m2 :overlap s11x)
        (document-creation-time :before s12d)
        (root :contained s12y)
        (s12d :overlap s12sh)
        (s12sh :overlap s12jr)
        (s12jr :overlap s12gh)
        (s12jr :overlap s12jn)
        (document-creation-time :overlap s13t)
        (s13t :overlap s13i)
        (s13t :overlap s13i2))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s1z)
        (author :full-affirmative s1jh)
        (author :full-affirmative s1r)
        (author :full-affirmative s1k)
        (author :full-affirmative s1g)
        (author :full-negative s1sf)
        (author :full-affirmative s2r)
        (author :full-affirmative s2e)
        (author :full-negative s2jj)
        (author :full-negative s2cx)
        (author :full-affirmative s3b)
        (author :full-affirmative s3y)
        (author :full-affirmative s3z)
        (author :full-affirmative s3a)
        (author :full-affirmative s4r)
        (author :full-affirmative s4y)
        (author :full-affirmative s4bl)
        (author :full-negative s4cg)
        (author :full-negative s4lk)
        (author :full-affirmative s5ap)
        (author :full-affirmative s5fb)
        (author :full-affirmative s5sb)
        (author :full-negative s5zu)
        (author :full-negative s5jj)
        (author :full-affirmative s5jc)
        (author :full-affirmative s5ss)
        (author :full-affirmative s5hp)
        (author :full-affirmative s5sj)
        (author :full-affirmative s6p)
        (author :full-affirmative s6cg)
        (author :full-affirmative s6hy)
        (author :full-affirmative s6jj)
        (author :full-affirmative s6z)
        (author :full-affirmative s6jd)
        (author :full-affirmative s7b)
        (author :full-affirmative s7v)
        (author :full-affirmative s7e)
        (author :full-affirmative s8b)
        (author :full-affirmative s8j)
        (author :full-affirmative s8i)
        (author :full-negative s9y)
        (author :full-affirmative s9d)
        (author :full-affirmative s9j)
        (author :full-affirmative s10b)
        (author :full-negative s10z)
        (author :full-negative s10c2)
        (author :full-affirmative s11i)
        (author :full-affirmative s11e)
        (author :full-affirmative s11q)
        (author :full-affirmative s11bs)
        (author :full-affirmative s11bz2)
        (author :full-negative s11c)
        (author :full-affirmative s11m2)
        (author :full-affirmative s11x)
        (author :full-affirmative s12d)
        (author :full-affirmative s12sh)
        (author :full-affirmative s12jr)
        (author :full-affirmative s12gh)
        (author :full-affirmative s12jn)
        (author :full-affirmative s13t)
        (author :full-negative s13i)
        (author :full-affirmative s13i2))
    :coref ((s1p :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s5p)
        (s5p :same-entity s12p)
        (s4c :same-entity s5vg)
        (s5vg :same-entity s6c)
        (s6c :same-entity s7c)
        (s7c :same-entity s10c)
        (s1f :same-entity s3sh)
        (s3sh :same-entity s4sh)
        (s4sh :same-entity s6sf)
        (s6sf :same-entity s10sh)
        (s10sh :same-entity s11sh)
        (s1pt :same-entity s3pt)
        (s3pt :same-entity s4pt)
        (s3tc :same-entity s5ch)
        (s5ch :same-entity s8jh)
        (s8jh :same-entity s12jh)
        (s12jh :same-entity s13jh)
        (s1gd :same-entity s5go)
        (s5go :same-entity s6go)
        (s6go :same-entity s10gd)
        (s10gd :same-entity s11gd)
        (s2h :same-entity s7h)
        (s7h :same-entity s8hh)
        (s5wj :same-entity s6w)
        (s8sm :same-entity s9sm)
        (s5bh :same-entity s6t)
        (s3z :same-event s4bl)
        (s3y :same-event s4y))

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
  the gold has, you do not: name :op1 天主教; 天主教; 祝福-01 :aspect performance; 认为-01 :ARG1 受到-01; 受到-01; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德; 受到-01 :polarity -; 受到-01 :aspect state; 受到-01 :temporal 获得-01; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16
  you have, the gold does not: name :op1 "天主教"; 祝福-01 :aspect habitual; 认为-01 :ARG1 考究-00; 考究-00; 考究-00 :ARG1 伴侣; 考究-00 :mod 道德; 考究-00 :polarity -; 考究-00 :temporal 时; 时; 时 :op1 获得-01; 获得-01 :ARG0 伴侣; 恩典 :possessor 上帝; 慈爱 :possessor 上帝; 考究-00 :aspect state
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG1 contrast-91; 男 :quant 一; 一; 女 :quant 一; 一; contrast-91 :ARG2 and; and :op1 进行-01; 进行-01 :ARG0 仪式; 进行-01 :temporal 同时; 进行-01 :ARG0 结合; 出现-01 :ARG0 仪式; 重申-01 :aspect performance
  you have, the gold does not: 重申-01 :ARG1 and; and :op1 contrast-91; 男 :quant 1; 女 :quant 1; contrast-91 :ARG2 进行-01; 进行-01 :ARG1 仪式; 进行-01 :companion 结合; 进行-01 :mod 同时; 出现-01 :mod 亦; 亦
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 祝福-01 :aspect performance; 社区 :part 天主教会; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 具有-01; 社区 :place 天主教会
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; and :op1 允许-01; and :op2 but-91; but-91; but-91 :ARG1 成为-01; 部分 :mod 教堂; 仪式-01 :ARG1 教堂; 仪式-01; 成为-01 :aspect habitual; but-91 :ARG2 contact-01; contact-01; contact-01 :ARG1 or; or :op1 结合-01 ... (4 more)
  you have, the gold does not: name :op1 "梵蒂冈"; and :op1 contrast-91; contrast-91; contrast-91 :ARG1 允许-01; contrast-91 :ARG2 成为-01; 成为-01 :ARG0 祝福-01; 仪式 :part 部分; 仪式; 仪式 :mod 教堂; 成为-01 :polarity -; 成为-01 :aspect state; and :op2 联系-02; 联系-02; 联系-02 :ARG1 or ... (8 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: name :op1 "方济各"; 份; 宣布-01 :ARG1 and; and; and :op1 变化; and :op3 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 person; implicit-predicate :ARG1 or; 接触-01 :ARG0 s5x15; s5x15; 接触-01 :ARG0 人; 寻求-01 :mod 在-下; 在-下 ... (15 more)
  you have, the gold does not: name :op1 "教宗"; name :op2 "方济各"; 发布-01 :aspect performance; 宣布-01 :ARG1 变化; and :op3 or; 接触-01 :ARG0 教会; 接触-01 :ARG1 人; 帮助-01 :aspect state; 寻求-01 :manner 祝福-01; 祝福-01; 祝福-01 :mod 简单; 简单; 祝福-01 :aspect performance; 寻求-01 :condition 情况 ... (5 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 人 :quant 所有; 表示-01 :aspect state; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :ARG0 变化; 变化; 变化 :mod 这; 人 :mod 所有; 欢迎-01 :aspect state; 接纳-01 :aspect state; 表示-01 :aspect performance; 指出-01 :aspect performance
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 男 :quant 一; 一; 女 :quant 一; 一; 表示-01 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 男 :quant 1; 女 :quant 1; exist-91 :ARG2 婚姻; exist-91 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: name :op1 教义-部; 教义-部; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel; name :op3 fernández; fernández; 教会 :possessor 教义
  you have, the gold does not: name :op1 "教义部"; and :op2 主教; 主教; 主教 :mod 总; 总; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; identity-91 :aspect state; 教义 :possessor 教会; 表示-01 :aspect performance
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance; 要求-02 :aspect performance
  you have, the gold does not: 人 :mod None; None; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; and :op2 分析; 要求-02 :aspect state
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect state; 祝福-01 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福 :place 教堂; 仪式 :mod or; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; and :snt2 but-91; 教堂 ... (10 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 仪式 :purpose or; or :op1 祈祷-01; 祈祷-01; 祈祷-01 :aspect performance; or :op2 祈求-01; 祈求-01; 祈求-01 :aspect performance; identity-91 :place 教堂; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01 :aspect performance ... (11 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 试图-01 :ARG0 person; 性 :mod 少数
  you have, the gold does not: 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吸引-01 :ARG0 individual-person; 群体 :mod 少数; 改变-01 :ARG0 individual-person
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: identity-91 :ARG1 and; and; and :op1 者; and :op2 吸引; 罪
  you have, the gold does not: 教导-01 :ARG1 者; identity-91 :ARG1 吸引
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-negative 受到-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 结合-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :overlap 考究-00(s1)); (批准-01(s1) :overlap 获得-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-negative 考究-00(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (person(s2) :same-entity person(s3)) ... (144 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: name :op1 天主教; 天主教; 祝福-01 :aspect performance; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德; 受到-01 :temporal 获得-01; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16
  you have, the gold does not: name :op1 "天主教"; 结合-01 :aspect performance; 祝福-01 :aspect habitual; 受到-01 :ARG0 伴侣; 受到-01 :ARG1 考究-01; 考究-01; 考究-01 :mod 道德; 考究-01 :aspect state; 受到-01 :temporal 时; 时; 时 :op1 获得-01; 获得-01 :ARG0 伴侣; 恩典 :mod 上帝
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 仪式; 进行-01 :temporal 同时; 进行-01 :ARG0 结合; 进行-01 :polarity -; 进行-01 :aspect state; 出现-01 :ARG0 仪式
  you have, the gold does not: and :op1 进行-02; 进行-02; 进行-02 :ARG1 仪式; 进行-02 :companion 结合; 进行-02 :temporal 同时; 进行-02 :polarity -; 进行-02 :aspect state; 出现-01 :mod 亦; 亦
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 祝福-01 :condition 情况; 祝福-01 :aspect performance; 社区 :part 天主教会
  you have, the gold does not: 祝福-01 :aspect habitual; 允许-01 :condition 情况; 社区 :place 天主教会
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 祝福-01 :condition 情况; 允许-01 :aspect habitual; and :op2 but-91; but-91; but-91 :ARG1 成为-01; 部分 :mod 教堂; 仪式-01 :ARG1 教堂; 仪式-01; 成为-01 :aspect habitual; but-91 :ARG2 contact-01 ... (7 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 允许-01; 允许-01 :condition 情况; 允许-01 :aspect state; contrast-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 祝福-01; 仪式 :part 部分; 仪式; 仪式 :mod 教堂; 成为-01 :polarity -; 成为-01 :aspect state ... (12 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: 份; 宣布-01 :ARG1 and; and; and :op1 变化; and :op3 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 person; implicit-predicate :ARG1 or; 接触-01 :ARG0 s5x15; s5x15; 接触-01 :ARG0 人; 寻求-01 :mod 在-下; 在-下; 在-下 :op1 情况 ... (14 more)
  you have, the gold does not: 发布-01 :aspect performance; 宣布-01 :ARG1 变化; and :op3 or; 接触-01 :ARG0 教会; 接触-01 :ARG1 人; 帮助-01 :aspect performance; 寻求-01 :manner 祝福-01; 祝福-01; 祝福-01 :mod 简单; 简单; 祝福-01 :aspect performance; 寻求-01 :mod 可能; 寻求-01 :condition 情况; 寻求-01 :aspect performance ... (3 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 表示-01 :aspect state; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :mod 这; 欢迎-01 :aspect state; 接纳-01 :aspect state; 表示-01 :aspect performance; 指出-01 :aspect performance
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; exist-91 :ARG2 婚姻; exist-91 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: name :op1 教义-部; 教义-部; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel; name :op3 fernández; fernández; 教会 :possessor 教义
  you have, the gold does not: name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; identity-91 :aspect state; name :op1 "教义部"; and :op2 主教; 主教; 主教 :mod 总; 总; 教义 :possessor 教会; 表示-01 :aspect performance
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance; 要求-02 :aspect performance
  you have, the gold does not: 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; and :op2 分析; 要求-02 :aspect state
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect state; 祝福-01 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福 :place 教堂; 仪式 :mod or; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; and :snt2 but-91; 教堂; 教堂 :mod 天主; 天主; s11x24 :possessor 立场; s11x24 ... (7 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 仪式 :quant 1; 仪式 :unit 种; 礼拜 :mod or; identity-91 :place 教堂; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01 :aspect performance; 表示-01 :aspect performance; 请求-01 :aspect performance; multi-sentence :snt2 but-91; 立场 :possessor 教堂 ... (9 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 群体 :mod 性; 性 :mod 少数
  you have, the gold does not: 当选-01 :temporal date-entity; 吸引-01 :ARG0 person; 群体 :mod 少数; 少数 :mod 性; 改变-01 :ARG0 person
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  you have, the gold does not: 教导-01 :ARG1 者
Document-level relations (a node is written concept(sentence))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 考究-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-affirmative 考究-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-02(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-02(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (允许-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)) ... (137 more)

In the lists of differences, relations are written with concepts in place of variables: `parent :role child`; a concept alone is a node.

## Tools

You have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated by them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets (senses and numbered roles) of a lemma; language is "zh".

## How to work

1. Go through the differences and summarize the annotator's errors: which mistakes it makes in both runs and in several documents, which are one-off, and, if there are notes, which come from a point of the notes that is wrong or misleading.
2. Call `search_guidelines` for the points you found, one search per point, and `propbank_lookup` where a point is about a sense or its roles. Do this before you write: do not skip this step.
3. Write the notes.

- The notes are a list of bullet points: every line starts with `- ` and makes one point.
- Decide for yourself, point by point, whether a point is best written as a general rule or as a recorded case (particular words or a construction with the correct annotation): whichever will help most on other documents.
- You rewrite the whole list: keep what still holds, correct or drop what the gold contradicts, add what is new, merge points that say the same.
- The notes come after the specification; do not repeat what the specification already says.
- The annotator reads the notes in full before every annotation. Notes that grow too long may become hard to follow.

## Your answer

Your final message is the new notes and nothing else: the complete list, starting with its first bullet.
