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

- READ FIRST. Most points are lost to graphs the scorer cannot read, not to wrong labels. In the last practice set both runs produced well-formed graphs, and those scored far better. Keep doing this.
  - Malformed nodes seen before:
    - a graph opened with no variable: `(have-reason-91`, `(and`, `(杀-01`;
    - `s24` used in the document block for a root that was never named;
    - a whole graph written on one line;
    - `...` inside a graph;
    - a role with `?` (`:name?`, `:ARG1-of?`);
    - `(implicit-predicate)`;
    - two words in one node: `(恐怖 分子)`.
  - ONE malformed node makes the WHOLE sentence unreadable, so it scores zero. If you are unsure of a part, leave it out and close the brackets.
- The most frequent error is a bare node: `(word)` with no `variable /`.
  - Seen many times: `:mod (每个)`, `:unit (款)`, `:quant (很多)`, `(ordinal-entity :value 6)`, `(country :name …)`.
  - Each one becomes "None" and loses every edge into and out of it. EVERY `(` must be followed by `sNx… / concept`, including abstract concepts, entity types and name nodes.
  - Write one node per line, indented. Check every `(` before going on to the next sentence.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Never leave a graph empty or unfinished. Never write a sentence twice.
  - Variables are sN + letters (+ digit). Write the variable, a space, `/`, a space, then the concept. Never glue them (`(s3identity-91`).
  - Never write a role that has no child. Never write a string or a bare number as a node. Never write `:modal-strength` inside a graph.
  - A variable must be defined in its own sentence. Never reuse a variable from another sentence.
  - Document-level triples use only variables defined in the graphs. Never use inline concepts, name variables or undefined variables there.
  - Long documents (50 or more sentences): keep each graph small and complete.
  - Your answer starts directly with `# ::snt 1`. Write no comments, drafts or caveats, before or after the annotation.
  - Never write English concepts.
- Within a sentence, a participant mentioned again (a person, 其 / 自己 / 他) is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:domain`, `:destination`, `:only`, `:nationality`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:time-after`, `:quote-of`, `:condition-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place for locations, :goal for destinations and :possessor for possessors. The gold does use `:end-state` (降价 至 X / 改为 X → :end-state X) and `:material`.
- Join the clauses under one root.
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`, `have-reason-91`, `have-purpose-91`, `have-condition-91`, or a role such as :cause or :temporal.
  - When one line holds two sentences (two `。`), use `(sNa / and :op1 … :op2 …)`, not multi-sentence.
  - X ，Y 就 没有 … (others did X, Y did not) → (contrast-91 :ARG1 X :ARG2 Y).
- Definitional sentences: "X 是 由 A 设计 、…获得…、…生产 的 一种 Y". The gold rooted the graph on the main verb, (设计-01 :ARG0 A :ARG1 X …), with the other verbs on X. It did not use identity-91 X Y. Use identity-91 only for a plain "X 是 Y".
- Background clauses:
  - A scene-setting clause before the main event is :temporal on the main event.
  - X 时 / 当 X 时 / 在 X 时: in the last four gold documents the 时 node was KEPT: (V :temporal (sNt / 时 :op1 X)). Seen with 设计 时, 操作 时, 结婚 时 and 购买 时.
  - X 后 → (后 :op1 X). X 前 → (前 :op1 X). 期间 → (期间 :op1 X).
  - 发生 + event: no 发生 node (发生爆炸 → 爆炸-01).
  - X 致使 Y → (X :cause-of Y), with no 致使 node.
- Reported speech:
  - The content of 表示 / 称 / 指 / 认为 is a full event graph under :ARG1.
  - Where the notes used :quote, write `:quote <variable of the reporting event>` only with a defined variable as its child. The latest gold often left :quote out, so it is optional.
- Tokens:
  - Use the Chinese words exactly as written, one node per token or name op. Never merge separate tokens, and never translate a word or replace it with another word (seen and wrong: 多 → 很多; 此前 → 之前; 母 → 母公司; 银质 → 银).
  - Never split a token.
    - Kept whole in the gold: 此前, 婚后, 次年, 当时, 后来, 首款, 本季, 今日, 当日, 十强, 时装周, 节目组, 墙上, 天文学家, 第一夫人, 众人, 剧组, 全军覆没, 幸免于难, 骇人听闻, 大起大落, 本末倒置, 重男轻女, 大操大办, 别具一格.
    - Verbs that are one token keep their own sense. Never split them into 刻-01, 戴-01 and so on: 刻有-01, 头戴-01, 配有-01, 搭载-01, 迁至-01, 购自-01, 来自-01, 设有-01, 称为-01, 写道-01, 不再-01, 改为-01, 看成-01, 得知-01, 走到-01, 设在-01, 当上-01, 献给-01, 捐出-01, 赶往-01, 附设-01, 破案-01.
  - The gold splits these tokens:
    - 此后 → :temporal (后 :op1 此);
    - 这时 → (时 :mod 这);
    - 基因工程 → (工程 :mod 基因);
    - 初稿 → (稿 :ord 1);
    - 子公司 → (公司 :mod 子);
    - 反恐 → (反-01 :ARG1 恐);
    - 失踪人口 → (人口 :ARG0-of 失踪-01);
    - 最富 → have-degree-91 :ARG2 富 :ARG3 最;
    - 发行量 → (量 :quant-of 发行-01).
  - Agent nouns are 者 / 人 / 员 plus a predicate:
    - (者 :ARG0-of 读-01 / 袭击-01 / 死-01 / 生还-01 / 伤-01);
    - 受害者 → (者 :ARG1-of 受害-01);
    - (人 :ARG0-of 创始-00 / 负责-01).
  - Look up EVERY predicate before you write -00.
    - -00 in the gold: 走散-00, 掀翻-00, 穿透-00, 礼拜-00, 走失-00, 认领-00, 神隐-00, 失忆-00, 扣减-00, 染疫-00.
    - Never write 是-01, 但-00 or 有-01.
  - Senses seen in the latest gold:
    - 想 办法 → 想-01.
    - 视 X 为 Y → 视-01 :ARG0 :ARG1 X :ARG2 Y.
    - 带 您 了解 X → (带-01 :ARG0 leader :ARG1 了解-01 :ARG2 您-person).
    - 下跌 → 下跌-01 :ARG1. 落下 → 落下-01.
    - 治理 (a problem) → 治理-02 or 治理-01.
    - 要求 V with no person → 要求-01. 要求 person V → 要求-01 / 要求-02 :ARG1 person :ARG2 V.
    - 刻有-01 :ARG1 surface :ARG2 thing carved. 搭载-01 :ARG1 device :ARG2 parts. 配有-01 :ARG1 device :ARG2 part. 头戴-01 :ARG0 wearer :ARG1 headwear.
  - Earlier senses:
    - 吸引-02, 为主-01, 指-02 (claims), 称-02 (claims), 称-01 (称 X 是 Y: :ARG1 X :ARG2 Y);
    - 认为-02 (认为 X 是 Y) and 认为-01 (认为 + clause);
    - 确认-02, 提供-01 / 提供-02, 协助-02, 继续-01, 开始-01, 试图-01;
    - 看-05 (看起来), 看-10 (把 X 当 Y 看), 必须-01, 同意-01, 希望-01, 了解-02, 认定-02.
  - "Same / different" words are predicates, never resemble-91 or have-mod-91:
    - 和 X 相同 → (相同-01 :ARG1 X).
    - 和 X 一样 → 一样-02 (:ARG1 what is compared).
    - 不 一样 → 一样-01 + (author :full-negative). 不同 → 不同-01. 不 均匀 → 均匀-01 + full-negative.
    - 困难 / 痛苦 / 有限 / 少 used as predicates → 困难-01, 痛苦-01, 有限-01, 少-01, not have-mod-91.
  - Kinship, occupation and role nouns stay plain nouns, never -00: 记者, 编辑, 主席, 编者, 雕刻师, 首领, 歌手, 首相, 部长, 教练, 玩家.
  - A heading or title line is a plain noun, with no sense and no aspect.
- Names:
  - Use one `:opN` per token, as written. A one-token name is ONE op (帝国大厦, 纽约时报). A multi-token name keeps every token (胡佛 村 → "胡佛" "村").
  - A product, facility or medicine name followed by its generic noun takes the noun into the name:
    - M2 处理器 → (product "M2" "处理器");
    - Mac 电脑 → (product "Mac" "电脑");
    - 连花清瘟 胶囊 → (product "连花清瘟" "胶囊");
    - 竹篙湾 检疫 中心 → one name with three ops.
  - Product names in “ ” have NO quote ops: “ Apple Vision Pro ” → "Apple" "Vision" "Pro".
  - Kept in brackets in the gold:
    - newspapers in 《 》 → "《" "纽约时报" "》";
    - quoted event titles (“ 危险 女人 ” 巡回 演唱会);
    - quoted headlines 「 … 」.
  - TV series, films, books and magazines in 《 》 have no bracket ops.
  - A title token right after a personal name is part of the name: 阿笠 博士 → "阿笠" "博士".
  - Spelling: a token containing · is ONE op. For separate · tokens the gold both kept them as ops and dropped them (詹姆斯 · 巴顿 · 朗埃克 → "詹姆斯" "巴顿" "朗埃克").
  - A pronoun is never a name.
  - Types:
    - TV series and episodes, named concerts → show. Films → work-of-art. Books → book. Video games → game. Devices and models → product.
    - Fictional people → individual-person.
    - Football clubs → sports-organization. Stadiums → sports-facility.
    - Bands → social-group. Brands and tech firms (苹果, 微软, Google, Meta, 英特尔) → company. Newspapers and 维基 新闻 → newspaper. Universities (中大, 城大) → university.
    - 国会, 联邦 国会, 中国 政府, 铸币局 → government-organization with a name ("国会"; "联邦" "国会"; "政府"), plus the country as :mod or :possessor.
    - 圣诞, 元旦 → festival.
    - 欧洲 → continent. 中东 → world-region. 夏威夷 → state.
  - A nationality or origin before a noun is :place on that noun: 美国 歌手 → (歌手 :place (country "美国")).
  - Apposition:
    - 美国 歌手 亚莉安娜 → (individual-person :name … :ARG1-of (identity-91 :ARG2 歌手)).
    - Device X "Name" → (装置 :ARG1-of (identity-91 :ARG2 (product :name …))).
  - Titles:
    - 首相 X → (person :ARG1-of (have-org-role-91 :ARG3 首相)).
    - 铸币局 首席 雕刻师 X → (雕刻师 :name … :ARG1-of (have-rel-role-91 :ARG2 (首席 :possessor org))). Write -91, as the gold does.
  - Kinship: X 的 女儿 Y → (Y :ARG1-of (have-rel-role-91 :ARG2 X :ARG3 女儿)). Simple 他 的 弟兄 → (弟兄 :possessor 他).
  - An abbreviation or translation in brackets → :ARG1-of (identity-91 :ARG2 other name), or leave it out.
- Groups: X 等 人 → (人 :ARG2-of (include-91 :ARG1 (and … (等)))). X 、 Y 等 N → (N :example (and X Y)). 无论 是 A 还是 B → (and :op1 A :op2 B) as the participant.
- Pronouns and demonstratives:
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). The gold also wrote the concept 他 with these attributes. 您 / 你 → :refer-person 2nd.
  - 人们 → a plain node (sNx / 人们). Never write (人 :refer-number plural).
  - 这 / 此 standing for a clause → (thing :refer-number singular).
  - 该 / 此 / 这 / 这种 / 这些 → :mod on the noun.
  - 许多 / 部分 / 大部分 / 一些 / 大量 / 多种 → :quant or :mod (sNx / word).
- Units and numbers:
  - A denomination or amount before a noun goes on the noun itself, with no monetary-quantity: 3 美元 金币 → (金币 :quant 3 :unit (sNx / 美元)); 3 美分 硬币 / 邮票 → :quant 3 :unit 美分; 2.5 美元 金币 → :quant 2.5 :unit 美元.
  - A price or amount standing alone → (monetary-quantity :quant N :unit 美元).
  - 定价 N / 价格 为 N → (product :ARG1-of (have-value-91 :ARG2 (monetary-quantity …))) on the product. Never write a separate 定价 / identity-91 clause.
  - Classifiers are never dropped: 一份 小报 → :quant 1 :unit (sNx / 份); 一种 → :quant 1 :unit 种.
  - Digits → a number. 697 万人 → (人 :quant 6970000).
  - 3 天 → (temporal-quantity :quant 3 :unit 天). 25 年前 → (前 :op1 (temporal-quantity …)).
  - 100% / 百分之 4.6 → (percentage-entity :value …). 16 岁 以下 → :age (以下 :op1 16).
  - Ordinals: 第 5 集 → :ord (ordinal-entity :value 5). 首款 → :mod (sNx / 首款). 二度 → :frequency 2.
  - Ranks: 销量 第六 高 → have-degree-91 :ARG2 高 :ARG3 (ordinal-entity :value 6).
  - Scores: 10 分 为 满分 下 给 6.7 分 → (score-on-scale-91 :ARG1 6.7 :ARG3 10).
  - Bounds: 超过 N → (超过-01 :ARG1 N). 约 100 → :quant (约 :op1 100). 至少 N → (at-least :op1 N).
- Material: 银质 / 铜质 X → (X :material (sNx / 银质)).
- Dates and times:
  - 当晚 / 今日 / 当日 → :temporal (sNx / word).
  - 1854 至 1889 年 → (date-interval :op1 (date-entity :year 1854) :op2 (date-entity :year 1889)).
  - Decades: 1930 年代 → (date-entity :era 1930).
  - 近年 来 → (来 :op1 近年). 自 X 以来 → (以来 :op1 X).
- Modal words:
  - 须 / 必须 → 必须-01 (state).
  - 只能, 无法, 不得不, 要 (must / will), 将 → :mod (sNx / word) on the event. With 无法 add (author :full-negative e).
  - 可 / 能 / 能够 + verb (what a device can do) → usually no node. Put (author :neutral-affirmative V) on the event.
  - 会 ("will") is never a node.
  - 是否 X ，还是 Y → umr-choice. 谁 / 什么 → umr-unknown.
- Frequent constructions:
  - 自杀 攻击 → (攻击-01 :manner 自杀-01). 炸弹 袭击 → (袭击-01 :instrument 炸弹).
  - Media: 电视 节目 → :medium 电视. 透过 X 控制 → :manner or :medium X.
  - Passive 被 / 遭 / 受 / 获 is never a node. 把 is never a node. 请 + imperative → `:mode imperative`.
  - 以 作为 Y / 以 用于 V → :purpose.
  - Victims: 罹难-01, 死亡-01 → :ARG1. 身亡-01 → :ARG0.
- Adverbs become nodes with variables:
  - :mod: 也, 还, 又, 并, 都, 却, 已, 已经, 仍, 仍然, 只, 就, 便, 才, 曾, 甚至, 其中, 原本, 几乎, 更, 均, 则, 成功, 特别, 基本上, 再也.
  - :manner: 亲自, 一同, 纷纷, 秘密, 公开, 陆续, 逐步, 扎实, 自主, 通常.
  - :temporal: 目前, 同时, 最终, 后来, 刚, 正在, 随后, 之后, 其后, 当时, 最近, 最后, 今后, 先.
  - :frequency: 经常, 常, 有时, 每天.
  - 很 / 非常 / 十分 / 极为 / 深 → `:degree intensifier`.
  - 最 + adjective → have-degree-91 :ARG3 (sNx / 最). 更 + adjective → have-degree-91 :ARG3 更.
- Copulas: 是 / 为 / 即 / 系 between two nouns → identity-91 (state). 不是 → identity-91 :polarity -.
- 有:
  - Possession ("has a plan") → have-91 :ARG1 possessor :ARG2 possessum.
  - "A 和 B 有 区别", "X 有 N 个 Y" → (exist-91 :ARG1 X :ARG2 Y).
  - X 与 Y 有 关系 → 有-03. 有 能力 → 有-06.
- Discourse connectives:
  - Contrast:
    - X ，但 Y → but-91 :ARG1 X :ARG2 Y.
    - 但 opening a sentence with one clause → (but-91 :ARG1 clause).
    - 虽然 X ，但 Y → but-91 :ARG1 Y :ARG2 X.
    - 而非 / 而是 → and-but or but-91.
  - Cause:
    - 因为 X ，Y / 因此 → (have-reason-91 :ARG1 Y :ARG2 X).
    - 于是 continuing a story → consecutive.
    - 由于 X 导致 Y → (导致-01 :cause X …) or (X :cause-of Y).
  - Condition: 若 X ，Y → have-condition-91 :ARG1 Y :ARG2 X.
  - Purpose: 为 / 为了 / 以 / 以便 + verb → :purpose.
  - Sequence: news or plot steps → consecutive. Simultaneous or listed facts → and.
  - 除了 / 除开 X 外 → :subtraction X.
- Negation: 不 / 没 / 未 / 并未 / 非 / 无 → `:polarity -` on the event, plus (author :full-negative e).
- Aspect:
  - Single past events → performance. Ongoing (正在) → activity.
  - Customs, general practices and what "usually" happens (彩礼 通常 交还, 新郎 给予 新娘, 习俗 出现 in most regions, 女方 视 条件) → habitual. Recurring work (发行, 报导, 更新 每年) → habitual.
  - Unrealized goals, purposes and planned events → process.
  - Always state: identity-91, have-91, have-mod-91, exist-91, include-91, have-rel-role-91, have-org-role-91, have-degree-91, have-value-91, modal verbs, adjectives used as predicates, 认为, 知道, 喜欢, 感兴趣, 刻有, 搭载, 配有 and other "has / is equipped with" verbs.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for EVERY event node, and (author :full-negative e) for every event with :polarity -.
  - e must be a defined EVENT variable. Never write a triple for a noun, a name, `and` or but-91.
  - 可 / 能 / 可能 / 疑似 → neutral-affirmative. 认为 / 来源 认为 content → partial-affirmative.
- Temporal triples:
  - Past narration: (document-creation-time :before main event) for each sentence's main event. Within a sentence: (main :overlap e), (main :after e) or (main :before e). (A :after B) means B is after A.
  - Present descriptions (what a coin or device looks like or contains, how a custom works) → (present-reference :overlap e), not document-creation-time.
  - Never link an event to itself or to a non-event.
- Coreference:
  - Link repeated mentions of the main entities and events as a CHAIN, each to its previous mention: named people, the product or coin, companies, places and the main event.
  - Use :same-event for a repeated event and :subset-of for a member of a group.
  - Both ends must be defined entity or event nodes, never a name node, never an entity linked to an event, and never the same node.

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
    :aspect performance
    :ARG1 (s1q / 地震-00
        :aspect performance
        :mod (s1r / 逆冲)
        :place (s1j / 近海
            :mod (s1c / county
                :name (s1n / name
                    :op1 "花莲"
                    :op2 "县")
                :part-of (s1k / country
                    :name (s1kn / name
                        :op1 "台湾")))))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod 上午
        :time (s1h / h7m58s09)))

# ::snt 2
# sentence level graph:
(s2root / and
    :op1 (s2s / 显示-01
        :aspect performance
        :ARG0 (s2d / 资料
            :ARG1-of (s2ob / 观测-01
                :aspect performance
                :ARG0 (s2g / government-organization
                    :name (s2gn / name
                        :op1 "中央"
                        :op2 "气象署"))))
        :ARG1 (s2p / 位于-01
            :aspect state
            :ARG0 (s2q / 震中)
            :ARG1 (s2and / and
                :op1 (s2la / 北纬
                    :quant 23.77
                    :unit 度)
                :op2 (s2lo / 东经
                    :quant 121.66
                    :unit 度))))
    :op2 (s2m / 达到-01
        :aspect performance
        :ARG0 (s2mg / 震级
            :mod (s2li / 里氏)
            :possessor (s2ex / 地震-00
                :aspect performance))
        :ARG1 (s2mq / seismic-quantity
            :quant 7.2
            :scale (s2ml / ML)))
    :op3 (s2de / have-mod-91
        :aspect state
        :ARG1 (s2dp / 深度
            :mod 震源)
        :ARG2 (s2dq / distance-quantity
            :quant 15.5
            :unit 千米))
    :op4 (s2ob2 / 观测-01
        :aspect performance
        :ARG0 s2g
        :ARG1 (s2e1 / and
            :op1 (s2e2 / 地震-00
                :aspect performance
                :mod (s2r1 / 烈度
                    :quant 6
                    :mod 强
                    :mod 最大))
            :op2 (s2e3 / 地震-00
                :aspect performance
                :mod (s2r2 / 烈度
                    :mod 麦加利
                    :quant 8
                    :unit 度)))
        :place (s2hp / 和平 村
            :name (s2hn / name
                :op1 "和平"
                :op2 "村")))

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :aspect performance
    :ARG0 (s3tw / 台
        :mod (s3q / 全))
    :ARG1 (s3al / 警报
        :quant 2
        :unit 则
        :mod (s3lv / 级
            :mod 国家))
    :mod (s3co / 共)
    :temporal (s3qi / 期间
        :op1 (s3eq / 地震-00
            :aspect performance))
    :temporal (s3and / and
        :op1 (s3d1 / date-entity
            :dayperiod 上午
            :time (s3h1 / h7m58s18))
        :op2 (s3d2 / date-entity
            :dayperiod 上午
            :time (s3h2 / h7m58s24))))

# ::snt 4
# sentence level graph:
(s4x / 造成-01
    :aspect performance
    :ARG0 (s4e / 地震-00
        :aspect performance
        :mod (s4c / 次
            :mod 该))
    :place (s4t / 台
        :mod 全)
    :ARG1 (s4and / and
        :op1 (s4a / 罹难-01
            :aspect performance
            :ARG0 (s4p1 / person
                :quant 17))
        :op2 (s4b / 受伤-01
            :aspect performance
            :ARG0 (s4p2 / person
                :quant 1155))
        :op3 (s4c2 / 留置-01
            :aspect performance
            :ARG1 (s4p3 / person
                :quant 37))
        :op4 (s4d / 失联-00
            :aspect performance
            :ARG1 (s4p4 / person
                :quant 2))
        :op5 (s4h / 倒塌-01
            :aspect performance
            :ARG0 (s4hs / 房屋
                :quant (s4mo / 多)
                :unit 栋))
        :op6 (s4dm / 损毁-01
            :aspect performance
            :ARG1 (s4rd / 基建
                :example (s4ex / and
                    :op1 (s4r1 / 道路)
                    :op2 (s4r2 / 桥梁)
                    :op3 (s4r3 / 流水线
                        :mod 维生)
                    :op4 (s4r4 / 学校)))))
    :temporal (s4j / 截至
        :op1 (s4dt / date-entity
            :year 2024
            :month 4
            :day 13
            :time (s4tm / h11m45))))

# ::snt 5
# sentence level graph:
(s5r / have-reason-91
    :ARG1 (s5s / 停驶-00
        :aspect performance
        :ARG1 (s5and / and
            :op1 (s5l / railway-line
                :name (s5ln / name
                    :op1 "台铁"
                    :op2 "北回线"))
            :op2 (s5h / 高铁)
            :op3 (s5m / system
                :mod 捷运))
        :manner (s5qm / 全面)
        :mod (s5yd / 一度))
    :ARG2 (s5ap / 适逢-01
        :aspect state
        :ARG0 (s5eq / 地震-00
            :aspect performance)
        :ARG1 (s5pk / 时段
            :mod 高峰
            :mod 通勤)))
    :op2? 

# ::snt 6
# sentence level graph:
(s6c / have-cause-91
    :aspect state
    :ARG1 (s6cl / 封闭-01
        :aspect performance
        :ARG1 (s6and / and
            :op1 (s6r1 / road
                :name (s6n1 / name
                    :op1 "中横公路"))
            :op2 (s6r2 / road
                :name (s6n2 / name
                    :op1 "苏花公路"))
            :op3 (s6r3 / road
                :name (s6n3 / name
                    :op1 "苏花改")))
        :mod (s6j / 均))
    :ARG2 (s6yx / 影响-01
        :aspect performance
        :ARG0 (s6eq / 地震-00
            :aspect performance)
        :ARG1 s6and))

# ::snt 7
# sentence level graph:
(s7root / and
    :op1 (s7p / 发生-01
        :aspect performance
        :ARG1 (s7e / 地震-00
            :aspect performance
            :quant 7
            :unit 次
            :ARG1-of (s7d / 达到-01
                :aspect performance
                :ARG1 (s7m / at-least
                    :op1 (s7q2 / seismic-quantity
                        :quant 7.0))))
        :location (s7tw / country
            :name (s7n / name
                :op1 "台湾"))
        :temporal (s7per / 期间
            :mod 过去
            :op1 (s7tq / temporal-quantity
                :quant 50
                :unit 年)))
    :op2 (s7idn / identity-91
        :aspect state
        :ARG1 (s7e2 / 地震-00
            :aspect performance
            :mod (s7lt / 最近)
            :quant 1
            :unit 次)
        :ARG2 (s7hc / earthquake
            :name (s7hn / name
                :op1 "恒春"
                :op2 "地震")
            :temporal (s7dd / date-entity
                :year 2006)))
    )

# ::snt 8
# sentence level graph:
(s8h / 争议)

# ::snt 9
# sentence level graph:
(s9root / and
    :op1 (s9t / 贴出-01
        :aspect performance
        :ARG0 (s9fu / individual-person
            :name (s9nn / name
                :op1 "傅崐萁")
            :ARG1-of (s9ro / have-org-role-91
                :ARG3 (s9wy / 委员
                    :mod 立法)))
        :ARG1 (s9st / 状况
            :mod (s9zj / 灾情)
            :mod (s9zi / 自家))
        :place (s9fb / cultural-artifact
            :name (s9fbn / name
                :op1 "Facebook"))
        :temporal (s9d / date-entity
            :month 4
            :day 5))
    :op2 (s9rr / have-reason-91
        :aspect performance
        :ARG1 (s9ws2 / 外宿-00
            :aspect performance
            :ARG0 (s9and2 / and
                :op1 s9fu
                :op2 (s9xz / individual-person
                    :name (s9xn / name
                        :op1 "徐榛蔚")
                    :ARG1-of (s9xo / have-org-role-91
                        :ARG3 (s9xl / 县长
                            :mod 花莲))
                    :ARG1-of (have-rel-role-91
                        :ARG2 s9fu
                        :ARG3 (s9ws / 妻子))))
            :mod (s9zh / 只好))
        :ARG2 (s9sc / 散落-01
            :aspect performance
            :ARG1 (s9yd / 地
                :quant 1
                :unit 地
                :mod (s9wp / 物品
                    :mod 屋中))))))

# ::snt 10
# sentence level graph:
(s10root / and
    :op1 (s10bp / 批评-01
        :aspect performance
        :ARG0 (s10w / 网友
            :quant (s10da / 大批))
        :ARG1 (s10and / and
            :op1 (s10q / 收礼-01
                :aspect performance
                :manner (s10sf / 手软))
            :op2 (s10mm / 民脂民膏
                :mod (s10dn / 都
                    :mod (s10sh / 是))))
        :temporal (s10h / 后
            :op1 (s10f / 发布-01
                :aspect performance
                :ARG1 (s10v / 视频))))
    :op2 (s10r / 移除-00
        :aspect performance
        :ARG0 s9fu
        :ARG1 s10v
        :temporal (s10sui / 随后))
    :op3 (s10bz / 表示-01
        :aspect performance
        :ARG0 s9fu
        :ARG1 (s10c / and
            :op1 (s10c1 / 惜福-00
                :aspect performance
                :quote s10bz)
            :op2 (s10c2 / 息灾-00
                :aspect performance
                :quote s10bz)
            :op3 (s10c3 / 造-01
                :aspect performance
                :ARG1 (s10kye / 口业
                    :mod 任何)
                :quote s10bz)
            :op4 (s10c4 / 祸延-00
                :aspect performance
                :ARG1 (s10zs / 子孙)
                :quote s10bz))
        :temporal (s10ac / 访问-01
            :aspect performance
            :ARG0 (s10md / 媒体)
            :ARG1 s9fu
            :temporal (s10dd / date-entity
                :month 4
                :day 6)))
    )

# ::snt 11
# sentence level graph:
(s11root / 宣布-01
    :aspect performance
    :ARG0 (s11ct / person
        :quant 28
        :unit 位
        :ARG2-of (s11inc / include-91
            :ARG1 (s11and / and
                :op1 (s11z / person
                    :name (s11zn / name
                        :op1 "张维倩")
                    :ARG1-of (s11hr / have-org-role-91
                        :ARG3 (s11ch / 总召)))
                :op2 (s11dg / 等))))
    :ARG1 (s11j / 捐出-01
        :aspect performance
        :ARG0 (s11e / 人
            :mod 每)
        :ARG1 (s11x / 薪资
            :quant (s11mq / monetary-quantity
                :quant 2000
                :unit 元)))
    :temporal (s11d / date-entity
        :month 4
        :day 5)
    :mod (s11co / 共)
    :quant (s11tot / monetary-quantity
        :quant 56000
        :unit 元))

# ::snt 12
# sentence level graph:
(s12root / and
    :op1 (s12jx / 进行-01
        :aspect performance
        :ARG0 (s12w / person
            :name (s12wn / name
                :op1 "王如意")
            :ARG1-of (s12wz / have-org-role-91
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12dz / 对比-01
            :aspect performance
            :ARG0 s12w
            :ARG1 (s12and / and
                :op1 (s12jz / 捐-01
                    :aspect performance
                    :ARG0 (s12jg / 议会
                        :mod 金门县)
                    :ARG1 (s12xc / 薪资
                        :mod 所得
                        :mod (s12yr / 一日)))
                :op2 (s12qz / 金额
                    :mod (s12mq2 / monetary-quantity
                        :quant 56000
                        :unit 元))))
        :temporal (s12tmp / 则))
    :op2 (s12cc / 称-02
        :aspect performance
        :ARG0 s12w
        :ARG1 (s12ex / have-mod-91
            :aspect state
            :ARG1 s12qz
            :ARG2 (s12dg / have-degree-92
                :ARG1 (s12lp / 离谱
                    :aspect state)
                :ARG2 s12lp
                :ARG3 (s12tai / 太))
            :quote s12cc))
    :op3 (s12zh / 质疑-01
        :aspect performance
        :ARG0 (s12gm / 公众)
        :ARG1 (s12id / identity-91
            :aspect state
            :ARG1 s12fy
            :ARG2 (s12bl / 勒索-01
                :mod 道德))
        :temporal (s12qq / 其后))
    :op4 (s12yy / 引用-01
        :aspect performance
        :ARG0 (s12wm / 网民)
        :ARG1 (s12py / 批评-01
            :aspect performance
            :ARG0 s12wm
            :ARG1 (s12kw / 言论
                :ARG1-of (s12wkw / 认为-02
                    :ARG1 s12kw))
            :topic (s12kz / person
                :name (s12kzn / name
                    :op1 "柯文哲")
                :ARG1-of (have-org-role-91
                    :ARG3 (s12ch / 主席)
                    :ARG2 (s12tmp2 / 民众党)))))
    )

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :aspect performance
    :ARG0 (s13p / person
        :name (s13pn / name
            :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13cc / and
        :op1 (s13m / 有 ...)
    )
    )

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s3d1)
               (s3d1 :overlap s3f)
               (document-creation-time :before s4dt)
               (s4dt :overlap s4x)
               (s1f :after s3f)
               (s3f :after s4x))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s2s)
            (author :full-affirmative s2m)
            (author :full-affirmative s3f)
            (author :full-affirmative s4x)
            (author :full-affirmative s5r)
            (author :full-affirmative s6c)
            (author :full-affirmative s7p)
            (author :full-affirmative s9t)
            (author :full-affirmative s10bp)
            (author :full-affirmative s11root)
            (author :full-affirmative s12jx))
    :coref ((s1q :same-event s2ex)
            (s1q :same-event s3eq)
            (s1q :same-event s4e)
            (s1q :same-event s5eq)
            (s1q :same-event s6eq)
            (s1f :same-event s7p)
            (s9fu :same-entity s10v)
            (s9fu :same-entity s12w)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1e / earthquake
    :aspect performance
    :mod (s1r / 逆冲)
    :mod (s1s / 近海)
    :place (s1h / county
        :name (s1n / name :op1 "台湾" :op2 "花莲" :op3 "县"))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :time (s1tm / h07m58s09)))

# ::snt 2
# sentence level graph:
(s2s / 显示-01
    :aspect performance
    :ARG0 (s2d / 资料
        :mod (s2o / 观测-01
            :ARG0 (s2org / government-organization
                :name (s2on / name :op1 "中央" :op2 "气象署"))))
    :ARG1 (s2and / and
        :op1 (s2e / 位于-01
            :aspect state
            :ARG0 (s2q / 震中)
            :ARG1 (s2ll / and
                :op1 (s2la / angle-quantity
                    :quant 23.77
                    :unit (s2u / 度)
                    :mod (s2nb / 北纬))
                :op2 (s2lo / angle-quantity
                    :quant 121.66
                    :unit (s2u2 / 度)
                    :mod (s2db / 东经))))
        :op2 (s2r / 达到-01
            :aspect performance
            :ARG0 (s2mag / 震级
                :mod (s2li / 里氏)
                :possessor (s2eq / earthquake :aspect performance))
            :ARG1 (s2ml / numerical-quantity
                :quant 7.2
                :unit (s2ju / 级)
                :mod (s2mlt / ML)))
        :op3 (s2dp / have-mod-91
            :aspect state
            :ARG1 (s2zy / 震源)
            :ARG2 (s2dq / distance-quantity
                :quant 15.5
                :unit (s2qian / 千米)
                :mod (s2dd / 深度)))
        :op4 (s2ob2 / 观测-01
            :aspect performance
            :ARG1 (s2and2 / and
                :op1 (s2eq1 / earthquake
                    :aspect performance
                    :mod (s2lv1 / 烈度
                        :mod (s2mx / 最大)
                        :quant 6))
                :op2 (s2eq2 / earthquake
                    :aspect performance
                    :mod (s2mj / 麦加利)
                    :mod (s2lv2 / 烈度
                        :quant 8
                        :unit (s2du / 度)))))))

# ::snt 3
# sentence level graph:
(s3fb / 发布-01
    :aspect performance
    :ARG0 (s3p / 台湾
        :mod (s3q / 全))
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3l / 则)
        :mod (s3jc / 级
            :mod (s3gj / 国家)))
    :mod (s3gg / 共)
    :temporal (s3qi / 期间
        :op1 (s3eq / earthquake :aspect performance))
    :temporal (s3and / and
        :op1 (s3t1 / date-entity :time (s3h1 / h07m58s18))
        :op2 (s3t2 / date-entity :time (s3h2 / h07m58s24))))

# ::snt 4
# sentence level graph:
(s4root / and
    :op1 (s4c / 造成-01
        :aspect performance
        :ARG0 (s4e / earthquake
            :aspect performance
            :mod (s4ge / 该))
        :ARG1 (s4and / and
            :op1 (s4r1 / 罹难-01
                :aspect performance
                :ARG1 (s4p1 / person :quant 17))
            :op2 (s4r2 / 受伤-01
                :aspect performance
                :ARG1 (s4p2 / person :quant 1155))
            :op3 (s4r3 / 留置-01
                :aspect performance
                :ARG1 (s4p3 / person :quant 37))
            :op4 (s4r4 / 失联-00
                :aspect performance
                :ARG1 (s4p4 / person :quant 2))
            :op5 (s4r5 / 倒塌-01
                :aspect performance
                :ARG1 (s4h / 房屋
                    :quant (s4q / 多)
                    :unit (s4u / 栋)))
            :op6 (s4r6 / 半倒-00
                :aspect performance
                :ARG1 s4h)
            :op7 (s4r7 / 损毁-01
                :aspect performance
                :ARG1 (s4inf / 基建
                    :example (s4ex / and
                        :op1 (s4rd / 道路)
                        :op2 (s4br / 桥梁)
                        :op3 (s4ls / 流水线
                            :mod (s4wz / 维生))
                        :op4 (s4sch / school)))
                :mod (s4dg / 程度
                    :mod (s4bt / 不同))))
        :temporal (s4tj / 截至
            :op1 (s4d / date-entity
                :year 2024
                :month 4
                :day 13
                :time (s4tm / h11m45)))))
    :op2 (s4ser / have-degree-91
        :aspect state
        :mod (s4qz / 其中)
        :ARG1 (s4dis / 灾情
            :place (s4east / 东部
                :part-of (s4tw / 台湾)))
        :ARG2 (s4sv / 严重)
        :ARG3 (s4mo / 最)))

# ::snt 5
# sentence level graph:
(s5root / and
    :op1 (s5t / 停驶-00
        :aspect performance
        :mod (s5ad / 另外)
        :mod (s5yd / 一度)
        :manner (s5qm / 全面)
        :temporal (s5ap / 适逢-00
            :aspect state
            :ARG0 (s5eq / earthquake :aspect performance)
            :ARG1 (s5ph / 时段
                :mod (s5pk / 高峰)
                :mod (s5tc / 通勤)))
        :ARG1 (s5and / and
            :op1 (s5r / railway-line
                :name (s5rn / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5hsr / 高铁)
            :op3 (s5mrt / 系统
                :mod (s5jt / 捷运)
                :quant (s5ge / 各))))
    :op2 (s5q / 启动-01
        :aspect performance
        :temporal (s5hx / 后续)
        :ARG0 (s5bz / 业者
            :mod (s5kc / 客运)
            :quant (s5dj / 多)
            :unit (s5jia / 家))
        :ARG1 (s5jb / 接驳-00
            :aspect process
            :mod (s5ll / 临时)
            :purpose (s5sy / 疏运-00
                :aspect process
                :ARG1 (s5rq / 人潮
                    :mod (s5tq / 通勤))))))

# ::snt 6
# sentence level graph:
(s6cl / 封闭-01
    :aspect performance
    :mod (s6jun / 均)
    :ARG1 (s6and / and
        :op1 (s6r1 / road
            :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road
            :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road
            :name (s6n3 / name :op1 "苏花改")))
    :cause (s6in / 影响-01
        :aspect performance
        :ARG0 (s6e / earthquake :aspect performance)
        :ARG1 s6and))

# ::snt 7
# sentence level graph:
(s7root / and
    :op1 (s7ex / earthquake
        :aspect performance
        :quant 7
        :unit (s7u / 次)
        :mod (s7gg / 共)
        :temporal (s7pq / 间
            :op1 (s7tq / temporal-quantity
                :quant 50
                :unit (s7y / 年)
                :mod (s7pa / 过去)))
        :place (s7tw / 台湾)
        :ARG1-of (s7d / 达-01
            :aspect state
            :ARG0 (s7gm / 规模)
            :ARG1 (s7m / at-least
                :op1 (s7n / numerical-quantity :quant 7.0))))
    :op2 (s7id / identity-91
        :aspect state
        :ARG1 (s7e2 / earthquake
            :aspect performance
            :mod (s7rec / 最近)
            :quant 1
            :unit (s7ci / 次)
            :ARG1-of (s7d2 / 达-01
                :aspect state
                :ARG0 (s7gm2 / 震级)
                :ARG1 (s7m2 / at-least
                    :op1 (s7n2 / numerical-quantity :quant 7.0))))
        :ARG2 (s7e3 / earthquake
            :aspect performance
            :mod (s7hc / 恒春)
            :temporal (s7d3 / date-entity :year 2006))))

# ::snt 8
# sentence level graph:
(s8d / 争议)

# ::snt 9
# sentence level graph:
(s9root / and
    :op1 (s9tie / 贴-01
        :aspect performance
        :ARG0 (s9f / individual-person
            :name (s9fn / name :op1 "傅崐萁")
            :mod (s9kmt / political-party
                :name (s9kn / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9lw / have-org-role-92
                :aspect state
                :ARG2 (s9lg / government-organization
                    :mod (s9lf / 立法)
                    :mod (s9hl / county
                        :name (s9hln / name :op1 "花莲" :op2 "县")))
                :ARG3 (s9wy / 委员)))
        :ARG1 (s9sg / 状况
            :mod (s9zq / 灾情)
            :possessor s9f)
        :direction (s9out / 出)
        :temporal (s9d / date-entity :month 4 :day 5)
        :medium (s9fb / cultural-artifact
            :name (s9fbn / name :op1 "Facebook")))
    :op2 (s9sc / 散落-01
        :aspect performance
        :ARG0 (s9wp / 物品
            :place (s9wz / 屋中))
        :ARG1 (s9di / 地
            :quant 1))
    :op3 (s9wo / 外宿-00
        :aspect performance
        :ARG0 s9f
        :mod (s9ho / 只好)
        :companion (s9wf / individual-person
            :name (s9wn / name :op1 "徐榛蔚")
            :ARG2-of (s9rl / have-rel-role-92
                :ARG1 s9f
                :ARG4 (s9wv / 妻子))
            :ARG1-of (s9hor / have-org-role-92
                :ARG2 (s9hl2 / county
                    :name (s9hln2 / name :op1 "花莲" :op2 "县长"))
                :ARG3 (s9xz / 花莲县长)))))

# ::snt 10
# sentence level graph:
(s10root / consecutive
    :op1 (s10hou / 后
        :op1 (s10fb / 发布-01
            :aspect performance
            :ARG1 (s10v / 视频)))
    :op2 (s10c / 批评-02
        :aspect performance
        :ARG0 (s10w / 网友
            :quant (s10da / 大批))
        :ARG1 (s10fu / individual-person
            :name (s10fn / name :op1 "傅崐萁"))
        :ARG2 (s10and / and
            :op1 (s10r1 / 收礼-01
                :aspect performance
                :ARG0 s10fu)
            :op2 (s10r2 / identity-91
                :aspect state
                :ARG1 (s10mo / 钱)
                :ARG2 (s10mn / 民脂民膏)))
        :mod (s10deng / 等))
    :op3 (s10rm / 移除-00
        :aspect performance
        :ARG0 s10fu
        :ARG1 s10v
        :temporal (s10sh / 随后))
    :op4 (s10ac / 接受-01
        :aspect performance
        :ARG0 s10fu
        :ARG1 (s10v2 / 访问-01
            :aspect performance
            :ARG0 (s10med / 媒体)
            :ARG1 s10fu)
        :mod (s10bing / 并)
        :temporal (s10d6 / date-entity :day 6))
    :op5 (s10rep / 表示-01
        :aspect performance
        :ARG0 s10fu
        :temporal s10ac
        :ARG1 (s10qc / and
            :op1 (s10xf / 惜福-00
                :aspect state
                :ARG0 (s10we / person :refer-person 1st :refer-number plural)
                :temporal (s10zg / 以来
                    :op1 (s10gu / 自古))
                :quote s10rep)
            :op2 (s10xz / 息灾-00
                :aspect process
                :ARG0 s10we
                :quote s10rep)
            :op3 (s10zk / 造-01
                :aspect process
                :ARG0 s10we
                :ARG1 (s10kye / 口业)
                :quote s10rep)
            :op4 (s10hy / 祸延-00
                :aspect process
                :ARG0 s10kye
                :ARG1 (s10zi / 子孙)
                :quote s10rep)))))

# ::snt 11
# sentence level graph:
(s11yb / 宣布-01
    :aspect performance
    :ARG0 (s11mem / person
        :quant 28
        :unit (s11wei / 位)
        :mod (s11yy / 议员)
        :ARG2-of (s11inc / include-91
            :ARG1 (s11and / and
                :op1 (s11zw / individual-person
                    :name (s11zwn / name :op1 "张维倩")
                    :ARG1-of (s11lw / have-org-role-92
                        :aspect state
                        :ARG2 (s11dx / political-party
                            :name (s11dxn / name :op1 "民主" :op2 "进步" :op3 "党"))
                        :ARG3 (s11zh / 总召)))
                :op2 (s11deng / 等))))
    :ARG1 (s11quo / 捐出-01
        :aspect performance
        :ARG0 s11mem
        :ARG1 (s11mq / monetary-quantity
            :quant 2000
            :unit (s11yuan / 元)
            :mod (s11xz / 薪资))
        :mod (s11mr / 每人)
        :mod (s11tot / monetary-quantity
            :quant 56000
            :unit (s11yuan2 / 元)
            :mod (s11gg / 共)))
    :temporal (s11d / date-entity :month 4 :day 5))

# ::snt 12
# sentence level graph:
(s12root / and
    :op1 (s12c / 称-02
        :aspect performance
        :ARG0 (s12wr / individual-person
            :name (s12wrn / name :op1 "王如意")
            :ARG1-of (s12hw / have-org-role-92
                :aspect state
                :ARG2 (s12bg / organization
                    :mod (s12gh / 国会)
                    :possessor (s12zq / individual-person
                        :name (s12zqn / name :op1 "张启楷")
                        :mod (s12tw2 / political-party
                            :name (s12tw2n / name :op1 "台湾" :op2 "民众" :op3 "党"))
                        :ARG1-of (s12lw2 / have-org-role-92
                            :aspect state
                            :ARG2 (s12lg2 / government-organization
                                :mod (s12lf2 / 立法))
                            :ARG3 (s12wy2 / 委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12hm / have-mod-91
            :aspect state
            :quote s12c
            :ARG1 (s12je / 金额
                :mod (s12mq / monetary-quantity
                    :quant 56000
                    :unit (s12yuan / 元)))
            :ARG2 (s12lp / 离谱
                :ARG1-of (s12hd / have-degree-91
                    :ARG3 (s12tai / 太)))))
    :op2 (s12jdb / 进行-01
        :aspect performance
        :ARG0 s12wr
        :ARG1 (s12dbi / 对比-01
            :aspect performance
            :ARG0 s12wr
            :ARG1 (s12jmd / 捐-01
                :aspect performance
                :ARG0 (s12zy / 职员
                    :mod (s12qt / 全体)
                    :part-of (s12jy / 议会
                        :mod (s12jm / county
                            :name (s12jmn / name :op1 "金门县"))))
                :ARG1 (s12xc / 薪资
                    :quant 1
                    :unit (s12rj / 日)
                    :mod (s12sd / 所得)))))
    :op3 (s12bj / 质疑-01
        :aspect performance
        :ARG0 (s12pub / 公众)
        :ARG1 (s12fy / 发言
            :ARG0 s12wr)
        :ARG2 (s12dl / 勒索-01
            :aspect performance
            :mod (s12dd / 道德))
        :temporal (s12hou / 后
            :op1 s12c))
    :op4 (s12yy / 引用-01
        :aspect performance
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12kw / individual-person
                :name (s12kwn / name :op1 "柯文哲")
                :ARG1-of (s12kh / have-org-role-92
                    :aspect state
                    :ARG2 s12tw2
                    :ARG3 (s12zx / 主席)))
            :temporal (s12rn / 任内
                :op1 (s12tbm / 台北市长))))
    :op5 (s12pi / 批评-01
        :aspect performance
        :ARG0 s12wm
        :ARG1 (s12nc / and
            :op1 (s12dis / 讨厌-01
                :aspect state
                :ARG0 s12kw
                :ARG1 (s12yd / 遇到-01
                    :aspect process
                    :ARG1 (s12dz / 灾难
                        :example (s12dz2 / earthquake))))
            :op2 (s12jj / 捐-01
                :aspect process
                :ARG0 s12kw
                :ARG1 (s12sal / 薪水
                    :quant 1
                    :unit (s12yue / 月)))
            :op3 (s12tan / 贪污-01
                :aspect state
                :polarity -
                :ARG0 s12kw)
            :op4 (s12qian / have-91
                :aspect state
                :mode interrogative
                :ARG1 s12kw
                :ARG2 (s12qq / 钱
                    :mod (s12duo / 多))))))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :aspect performance
    :ARG0 (s13zq / individual-person
        :name (s13zqn / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13and / and
        :op1 (s13a / identity-91
            :aspect state
            :quote s13c
            :ARG1 (s13jb / 捐-01
                :aspect process
                :ARG0 (s13mg / person
                    :mod (s13mei / 每个))
                :ARG1 (s13ds / umr-unknown))
            :ARG2 (s13xy / 心意
                :quant 1
                :unit (s13fen / 份)))
        :op2 (s13wt / have-mod-91
            :aspect state
            :polarity -
            :quote s13c
            :ARG1 (s13wt2 / 问题)
            :ARG2 (s13dq / 多少))
        :op3 (s13yx / 一心-00
            :aspect state
            :quote s13c
            :ARG1 (s13ta / person
                :refer-person incl
                :refer-number plural
                :mod (s13tw / 台湾)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1e)
               (s1d :overlap s3fb)
               (document-creation-time :before s2s)
               (document-creation-time :before s4d)
               (s4d :overlap s4c)
               (document-creation-time :before s5t)
               (document-creation-time :before s6cl)
               (document-creation-time :before s9d)
               (s9d :overlap s9tie)
               (s9tie :after s10fb)
               (document-creation-time :before s10d6)
               (s10d6 :overlap s10ac)
               (document-creation-time :before s11d)
               (s11d :overlap s11yb)
               (document-creation-time :before s12c)
               (document-creation-time :overlap s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s2s)
            (author :full-affirmative s2e)
            (author :full-affirmative s2r)
            (author :full-affirmative s2dp)
            (author :full-affirmative s2ob2)
            (author :full-affirmative s3fb)
            (author :full-affirmative s3eq)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r1)
            (author :full-affirmative s4r2)
            (author :full-affirmative s4r3)
            (author :full-affirmative s4r4)
            (author :full-affirmative s4r5)
            (author :full-affirmative s4r6)
            (author :full-affirmative s4r7)
            (author :full-affirmative s4ser)
            (author :full-affirmative s5t)
            (author :full-affirmative s5q)
            (author :full-affirmative s6cl)
            (author :full-affirmative s6in)
            (author :full-affirmative s7ex)
            (author :full-affirmative s7id)
            (author :full-affirmative s9tie)
            (author :full-affirmative s9sc)
            (author :full-affirmative s9wo)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10c)
            (author :full-affirmative s10rm)
            (author :full-affirmative s10ac)
            (author :full-affirmative s10rep)
            (s10fu :full-affirmative s10xf)
            (s10fu :full-affirmative s10xz)
            (s10fu :full-affirmative s10zk)
            (s10fu :full-affirmative s10hy)
            (author :full-affirmative s11yb)
            (author :full-affirmative s11quo)
            (author :full-affirmative s12c)
            (s12wr :full-affirmative s12hm)
            (author :full-affirmative s12jdb)
            (author :full-affirmative s12bj)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12pi)
            (author :full-negative s12tan)
            (author :full-affirmative s13c)
            (s13zq :full-affirmative s13a)
            (author :full-negative s13wt))
    :coref ((s1e :same-event s3eq)
            (s3eq :same-event s4e)
            (s4e :same-event s5eq)
            (s5eq :same-event s6e)
            (s9f :same-entity s10fu)
            (s12zq :same-entity s13zq)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG1 地震-00; 地震-00; 地震-00 :aspect performance; 地震-00 :mod 逆冲; 地震-00 :place 近海; 近海 :mod county; name :op1 "花莲"; name :op2 "县"; country :part county; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午 ... (2 more)
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and; and :op1 显示-01; 显示-01; 显示-01 :ARG0 资料; 资料; 资料 :mod 观测; 观测; 观测 :possessor government-organization; government-organization; government-organization :name name; name; name :op1 "中央"; name :op2 "气象署"; 显示-01 :ARG1 and ... (95 more)
  you have, the gold does not: empty
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 则; 警报 :mod 国家级; 国家级; 期间 :op1 地震; 地震; 发布-01 :time and
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 警报 :mod 级; 级; 级 :mod 国家; 发布-01 :mod 共; 共; 期间 :op1 地震-00; 地震-00; 地震-00 :aspect performance; 发布-01 :temporal and; date-entity :dayperiod 上午 ... (1 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 人; 人 :quant 17; 受伤-01 :ARG1 人; 人; 人 :quant 1155 ... (42 more)
  you have, the gold does not: 造成-01 :ARG0 地震-00; 地震-00; 地震-00 :aspect performance; 地震-00 :mod 次; 次; 次 :mod 该; 造成-01 :place 台; 台; 台 :mod 全; 罹难-01 :ARG0 person; person; person :quant 17; 受伤-01 :ARG0 person; person ... (21 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op3 系统; 系统; 系统 :mod 捷运; 捷运; 系统 :mod 各; 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01 ... (37 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 停驶-00; 停驶-00; 停驶-00 :aspect performance; 停驶-00 :ARG1 and; and :op3 system; system; system :mod 捷运; 停驶-00 :manner 全面; 停驶-00 :mod 一度; have-reason-91 :ARG2 适逢-01; 适逢-01 :aspect state; 适逢-01 :ARG0 地震-00; 地震-00 ... (2 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :cause 影响-01; 影响-01 :ARG0 地震; 地震
  you have, the gold does not: have-cause-91; have-cause-91 :aspect state; have-cause-91 :ARG1 封闭-01; have-cause-91 :ARG2 影响-01; 影响-01 :ARG0 地震-00; 地震-00; 地震-00 :aspect performance; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间 ... (13 more)
  you have, the gold does not: 发生-01 :ARG1 地震-00; 地震-00; 地震-00 :aspect performance; 地震-00 :quant 7; 地震-00 :unit 次; 达到-01 :ARG1 地震-00; 达到-01; 达到-01 :aspect performance; 达到-01 :ARG1 at-least; at-least; at-least :op1 seismic-quantity; 发生-01 :location country; country; country :name name ... (13 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; county; county :name name; name :op1 "花莲"; 立法; have-org-role-91 :aspect state; 贴出-01 :place platform ... (25 more)
  you have, the gold does not: have-org-role-91 :ARG3 委员; 状况 :mod 自家; 自家; 贴出-01 :place cultural-artifact; cultural-artifact; cultural-artifact :name name; 贴出-01 :temporal date-entity; and :op2 have-reason-91; have-reason-91; have-reason-91 :aspect performance; have-reason-91 :ARG1 外宿-00; 外宿-00; 外宿-00 :aspect performance; 外宿-00 :ARG0 and ... (19 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; and :op2 identity-91; identity-91 ... (58 more)
  you have, the gold does not: and :op1 批评-01; 网友 :quant 大批; 大批; 收礼-01 :manner 手软; and :op2 民脂民膏; 民脂民膏 :mod 都; 都 :mod 是; 是; and :op2 移除-00; 移除-00; 移除-00 :aspect performance; 移除-00 :ARG0 s9fu; 移除-00 :ARG1 视频; 移除-00 :temporal 随后 ... (25 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员; 议员 :quant 28; 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name; name :op1 "民主" ... (24 more)
  you have, the gold does not: 宣布-01 :ARG0 person; person :quant 28; person :unit 位; include-91 :ARG2 person; include-91; include-91 :ARG1 and; and; and :op1 person; person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 总召; and :op2 等; 等 ... (17 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "台湾"; name :op2 "民众"; name :op3 "党" ... (117 more)
  you have, the gold does not: and :op1 进行-01; 进行-01 :aspect performance; 进行-01 :ARG0 person; s12have-org-role-91 :ARG1 person; s12have-org-role-91; s12have-org-role-91 :ARG3 主任; 主任; 进行-01 :ARG1 对比-01; 对比-01; 对比-01 :aspect performance; 对比-01 :ARG0 person; 对比-01 :ARG1 and; and :op1 捐-01; 捐-01 :ARG0 议会 ... (51 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02; 称-02 :ARG0 person; person; person :name name; name; name :op1 "张启楷"; person :mod 本人; 本人; 称-02 :ARG1 and; and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 ... (34 more)
  you have, the gold does not: empty
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 达到-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 倒塌-01(s4)) ... (93 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (author :full-affirmative 地震-00(s1)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 发布-01(s3)); (发生-01(s1) :after 发布-01(s3)); (地震-00(s1) :same-event 地震-00(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (发布-01(s3) :after 造成-01(s4)); (地震-00(s1) :same-event 地震-00(s4)); (author :full-affirmative have-reason-91(s5)); (地震-00(s1) :same-event 地震-00(s5)); (author :full-affirmative have-cause-91(s6)); (地震-00(s1) :same-event 地震-00(s6)); (发生-01(s1) :same-event 发生-01(s7)); (individual-person(s9) :same-entity 视频(s10)); (individual-person(s9) :same-entity person(s12))

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01; 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; county :part 近海; 发生-01 :aspect performance; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: earthquake; earthquake :aspect performance; earthquake :mod 逆冲; earthquake :mod 近海; earthquake :place county; earthquake :temporal date-entity; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (60 more)
  you have, the gold does not: 显示-01 :aspect performance; 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; and :op1 位于-01; 位于-01; 位于-01 :aspect state; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 angle-quantity; angle-quantity; angle-quantity :quant 23.77; angle-quantity :unit 度; angle-quantity :mod 北纬 ... (38 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 期间 :op1 地震; 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24 ... (1 more)
  you have, the gold does not: 发布-01 :ARG0 台湾; 台湾; 台湾 :mod 全; 全; 警报 :mod 级; 级; 级 :mod 国家; 国家; 发布-01 :mod 共; 共; 期间 :op1 earthquake; earthquake; earthquake :aspect performance; 发布-01 :temporal and ... (4 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 人; 人 :quant 17; 受伤-01 :ARG1 人; 人; 人 :quant 1155 ... (37 more)
  you have, the gold does not: and :op1 造成-01; 造成-01 :ARG0 earthquake; earthquake; earthquake :aspect performance; earthquake :mod 该; 该; 罹难-01 :ARG1 person; person; person :quant 17; 受伤-01 :ARG1 person; person; person :quant 1155; 留置-01 :ARG1 person; person ... (24 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; 系统 :mod 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮 ... (19 more)
  you have, the gold does not: and :op1 停驶-00; 停驶-00; 停驶-00 :aspect performance; 停驶-00 :mod 另外; 另外; 停驶-00 :mod 一度; 停驶-00 :manner 全面; 停驶-00 :temporal 适逢-00; 适逢-00; 适逢-00 :aspect state; 适逢-00 :ARG0 earthquake; earthquake; earthquake :aspect performance; 适逢-00 :ARG1 时段 ... (16 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 影响-01 :ARG0 地震; 地震
  you have, the gold does not: 影响-01 :ARG0 earthquake; earthquake; earthquake :aspect performance; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: and :op1 发生-01; 发生-01; 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :aspect performance; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7 ... (22 more)
  you have, the gold does not: and :op1 earthquake; earthquake :aspect performance; earthquake :quant 7; earthquake :unit 次; earthquake :mod 共; 共; earthquake :temporal 间; 间; 间 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 年; 年; temporal-quantity :mod 过去 ... (33 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; have-org-role-91 :aspect state; 贴出-01 :ARG1 状况 ... (28 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :aspect performance; 贴-01 :ARG0 individual-person; individual-person :mod political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :aspect state; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :mod 立法; government-organization :mod county ... (39 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; identity-91 :mod 都; 都; 批评-01 :aspect performance ... (46 more)
  you have, the gold does not: consecutive :op1 后; consecutive :op2 批评-02; 批评-02; 批评-02 :aspect performance; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 individual-person; 批评-02 :ARG2 and; identity-91 :aspect state; identity-91 :ARG1 钱; 钱; 批评-02 :mod 等; 等 ... (36 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :quant 28; 议员 :example person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name ... (17 more)
  you have, the gold does not: 宣布-01 :ARG0 person; person :quant 28; person :unit 位; 位; person :mod 议员; include-91 :ARG2 person; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92 ... (23 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization ... (84 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :aspect state; have-org-role-92 :ARG2 organization; organization; organization :mod 国会; 国会; organization :possessor individual-person; individual-person :mod political-party; political-party; political-party :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92 ... (87 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼; 节骨眼; 节骨眼 :op1 救灾; 救灾 ... (10 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :aspect state; identity-91 :quote 称-02; identity-91 :ARG1 捐-01; 捐-01 :aspect process; person :mod 每个; 每个; 捐-01 :ARG1 umr-unknown; umr-unknown ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)) ... (73 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap earthquake(s1)); (author :full-affirmative earthquake(s1)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative have-mod-91(s2)); (author :full-affirmative 观测-01(s2)); (date-entity(s1) :overlap 发布-01(s3)); (author :full-affirmative earthquake(s3)); (earthquake(s1) :same-event earthquake(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)); (earthquake(s3) :same-event earthquake(s4)); (document-creation-time :before 停驶-00(s5)); (author :full-affirmative 停驶-00(s5)); (earthquake(s4) :same-event earthquake(s5)); (earthquake(s5) :same-event earthquake(s6)); (author :full-affirmative earthquake(s7)); (document-creation-time :before date-entity(s9)); (date-entity(s9) :overlap 贴-01(s9)); (author :full-affirmative 贴-01(s9)); (author :full-affirmative 外宿-00(s9)); (贴-01(s9) :after 发布-01(s10)); (document-creation-time :before date-entity(s10)); (date-entity(s10) :overlap 接受-01(s10)); (author :full-affirmative 批评-02(s10)); (author :full-affirmative 移除-00(s10)) ... (14 more)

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
(s1x / and
    :op1 (s1a / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name
                :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1o / religious-organization
                    :name (s1on / name
                        :op1 "天主教"))
                :ARG3 (s1jz / 教宗)
                :aspect state))
        :ARG1 (s1b / 祝福-01
            :ARG0 (s1sh / 神父)
            :ARG1 (s1c / 伴侣
                :mod (s1t / 同性)
                :ARG1-of (s1j / 结合-02
                    :aspect performance))
            :aspect performance)
        :aspect performance)
    :op2 (s1r / 受到-01
        :ARG0 s1c
        :ARG1 (s1k / 考究
            :mod (s1kd / 道德))
        :temporal (s1ren / 认为-01
            :ARG1 (s1hd / 获得-01
                :ARG0 s1c
                :ARG1 (s1en / and
                    :op1 (s1en2 / 恩典
                        :mod (s1sd / 上帝))
                    :op2 (s1ci / 慈爱))
                :aspect performance)
            :aspect state)
        :polarity -
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / and
    :op1 (s2a / 重申-01
        :ARG0 (s2p / individual-person
            :name (s2n / name
                :op1 "方济各"))
        :ARG1 (s2i / identity-91
            :ARG1 (s2m / 婚姻)
            :ARG2 (s2bj / and
                :op1 (s2nan / 男
                    :quant 1)
                :op2 (s2nv / 女
                    :quant 1))
            :aspect state)
        :aspect performance)
    :op2 (s2j / 进行-01
        :ARG1 (s2zf / 仪式
            :manner (s2zh / 祝福-01
                :aspect performance))
        :polarity -
        :temporal (s2tg / 同时)
        :aspect performance)
    :op3 (s2c / 出现-01
        :ARG1 (s2fs / and
            :op1 (s2fs1 / 服饰
                :mod (s2hh / 婚礼))
            :op2 (s2sh / 手势))
        :polarity -
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name
                :op1 "方济各"))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3sh / 神父)
            :ARG2 (s3b / 祝福-01
                :ARG0 s3sh
                :ARG1 (s3c / 伴侣
                    :mod (s3t / 同性))
                :place (s3q / 情况
                    :quant (s3sm / 某些))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s3z / 具有-01
        :ARG0 (s3zh / thing
            :refer-number singular)
        :ARG1 (s3yi / 意义
            :mod (s3zy / 重要))
        :other-role (s3sq / 社区
            :mod (s3t2 / 同性恋)
            :part-of (s3ch / 天主教会
                :mod (s3rm / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4v / country
        :name (s4vn / name
            :op1 "梵蒂冈"))
    :ARG1 (s4and / and
        :op1 (s4b / but-91
            :ARG1 (s4y / 允许-01
                :ARG1 (s4sh / 神父)
                :ARG2 (s4j / 祝福-01
                    :ARG0 s4sh
                    :ARG1 (s4cp / and
                        :op1 (s4c1 / 伴侣
                            :mod (s4t1 / 同性))
                        :op2 (s4c2 / 伴侣
                            :mod (s4ft / 传统
                                :polarity -)))
                    :place (s4q / 情况
                        :quant (s4sm / 某些))
                    :aspect performance)
                :aspect performance
                :quote s4x)
            :ARG2 (s4c / 成为-01
                :ARG0 (s4zh / thing
                    :refer-number singular)
                :ARG1 (s4bf / 部分
                    :part-of (s4ry / 仪式
                        :mod (s4jt / 教堂
                            :mod (s4zh2 / 正式))))
                :polarity -
                :aspect state
                :quote s4x))
        :op2 (s4lx / 联系-01
            :ARG0 s4zh
            :ARG1 (s4or / or
                :op1 (s4mj / 结合
                    :mod (s4min / 民事))
                :op2 (s4hl / 婚礼))
            :polarity -
            :aspect performance
            :quote s4x))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5x / and
    :op1 (s5a / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name
                :op1 "方济各"))
        :ARG1 (s5f / 文件
            :quant 1
            :unit (s5fe / 份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5vg / country
                    :name (s5vn / name
                        :op1 "梵蒂冈"))))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5b / 宣布-01
        :ARG0 s5p
        :ARG1 (s5bh / 变化
            :mod (s5zh / 这))
        :aspect performance)
    :op3 (s5c / and
        :op1 (s5zu / 阻止-01
            :ARG0 (s5rm / person
                :refer-number plural)
            :ARG1 (s5jc / 接触-01
                :ARG0 (s5jh / 教会)
                :ARG1 (s5ren / 人
                    :ARG0-of (s5sq / 寻求-01
                        :ARG1 (s5bz / 帮助-01
                            :ARG0 (s5sd / 上帝))
                        :instrument (s5jb / 祝福-01
                            :mod (s5jd / 简单)
                            :aspect performance)))
                :place (s5qs / 情况
                    :quant (s5gz / 各种))
                :aspect performance)
            :polarity -
            :quote s5b
            :aspect performance)
        :op2 (s5yn / 禁止-01
            :ARG0 s5rm
            :ARG1 s5jc
            :polarity -
            :quote s5b
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 表示-01
    :ARG0 (s6v / country
        :name (s6vn / name
            :op1 "梵蒂冈"))
    :ARG1 (s6b / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6zh / thing
                :refer-number singular)
            :ARG1 (s6bj / 标志
                :topic (s6and / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6sd / 上帝)
                        :ARG1 (s6p1 / person
                            :quant (s6q1 / 所有))
                        :aspect performance)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 (s6p2 / person
                            :quant (s6q2 / 所有))
                        :aspect performance)))
            :aspect process
            :quote s6x)
        :ARG2 (s6g / 指出-01
            :ARG0 (s6wj / 文件
                :mod (s6gx / 该))
            :ARG1 (s6m / 必须-01
                :ARG1 (s6zu / 做出-01
                    :ARG0 (s6sh / 神父)
                    :ARG1 (s6jd / 决定)
                    :manner (s6jc / 基础
                        :mod (s6zj / 逐案))
                    :aspect process)
                :aspect state
                :quote s6g)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7v / country
        :name (s7vn / name
            :op1 "梵蒂冈"))
    :ARG1 (s7y / 视-02
        :ARG0 s7v
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7b / between
            :op1 (s7n / 男
                :quant 1)
            :op2 (s7nv / 女
                :quant 1))
        :mod (s7rr / 仍然)
        :aspect state
        :quote s7x)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name
            :op1 "费尔南德斯")
        :ARG1-of (s8id / identity-91
            :ARG2 (s8p2 / individual-person
                :name (s8n2 / name
                    :op1 "Víctor"
                    :op2 "Manuel"
                    :op3 "Fernández"))
            :aspect state)
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / government-organization
                :name (s8on / name
                    :op1 "教义"
                    :op2 "部"))
            :ARG3 (s8bz / 部长)
            :aspect state))
    :ARG1 (s8mod / have-mod-91
        :ARG1 (s8sm / 声明
            :mod (s8x2 / 新))
        :ARG2 (s8jj / 坚定)
        :topic (s8jy / 教义
            :mod (s8cz / 传统)
            :topic (s8hj / 婚姻)
            :possessor (s8jh / 教会))
        :mod (s8rr / 仍然)
        :aspect state
        :quote s8x)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 要求-02
    :ARG1 (s9p / person
        :mod (s9t / 那些)
        :ARG0-of (s9j / 接受-01
            :ARG1 (s9b / 祝福-01
                :aspect performance)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (s9and / and
            :op1 (s9w / 完美
                :mod (s9dd / 道德))
            :op2 (s9fx / 分析
                :mod (s9cd / 道德
                    :mod (s9cr / 彻底))))
        :temporal (s9sx / 事先)
        :aspect performance)
    :reason (s9s / 声明
        :mod (s9zh / 这))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10v / country
        :name (s10vn / name
            :op1 "梵蒂冈"))
    :ARG1 (s10r / have-reason-91
        :ARG1 (s10b / 祝福-01
            :ARG0 (s10sh / 神父)
            :ARG1 (s10m / 婚姻
                :mod (s10t / 同性))
            :polarity -
            :quote s10x
            :aspect performance)
        :ARG2 (s10c / 祝福-01
            :ARG0 (s10sd / 上帝)
            :ARG1 (s10sn / 罪恶)
            :polarity -
            :aspect performance)
        :aspect state)
    :temporal (s10d / date-entity
        :year 2021)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11id / identity-91
        :ARG1 (s11zf / 祝福-01
            :place (s11tz / 天主教堂)
            :aspect state)
        :ARG2 (s11yi / 仪式
            :mod (s11lb / 礼拜-00)
            :manner (s11or / or
                :op1 (s11qd / 祈祷-01)
                :op2 (s11qj / 祈求-01)))
        :aspect state)
    :op2 (s11zx / 执行-01
        :ARG0 (s11sh / 神父)
        :ARG1 s11yi
        :aspect habitual)
    :op3 (s11qq / 请求-01
        :ARG0 s11sh
        :ARG1 (s11sd / 上帝)
        :ARG2 (s11bs / 表示-01
            :ARG0 s11sd
            :ARG1 (s11rn / 仁慈)
            :ARG2 (s11or2 / or
                :op1 (s11bj / 人
                    :ARG1-of s11zf)
                :op2 (s11rm / 人民))
            :aspect performance)
        :aspect performance)
    :op4 (s11bu / but-91
        :ARG1 (s11bh / 表明-01
            :ARG1 (s11yn / 缓和-01
                :ARG1 (s11lc / 立场
                    :possessor s11tz
                    :topic (s11wt / 问题
                        :mod (s11zz / 这个)))
                :aspect performance)
            :ARG2 (s11zhe / thing
                :refer-number singular)
            :aspect performance)
        :ARG2 (s11gb / 改变-01
            :ARG0 s11tz
            :ARG1 (s11lc2 / 立场
                :mod (s11jb / 基本)
                :possessor s11tz)
            :polarity -
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12c / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name
                :op1 "方济各"))
        :ARG1 (s12jz / 教宗)
        :temporal (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12y / 试图-01
        :ARG0 s12p
        :ARG1 (s12z / 吸引-02
            :ARG0 (s12g / 改变-01
                :ARG0 s12p
                :ARG1 (s12j / 教义
                    :mod (s12dy / 道德)
                    :quant (s12m / 某些))
                :aspect performance)
            :ARG1 (s12q / 群体
                :mod (s12x2 / 少数
                    :mod (s12xb / 性)))
            :ARG2 (s12jn / 进入-01
                :ARG0 s12q
                :ARG1 (s12jh / 教会)
                :aspect performance)
            :aspect process)
        :mod (s12yz / 一直)
        :aspect endeavor))

# ::snt 13
# sentence level graph:
(s13x / but-91
    :ARG1 (s13a / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG1 (s13p / person
            :mod (s13hz / 同性恋))
        :ARG2 (s13i / identity-91
            :ARG1 (s13and / and
                :op1 s13p
                :op2 (s13xp / 吸引
                    :mod (s13t / 同性)))
            :ARG2 (s13z / 罪)
            :polarity -
            :aspect state)
        :aspect state)
    :ARG2 (s13i2 / identity-91
        :ARG1 (s13xs / 性行为
            :mod (s13t2 / 同性))
        :ARG2 (s13z2 / 罪)
        :mod (s13que / 却)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (document-creation-time :before s3a)
               (document-creation-time :before s4x)
               (document-creation-time :before s5d)
               (s5d :overlap s5a)
               (document-creation-time :before s6x)
               (document-creation-time :before s8x)
               (document-creation-time :before s9x)
               (document-creation-time :before s10d)
               (s10d :overlap s10x)
               (document-creation-time :before s12d)
               (s12d :overlap s12c)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s7x)
               (document-creation-time :overlap s11id)
               (document-creation-time :overlap s13a))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :neutral-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-negative s1r)
            (author :full-affirmative s1ren)
            (author :full-affirmative s1hd)
            (author :full-affirmative s1h)
            (author :full-affirmative s2a)
            (author :full-affirmative s2i)
            (author :full-negative s2j)
            (author :full-negative s2c)
            (author :full-affirmative s3a)
            (author :full-affirmative s3y)
            (author :full-affirmative s3b)
            (author :full-affirmative s3z)
            (author :full-affirmative s4x)
            (author :neutral-affirmative s4y)
            (author :full-affirmative s4j)
            (author :full-negative s4c)
            (author :full-negative s4lx)
            (author :full-affirmative s5a)
            (author :full-affirmative s5fb)
            (author :full-affirmative s5b)
            (author :full-negative s5zu)
            (author :full-negative s5yn)
            (author :full-affirmative s5jc)
            (author :neutral-affirmative s5sq)
            (author :full-affirmative s5bz)
            (author :full-affirmative s5jb)
            (author :full-affirmative s6x)
            (author :full-affirmative s6c)
            (author :full-affirmative s6hy)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6g)
            (author :full-affirmative s6m)
            (author :full-affirmative s6zu)
            (s6m :partial-affirmative s6zu)
            (author :full-affirmative s7x)
            (author :full-affirmative s7y)
            (author :full-affirmative s8x)
            (author :full-affirmative s8mod)
            (author :full-affirmative s8id)
            (author :full-affirmative s8h)
            (author :full-negative s9x)
            (author :full-affirmative s9j)
            (author :full-affirmative s9b)
            (author :full-affirmative s9d)
            (author :full-affirmative s10x)
            (author :full-affirmative s10r)
            (author :full-negative s10b)
            (author :full-negative s10c)
            (author :full-affirmative s11id)
            (author :full-affirmative s11zf)
            (author :full-affirmative s11zx)
            (author :full-affirmative s11qq)
            (author :full-affirmative s11bs)
            (author :full-affirmative s11bh)
            (author :full-affirmative s11yn)
            (author :full-negative s11gb)
            (author :full-affirmative s11qd)
            (author :full-affirmative s11qj)
            (author :full-affirmative s11lb)
            (author :full-affirmative s12c)
            (author :full-affirmative s12y)
            (author :full-affirmative s12z)
            (author :full-affirmative s12g)
            (author :full-affirmative s12jn)
            (author :full-affirmative s13a)
            (author :full-negative s13i)
            (author :full-affirmative s13i2))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4v :same-entity s5vg)
            (s5vg :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1sh :same-entity s3sh)
            (s3sh :same-entity s4sh)
            (s4sh :same-entity s6sh)
            (s6sh :same-entity s10sh)
            (s10sh :same-entity s11sh)
            (s1c :same-entity s3c)
            (s3c :same-entity s4c1)
            (s3ch :same-entity s5jh)
            (s5jh :same-entity s8jh)
            (s8jh :same-entity s12jh)
            (s12jh :same-entity s13jh)
            (s5f :same-entity s6wj)
            (s6wj :same-entity s8sm)
            (s8sm :same-entity s9s)
            (s2m :same-entity s7m)
            (s7m :same-entity s8hj)
            (s10m :subset-of s2m)
            (s1sd :same-entity s5sd)
            (s5sd :same-entity s6sd)
            (s6sd :same-entity s10sd)
            (s10sd :same-entity s11sd)
            (s1a :same-event s5a)
            (s1b :same-event s3b)
            (s3b :same-event s4j))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 批准-01
    :ARG0 (s1p / person
        :name (s1n / name :op1 "方济各")
        :ARG1-of (s1h / have-org-role-92
            :ARG2 (s1o / religious-organization
                :name (s1on / name :op1 "天主教"))
            :ARG3 (s1j / 教宗)))
    :ARG1 (s1b / 祝福-01
        :ARG0 (s1pr / 神父)
        :ARG1 (s1ps / 伴侣
            :mod (s1x / 同性)
            :ARG1-of (s1jh / 结合-02
                :aspect process))
        :aspect process)
    :reason (s1ren / 认为-01
        :ARG0 s1p
        :ARG1 (s1r / 受到-01
            :ARG1 (s1k / 考究-01
                :mod (s1d / 道德)
                :aspect process)
            :temporal (s1hu / 获得-01
                :ARG1 (s1and / and
                    :op1 (s1en / 恩典
                        :possessor (s1g / person
                            :name (s1gn / name :op1 "上帝")))
                    :op2 (s1ci / 慈爱))
                :aspect performance)
            :polarity -
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / 重申-01
    :ARG0 (s2p / person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2and / and
        :op1 (s2i / identity-91
            :ARG1 (s2m / 婚姻)
            :ARG2 (s2e / and
                :op1 (s2nan / 男
                    :quant 1)
                :op2 (s2nv / 女
                    :quant 1))
            :mod (s2zh / 只)
            :aspect state)
        :op2 (s2j / 进行-01
            :ARG1 (s2bs / 仪式
                :manner (s2bl / 祝福-01
                    :aspect process)
                :companion (s2ms / 民事
                    :ARG1-of (s2jh / 结合-02
                        :aspect process)))
            :temporal (s2tong / 同时)
            :polarity -
            :aspect process)
        :op3 (s2k / 出现-01
            :ARG1 (s2hz / and
                :op1 (s2fu / 服饰
                    :mod (s2hl / 婚礼))
                :op2 (s2sh / 手势
                    :mod s2hl))
            :mod (s2yi / 亦)
            :polarity -
            :aspect process))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3p / person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-92
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3al / 允许-01
            :ARG1 (s3pr / 神父)
            :ARG2 (s3b / 祝福-01
                :ARG0 s3pr
                :ARG1 (s3ps / 伴侣
                    :mod (s3x / 同性))
                :place (s3q / 情况
                    :mod (s3m / 某些))
                :aspect process)
            :aspect process)
        :aspect performance)
    :op2 (s3c / 具有-01
        :ARG0 (s3t / thing
            :refer-number singular)
        :ARG1 (s3y / 意义
            :mod (s3z / 重要))
        :affectee (s3sh / 社区
            :mod (s3ss / 同性恋)
            :part-of (s3rc / religious-organization
                :name (s3rn / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / 表示-01
        :ARG0 (s4v / country
            :name (s4vn / name :op1 "梵蒂冈"))
        :ARG1 (s4p / 允许-01
            :ARG1 (s4pr / 神父)
            :ARG2 (s4bl / 祝福-01
                :ARG0 s4pr
                :ARG1 (s4and / and
                    :op1 (s4ps / 伴侣
                        :mod (s4tx / 同性))
                    :op2 (s4ps2 / 伴侣
                        :mod (s4ft / 非传统)))
                :place (s4qk / 情况
                    :mod (s4mq / 某些))
                :aspect process)
            :aspect state)
        :aspect performance)
    :ARG2 (s4ao / and
        :op1 (s4c / 成为-01
            :ARG0 (s4th / thing
                :refer-number singular)
            :ARG1 (s4bf / 部分
                :part-of (s4yi / 仪式
                    :mod (s4zs / 正式)
                    :mod (s4jt / 教堂)))
            :polarity -
            :aspect process)
        :op2 (s4lx / 联系-01
            :ARG1 (or :op1 (s4mj / 民事
                    :ARG1-of (s4jh / 结合-02
                        :aspect process))
                :op2 (s4hl / 婚礼))
            :mod (s4ye / 也)
            :polarity -
            :aspect process)))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5a / 批准-01
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各"))
        :ARG1 (s5doc / 文件
            :quant 1
            :unit (s5fe / 份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5v / country
                    :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5b / 宣布-01
        :ARG0 s5p
        :ARG1 (s5ch / 变化
            :mod (s5zh / 这))
        :aspect performance)
    :op3 (s5or / or
        :op1 (s5bl / 阻止-01
            :ARG0 (s5rn / person
                :refer-number plural)
            :ARG1 (s5jc / 接触-01
                :ARG0 (s5jh / 教会)
                :ARG1 (s5rp / 人
                    :ARG0-of (s5xj / 寻求-01
                        :ARG1 (s5hz / 帮助-01
                            :ARG0 (s5sd / person
                                :name (s5sdn / name :op1 "上帝")))
                        :instrument (s5zf / 祝福-01
                            :mod (s5jd / 简单)
                            :aspect process)
                        :aspect process)))
            :quote s5b
            :polarity -
            :aspect process)
        :op2 (s5jz / 禁止-01
            :ARG1 s5jc
            :quote s5b
            :aspect process))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6but / but-91
    :ARG1 (s6a / 表示-01
        :ARG0 (s6v / country
            :name (s6vn / name :op1 "梵蒂冈"))
        :ARG1 (s6b / 成为-01
            :ARG0 (s6th / thing
                :refer-number singular)
            :ARG1 (s6bs / 标志
                :mod (s6and / and
                    :op1 (s6w / 欢迎-01
                        :ARG0 (s6g / person
                            :name (s6gn / name :op1 "上帝"))
                        :ARG1 (s6ren / 人
                            :quant (s6sy / 所有)))
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tj / person
                            :name (s6tjn / name :op1 "天主"))
                        :ARG1 s6ren)))
            :aspect process)
        :aspect performance)
    :ARG2 (s6x / 指出-01
        :ARG0 (s6doc / 文件
            :mod (s6gai / 该))
        :ARG1 (s6m / 必须-01
            :ARG1 (s6d / 做出-01
                :ARG0 (s6pr / 神父)
                :ARG1 (s6jd2 / 决定-01
                    :aspect process)
                :place (s6jj / 基础
                    :mod (s6zan / 逐案))
                :aspect process)
            :aspect state)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7v / country
        :name (s7vn / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG0 s7v
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7x / and
            :op1 (s7n / 男
                :quant 1)
            :op2 (s7w / 女
                :quant 1))
        :mod (s7ran / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8f / person
        :name (s8fn / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-92
            :ARG2 (s8o / government-organization
                :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 (s8j / 部长))
        :ARG1-of (s8ti / identity-91
            :ARG2 (s8en / person
                :name (s8en2 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8y / have-mod-91
        :ARG1 (s8st / 声明
            :mod (s8xin / 新))
        :ARG2 (s8jj / 坚定)
        :mod (s8rr / 仍然)
        :aspect state)
    :topic (s8jy / 教义
        :mod (s8cz / 传统)
        :topic (s8mar / 婚姻
            :part-of (s8jh2 / 教会)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-01
    :ARG1 (s9r / 人
        :ARG0-of (s9ac / 接受-01
            :ARG1 (s9z / 祝福-01
                :aspect process)))
    :ARG2 (s9d / 达到-01
        :ARG0 s9r
        :ARG1 (s9and / and
            :op1 (s9pm / 完美
                :mod (s9dd / 道德))
            :op2 (s9fx / 分析-01
                :mod (s9ct / 彻底)
                :mod (s9dd2 / 道德)
                :aspect process))
        :temporal (s9sx / 事先)
        :aspect process)
    :source (s9s / 声明
        :mod (s9ze / 这))
    :polarity -
    :aspect state)

# ::snt 10
# sentence level graph:
(s10a / have-reason-91
    :ARG1 (s10b / 表示-01
        :ARG0 (s10v / country
            :name (s10vn / name :op1 "梵蒂冈"))
        :ARG1 (s10c / 祝福-01
            :ARG0 (s10pr / 神父)
            :ARG1 (s10m / 婚姻
                :mod (s10tt / 同性))
            :polarity -
            :aspect process)
        :temporal (s10d / date-entity
            :year 2021)
        :aspect performance)
    :ARG2 (s10e / 祝福-01
        :ARG0 (s10g / person
            :name (s10gn / name :op1 "上帝"))
        :ARG1 (s10sin / 罪恶)
        :polarity -
        :aspect process))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11b / 祝福-01
            :aspect state)
        :ARG2 (s11rt / 仪式
            :mod (s11lb / 礼拜)
            :manner (s11q / 祈祷-01
                :aspect process))
        :place (s11tc / worship-place
            :name (s11tcn / name :op1 "天主教堂"))
        :aspect state)
    :op2 (s11bt / but-91
        :ARG1 (s11bb / 表明-01
            :ARG0 (s11th / thing
                :refer-number singular)
            :ARG1 (s11hs / 缓和-01
                :ARG1 (s11lz / 立场
                    :possessor s11tc
                    :mod (s11yd / 一定)
                    :topic (s11wt / 问题
                        :mod (s11zh / 这个)))
                :aspect performance)
            :aspect performance)
        :ARG2 (s11cb / 改变-01
            :ARG0 s11tc
            :ARG1 (s11lk / 立场
                :mod (s11jb / 基本))
            :polarity -
            :aspect performance))
    :op3 (s11ex / 执行-01
        :ARG0 (s11pr2 / 神父)
        :ARG1 s11b
        :mod (s11ta / 通常)
        :aspect habitual)
    :op4 (s11rq / 请求-01
        :ARG1 (s11god / person
            :name (s11gn / name :op1 "上帝"))
        :ARG2 (s11bs / 表示-01
            :ARG0 s11god
            :ARG1 (s11rz / 仁慈)
            :affectee (or :op1 (s11rr / 人
                    :ARG1-of s11b)
                :op2 (s11pp / 人民))
            :aspect process)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12a / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12p
        :ARG1 (s12x / 吸引-02
            :ARG0 (s12g / 改变-01
                :ARG0 s12p
                :ARG1 (s12dy / 教义
                    :mod (s12dy2 / 道德)
                    :mod (s12mz / 某些))
                :aspect process)
            :ARG1 (s12q / 群体
                :mod (s12ss / 少数
                    :mod (s12xx / 性)))
            :ARG2 (s12jr / 进入-01
                :ARG0 s12q
                :ARG1 (s12jh / 教会)
                :aspect process)
            :aspect process)
        :mod (s12yi / 一直)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG1 (s13z / 者
            :mod (s13tq / 同性恋))
        :ARG2 (s13i / identity-91
            :ARG1 (s13x / 吸引-01
                :mod (s13tq2 / 同性))
            :ARG2 (s13zz / 罪)
            :polarity -
            :aspect state)
        :aspect performance)
    :ARG2 (s13j / identity-91
        :ARG1 (s13xx / 性行为
            :mod (s13t3 / 同性))
        :ARG2 (s13zzz / 罪)
        :mod (s13q / 却)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1a :overlap s1ren)
               (s1ren :overlap s1r)
               (s1r :overlap s1hu)
               (document-creation-time :before s2a)
               (s2a :overlap s2i)
               (s2a :overlap s2j)
               (s2a :overlap s2k)
               (document-creation-time :before s3a)
               (s3a :overlap s3al)
               (s3al :overlap s3b)
               (document-creation-time :overlap s3c)
               (document-creation-time :before s4a)
               (s4a :overlap s4p)
               (document-creation-time :overlap s4c)
               (document-creation-time :before s5d)
               (s5d :overlap s5a)
               (document-creation-time :before s5b)
               (s5b :overlap s5bl)
               (document-creation-time :before s6a)
               (s6a :overlap s6x)
               (document-creation-time :before s7a)
               (s7a :overlap s7b)
               (document-creation-time :before s8a)
               (document-creation-time :overlap s9a)
               (document-creation-time :before s10d)
               (s10d :overlap s10b)
               (s10b :overlap s10e)
               (document-creation-time :overlap s11i)
               (document-creation-time :before s12d)
               (s12d :overlap s12a)
               (document-creation-time :overlap s13a))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :neutral-affirmative s1b)
            (author :full-affirmative s1jh)
            (author :full-affirmative s1ren)
            (author :full-negative s1r)
            (author :full-affirmative s1hu)
            (author :full-affirmative s1k)
            (author :full-affirmative s2a)
            (author :neutral-affirmative s2i)
            (author :full-negative s2j)
            (author :full-affirmative s2bl)
            (author :full-affirmative s2jh)
            (author :full-negative s2k)
            (author :full-affirmative s3a)
            (author :full-affirmative s3al)
            (s3al :neutral-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s4a)
            (s4p :neutral-affirmative s4bl)
            (author :full-negative s4c)
            (author :full-negative s4lx)
            (author :full-affirmative s5a)
            (author :full-affirmative s5fb)
            (author :full-affirmative s5b)
            (s5p :partial-negative s5bl)
            (s5p :partial-negative s5jz)
            (author :full-affirmative s5xj)
            (s5xj :neutral-affirmative s5hz)
            (author :full-affirmative s6a)
            (author :partial-affirmative s6b)
            (author :full-affirmative s6w)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6x)
            (author :partial-affirmative s6m)
            (author :full-affirmative s6d)
            (author :full-affirmative s6jd2)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8y)
            (author :full-negative s9a)
            (author :full-affirmative s9d)
            (author :full-affirmative s9fx)
            (author :full-affirmative s9z)
            (author :full-affirmative s10b)
            (author :full-negative s10c)
            (author :full-negative s10e)
            (author :full-affirmative s11i)
            (author :full-affirmative s11bt)
            (author :full-affirmative s11bb)
            (author :full-negative s11cb)
            (author :full-affirmative s11ex)
            (author :full-affirmative s11rq)
            (author :full-affirmative s11bs)
            (author :full-affirmative s12a)
            (author :full-affirmative s12t)
            (author :full-affirmative s12x)
            (author :full-affirmative s12g)
            (author :full-affirmative s12jr)
            (author :full-affirmative s13a)
            (author :full-negative s13i)
            (author :full-affirmative s13j))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s1pr :same-entity s3pr)
            (s3pr :same-entity s4pr)
            (s4pr :same-entity s6pr)
            (s6pr :same-entity s10pr)
            (s10pr :same-entity s11pr2)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1b :same-event s3b)
            (s3b :same-event s4bl)
            (s1ps :same-entity s3ps)
            (s3ps :same-entity s4ps)
            (s1o :same-entity s3rc)
            (s5doc :same-entity s6doc)
            (s6doc :same-entity s8st)
            (s8st :same-entity s9s))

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
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; and :op2 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 受到-01; 考究 :topic 道德; 受到-01 :aspect state ... (4 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; have-org-role-91 :aspect state; 祝福-01 :ARG1 伴侣; 结合-02 :ARG1 伴侣; 结合-02; 结合-02 :aspect performance; and :op2 受到-01; 受到-01 :ARG0 伴侣; 考究 :mod 道德; 受到-01 :temporal 认为-01 ... (4 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; 男 :quant 一; 一 ... (20 more)
  you have, the gold does not: and :op1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 and; 男 :quant 1; 女 :quant 1; identity-91 :aspect state; and :op2 进行-01; 进行-01 :ARG1 仪式; 仪式 :manner 祝福-01 ... (5 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 情况 :mod 某些; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会 :place 罗马 ... (1 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 情况; 情况 :quant 某些; 允许-01 :aspect performance; and :op2 具有-01; 具有-01 :ARG0 thing; thing; thing :refer-number singular ... (3 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 情况 :mod 某些; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1 ... (12 more)
  you have, the gold does not: name :op1 "梵蒂冈"; and :op1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 情况; 情况 :quant 某些; 祝福-01 :aspect performance; 允许-01 :aspect performance; 允许-01 :quote 表示-01; but-91 :ARG2 成为-01; 成为-01 :ARG0 thing ... (19 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化 ... (38 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; 批准-01 :ARG1 文件; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化; and :op3 and; and :op1 阻止-01; 阻止-01; 阻止-01 :ARG0 person ... (20 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 标志 :mod and; 欢迎-01 :ARG1 人; 人; 人 :quant 所有; 接纳-01 :ARG1 人; 成为-01 :aspect state; 表示-01 :aspect state; 指出-01 :ARG1 决定-01 ... (6 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG0 thing; thing; thing :refer-number singular; 标志 :topic and; 欢迎-01 :ARG1 person; person; person :quant 所有; 欢迎-01 :aspect performance; 接纳-01 :ARG1 person; person; person :quant 所有 ... (17 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一 ... (7 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 between; between; between :op1 男; 男 :quant 1; between :op2 女; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 视-02 :quote 表示-01 ... (1 more)
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教 ... (17 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; identity-91 :aspect state; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 government-organization; government-organization ... (16 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02 :ARG1 人; 人; 接受-01 :ARG0 人; 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG0 人; 达到-01 :ARG1 完美; 完美 :place 道德; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析 ... (5 more)
  you have, the gold does not: 要求-02 :ARG1 person; person; person :mod 那些; 接受-01 :ARG0 person; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :ARG0 person; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 道德 :mod 彻底 ... (3 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :cause 祝福-01; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :quote 表示-01; have-reason-91 :ARG2 祝福-01; have-reason-91 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 仪式 :mod 礼拜; 礼拜; 仪式 :mod or; or :op1 祈祷; 祈祷; or :op2 祈求 ... (30 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :place 天主教堂; 天主教堂; 祝福-01 :aspect state; 仪式 :mod 礼拜-00; 礼拜-00; 仪式 :manner or; or :op1 祈祷-01; 祈祷-01; or :op2 祈求-01; 祈求-01; 执行-01 :ARG1 仪式; 执行-01 :aspect habitual; 请求-01 :ARG0 神父 ... (18 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 吸引-01 :manner 改变-01; 教义 :mod 某些; 吸引-01 :aspect habitual; 试图-01 :temporal 一直 ... (1 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 改变-01; 改变-01 :ARG0 individual-person; 教义 :quant 某些; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01 ... (3 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; contrast-91 :ARG2 identity-91
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 person; person; person :mod 同性恋; 教导-01 :ARG2 identity-91; and :op1 person; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-02(s1)); (author :full-affirmative have-org-role-91(s1)); (document-creation-time :overlap identity-91(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (伴侣(s1) :same-entity 伴侣(s3)); (祝福-01(s1) :same-event 祝福-01(s3)); (document-creation-time :before 表示-01(s4)); (root :modal author); (author :full-affirmative 表示-01(s4)); (author :neutral-affirmative 允许-01(s4)); (author :full-affirmative 祝福-01(s4)); (author :full-negative 成为-01(s4)); (author :full-negative 联系-01(s4)) ... (98 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: and :op1 批准-01; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; and :op2 认为-01; 受到-01 :ARG1 考究; 考究 ... (6 more)
  you have, the gold does not: have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 祝福-01 :ARG1 伴侣; 结合-02 :ARG1 伴侣; 结合-02; 结合-02 :aspect process; 祝福-01 :aspect process; 批准-01 :reason 认为-01; 受到-01 :ARG1 考究-01; 考究-01; 考究-01 :mod 道德 ... (6 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻 ... (15 more)
  you have, the gold does not: 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 and; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state; and :op2 进行-01; 进行-01 :ARG1 仪式; 仪式 :manner 祝福-01; 祝福-01 ... (10 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 情况; 祝福-01 :aspect process; 允许-01 :aspect process; and :op2 具有-01; 具有-01 :ARG0 thing; thing; thing :refer-number singular ... (6 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01 ... (16 more)
  you have, the gold does not: but-91 :ARG1 表示-01; name :op1 "梵蒂冈"; 表示-01 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 非传统; 非传统; 祝福-01 :place 情况; 祝福-01 :aspect process; 允许-01 :aspect state; 表示-01 :aspect performance; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 thing ... (21 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG1 and; and; and :op1 变化; 变化 :quant 1 ... (40 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG1 变化; and :op3 or; or :op1 阻止-01; 阻止-01; 阻止-01 :ARG0 person; person; person :refer-number plural ... (21 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 欢迎-01 :ARG0 上帝; 上帝; 接纳-01 :ARG0 天主; 天主; 成为-01 :aspect state; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-number singular; 欢迎-01 :ARG0 person; person; person :name name; name; name :op1 "上帝"; 接纳-01 :ARG0 person; person; person :name name; name; name :op1 "天主" ... (13 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; 男 :quant 一; 一; 女 :quant 一 ... (4 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 and; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教; name :op1 víctor; víctor ... (11 more)
  you have, the gold does not: have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-92 :ARG3 部长; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; 表示-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 声明 ... (7 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02; 要求-02 :ARG1 人; 接受-01 :ARG1 祝福; 祝福; 接受-01 :aspect performance; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate ... (10 more)
  you have, the gold does not: 要求-01; 要求-01 :ARG1 人; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect process; 要求-01 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :mod 彻底; 分析-01 :mod 道德; 分析-01 :aspect process ... (6 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :ARG0 上帝; 上帝; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 表示-01; name :op1 "梵蒂冈"; 祝福-01 :aspect process; 表示-01 :aspect performance; have-reason-91 :ARG2 祝福-01; 祝福-01 :ARG0 person; person; person :name name; name; name :op1 "上帝"; 祝福-01 :aspect process
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 仪式 :mod or; or; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求 ... (36 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect state; 仪式 :manner 祈祷-01; 祈祷-01; 祈祷-01 :aspect process; identity-91 :place worship-place; worship-place; worship-place :name name; name; name :op1 "天主教堂"; and :op2 but-91; but-91 :ARG1 表明-01; 表明-01 :ARG0 thing; thing ... (29 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: and; and :op1 当选-01; 当选-01 :time date-entity; and :op2 试图-01; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直 ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 当选-01; 当选-01 :temporal date-entity; consecutive :op2 试图-01; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 改变-01; 改变-01 :ARG0 person; 改变-01 :aspect process; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01; 进入-01 :aspect process ... (3 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; and :op2 吸引; 吸引; 吸引 :mod 同性; contrast-91 :ARG2 identity-91; 教导-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引-01; 吸引-01; 吸引-01 :mod 同性; 教导-01 :aspect performance; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-02(s1)); (author :full-affirmative 考究-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :neutral-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-affirmative 结合-02(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (document-creation-time :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (允许-01(s3) :neutral-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)) ... (95 more)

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
    :op1 (s1b / 袭击-01
        :aspect performance
        :ARG0 (s1c / 寒潮
            :mod (s1g / 罕见)
            :ARG1-of (s1d / 带来-01
                :aspect performance
                :temporal (s1e / 当日
                    :mod (s1f / 冬至))))
        :ARG1 (s1h / province
            :name (s1n / name :op1 "广东")))
    :op2 (s1j / 打破-01
        :aspect performance
        :ARG0 (s1k / 降温-02
            :aspect performance
            :ARG1 (s1q / 气温
                :possessor (s1cy / city
                    :name (s1n2 / name :op1 "广州" :op2 "市")))
            :ARG2 (s1t / temperature-quantity
                :quant 3.3
                :unit (s1u / 度))
            :manner (s1x / 急骤))
        :ARG1 (s1m / 纪录
            :mod (s1p / 近年))))

# ::snt 2
# sentence level graph:
(s2a / 引发-01
    :aspect performance
    :ARG0 (s2x / exist-91
        :ARG2 (s2d / 强制-01
            :aspect performance
            :ARG0 (s2c / 学校)
            :ARG1 (s2g / 学生
                :ARG0-of (s2h / 返校-01
                    :aspect performance
                    :ord (s2o / ordinal-entity :value 1)
                    :place (s2r / 环境
                        :mod (s2y / 严寒))))
            :ARG2 (s2p / 穿-01
                :aspect performance
                :ARG0 s2g
                :ARG1 (s2q / 校服)
                :temporal (s2z / 下
                    :op1 (s2w / 寒潮)))
            :condition (s2f / 面对-01
                :aspect state
                :ARG1 s2g)))
    :ARG1 (s2k / 关注
        :mod (s2l / 广泛)))

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :aspect performance
    :ARG0 (s3g / 地
        :ARG2-of (s3i / include-91
            :ARG1 (s3j / and
                :op1 (s3p / province
                    :name (s3n / name :op1 "广东"))
                :op2 (s3c / city
                    :name (s3n2 / name :op1 "广州"))
                :op3 (s3d / 等))))
    :ARG1 (s3t / 温
        :mod (s3y / 今年)
        :ARG1-of (s3h / have-degree-91
            :ARG2 (s3l / 低)
            :ARG3 (s3m / 最)))
    :temporal (s3q / 带来-01
        :aspect performance
        :ARG0 (s3r / 积雪)
        :ARG1 (s3v / 寒潮
            :mod (s3k / 南方))))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 发出-01
        :aspect performance
        :ARG0 (s4c / 部门
            :mod (s4d / 教育))
        :ARG1 (s4f / 提醒))
    :op2 (s4g / 要求-01
        :aspect state
        :ARG0 s4c
        :ARG1 (s4h / 学校)
        :ARG2 (s4i / 强迫-01
            :polarity -
            :aspect performance
            :ARG0 s4h
            :ARG1 (s4j / 学生)
            :ARG2 (s4k / 穿-01
                :aspect performance
                :ARG0 s4j
                :ARG1 (s4l / 校服))))
    :op3 (s4m / 重视-01
        :aspect state
        :ARG0 s4c
        :ARG1 (s4n / 安全
            :possessor s4j)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 强制-01
        :polarity -
        :aspect performance
        :ARG0 (s5c / 小学
            :mod (s5d / 部分))
        :ARG2 (s5e / 穿-01
            :aspect performance
            :ARG1 (s5f / 校服)
            :manner (s5g / 外)))
    :op2 (s5p / but-91
        :ARG1 (s5h / exist-91
            :ARG2 (s5i / 提供-01
                :aspect performance
                :ARG0 (s5j / 校)
                :ARG1 (s5k / 保暖服)))
        :ARG2 (s5l / exist-91
            :ARG2 (s5m / 投诉-01
                :aspect performance
                :ARG0 (s5n / 家长
                    :mod (s5o / 中学生))
                :ARG1 (s5q / 强制-01
                    :aspect performance
                    :ARG0 (s5r / 初中)
                    :ARG1 (s5u / 外套)
                    :ARG2 (s5x / 穿-01
                        :aspect performance
                        :ARG1 (s5f2 / 校服))))))
    :op3 (s5v / have-mod-91
        :aspect state
        :ARG1 s5u
        :ARG2 (s5w / 保暖
            :polarity -)))

# ::snt 6
# sentence level graph:
(s6x / and
    :op1 (s6a / 表示-01
        :aspect performance
        :ARG0 (s6b / 学生
            :ARG0-of (s6c / 发-01
                :aspect performance
                :ARG1 (s6d / 视频)))
        :ARG1 (s6e / 要求-03
            :aspect performance
            :quote s6a
            :ARG0 (s6f / 学校)
            :ARG1 (s6h / 外套
                :mod (s6i / 校服))
            :manner (s6j / 外)))
    :op2 (s6k / 酷似-01
        :aspect state
        :ARG0 (s6l / 学生
            :quant (s6m / 许多))
        :ARG1 (s6n / 人
            :mod (s6o / 轮胎))))

# ::snt 7
# sentence level graph:
(s7r / 温
    :mod (s7c / city
        :name (s7n / name :op1 "广州"))
    :temporal (s7d / 冬至)
    :quant (s7i / value-interval
        :op1 (s7t1 / temperature-quantity
            :quant 3.3
            :unit (s7u1 / 度))
        :op2 (s7t2 / temperature-quantity
            :quant 12
            :unit (s7u2 / 度))))

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :aspect performance
    :ARG0 (s8b / government-organization
        :name (s8n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8c / 要求-01
        :polarity -
        :aspect state
        :ARG1 (s8d / 学生)
        :ARG2 (s8e / 穿-01
            :aspect performance
            :ARG0 s8d
            :ARG1 (s8f / 校服)
            :manner (s8g / 统一)
            :temporal (s8h / 返校-01
                :aspect performance
                :ARG0 s8d))))

# ::snt 9
# sentence level graph:
(s9a / and-but
    :op1 (s9b / 回应-01
        :aspect performance
        :ARG0 (s9c / government-organization
            :name (s9n / name :op1 "广州" :op2 "市" :op3 "教育局"))
        :ARG1 (s9g / 提醒-01
            :aspect performance
            :ARG0 s9c
            :ARG1 (s9h / 学校)
            :ARG2 (s9i / 重视-01
                :aspect state
                :ARG0 s9h
                :ARG1 (s9j / 安全))
            :mod (s9k / 已))
        :condition (s9f / 面对-01
            :aspect state
            :ARG1 (s9d / 情况
                :mod (s9e / 此))))
    :op2 (s9l / 促进-01
        :aspect process
        :ARG1 (s9m / 做好-01
            :aspect process
            :ARG0 (s9o / 学生)
            :ARG1 (s9p / 保暖
                :mod (s9q / 防寒)))))

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :aspect performance
    :ARG0 (s10b / 专家
        :mod (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / 下跌-01
            :aspect performance
            :quote s10a
            :ARG0 (s10f / 气温
                :possessor (s10g / 地区
                    :mod (s10h / 南方)))
            :ARG1 (s10i / 幅度
                :mod (s10j / 壮观)))
        :op2 (s10k / 感冒-01
            :aspect performance
            :quote s10a
            :ARG0 (s10l / 返校生
                :mod (s10m / 首批))
            :mod (s10n / 易))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :aspect performance
        :ARG0 (s11c / 强制-01
            :aspect performance
            :ARG1 (s11d / 校服))
        :ARG1 (s11e / 安全))
    :op2 (s11f / 指引-01
        :aspect performance
        :ARG0 (s11g / 部门
            :mod (s11h / 教育))
        :ARG1 (s11i / 学校)
        :ARG2 (s11j / 至上
            :mod (s11l / 生命)))
    :op3 (s11m / 强调-01
        :aspect performance
        :ARG0 s11g
        :ARG1 (s11n / 体验
            :ARG0 (s11o / 学生)
            :ARG1 (s11p / 安全))))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :aspect performance
    :ARG0 (s12b / government-organization
        :name (s12n / name :op1 "广州" :op2 "教育局"))
    :temporal (s12c / date-entity
        :day 22)
    :ARG1 (s12d / and-but
        :op1 (s12e / 提醒-01
            :aspect performance
            :quote s12a
            :ARG0 s12b
            :ARG1 (s12f / 学校
                :mod (s12g / 各))
            :temporal (s12i / 通知-01
                :aspect performance
                :ARG0 s12f
                :ARG1 (s12j / 返校-01
                    :aspect performance
                    :ARG0 (s12p / 学生)))
            :ARG2 (s12l / 保暖))
        :op2 (s12m / 强制-01
            :polarity -
            :aspect performance
            :ARG0 s12b
            :ARG2 (s12r / 必须-01
                :aspect state
                :ARG1 (s12q / 穿-01
                    :aspect performance
                    :ARG1 (s12s / 校服))))
        :op3 (s12t / 提供-01
            :aspect process
            :quote s12a
            :ARG0 s12f
            :ARG1 (s12u / 热饮)
            :ARG2 (s12v / 学生)
            :purpose (s12w / 避寒))))

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :aspect performance
    :ARG0 (s13b / 学校
        :mod (s13c / city
            :name (s13n / name :op1 "宁波"))
        :quant (s13d / 多))
    :mod (s13e / 同样)
    :ARG1 (s13f / 穿-01
        :aspect performance
        :polarity -
        :quote s13a
        :ARG0 (s13g / 学生)
        :ARG1 (s13h / 校服)
        :temporal (s13i / 近期)))

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :aspect performance
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / 速度
            :mod (s14g / 降温-01
                :aspect performance
                :ARG1 (s14h / 地区
                    :mod (s14e / 南方)))
            :ARG1-of (s14f / have-mod-91
                :aspect state
                :ARG2 (s14q / 异常)))
        :op2 (s14i / 感冒-01
            :aspect performance
            :quote s14a
            :ARG0 (s14j / 学生
                :ord (s14o / ordinal-entity :value 1)
                :ARG0-of (s14m / 体验
                    :ARG1 (s14n / 寒冬)))
            :mod (s14p / 容易))))

# ::snt 15
# sentence level graph:
(s15a / 令-01
    :aspect performance
    :ARG0 (s15b / 习惯-01
        :aspect state
        :ARG0 (s15c / 中学
            :quant (s15d / 部分))
        :ARG1 (s15e / 强制-01
            :aspect performance
            :ARG0 s15c
            :ARG1 (s15f / 校服)
            :temporal (s15g / 过去)))
    :ARG1 (s15h / 学生)
    :ARG2 (s15i / 保暖
        :polarity -
        :ARG1 s15h
        :place (s15j / 天气
            :mod (s15k / 严寒))))

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :aspect performance
    :ARG0 (s16b / 部门
        :mod (s16c / 教育))
    :ARG1 (s16d / 学校)
    :ARG2 (s16e / identity-91
        :aspect state
        :ARG1 (s16f / 安全
            :possessor (s16g / 学生))
        :ARG2 (s16h / 任务
            :mod (s16i / 首要)))
    :condition (s16j / 安排-01
        :aspect performance
        :ARG0 s16d))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :aspect performance
        :ARG0 (s17c / government-organization
            :name (s17n / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17d / 通知)
        :mod (s17e / 也))
    :op2 (s17f / 禁止-01
        :aspect performance
        :ARG0 s17c
        :ARG1 (s17g / 强迫-01
            :aspect performance
            :ARG0 (s17h / 校方)
            :ARG1 (s17i / 学生)
            :ARG2 (s17j / 穿-01
                :aspect performance
                :ARG0 s17i
                :ARG1 (s17k / 校服))))
    :op3 (s17l / 保障-01
        :aspect performance
        :ARG0 (s17m / thing
            :refer-number singular)
        :ARG1 s17i
        :condition (s17o / 经历-01
            :aspect performance
            :polarity -
            :ARG0 s17i
            :ARG1 (s17p / 寒潮)
            :mod (s17q / 久))
    :op4 (s17r / 做好-01
        :aspect process
        :ARG0 s17i
        :ARG1 (s17t / 防护
            :mod (s17u / 及时)))))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :aspect performance
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / and
        :op1 (s18d / 延后-01
            :aspect process
            :quote s18a
            :ARG0 (s18e / 学校)
            :ARG1 (s18f / 日期
                :mod (s18g / 返校-01
                    :aspect performance))
            :mod (s18h / 适度))
        :op2 (s18i / 安排-01
            :aspect process
            :quote s18a
            :ARG0 s18e
            :ARG1 (s18j / 返校-01
                :aspect process
                :mod (s18k / 分批)))
        :op3 (s18l / 有利于-01
            :aspect state
            :ARG0 (s18n / thing
                :refer-number plural)
            :ARG1 (s18p / 学生)
            :purpose (s18o / 适应-01
                :aspect process
                :ARG0 s18p))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :overlap s4b)
               (document-creation-time :overlap s8a)
               (document-creation-time :overlap s13a)
               (document-creation-time :overlap s18a)
               (document-creation-time :before s12c)
               (s12c :overlap s12a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-affirmative s2a)
            (author :full-affirmative s2x)
            (author :full-affirmative s2d)
            (author :full-affirmative s2h)
            (author :full-affirmative s2f)
            (author :full-affirmative s2p)
            (author :full-affirmative s3a)
            (author :full-affirmative s3q)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-negative s4i)
            (author :full-affirmative s4k)
            (author :full-affirmative s4m)
            (author :full-negative s5b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5i)
            (author :full-affirmative s5l)
            (author :full-affirmative s5m)
            (author :full-affirmative s5q)
            (author :full-affirmative s5x)
            (author :full-affirmative s6a)
            (author :full-affirmative s6e)
            (author :full-affirmative s6k)
            (author :full-affirmative s8a)
            (author :full-affirmative s8c)
            (author :full-negative s8c)
            (author :full-affirmative s8e)
            (author :full-affirmative s8h)
            (author :full-affirmative s9b)
            (author :full-affirmative s9g)
            (author :full-affirmative s9l)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10k)
            (author :full-affirmative s11b)
            (author :full-affirmative s11f)
            (author :full-affirmative s11m)
            (author :full-affirmative s12a)
            (author :full-affirmative s12e)
            (author :full-negative s12m)
            (author :full-affirmative s12r)
            (author :full-affirmative s12q)
            (author :full-affirmative s12t)
            (author :full-affirmative s13a)
            (author :neutral-negative s13f)
            (author :full-affirmative s14a)
            (author :full-affirmative s14i)
            (author :full-affirmative s15a)
            (author :full-negative s17o)
            (author :full-affirmative s17f)
            (author :full-affirmative s17l)
            (author :full-affirmative s18a)
            (author :full-affirmative s18d)
            (author :full-affirmative s18i)
            (author :full-affirmative s18l))
    :coref ((s1cy :same-entity s3c)
            (s3c :same-entity s7c)
            (s1h :same-entity s3p)
            (s2c :same-entity s4h)
            (s2g :same-entity s4j)
            (s4j :same-entity s8d)
            (s4c :same-entity s16b)
            (s8b :same-entity s9c)
            (s9c :same-entity s12b)
            (s10b :same-entity s14b)
            (s14b :same-entity s18b)
            (s2p :same-event s4k)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1b / 打破-01 :aspect performance
    :ARG0 (s1t / 至-01 :aspect performance
        :ARG1 (s1q / 气温 :possessor (s1k / city :name (s1kn / name :op1 "广州" :op2 "市")) :manner (s1js / 急骤))
        :goal (s1tq / temperature-quantity :quant 3.3 :unit (s1du / 度))
        :cause (s1x / 袭击-01 :aspect performance
            :ARG0 (s1c / 寒潮 :mod (s1r / 罕见) :ARG1-of (s1dl / 带来-01 :aspect performance :ARG0 (s1z / 当日 :mod (s1zz / 冬至))))
            :ARG1 (s1g / province :name (s1gn / name :op1 "广东"))))
    :ARG1 (s1j / 纪录 :mod (s1n / 近年)))

# ::snt 2
# sentence level graph:
(s2y / 引发-01 :aspect performance
    :ARG0 (s2q / 强制-01 :aspect performance
        :ARG0 (s2x / 学校)
        :ARG1 (s2s / 学生 :ARG0-of (s2r / 返校-01 :aspect performance :mod (s2f / 首次) :place (s2e / 环境 :mod (s2yh / 严寒))))
        :ARG2 (s2c / 穿-01 :aspect performance :ARG0 s2s :ARG1 (s2u / 校服) :temporal (s2h / 寒潮)))
    :ARG1 (s2g / 关注 :mod (s2w / 广泛)))

# ::snt 3
# sentence level graph:
(s3y / 迎来-01 :aspect performance
    :ARG0 (s3d / 地 :ARG2-of (s3in / include-91 :aspect state
        :ARG1 (and :op1 (s3p / province :name (s3pn / name :op1 "广东"))
            :op2 (s3g2 / city :name (s3gn2 / name :op1 "广州"))
            :op3 (s3dz / 等))))
    :ARG1 (s3t / 温 :ARG1-of (s3hd / have-degree-91 :aspect state :ARG2 (s3lo / 低) :ARG3 (s3zu / 最)) :temporal (s3j / 今年))
    :cause (s3c / 寒潮 :mod (s3nf / 南方) :ARG1-of (s3dl / 带来-01 :aspect performance :ARG0 (s3xu / 积雪))))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4y / 发出-01 :aspect performance
        :ARG0 (s4d / 部门 :mod (s4dl / 多地) :mod (s4jy / 教育))
        :ARG1 (s4t / 要求-01 :aspect performance
            :ARG0 s4d
            :ARG1 (s4x / 学校)
            :ARG2 (s4q / 强迫-01 :aspect performance :polarity -
                :ARG0 s4x
                :ARG1 (s4s / 学生 :ARG0-of (s4r / 返校-01 :aspect performance :mod (s4f / 首次) :place (s4e / 天气 :mod (s4cl / 寒冷))))
                :ARG2 (s4c / 穿-01 :aspect performance :ARG0 s4s :ARG1 (s4u / 校服)))))
    :op2 (s4z / 重视-01 :aspect performance :ARG0 s4d :ARG1 (s4an / 安全 :mod s4s)))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5n / 强制-01 :aspect performance :polarity -
        :ARG0 (s5xs / 小学 :mod (s5bu / 部分))
        :ARG1 (s5wd / 校服)
        :ARG2 (s5cw / 穿-01 :aspect performance :manner (s5wx / 外)))
    :op2 (s5a / but-91
        :ARG1 (s5t / 提供-01 :aspect performance :ARG0 (s5x / 校) :ARG1 (s5bn / 保暖服))
        :ARG2 (s5i / 投诉-01 :aspect performance
            :ARG0 (s5pa / 家长 :mod (s5zs / 中学生))
            :ARG1 (s5ar / and
                :op1 (s5q2 / 强制-01 :aspect performance
                    :ARG0 (s5zb / 初中)
                    :ARG1 (s5wt / 外套)
                    :ARG2 (s5c / 穿-01 :aspect performance :ARG1 (s5u / 校服)))
                :op2 (s5ne / 容易-01 :aspect state :polarity -
                    :ARG0 (s5bw / 保暖-01 :aspect state :ARG0 s5wt)))))))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6f / 表示-01 :aspect performance
        :ARG0 (s6xs / 学生 :ARG0-of (s6fa / 发-01 :aspect performance :ARG1 (s6v / 视频)))
        :ARG1 (s6yq / 要求-03 :aspect performance
            :ARG0 (s6xx / 学校)
            :ARG1 (s6c / 穿-01 :aspect performance :ARG1 (s6w / 外套 :mod (s6wd / 校服)) :manner (s6wq / 外))))
    :op2 (s6k / 酷似-01 :aspect state
        :ARG0 (s6xd / 学生 :quant (s6xq / 许多))
        :ARG1 (s6ti / 人 :mod (s6tl / 轮胎))))

# ::snt 7
# sentence level graph:
(s7r / 温 :temporal (s7dz / 冬至)
    :possessor (s7gc / city :name (s7gn / name :op1 "广州"))
    :quant (s7v / value-interval
        :op1 (s7t1 / temperature-quantity :quant 3.3 :unit (s7u1 / °C))
        :op2 (s7t2 / temperature-quantity :quant 12 :unit (s7u2 / °C))))

# ::snt 8
# sentence level graph:
(s8q / 强调-01 :aspect performance
    :ARG0 (s8j / 教育局 :mod (s8c / city :name (s8cn / name :op1 "广州" :op2 "市")))
    :ARG1 (s8f / 强制-01 :aspect performance :polarity -
        :ARG0 s8j
        :ARG1 (s8s / 学生)
        :ARG2 (s8c2 / 穿-01 :aspect performance
            :ARG1 (s8u / 校服)
            :manner (s8tn / 统一)
            :temporal (s8r / 返校-01 :aspect performance :ARG0 s8s))))

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9p / 回应-01 :aspect performance
        :ARG0 (s9j / 教育局 :mod (s9c / city :name (s9cn / name :op1 "广州" :op2 "市")))
        :ARG1 (s9qq / 情况 :mod (s9cs / 此)))
    :op2 (s9h / 提醒-01 :aspect performance
        :ARG0 s9j
        :ARG1 (s9xx / 学校)
        :ARG2 (s9z / 重视-01 :aspect performance :ARG0 s9xx :ARG1 (s9an / 安全)))
    :op3 (s9b / and-but
        :op1 (s9f / 强制-01 :aspect performance :polarity -
            :ARG0 s9j
            :ARG2 (s9xi / 穿-01 :aspect performance :ARG1 (s9xl / 校服)))
        :op2 (s9m / 促进-01 :aspect performance
            :ARG0 s9j
            :ARG1 (s9do / 做好-01 :aspect process
                :ARG0 (s9s / 学生)
                :ARG1 (s9fh / 防寒)))))

# ::snt 10
# sentence level graph:
(s10p / 指出-01 :aspect performance
    :ARG0 (s10e / 专家 :mod (s10ed / 教育))
    :ARG1 (s10a / and
        :op1 (s10x / 下跌-01 :aspect performance
            :ARG0 (s10qt / 气温 :possessor (s10dq / 地区 :mod (s10nf / 南方)))
            :temporal (s10n / 今年)
            :ARG1 (s10f / 幅度 :ARG1-of (s10hm / have-mod-91 :aspect state :ARG2 (s10z / 壮观))))
        :op2 (s10y / 容易-01 :aspect state
            :ARG0 (s10g / 感冒-01 :aspect performance
                :ARG0 (s10rs / 返校生 :mod (s10sh / 首批))))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11e / 影响-01 :aspect performance
        :ARG0 (s11q / 强制-01 :aspect performance :ARG1 (s11u / 校服))
        :ARG1 (s11s / 安全))
    :op2 (s11c / 指引-01 :aspect performance
        :ARG0 (s11d / 部门 :mod (s11dj / 教育))
        :ARG1 (s11x / 学校)
        :ARG2 (s11l / 至上 :mod (s11sh / 生命)))
    :op3 (s11zz / 重视-01 :aspect performance
        :ARG0 s11d
        :ARG1 (s11tt / 体验-01 :aspect performance :ARG0 (s11sx / 学生) :ARG1 s11s)))

# ::snt 12
# sentence level graph:
(s12h / and
    :op1 (s12y / 表示-01 :aspect performance
        :ARG0 (s12j / 教育局 :mod (s12c / city :name (s12cn / name :op1 "广州")))
        :temporal (s12dt / date-entity :day 22)
        :ARG1 (s12b / and-but
            :op1 (s12tx / 提醒-01 :aspect performance
                :ARG0 s12j
                :ARG1 (s12xx / 学校 :mod (s12g / 各))
                :temporal (s12rr / 返校-01 :aspect performance)
                :ARG2 (s12zb / 注意-01 :aspect performance :ARG0 (s12xs / 学生) :ARG1 (s12bw / 保暖)))
            :op2 (s12qz / 强制-01 :aspect performance :polarity -
                :ARG0 s12j
                :ARG2 (s12bx / 必须-01 :aspect state
                    :ARG1 (s12cz / 穿-01 :aspect performance :ARG1 (s12xi / 校服))))))
    :op2 (s12yi / 宜-01 :aspect state
        :ARG1 (s12tp / 提供-01 :aspect process
            :ARG1 (s12rd / 热饮)
            :ARG2 (s12xs2 / 学生)
            :purpose (s12bh / 避寒-01 :aspect performance))))

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02 :aspect performance
    :ARG0 (s13sc / 学校 :mod (s13nb / city :name (s13nn / name :op1 "宁波")) :quant (s13dd / 多所))
    :mod (s13tg / 同样)
    :ARG1 (s13bm / 必须-01 :aspect state :polarity -
        :temporal (s13jq / 近期)
        :ARG1 (s13cw / 穿-01 :aspect performance
            :ARG0 (s13xs / 学生)
            :ARG1 (s13xi / 校服)
            :temporal (s13ss / 上下课-00 :aspect performance :ARG0 s13xs))))

# ::snt 14
# sentence level graph:
(s14p / 指出-01 :aspect performance
    :ARG0 (s14e / 专家)
    :ARG1 (s14a / and
        :op1 (s14x / 异常-01 :aspect state
            :ARG0 (s14sp / 速度 :mod (s14cx / 降温-01 :aspect performance
                :ARG1 (s14dq / 地区 :mod (s14nf / 南方))
                :temporal (s14n / 今年))))
        :op2 (s14y / 容易-01 :aspect state
            :ARG0 (s14g / 感冒-01 :aspect performance
                :ARG0 (s14xs / 学生
                    :mod (s14bt / 批 :ord (ordinal-entity :value 1))
                    :ARG0-of (s14tx / 体验-01 :aspect performance :ARG1 (s14wn / 寒冬)))))))

# ::snt 15
# sentence level graph:
(s15o / 令-01 :aspect performance
    :ARG0 (s15h / 习惯-01 :aspect state
        :ARG0 (s15z / 中学 :mod (s15b / 部分))
        :ARG1 (s15q / 强制-01 :aspect performance :ARG0 s15z :ARG1 (s15cl / 校服))
        :temporal (s15gg / 过去))
    :ARG1 (s15xs / 学生)
    :ARG2 (s15nc / 容易-01 :aspect state :polarity -
        :ARG0 (s15bn / 保暖-01 :aspect state :ARG0 s15xs)
        :place (s15yt / 天气 :mod (s15yn / 严寒))))

# ::snt 16
# sentence level graph:
(s16p / 提醒-01 :aspect performance
    :ARG0 (s16d / 部门 :mod (s16e / 教育))
    :ARG1 (s16x / 学校)
    :ARG2 (s16id / identity-91 :aspect state
        :ARG1 (s16an / 安全 :mod (s16sx / 学生))
        :ARG2 (s16t / 任务 :mod (s16sp / 首要)))
    :temporal (s16ap / 安排-01 :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17x / 下达-01 :aspect performance
        :ARG0 (s17e / 教育局 :mod (s17qz / city :name (s17qn / name :op1 "泉州")))
        :ARG1 (s17t / 通知)
        :mod (s17al / 也))
    :op2 (s17y / 禁止-01 :aspect performance
        :ARG0 s17e
        :ARG1 (s17qq / 强迫-01 :aspect performance
            :ARG0 (s17xs / 校方)
            :ARG1 (s17st / 学生)
            :ARG2 (s17cz / 穿-01 :aspect performance :ARG0 s17st :ARG1 (s17xi / 校服))))
    :op3 (s17z / 保障-01 :aspect performance
        :ARG0 (s17th / thing :refer-number singular)
        :ARG1 (s17zh / 做足-00 :aspect performance :manner (s17ji / 及时) :ARG1 (s17fh / 防护))
        :temporal (s17x2 / 经历-01 :aspect performance :polarity - :ARG0 s17st :ARG1 (s17cl / 寒潮))))

# ::snt 18
# sentence level graph:
(s18j / 建议-01 :aspect performance
    :ARG0 (s18e / 专家)
    :ARG1 (s18yl / 有利于-00 :aspect state
        :ARG0 (s18or / or
            :op1 (s18y / 延后-01 :aspect performance
                :ARG0 (s18xx / 学校)
                :ARG1 (s18ri / 日期 :mod (s18rx / 返校-01 :aspect performance))
                :manner (s18sd / 适度))
            :op2 (s18pn / 安排-01 :aspect performance
                :ARG0 s18xx
                :ARG1 (s18fp2 / 返校-01 :aspect performance :manner (s18fp / 分批))))
        :ARG1 (s18sh / 适应-01 :aspect performance :ARG0 (s18st / 学生))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
        (s1b :overlap s1t)
        (s1t :before s1x)
        (document-creation-time :before s2y)
        (s2y :overlap s2q)
        (document-creation-time :before s3y)
        (document-creation-time :before s4y)
        (document-creation-time :before s6f)
        (document-creation-time :before s8q)
        (document-creation-time :before s9p)
        (document-creation-time :before s10p)
        (s10p :overlap s10x)
        (document-creation-time :before s12y)
        (document-creation-time :before s12dt)
        (s12dt :overlap s12y)
        (document-creation-time :before s13a)
        (document-creation-time :before s14p)
        (s14p :overlap s14x)
        (document-creation-time :before s15o)
        (s15o :overlap s15h)
        (document-creation-time :before s16p)
        (document-creation-time :before s17x)
        (document-creation-time :before s18j))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s1t)
        (author :full-affirmative s1x)
        (author :full-affirmative s1dl)
        (author :full-affirmative s2y)
        (author :full-affirmative s2q)
        (author :full-affirmative s2r)
        (author :full-affirmative s2c)
        (author :full-affirmative s3y)
        (author :full-affirmative s3dl)
        (author :full-affirmative s3in)
        (author :full-affirmative s3hd)
        (author :full-affirmative s4y)
        (author :full-affirmative s4t)
        (author :full-negative s4q)
        (author :full-affirmative s4r)
        (author :full-affirmative s4c)
        (author :full-affirmative s4z)
        (author :full-affirmative s5cw)
        (author :full-negative s5n)
        (author :full-affirmative s5t)
        (author :full-affirmative s5i)
        (author :full-affirmative s5q2)
        (author :full-affirmative s5c)
        (author :full-negative s5ne)
        (author :full-affirmative s5bw)
        (author :full-affirmative s6f)
        (author :full-affirmative s6fa)
        (author :full-affirmative s6yq)
        (author :full-affirmative s6c)
        (author :full-affirmative s6k)
        (author :full-affirmative s8q)
        (author :full-negative s8f)
        (author :full-affirmative s8c2)
        (author :full-affirmative s8r)
        (author :full-affirmative s9p)
        (author :full-affirmative s9h)
        (author :full-affirmative s9z)
        (author :full-negative s9f)
        (author :full-affirmative s9xi)
        (author :full-affirmative s9m)
        (author :partial-affirmative s9do)
        (author :full-affirmative s10p)
        (author :full-affirmative s10x)
        (author :full-affirmative s10y)
        (author :full-affirmative s10g)
        (author :full-affirmative s10hm)
        (author :full-affirmative s11e)
        (author :full-affirmative s11q)
        (author :full-affirmative s11c)
        (author :full-affirmative s11zz)
        (author :full-affirmative s11tt)
        (author :full-affirmative s12y)
        (author :full-affirmative s12tx)
        (author :full-affirmative s12rr)
        (author :full-affirmative s12zb)
        (author :full-negative s12qz)
        (author :full-affirmative s12bx)
        (author :full-affirmative s12cz)
        (author :full-affirmative s12yi)
        (author :partial-affirmative s12tp)
        (author :partial-affirmative s12bh)
        (author :full-affirmative s13a)
        (author :full-negative s13bm)
        (author :full-affirmative s13cw)
        (author :full-affirmative s13ss)
        (author :full-affirmative s14p)
        (author :full-affirmative s14x)
        (author :full-affirmative s14cx)
        (author :full-affirmative s14y)
        (author :full-affirmative s14g)
        (author :full-affirmative s14tx)
        (author :full-affirmative s15o)
        (author :full-affirmative s15h)
        (author :full-affirmative s15q)
        (author :full-negative s15nc)
        (author :full-affirmative s15bn)
        (author :full-affirmative s16p)
        (author :full-affirmative s16id)
        (author :full-affirmative s16ap)
        (author :full-affirmative s17x)
        (author :full-affirmative s17y)
        (author :full-affirmative s17qq)
        (author :full-affirmative s17cz)
        (author :full-affirmative s17z)
        (author :full-negative s17x2)
        (author :full-affirmative s17zh)
        (author :full-affirmative s18j)
        (author :full-affirmative s18yl)
        (author :full-affirmative s18y)
        (author :full-affirmative s18pn)
        (author :full-affirmative s18fp2)
        (author :full-affirmative s18sh))
    :coref ((s1k :same-entity s3g2)
        (s3g2 :same-entity s7gc)
        (s7gc :same-entity s8c)
        (s8c :same-entity s9c)
        (s9c :same-entity s12c)
        (s8j :same-entity s9j)
        (s9j :same-entity s12j)
        (s2x :same-entity s4x)
        (s2s :same-entity s4s)
        (s4d :same-entity s11d)
        (s11d :same-entity s16d)
        (s10e :same-entity s14e)
        (s14e :same-entity s18e)
        (s1c :same-entity s3c)))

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
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着; 随着 :op1 袭击-01 ... (4 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :temporal 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; and :op2 打破-01; 打破-01 :ARG0 降温-02; 降温-02; 降温-02 :aspect performance; 降温-02 :ARG1 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市" ... (6 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒 ... (7 more)
  you have, the gold does not: 引发-01 :ARG0 exist-91; exist-91; exist-91 :ARG2 强制-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 环境 :mod 严寒; 严寒; 穿-01 :aspect performance; 穿-01 :ARG0 学生; 穿-01 :temporal 下; 下; 下 :op1 寒潮; 强制-01 :condition 面对-01 ... (4 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :temporal 今年; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :ARG1 and; and; and :op1 province; and :op2 city; and :op3 等; 等; 温 :mod 今年; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低 ... (3 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :temporal 面对-01; 面对-01; 面对-01 :ARG1 学生; 返校-01 :ARG0 学生; 返校-01; 返校-01 :mod 天气; 天气; 天气 :mod 寒冷; 寒冷; 返校-01 :unit 次 ... (15 more)
  you have, the gold does not: and :op1 发出-01; and :op2 要求-01; 要求-01; 要求-01 :aspect state; 要求-01 :ARG0 部门; 要求-01 :ARG1 学校; 要求-01 :ARG2 强迫-01; 强迫-01 :aspect performance; 强迫-01 :ARG0 学校; 穿-01 :aspect performance; 穿-01 :ARG0 学生; and :op3 重视-01; 重视-01 :aspect state; 重视-01 :ARG0 部门 ... (1 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91 :ARG1 and; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; and :op2 提供-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 提供-01 :aspect process; but-91 :ARG2 投诉-01; 家长 :quant 有 ... (11 more)
  you have, the gold does not: 强制-01 :aspect performance; 强制-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner 外; 外; and :op2 but-91; but-91 :ARG1 exist-91; exist-91; exist-91 :ARG2 提供-01; 提供-01 :aspect performance; 提供-01 :ARG0 校; 校; 提供-01 :ARG1 保暖服; 保暖服 ... (14 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: and; and :op1 表示-01; 表示-01 :aspect performance; 表示-01 :ARG0 学生; 表示-01 :ARG1 要求-03; 要求-03; 要求-03 :aspect performance; 要求-03 :quote 表示-01; 要求-03 :ARG0 学校; 要求-03 :ARG1 外套; 要求-03 :manner 外; and :op2 酷似-01
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: 温 :mod city; 温 :quant value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 度; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit 度; 度
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; name; name :op1 "广州市" ... (1 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 要求-01 :polarity -; 要求-01 :aspect state; 要求-01 :ARG1 学生; 要求-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner 统一; 穿-01 :temporal 返校-01; 返校-01 :aspect performance; 返校-01 :ARG0 学生
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but :op1 要求-02; 要求-02 ... (13 more)
  you have, the gold does not: and-but :op1 回应-01; 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :ARG1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; 面对-01 :aspect state; 情况 :mod 此; 促进-01 :aspect process; 做好-01 :aspect process; 做好-01 :ARG1 保暖 ... (1 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 下跌-01 :quote 指出-01; 下跌-01 :ARG0 气温; 气温 :possessor 地区; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 幅度 :mod 壮观; and :op2 感冒-01; 感冒-01 :aspect performance; 感冒-01 :quote 指出-01; 返校生 :mod 首批; 首批 ... (2 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (10 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :aspect performance; 影响-01 :ARG0 强制-01; 强制-01 :aspect performance; 指引-01 :ARG2 至上; 至上; 至上 :mod 生命; 生命; and :op3 强调-01; 强调-01; 强调-01 :aspect performance; 强调-01 :ARG0 部门; 强调-01 :ARG1 体验; 体验 ... (2 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and; and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 表示-01 :ARG1 and; and; and :op1 提醒-01; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 ... (41 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 表示-01 :ARG1 and-but; and-but; and-but :op1 提醒-01; 提醒-01 :quote 表示-01; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 通知-01 :aspect performance; 返校-01 :aspect performance; 返校-01 :ARG0 学生; 提醒-01 :ARG2 保暖 ... (19 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 学校 :unit 所; 所; 学校 :place city; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual ... (4 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :aspect performance; 呼吁-02 :ARG0 学校; 学校 :mod city; 呼吁-02 :mod 同样; 呼吁-02 :ARG1 穿-01; 穿-01 :aspect performance; 穿-01 :polarity -; 穿-01 :quote 呼吁-02; 穿-01 :temporal 近期
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 体验-01 ... (8 more)
  you have, the gold does not: 指出-01 :aspect performance; 指出-01 :ARG1 and; and; and :op1 速度; 降温-01 :ARG1 地区; have-mod-91 :ARG1 速度; have-mod-91; have-mod-91 :aspect state; have-mod-91 :ARG2 异常; 异常; and :op2 感冒-01; 感冒-01 :aspect performance; 感冒-01 :quote 指出-01; 感冒-01 :ARG0 学生 ... (8 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :temporal 过去; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 令-01 :ARG2 保暖-01; 保暖-01; 保暖-01 :place 天气; 天气 :mod 寒 ... (6 more)
  you have, the gold does not: 令-01 :aspect performance; 令-01 :ARG0 习惯-01; 习惯-01 :aspect state; 强制-01 :aspect performance; 强制-01 :ARG0 中学; 强制-01 :ARG1 校服; 强制-01 :temporal 过去; 令-01 :ARG2 保暖; 保暖; 保暖 :polarity -; 保暖 :ARG1 学生; 保暖 :place 天气; 天气 :mod 严寒; 严寒
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; 提醒-01 :condition 安排-01; 安排-01 :aspect performance
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; and :op3 保障-01; 保障-01 ... (22 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 日期 :mod 返校; 返校; 延后-01 :manner 适度; 延后-01 :aspect performance; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 延后-01 :aspect process; 延后-01 :quote 建议-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; 延后-01 :mod 适度; 安排-01 :aspect process; 安排-01 :quote 建议-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :aspect process; 返校-01 :mod 分批; and :op3 有利于-01; 有利于-01 ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 带来-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)); (author :full-affirmative 面对-01(s4)); (author :full-affirmative 要求-02(s4)); (author :full-affirmative 学校(s4)) ... (123 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (author :full-affirmative exist-91(s2)); (city(s1) :same-entity city(s3)); (province(s1) :same-entity province(s3)); (document-creation-time :overlap 发出-01(s4)); (author :full-affirmative 要求-01(s4)); (author :full-affirmative 穿-01(s4)); (学校(s2) :same-entity 学校(s4)); (学生(s2) :same-entity 学生(s4)); (穿-01(s2) :same-event 穿-01(s4)); (author :full-affirmative exist-91(s5)); (author :full-affirmative 强制-01(s5)); (author :full-affirmative 穿-01(s5)); (author :full-affirmative 要求-03(s6)); (city(s3) :same-entity city(s7)); (document-creation-time :overlap 强调-01(s8)); (author :full-affirmative 要求-01(s8)); (学生(s4) :same-entity 学生(s8)); (author :full-affirmative 促进-01(s9)); (government-organization(s8) :same-entity government-organization(s9)); (author :full-affirmative 强调-01(s11)); (document-creation-time :before date-entity(s12)); (date-entity(s12) :overlap 表示-01(s12)); (author :full-negative 强制-01(s12)); (author :full-affirmative 必须-01(s12)); (government-organization(s9) :same-entity government-organization(s12)); (document-creation-time :overlap 呼吁-02(s13)); (author :full-affirmative 呼吁-02(s13)) ... (9 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着; 随着 :op1 袭击-01 ... (4 more)
  you have, the gold does not: 打破-01 :ARG0 至-01; 至-01; 至-01 :aspect performance; 至-01 :ARG1 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市"; 气温 :manner 急骤; 急骤; 至-01 :goal temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 至-01 :cause 袭击-01 ... (4 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 面对-01; 面对-01 :ARG1 学生 ... (9 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 返校-01 :mod 首次; 首次; 环境 :mod 严寒; 严寒; 穿-01 :aspect performance; 穿-01 :ARG0 学生; 穿-01 :temporal 寒潮; 引发-01 :ARG1 关注; 关注; 关注 :mod 广泛
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :aspect state; include-91 :ARG1 None; None; None :op1 province; None :op2 city; None :op3 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :aspect state ... (4 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 面对-01; 面对-01 :ARG1 学生; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首 ... (12 more)
  you have, the gold does not: and :op1 发出-01; 部门 :mod 多地; 多地; 发出-01 :ARG1 要求-01; 要求-01; 要求-01 :aspect performance; 要求-01 :ARG0 部门; 要求-01 :ARG1 学校; 要求-01 :ARG2 强迫-01; 强迫-01 :aspect performance; 强迫-01 :ARG0 学校; 返校-01 :aspect performance; 返校-01 :mod 首次; 首次 ... (7 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91 :ARG1 and; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; and :op2 提供-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有 ... (9 more)
  you have, the gold does not: 强制-01 :aspect performance; 强制-01 :ARG1 校服; 强制-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner 外; 外; and :op2 but-91; but-91 :ARG1 提供-01; 提供-01 :aspect performance; 提供-01 :ARG0 校; 校; 提供-01 :ARG1 保暖服; 保暖服; 投诉-01 :ARG1 and ... (11 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: and; and :op1 表示-01; 表示-01 :aspect performance; 表示-01 :ARG0 学生; 表示-01 :ARG1 要求-03; 要求-03; 要求-03 :aspect performance; 要求-03 :ARG0 学校; 要求-03 :ARG1 穿-01; 穿-01; 穿-01 :aspect performance; 穿-01 :ARG1 外套; 穿-01 :manner 外; and :op2 酷似-01
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: 温 :possessor city; 温 :quant value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :ARG0 学生; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; 强调-01 :ARG0 government-organization ... (5 more)
  you have, the gold does not: 教育局 :mod city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :aspect performance; 强制-01 :polarity -; 强制-01 :ARG0 教育局; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner 统一; 穿-01 :temporal 返校-01 ... (2 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 教育局 :place city; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制; 要求-02 :polarity -; 做好-01 :ARG1 and ... (11 more)
  you have, the gold does not: and :op1 回应-01; 教育局 :mod city; 回应-01 :ARG1 情况; 情况 :mod 此; and :op2 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :aspect performance; and :op3 and-but; and-but :op1 强制-01; 强制-01; 强制-01 :aspect performance; 强制-01 :polarity -; 强制-01 :ARG0 教育局; 强制-01 :ARG2 穿-01 ... (6 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 下跌-01 :ARG0 气温; 气温 :possessor 地区; 地区 :mod 南方; 下跌-01 :temporal 今年; 下跌-01 :ARG1 幅度; have-mod-91 :ARG1 幅度; have-mod-91; have-mod-91 :aspect state; have-mod-91 :ARG2 壮观; and :op2 容易-01; 容易-01 ... (5 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (9 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :aspect performance; 影响-01 :ARG0 强制-01; 强制-01 :aspect performance; 指引-01 :ARG2 至上; 至上; 至上 :mod 生命; 生命; and :op3 重视-01; 重视-01; 重视-01 :aspect performance; 重视-01 :ARG0 部门; 重视-01 :ARG1 体验-01; 体验-01 :aspect performance ... (1 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: 教育局 :place city; 表示-01 :ARG1 and; and; and :op1 提醒-01; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG1 学生; 注意-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :aspect state; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01 ... (30 more)
  you have, the gold does not: 教育局 :mod city; 表示-01 :ARG1 and-but; and-but; and-but :op1 提醒-01; 学校 :mod 各; 提醒-01 :temporal 返校-01; 返校-01 :aspect performance; 提醒-01 :ARG2 注意-01; 注意-01 :aspect performance; 注意-01 :ARG1 保暖; 保暖; and-but :op2 强制-01; 强制-01; 强制-01 :aspect performance ... (11 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 学校 :unit 所; 所; 学校 :quant 多; 多; 学校 :place city; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课 ... (6 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :aspect performance; 呼吁-02 :ARG0 学校; 学校 :mod city; 学校 :quant 多所; 多所; 呼吁-02 :mod 同样; 呼吁-02 :ARG1 必须-01; 必须-01; 必须-01 :aspect state; 必须-01 :polarity -; 必须-01 :temporal 近期; 必须-01 :ARG1 穿-01; 穿-01 :aspect performance ... (4 more)
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 容易-01 :cause 异常-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual; 异常-01 :temporal 年; 年 ... (2 more)
  you have, the gold does not: 指出-01 :aspect performance; 指出-01 :ARG1 and; and; and :op1 异常-01; 异常-01 :ARG0 速度; 降温-01 :ARG1 地区; 降温-01 :temporal 今年; 今年; and :op2 容易-01; 容易-01 :aspect state; 容易-01 :ARG0 感冒-01; 感冒-01 :aspect performance; 感冒-01 :ARG0 学生; 学生 :mod 批 ... (5 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 令-01 :ARG2 保暖-01; 保暖-01 :place 天气; 天气 :mod 寒; 寒 ... (5 more)
  you have, the gold does not: 令-01 :aspect performance; 令-01 :ARG0 习惯-01; 习惯-01 :aspect state; 中学 :mod 部分; 强制-01 :aspect performance; 强制-01 :ARG0 中学; 强制-01 :ARG1 校服; 令-01 :ARG2 容易-01; 容易-01; 容易-01 :aspect state; 容易-01 :polarity -; 容易-01 :ARG0 保暖-01; 保暖-01 :aspect state; 保暖-01 :ARG0 学生 ... (3 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :mod 学生; 任务 :mod 首要; 提醒-01 :temporal 安排-01; 安排-01 :aspect performance
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state
  you have, the gold does not: and; and :op1 下达-01; 教育局 :mod city; city; city :name name; name; name :op1 "泉州"; and :op2 禁止-01; 禁止-01 :ARG0 教育局; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; and :op3 保障-01; 保障-01; 保障-01 :aspect performance ... (17 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利于-00; 有利于-00; 有利于-00 :aspect state; 有利于-00 :ARG0 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :aspect performance; 返校-01 :manner 分批 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 面对-01(s4)); (author :full-affirmative 要求-02(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)) ... (95 more)
  you have, the gold does not: (document-creation-time :before 打破-01(s1)); (打破-01(s1) :overlap 至-01(s1)); (至-01(s1) :before 袭击-01(s1)); (author :full-affirmative 至-01(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :overlap 强制-01(s2)); (document-creation-time :before 迎来-01(s3)); (author :full-affirmative include-91(s3)); (author :full-affirmative have-degree-91(s3)); (city(s1) :same-entity city(s3)); (寒潮(s1) :same-entity 寒潮(s3)); (author :full-affirmative 要求-01(s4)); (author :full-affirmative 穿-01(s4)); (学校(s2) :same-entity 学校(s4)); (学生(s2) :same-entity 学生(s4)); (author :full-affirmative 强制-01(s5)); (author :full-affirmative 穿-01(s5)); (author :full-negative 容易-01(s5)); (document-creation-time :before 表示-01(s6)); (author :full-affirmative 要求-03(s6)); (author :full-affirmative 穿-01(s6)); (city(s3) :same-entity city(s7)); (document-creation-time :before 强调-01(s8)); (author :full-negative 强制-01(s8)); (city(s7) :same-entity city(s8)); (author :full-negative 强制-01(s9)); (author :full-affirmative 穿-01(s9)); (author :full-affirmative 促进-01(s9)) ... (36 more)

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
