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

- READ FIRST. Most points are lost to graphs the scorer cannot read, not to wrong labels. In the last document (82 sentences) both runs again lost most of their points this way.
  - Run 1 opened graphs with no variable: `(have-reason-91`, `(but-91`, `(and`, `(杀-01`, `(知道-01`, `(击败-01`, `(identity-91`, `(subtract-91`. It then wrote `s24` in the document block for a root it had never named.
  - Run 2 wrote every graph on one line and left almost every inner node bare. It also wrote `:ARG1-of? )`, `:purpose? )`, `:same-entity-of? )` and `(implicit-predicate)`.
  - ONE malformed node makes the WHOLE sentence unreadable, so it scores zero. Seen before:
    - `...` inside a graph;
    - a role with `?` (`:name?`, `:ARG1-of?`);
    - two words in one node, as in `(恐怖 分子)`, `(已 证实)`.
  - Never write any of these. If you are unsure of a part, leave it out and close the brackets.
- The most frequent error is a bare node: `(word)` with no `variable /`.
  - Seen dozens of times per run: `:mod (每个)`, `:mod (交替)`, `:unit (款)`, `:unit (年)`, `:quant (很多)`, `:temporal (之后)`, `(前 :op1 (temporal-quantity …))`, `:ARG1-of (identity-91 :ARG2 (真凶))`, `(ordinal-entity :value 6)`, `(country :name …)`, `(individual-person :name …)`.
  - Each one becomes "None" and loses every edge into and out of it. This includes abstract concepts, entity types and named-entity nodes: EVERY `(` must be followed by `sNx… / concept`.
  - Write one node per line, indented, and never put a whole graph on one line. Then check every `(`, line by line, before going on to the next sentence.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Never leave a graph empty or unfinished. Never write a sentence twice.
  - Number the nodes of sentence N in the order they are written: sNx, sNx2, sNx3 … Write the variable, a space, `/`, a space, then the concept. Never glue them: `(s3identity-91`, `(s9x辆`.
  - Never write a role that has no child. Never write a string or a bare number as a node. Never write `:modal-strength` inside a graph.
  - A variable must be defined in its own sentence. Never reuse a variable from another sentence.
  - Document-level triples use only variables defined in the graphs, never inline concepts (run 2 wrote `(s74a :overlap (date-entity …))`), never name variables (`s32jn`) and never undefined ones (`s4s`, `s48w`).
  - Long documents (50 or more sentences): keep each graph small and complete. A small, valid graph scores far more than a rich, broken one.
  - Your answer starts directly with `# ::snt 1`. Never write a sentence about your work, a draft, a caveat or a placeholder, before or after the annotation. Run 1 did this again last time.
  - Never write English concepts (seen: `she`, `arena`, `also`).
- Within a sentence, a participant mentioned again (a person, 其 / 自己 / 他, a newspaper) is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:domain`, `:destination`, `:source` for 从, `:only`, `:nationality`, `:op` on a noun, `:coord`, `:ability`, `:week`, `:ref`, `:coref` inside a graph, `:time-after`, `:quote-of`, `:condition-of`, `:needs`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place for locations, :goal for destinations and :possessor for possessors. The gold does use `:end-state` (更 改为 X → :end-state X).
- Join the clauses under one root.
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`, `have-reason-91`, `have-purpose-91`, `have-temporal-91`, `have-condition-91`, or a role such as :cause or :temporal.
  - When one line holds two sentences (two `。`), the gold wrote `(sNa / and :op1 … :op2 …)`, not multi-sentence.
- Background clauses:
  - A scene-setting clause before the main event is :temporal on the main event. 演唱会 临近 尾声 ，… 发生爆炸 → (爆炸-01 :temporal (临近-01 :ARG0 演唱会 :ARG1 尾声)).
  - X 时 / 当 X 时 / 在 X 同时 / X 期间: the gold wrote :temporal X directly, with no 时 / 当 / 同时 node:
    - 逃走 时 掳走 → (掳走-01 :temporal 逃走-01);
    - 在 调查 时 发现 → (发现-01 :temporal 调查-01).
  - X 后 keeps its node: (后 :op1 X). 期间 also keeps its node: (期间 :op1 X).
  - 发生 + event: no 发生 node (发生爆炸 → 爆炸-01).
  - X 致使 Y → (X :cause-of Y), with no 致使 node: (爆炸-01 :cause-of (and :op1 死亡-01 :op2 伤-01)).
  - 事发 时 → :temporal (事发-01) directly.
- Reported speech: the gold puts `:quote <variable of the reporting event>` on each main event of the reported content.
  - Reporting events: 表示, 称, 宣布, 声称, 写道, 表达, 告诉.
  - Write `:quote` only with a defined variable as its child.
- Tokens:
  - Use the Chinese words exactly as written, one node per token or name op. A token is everything between two spaces.
  - Never merge separate tokens. Seen and wrong:
    - 戴 立克 → 戴立克;
    - 箍 山彻 → "箍山" "彻" (correct: "箍" "山彻");
    - 日冲 龙平 → "日冲龙平".
  - A one-token name stays one op: 日冲龙平 (written as one token) → "日冲龙平".
  - Write 时间 领主 → (领主 :mod 时间) and 这集 → (集 :mod 这). The gold merged only a few fixed idioms: 拆走, 不敌-01, 大打折扣-01, 舍身取命-00.
  - Never split a token. Kept whole in the gold: 此前, 婚后, 次年, 当时, 后来, 首任, 本季, 每队, 十强, 优胜者, 时装周, 生死战, 节目组, 墙上, 岛上, 天文学家, 第一夫人, 黑暗中, 表面上, 众人, 剧组, 影评人, 全军覆没, 幸免于难, 前所未有, 总括而言, 无形中, 我行我素, 不约而同, 骇人听闻.
  - Never translate a word or replace it with another word. Seen and wrong:
    - 多 → 很多; 大量 → 很多;
    - 此前 → 之前; 收看 → 观看;
    - 母 → 母公司;
    - 下跌 → 下降 (下跌-02 exists);
    - 破解 / 解破 → 解决.
  - The gold splits these tokens:
    - Time and modifier nouns: 此后 → :temporal (后 :op1 此); 这时 → (时 :mod 这); 基因工程 → (工程 :mod 基因); 初稿 → (稿 :ord 1); 关键词 → (词 :mod 关键); 子公司 → (公司 :mod 子).
    - Predicates in nouns: 反恐 → (反-01 :ARG1 恐); 试衣 → (试-01 :ARG1 衣); 失踪人口 → (人口 :ARG0-of 失踪-01).
    - Comparatives and quantities: 最富 → have-degree-91 :ARG2 (富-01) :ARG3 最. 最高 掌权者 → (者 :ARG0-of 掌权-01 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 最)). 发行量 → (量 :quant-of 发行-01 …).
  - Agent nouns are 者 / 人 / 员 plus a predicate:
    - 好事者 → (者 :ARG0-of 好事-00); 读者 → (者 :ARG0-of 读-01).
    - 袭击者 → (者 :ARG0-of 袭击-01); 抄袭者 → (者 :ARG0-of 抄袭-01); 死者 → (者 :ARG0-of 死-01).
    - 生还者 → (者 :ARG0-of 生还-01). 掌权者 → (者 :ARG0-of (掌权-01 :aspect state :place island)).
    - 受害者 → (者 :ARG1-of 受害-01); 伤者 → (者 :ARG0-of 伤-01); 轻伤 者 → (者 :ARG0-of 轻伤-01).
    - 创始人 → (人 :ARG0-of 创始-00); 负责人 → (人 :ARG0-of 负责-01); 伤员 → (员 :ARG0-of 伤-01).
  - Tokens that have their own sense are kept whole: 迁至-01, 购自-01, 来自-01, 设有-01, 称为-01, 写道-01, 不再-01, 改为-01, 贴到-01, 看成-01, 拍到-01, 得知-01, 纯属-01, 走到-01, 逃到-01, 带到-01, 设在-01, 改掉-00, 当上-01, 合为-01, 献给-01, 捐出-01, 赶往-01, 推向-01, 系上-01, 捡回-01, 附设-01, 破案-01.
  - Look up EVERY predicate before you write -00. Both runs wrote 破案-00 and 附设-00, but -01 exists for both. -00 in the gold: 走散-00, 掀翻-00, 穿透-00, 礼拜-00, 布告-00, 走失-00, 认领-00, 神隐-00, 失忆-00, 扣减-00.
  - Never write 是-01, 但-00 or 有-01.
  - 有 senses:
    - Possession, "has a plan / differences" → (have-91 :ARG1 possessor :ARG2 possessum).
    - "X 有 N 个 Y" (a thing has N endings, an event has two culprits) → (exist-91 :ARG1 X :ARG2 Y).
    - X 与 Y 有 关系 → 有-03. 有 能力 → 有-06. 有 这么 一回事 → 有-04.
    - 有 嫌疑 → (exist-91 :ARG0 X :ARG1 嫌疑). "首先 是 X 的 问题" → (exist-91 :ARG1 (问题 :topic X)).
    - 尸体 附近 均 有 炸弹 → (exist-91 :ARG1 (附近 :op1 尸体) :ARG2 炸弹).
  - "分别 是 A 和 B" / "即 A、B" after a noun → put it on that noun, not in a separate clause: (结局 :ARG1-of (identity-91 :ARG2 (and :op1 A :op2 B))). 其中 包括 A、B → (N :ARG2-of (include-91 :ARG1 (and …))) or (N :ARG0-of (包括-01 :ARG1 (and …))).
  - Senses seen in the gold:
    - 吸引 N 人 收看 → (吸引-02 :ARG1 人 :ARG2 收看-01). 以 X 为主 → 为主-01.
    - 指 (claims) → 指-02. 称 (claims) → 称-02. 称 X 是 Y ("calls X Y") → (称-01 :ARG1 X :ARG2 Y), with no identity-91.
    - 认为 X 是 / 对 Y … → (认为-02 :ARG0 who :ARG1 X :ARG2 judgment). 认为 + clause → 认为-01.
    - 报称 → (报-01 :ARG1 (称-02 :ARG1 content)).
    - 确认 X 是 Y → (确认-02 :ARG1 X :ARG2 Y).
    - X 多达 N 人 → (达-01 :ARG0 X :ARG1 (人 :quant N) :degree intensifier).
    - 向 X 提供 庇护 → (提供-02 :ARG0 giver :ARG2 X :ARG3 庇护-01). 提供 thing 向 X → (提供-01 :ARG1 thing :ARG2 X).
    - 协助 X 做 V → (协助-02 :ARG1 X :ARG2 V). 要求 person 做 V → (要求-01 or 要求-02 :ARG1 person :ARG2 V). 要求 V with no person → 要求-03.
    - 继续 V → (继续-01 :ARG1 V). 开始 V → (开始-01 :ARG1 V). 试图 V → (试图-01 :ARG0 x :ARG1 V), as the root node, never :mod.
    - 看起来 → 看-05. 把 X 当 Y 看 → 看-10. 必须 → 必须-01. 所言 → 言-02.
    - 与 X 通信 → (通信-00 :ARG0 we :ARG2 X). 能 让 玩家 V → (让-02 :ARG0 cause :ARG1 玩家 :ARG2 V).
    - Earlier senses: 同意-01, 希望-01, 了解-02, 反映-02, 追溯-02, 指导-02, 进行-04, 认定-02 (:ARG1 X :ARG2 what X is judged to be).
  - Negated words: 不同 → 不同-01. 达不到 → (达-01 :polarity -). 不 符合 / 不 相符 → :polarity - on the event.
  - Kinship, occupation and role nouns stay plain nouns, never -00: 记者, 编辑, 主席, 评审, 主持人, 顾问, 导演, 作者, 演员, 博士, 首领, 领袖, 歌手, 首相, 部长, 教练, 秘书, 导师, 玩家.
  - A heading or title line ("争议 ：") is a plain noun, with no sense and no aspect.
- Names:
  - Use one `:opN` per token, as written.
    - A one-token name is ONE op: 帝国大厦, 中央公园, 纽约市, 曼彻斯特市, 华里区, 维多利亚站, 纽约时报, 七濑美雪.
    - A multi-token name keeps every token: 胡佛 村 → "胡佛" "村"; 索尔福德 大学 → "索尔福德" "大学".
    - A title token right after a personal name is part of the name: 阿笠 博士 → "阿笠" "博士"; 三井 镇长 → "三井" "镇长"; 熊田 巡警 → "熊田" "巡警".
    - A quoted place name such as 「 另 一个 夕闇岛 」 → name "另" "一个" "夕闇岛", with no brackets.
  - Brackets:
    - Newspaper names in 《 》 keep the brackets as ops: 《 纽约时报 》 → "《" "纽约时报" "》".
    - TV series, episodes, films, books and magazines in 《 》 have NO bracket ops.
    - A game title in 《 》 that is the subject of the article kept them: "《" … "》".
    - A quoted event title keeps its quote marks: “ 危险 女人 ” 巡回 演唱会 → (show "“" "危险" "女人" "”" "巡回" "演唱会").
    - Quoted headlines 「 … 」 are publication names with the brackets as ops.
  - Spelling: a token containing · is ONE op (海蒂·克隆). A separate · token is its own op: 戴维 · 田纳特 → "戴维" "·" "田纳特".
  - A character known only by a title (博士) stays a plain noun. A pronoun is never a name: 他 → person.
  - Types:
    - TV series and episodes, named concerts → show. A named tour, named attack or concert event → event.
    - Films and statues → work-of-art. Books → book. Magazines → magazine. Video games → game. 任天堂 DS → product, on the game as :medium.
    - Fictional people → individual-person. Fictional islands → island.
    - Football clubs, 欧洲 足球 协会, 曼联 → sports-organization (not team). Stadiums, arenas, 球场 → sports-facility.
    - A named 清真寺 → religious-organization. 西北 救护车 服务 → organization.
    - Bands and groups (酷玩 乐团, 黑眼 豆豆) → social-group.
    - Twitter / 推特 → cultural-artifact. BBC, IGN, brands and game publishers → company. Newspapers → newspaper.
    - Ministries (法国 内政 部), 白厅 → government-organization.
    - 大 曼彻斯特 → local-region. 华里区, 法尔洛菲德 → city-district. Named 花园 / 广场 → park. Railway stations → station.
    - 欧洲, 亚洲 → continent. 中东 → world-region. 地球 → planet. 白宫 → building. 夏威夷, 佛罗里达 州 → state.
    - Countries: 美国, 英国, 叙利亚, 伊斯兰国, 日本. Cities: 纽约, 曼彻斯特.
    - Earlier documents: fictional race → ethnic-group; 胡佛 村 → city-district; NASA → government-organization; 美军 → armed-organization; 纳粹 → political-party.
  - A nationality or origin before a noun is :place on that noun: 美国 歌手 → (歌手 :place (country "美国")); 当地 居民 → (居民 :mod 当地); 英国 政府 → (政府 :place country).
  - Apposition:
    - 美国 歌手 亚莉安娜 → (individual-person :name … :ARG1-of (identity-91 :ARG2 (歌手 :place country) :aspect state)). Never write `:mod 歌手`.
    - 刑事 剑持勇 and 矿工 领袖 日冲龙平 are written the same way.
    - 真凶 X → (真凶 :ARG1-of (identity-91 :ARG2 X-person)) or the reverse. Both were seen.
  - Titles: 首相 X → (individual-person :ARG1-of (have-org-role-91 :ARG3 首相)). 法国 内政 部长 X → have-org-role-91 :ARG2 (government-organization "法国" "内政" "部") :ARG3 部长. Write -91, as the gold does.
  - Kinship:
    - X 的 女儿 Y / X 女儿 Y → (Y-person :ARG1-of (have-rel-role-91 :ARG2 X :ARG3 (sNx / 女儿))). Every node here needs a variable, including have-rel-role-91 itself.
    - 袭击者 的 父亲 → (父亲 :ARG3-of (have-rel-role-91 :ARG2 袭击者-node)).
    - 他 的 妻儿 → (person :refer-number plural :ARG1-of (have-rel-role-91 :ARG2 他 :ARG3 妻儿)).
    - Simple 他 的 弟兄 → (弟兄 :possessor 他).
  - An abbreviation or translation in brackets → :ARG1-of (identity-91 :ARG2 the other name).
- Groups: X 等 人 / X 等 一行 人 → (人 :ARG2-of (include-91 :ARG1 (and :op1 X … :opN (sNx / 等)))). 二人 → (人 :quant 2).
- Pronouns and demonstratives:
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). 我们 → (person :refer-person 1st :refer-number plural). 他们 → (person :refer-person 3rd :refer-number plural).
  - 这 / 因此 standing for a clause → (thing :refer-number singular).
  - 该 / 此 / 这 / 这种 / 这起 → :mod on the noun. 此 游戏 → (游戏 :mod (sNx / 此)).
  - 人们, 父母 们 → (人 / 父母 :refer-number plural). 众 → (人 :quant 众). 许多 / 大批 / 多 / 大量 / 很多 / 不少 / 大部分 → :quant (sNx / word).
- Units and numbers:
  - Classifiers are never dropped: 一份 小报 → (小报 :quant 1 :unit (sNx / 份)); 一个 家庭 → :quant 1 :unit 个; 一位 人员 → :quant 1 :unit 位.
  - 两个 地点 → :quant 2 :unit 个. 三名 人士 → :quant 3 :unit 名. 24 , 470 套 游戏 → (游戏 :quant 24470 :unit (sNx / 套)).
  - Money: 一百万 英镑 → (monetary-quantity :quant 1000000 :unit 英镑). 250 万美元 → (monetary-quantity :value 2500000 :unit 美元).
  - Digits → a number. 697 万人 → (人 :quant 6970000).
  - 3 天 → (temporal-quantity :quant 3 :unit 天). 数 小时 → (temporal-quantity :quant 数 :unit 小时). 数百篇 → :quant (数 :op1 100).
  - 25 年前 → (前 :op1 (temporal-quantity :quant 25 :unit (sNx / 年))), with every node named.
  - 100% → (percentage-entity :value 100). 三到 四个 → (or :op1 3 :op2 4). 16 岁 以下 → :age (以下 :op1 16). 22 岁 → :age 22.
  - Ordinals: 第 5 集 → (集 :ord (sNo / ordinal-entity :value 5)). 首个 → :ord (ordinal-entity :value 1 :unit 个). 首次 / 首起 → :ord (ordinal-entity :value 1).
  - Ranks: 销量 第六 高 → (销量 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 (ordinal-entity :value 6))).
  - Scores: 10 分 为 满分 下 给 6.7 分 → (score-on-scale-91 :ARG1 6.7 :ARG3 10).
  - Bounds: 逾 N → (逾-01 :ARG1 N :aspect state). 超过 N → (超过-01 :ARG0 X :ARG1 N). 约 100 → :quant (约 :op1 100). 截至 date → :temporal (截至 :op1 date-entity).
- Dates and times:
  - Times as variables: 22 : 33 → :time (s2h / h22m33). 当晚 → :temporal (sNx / 当晚). 第二天 → :day (sNx / 第二天). 下午 → :dayperiod.
  - 5 月 23 日 和 24 日 分别 → two events, each with its own date-entity.
  - Decades: 1930 年代 → (date-entity :era 1930). 20 世纪 30 年代 → (date-entity :decade 30 :century 20).
  - 至 2007 年 → :temporal date-entity directly. 直到 → (直到 :op1 date). 2004 年 以前 → (以前 :op1 date).
  - N 年前 → (前 :op1 (temporal-quantity …)). 近年 来 → (来 :op1 近年). 在 X 之前 → (之前 :op1 X). 自 X 以来 → :range (以来 :op1 X).
- Frequent constructions:
  - Modal verbs that are words become nodes with aspect state: 须 / 必须 → 必须-01; 可 → 可-02; 需要 → 需要-01 / 需要-02. 会 / 将 ("will") and 能 are not nodes.
  - 是否 X ，还是 Y → (umr-choice :op1 X :op2 Y). 是否 X alone → truth-value. 谁 / 什么 → umr-unknown.
  - X 在 Y 周围 (location predicate) → (have-location-91 :ARG0 X :ARG1 (周围 :op1 Y)). 他们 所在 的 岛屿 → (岛屿 :ARG2-of (have-location-91 :ARG1 他们)).
  - 自杀 攻击 → (攻击-01 :manner 自杀-01). 默哀 仪式 → (仪式 :manner 默哀-01). 遥控 炸药 → (炸药 :mod 遥控-01). 炸弹 袭击 → (袭击-01 :instrument 炸弹).
  - Reporting: X 引用 报导 → (引用-01 :ARG1 报导-01). The content of 称, 指, 认为, 表示 is a full event graph under :ARG1.
  - Headings: X 以 Y 而 闻名 → (闻名-01 :reason Y). 以 X 为 背景 / 灵感 → 为-02. 以 X 作为 Y → 作为-01. X 都是 真实 的 → have-mod-91.
  - 以 X 形式 进行 → (进行-04 :manner (形式 :ARG1-of (identity-91 :ARG2 X))).
  - Media nouns: 电视 节目 → :medium 电视. 透过 Twitter / 透过 证词 → :medium. 网络 谣言 → :place 网络.
  - 为 person 设计 → :affectee. 联同 X / 与 X 连手 → (and :op1 we :op2 X) as ARG0. 由 X 提供 的 Y → (Y :ARG1-of (提供-01 :ARG0 X)).
  - Victims: 罹难-01, 受伤-01, 死亡-01 → :ARG1 (受伤 was :ARG0 in one gold). 身亡-01 → :ARG0.
  - Passive 被 / 遭 / 受 / 获 / 为…所 is never a node. 把 and 将 (object marker) are never nodes. 请 + imperative → `:mode imperative`.
  - A list after 包括 → (包括-01 :ARG0 whole :ARG1 (and :op1 … :opN …)), one named node per item.
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 并, 都, 却, 已, 已经, 仍, 只, 就, 便, 才, 曾, 甚至, 竟然, 据传, 其中, 结果, 原本, 原先, 事实上, 几乎, 相当, 正好, 先, 无形中, 绝对, 更, 共, 均, 则, 幸好, 成功.
  - :manner: 特意, 亲自, 一同, 纷纷, 秘密, 公开, 意外, 忽然, 不约而同, 明显, 接连, 连手, 交替.
  - :temporal: 目前, 同时, 此时, 最终, 终于, 后来, 起初, 刚, 正在, 正, 即将, 事先, 最后, 随后, 随即, 之后, 其后, 当时, 最近, 甫, 尽快.
  - :frequency: 经常, 常, 频繁, 多次, 每天. :duration: 短暂.
  - 很 / 非常 / 十分 / 极其 / 深 → `:degree intensifier`.
  - 最 + adjective → have-degree-91 :ARG3 (sNx / 最). 太 → (have-degree-91 :ARG3 太).
- Copulas: 是 / 为 / 即 between two nouns → identity-91, with aspect state. 不是 → identity-91 :polarity -. "X 即 Y" defining a game mode → (identity-91 :ARG1 X :ARG2 event-of-Y).
- Discourse connectives:
  - Contrast:
    - X ，但 Y → but-91 :ARG1 X :ARG2 Y.
    - 但 / 可是 / 但是 opening a sentence with one clause → (sNb / but-91 :ARG1 clause). This gold used :ARG1 in 6 of 7 cases. Never write an `implicit-predicate` node for the missing side.
    - 虽然 X ，不过 Y → but-91 :ARG1 Y :ARG2 X.
    - 而是 → and-but. 另一边 厢 → contrast-91 :ARG2.
  - Cause:
    - 因为 X ，Y / 因此 / 于是 → (have-reason-91 :ARG1 Y :ARG2 X).
    - X 的 原因 是 因 Y → (X :reason Y).
    - 由于 / 因 / 基于 + noun → :reason noun.
    - 原来 ，X → have-reason-91 :ARG1 implicit-predicate :ARG2 X.
  - Condition: 若 X ，将 Y → (have-condition-91 :ARG1 Y :ARG2 X).
  - Purpose: 为 / 为了 / 以 + verb → :purpose. 为此 → :purpose (sNx / 此).
  - Sequence: plot or news steps (加入 … 后来 变成; 发现 …，出动; 困 … 救出) → consecutive. Use `and` for simultaneous or listed facts.
  - 此外 / 另外 opening a sentence → (and :op1 implicit-predicate :op2 clause).
  - 除了 X → :subtraction X. X 、 Y 等 N → (N :example (and X Y)).
- Negation: 不 / 没 / 未 / 并未 / 非 / 无 → `:polarity -` on the event, plus (author :full-negative e).
- Aspect:
  - Events that happened → performance. Ongoing (正在) → activity.
  - Recurring or professional work (发行, 报导, 工作, 播出, 礼拜, 常 去) → habitual.
  - 打算, 协助, 救治 → endeavor.
  - Unrealized goals, purposes and planned events (under 打算, 试图, 为, 以, 将, 可, 需要, 愿意, 协助) → process.
  - Always state: identity-91, have-91, have-mod-91, exist-91, include-91, have-rel-role-91, have-org-role-91, have-degree-91, modal verbs, 让-02, adjectives, 认为, 知道, 熟知, 怀疑, 包括, 所在, 掌权, 关联, 愤怒 and holding a post.
  - Rule descriptions in the present (game mechanics, "the player must …") have state on the modal or 让 node and performance on the actions.
- Modal triples:
  - Write (root :modal author) once.
  - Then write (author :full-affirmative e) for EVERY event node, including identity-91, have-91, have-mod-91, exist-91 and events inside content.
  - Write (author :full-negative e) for every event with :polarity -.
  - e must be a defined EVENT variable. Never write a triple for a noun, a name, `and` or but-91.
  - 可 / 能 / 可以 / 可能 / 疑似 / 怀疑 (its content) / 暗示 (its content) → neutral-affirmative. 不太可能 → neutral-negative.
  - Reported content: (source :full-affirmative content-event) or (source :partial-affirmative content-event).
- Temporal triples:
  - Past narration: (document-creation-time :before main event) for the first sentence and for each dated event. With a date: (document-creation-time :before date) and (date :overlap e).
  - Plot or story chain: link each sentence's main event to the previous sentence's main event as (previous :after current).
  - Within a sentence: (main :overlap e), (main :after e) or (main :before e). (A :after B) means B is after A.
  - Present descriptions (what the game contains, how it is played) → (document-creation-time :overlap main event).
  - Never link an event to itself or to a non-event.
- Coreference:
  - Link repeated mentions of the main entities and events as a CHAIN, each to its previous mention: people (every named character), the game or work, the attack / explosion (爆炸, 事件, 事发, 袭击), the concert, places and organizations.
  - Include pronouns and agent nouns (袭击者 → the named attacker; 他们 → the group).
  - Use :same-event for a repeated event (爆炸-01 ↔ 事件 ↔ 事发-01; 25 年前 的 惨剧 in each sentence) and :subset-of for a member of a group (二人 ⊂ 他们; 弟兄 ⊂ 弟弟).
  - Both ends must be defined entity or event nodes of the right kind, never a name node, never an event for an entity (run 1 linked the game to 检查-01 and 进入-01), and never the same node.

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
(s1i / identity-91
    :aspect state
    :ARG1 (s1c / 金币
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1y / 美元)))
    :ARG2 (s1k / 金币
        :quant 1
        :unit (s1z / 种)
        :ARG1-of (s1d / 设计-01
            :aspect performance
            :ARG0 (s1p / person
                :name (s1n / name
                    :op1 "詹姆斯"
                    :op2 "·"
                    :op3 "巴顿"
                    :op4 "·"
                    :op5 "朗埃克")
                :ARG1-of (s1h / have-org-role-91
                    :aspect state
                    :ARG2 (s1g / government-organization
                        :name (s1gn / name
                            :op1 "美国"
                            :op2 "铸币局"))
                    :ARG3 (s1r / 雕刻师
                        :mod (s1o / 首席)))))
        :ARG1-of (s1gr / 获得-01
            :aspect performance
            :ARG1 (s1a / 授权-01
                :aspect performance
                :temporal (s1dt / date-entity
                    :year 1853
                    :month 2
                    :day 21)))
        :ARG1-of (s1pd / 生产-01
            :aspect performance
            :temporal (s1iv / date-interval
                :op1 (s1y1 / date-entity
                    :year 1854)
                :op2 (s1y2 / date-entity
                    :year 1889)))))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / 刻-01
        :aspect state
        :ARG1 (s2x / 头像
            :topic (s2g / 女神
                :mod (s2z / 自由)
                :ARG0-of (s2d / 戴-01
                    :aspect state
                    :ARG1 (s2h / 头饰
                        :mod (s2p / 公主
                            :mod (s2yy / 原住民
                                :mod (s2am / 美洲)))))))
        :ARG2 (s2f / 正面
            :part-of (s2c / 硬币)))
    :op2 (s2e / identity-91
        :aspect state
        :ARG1 (s2m / 中间
            :part-of (s2b / 背面
                :part-of s2c))
        :ARG2 (s2and / and
            :op1 (s2v / 面值)
            :op2 (s2nian / 年份)))
    :op3 (s2ex / exist-91
        :aspect state
        :ARG1 (s2zw / 周围
            :op1 s2m)
        :ARG2 (s2hh / 花环
            :ARG0-of (s2zu / 组成-01
                :aspect state
                :ARG1 (s2zz / and
                    :op1 (s2yu / 玉米)
                    :op2 (s2xm / 小麦)
                    :op3 (s2mh / 棉花)
                    :op4 (s2yc / 烟草)))))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :aspect performance
    :ARG0 (s3g / 国会
        :mod (s3f / 联邦))
    :ARG1 (s3fa / 发行-01
        :aspect performance
        :ARG1 (s3c / 硬币
            :mod (s3s / 银质)
            :mod (s3m / monetary-quantity
                :quant 3
                :unit (s3u / 美分))))
    :temporal (s3d / date-entity
        :year 1851)
    :purpose (s3n / 需要-01
        :polarity -
        :aspect process
        :ARG0 (s3r / 人
            :refer-number plural)
        :ARG1 (s3us / 使用-01
            :aspect process
            :ARG0 s3r
            :ARG1 (s3cc / 分币
                :mod (s3tz / 铜质)
                :ARG1-of (s3h / have-mod-91
                    :aspect state
                    :ARG2 (s3bd / 不得人心
                        :degree intensifier))))
        :temporal (s3gm / 购买-01
            :aspect process
            :ARG0 s3r
            :ARG1 (s3st / 邮票
                :mod (s3mm / monetary-quantity
                    :quant 3
                    :unit (s3u2 / 美分))))
        :mod (s3j / 今后))))

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :aspect performance
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :aspect performance
            :ARG1 (s4fa / 发行-01
                :aspect performance
                :ARG1 (s4c / 金币
                    :mod (s4m / monetary-quantity
                        :quant 3
                        :unit (s4u / 美元))))))
    :temporal (s4h / 后
        :op1 (s4y / temporal-quantity
            :quant 2
            :unit (s4yr / 年)))
    :mod (s4y2 / 又))

# ::snt 5
# sentence level graph:
(s5a / 认为-01
    :aspect state
    :ARG0 (s5src / 来源
        :quant (s5pt / 部分))
    :ARG1 (s5m / 方便-02
        :aspect process
        :ARG0 (s5c / 金币
            :mod (s5zz / 这种))
        :ARG1 (s5b / 购买-01
            :aspect process
            :ARG0 (s5p / 人
                :refer-number plural)
            :ARG1 (s5st / 邮票)
            :quant (s5q / 大量))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 想-04
        :aspect performance
        :ARG0 (s6p / person
            :name (s6n / name
                :op1 "朗埃克"))
        :temporal (s6shj / 设计-01
            :aspect performance
            :ARG0 s6p
            :ARG1 (s6c / 金币
                :mod (s6xx / 新)))
        :ARG1 (s6b / 办法
            :quant (s6dz / 多种)
            :purpose (s6q / 确保-01
                :aspect process
                :ARG0 s6b
                :ARG1 (s6y / have-91
                    :aspect state
                    :ARG1 (s6and / and
                        :op1 s6c
                        :op2 (s6d2 / 金币
                            :mod (s6mq / monetary-quantity
                                :quant 2.5
                                :unit (s6u / 美元))))
                    :ARG2 (s6dd / 区别
                        :mod (s6xw / 显著))))))
    :op2 (s6rx / and
        :op1 (s6ca / 采用-01
            :aspect performance
            :ARG1 (s6pb / 坯饼
                :ARG1-of (s6hd / have-degree-91
                    :aspect state
                    :ARG2 (s6t2 / 薄)
                    :ARG3 (s6geng / 更))))
        :op2 (s6hm / have-mod-91
            :aspect state
            :ARG1 (s6tu / 图案
                :ARG1-of (s6sj / 设计-01
                    :aspect performance))
            :ARG2 (s6bj / 别具一格)
            :mod (s6ye / 也))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :aspect performance
        :ARG0 (s7c / 金币)
        :ARG1 (s7e / 枚
            :quant 100000
            :mod (s7x / 超过-01
                :aspect state))
        :temporal (s7y / 年
            :ord (s7o1 / ordinal-entity
                :value 1)
            :mod (s7h / 后
                :op1 (s7tp / 投产-00
                    :aspect performance
                    :ARG1 s7c)))
        :mod (s7jiu / 就))
    :ARG2 (s7hm / have-mod-91
        :aspect state
        :ARG1 (s7d / 程度
            :possessor s7c
            :topic (s7l / 流通-01
                :aspect state
                :ARG0 s7c))
        :ARG2 (s7yx / 有限
            :degree intensifier)))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a2 / and
        :op1 (s8dt / 不同-01
            :aspect state
            :mod (s8jr / 截然)
            :ARG1 (s8qk / 情况
                :place (s8ed / 东部)))
        :op2 (s8nd / 难得一见-00
            :aspect state
            :ARG1 (s8c / 金币
                :mod (s8mq / monetary-quantity
                    :quant 3
                    :unit (s8m / 美元)))
            :place (s8jy2 / 交易
                :mod (s8sp / 商品)
                :place s8ed)
            :temporal (s8hb / 后
                :op1 (s8ch / 陷入-01
                    :aspect state
                    :ARG0 (s8jj / 经济)
                    :ARG1 (s8dy / 动荡)
                    :cause (s8bf2 / 爆发-01
                        :aspect performance
                        :ARG1 (s8nz / 内战))))
            :mod (s8te / 特别))
        :op3 (s8ch2 / 出现-01
            :aspect performance
            :polarity -
            :temporal (s8hh / 后
                :op1 (s8ci / 此))
            :ARG1 (s8ll / 流通-01
                :aspect state
                :mod (s8fw / 大范围))))
    :ARG2 (s8a / and
        :op1 (s8jy / 接受-01
            :aspect state
            :polarity -
            :ARG0 (s8dq / 地区
                :quant (s8bf / 部分)
                :place (s8xa / 西岸
                    :part-of (s8us / country
                        :name (s8usn / name
                            :op1 "美国"))))
            :ARG1 (s8zh / 纸币))
        :op2 (s8sh / 使用-01
            :aspect process
            :ARG0 s8dq
            :ARG1 (s8and / and
                :op1 (s8jb / 金币)
                :op2 (s8yb / 银币))
            :mod (s8zh2 / 只))))

# ::snt 9
# sentence level graph:
(s9s / and
    :op1 (s9p / 停产-01
        :aspect performance
        :ARG0 (s9c / 金币
            :mod (s9mq / monetary-quantity
                :quant 3
                :unit (s9u / 美元)))
        :temporal (s9d / date-entity
            :year 1889))
    :op2 (s9z / 中止-01
        :aspect performance
        :ARG0 (s9g / 国会)
        :ARG1 (s9sq / 授权-01
            :aspect performance
            :ARG1 (s9fa / 发行-01
                :aspect performance
                :ARG1 s9c))
        :temporal (s9n / 次年)))

# ::snt 10
# sentence level graph:
(s10r / and
    :op1 (s10e / 存在-01
        :aspect state
        :ARG0 (s10h / 硬币
            :mod (s10dz / 这种))
        :ARG1 (s10v / 版本
            :mod (s10nf / 年份)
            :quant (s10dt / 多种)))
    :op2 (s10bu / but-91
        :ARG1 (s10and / and
            :op1 (s10pz / 品种
                :ARG1-of (s10hd / have-degree-91
                    :aspect state
                    :ARG2 (s10rare / 罕见)
                    :ARG3 (s10zu / 最))
                :mod (s10hai / 还)
                :ARG1-of (s10id / identity-91
                    :aspect state
                    :ARG2 (s10ed / 版
                        :mod (s10mm / string-entity
                            :value "1870-S")
                        :ARG1-of (s10db / 打造-01
                            :aspect performance
                            :ARG0 (s10o / government-organization
                                :name (s10on / name
                                    :op1 "旧金山"
                                    :op2 "铸币局"))
                            :temporal (s10yr / date-entity
                                :year 1870)))))
            :op2 (s10ac / 确认-01
                :aspect performance
                :ARG1 (s10ex / 存在-01
                    :aspect state
                    :ARG1 (s10hh / 硬币
                        :quant 1
                        :unit (s10mei / 枚)
                        :mod (s10jj / 仅有)))))
        :ARG2 (s10q / 量
            :quant-of (s10zz / 铸造-01
                :aspect performance
                :ARG1 (s10xv / 版本
                    :quant (s10xu / 许多)
                    :mod (s10qz / 其中)))
            :mod (s10du / 都)
            :ARG1-of (s10hm / have-mod-91
                :aspect state
                :ARG2 (s10sh / 少
                    :degree intensifier)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1a)
               (document-creation-time :before s1iv)
               (s1iv :overlap s1pd)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :after s4t)
               (document-creation-time :before s9d)
               (s9d :overlap s9p)
               (s7o :after s9p)
               (document-creation-time :overlap s2i))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1h)
            (author :full-affirmative s1gr)
            (author :full-affirmative s1a)
            (author :full-affirmative s1pd)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s2ex)
            (author :full-affirmative s2zu)
            (author :full-affirmative s3a)
            (author :full-affirmative s3fa)
            (author :full-negative s3n)
            (author :full-affirmative s3us)
            (author :full-affirmative s3gm)
            (author :full-affirmative s3h)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4fa)
            (author :full-affirmative s5a)
            (author :full-affirmative s5b)
            (author :partial-affirmative s5m)
            (author :full-affirmative s6t)
            (author :full-affirmative s6shj)
            (author :full-affirmative s6q)
            (author :full-affirmative s6y)
            (author :full-affirmative s6ca)
            (author :full-affirmative s6hd)
            (author :full-affirmative s6hm)
            (author :full-affirmative s6sj)
            (author :full-affirmative s7o)
            (author :full-affirmative s7x)
            (author :full-affirmative s7tp)
            (author :full-affirmative s7hm)
            (author :full-affirmative s7l)
            (author :full-affirmative s8dt)
            (author :full-affirmative s8nd)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8bf2)
            (author :full-negative s8ch2)
            (author :full-affirmative s8ll)
            (author :full-negative s8jy)
            (author :neutral-affirmative s8sh)
            (author :full-affirmative s9p)
            (author :full-affirmative s9z)
            (author :full-affirmative s9sq)
            (author :full-affirmative s9fa)
            (author :full-affirmative s10e)
            (author :full-affirmative s10hd)
            (author :full-affirmative s10hm)
            (author :full-affirmative s10id)
            (author :full-affirmative s10db)
            (author :full-affirmative s10ac)
            (author :full-affirmative s10ex)
            (author :full-affirmative s10zz))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10h)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s1p :same-entity s6p)
            (s3r :same-entity s5p)
            (s10o :subset-of s1g)
            (s10xv :subset-of s10v)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :mod (s1q / monetary-quantity
            :quant 3
            :unit (s1u / 美元))
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / person
                :name (s1n / name
                    :op1 "詹姆斯"
                    :op2 "·"
                    :op3 "巴顿"
                    :op4 "·"
                    :op5 "朗埃克"))
            :aspect performance)
        :ARG1-of (s1gr / 获得-01
            :ARG1 (s1au / 授权-01
                :aspect performance)
            :temporal (s1dt / date-entity
                :year 1853
                :month 2
                :day 21)
            :aspect performance))
    :ARG2 (s1k / 金币
        :ARG1-of (s1pr / 生产-01
            :temporal (s1y / date-interval
                :op1 (s1y1 / date-entity
                    :year 1854)
                :op2 (s1y2 / date-entity
                    :year 1889))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / 刻-01
        :ARG1 (s2h / 头像
            :mod (s2g / 女神
                :mod (s2f / 自由)
                :ARG1-of (s2w / 戴-01
                    :ARG0 s2g
                    :ARG1 (s2t / 头饰
                        :mod (s2x / 公主
                            :mod (s2y / 原住民
                                :mod (s2am / 美洲))))
                    :aspect state)))
        :ARG2 (s2z / 正面
            :part-of (s2b / 硬币))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2zz / 中间
            :part-of (s2bz / 背面))
        :ARG2 (s2and / and
            :op1 (s2mv / 面值)
            :op2 (s2nv / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2r / 周围
            :op1 s2zz)
        :ARG2 (s2hu / 花环
            :ARG1-of (s2zu / 组成-01
                :ARG1 (s2yy / and
                    :op1 (s2m / 玉米)
                    :op2 (s2xm / 小麦)
                    :op3 (s2mh / 棉花)
                    :op4 (s2yc / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / 国会
        :mod (s3f / 联邦))
    :ARG1 (s3fa / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3ag / 银)
            :mod (s3mq / monetary-quantity
                :quant 3
                :unit (s3u / 美分)))
        :aspect process)
    :temporal (s3d / date-entity
        :year 1851)
    :purpose (s3yb / 方便-01
        :ARG1 (s3ren / 需要-01
            :ARG0 (s3pe / person
                :refer-number plural)
            :polarity -
            :ARG1 (s3us / 使用-01
                :ARG0 s3pe
                :ARG1 (s3tc / 分币
                    :material (s3cu / 铜)
                    :mod (s3bu / 不得人心
                        :degree intensifier))
                :temporal (s3gm / 购买-01
                    :ARG0 s3pe
                    :ARG1 (s3yz / 邮票
                        :mod (s3mq2 / monetary-quantity
                            :quant 3
                            :unit (s3u2 / 美分)))
                    :aspect process)
                :aspect process)
            :aspect state)
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4tg / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4ac / 授权-01
        :ARG0 (s4fa / 法案)
        :ARG1 (s4fh / 发行-01
            :ARG1 (s4c / 金币
                :mod (s4mq / monetary-quantity
                    :quant 3
                    :unit (s4u / 美元)))
            :aspect process)
        :aspect process)
    :temporal (s4hou / 后
        :op1 (s4tq / temporal-quantity
            :quant 2
            :unit (s4nian / 年)))
    :mod (s4you / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5ren / 认为-01
    :ARG0 (s5src / 来源
        :mod (s5bf / 部分))
    :ARG1 (s5fa / 方便-02
        :ARG0 (s5c / 金币
            :mod (s5zh / 这种))
        :ARG1 (s5bu / 购买-01
            :ARG0 (s5pe / person
                :refer-number plural)
            :ARG1 (s5st / 邮票)
            :quant (s5dl / 大量)
            :aspect process)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-04
    :ARG0 (s6p / person
        :name (s6n / name
            :op1 "朗埃克"))
    :ARG1 (s6bf / 办法
        :quant (s6d / 多种)
        :ARG1-of (s6en / 确保-01
            :ARG0 s6bf
            :ARG1 (s6dp / 区别-01
                :ARG0 (s6and / and
                    :op1 (s6xb / 币
                        :mod (s6xn / 新))
                    :op2 (s6cc / 金币
                        :mod (s6mq / monetary-quantity
                            :quant 2.5
                            :unit (s6u / 美元))))
                :mod (s6xs / 显著)
                :aspect state)
            :aspect process)
        :example (s6xy / and
            :op1 (s6ca / 采用-01
                :ARG1 (s6pb / 坯饼
                    :ARG1-of (s6hd / have-degree-91
                        :ARG2 (s6bo / 薄)
                        :ARG3 (s6geng / 更)
                        :aspect state))
                :aspect performance)
            :op2 (s6ds / 设计-01
                :ARG1 (s6tu / 图案
                    :ARG1-of (s6mo / have-mod-91
                        :ARG2 (s6bb / 别具一格)
                        :aspect state))
                :mod (s6ye / 也)
                :aspect performance)))
    :temporal (s6sj / 设计-01
        :ARG0 s6p
        :ARG1 (s6gc / 金币)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c2 / 出产-01
        :ARG0 (s7c / 金币)
        :ARG1 (s7m / 枚
            :quant (s7g / 超过-01
                :ARG1 100000))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity
                :value 1)
            :mod (s7h / 后
                :op1 (s7tt / 投产-01
                    :ARG1 s7c)))
        :aspect performance)
    :ARG2 (s7yx / have-mod-91
        :ARG1 (s7lp / 程度
            :mod (s7lt / 流通-01
                :ARG0 s7c
                :aspect state))
        :ARG2 (s7xy / 有限
            :degree intensifier)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8d / 不同-01
            :ARG1 (s8q / 情况
                :place (s8e / 东部))
            :degree intensifier
            :aspect state)
        :op2 (s8f / 难得一见-00
            :ARG1 (s8g / 金币
                :mod (s8mq / monetary-quantity
                    :quant 3
                    :unit (s8u / 美元)))
            :place (s8tr / 交易
                :mod (s8cm / 商品)
                :place s8e)
            :mod (s8j / 基本上)
            :temporal (s8h / 后
                :op1 (s8i / 陷入-01
                    :ARG0 (s8k / 经济)
                    :ARG1 (s8l / 动荡)
                    :reason (s8m / 爆发-01
                        :ARG1 (s8n / 内战))
                    :aspect performance))
            :aspect state)
        :op3 (s8p / 出现-01
            :polarity -
            :ARG1 (s8r / 流通-01
                :mod (s8sc / 大范围))
            :mod (s8t / 再)
            :temporal (s8hh / 后
                :op1 (s8hi / 此))
            :aspect performance))
    :ARG2 (s8ac / and
        :op1 (s8c / 接受-01
            :polarity -
            :ARG0 (s8w / 地区
                :mod (s8xw / 西岸)
                :place (s8usa / country
                    :name (s8un / name
                        :op1 "美国")))
            :ARG1 (s8pb / 纸币)
            :aspect state)
        :op2 (s8us / 使用-01
            :mod (s8zh / 只)
            :ARG0 s8w
            :ARG1 (s8and2 / and
                :op1 (s8gj / 金币)
                :op2 (s8yb / 银币))
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9p / 停产-01
        :ARG0 (s9g / 金币
            :mod (s9mq / monetary-quantity
                :quant 3
                :unit (s9u / 美元)))
        :temporal (s9d / date-entity
            :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9gv / 国会)
        :ARG1 (s9a / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9g
                :aspect process)
            :aspect performance)
        :temporal (s9x / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10e / 存在-01
        :ARG0 (s10c / 硬币
            :mod (s10zh / 这种))
        :ARG1 (s10v / 版本
            :quant (s10d / 多种)
            :mod (s10nian / 年份))
        :aspect state)
    :op2 (s10b / but-91
        :ARG1 (s10x / 版本
            :name (s10xn / name
                :op1 "1870-S")
            :ARG1-of (s10rr / have-degree-91
                :ARG2 (s10rc / 罕见-01
                    :aspect state)
                :ARG3 (s10mo / 最)
                :aspect state)
            :ARG1-of (s10k / 打造-01
                :ARG0 (s10mint / government-organization
                    :name (s10mn / name
                        :op1 "旧金山"
                        :op2 "铸币局"))
                :temporal (s10y / date-entity
                    :year 1870)
                :aspect performance))
        :ARG2 (s10ex / 确认-02
            :ARG1 (s10ef / 存在-01
                :ARG1 (s10ez / 枚
                    :quant 1)
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s1dt)
               (s1dt :overlap s1gr)
               (document-creation-time :overlap s2c)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :after s4tg)
               (document-creation-time :overlap s5ren)
               (document-creation-time :before s6x)
               (s6x :after s7c2)
               (s7c2 :after s9p)
               (document-creation-time :overlap s8d)
               (document-creation-time :before s9p)
               (document-creation-time :overlap s10e))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1gr)
            (author :full-affirmative s1au)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2c)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2w)
            (author :full-affirmative s2zu)
            (author :full-affirmative s3a)
            (author :full-affirmative s3fa)
            (author :full-affirmative s3yb)
            (author :full-negative s3ren)
            (author :full-affirmative s3us)
            (author :full-affirmative s3gm)
            (author :full-affirmative s4tg)
            (author :full-affirmative s4ac)
            (author :full-affirmative s4fh)
            (author :full-affirmative s5ren)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5bu)
            (author :full-affirmative s6x)
            (author :full-affirmative s6en)
            (author :full-affirmative s6dp)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6ca)
            (author :full-affirmative s6ds)
            (author :full-affirmative s7c2)
            (author :full-affirmative s7tt)
            (author :full-affirmative s7yx)
            (author :full-affirmative s8d)
            (author :full-affirmative s8f)
            (author :full-affirmative s8i)
            (author :full-affirmative s8m)
            (author :full-negative s8p)
            (author :full-affirmative s8us)
            (author :full-negative s8c)
            (author :full-affirmative s9p)
            (author :full-affirmative s9z)
            (author :full-affirmative s9a)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10ex)
            (author :full-affirmative s10ef))
    :coref ((s1p :same-entity s6p)
            (s1c :same-entity s2b)
            (s2b :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6gc)
            (s6gc :same-entity s7c)
            (s7c :same-entity s8g)
            (s8g :same-entity s9g)
            (s9g :same-entity s10c)
            (s3g :same-entity s4g)
            (s4g :same-entity s9gv)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (8 more)
  you have, the gold does not: identity-91; identity-91 :aspect state; identity-91 :ARG1 金币; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·" ... (20 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: and :op1 刻有-01; 刻有-01; 刻有-01 :ARG1 硬币; 刻有-01 :ARG2 头像; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲 ... (14 more)
  you have, the gold does not: and :op1 刻-01; 刻-01; 刻-01 :aspect state; 刻-01 :ARG1 头像; 头像 :topic 女神; 戴-01 :ARG0 女神; 戴-01; 戴-01 :aspect state; 戴-01 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 刻-01 :ARG2 正面; 硬币 :part 正面 ... (11 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 硬币 :unit 美分; 硬币 :quant 3; 硬币 :material 银质; 授权-01 :time date-entity; 需要-01 :ARG0 人们; 人们; 分币 :material 铜质; 分币 :mod 不得人心 ... (9 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 硬币 :mod 银质; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 授权-01 :temporal date-entity; 需要-01 :polarity -; 需要-01 :aspect process; 需要-01 :ARG0 人; 人 ... (17 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :aspect performance; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2 ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量 ... (1 more)
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :aspect process; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 人 :refer-number plural; 购买-01 :quant 大量
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 确保-01 :aspect state; 办法 :quant 多; 多 ... (19 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :aspect performance; 想-04 :ARG0 person; 想-04 :temporal 设计-01; 设计-01 :aspect performance; 金币 :mod 新; 新; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :aspect process; 确保-01 :ARG0 办法; 确保-01 :ARG1 have-91 ... (33 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 后 :op1 投产-01; 投产-01; 投产-01 :ARG1 金币; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年 ... (10 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG0 金币; 出产-01 :ARG1 枚; 枚 :quant 100000; 枚 :mod 超过-01; 超过-01; 超过-01 :aspect state; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :mod 后; 后 :op1 投产-00; 投产-00; 投产-00 :aspect performance; 投产-00 :ARG1 金币 ... (13 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state ... (28 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 不同-01; 不同-01; 不同-01 :aspect state; 不同-01 :mod 截然; 截然; 不同-01 :ARG1 情况; 情况 :place 东部; 东部; and :op2 难得一见-00; 难得一见-00; 难得一见-00 :aspect state; 难得一见-00 :ARG1 金币; 金币 :mod monetary-quantity ... (31 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量 ... (27 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :aspect state; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; and :op2 but-91; but-91 :ARG1 and; and :op1 品种; have-degree-91 :ARG1 品种; have-degree-91; have-degree-91 :aspect state; have-degree-91 :ARG2 罕见 ... (42 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)) ... (45 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 授权-01(s1)); (document-creation-time :before date-interval(s1)); (date-interval(s1) :overlap 生产-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative have-org-role-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻-01(s2)); (author :full-affirmative 刻-01(s2)); (author :full-affirmative 戴-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative have-mod-91(s3)); (授权-01(s3) :after 通过-01(s4)); (author :full-affirmative 通过-01(s4)); (硬币(s2) :same-entity 金币(s4)); (国会(s3) :same-entity 国会(s4)); (author :partial-affirmative 方便-02(s5)); (人(s3) :same-entity 人(s5)); (author :full-affirmative 想-04(s6)); (author :full-affirmative 设计-01(s6)); (author :full-affirmative have-91(s6)); (author :full-affirmative 采用-01(s6)) ... (31 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name; name :op1 "铸币局" ... (14 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; 获得-01 :ARG1 金币; 获得-01 :ARG1 授权-01; 授权-01; 授权-01 :aspect performance; 获得-01 :temporal date-entity ... (10 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: and :op1 刻有-01; 刻有-01; 刻有-01 :ARG1 硬币; 刻有-01 :ARG2 头像; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲 ... (15 more)
  you have, the gold does not: and :op1 刻-01; 刻-01; 刻-01 :ARG1 头像; 头像 :mod 女神; 戴-01 :ARG1 女神; 戴-01; 戴-01 :ARG0 女神; 戴-01 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 戴-01 :aspect state; 刻-01 :ARG2 正面; 硬币 :part 正面 ... (12 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 硬币 :unit 美分; 硬币 :quant 3; 硬币 :material 银质; 银质; 发行-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01 :ARG0 人们 ... (13 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 硬币 :material 银; 银; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 发行-01 :aspect process; 授权-01 :temporal date-entity; 授权-01 :purpose 方便-01; 方便-01 ... (19 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 授权-01; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 发行-01 :aspect process; 授权-01 :aspect process; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity ... (6 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量; 方便-01 :aspect habitual
  you have, the gold does not: 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 person; person; person :refer-number plural; 购买-01 :quant 大量; 方便-02 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 区别; 区别 :mod 显著 ... (22 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :ARG1 办法; 确保-01 :ARG0 办法; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG0 and; and :op1 币; 币; 币 :mod 新; 新 ... (33 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; 投产-01 :aspect performance ... (7 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG0 金币; 出产-01 :ARG1 枚; 枚 :quant 超过-01; 超过-01; 超过-01 :ARG1 100000; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :mod 后; but-91 :ARG2 have-mod-91; have-mod-91; have-mod-91 :ARG1 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币 ... (5 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 部分; 地区 :place 西岸; country :part 西岸; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name ... (30 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 不同-01; 不同-01; 不同-01 :ARG1 情况; 情况 :place 东部; 东部; 不同-01 :degree intensifier; 不同-01 :aspect state; and :op2 难得一见-00; 难得一见-00; 难得一见-00 :ARG1 金币; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3 ... (30 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 金币 :quant 3; 金币 :unit 美元; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01
  you have, the gold does not: 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect process
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量 ... (34 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; 存在-01 :aspect state; and :op2 but-91; but-91 :ARG1 版本; 版本 :name name; have-degree-91 :ARG1 版本; have-degree-91; have-degree-91 :ARG2 罕见-01; 罕见-01 ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)) ... (43 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻-01(s2)); (author :full-affirmative 刻-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 戴-01(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (author :full-affirmative 方便-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (授权-01(s3) :after 通过-01(s4)); (author :full-affirmative 通过-01(s4)); (硬币(s2) :same-entity 金币(s4)); (国会(s3) :same-entity 国会(s4)); (document-creation-time :overlap 认为-01(s5)); (author :full-affirmative 方便-02(s5)); (document-creation-time :before 想-04(s6)); (author :full-affirmative 想-04(s6)); (author :full-affirmative 区别-01(s6)); (author :full-affirmative 设计-01(s6)); (author :full-affirmative 采用-01(s6)); (author :full-affirmative 设计-01(s6)) ... (18 more)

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
(s1a / and
    :op1 (s1e / 推出-01
        :aspect performance
        :ARG0 (s1p / company
            :name (s1n / name
                :op1 "苹果"))
        :ARG1 (s1d / 装置
            :mod (s1r / 现实
                :mod (s1g / 增强))
            :ord (s1o / ordinal-entity
                :value 1)
            :possessor s1p
            :ARG1-of (s1i / identity-91
                :aspect state
                :ARG2 (s1q / product
                    :name (s1qn / name
                        :op1 "“"
                        :op2 "Apple"
                        :op3 "Vision"
                        :op4 "Pro"
                        :op5 "”")))))
    :op2 (s1e2 / 定价-01
        :aspect state
        :ARG0 s1d
        :ARG1 (s1m / monetary-quantity
            :quant 3499
            :unit (s1y / 美元))))
# ::snt 2
# sentence level graph:
(s2e / 发布-01
    :aspect performance
    :ARG0 (s2p / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2pr / product
        :name (s2pn / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2a / 活动
        :temporal (s2d / date-entity
            :weekday (s2wd / 星期一)
            :timezone (s2z / 时间
                :mod (s2w / 西岸
                    :place (s2u / country
                        :name (s2un / name
                            :op1 "美国")))))))
# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 搭载-01
        :aspect state
        :ARG0 (s3d / 显示器
            :mod (s3h / 头戴))
        :ARG1 (s3and / and
            :op1 (s3c / 传感器
                :quant 5
                :unit (s3g / 个))
            :op2 (s3l / 镜头
                :quant 12
                :unit (s3g2 / 个))))
    :op2 (s3cf / 配置-01
        :aspect state
        :mod (s3bing / 并)
        :mod (s3ge / 各)
        :ARG0 s3d
        :ARG1 (s3sc / 荧幕
            :quant 1
            :unit (s3m2 / 面)
            :mod (s3k4 / 4K))
        :ARG2 (s3yj / 眼睛
            :quant 2))
    :op3 (s3ex / exist-91
        :aspect state
        :ARG1 (s3m / 正面
            :part-of s3d)
        :ARG2 (s3f2 / 荧幕
            :quant 1
            :unit (s3m3 / 面)))
    :op4 (s3k / 可-02
        :aspect state
        :ARG1 (s3zs / 展示-01
            :aspect process
            :ARG0 s3f2
            :ARG1 (s3yan / 眼部
                :possessor (s3yong / 用家)))))
# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4rs / resemble-91
        :aspect state
        :ARG1 (s4hm / 头盔)
        :ARG2 (s4cz / 传闻
            :mod (s4ea / 早前)))
    :op2 (s4k / 可-02
        :aspect state
        :ARG1 (s4ct / 控制-01
            :aspect performance
            :ARG1 s4hm
            :medium (s4and / and
                :op1 (s4yq / 眼球)
                :op2 (s4sb / 手部)
                :op3 (s4yy / 语音))))
    :op3 (s4lx / 连线-01
        :aspect performance
        :ARG0 s4hm)
    :op4 (s4cz2 / 操作-01
        :aspect performance
        :ARG0 s4hm
        :ARG1 (s4mac / 电脑
            :mod (s4mm / product
                :name (s4mn / name
                    :op1 "Mac"))
            :possessor (s4ap / company
                :name (s4an / name
                    :op1 "苹果")))))
# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :aspect state
        :ARG0 (s5h / 头盔)
        :ARG1 (s5cpu / 处理器
            :mod (s5m2 / M2)
            :possessor (s5ap / company
                :name (s5an / name
                    :op1 "苹果"))))
    :op2 (s5b / 表示-01
        :aspect performance
        :ARG0 s5ap
        :ARG1 (s5k / 可-02
            :aspect state
            :ARG1 (s5j / 减少-01
                :aspect process
                :quote s5b
                :ARG0 (s5r / 处理器
                    :mod (s5r1 / R1)
                    :ARG1-of (s5yan / 研发-01
                        :aspect performance
                        :mod (s5zh / 专门)))
                :ARG1 (s5bs / 不适
                    :temporal (s5cz / 操作-01
                        :aspect performance
                        :ARG0 (s5yh / 用家)))))))
# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6z / 指-02
        :aspect performance
        :ARG0 (s6ap / company
            :name (s6an / name
                :op1 "苹果"))
        :ARG1 (s6sx / 上市-01
            :aspect process
            :ARG0 (s6dx / 显示器
                :mod (s6t / 头戴))
            :place (s6us / country
                :name (s6usn / name
                    :op1 "美国"))
            :temporal (s6c / 初
                :mod (s6my / 明年))))
    :op2 (s6id / identity-91
        :aspect state
        :ARG1 (s6pr / 价格)
        :ARG2 (s6mq / monetary-quantity
            :quant 3499
            :unit (s6yd / 美元))))
# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :aspect state
        :temporal (s7mu / 目前)
        :ARG0 (s7meta / company
            :name (s7mn / name
                :op1 "Meta")
            :ARG0-of (s7sh / 收购-01
                :aspect performance
                :ARG1 (s7oc / company
                    :name (s7ocn / name
                        :op1 "Oculus"))
                :temporal (s7yr / date-entity
                    :year 2014)))
        :ARG1 (s7m / 市场
            :mod (s7hd / 头盔
                :mod (s7and / and
                    :op1 (s7xr / 现实
                        :mod (s7vr / 虚拟)
                        :mod (s7vrn / VR))
                    :op2 (s7ar / 现实
                        :mod (s7ag / 增强)
                        :mod (s7arn / AR))))))
    :op2 (s7sl / 售卖-01
        :aspect performance
        :ARG1 (s7qp / 头盔
            :possessor s7meta
            :mod (s7hg / 级
                :mod (s7gd / 高端))
            :ARG1-of (s7id / identity-91
                :aspect state
                :ARG2 (s7qpr / product
                    :name (s7qn / name
                        :op1 "Quest"
                        :op2 "Pro"))))
        :other-role (s7m1 / monetary-quantity
            :quant 1500
            :unit (s7y1 / 美元))
        :temporal (s7tc / 推出-01
            :aspect performance
            :ARG1 s7qp
            :place (s7us / country
                :name (s7usn / name
                    :op1 "美国"))
            :temporal (s7gang / 刚)))
    :op3 (s7jj / 降价-01
        :aspect performance
        :ARG1 s7qp
        :temporal (s7qh / 其后)
        :end-state (s7m2 / monetary-quantity
            :quant 999
            :unit (s7y2 / 美元)))
    :op4 (s7dj / 定价-01
        :aspect state
        :ARG0 (s7q3 / product
            :name (s7q3n / name
                :op1 "Quest"
                :op2 "3")
            :mod (s7zz / 最新)
            :mod (s7kuan / 款)
            :topic (s7mk / 市场
                :mod (s7pj / 普及)))
        :ARG1 (s7m3 / monetary-quantity
            :quant 500
            :unit (s7y3 / 美元))
        :mod (s7ze / 则)))
# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 下跌-02
        :aspect performance
        :ARG0 (s8st / 股价
            :possessor (s8ap / company
                :name (s8apn / name
                    :op1 "苹果")))
        :source (s8h / 高位
            :mod (s8dd / 当日)
            :ARG1-of (s8id / identity-91
                :aspect state
                :ARG2 (s8mq / monetary-quantity
                    :quant 184
                    :unit (s8y / 美元))))
        :temporal (s8hou / 后
            :op1 (s8tui / 推出-01
                :aspect performance
                :ARG1 (s8avp / product
                    :name (s8avn / name
                        :op1 "Apple"
                        :op2 "Vision"
                        :op3 "Pro")))))
    :op2 (s8sh / 收市-00
        :aspect performance
        :ARG1 s8st
        :temporal (s8dt / date-entity
            :weekday (s8wd / 星期一))
        :other-role (s8bao / 报-01
            :aspect performance
            :ARG1 (s8m / monetary-quantity
                :quant 179.58
                :unit (s8yuan / 元))))
    :op3 (s8die / 跌-01
        :aspect performance
        :ARG0 s8st
        :ARG1 (s8pe / percentage-entity
            :value 0.8)
        :ARG2 (s8pd / 前一日)))
# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :aspect performance
        :manner (s9lx / 陆续)
        :ARG0 (s9g / 巨擎
            :mod (s9k / 科技)
            :example (s9and / and
                :op1 (s9ms / company
                    :name (s9msn / name
                        :op1 "微软"))
                :op2 (s9gg / company
                    :name (s9ggn / name
                        :op1 "Google"))))
        :ARG1 (s9jz / 竞逐-01
            :aspect activity
            :ARG1 (s9pt / 平台
                :mod (s9dl / 对话
                    :mod (s9zn / 智能
                        :mod (s9rn / 人工))))))
    :op2 (s9fb / 发布-01
        :aspect performance
        :polarity -
        :ARG0 (s9ap / company
            :name (s9apn / name
                :op1 "苹果"))
        :ARG1 (s9cp / 产品
            :mod (s9xn / 新)
            :mod (s9xg / 相关))
        :place (s9dh / 大会
            :mod (s9kf / 开发商))
        :mod (s9jiu / 就)))
# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10sb / subtract-91
        :aspect state
        :ARG1 (s10tc / 推出-01
            :aspect performance
            :ARG0 (s10ap / company
                :name (s10apn / name
                    :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10in / 吋)
                :possessor (s10cm / 电脑
                    :mod (s10bj / 笔记本
                        :mod (s10gr / 个人))
                    :mod (s10lt / 轻薄)
                    :ARG1-of (s10id / identity-91
                        :aspect state
                        :ARG2 (s10mba / product
                            :name (s10mbn / name
                                :op1 "MacBook"
                                :op2 "Air")))))
            :ord (s10ord / ordinal-entity
                :value 1)
            :mod (s10hai / 还))
        :ARG2 (s10gx / 更新-01
            :aspect habitual
            :ARG1 (s10osb / 操作系统
                :mod (s10pf / 平台)
                :mod (s10ge / 各个))
            :frequency (s10nd / 年度)))
    :op2 (s10rs / resemble-91
        :aspect state
        :ARG1 (s10nv / product
            :name (s10nvn / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10xb / 新版))
        :ARG2 (s10mp / 产品
            :mod (s10mc / Mac)
            :mod (s10ot / 其他)
            :mod (s10xn / 新)
            :ARG1-of (s10fb / 发布-01
                :aspect performance
                :temporal (s10wd / date-entity
                    :weekday (s10wd2 / 星期一)))))
    :op3 (s10ii / instead-of-91
        :aspect state
        :ARG1 (s10yf / 研发-01
            :aspect performance
            :ARG0 s10ap
            :manner (s10zz / 自主)
            :ARG1 (s10proc / 处理器
                :mod (s10all / 全部)))
        :ARG2 (s10ty / 提供-01
            :aspect performance
            :ARG0 (s10in2 / company
                :name (s10inn / name
                    :op1 "英特尔")
                :ARG1-of (s10id2 / identity-91
                    :aspect state
                    :ARG2 (s10mk / 制造商
                        :mod (s10pc / 处理器))))
            :ARG1 s10proc))
    :op4 (s10xh / 下挫-01
        :aspect performance
        :ARG0 (s10stk / 股价
            :possessor s10in2)
        :ARG1 (s10pe2 / percentage-entity
            :value 4.6)
        :temporal (s10dd / 当日)))
# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1e :overlap s1e2)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s2e)
               (document-creation-time :before s2d)
               (s2d :overlap s2e)
               (document-creation-time :overlap s3e)
               (s3e :overlap s3cf)
               (s3e :overlap s3ex)
               (s3e :overlap s3k)
               (s3k :overlap s3zs)
               (document-creation-time :overlap s4rs)
               (s4rs :overlap s4ct)
               (s4rs :overlap s4lx)
               (s4rs :overlap s4cz2)
               (s4rs :overlap s4k)
               (document-creation-time :overlap s5p)
               (s5p :overlap s5b)
               (s5b :overlap s5k)
               (s5k :overlap s5j)
               (s5j :overlap s5cz)
               (document-creation-time :before s6z)
               (s6z :overlap s6id)
               (document-creation-time :after s6sx)
               (document-creation-time :overlap s7z)
               (document-creation-time :before s7sl)
               (s7sl :overlap s7tc)
               (s7sl :overlap s7jj)
               (s7sl :overlap s7dj)
               (document-creation-time :overlap s7id)
               (document-creation-time :before s8tui)
               (s8tui :after s8x)
               (document-creation-time :before s8x)
               (s8x :overlap s8die)
               (s8x :overlap s8sh)
               (s8sh :overlap s8bao)
               (document-creation-time :overlap s8id)
               (document-creation-time :before s9t)
               (s9t :overlap s9jz)
               (s9t :overlap s9fb)
               (document-creation-time :before s10tc)
               (s10tc :overlap s10gx)
               (document-creation-time :overlap s10sb)
               (document-creation-time :overlap s10rs)
               (s10rs :overlap s10fb)
               (document-creation-time :overlap s10ii)
               (s10ii :overlap s10yf)
               (s10ii :overlap s10ty)
               (document-creation-time :before s10xh))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s1e2)
            (author :full-affirmative s1i)
            (author :full-affirmative s2e)
            (author :full-affirmative s3e)
            (author :full-affirmative s3cf)
            (author :full-affirmative s3ex)
            (author :full-affirmative s3k)
            (s3k :neutral-affirmative s3zs)
            (author :full-affirmative s4rs)
            (author :full-affirmative s4k)
            (s4k :neutral-affirmative s4ct)
            (author :neutral-affirmative s4lx)
            (author :neutral-affirmative s4cz2)
            (author :full-affirmative s5p)
            (author :full-affirmative s5b)
            (s5ap :full-affirmative s5k)
            (s5ap :full-affirmative s5j)
            (s5k :neutral-affirmative s5j)
            (s5ap :full-affirmative s5yan)
            (s5ap :full-affirmative s5cz)
            (author :full-affirmative s6z)
            (author :full-affirmative s6id)
            (s6ap :full-affirmative s6sx)
            (author :full-affirmative s7z)
            (author :full-affirmative s7sh)
            (author :full-affirmative s7sl)
            (author :full-affirmative s7tc)
            (author :full-affirmative s7jj)
            (author :full-affirmative s7dj)
            (author :full-affirmative s7id)
            (author :full-affirmative s8x)
            (author :full-affirmative s8tui)
            (author :full-affirmative s8sh)
            (author :full-affirmative s8bao)
            (author :full-affirmative s8die)
            (author :full-affirmative s8id)
            (author :full-affirmative s9t)
            (author :full-affirmative s9jz)
            (author :full-negative s9fb)
            (author :full-affirmative s10sb)
            (author :full-affirmative s10tc)
            (author :full-affirmative s10gx)
            (author :full-affirmative s10rs)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10ii)
            (author :full-affirmative s10yf)
            (author :full-affirmative s10ty)
            (author :full-affirmative s10xh))
    :coref ((s1d :same-entity s3d)
            (s3d :same-entity s4hm)
            (s4hm :same-entity s5h)
            (s5h :same-entity s6dx)
            (s1p :same-entity s2p)
            (s2p :same-entity s4ap)
            (s4ap :same-entity s5ap)
            (s5ap :same-entity s6ap)
            (s6ap :same-entity s8ap)
            (s8ap :same-entity s9ap)
            (s9ap :same-entity s10ap)
            (s1q :same-entity s2pr)
            (s2pr :same-entity s8avp)
            (s1e :same-event s2e)
            (s2e :same-event s8tui)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1p / company
            :name (s1n / name
                :op1 "苹果"))
        :ARG1 (s1d / 装置
            :mod (s1z / 增强)
            :mod (s1x / 现实)
            :possessor s1p
            :ord (s1o / ordinal-entity
                :value 1)
            :ARG1-of (s1i / identity-91
                :ARG2 (s1v / product
                    :name (s1vn / name
                        :op1 "Apple"
                        :op2 "Vision"
                        :op3 "Pro"))
                :aspect state))
        :aspect performance)
    :op2 (s1pr / 定价-01
        :ARG0 s1d
        :ARG1 (s1m / monetary-quantity
            :quant 3499
            :unit (s1u / 美元))
        :aspect performance))
# ::snt 2
# sentence level graph:
(s2t / 发布-01
    :ARG0 (s2p / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2v / product
        :name (s2vn / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2a / 活动
        :temporal (s2d / date-entity
            :weekday 1)
        :place (s2c / country
            :name (s2cn / name
                :op1 "美国")))
    :aspect performance)
# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3c / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3h / 头戴))
        :ARG1 (s3and / and
            :op1 (s3s / 传感器
                :quant 5
                :unit (s3u / 个))
            :op2 (s3l / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect performance)
    :op2 (s3cf / 配置-01
        :ARG0 s3d
        :ARG1 (s3f / 荧幕
            :quant 2
            :unit (s3u3 / 面)
            :mod (s3k4 / 4K))
        :ARG2 (s3e / 眼睛
            :quant 2
            :unit (s3u4 / 个))
        :mod (s3b / 并)
        :aspect performance)
    :op3 (s3ex / exist-91
        :ARG1 (s3m / 正面
            :part-of s3d)
        :ARG2 (s3y / 荧幕
            :quant 1
            :unit (s3u5 / 面))
        :aspect state)
    :op4 (s3kk / 可-02
        :ARG1 (s3zs / 展示-01
            :ARG0 s3y
            :ARG1 (s3ey / 眼部
                :possessor (s3yo / 用家))
            :aspect process)
        :aspect state))
# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4r / resemble-91
        :ARG1 (s4h / 头盔)
        :ARG2 (s4cz / 传闻
            :temporal (s4e / 早前))
        :aspect state)
    :op2 (s4ke / 可-02
        :ARG1 (s4kz / 控制-01
            :ARG1 s4h
            :medium (s4and / and
                :op1 (s4ey / 眼球)
                :op2 (s4sh / 手部)
                :op3 (s4yy / 语音))
            :aspect process)
        :aspect state)
    :op3 (s4kc / and
        :op1 (s4lx / 连线-01
            :ARG0 s4h
            :aspect process)
        :op2 (s4cz2 / 操作-01
            :ARG0 s4h
            :ARG1 (s4m / 电脑
                :mod (s4mac / product
                    :name (s4mn / name
                        :op1 "Mac"))
                :possessor (s4ap / company
                    :name (s4apn / name
                        :op1 "苹果")))
            :aspect process)))
# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5pz / have-91
        :ARG1 (s5h / 头盔)
        :ARG2 (s5p / 处理器
            :mod (s5m / product
                :name (s5mn / name
                    :op1 "M2"))
            :possessor (s5ap / company
                :name (s5apn / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 s5ap
        :ARG1 (s5ky / 可-02
            :ARG1 (s5js / 减少-01
                :ARG0 (s5r1 / 处理器
                    :mod (s5rr / product
                        :name (s5rrn / name
                            :op1 "R1"))
                    :ARG1-of (s5yf / 研发-01
                        :ARG0 s5ap
                        :aspect performance))
                :ARG1 (s5bu / 不适
                    :temporal (s5op / 操作-01
                        :ARG0 (s5u / 用家)
                        :aspect process))
                :quote s5b
                :aspect process)
            :aspect state)
        :aspect performance))
# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6p / company
        :name (s6pn / name
            :op1 "苹果"))
    :ARG1 (s6a / and
        :op1 (s6sh / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6h / 头戴))
            :place (s6c / country
                :name (s6cn / name
                    :op1 "美国"))
            :temporal (s6y / 初
                :mod (s6my / 明年))
            :quote s6z
            :aspect process)
        :op2 (s6ig / identity-91
            :ARG1 (s6pr / 价格)
            :ARG2 (s6mq / monetary-quantity
                :quant 3499
                :unit (s6u / 美元))
            :aspect state)))
# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7zh / 主导-01
        :ARG0 (s7meta / company
            :name (s7mn / name
                :op1 "Meta"))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔))
        :temporal (s7tt / 目前)
        :aspect state)
    :op2 (s7sx / 售卖-01
        :ARG1 (s7q / product
            :name (s7qn / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g2 / 高端)
            :possessor s7meta)
        :other-role (s7mq1 / monetary-quantity
            :quant 1500
            :unit (s7u1 / 美元))
        :temporal (s7tu / 推出-01
            :ARG1 s7q
            :place (s7us / country
                :name (s7usn / name
                    :op1 "美国"))
            :mod (s7gg / 刚)
            :aspect performance)
        :aspect performance)
    :op3 (s7jj / 降价-01
        :ARG1 s7q
        :end-state (s7mq2 / monetary-quantity
            :quant 999
            :unit (s7u2 / 美元))
        :temporal (s7o / 其后)
        :aspect performance)
    :op4 (s7dj / 定价-01
        :ARG0 (s7q3 / product
            :name (s7qn3 / name
                :op1 "Quest"
                :op2 "3"))
        :ARG1 (s7mq3 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :mod (s7z / 则)
        :aspect performance)
    :op5 (s7sg / 收购-01
        :ARG0 s7meta
        :ARG1 (s7oc / company
            :name (s7ocn / name
                :op1 "Oculus"))
        :temporal (s7dt / date-entity
            :year 2014)
        :aspect performance))
# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 下跌-02
        :ARG0 (s8sp / 股价
            :possessor (s8p / company
                :name (s8pn / name
                    :op1 "苹果")))
        :start (s8h / 高位
            :mod (s8mq / monetary-quantity
                :quant 184
                :unit (s8u / 美元)))
        :temporal (s8b / 后
            :op1 (s8tt / 推出-01
                :ARG1 (s8v / product
                    :name (s8vn / name
                        :op1 "Apple"
                        :op2 "Vision"
                        :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8sc / 收市-00
        :ARG1 (s8mq2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8dd / date-entity
            :weekday 1)
        :aspect performance)
    :op3 (s8d / 跌-01
        :ARG0 s8sp
        :ARG1 (s8pc / percentage-entity
            :value 0.8)
        :ARG2 (s8y / 日
            :mod (s8yq / 前))
        :aspect performance))
# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9i / 投入-01
        :ARG0 (s9g / 巨擎
            :mod (s9t / 科技)
            :ARG2-of (s9inc / include-91
                :ARG1 (s9and / and
                    :op1 (s9mi / company
                        :name (s9mn / name
                            :op1 "微软"))
                    :op2 (s9go / company
                        :name (s9gn / name
                            :op1 "Google"))
                    :op3 (s9etc / 等))))
        :ARG1 (s9jz / 竞逐-01
            :ARG1 (s9pt / 平台
                :mod (s9d / 对话
                    :mod (s9ai / 智能
                        :mod (s9gg / 人工))))
            :aspect performance)
        :manner (s9lx / 陆续)
        :aspect performance)
    :op2 (s9f / 发布-01
        :ARG0 (s9ap / company
            :name (s9apn / name
                :op1 "苹果"))
        :ARG1 (s9pd / 产品
            :mod (s9xin / 新)
            :mod (s9xg / 相关))
        :place (s9dc / 大会
            :mod (s9kf / 开发商))
        :mod (s9j / 就)
        :polarity -
        :aspect performance))
# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10s / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10ap / company
                :name (s10apn / name
                    :op1 "苹果"))
            :mod (s10h / 还)
            :ord (s10o / ordinal-entity
                :value 1)
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10cun / 吋)
                :mod (s10nb / 电脑
                    :mod (s10bk / 笔记本)
                    :mod (s10lb / 轻薄)
                    :mod (s10gr / 个人))
                :mod (s10mb / product
                    :name (s10mbn / name
                        :op1 "MacBook"
                        :op2 "Air")))
            :aspect performance)
        :ARG2 (s10gx / 更新
            :mod (s10yr / 年度)
            :topic (s10sy / 系统
                :mod (s10pf / 平台)
                :mod (s10os / 操作)))
        :aspect state)
    :op2 (s10rs / resemble-91
        :ARG1 (s10nv / 版本
            :mod (s10xb / 新)
            :mod (s10nvp / product
                :name (s10nvn / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :ARG2 (s10mp / 产品
            :mod (s10mac / product
                :name (s10macn / name
                    :op1 "Mac"))
            :mod (s10ot / 其他)
            :ARG1-of (s10fb / 发布-01
                :temporal (s10mon / date-entity
                    :weekday 1)
                :aspect performance))
        :aspect state)
    :op3 (s10ins / instead-of-91
        :ARG1 (s10yf2 / 研发-01
            :ARG0 s10ap
            :ARG1 (s10cpu / 处理器
                :mod (s10quan / 全部))
            :manner (s10zz / 自主)
            :aspect performance)
        :ARG2 (s10tg / 提供-01
            :ARG0 (s10in / company
                :name (s10inn / name
                    :op1 "英特尔"))
            :ARG1 s10cpu
            :aspect performance))
    :op4 (s10xc / 下挫-01
        :ARG0 (s10stk / 股价
            :possessor s10in)
        :ARG1 (s10pc2 / percentage-entity
            :value 4.6)
        :temporal (s10dd / 日
            :mod (s10dang / 当))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :after s2t)
               (s2t :after s3c)
               (s3c :after s4r)
               (s4r :after s5b)
               (s5b :after s6z)
               (s6z :after s7zh)
               (s7zh :after s8x)
               (s8x :after s9i)
               (s9i :after s10t)
               (document-creation-time :overlap s3c)
               (document-creation-time :overlap s4r))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1pr)
            (author :full-affirmative s1i)
            (author :full-affirmative s2t)
            (author :full-affirmative s3c)
            (author :full-affirmative s3cf)
            (author :full-affirmative s3ex)
            (author :full-affirmative s3kk)
            (author :neutral-affirmative s3zs)
            (author :full-affirmative s4r)
            (author :full-affirmative s4ke)
            (author :neutral-affirmative s4kz)
            (author :neutral-affirmative s4lx)
            (author :neutral-affirmative s4cz2)
            (author :full-affirmative s5pz)
            (author :full-affirmative s5b)
            (author :full-affirmative s5ky)
            (author :neutral-affirmative s5js)
            (author :full-affirmative s5op)
            (author :full-affirmative s5yf)
            (s5ap :full-affirmative s5js)
            (author :full-affirmative s6z)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6ig)
            (s6p :full-affirmative s6sh)
            (author :full-affirmative s7zh)
            (author :full-affirmative s7sx)
            (author :full-affirmative s7tu)
            (author :full-affirmative s7jj)
            (author :full-affirmative s7dj)
            (author :full-affirmative s7sg)
            (author :full-affirmative s8x)
            (author :full-affirmative s8tt)
            (author :full-affirmative s8sc)
            (author :full-affirmative s8d)
            (author :full-affirmative s9i)
            (author :full-affirmative s9jz)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10rs)
            (author :full-affirmative s10yf2)
            (author :full-affirmative s10tg)
            (author :full-affirmative s10xc)
            (author :full-affirmative s10fb))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s5ap)
            (s5ap :same-entity s6p)
            (s6p :same-entity s8p)
            (s8p :same-entity s9ap)
            (s9ap :same-entity s10ap)
            (s1d :same-entity s3d)
            (s3d :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6d)
            (s1v :same-entity s2v)
            (s2v :same-entity s8v)
            (s1m :same-entity s6mq)
            (s1t :same-event s8tt)))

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
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; name :op1 "Apple"; name :op2 "Vision"; name :op3 "Pro"; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :mod 现实; 现实 :mod 增强; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 装置 :possessor company; identity-91 :aspect state; name :op1 "“"; name :op2 "Apple"; name :op3 "Vision"; name :op4 "Pro"; name :op5 "”" ... (5 more)
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :mod 西岸; 西岸 :place country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 眼睛 :unit 个; 个; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :mod 并; 并; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; and :op3 exist-91; exist-91; exist-91 :aspect state; exist-91 :ARG1 正面; 显示器 :part 正面; exist-91 :ARG2 荧幕; and :op4 可-02; 可-02 ... (5 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01; 相同-01 :ARG1 传闻; 相同-01 :aspect state; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; 控制-01 :aspect state; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; name :op2 "电脑" ... (7 more)
  you have, the gold does not: and :op1 resemble-91; resemble-91; resemble-91 :aspect state; resemble-91 :ARG1 头盔; resemble-91 :ARG2 传闻; and :op2 可-02; 可-02; 可-02 :aspect state; 可-02 :ARG1 控制-01; 控制-01 :aspect performance; 控制-01 :medium and; and :op3 连线-01; 连线-01 :aspect performance; 连线-01 :ARG0 头盔 ... (7 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; 表示-01 :ARG0 公司; 公司; 表示-01 :ARG1 减少-01; 减少-01 :ARG0 product; product; product :name name ... (15 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :mod M2; M2; 处理器 :possessor company; 表示-01 :aspect performance; 表示-01 :ARG0 company; 表示-01 :ARG1 可-02; 可-02; 可-02 :aspect state; 可-02 :ARG1 减少-01; 减少-01 :aspect process; 减少-01 :quote 表示-01 ... (10 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: and; and :op1 指-02; 指-02 :aspect performance; 上市-01 :aspect process; 初 :mod 明年; and :op2 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; name :op1 "AR"; 主导-01 :aspect performance; 售卖-01 :ARG0 company; 头盔 :mod name; 头盔 :mod 高端; 售卖-01 :place country ... (34 more)
  you have, the gold does not: 主导-01 :aspect state; 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 头盔 :possessor company; 级 :mod 高端; identity-91 :ARG1 头盔; identity-91 :aspect state; 售卖-01 :other-role monetary-quantity; monetary-quantity ... (29 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01; 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 高位 :temporal 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58 ... (8 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :aspect performance; 下跌-02 :ARG0 股价; 股价 :possessor company; 下跌-02 :source 高位; 高位 :mod 当日; identity-91 :ARG1 高位; identity-91; identity-91 :aspect state; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184 ... (19 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 平台 :mod 智能; 投入-01 :mod 陆续; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就
  you have, the gold does not: and :op1 投入-01; 投入-01 :manner 陆续; and; 竞逐-01 :aspect activity; 对话 :mod 智能; and :op2 发布-01; 发布-01 :mod 就
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 轻薄型; 轻薄型; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统; 系统 :mod 操作; 操作 ... (25 more)
  you have, the gold does not: and :op1 subtract-91; subtract-91; subtract-91 :aspect state; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 电脑 :mod 轻薄; 轻薄; identity-91 :ARG1 电脑; identity-91; identity-91 :aspect state; identity-91 :ARG2 product; 推出-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (37 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)) ... (26 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 定价-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap exist-91(s3)); (搭载-01(s3) :overlap 可-02(s3)); (可-02(s3) :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :full-affirmative 可-02(s3)); (可-02(s3) :neutral-affirmative 展示-01(s3)); (装置(s1) :same-entity 显示器(s3)); (document-creation-time :overlap resemble-91(s4)); (resemble-91(s4) :overlap 控制-01(s4)); (resemble-91(s4) :overlap 连线-01(s4)); (resemble-91(s4) :overlap 操作-01(s4)); (resemble-91(s4) :overlap 可-02(s4)); (author :full-affirmative resemble-91(s4)); (author :full-affirmative 可-02(s4)); (可-02(s4) :neutral-affirmative 控制-01(s4)); (显示器(s3) :same-entity 头盔(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :overlap 配有-01(s5)) ... (55 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 增强 :mod 现实; 装置 :mod 首款; 首款; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :mod 现实; 装置 :possessor company; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; identity-91 :aspect state; and :op2 定价-01; 定价-01; 定价-01 :ARG0 装置; 定价-01 :ARG1 monetary-quantity; 定价-01 :aspect performance
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: date-entity :weekday 星期一; 星期一; 活动 :timezone 西岸; 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :weekday 1; 活动 :place country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 搭载-01 :aspect state; 荧幕 :affectee 眼睛; 配置-01 :aspect state; 配置-01 :mod 各; 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 荧幕 :quant 1 ... (3 more)
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 搭载-01 :aspect performance; 配置-01 :ARG0 显示器; 荧幕 :quant 2; 配置-01 :ARG2 眼睛; 配置-01 :mod 并; 并; 配置-01 :aspect performance; and :op3 exist-91; exist-91; exist-91 :ARG1 正面; 显示器 :part 正面; exist-91 :ARG2 荧幕 ... (8 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01; 相同-01 :ARG1 传闻; 传闻 :mod 早前; 相同-01 :aspect state; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; 控制-01 :aspect state; 连线-01 :ARG1 product; name :op2 "电脑"; product :possessor company; 连线-01 :aspect state ... (4 more)
  you have, the gold does not: and :op1 resemble-91; resemble-91; resemble-91 :ARG1 头盔; resemble-91 :ARG2 传闻; 传闻 :temporal 早前; resemble-91 :aspect state; and :op2 可-02; 可-02; 可-02 :ARG1 控制-01; 控制-01 :medium and; 控制-01 :aspect process; 可-02 :aspect state; 连线-01 :ARG0 头盔; 连线-01 :aspect process ... (6 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: and :op1 配有-01; 配有-01; 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; name :op2 "处理器"; company :possessor product; 配有-01 :aspect state; 表示-01 :ARG0 公司; 公司; 表示-01 :ARG1 减少-01; 减少-01 :ARG0 product; name :op2 "处理器"; 研发 :ARG1 product; 研发 ... (11 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 头盔; have-91 :ARG2 处理器; 处理器; 处理器 :mod product; 处理器 :possessor company; have-91 :aspect state; 表示-01 :ARG0 company; 表示-01 :ARG1 可-02; 可-02; 可-02 :ARG1 减少-01; 减少-01 :ARG0 处理器; 处理器 ... (11 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 初 :mod 明年; 上市-01 :quote 指-02; 上市-01 :aspect process; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; 头盔 :mod and; and; and :op1 现实; 现实; 现实 :mod 虚拟; 虚拟; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; name :op1 "VR"; and :op2 现实 ... (53 more)
  you have, the gold does not: 主导-01 :aspect state; 售卖-01 :ARG1 product; product :mod 高端; product :possessor company; 售卖-01 :other-role monetary-quantity; monetary-quantity; monetary-quantity :quant 1500; monetary-quantity :unit 美元; 美元; 售卖-01 :temporal 推出-01; 推出-01 :ARG1 product; 推出-01 :place country; 推出-01 :aspect performance; 降价-01 :ARG1 product ... (20 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01; 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 高位 :temporal 当日; 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity ... (11 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :ARG0 股价; 股价 :possessor company; 下跌-02 :start 高位; 高位 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 下跌-02 :temporal 后; 推出-01 :aspect performance; 下跌-02 :aspect performance; and :op2 收市-00 ... (14 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; 平台 :mod 智能; 投入-01 :mod 陆续; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就
  you have, the gold does not: and :op1 投入-01; include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and; and :op3 等; 等; 对话 :mod 智能; 竞逐-01 :aspect performance; 投入-01 :manner 陆续; and :op2 发布-01; 发布-01 :mod 就
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01; 更新-01 :ARG1 系统 ... (31 more)
  you have, the gold does not: and :op1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :mod 还; 还; 推出-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 推出-01 :ARG1 版本; 版本 :mod 电脑; 电脑 :mod 轻薄; 轻薄; 电脑 :mod 个人; 版本 :mod product ... (35 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap 配置-01(s3)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (document-creation-time :before 指-02(s6)); (指-02(s6) :after 上市-01(s6)) ... (34 more)
  you have, the gold does not: (author :full-affirmative 定价-01(s1)); (author :full-affirmative identity-91(s1)); (推出-01(s1) :after 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (发布-01(s2) :after 搭载-01(s3)); (document-creation-time :overlap 搭载-01(s3)); (author :full-affirmative exist-91(s3)); (author :full-affirmative 可-02(s3)); (author :neutral-affirmative 展示-01(s3)); (装置(s1) :same-entity 显示器(s3)); (搭载-01(s3) :after resemble-91(s4)); (document-creation-time :overlap resemble-91(s4)); (author :full-affirmative resemble-91(s4)); (author :full-affirmative 可-02(s4)); (author :neutral-affirmative 控制-01(s4)); (显示器(s3) :same-entity 头盔(s4)); (resemble-91(s4) :after 表示-01(s5)); (author :full-affirmative have-91(s5)); (author :full-affirmative 可-02(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 操作-01(s5)); (author :full-affirmative 研发-01(s5)); (company(s5) :full-affirmative 减少-01(s5)); (company(s2) :same-entity company(s5)); (头盔(s4) :same-entity 头盔(s5)); (表示-01(s5) :after 指-02(s6)); (author :full-affirmative identity-91(s6)) ... (20 more)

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
(s1f / 发布-01
    :ARG0 (s1g / 政府
        :place (s1c / country
            :name (s1n / name
                :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1d2 / date-entity
            :year 2023)
        :mod (s1z / 中央)
        :ord (s1o / ordinal-entity
            :value 1)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1x / 乡村)
                :mod (s1x2 / 振兴))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :mod (s1qz / 其中)
            :ARG1 (s1i / 整治-01
                :ARG1 (s1p / 问题
                    :mod (s1nf / 农村)
                    :topic (s1cc / 彩礼
                        :mod (s1tj / 天价)))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity
        :year 2023
        :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2e / and
    :op1 (s2f / 发布-01
        :ARG0 (s2g / 政府
            :mod (s2dd / 地方)
            :quant (s2p / 部分))
        :ARG1 (s2w / 文件)
        :temporal (s2c / 此前)
        :mod (s2a / 也)
        :aspect performance)
    :op2 (s2b / 禁止-01
        :ARG0 s2g
        :ARG1 (s2k / 收取-01
            :ARG1 (s2cc / 彩礼
                :mod (s2tj / 天价))
            :aspect process)
        :aspect performance)
    :op3 (s2r / 要求-03
        :ARG0 s2g
        :ARG1 (s2m / 摒弃-01
            :ARG1 (s2xi / 习俗
                :mod (s2zh / 这种)
                :mod (s2lh / 落后 :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3j / 记者
        :mod (s3w / newspaper
            :name (s3n / name
                :op1 "维基"
                :op2 "新闻")))
    :ARG1 (s3y / person
        :refer-person 2nd)
    :ARG2 (s3l / 了解-01
        :ARG0 s3y
        :ARG1 (s3q / 情况
            :mod (s3sh / 实际)
            :topic (s3cl / 彩礼
                :place (s3c / country
                    :name (s3cn / name
                        :op1 "中国")))))
    :topic (s3t / 专题
        :mod (s3bq / 本期)
        :mod (s3xw / 新闻))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4c / 称-01
    :ARG1 (s4x / 习俗
        :mod (s4zh / 这种)
        :quant 1
        :unit (s4u / 种)
        :ARG2-of (s4ex / exist-91
            :ARG1 (s4m / 民间
                :place (s4co / country
                    :name (s4cn / name
                        :op1 "中国")))
            :aspect state)
        :topic (s4gy / 给予-01
            :ARG0 (s4xl / 新郎)
            :ARG1 (s4or / or
                :op1 (s4cf / 财产
                    :quant (s4bf / 一部分))
                :op2 (s4sj / 首饰))
            :ARG2 (s4xn / 新娘)
            :temporal (s4jh / 结婚-01
                :ARG0 (s4nn / person
                    :refer-number plural)
                :aspect process)
            :purpose (s4zw / 作为-01
                :ARG1 s4cf
                :ARG2 (s4pl / 聘礼))
            :aspect performance))
    :ARG2 (s4cl / 彩礼)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5cl / 彩礼)
    :ARG2 (s5p / 人
        :quant 2
        :mod (s5fq / 夫妻))
    :temporal (s5hh / 婚后)
    :mod (s5tt / 通常)
    :purpose (s5y / 用于-01
        :ARG1 s5cl
        :ARG2 (s5g / 购置-01
            :ARG1 (s5or / or
                :op1 (s5jj / 家具)
                :op2 (s5yp / 用品
                    :mod (s5sh / 生活)))
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6e / and
    :op1 (s6hm / have-mod-91
        :ARG1 (s6cl / 彩礼
            :mod (s6dq / 地区
                :mod (s6bt / 不同-01 :aspect state))
            :mod (s6tg / 通常))
        :ARG2 (s6yy / 一样
            :polarity -)
        :aspect state)
    :op2 (s6jd / 决定-01
        :ARG0 (s6nv / 女方)
        :ARG1 (s6je / 金额)
        :manner (s6sd / 视-01
            :ARG0 s6nv
            :ARG1 (s6tj / 条件
                :mod (s6nf / 男方)))
        :temporal (s6qj / 前
            :op1 (s6jh / 结婚-01
                :ARG0 s6nv))
        :mod (s6ye / 也)
        :aspect performance)
    :op3 (s6xs / 出现-01
        :ARG1 (s6xf / 习俗
            :mod (s6zh / 这种))
        :place (s6dd / 地区
            :quant (s6dbf / 大部分)
            :place (s6cn / country
                :name (s6cnn / name
                    :op1 "中国")))
        :mod (s6jj / 均)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7d / 导致-01
        :ARG0 (s7a / and
            :op1 (s7o / 出现-01
                :ARG1 (s7wz / 萎缩-02
                    :ARG0 (s7rk / 人口)
                    :aspect state)
                :aspect performance)
            :op2 (s7hm / have-mod-91
                :ARG1 (s7bl / 比例
                    :mod (s7nv / 男女))
                :ARG2 (s7jy / 均匀
                    :polarity -)
                :aspect state))
        :ARG1 (s7kn / 困难-01
            :ARG0 (s7jh / 结婚-01
                :place (s7c / country
                    :name (s7n / name
                        :op1 "中国"))
                :aspect process)
            :degree intensifier
            :aspect state)
        :temporal (s7lai / 来
            :op1 (s7jn / 近年))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8e / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8z / 这些))
        :ARG1 (s8f / 费用
            :mod (s8lc / 彩礼))
        :ARG2 (s8fy / 飙升-01
            :ARG0 s8f
            :aspect performance)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8pj / 彩礼
            :mod (s8px / 平均)
            :mod (s8dq / 地区
                :quant (s8bf / 部分)))
        :ARG1 (s8ji / monetary-quantity
            :quant 140000
            :unit (s8y / 元)
            :mod (s8jr / 惊人))
        :aspect performance)
    :op3 (s8ch / 出现-01
        :ARG1 (s8ql / 情况
            :topic (s8an / and
                :op1 (s8yq / 要求-02
                    :ARG0 (s8fam / 家属
                        :mod (s8nv / 女方))
                    :ARG1 (s8nm / 男方)
                    :ARG2 (s8gy / 给予-01
                        :ARG0 s8nm
                        :ARG1 (s8al / at-least
                            :op1 (s8mq / monetary-quantity
                                :quant 500000
                                :unit (s8yy / 元)
                                :mod (s8cl / 彩礼)))
                        :aspect process)
                    :aspect process)
                :op2 (s8jj / 拒绝-01
                    :ARG0 s8fam
                    :ARG1 (s8jh / 结婚-01
                        :ARG0 (s8pp / person
                            :refer-number plural)
                        :aspect process)
                    :aspect performance)))
        :mod (s8ss / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9e / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府
            :place (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9cl / 彩礼)
        :ARG2 (s9lp / 陋习)
        :aspect performance)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9z / 治理-01
            :ARG0 s9g
            :ARG1 s9cl
            :temporal (s9h / 后
                :op1 (s9j / 进入-01
                    :ARG1 (s9yd / date-entity
                        :year 2000)))
            :manner (s9ly / 逐步)
            :aspect process)
        :mod (s9bi / 便)
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9dy / date-entity
                :year 2023)
            :mod (s9zy / 中央)
            :ord (s9o / ordinal-entity
                :value 1)
            :ARG0-of (s9t / 提及-01
                :mod (s9qz / 其中)
                :ARG1 (s9zh / 整治-01
                    :ARG1 (s9wt / 问题
                        :mod (s9nf / 农村)
                        :topic (s9tj / 彩礼
                            :mod (s9tjj / 天价)))
                    :aspect process)
                :aspect performance))
        :temporal (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / 意见
    :ARG0 (s10g / government-organization
        :name (s10gn / name
            :op1 "中共"
            :op2 "中央"
            :op3 "国务院"))
    :topic (s10e / and
        :op1 (s10k / 开展-01
            :ARG0 (s10pl / and
                :op1 (s10dy / 党员)
                :op2 (s10gb / 干部))
            :ARG1 (s10zl / 治理-01
                :mod (s10zh / 专项)
                :ARG1 (s10wt / 问题
                    :mod (s10tp / 突出)
                    :topic (s10gj / and
                        :op1 (s10gc / 彩礼
                            :mod (s10gj2 / 高价))
                        :op2 (s10dd / 大操大办))))
            :aspect performance)
        :op2 (s10j / 推进-01
            :ARG1 (s10gg / 改革
                :mod (s10xs / 农村)
                :mod (s10sm / 习俗
                    :mod (s10sa / 丧葬)))
            :aspect process)))

# ::snt 11
# sentence level graph:
(s11e / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11dd / 地方))
        :ARG1 (s11w / 文件)
        :temporal (s11c / 此前)
        :mod (s11a / 也)
        :aspect performance)
    :op2 (s11hj / 举行-01
        :ARG0 s11g
        :ARG1 (s11hd / 活动
            :mod (s11xg / 相关))
        :aspect performance)
    :op3 (s11j / 禁止-01
        :ARG0 s11g
        :ARG1 (s11sq / 收取-01
            :ARG0 (s11nv / 女方)
            :ARG1 (s11cl / 彩礼
                :mod (s11tj / 天价))
            :aspect process)
        :aspect performance)
    :op4 (s11bz / 举办-01
        :ARG0 s11g
        :ARG1 (s11hh / 婚礼
            :mod (s11jt / 集体)
            :place (s11ty / 体育馆))
        :mod (s11bg / 并)
        :aspect performance)
    :op5 (s11yq / 要求-02
        :ARG0 s11g
        :ARG1 s11nv
        :ARG2 (s11qh / 签署-01
            :ARG0 s11nv
            :ARG1 (s11cn / 承诺书
                :mod (s11gk / 公开))
            :aspect performance)
        :purpose (s11zk / 抵制-01
            :ARG1 (s11zc / 彩礼
                :mod (s11tj2 / 天价))
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12e / and
        :op1 (s12d / 得到-01
            :ARG0 (s12jc / 举措
                :mod (s12z / 这))
            :ARG1 (s12kd / 肯定)
            :mod (s12bg / 并)
            :polarity -
            :aspect performance)
        :op2 (s12h / 回复-01
            :ARG0 (s12mn / 网民
                :quant (s12bf / 大部分))
            :place (s12lw / 下方
                :op1 (s12ly / 留言
                    :mod (s12xg / 相关)))
            :aspect performance)
        :op3 (s12r / 认为-01
            :ARG0 s12mn
            :ARG1 (s12c / identity-91
                :ARG1 s12jc
                :ARG2 (s12bm / 本末倒置)
                :quote s12r
                :aspect state)
            :aspect state)
        :op4 (s12gl / 管理-01
            :ARG1 (s12sx / 思想
                :mod (s12nm / 重男轻女)
                :ARG1-of (s12cz / 存在-01
                    :place (s12mz / 民众)
                    :aspect state))
            :mod (s12xn / 先)
            :aspect process)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :before s2f)
               (document-creation-time :overlap s3d))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1i)
            (author :full-affirmative s2f)
            (author :full-affirmative s2b)
            (author :full-affirmative s2k)
            (author :full-affirmative s2r)
            (author :full-affirmative s2m)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4c)
            (author :full-affirmative s4ex)
            (author :full-affirmative s4gy)
            (author :full-affirmative s4zw)
            (author :full-affirmative s4jh)
            (author :full-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-affirmative s6hm)
            (author :full-affirmative s6jd)
            (author :full-affirmative s6sd)
            (author :full-affirmative s6jh)
            (author :full-affirmative s6xs)
            (author :full-affirmative s6bt)
            (author :full-affirmative s7d)
            (author :full-affirmative s7o)
            (author :full-affirmative s7wz)
            (author :full-affirmative s7hm)
            (author :full-affirmative s7kn)
            (author :full-affirmative s7jh)
            (author :full-affirmative s8c)
            (author :full-affirmative s8fy)
            (author :full-affirmative s8d)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8jj)
            (author :full-affirmative s8jh)
            (author :full-affirmative s9v)
            (author :full-affirmative s9k)
            (author :full-affirmative s9z)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9zh)
            (author :full-affirmative s10k)
            (author :full-affirmative s10zl)
            (author :full-affirmative s10j)
            (author :full-affirmative s11f)
            (author :full-affirmative s11hj)
            (author :full-affirmative s11j)
            (author :full-affirmative s11sq)
            (author :full-affirmative s11bz)
            (author :full-affirmative s11yq)
            (author :full-affirmative s11qh)
            (author :full-affirmative s11zk)
            (author :full-negative s12d)
            (author :full-affirmative s12h)
            (author :full-affirmative s12r)
            (author :full-affirmative s12gl)
            (author :full-affirmative s12cz)
            (s12r :full-affirmative s12c))
    :coref ((s1f :same-event s9f)
            (s2f :same-event s11f)
            (s2b :same-event s11j)
            (s1i :same-event s9zh)
            (s1t :same-event s9t)
            (s1w :same-entity s9w)
            (s1g :same-entity s9g)
            (s1p :same-entity s9wt)
            (s1cc :same-entity s2cc)
            (s2cc :same-entity s4cl)
            (s4cl :same-entity s5cl)
            (s5cl :same-entity s6cl)
            (s6cl :same-entity s8lc)
            (s8lc :same-entity s9cl)
            (s9cl :same-entity s11cl)
            (s4x :same-entity s6xf)
            (s6nv :same-entity s11nv))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1f / 发布-01
        :aspect performance
        :temporal (s1d / date-entity :year 2023 :month 2)
        :ARG0 (s1g / 政府
            :place (s1c / country :name (s1n / name :op1 "中国")))
        :ARG1 (s1w / 文件
            :mod (s1z / 中央)
            :ord (s1o / ordinal-entity :value 1)))
    :op2 (s1q / 强调-01
        :aspect performance
        :ARG0 s1w
        :ARG1 (s1r / 任务 :mod (s1x / 乡村) :mod (s1v / 振兴)))
    :op3 (s1t / 提及-01
        :aspect performance
        :mod (s1m / 其中)
        :ARG0 s1w
        :ARG1 (s1i / 整治-01
            :aspect process
            :place (s1nc / 农村)
            :ARG1 (s1p / 问题
                :topic (s1l / 彩礼 :mod (s1e / 天价))))))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2f / 发布-01
        :aspect performance
        :temporal (s2b / 此前)
        :mod (s2al / 也)
        :ARG0 (s2g / 政府
            :mod (s2dd / 地方)
            :quant (s2q / 部分))
        :ARG1 (s2w / 文件))
    :op2 (s2j / 禁止-01
        :aspect process
        :ARG0 s2g
        :ARG1 (s2sh / 收取-01
            :aspect process
            :ARG1 (s2c / 彩礼 :mod (s2t / 天价))))
    :op3 (s2y / 要求-03
        :aspect process
        :ARG0 s2g
        :ARG1 (s2bp / 摒弃-01
            :aspect process
            :ARG1 (s2x / 习俗
                :mod (s2zh / 这种)
                :mod (s2lh / 落后)))))

# ::snt 3
# sentence level graph:
(s3a / 带-03
    :aspect performance
    :topic (s3h / 专题 :mod (s3bb / 本期) :mod (s3xw / 新闻))
    :ARG0 (s3j / 记者
        :mod (s3nw / newspaper :name (s3nn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3y / person :refer-person 2nd)
    :ARG2 (s3l / 了解-01
        :aspect process
        :ARG0 s3y
        :ARG1 (s3k / 情况
            :mod (s3sj / 实际)
            :topic (s3c / 彩礼
                :place (s3co / country :name (s3cn / name :op1 "中国"))))))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :aspect state
        :ARG1 (s4m / 民间
            :place (s4co / country :name (s4cn / name :op1 "中国")))
        :ARG2 (s4xi / 习俗
            :quant 1
            :unit (s4z / 种)))
    :op2 (s4g / 给予-01
        :aspect process
        :ARG0 (s4xl / 新郎)
        :ARG1 (s4o / or
            :op1 (s4f / 财产 :quant (s4q / 一部分))
            :op2 (s4sh / 首饰))
        :ARG2 (s4xn / 新娘)
        :temporal (s4j / 结婚-01
            :aspect habitual
            :ARG0 (s4p / person :refer-number plural))
        :purpose (s4zw / 作为-01
            :aspect process
            :ARG1 s4f
            :ARG2 (s4pl / 聘礼
                :mod (s4jh / 结婚-01 :aspect process))))
    :op3 (s4c / 称为-01
        :aspect state
        :ARG1 s4xi
        :ARG2 (s4cl / 彩礼)))

# ::snt 5
# sentence level graph:
(s5a / 交还-01
    :aspect performance
    :mod (s5u / 通常)
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5w / 人 :mod (s5hs / 夫妻) :quant 2)
    :temporal (s5b / 婚后)
    :purpose (s5g / 购置-01
        :aspect process
        :ARG1 (s5o / or
            :op1 (s5j / 家具)
            :op2 (s5y / 用品 :mod (s5sh / 生活)))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6h / have-mod-91
        :aspect state
        :polarity -
        :mod (s6t / 通常)
        :ARG1 (s6c / 彩礼
            :mod (s6dq / 地区
                :mod (s6bt / 不同-01 :aspect state)))
        :ARG2 (s6yy / 一样))
    :op2 (s6sh / 视-01
        :aspect habitual
        :ARG0 (s6nv / 女方)
        :ARG1 (s6tj / 条件 :possessor (s6nan / 男方))
        :purpose (s6jd / 决定-01
            :aspect habitual
            :ARG0 s6nv
            :ARG1 (s6je / 金额))
        :temporal (s6qn / 前
            :op1 (s6jh / 结婚-01 :aspect performance :ARG0 s6nv))
        :mod (s6ye / 也))
    :op3 (s6ch / 出现-01
        :aspect performance
        :mod (s6jun / 均)
        :ARG0 (s6di / 地区
            :quant (s6dp / 大部分)
            :place (s6co2 / country :name (s6cn2 / name :op1 "中国")))
        :ARG1 (s6xi / 习俗 :mod (s6zh / 这种))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c / 导致-01
        :aspect performance
        :ARG0 (s7a / and
            :op1 (s7x / 出现-01
                :aspect performance
                :ARG0 (s7ch / country :name (s7cn / name :op1 "中国"))
                :ARG1 (s7xx / 现象
                    :mod (s7w / 萎缩-01
                        :aspect performance
                        :ARG0 (s7rk / 人口))))
            :op2 (s7hm / have-mod-91
                :aspect state
                :polarity -
                :ARG1 (s7bl / 比例 :mod (s7nv2 / 男女))
                :ARG2 (s7jy / 均匀)))
        :ARG1 (s7j / have-mod-91
            :aspect state
            :ARG1 (s7k / 结婚-01
                :aspect habitual
                :place (s7cc / country :name (s7cn2 / name :op1 "中国")))
            :ARG2 (s7kn / 困难 :degree intensifier))
        :temporal (s7n / 来 :op1 (s7jn / 近年))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 促使-01
        :aspect performance
        :ARG0 (s8q / 情况 :mod (s8zx / 这些))
        :ARG1 (s8fy / 费用 :mod (s8ph / 彩礼))
        :ARG2 (s8fx / 飙升-01
            :aspect performance
            :ARG0 s8fy))
    :op2 (s8d / 达到-01
        :aspect performance
        :ARG0 (s8pc / 彩礼
            :mod (s8pj / 平均)
            :place (s8dq / 地区 :quant (s8bf / 部分)))
        :ARG1 (s8m / monetary-quantity :quant 140000 :unit (s8yu / 元) :mod (s8jr / 惊人)))
    :op3 (s8c / 出现-01
        :aspect performance
        :mod (s8tl / 甚至)
        :ARG1 (s8ya / and
            :op1 (s8yq / 要求-02
                :aspect performance
                :ARG0 (s8jz / 家属 :mod (s8fn / 女方))
                :ARG1 (s8nan / 男方)
                :ARG2 (s8gv / 给予-01
                    :aspect process
                    :ARG0 s8nan
                    :ARG1 (s8qj / 钱
                        :mod (s8qc / 彩礼)
                        :quant (s8at / at-least
                            :op1 (s8mq / monetary-quantity :quant 500000 :unit (s8u / 元))))))
            :op2 (s8rf / 拒绝-01
                :aspect process
                :mod (s8ot / 否则)
                :ARG1 (s8jh / 结婚-01
                    :aspect process
                    :ARG0 (s8bo / person :refer-number plural :mod (s8mn / 男女)))))))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :aspect state
        :ARG0 (s9g / 政府
            :place (s9c / country :name (s9n / name :op1 "中国")))
        :ARG1 (s9l / 彩礼)
        :ARG2 (s9cl / 陋习))
    :op2 (s9b / 开始-01
        :aspect performance
        :mod (s9bi / 便)
        :ARG0 s9g
        :ARG1 (s9z / 治理-01
            :aspect process
            :ARG0 s9g
            :ARG1 s9l
            :mod (s9zb / 逐步))
        :temporal (s9h / 后
            :op1 (s9jn / 进入-01
                :aspect performance
                :ARG1 (s9y / date-entity :year 2000))))
    :op3 (s9f / 发布-01
        :aspect performance
        :temporal (s9d / date-entity :year 2023 :month 2)
        :ARG0 (s9g2 / 政府
            :place (s9c2 / country :name (s9n2 / name :op1 "中国")))
        :ARG1 (s9w / 文件
            :mod (s9z2 / 中央)
            :ord (s9o / ordinal-entity :value 1)
            :temporal (s9y2 / date-entity :year 2023)))
    :op4 (s9t / 提及-01
        :aspect performance
        :mod (s9m / 其中)
        :ARG0 s9w
        :ARG1 (s9i / 整治-01
            :aspect process
            :place (s9nc / 农村)
            :ARG1 (s9p / 问题
                :topic s9l))))

# ::snt 10
# sentence level graph:
(s10o / 意见
    :ARG0 (s10g / government-organization
        :name (s10n / name :op1 "中共" :op2 "中央" :op3 "国务院"))
    :topic (s10a / and
        :op1 (s10z / 做好-01
            :aspect process
            :ARG1 (s10w / 工作
                :mod (s10k / 重点)
                :temporal (s10y / date-entity :year 2023)
                :topic (s10t / 推进-01
                    :aspect process
                    :ARG1 (s10v / 振兴 :mod (s10x / 乡村)))))
        :op2 (s10h / 健全-01
            :aspect process
            :ARG1 (s10tx / 体系 :mod (s10zl / 乡村) :mod (s10zb / 治理)))
        :op3 (s10j / 建设-01
            :aspect process
            :ARG1 (s10wy / 文明 :mod (s10ny / 精神) :mod (s10nn / 农村)))
        :op4 (s10kp / 治理-01
            :aspect process
            :ARG1 (s10qx / 彩礼 :mod (s10gj / 高价)))
        :op5 (s10gx / 改革-01
            :aspect process
            :ARG1 (s10sy / 习俗 :mod (s10dz / 丧葬)))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :aspect performance
        :temporal (s11b / 此前)
        :mod (s11al / 也)
        :ARG0 (s11g / 政府 :mod (s11d / 地方))
        :ARG1 (s11w / 文件))
    :op2 (s11j / 举行-01
        :aspect performance
        :ARG0 s11g
        :ARG1 (s11hd / 活动 :mod (s11xg / 相关)))
    :op3 (s11k / 禁止-01
        :aspect process
        :ARG0 s11g
        :ARG1 (s11sh / 收取-01
            :aspect process
            :ARG0 (s11n / 女方)
            :ARG1 (s11c / 彩礼 :mod (s11t / 天价))))
    :op4 (s11x / 举办-01
        :aspect performance
        :mod (s11bb / 并)
        :ARG0 s11g
        :ARG1 (s11wd / 婚礼 :mod (s11jt / 集体))
        :place (s11tg / 体育馆))
    :op5 (s11y / 要求-01
        :aspect performance
        :ARG0 s11g
        :ARG1 s11n
        :ARG2 (s11q / 签署-01
            :aspect process
            :ARG0 s11n
            :ARG1 (s11cm / 承诺书 :mod (s11gk / 公开))
            :purpose (s11zz / 抵制-01
                :aspect process
                :ARG0 s11n
                :ARG1 (s11c2 / 彩礼 :mod (s11t2 / 天价))))))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / but-91
        :ARG1 (s12d / 得到-01
            :aspect performance
            :polarity -
            :mod (s12bi / 并)
            :ARG0 (s12j / 举措 :mod (s12z / 这))
            :ARG1 (s12k / 肯定)))
    :op2 (s12h / 回复-03
        :aspect performance
        :ARG0 (s12wm / 网民 :quant (s12db / 大部分))
        :place (s12xl / 下方 :op1 (s12ll / 留言 :mod (s12xg2 / 相关))))
    :op3 (s12r / 认为-01
        :aspect state
        :ARG0 s12wm
        :ARG1 (s12id / identity-91
            :aspect state
            :ARG1 s12j
            :ARG2 (s12bm / 本末倒置-00 :aspect state)))
    :op4 (s12m / 管理-01
        :aspect process
        :mod (s12x / 先)
        :ARG1 (s12sx / 思想
            :mod (s12cn / 重男轻女)
            :ARG1-of (s12cz / 存在-01
                :aspect state
                :ARG0 (s12mz / 民众)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s9d)
               (s9d :overlap s9f)
               (s1f :before s2f)
               (s1f :before s11f)
               (document-creation-time :overlap s3a)
               (document-creation-time :overlap s4e))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1i)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2sh)
            (author :full-affirmative s2y)
            (author :full-affirmative s2bp)
            (author :full-affirmative s3a)
            (author :full-affirmative s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4zw)
            (author :full-affirmative s4jh)
            (author :full-affirmative s4c)
            (author :full-affirmative s5a)
            (author :full-affirmative s5g)
            (author :full-negative s6h)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6jd)
            (author :full-affirmative s6jh)
            (author :full-affirmative s6ch)
            (author :full-affirmative s7c)
            (author :full-affirmative s7x)
            (author :full-affirmative s7w)
            (author :full-negative s7hm)
            (author :full-affirmative s7j)
            (author :full-affirmative s7k)
            (author :full-affirmative s8b)
            (author :full-affirmative s8fx)
            (author :full-affirmative s8d)
            (author :full-affirmative s8c)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8gv)
            (author :full-affirmative s8rf)
            (author :full-affirmative s8jh)
            (author :full-affirmative s9v)
            (author :full-affirmative s9b)
            (author :full-affirmative s9jn)
            (author :full-affirmative s9z)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9i)
            (author :full-affirmative s10z)
            (author :full-affirmative s10t)
            (author :full-affirmative s10h)
            (author :full-affirmative s10j)
            (author :full-affirmative s10kp)
            (author :full-affirmative s10gx)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k)
            (author :full-affirmative s11sh)
            (author :full-affirmative s11x)
            (author :full-affirmative s11y)
            (author :full-affirmative s11q)
            (author :full-affirmative s11zz)
            (author :full-negative s12d)
            (author :full-affirmative s12h)
            (author :full-affirmative s12r)
            (author :full-affirmative s12id)
            (author :full-affirmative s12m)
            (author :full-affirmative s12cz)
            (author :full-affirmative s12bm)
            (s12wm :full-affirmative s12id))
    :coref ((s1g :same-entity s9g)
            (s9g :same-entity s9g2)
            (s1w :same-entity s9w)
            (s9w :same-entity s10o)
            (s1f :same-event s9f)
            (s1i :same-event s9i)
            (s1t :same-event s9t)
            (s1l :same-entity s2c)
            (s2c :same-entity s3c)
            (s3c :same-entity s4cl)
            (s4cl :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8pc)
            (s8pc :same-entity s9l)
            (s9l :same-entity s10qx)
            (s10qx :same-entity s11c)
            (s2x :same-entity s4xi)
            (s4xi :same-entity s6xi)
            (s6nv :same-entity s11n)))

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
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 整治-01 :aspect performance ... (8 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :place country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 强调-01 :ARG0 文件; 任务 :mod 乡村; 任务 :mod 振兴; 振兴; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :mod 其中; 其中 ... (5 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01 ... (5 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :ARG0 政府; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op3 要求-03; 要求-03; 要求-03 :ARG0 政府; 要求-03 :ARG1 摒弃-01 ... (3 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 了解-01 :aspect process; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd" ... (5 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :place country; 带-03 :topic 专题; 专题 :mod 本期; 带-03 :aspect process
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG1 习俗; 称为-01; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name ... (15 more)
  you have, the gold does not: 称-01; 称-01 :ARG1 习俗; 习俗 :mod 这种; 这种; exist-91 :ARG2 习俗; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :aspect state; 习俗 :topic 给予-01; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰 ... (13 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品; 购置-01 :aspect habitual; 交还-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 人; 人; 人 :quant 2; 人 :mod 夫妻; 交还-01 :mod 通常; 通常; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品; 购置-01 :aspect process; 用于-01 :aspect process ... (1 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01; 一样-01 :ARG1 彩礼; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 男方 :possessor 条件; 视-01 :aspect habitual ... (4 more)
  you have, the gold does not: and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 彩礼; 彩礼 :mod 地区; 地区 :mod 不同-01; 不同-01; 不同-01 :aspect state; 彩礼 :mod 通常; have-mod-91 :ARG2 一样; 一样; 一样 :polarity -; have-mod-91 :aspect state; and :op2 决定-01 ... (10 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 出现-01 :ARG1 现象; 现象; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; and :op2 均匀-01; 均匀-01; 均匀-01 :ARG1 比例; 均匀-01 :aspect state; 导致-01 :effect 困难-01 ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 导致-01; 导致-01 :ARG0 and; 出现-01 :ARG1 萎缩-02; 萎缩-02; 萎缩-02 :ARG0 人口; 萎缩-02 :aspect state; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 比例; have-mod-91 :ARG2 均匀; 均匀; 均匀 :polarity -; have-mod-91 :aspect state ... (8 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01 ... (14 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 彩礼 :mod 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :ARG1 情况; 情况 :topic and; and; and :op1 要求-02 ... (21 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01 ... (18 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :place country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect performance; and :op2 开始-01; 开始-01; 开始-01 :ARG0 政府; 开始-01 :ARG1 治理-01; 治理-01; 治理-01 :ARG0 政府 ... (29 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and :op1 健全-01; 健全-01; 健全-01 :ARG1 体系; 体系; 体系 :mod 领导-01; 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 乡村; 治理 :aspect process ... (69 more)
  you have, the gold does not: 意见 :ARG0 government-organization; 意见 :topic and; and :op1 开展-01; 开展-01 :ARG0 and; 问题 :topic and; 开展-01 :aspect performance; and :op2 推进-01; 推进-01 :ARG1 改革; 改革; 改革 :mod 农村; 改革 :mod 习俗
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; 举办-01 :place 体育馆; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01 ... (7 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府; 婚礼 :place 体育馆; 举办-01 :mod 并; 并; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府 ... (7 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 举措 :quant 1; but-91 :ARG2 and; and :op1 回复-01; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance; 下方 :part 留言; and :op2 管理-01; 存在-01 :place 中 ... (7 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :mod 并; 并; and :op2 回复-01; 下方 :op1 留言; and :op3 认为-01; 认为-01; 认为-01 :ARG0 网民; 认为-01 :ARG1 identity-91; identity-91 :ARG1 举措; identity-91 :ARG2 本末倒置; identity-91 :quote 认为-01; 认为-01 :aspect state ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (发布-01(s1) :overlap 提及-01(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative 称为-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)) ... (75 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :before 发布-01(s2)); (author :full-affirmative 要求-03(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (author :full-affirmative 带-03(s3)); (author :full-affirmative 称-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 作为-01(s4)); (author :full-affirmative 结婚-01(s4)); (彩礼(s2) :same-entity 彩礼(s4)); (author :full-affirmative 用于-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (author :full-affirmative have-mod-91(s6)); (author :full-affirmative 结婚-01(s6)); (author :full-affirmative 不同-01(s6)); (彩礼(s5) :same-entity 彩礼(s6)); (习俗(s4) :same-entity 习俗(s6)); (author :full-affirmative 萎缩-02(s7)); (author :full-affirmative have-mod-91(s7)); (author :full-affirmative 结婚-01(s7)); (author :full-affirmative 出现-01(s8)); (author :full-affirmative 要求-02(s8)); (彩礼(s6) :same-entity 彩礼(s8)); (author :full-affirmative 视-02(s9)); (author :full-affirmative 开始-01(s9)); (author :full-affirmative 治理-01(s9)) ... (17 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :mod 要 ... (12 more)
  you have, the gold does not: and; and :op1 发布-01; 发布-01 :temporal date-entity; 发布-01 :ARG0 政府; 政府; 政府 :place country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; and :op2 强调-01; 强调-01 :aspect performance; 强调-01 :ARG0 文件; 任务 :mod 乡村; 任务 :mod 振兴 ... (10 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01 ... (5 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 禁止-01 :aspect process; 禁止-01 :ARG0 政府; 收取-01 :aspect process; and :op3 要求-03; 要求-03; 要求-03 :aspect process; 要求-03 :ARG0 政府 ... (2 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd"; 带-01 :mod 将 ... (4 more)
  you have, the gold does not: 带-03; 带-03 :aspect performance; 带-03 :topic 专题; 专题 :mod 本期; 带-03 :ARG0 记者; 记者 :mod newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :place country
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and ... (11 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; 给予-01 :aspect process; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; 给予-01 :ARG2 新娘; 给予-01 :temporal 结婚-01; 结婚-01 :aspect habitual ... (14 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :purpose 用于-01; 用于-01; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品 ... (2 more)
  you have, the gold does not: 交还-01 :aspect performance; 交还-01 :mod 通常; 通常; 交还-01 :ARG2 人; 人; 人 :mod 夫妻; 人 :quant 2; 交还-01 :purpose 购置-01; 购置-01 :aspect process; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01; 一样-01 :ARG1 彩礼; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 决定-01 :temporal 前; 前 :op1 结婚; 结婚; 决定-01 :mod 也 ... (8 more)
  you have, the gold does not: and; and :op1 have-mod-91; have-mod-91; have-mod-91 :aspect state; have-mod-91 :polarity -; have-mod-91 :mod 通常; have-mod-91 :ARG1 彩礼; 彩礼 :mod 地区; 地区 :mod 不同-01; 不同-01; 不同-01 :aspect state; have-mod-91 :ARG2 一样; 一样; and :op2 视-01 ... (16 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; and :op2 均匀-01; 均匀-01; 均匀-01 :ARG1 比例; 均匀-01 :aspect state; 导致-01 :effect 困难-01; 困难-01; 困难-01 :ARG1 结婚 ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 导致-01; 导致-01 :ARG0 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :aspect performance; 萎缩-01 :ARG0 人口; and :op2 have-mod-91; have-mod-91; have-mod-91 :aspect state; have-mod-91 :polarity -; have-mod-91 :ARG1 比例; have-mod-91 :ARG2 均匀 ... (12 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01 ... (15 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :mod 甚至; 甚至; 出现-01 :ARG1 and; and ... (25 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后 ... (18 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :aspect state; 视-02 :ARG0 政府; 政府; 政府 :place country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; and :op2 开始-01; 开始-01; 开始-01 :aspect performance; 开始-01 :mod 便; 便; 开始-01 :ARG0 政府 ... (34 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and :op1 健全-01; 体系 :mod 领导-01; 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 治理 :ARG1 乡村; 治理 :aspect process; and :op2 加强-01; 加强-01; 加强-01 :ARG1 建设-01; 建设-01 :mod 文明; 建设-01 :place 农村; 加强-01 :aspect process ... (60 more)
  you have, the gold does not: 意见 :ARG0 government-organization; 意见 :topic and; and :op1 做好-01; 工作 :temporal date-entity; 工作 :topic 推进-01; and :op2 健全-01; 体系 :mod 乡村; and :op3 建设-01; 建设-01 :aspect process; 建设-01 :ARG1 文明; 文明 :mod 农村; and :op4 治理-01; 治理-01 :ARG1 彩礼; and :op5 改革-01 ... (1 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person; person; person :mod 女方 ... (3 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :aspect process; 收取-01 :aspect process; 收取-01 :ARG0 女方; and :op4 举办-01; 举办-01 :mod 并; 并; 举办-01 :ARG0 政府; and :op5 要求-01; 要求-01 :ARG1 女方; 要求-01 :ARG2 签署-01; 签署-01 :aspect process ... (4 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: 举措 :quant 1; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置; 本末倒置 :aspect performance; 回复-01 :place 下方 ... (11 more)
  you have, the gold does not: and :op1 but-91; 得到-01 :mod 并; 并; and :op2 回复-03; 回复-03; 回复-03 :aspect performance; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言; and :op3 认为-01; 认为-01; 认为-01 :aspect state; 认为-01 :ARG0 网民; 认为-01 :ARG1 identity-91 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (发布-01(s1) :overlap 提及-01(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)) ... (73 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :before 发布-01(s2)); (author :full-affirmative 要求-03(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (author :full-affirmative 带-03(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-01(s4)); (author :full-affirmative 结婚-01(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (彩礼(s4) :same-entity 彩礼(s5)); (author :full-negative have-mod-91(s6)); (author :full-affirmative 结婚-01(s6)); (彩礼(s5) :same-entity 彩礼(s6)); (习俗(s4) :same-entity 习俗(s6)); (author :full-affirmative 萎缩-01(s7)); (author :full-negative have-mod-91(s7)); (author :full-affirmative have-mod-91(s7)); (author :full-affirmative 结婚-01(s7)); (author :full-affirmative 出现-01(s8)); (author :full-affirmative 要求-02(s8)); (彩礼(s6) :same-entity 彩礼(s8)); (document-creation-time :before date-entity(s9)) ... (24 more)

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
    :op1 (s1v / 访问-01
        :aspect performance
        :temporal (s1k / 开考-00
            :aspect performance
            :theme (s1ex / event
                :name (s1n / name
                    :op1 "DSE")
                :mod (s1wp / 文凭
                    :mod (s1zx / 中学
                        :mod (s1hk / city
                            :name (s1hkn / name
                                :op1 "香港")))))
            :temporal (s1d / date-entity
                :month 4
                :day 21))
        :ARG0 (s1pub / newspaper
            :name (s1pn / name
                :op1 "维基"
                :op2 "新闻"))
        :ARG1 (s1p / person
            :quant 1
            :unit (s1u / 位)
            :ARG0-of (s1c / 参加-01
                :aspect performance
                :ARG1 s1ex
                :frequency (s1f / 度
                    :quant 2))
            :ARG1-of (s1id / identity-91
                :aspect state
                :ARG2 (s1wk / 维基人))))
    :op2 (s1but / but-91
        :ARG1 (s1zh / 直言-01
            :aspect performance
            :ARG0 s1p
            :ARG1 (s1h / have-mod-91
                :aspect state
                :ARG1 (s1yl / 压力
                    :cause (s1cz / 重考-00
                        :aspect performance
                        :actor s1p
                        :theme s1ex))
                :ARG2 (s1da / 大
                    :degree intensifier)))
        :ARG2 (s1jd / 坚定
            :aspect state
            :mod (s1yf / 愈发)
            :temporal (s1ts / 推移-01
                :aspect performance
                :ARG0 (s1sj / 时间))
            :ARG1 (s1mb / 目标
                :topic (s1kr / 考入-01
                    :aspect performance
                    :ARG0 s1p
                    :ARG1 (s1uni / university
                        :name (s1unin / name
                            :op1 "香港"
                            :op2 "中文"
                            :op3 "大学")))))))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :aspect performance
    :ARG0 (s2a / person
        :name (s2an / name
            :op1 "阿耀"))
    :ARG2 (s2pub / newspaper
        :name (s2pn / name
            :op1 "维基"
            :op2 "新闻"))
    :ARG1 (s2ak / and
        :op1 (s2fh / 发挥-01
            :aspect performance
            :quote s2b
            :ARG0 s2a
            :manner (s2sc / 失常)
            :temporal (s2ny / 去年)
            :place (s2dse / event
                :name (s2dsen / name
                    :op1 "DSE")))
        :op2 (s2ry / 入读-01
            :aspect performance
            :quote s2b
            :polarity -
            :ARG0 s2a
            :ARG1 (s2zd / university
                :name (s2zdn / name
                    :op1 "中大")))
        :op3 (s2ry2 / 入读-01
            :aspect performance
            :quote s2b
            :ARG0 s2a
            :ARG1 (s2zy / 专业
                :quant 1
                :unit (s2g / 个)
                :place (s2cd / university
                    :name (s2cdn / name
                        :op1 "城大"))
                :ARG1-of (s2gx / 感兴趣-01
                    :aspect state
                    :polarity -
                    :ARG0 s2a)))
        :op4 (s2gd / 感到-01
            :aspect state
            :quote s2b
            :ARG0 s2a
            :ARG1 (s2tk / 痛苦-01
                :aspect state
                :ARG0 s2a
                :degree intensifier))
        :op5 (s2xd / 下定决心-01
            :aspect performance
            :quote s2b
            :ARG0 s2a
            :temporal (s2hh / 后
                :op1 (s2rx / 入学-01
                    :aspect performance
                    :ARG0 s2a)
                :quant (s2ym / temporal-quantity
                    :quant 1
                    :unit (s2y / 月)))
            :ARG1 (s2ak2 / and
                :op1 (s2tx / 退学-01
                    :aspect performance
                    :ARG0 s2a)
                :op2 (s2cz2 / 重考-00
                    :aspect performance
                    :actor s2a
                    :theme s2dse)))))

# ::snt 3
# sentence level graph:
(s3root / have-reason-91
    :ARG1 (s3jr / 加入-01
        :aspect performance
        :ARG0 (s3a / person
            :name (s3an / name
                :op1 "阿耀"))
        :ARG1 (s3dy / 队伍
            :possessor (s3ks / 考生
                :mod (s3dse3 / event
                    :name (s3dsn3 / name
                        :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3sh / date-entity
            :month 10))
    :ARG2 (s3but / but-91
        :ARG1 (s3z / 直言-01
            :aspect performance
            :ARG0 s3a
            :ARG1 (s3i / identity-91
                :aspect state
                :ARG1 (s3th / thing
                    :refer-number singular)
                :ARG2 (s3jd / 决定
                    :quant 1
                    :unit (s3g / 个)
                    :mod (s3tk / 痛苦
                        :aspect state))))
        :ARG2 (s3ra / 让-02
            :aspect performance
            :ARG0 (s3du / 读-01
                :aspect performance
                :ARG0 s3a
                :place (s3xx / 学校
                    :ARG1-of (s3xh / 喜欢-01
                        :aspect state
                        :polarity -
                        :ARG0 s3a))
                :ARG1 (s3zy / 专业
                    :ARG1-of (s3xh2 / 喜欢-01
                        :aspect state
                        :polarity -
                        :ARG0 s3a)))
            :ARG1 s3a
            :ARG2 (s3tk2 / 痛苦-01
                :aspect state
                :ARG0 s3a)
            :mod (s3geng / 更))))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4tp / 提到-01
        :aspect performance
        :ARG1 (s4yy / 原因
            :topic (s4jc / 坚持-01
                :aspect performance
                :ARG0 (s4a / person
                    :name (s4an / name
                        :op1 "阿耀")))))
    :op2 (s4b / 表示-01
        :aspect performance
        :ARG0 s4a
        :ARG1 (s4but / but-91
            :ARG1 (s4give / 给-01
                :aspect performance
                :quote s4b
                :ARG0 (s4pp / person
                    :quant (s4xd / 许多)
                    :ARG1-of (s4id / identity-91
                        :aspect state
                        :ARG2 (s4or / or
                            :op1 (s4cl / 同学
                                :place (s4cd / university
                                    :name (s4cdn / name
                                        :op1 "城大")))
                            :op2 (s4fr / 朋友
                                :place (s4zd / university
                                    :name (s4zdn / name
                                        :op1 "中大"))))))
                :ARG1 (s4and / and
                    :op1 (s4gz / 鼓励
                        :mod (s4mr / 莫大))
                    :op2 (s4zc / 支持))
                :ARG2 s4a
                :mod (s4du / 都))
            :ARG2 (s4gd / 感到-01
                :aspect state
                :ARG0 (s4ls / 老师
                    :quant (s4ys / 一些)
                    :mod (s4sd / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4and2 / and
                    :op1 (s4ec / 错愕-01
                        :aspect state
                        :ARG0 s4ls)
                    :op2 (s4bj / 不解-00
                        :aspect state
                        :ARG0 s4ls))
                :temporal (s4tl / 听闻-01
                    :aspect performance
                    :ARG0 s4ls
                    :ARG1 (s4cs / 事
                        :mod (s4ci / 此))))))
    :op3 (s4b2 / 表示-01
        :aspect performance
        :ARG0 s4a
        :ARG1 (s4hv / 必须-01
            :aspect state
            :quote s4b2
            :ARG1 (s4hy / have-91
                :aspect state
                :ARG1 (s4gm / 游戏
                    :mod (s4zz / 这))
                :ARG2 (s4dd / 大起大落))
            :purpose (s4hao / 好玩-01
                :aspect state
                :ARG1 s4gm))))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5v / 染疫-00
        :aspect performance
        :undergoer (s5a / person
            :name (s5an / name
                :op1 "阿耀"))
        :temporal (s5d / date-entity
            :year 2022))
    :op2 (s5hv / 必须-01
        :aspect state
        :ARG1 (s5cd / 渡过-01
            :aspect performance
            :ARG0 s5a
            :ARG1 (s5sd / 圣诞)
            :place (s5zx / 中心
                :mod (s5jy / 检疫-01
                    :aspect performance)
                :mod (s5zg / location
                    :name (s5zgn / name
                        :op1 "竹篙湾")))))
    :op3 (s5cc / 坚持-01
        :aspect performance
        :ARG0 s5a
        :ARG1 (s5ws / 温书-01
            :aspect performance
            :ARG0 s5a)
        :mod (s5rr / 仍然))
    :op4 (s5kf / 康复-01
        :aspect performance
        :ARG0 s5a
        :mod (s5bing / 并)
        :temporal (s5qian / 前
            :op1 (s5yd / date-entity
                :month 1
                :day 1))))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6lx / 落下-03
        :aspect performance
        :polarity -
        :mod (s6yd / 一点)
        :ARG0 (s6a / person
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6id / identity-91
                :aspect state
                :ARG2 (s6bj / 编者
                    :mod (s6wk / publication
                        :name (s6wkn / name
                            :op1 "维基百科")))))
        :ARG1 (s6gz / 工作
            :place s6wk))
    :op2 (s6w / 完成-01
        :aspect performance
        :ARG0 s6a
        :ARG1 (s6mb / 计划
            :mod (s6mu / 目标
                :topic (s6zt / 专题
                    :place (s6us / country
                        :name (s6usn / name
                            :op1 "美国")))))
        :mod (s6cg / 成功)
        :temporal (s6tt / 同时)
        :purpose (s6hf / 缓解-01
            :aspect performance
            :ARG1 (s6yl / 压力))))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7w / 完成-01
        :aspect performance
        :temporal (s7d / date-entity
            :month 4)
        :ARG0 (s7a / person
            :name (s7an / name
                :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7f1 / 分卷
                :mod (s7m / 数学)
                :mod (s7dse / event
                    :name (s7dsen / name
                        :op1 "DSE"))
                :quant (s7qa / 所有)
                :temporal (s7di1 / date-interval
                    :op1 (s7y1 / date-entity
                        :year 1980)
                    :op2 (s7y2 / date-entity
                        :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7c / 化学)
                :mod (s7dse2 / event
                    :name (s7dsen2 / name
                        :op1 "DSE"))
                :quant (s7qb / 所有)
                :temporal (s7di2 / date-interval
                    :op1 (s7y3 / date-entity
                        :year 1984)
                    :op2 (s7y4 / date-entity
                        :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7en / 英文)
                :mod (s7dse3 / event
                    :name (s7dsen3 / name
                        :op1 "DSE"))
                :quant (s7qc / 所有)
                :temporal (s7di3 / date-interval
                    :op1 (s7y5 / date-entity
                        :year 2012)
                    :op2 (s7y6 / date-entity
                        :year 2022)))))
    :op2 (s7zz / 做-01
        :aspect performance
        :ARG0 s7a
        :ARG1 (s7sj / 试题
            :mod (s7ms / 模拟)
            :quant (s7dl / 大量))
        :mod (s7h / 还)))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :aspect performance
    :ARG0 (s8a / person
        :name (s8an / name
            :op1 "阿耀"))
    :ARG2 (s8pub / newspaper
        :name (s8pn / name
            :op1 "维基"
            :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8id / identity-91
            :polarity -
            :aspect state
            :quote s8b
            :frequency (s8ys / 有时)
            :mod (s8bing / 并)
            :ARG1 (s8yl2 / 压力)
            :ARG2 (s8gs / 坏事
                :quant 1
                :unit (s8j / 件)))
        :ARG2 (s8tj / 推动-01
            :aspect performance
            :ARG0 s8yl2
            :ARG1 (s8ren / 人
                :quant 1
                :unit (s8g / 个))
            :mod (s8zh / 只有)
            :mod (s8c / 才)
            :ARG2 (s8and / and
                :op1 (s8fh / 发挥-01
                    :aspect performance
                    :ARG0 s8ren
                    :ARG1 (s8lk / 力
                        :mod (s8suo / 所有)
                        :possessor s8ren))
                :op2 (s8bf / 爆发-01
                    :aspect performance
                    :ARG0 s8ren
                    :ARG1 (s8xy / 小宇宙
                        :possessor s8ren))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1v)
               (document-creation-time :before s1d)
               (document-creation-time :before s5d)
               (s1d :overlap s1k)
               (s1v :overlap s1k)
               (s5d :overlap s5v)
               (s1v :after s2b)
               (s2b :after s3jr)
               (s3jr :after s4b)
               (s4b :after s5v)
               (s5v :after s6w)
               (s6w :after s7w)
               (s7w :after s8b))
    :modal ((root :modal author)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1k)
            (author :full-affirmative s1cz)
            (author :full-affirmative s1h)
            (author :full-affirmative s1zh)
            (author :full-affirmative s1kr)
            (author :full-affirmative s1jd)
            (author :full-affirmative s1ts)
            (author :full-affirmative s1id)
            (author :full-affirmative s2b)
            (author :full-affirmative s2fh)
            (author :full-negative s2ry)
            (author :full-affirmative s2ry2)
            (author :full-negative s2gx)
            (author :full-affirmative s2gd)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2rx)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cz2)
            (author :full-affirmative s3jr)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3tk)
            (author :full-affirmative s3ra)
            (author :full-affirmative s3tk2)
            (author :full-affirmative s3du)
            (author :full-negative s3xh)
            (author :full-negative s3xh2)
            (author :full-affirmative s4tp)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4b)
            (author :full-affirmative s4give)
            (author :full-affirmative s4gd)
            (author :full-affirmative s4tl)
            (author :full-affirmative s4ec)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hv)
            (author :full-affirmative s4hy)
            (author :full-affirmative s4hao)
            (author :full-affirmative s5v)
            (author :full-affirmative s5hv)
            (author :full-affirmative s5cd)
            (author :full-affirmative s5jy)
            (author :full-affirmative s5cc)
            (author :full-affirmative s5ws)
            (author :full-affirmative s5kf)
            (author :full-negative s6lx)
            (author :full-affirmative s6w)
            (author :full-affirmative s6id)
            (author :full-affirmative s6hf)
            (author :full-affirmative s7w)
            (author :full-affirmative s7zz)
            (author :full-affirmative s8b)
            (author :full-negative s8id)
            (author :full-affirmative s8tj)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bf))
    :coref ((s1p :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6a)
            (s6a :same-entity s7a)
            (s7a :same-entity s8a)
            (s1pub :same-entity s2pub)
            (s2pub :same-entity s8pub)
            (s1yl :same-entity s6yl)
            (s6yl :same-entity s8yl2)
            (s1uni :same-entity s2zd)
            (s2zd :same-entity s4zd)
            (s2cd :same-entity s4cd)
            (s1ex :same-event s2dse)
            (s2dse :same-event s3dse3)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1b / but-91
    :ARG1 (s1and / and
        :op1 (s1v / 访问-01
            :aspect performance
            :ARG0 (s1nw / newspaper
                :name (s1nwn / name
                    :op1 "维基"
                    :op2 "新闻"))
            :ARG1 (s1p / person
                :quant 1
                :unit (s1g / 位)
                :frequency (s1er / 二度)
                :mod (s1wk / 维基人)
                :ARG0-of (s1cj / 参加-01
                    :aspect performance
                    :ARG1 (s1ex / event
                        :name (s1exn / name
                            :op1 "香港"
                            :op2 "中学"
                            :op3 "文凭"
                            :op4 "考试")
                        :ARG1-of (s1id / identity-91
                            :aspect state
                            :ARG2 (s1dse / event
                                :name (s1dsn / name
                                    :op1 "DSE"))))))
            :temporal (s1kk / 开考-00
                :aspect performance
                :ARG1 s1ex
                :temporal (s1dt / date-entity
                    :month 4
                    :day 21)))
        :op2 (s1zy / 直言-01
            :aspect performance
            :ARG0 s1p
            :ARG1 (s1hm / have-mod-91
                :aspect state
                :ARG1 (s1ya / 压力
                    :possessor s1p
                    :cause (s1cz / 重考-00
                        :aspect performance
                        :ARG1 s1ex))
                :ARG2 (s1da / 大
                    :degree intensifier)))))
    :ARG2 (s1jd / 坚定-01
        :aspect state
        :ARG1 (s1mb / 目标
            :possessor s1p
            :purpose (s1kr / 考入-01
                :aspect process
                :ARG0 s1p
                :ARG1 (s1uni / university
                    :name (s1unn / name
                        :op1 "香港"
                        :op2 "中文"
                        :op3 "大学"))))
        :temporal (s1ts / 推移-01
            :aspect performance
            :ARG0 (s1sj / 时间))
        :mod (s1zi / 只)
        :mod (s1yf / 愈发)))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :aspect performance
    :ARG0 (s2a / person
        :name (s2an / name
            :op1 "阿耀")
        :ARG1-of (s2hm / 化名-01
            :aspect state))
    :ARG2 (s2nw / newspaper
        :name (s2nwn / name
            :op1 "维基"
            :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2fh / 发挥-01
            :aspect performance
            :quote s2b
            :ARG0 (s2ke / 科
                :quant 1)
            :ARG1 (s2fs / 失常-00
                :aspect state)
            :place (s2ex / event
                :name (s2exn / name
                    :op1 "DSE")
                :temporal (s2qn / 去年)))
        :op2 (s2rd / 入读-01
            :aspect performance
            :quote s2b
            :polarity -
            :ARG0 s2a
            :ARG1 (s2zd / university
                :name (s2zdn / name
                    :op1 "中大")
                :ARG1-of (s2wx / 希望-01
                    :aspect state
                    :ARG0 s2a)))
        :op3 (s2rd2 / 入读-01
            :aspect performance
            :quote s2b
            :ARG0 s2a
            :mod (s2zh / 只)
            :ARG1 (s2zm / 专业
                :quant 1
                :unit (s2gg / 个)
                :ARG1-of (s2gx / 感兴趣-01
                    :aspect state
                    :polarity -
                    :ARG0 s2a
                    :mod (s2bi / 并)))
            :place (s2cd / university
                :name (s2cdn / name
                    :op1 "城大")))
        :op4 (s2gd / 感到-01
            :aspect state
            :quote s2b
            :ARG0 s2a
            :ARG1 (s2tk / 痛苦-01
                :aspect state
                :ARG0 s2a
                :degree intensifier
                :cause (s2th / thing
                    :refer-number singular)))
        :op5 (s2xd / 下定决心-01
            :aspect performance
            :quote s2b
            :ARG0 s2a
            :mod (s2zh2 / 最后)
            :temporal (s2hou / 后
                :op1 (s2rx / 入学-01
                    :aspect performance
                    :ARG0 s2a
                    :duration (s2ty / temporal-quantity
                        :quant 1
                        :unit (s2yx / 月))))
            :theme (s2and2 / and
                :op1 (s2tx / 退学-01
                    :aspect performance
                    :ARG0 s2a)
                :op2 (s2cz2 / 重考-00
                    :aspect performance
                    :ARG0 s2a
                    :ARG1 s2ex)))))

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG1 (s3jr / 加入-01
        :aspect performance
        :ARG0 (s3a / person
            :name (s3an / name
                :op1 "阿耀"))
        :ARG1 (s3dw / 队伍
            :mod (s3kc / 考生
                :mod (s3ex / event
                    :name (s3exn / name
                        :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3yue / date-entity
            :month 10
            :mod (s3sq / 退-02
                :aspect state
                :polarity -
                :ARG0 (s3sq2 / 暑气))))
    :ARG2 (s3bu / but-91
        :ARG1 (s3zy / 直言-01
            :aspect performance
            :ARG0 s3a
            :ARG1 (s3id / identity-91
                :aspect state
                :ARG1 (s3th / thing
                    :refer-number singular)
                :ARG2 (s3dj / 决定
                    :quant 1
                    :unit (s3g / 个)
                    :mod (s3tk / 痛苦-01
                        :aspect state))))
        :ARG2 (s3rang / 让-02
            :aspect state
            :ARG0 (s3du / 读-01
                :aspect performance
                :ARG0 s3a
                :ARG1 (s3zy2 / 专业
                    :ARG1-of (s3xh / 喜欢-01
                        :aspect state
                        :polarity -
                        :ARG0 s3a))
                :place (s3xx / 学校
                    :ARG1-of (s3xh2 / 喜欢-01
                        :aspect state
                        :polarity -
                        :ARG0 s3a)))
            :ARG1 s3a
            :ARG2 (s3tt / 痛苦-01
                :aspect state
                :ARG0 s3a
                :mod (s3geng / 更)))))

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4tdao / 提到-01
        :aspect performance
        :ARG0 (s4a / person
            :name (s4an / name
                :op1 "阿耀"))
        :ARG1 (s4rs / 原因
            :topic (s4jc / 坚持-01
                :aspect performance
                :ARG0 s4a)))
    :op2 (s4biao / 表示-01
        :aspect performance
        :ARG0 s4a
        :ARG1 (s4but / but-91
            :ARG1 (s4gei / 给-01
                :aspect performance
                :quote s4biao
                :ARG0 (s4ms / 人
                    :quant (s4xu / 许多)
                    :example (s4or / or
                        :op1 (s4tx / 同学
                            :place (s4cd / university
                                :name (s4cdn / name
                                    :op1 "城大")))
                        :op2 (s4zy2 / 朋友
                            :place (s4zd / university
                                :name (s4zdn / name
                                    :op1 "中大")))))
                :ARG1 (s4and2 / and
                    :op1 (s4gl / 鼓励)
                    :op2 (s4zc / 支持))
                :ARG2 s4a
                :mod (s4dou / 都))
            :ARG2 (s4gd / 感到-01
                :aspect state
                :quote s4biao
                :ARG0 (s4ls / 老师
                    :quant (s4xx / 一些)
                    :mod (s4zx / 中学))
                :ARG1 (s4cuo / and
                    :op1 (s4ce / 错愕-01
                        :aspect state
                        :ARG0 s4ls)
                    :op2 (s4bj / 不解-01
                        :aspect state
                        :ARG0 s4ls))
                :temporal (s4tw / 听闻-01
                    :aspect performance
                    :ARG0 s4ls
                    :ARG1 (s4cs / 此事)))))
    :op3 (s4biao2 / 表示-01
        :aspect performance
        :ARG0 s4a
        :ARG1 (s4hp / have-condition-91
            :ARG1 (s4hw / 好玩-01
                :aspect state
                :quote s4biao2
                :ARG0 (s4yx / 游戏
                    :mod (s4rs2 / 人生)
                    :mod (s4zh / 这)))
            :ARG2 (s4hy / have-91
                :aspect state
                :ARG1 s4yx
                :ARG2 (s4dq / 大起大落)))))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5ry / 染疫-00
        :aspect performance
        :ARG1 (s5a / person
            :name (s5an / name
                :op1 "阿耀"))
        :temporal (s5yq / 疫情
            :mod (s5cv / disease
                :name (s5cvn / name
                    :op1 "COVID-19")))
        :temporal (s5d / date-entity
            :year 2022))
    :op2 (s5bi / 必须-01
        :aspect state
        :ARG1 (s5ds / 渡过-01
            :aspect performance
            :ARG0 s5a
            :ARG1 (s5sd / 圣诞)
            :place (s5zh / 中心
                :mod (s5jy / 检疫)
                :mod (s5zy / location
                    :name (s5zyn / name
                        :op1 "竹篙湾")))))
    :op3 (s5kg / 坚持-01
        :aspect performance
        :ARG0 s5a
        :ARG1 (s5wsh / 温书-01
            :aspect performance
            :ARG0 s5a)
        :condition (s5qk / 情况
            :mod (s5ro / 胶囊
                :mod (s5lh / 连花清瘟)
                :mod (s5zhi / 只有)))
        :mod (s5rr / 仍然))
    :op4 (s5kf / 康复-01
        :aspect performance
        :ARG0 s5a
        :mod (s5bing / 并)
        :temporal (s5qian / 前
            :op1 (s5yd / date-entity
                :month 1
                :day 1))))

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6lx / 落下-03
        :aspect performance
        :polarity -
        :ARG0 (s6p / person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s6gz / 工作
            :place (s6wk / publication
                :name (s6wkn / name
                    :op1 "维基百科")))
        :mod (s6ye / 也))
    :op2 (s6wc / 完成-01
        :aspect performance
        :ARG0 s6p
        :ARG1 (s6jh / 计划
            :mod (s6mb / 目标)
            :topic (s6zt / 专题
                :mod (s6us / country
                    :name (s6usn / name
                        :op1 "美国"))
                :possessor s6p))
        :temporal (s6ts / 同时)
        :mod (s6cg / 成功)
        :purpose (s6hu / 缓解-01
            :aspect process
            :ARG0 s6p
            :ARG1 (s6yl / 压力)))
    :op3 (s6zw / 作为-01
        :aspect state
        :ARG1 s6p
        :ARG2 (s6ed / 编者
            :mod s6wk)))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7wc / 完成-01
        :aspect performance
        :ARG0 (s7a / person
            :name (s7an / name
                :op1 "阿耀"))
        :ARG1 (s7and2 / and
            :op1 (s7f1 / 分卷
                :quant (s7sy / 所有)
                :mod (s7sx / 数学)
                :mod (s7dse / event
                    :name (s7dsn / name
                        :op1 "DSE"))
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity
                        :year 1980)
                    :op2 (s7y2 / date-entity
                        :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7sy2 / 所有)
                :mod (s7hx / 化学)
                :mod s7dse
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity
                        :year 1984)
                    :op2 (s7y4 / date-entity
                        :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7sy3 / 所有)
                :mod (s7yw / 英文)
                :mod s7dse
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity
                        :year 2012)
                    :op2 (s7y6 / date-entity
                        :year 2022))))
        :temporal (s7d / date-entity
            :month 4)
        :mod (s7yj / 已经))
    :op2 (s7zz / 做-01
        :aspect performance
        :ARG0 s7a
        :ARG1 (s7st / 试题
            :quant (s7dl / 大量)
            :mod (s7mn / 模拟))
        :mod (s7hai / 还)))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :aspect performance
    :ARG0 (s8a / person
        :name (s8an / name
            :op1 "阿耀"))
    :ARG2 (s8nw / newspaper
        :name (s8nwn / name
            :op1 "维基"
            :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8id / identity-91
            :aspect state
            :polarity -
            :quote s8b
            :frequency (s8yo / 有时)
            :mod (s8bing / 并)
            :ARG1 (s8ya / 压力)
            :ARG2 (s8bad / 坏事
                :quant 1
                :unit (s8jian / 件)))
        :ARG2 (s8tu / 推动-01
            :aspect performance
            :ARG0 s8ya
            :ARG1 (s8p / person
                :quant 1
                :unit (s8g / 个))
            :ARG2 (s8and / and
                :op1 (s8fh / 发挥-01
                    :aspect performance
                    :ARG0 s8p
                    :ARG1 (s8li / 力
                        :quant (s8sy4 / 所有)
                        :possessor s8p))
                :op2 (s8bd / 爆发-01
                    :aspect performance
                    :ARG0 s8p
                    :ARG1 (s8xy / 小宇宙
                        :possessor s8p)))
            :mod (s8zh / 只有)
            :mod (s8cai / 才))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1v)
        (document-creation-time :before s1dt)
        (s1dt :overlap s1kk)
        (s1v :overlap s1kk)
        (document-creation-time :before s2qn)
        (s2rx :after s2xd)
        (document-creation-time :before s3yue)
        (s3yue :overlap s3jr)
        (s3zy :after s3jr)
        (document-creation-time :before s5d)
        (s5d :overlap s5ry)
        (document-creation-time :before s5yd)
        (document-creation-time :before s7d)
        (s7d :overlap s7wc)
        (s1v :after s2b)
        (s2b :after s3jr)
        (s3jr :after s4biao)
        (s4biao :after s5ry)
        (s5ry :after s6wc)
        (s6wc :after s7wc)
        (s7wc :after s8b))
    :modal ((root :modal author)
        (author :full-affirmative s1v)
        (author :full-affirmative s1cj)
        (author :full-affirmative s1kk)
        (author :full-affirmative s1zy)
        (author :full-affirmative s1cz)
        (author :full-affirmative s1hm)
        (author :full-affirmative s1jd)
        (author :full-affirmative s1kr)
        (author :full-affirmative s1ts)
        (author :full-affirmative s1id)
        (author :full-affirmative s2b)
        (s2b :full-affirmative s2fh)
        (s2b :full-negative s2rd)
        (s2b :full-affirmative s2rd2)
        (s2b :full-affirmative s2gd)
        (s2b :full-affirmative s2xd)
        (author :full-affirmative s2fs)
        (author :full-affirmative s2wx)
        (author :full-affirmative s2tk)
        (author :full-affirmative s2rx)
        (author :full-affirmative s2tx)
        (author :full-affirmative s2cz2)
        (author :full-affirmative s2hm)
        (author :full-negative s2gx)
        (author :full-affirmative s3jr)
        (author :full-affirmative s3id)
        (author :full-affirmative s3zy)
        (author :full-affirmative s3du)
        (author :full-negative s3xh)
        (author :full-negative s3xh2)
        (author :full-affirmative s3rang)
        (author :full-affirmative s3tt)
        (author :full-affirmative s3tk)
        (author :full-negative s3sq)
        (author :full-affirmative s4tdao)
        (author :full-affirmative s4jc)
        (author :full-affirmative s4biao)
        (s4biao :full-affirmative s4gei)
        (s4biao :full-affirmative s4gd)
        (author :full-affirmative s4ce)
        (author :full-affirmative s4bj)
        (author :full-affirmative s4tw)
        (author :full-affirmative s4biao2)
        (s4biao2 :full-affirmative s4hw)
        (author :full-affirmative s4hy)
        (author :full-affirmative s5ry)
        (author :full-affirmative s5bi)
        (s5bi :full-affirmative s5ds)
        (author :full-affirmative s5kg)
        (author :full-affirmative s5wsh)
        (author :full-affirmative s5kf)
        (author :full-negative s6lx)
        (author :full-affirmative s6wc)
        (author :full-affirmative s6zw)
        (author :full-affirmative s6hu)
        (author :full-affirmative s7wc)
        (author :full-affirmative s7zz)
        (author :full-affirmative s8b)
        (s8b :full-affirmative s8id)
        (author :full-affirmative s8tu)
        (author :full-affirmative s8fh)
        (author :full-affirmative s8bd))
    :coref ((s1p :same-entity s2a)
        (s2a :same-entity s3a)
        (s3a :same-entity s4a)
        (s4a :same-entity s5a)
        (s5a :same-entity s6p)
        (s6p :same-entity s7a)
        (s7a :same-entity s8a)
        (s1nw :same-entity s2nw)
        (s2nw :same-entity s8nw)
        (s1uni :same-entity s2zd)
        (s2zd :same-entity s4zd)
        (s2cd :same-entity s4cd)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance ... (40 more)
  you have, the gold does not: and; and :op1 访问-01; 访问-01 :temporal 开考-00; 开考-00; 开考-00 :aspect performance; 开考-00 :theme event; event; event :name name; event :mod 文凭; 文凭; 文凭 :mod 中学; 中学; 中学 :mod city; city ... (41 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: person :mod 化名; 化名; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university; 入读-01 :mod 无法; 无法 ... (28 more)
  you have, the gold does not: 表示-01 :aspect performance; 发挥-01 :quote 表示-01; 发挥-01 :temporal 去年; 发挥-01 :place event; event; event :name name; 入读-01 :quote 表示-01; 入读-01 :polarity -; 入读-01 :ARG1 university; 入读-01 :quote 表示-01; 入读-01 :ARG0 person; 专业 :quant 1; 专业 :place university; and :op4 感到-01 ... (24 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive; consecutive :op1 but-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01; 痛苦-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular ... (19 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 加入-01; 加入-01 :ARG0 person; 队伍 :possessor 考生; 考生 :mod event; event; event :name name; name; name :op1 "DSE"; 加入-01 :mod 重新; 重新; 加入-01 :temporal date-entity; date-entity; date-entity :month 10 ... (21 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd; 表示-01 :topic 原因; 原因 :mod 坚持; 坚持; 感到-01 :ARG0 中学老师; 中学老师 ... (23 more)
  you have, the gold does not: and :op1 提到-01; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :aspect performance; 坚持-01 :ARG0 person; and :op2 表示-01; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :aspect performance; 给-01 :quote 表示-01; 给-01 :ARG0 person; person; person :quant 许多; 许多 ... (43 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name ... (43 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :undergoer person; person; person :name name; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; and :op2 必须-01; 必须-01; 必须-01 :aspect state; 必须-01 :ARG1 渡过-01; 渡过-01 :ARG0 person; 渡过-01 :ARG1 圣诞; 圣诞 ... (23 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (6 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :aspect performance; 落下-03 :polarity -; 落下-03 :mod 一点; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG1 person; identity-91; identity-91 :aspect state; identity-91 :ARG2 编者; 编者 :mod publication ... (12 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod DSE; DSE; 分卷 :mod 至-01 ... (19 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :temporal date-entity; date-entity; date-entity :month 4; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :quant 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (36 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一; 一; 他 :possessor 力; 他; 他 :refer-person 3rd; 他 :refer-number singular; 爆发-01 :ARG0 小宇宙 ... (7 more)
  you have, the gold does not: 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :quote 表示-01; identity-91 :frequency 有时; identity-91 :mod 并; 并; 坏事 :quant 1; have-reason-91 :ARG2 推动-01; 推动-01 :aspect performance; 人 :quant 1; 推动-01 :mod 只有; 只有 ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)) ... (28 more)
  you have, the gold does not: (document-creation-time :before 访问-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (访问-01(s1) :overlap 开考-00(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative 坚定(s1)); (author :full-affirmative identity-91(s1)); (访问-01(s1) :after 表示-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)); (author :full-affirmative 重考-00(s2)); (person(s1) :same-entity person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (university(s1) :same-entity university(s2)); (event(s1) :same-event event(s2)); (表示-01(s2) :after 加入-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 痛苦(s3)); (author :full-affirmative 让-02(s3)); (author :full-negative 喜欢-01(s3)); (author :full-negative 喜欢-01(s3)); (person(s2) :same-entity person(s3)); (event(s2) :same-event event(s3)); (加入-01(s3) :after 表示-01(s4)) ... (33 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人 ... (48 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 访问-01; 访问-01 :ARG1 person; person; person :quant 1; person :unit 位; person :frequency 二度; 二度; person :mod 维基人; 参加-01 :ARG0 person; 参加-01 :ARG1 event; event; event :name name ... (24 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: person :mod 化名; 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university; 入读-01 :mod 无法 ... (28 more)
  you have, the gold does not: 表示-01 :aspect performance; 化名-01 :ARG1 person; 化名-01; 化名-01 :aspect state; 发挥-01 :quote 表示-01; 发挥-01 :ARG0 科; 发挥-01 :ARG1 失常-00; 失常-00; 失常-00 :aspect state; 发挥-01 :place event; event; event :name name; event :temporal 去年; 入读-01 :quote 表示-01 ... (43 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive; consecutive :op1 but-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 痛苦-01 :cause 读-01 ... (16 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 加入-01; 加入-01 :ARG0 person; 考生 :mod event; event; event :name name; name; name :op1 "DSE"; 加入-01 :mod 重新; 重新; 加入-01 :temporal date-entity; date-entity; date-entity :month 10; date-entity :mod 退-02 ... (24 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 鼓励 :mod 莫大; 莫大; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd; 表示-01 :topic 原因; 原因 :mod 坚持; 坚持 ... (28 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 person; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :aspect performance; 坚持-01 :ARG0 person; and :op2 表示-01; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :aspect performance; 给-01 :quote 表示-01; 给-01 :ARG0 人; 人; 人 :quant 许多 ... (42 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name ... (41 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 person; person; person :name name; 染疫-00 :temporal 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; and :op2 必须-01; 必须-01 ... (35 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点 ... (6 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :aspect performance; 落下-03 :polarity -; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 落下-03 :ARG1 工作; 工作 :place publication; publication; publication :name name; name :op1 "维基百科"; 落下-03 :mod 也 ... (15 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod DSE; DSE; 分卷 :mod 至-01 ... (19 more)
  you have, the gold does not: and :op1 完成-01; 分卷 :quant 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity; date-entity :year 2022 ... (30 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 推动-01 :ARG1 人; 人; 人 :quant 一; 一; 人 :unit 个; 力 :mod 所有; 他 :possessor 力 ... (11 more)
  you have, the gold does not: 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :quote 表示-01; identity-91 :frequency 有时; identity-91 :mod 并; 并; 坏事 :quant 1; have-reason-91 :ARG2 推动-01; 推动-01 :aspect performance; 推动-01 :ARG1 person; person; person :quant 1 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)) ... (35 more)
  you have, the gold does not: (document-creation-time :before 访问-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (访问-01(s1) :overlap 开考-00(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 去年(s2)); (入学-01(s2) :after 下定决心-01(s2)); (访问-01(s1) :after 表示-01(s2)); (表示-01(s2) :full-affirmative 发挥-01(s2)); (表示-01(s2) :full-negative 入读-01(s2)); (表示-01(s2) :full-affirmative 入读-01(s2)); (表示-01(s2) :full-affirmative 感到-01(s2)); (表示-01(s2) :full-affirmative 下定决心-01(s2)); (author :full-affirmative 失常-00(s2)); (author :full-affirmative 希望-01(s2)); (author :full-affirmative 重考-00(s2)); (author :full-affirmative 化名-01(s2)); (author :full-negative 感兴趣-01(s2)); (person(s1) :same-entity person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 加入-01(s3)); (直言-01(s3) :after 加入-01(s3)); (表示-01(s2) :after 加入-01(s3)); (author :full-affirmative identity-91(s3)) ... (42 more)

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
