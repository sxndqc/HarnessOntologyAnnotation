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

- READ FIRST. Most points are lost to graphs the scorer cannot read, not to wrong labels. ONE malformed node makes the WHOLE sentence unreadable, so it scores zero. If you are unsure of a part, leave it out and close the brackets.
  - Malformed nodes seen, all of which zeroed a sentence:
    - `(s2hp / 和平 村` (two words in one node);
    - `:op2? `;
    - `(s13m / 有 ...)`;
    - `(have-org-role-91 :ARG3 …` and `(have-rel-role-91 …` with no variable;
    - `(or :op1 …`, `(and :op1 …` and `(ordinal-entity :value 1)` with no variable;
    - a graph opened with no variable;
    - `...` inside a graph;
    - a role with `?`;
    - a whole graph on one line.
  - EVERY `(` must be followed by `sNx / concept`. This includes `and`, `or`, `have-…-91`, `ordinal-entity`, entity types and name nodes.
  - A bare word as a role value is also lost: `:mod 该`, `:mod 强`, `:unit 度`, `:mod 震源`. Write `:mod (s4g / 该)`. Only numbers, `-`, `+` and attribute values (`performance`, `3rd`, …) may stand without parentheses.
  - Write one node per line, indented. Check every `(` before going on to the next sentence.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Never leave a graph empty or unfinished. Never write a sentence twice.
  - Variables are sN + letters (+ digit). Write the variable, a space, `/`, a space, then the concept.
  - Never write a role that has no child. Never write a string as a node. Never write `:modal-strength` inside a graph.
  - A variable must be defined in its own sentence. Never reuse a variable from another sentence (seen and wrong: `:ARG0 s9fu` in sentence 10).
  - Document-level triples use only variables defined in the graphs.
  - Your answer starts directly with `# ::snt 1`. Write no comments or caveats.
  - Never write English concepts for Chinese words. Seen and wrong: `earthquake` for 地震, `school` for 学校, `system` for 系统. English is allowed only for the abstract concepts and named-entity types of the specification, used with `:name`.
- Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:domain`, `:destination`, `:only`, `:nationality`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:time-after`, `:quote-of`, `:condition-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place, :goal and :possessor. `:end-state` and `:material` are used in the gold.
- Join the clauses under one root.
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-condition-91`, or a role such as :cause, :purpose or :temporal.
  - When one line holds two sentences (two `。`), root it on `and`.
- Cause: the gold now writes a :cause ROLE on the main event, not have-cause-91 / have-reason-91.
  - 因 / 因为 X ，Y → (Y :cause X).
  - 受 X 影响 而 Y → (Y :cause (影响-01 :ARG0 X)).
  - X 致使 Y → (X :cause-of Y).
- Background clauses:
  - X 时 / 当 X 时 / 在 X 时 → (V :temporal (sNt / 时 :op1 X)).
  - 随着 X ，Y → (Y :temporal (sNs / 随着 :op1 X)).
  - X 后 → (后 :op1 X). X 前 → (前 :op1 X). 期间 → (期间 :op1 X).
  - 面对 X ，Y → (Y :condition (面对-01 :ARG1 X)).
  - 在 某些 情况 下 V → (V :condition (情况 :mod 某些)).
- 发生: the latest gold KEPT 发生-01 for 发生 地震 → (发生-01 :ARG1 地震 :place … :temporal date).
  - Root the sentence on 发生-01, not on the earthquake.
  - The first mention may be 地震-01. Later mentions of 地震 used as a noun are a plain node 地震, with no sense and no aspect.
- Event nouns used as arguments or modifiers (地震, 祝福 in 祝福 仪式, 返校 in 返校 日期, 考究, 分析) are plain nouns with no sense and no :aspect.
- Definitional sentences: "X 是 由 A 设计 … 的 一种 Y" → root on the main verb. Use identity-91 only for a plain "X 是 Y".
- Reported speech:
  - The content of 表示 / 称 / 指出 / 认为 is a full event graph under :ARG1.
  - :quote is optional. If you use it, its child must be a defined variable.
- Tokens:
  - Use the Chinese words exactly as written, one node per token. Never merge, translate or replace them.
  - Never split a token.
    - Kept whole: 此前, 婚后, 次年, 当时, 后来, 首款, 本季, 今日, 当日, 十强, 时装周, 节目组, 墙上, 天文学家, 第一夫人, 众人, 剧组, 全军覆没, 幸免于难, 骇人听闻, 大起大落, 本末倒置, 重男轻女, 大操大办, 别具一格, 国家级, 多家, 每人, 民脂民膏.
    - One-token verbs keep their own sense: 刻有-01, 头戴-01, 配有-01, 搭载-01, 迁至-01, 购自-01, 来自-01, 设有-01, 称为-01, 写道-01, 不再-01, 改为-01, 看成-01, 得知-01, 走到-01, 设在-01, 当上-01, 献给-01, 捐出-01, 赶往-01, 附设-01, 破案-01, 贴出-01.
  - Split in the gold:
    - 此后 → :temporal (后 :op1 此);
    - 这时 → (时 :mod 这);
    - 基因工程 → (工程 :mod 基因);
    - 初稿 → (稿 :ord 1);
    - 子公司 → (公司 :mod 子);
    - 反恐 → (反-01 :ARG1 恐);
    - 失踪人口 → (人口 :ARG0-of 失踪-01);
    - 最富 → have-degree-91 :ARG2 富 :ARG3 最;
    - 发行量 → (量 :quant-of 发行-01).
  - Agent nouns:
    - (者 :ARG0-of 读-01 / 袭击-01 / 死-01 / 生还-01 / 伤-01);
    - 受害者 → (者 :ARG1-of 受害-01);
    - 同性恋 者 → (者 :mod 同性恋).
  - Senses:
    - Look up EVERY predicate. The gold wrote -01 even where PropBank has no entry: 失联-01, 半倒-01, 停驶-01, 移除-01, 外宿-01, 接驳-01. Prefer -01 over -00 for ordinary verbs.
    - -00 in the gold: 走散, 掀翻, 穿透, 礼拜, 走失, 认领, 神隐, 失忆, 扣减, 染疫, 一心.
    - Never write 是-01, 但-00 or 有-01.
  - Senses seen in the gold:
    - 视 X 为 Y → 视-01 :ARG0 :ARG1 X :ARG2 Y.
    - 允许 V → (允许-01 :ARG1 V-event). The permitted event is the ARG1; the person is not added as ARG1.
    - 伴侣 结合 → (结合-01 :ARG1 伴侣). 吸引 X (进入 Y) → 吸引-01 :ARG1 X. 呼吁-01. 批准-01 (批准-02 also seen).
    - 要求 V with no person → 要求-01 :ARG1 V. 要求 person V → 要求-02 :ARG1 person :ARG2 V. Never 要求-03.
    - 强制 要求 / 强制 → (要求-01 :manner (强制)). 强制 X 穿 Y → 强制-01 :ARG1 X :ARG2 穿-01.
    - 下跌-01 :ARG1 the thing falling (气温) :ARG2 the amount (幅度). Never ARG0.
    - 易 / 容易 V → (容易-01 :ARG0 person :ARG1 V) or (V :ARG0-of 易-01).
    - 想 办法 → 想-01. 落下-01. 治理-02 / 治理-01. 带-01 :ARG0 :ARG1 event :ARG2 person.
    - 刻有-01 :ARG1 surface :ARG2 thing. 搭载-01 / 配有-01 :ARG1 device :ARG2 part. 头戴-01 :ARG0 :ARG1.
    - 吸引-02 only for "attract X to do V". 为主-01, 指-02, 称-02 (claims), 称-01 (称 X 是 Y).
    - 认为-02 (认为 X 是 Y) and 认为-01 (认为 + clause).
    - 确认-02, 提供-01 / 提供-02, 协助-02, 继续-01, 开始-01, 试图-01, 看-05, 看-10, 必须-01, 同意-01, 希望-01, 了解-02, 认定-02.
  - Adjectives used as predicates take their own sense, never have-mod-91:
    - X 坚定 → 坚定-01 :ARG1 X;
    - X 太 离谱 → (离谱-01 :ARG0 X :degree intensifier);
    - X 异常 → 异常-01 :ARG1 X;
    - 困难-01, 痛苦-01, 有限-01, 少-01.
  - "Same / different" words: 和 X 相同 → 相同-01. 和 X 一样 → 一样-02. 不 一样 → 一样-01 + full-negative. 不同 → 不同-01.
  - Kinship, occupation and role nouns stay plain nouns: 记者, 编辑, 主席, 教宗, 神父, 部长, 委员, 议员, 首相, 教练, 玩家.
  - 上帝, 天主 are plain nouns, never named persons.
  - A heading or title line is a plain noun, with no sense and no aspect.
- Names:
  - One `:opN` per token, as written.
  - Consecutive place-name tokens form ONE name:
    - 台湾 花莲 县 → (county "台湾" "花莲" "县");
    - 花莲 县 秀林 乡 和平 村 → one name with six ops;
    - 全 台 → (region "全" "台").
  - Product, facility or medicine name + generic noun → one name: M2 处理器, Mac 电脑, 连花清瘟 胶囊.
  - Product names in “ ” have no quote ops.
  - Newspapers in 《 》 keep "《" "》". Quoted event titles and 「 」 headlines keep their brackets. TV series, films, books and magazines have no bracket ops.
  - A title right after a personal name is part of the name: 阿笠 博士.
  - A token with · is one op. A pronoun is never a name.
  - People:
    - Real named people → `person` in most gold, individual-person in some. Fictional people → individual-person.
  - Other types:
    - TV series and named concerts → show. Films → work-of-art. Books → book. Video games → game. Devices → product.
    - Football clubs → sports-organization. Stadiums → sports-facility. Bands → social-group.
    - Brands and tech firms → company. Newspapers → newspaper. Universities → university. Parties → political-party. 天主教 → religious-organization. 梵蒂冈 → country.
    - 国会 etc. → government-organization. 圣诞, 元旦 → festival. 欧洲 → continent. 中东 → world-region. 夏威夷 → state.
  - City + office: 广州 市 教育局 / 泉州 教育局 → (教育局 :place (city :name "广州" "市")). The office is a plain noun.
  - A nationality or origin before a noun → :place on the noun.
  - Apposition:
    - 美国 歌手 亚莉安娜 → (person :name … :ARG1-of (identity-91 :ARG2 歌手)).
    - A name in brackets (a translation or abbreviation) → :ARG1-of (identity-91 :ARG2 (person :name …)).
  - Titles: write have-org-role-91 and have-rel-role-91 (NOT -92), as the gold does.
    - 天主教 教宗 方济各 → (person :ARG1-of (have-org-role-91 :ARG2 (religious-organization …) :ARG3 教宗)).
    - Two titles → :ARG3 (and :op1 部长 :op2 总主教).
  - Kinship:
    - X 的 妻子 Y → (Y :ARG1-of (have-rel-role-91 :ARG2 X :ARG4 妻子)).
    - Simple 他 的 弟兄 → (弟兄 :possessor 他).
- Groups:
  - X 等 人 → (人 :ARG2-of (include-91 :ARG1 (and … (等)))).
  - X 、 Y 等 N → (N :example (and X Y)).
  - 无论 是 A 还是 B → (and :op1 A :op2 B).
- "Some" with 有: 有 学校 强制…, 有 学生 发 视频, 有 家长 投诉 → (学校 :quant (sNx / 有)) on the noun. Never write exist-91 for this.
- Pronouns and demonstratives:
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). 您 / 你 → 2nd. 我们 → (person :refer-person 1st :refer-number plural). 咱 … 大家 → incl.
  - 人们 → a plain node (sNx / 人们). Never (person :refer-number plural).
  - 这 / 此 as a pronoun → a plain node (sNx / 这). If it clearly means the event just stated in the same sentence, re-use that event's variable (神父 将 被 允许 …，这 … 具有 意义 → 允许-01 :ARG0-of 具有-01).
  - 该 / 此 / 这 / 这些 → :mod on the noun.
  - 许多 / 部分 / 一些 / 大量 / 各 / 某些 / 所有 → :quant or :mod (sNx / word).
- Units and numbers:
  - A denomination before a noun goes on the noun: 3 美元 金币 → (金币 :quant 3 :unit (美元)). A price standing alone → monetary-quantity.
  - 定价 N → have-value-91 on the product.
  - Classifiers are never dropped: 一份 文件 → :quant 1 :unit (份). 2 则 警报 → :quant 2 :unit (则).
  - Counted people: 17 人 罹难 → (罹难-01 :ARG1 (人 :quant 17)). Use 人, not person. 697 万人 → (人 :quant 6970000).
  - 多地 部门 → (部门 :unit (地 :quant 多)). 多所 学校 → (学校 :unit 所 :quant 多).
  - Ordinal words:
    - 首次 V → (V :unit (次 :ord (首))).
    - 首批 / 第一 批 X → (X :unit (批 :ord (首 / 第一))).
    - 第 5 集 → :ord (ordinal-entity :value 5).
    - 二度 → :frequency 2.
  - 3 天 → temporal-quantity. 25 年前 → (前 :op1 temporal-quantity).
  - 3.3 度 (temperature) → (度 :quant 3.3) or temperature-quantity.
  - 100% → percentage-entity. 16 岁 以下 → :age (以下 :op1 16).
  - Ranks: 销量 第六 高 → have-degree-91 :ARG2 高 :ARG3 (ordinal-entity :value 6).
  - Bounds: 超过 N → 超过-01. 约 100 → (约 :op1 100). 至少 N → at-least.
- Material: 银质 X → (X :material (银质)).
- Dates and times:
  - 当晚 / 今日 / 当日 / 今年 / 近期 → :temporal (sNx / word).
  - Clock time → (date-entity … :time (sNx / h7m58s09)).
  - 1854 至 1889 年 → date-interval. 1930 年代 → :era 1930.
  - 近年 来 → (来 :op1 近年). 自 X 以来 → (以来 :op1 X).
- Modal words:
  - 须 / 必须 → 必须-01 (state).
  - 只能, 无法, 不得不, 要, 将, 宜 → :mod (word) on the event. 宜 has also been seen as 宜-01.
  - 可 / 能 / 可以 + verb → usually no node. Put neutral-affirmative on the event.
  - 不 应 / 不可 / 不能 + V → V :polarity -, with no modal node.
  - 会 ("will") is never a node.
  - 是否 X 还是 Y → umr-choice. 谁 / 什么 → umr-unknown.
- Frequent constructions:
  - 自杀 攻击 → (攻击-01 :manner 自杀-01). 炸弹 袭击 → :instrument 炸弹.
  - Media: 在 Facebook 上 贴 → :place or :medium.
  - Passive 被 / 遭 / 受 / 获 and 把 are never nodes. 请 + imperative → :mode imperative.
  - Victims: 罹难-01, 受伤-01, 死亡-01, 失联-01, 留置-01 → :ARG1. 身亡-01 → :ARG0.
  - 造成 casualties and damage → (造成-01 :ARG0 cause :ARG1 (and casualties) :ARG2 (and damage)).
  - 例如 + clause → (have-example-91 :ARG2 clause).
  - X 是 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 X).
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 并, 都, 均, 却, 已, 已经, 仍, 仍然, 只, 只能, 就, 便, 才, 曾, 甚至, 其中, 原本, 几乎, 更, 则, 同样, 一度, 全面, 临时, 后续.
  - :manner: 亲自, 一同, 纷纷, 秘密, 公开, 陆续, 逐步, 扎实, 自主, 适度.
  - :temporal: 目前, 同时, 最终, 后来, 刚, 正在, 随后, 之后, 其后, 当时, 最近, 最后, 今后, 先, 一直, 事先, 过去.
  - :frequency: 经常, 常, 有时, 每天.
  - 很 / 非常 / 十分 / 太 / 深 → `:degree intensifier`.
  - 最 + adjective → have-degree-91 :ARG3 (最). 更 + adjective → have-degree-91 :ARG3 (更).
- Copulas: 是 / 为 between two nouns → identity-91 (state). 不是 → identity-91 :polarity -.
- 有:
  - Possession → have-91 :ARG1 possessor :ARG2 possessum.
  - "X 有 N 个 Y" → exist-91.
  - X 与 Y 有 关系 → 有-03. 有 能力 → 有-06.
- Discourse connectives:
  - Contrast:
    - X ，但 Y → but-91 :ARG1 X :ARG2 Y.
    - 虽然 X ，但 Y → but-91 :ARG1 Y :ARG2 X.
    - 但 … 却 inside a reported content, and contrasting statements (A 不 是 罪，但 B 是) → contrast-91 :ARG1 :ARG2.
    - 而非 / 而是 → and-but.
  - Sequence: 于是 and news or plot steps → consecutive. Simultaneous facts → and.
  - Condition: 若 X ，Y → have-condition-91 :ARG1 Y :ARG2 X.
  - Purpose: 为 / 为了 / 以 / 以便 + verb → :purpose. 发 视频 表示 … → (发-01 :purpose 表示-01).
  - 除了 X 外 → :subtraction X.
- Negation: 不 / 没 / 未 / 非 / 无 → `:polarity -` on the event, plus (author :full-negative e).
- Aspect:
  - Single past events → performance. Ongoing (正在) → activity.
  - Customs, rules, policies and general statements of what is allowed, forbidden or usually done → habitual. Examples: 允许 / 强制 / 要求 / 执行 / 发行 / 每年.
  - Unrealized goals, purposes and planned events → process.
  - Always state: identity-91, have-91, have-mod-91, exist-91, include-91, have-rel-role-91, have-org-role-91, have-degree-91, have-value-91, modal verbs, adjectives as predicates, 认为, 知道, 喜欢, 刻有, 搭载, 配有.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for every event node, and (author :full-negative e) for every event with :polarity -. e must be a defined EVENT variable. Never a noun, a name, `and` or but-91.
  - 可 / 能 / 可能 / 疑似 → neutral-affirmative. 认为 content → partial-affirmative.
- Temporal triples:
  - Past narration: (document-creation-time :before main event) for each sentence's main event. Within a sentence: (main :overlap e), (main :after e) or (main :before e).
  - With a date: (date-entity :overlap event).
  - Present descriptions → (present-reference :overlap e).
  - Never link an event to itself or to a non-event.
- Coreference: the gold is sparse. Link only named people and organizations, the product or coin and the main repeated event, as a chain.
  - Do not link common nouns (学生, 学校, 神父, 部门, 专家): those triples cost points.
  - Both ends must be defined entity or event nodes, never names, never the same node.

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
            :op1 (s1h2 / city
                :name (s1n / name
                    :op1 "香港"))
            :op2 (s1sz / city
                :name (s1n2 / name
                    :op1 "深圳")))
        :aspect performance)
    :op2 (s1c2 / 出现-01
        :ARG1 (s1w / and
            :op1 (s1w2 / 水浸)
            :op2 (s1q / 倾泻-01
                :ARG1 (s1ls / 山泥)
                :aspect performance))
        :place (s1p / 地
            :quant (s1m / 多))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 影响-01
        :ARG0 (s2c / 云带
            :ARG1-of (s2rm / 残留-01
                :ARG0 (s2f / 风暴
                    :name (s2fn / name
                        :op1 "海葵"))))
        :aspect performance)
    :op2 (s2d / 降-03
        :ARG1 (s2r2 / 暴雨)
        :place (s2q / 区
            :mod (s2hk / city
                :name (s2n / name
                    :op1 "香港"))
            :quant (s2g / 各))
        :mod (s2pt / 普遍)
        :temporal (s2dd / date-entity
            :day 7)
        :aspect performance)
    :op3 (s2w / 涌入-01
        :ARG0 (s2hh / 洪水)
        :ARG1 (s2and / and
            :op1 (s2lb / 大堂
                :part-of (s2st / station
                    :name (s2sn / name
                        :op1 "黄大仙")
                    :mod (s2mtr / company
                        :name (s2mn / name
                            :op1 "港铁"))))
            :op2 (s2yt / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / 中心
            :mod (s3hw / 黄大仙)
            :ARG1-of (s3lj / 邻近-01
                :ARG1 (s3ts / 地铁站)))
        :ARG2 (s3cz / 重灾区
            :quant 1
            :unit (s3g / 个)
            :mod (s3ling / 另))
        :aspect state)
    :op2 (s3sb / 淹没-01
        :ARG1 (s3can / 餐厅
            :place (s3di / 底层
                :mod (s3di2 / 地下)))
        :temporal (s3dt / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3pz / 浸泡-01
        :ARG0 (s3fl / 洪水)
        :ARG1 (s3esc / 扶手电梯)
        :aspect performance)
    :op4 (s3pf / 漂浮-01
        :ARG0 (s3za / 杂物
            :example (s3zz / 桌椅))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4t / 暂停-01
        :ARG1 (s4sv / 服务
            :mod (s4and / and
                :op1 (s4bus / 巴士)
                :op2 (s4tr / 电车))
            :quant (s4all / 所有
                :mod (s4j / 几乎)))
        :mod (s4dou / 都)
        :duration (s4du / temporal-quantity
            :quant (s4sh / 数)
            :unit (s4h / 小时))
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4sv
        :temporal (s4z / 直至
            :op1 (s4pm / date-entity
                :dayperiod 下午))
        :aspect performance)
    :op3 (s4n / 需要-02
        :ARG1 (s4zd / 站点
            :quant (s4m / 多)
            :mod (s4mtr / company
                :name (s4mn / name
                    :op1 "港铁")))
        :ARG2 (s4g / 关闭-01
            :ARG1 s4zd
            :aspect process)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5fa / 发出-01
        :ARG0 (s5tw / 天文台
            :mod (s5jg / 机构
                :mod (s5qx / 气象)))
        :ARG1 (s5sig / 信号
            :mod (s5wan / 警告
                :mod (s5rain / 暴雨))
            :mod (s5cl / and
                :op1 (s5y / 黄色)
                :op2 (s5r / 红色)
                :op3 (s5bk / 黑色)))
        :temporal (s5in / 内
            :op1 (s5tq / temporal-quantity
                :quant 2
                :unit (s5hr / 小时)))
        :manner (s5xj / 相继)
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5bl / 黑雨)
        :duration (s5gt / 超过-01
            :ARG1 (s5x16 / temporal-quantity
                :quant 16
                :unit (s5hh / 小时)))
        :mod (s5yi / 一共)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6q / 启动-01
        :ARG0 (s6gov / 政府)
        :ARG1 (s6sit / 情况
            :mod (s6jd / 极端))
        :mod (s6you / 又)
        :ord (s6o / ordinal-entity
            :value 1)
        :aspect performance)
    :op2 (s6t / 停课-01
        :ARG0 (s6xx / 学校
            :quant (s6qa / 全)
            :mod (s6gang / 港))
        :aspect performance)
    :op3 (s6nd / 需要-01
        :polarity -
        :ARG0 (s6bf / 上班族
            :quant (s6bu / 大部分))
        :aspect state)
    :op4 (s6y / 指-02
        :ARG0 (s6yg / organization
            :name (s6yn / name
                :op1 "医管局")
            :mod (s6yl / 医疗)
            :mod (s6gl / 公立))
        :ARG1 (s6ex / exist-91
            :ARG1 (s6dt / date-entity
                :weekday 星期五
                :dayperiod 下午)
            :ARG2 (s6ren / 人
                :quant 110)
            :aspect state)
        :aspect performance)
    :op5 (s6sh / 受伤-01
        :ARG0 s6ren
        :place (s6rn / 暴雨)
        :aspect performance)
    :op6 (s6sv / 送院-00
        :ARG1 s6ren
        :aspect performance)
    :op7 (s6hm / have-mod-91
        :ARG1 (s6qk / 情况
            :possessor (s6four / 人
                :quant 4))
        :ARG2 (s6yan / 严重)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7lu / 录得-01
        :ARG0 (s7tw / 天文台)
        :ARG1 (s7rain / 雨量
            :quant 158.1
            :unit (s7mm / 毫米)
            :mod (s7hr / 小时
                :mod (s7per / 每)))
        :temporal (s7bt / between
            :op1 (s7d1 / date-entity
                :weekday 星期四
                :dayperiod 晚
                :time (s7h23 / h23m00))
            :op2 (s7mn / date-entity
                :dayperiod 午夜))
        :aspect performance)
    :op2 (s7c / 创下-01
        :ARG0 s7tw
        :ARG1 (s7hd / have-degree-91
            :ARG1 s7rain
            :ARG2 (s7hi / 高)
            :ARG3 (s7zui / 最))
        :temporal (s7sn / 以来
            :op1 (s7y / date-entity
                :year 1884))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8yx / 影响-01
        :ARG0 (s8ray / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name
                :op1 "深圳"))
        :mod (s8sy / 同样)
        :aspect performance)
    :op2 (s8loc / have-place-91
        :ARG1 (s8stn / station
            :name (s8sn / name
                :op1 "深圳"
                :op2 "火车站"))
        :ARG2 (s8lw / city-district
            :name (s8lwn / name
                :op1 "罗湖"))
        :aspect state)
    :op3 (s8zy / 遭遇-01
        :ARG0 (s8ck / 出入口)
        :ARG1 (s8sj / 水浸)
        :mod (s8tg / 同样)
        :aspect performance)
    :op4 (s8kun / 困-01
        :ARG1 (s8pp / 人
            :quant (s8yue / 约
                :op1 100))
        :ARG2 (s8zn / 站内)
        :aspect performance)
    :op5 (s8ss / 停驶-00
        :ARG1 (s8train / 列车
            :ARG1-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (s8duo / 地
                    :quant (s8duo2 / 多))))
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9lu / 录得-01
        :ARG1 (s9ryl / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米))
        :duration (s9tq / temporal-quantity
            :quant 12
            :unit (s9h2 / 小时))
        :temporal (s9d / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9cq / 创下-01
        :ARG1 (s9x / 高
            :mod (s9n / 新))
        :place (s9dl / 地
            :mod (s9dang / 当))
        :mod (s9tg2 / 同样)
        :temporal (s9sin / 以来
            :op1 (s9rec / 纪录))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10bd / 表示-01
        :ARG0 (s10sz / city
            :name (s10szn / name
                :op1 "深圳"))
        :ARG1 (s10kh / 开始-01
            :ARG1 (s10pf / 排洪-01
                :ARG0 s10sz)
            :temporal (s10tm / date-entity
                :time (s10h / h00m15))
            :aspect process)
        :temporal (s10dd / date-entity
            :weekday 星期五
            :dayperiod 午夜)
        :aspect performance)
    :op2 (s10jd / 加大-01
        :ARG0 s10sz
        :ARG1 (s10lf / 流量
            :mod (s10pf2 / 排洪-01
                :aspect performance))
        :temporal (s10hs / 后
            :op1 (s10tq / temporal-quantity
                :quant 3
                :unit (s10xs / 小时)))
        :mod (s10bing / 并)
        :aspect process))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gov / government-organization
            :name (s11gn / name
                :op1 "港府"))
        :ARG1 (s11pf / 排洪-01
            :temporal (s11zl / date-entity
                :time (s11h / h00m00))
            :aspect performance)
        :temporal (s11d / date-entity
            :day 7
            :time (s11h2 / h23m44))
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11jh / 接获-01
            :ARG0 s11off
            :ARG1 (s11tz / 通知
                :source (s11sz / city
                    :name (s11szn / name
                        :op1 "深圳")))
            :temporal (s11zao / 早
                :quant 45
                :unit (s11fen / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lh / 联络-01
        :ARG0 s11off
        :ARG1 (s11bm / 部门
            :quant (s11ge / 各))
        :ARG2 (s11zz / 作-01
            :ARG1 (s11prep / 准备)
            :aspect performance)
        :aspect performance)
    :op4 (s11bh / 表示-01
        :ARG0 s11gov
        :ARG1 (s11rel / 关系-01
            :ARG0 (s11and / and
                :op1 (s11sw / 水浸)
                :op2 (s11pf2 / 排洪-01
                    :aspect performance))
            :mod (s11zj / 直接)
            :polarity -
            :aspect state)
        :mod (s11you / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-01
        :ARG0 (s12gov / government-organization
            :name (s12gn / name
                :op1 "港府"))
        :ARG1 (s12id / identity-91
            :ARG1 (s12yu / 雨势
                :possessor (s12hk / city
                    :name (s12hn / name
                        :op1 "香港")))
            :ARG2 (s12yr / 遇
                :temporal (s12t / temporal-quantity
                    :quant 500
                    :unit (s12nian / 年)))
            :aspect state)
        :aspect performance)
    :op2 (s12dd / 达到-01
        :ARG0 (s12pr / 概率
            :quant 0.002)
        :ARG1 (s12ru / 雨势
            :mod (s12ruo / 如此))
        :frequency (s12mn / temporal-quantity
            :quant 1
            :unit (s12nn / 年))
        :aspect state)
    :op3 (s12yd / 应对-01
        :polarity -
        :mod (s12nan / 难)
        :mod (s12da / 大幅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13c / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13gn / name
                    :op1 "政务司"))
            :ARG3 (s13sc / 司长)))
    :ARG1 (s13rs / have-reason-91
        :ARG1 (s13ye / 预告-01
            :polarity -
            :ARG0 (s13we / person
                :refer-person 1st
                :refer-number plural)
            :mod (s13du / 大幅)
            :aspect state)
        :ARG2 (s13a / and
            :op1 (s13m / have-mod-91
                :ARG1 (s13y / 雨势)
                :ARG2 (s13d / 大
                    :degree intensifier)
                :aspect state)
            :op2 (s13id / identity-91
                :ARG1 (s13ta / thing)
                :ARG2 (s13wy / 遇
                    :temporal (s13nn / temporal-quantity
                        :quant 500
                        :unit (s13nian / 年)))
                :aspect state)
            :op3 (s13ke / 可-02
                :ARG1 (s13yc / 预测-01
                    :ARG1 (s13cd / 程度
                        :mod (s13lo / 低
                            :degree intensifier))
                    :aspect process)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14xj / 宣布-01
        :ARG0 (s14gov / 政府)
        :ARG1 (s14qd / 启动-01
            :ARG0 s14gov
            :ARG1 (s14sit / 状况
                :mod (s14jd / 极端))
            :aspect performance)
        :temporal (s14tm / date-entity
            :dayperiod 清晨
            :time (s14h / h05m30))
        :aspect performance)
    :op2 (s14but / but-91
        :ARG1 (s14hu / 呼吁-01
            :ARG0 s14gov
            :ARG1 (s14emp / 雇主)
            :ARG2 (s14can / 参考-01
                :ARG0 s14emp
                :ARG1 (s14qing / 情况
                    :mod (s14tf / 台风))
                :ARG2 (s14anp / 安排
                    :mod (s14flex / 弹性)
                    :mod (s14gg / 工作))
                :aspect process)
            :mod (s14zhi / 只)
            :aspect performance)
        :ARG2 (s14yq / 要求-02
            :ARG0 s14gov
            :ARG1 (s14sch / 学校
                :quant (s14all / 所有))
            :ARG2 (s14ttk / 停课-01
                :ARG0 s14sch
                :aspect performance)
            :aspect performance))
    :op3 (s14fa / 发出-01
        :ARG0 s14gov
        :ARG1 (s14zy / 指引)
        :temporal (s14z / 直至
            :op1 (s14am / date-entity
                :dayperiod 早上
                :time (s14h7 / h07m00)))
        :mod (s14cai / 才)
        :mod (s14ling / 另)
        :aspect performance)
    :op4 (s14zh / 指-02
        :ARG0 s14zy
        :ARG1 (s14nd / 要求-02
            :polarity -
            :ARG1 (s14yg / 雇员)
            :ARG2 (s14fh / 返回-01
                :ARG1 s14yg
                :place (s14dd / 地点
                    :mod (s14wk / 工作))
                :aspect process)
            :aspect state)
        :aspect performance)
    :op5 (s14jk / 解释-01
        :ARG0 (s14dg / 当局)
        :ARG1 (s14id / identity-91
            :ARG1 s14zy
            :ARG2 (s14zl / 资料
                :mod (s14bc / 补充))
            :aspect state)
        :aspect performance)
    :op6 (s14zh2 / 指-02
        :ARG0 s14dg
        :ARG1 (s14hm / have-mod-91
            :ARG1 (s14jz / 机制)
            :ARG2 (s14yx / 行之有效)
            :aspect state)
        :aspect performance)
    :op7 (s14hw / 回应-01
        :polarity -
        :ARG0 s14dg
        :mod (s14zm / 正面)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15sy / 使用-01
        :polarity -
        :ARG1 (s15sys / 系统
            :mod (s15em / 紧急)
            :mod (s15sms / 短讯)
            :ARG1-of (s15bu / 搭建-01)
            :other-role (s15mq / monetary-quantity
                :quant 150000000
                :unit (s15hk / 港元)))
        :place (s15rain / 暴雨)
        :aspect performance)
    :op2 (s15sh / 说-01
        :ARG0 (s15xp / individual-person
            :name (s15xn / name
                :op1 "卓永兴")
            :ARG1-of (s15hr / have-org-role-91
                :ARG2 (s15gw / government-organization
                    :name (s15wsn / name
                        :op1 "政务司"))
                :ARG3 (s15sc / 司长
                    :mod (s15fu / 副))))
        :ARG1 (s15rw / 认为-01
            :ARG0 (s15w / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15zh / 知道-01
                :ARG0 (s15gong / 公众
                    :quant (s15all / 所有)
                    :mod (s15qx / 清醒))
                :ARG1 (s15jiang / 降-03
                    :ARG1 (s15bao / 暴雨)
                    :aspect performance)
                :aspect state)
            :aspect state)
        :aspect performance)
    :op3 (s15xu / 需要-01
        :polarity -
        :ARG1 (s15use / 使用-01
            :ARG1 s15sys
            :ARG2 (s15gc / 告知-01
                :ARG1 (s15qk / 情况
                    :mod (s15ms / 明显)
                    :mod (s15ru / 如此))
                :ARG2 (s15shim / 市民)
                :aspect performance)
            :aspect performance)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (s1c :overlap s2d)
               (document-creation-time :before s2dd)
               (s2dd :overlap s2d)
               (document-creation-time :before s3dt)
               (s3dt :overlap s3sb)
               (document-creation-time :before s7bt)
               (s7bt :overlap s7lu)
               (document-creation-time :before s9d)
               (s9d :overlap s9lu)
               (document-creation-time :before s10dd)
               (s10dd :overlap s10bd)
               (document-creation-time :before s11d)
               (s11d :overlap s11yg)
               (document-creation-time :before s6dt)
               (s6dt :overlap s6ex)
               (document-creation-time :before s14tm)
               (s14tm :overlap s14xj))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1c2)
            (author :full-affirmative s1q)
            (author :full-affirmative s2y)
            (author :full-affirmative s2d)
            (author :full-affirmative s2w)
            (author :full-affirmative s3i)
            (author :full-affirmative s3lj)
            (author :full-affirmative s3sb)
            (author :full-affirmative s3pz)
            (author :full-affirmative s3pf)
            (author :full-affirmative s4t)
            (author :full-affirmative s4r)
            (author :full-affirmative s4n)
            (author :full-affirmative s4g)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5w)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-negative s6nd)
            (author :full-affirmative s6y)
            (author :full-affirmative s6ex)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6sv)
            (author :full-affirmative s6hm)
            (author :full-affirmative s7lu)
            (author :full-affirmative s7c)
            (author :full-affirmative s7hd)
            (author :full-affirmative s8yx)
            (author :full-affirmative s8loc)
            (author :full-affirmative s8zy)
            (author :full-affirmative s8kun)
            (author :full-affirmative s8ss)
            (author :full-affirmative s8kw)
            (author :full-affirmative s9lu)
            (author :full-affirmative s9cq)
            (author :full-affirmative s10bd)
            (author :full-affirmative s10kh)
            (author :full-affirmative s10pf)
            (author :full-affirmative s10jd)
            (author :full-affirmative s10pf2)
            (author :full-affirmative s11yg)
            (author :full-affirmative s11pf)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11jh)
            (author :full-affirmative s11lh)
            (author :full-affirmative s11zz)
            (author :full-affirmative s11bh)
            (author :full-negative s11rel)
            (author :full-affirmative s11pf2)
            (s11gov :neutral-affirmative s11rel)
            (author :full-affirmative s12x)
            (author :full-affirmative s12id)
            (author :full-affirmative s12dd)
            (author :full-negative s12yd)
            (author :full-affirmative s13s)
            (author :full-affirmative s13m)
            (author :full-affirmative s13id)
            (author :full-affirmative s13ke)
            (author :full-negative s13ye)
            (s13c :neutral-affirmative s13yc)
            (author :full-affirmative s14xj)
            (author :full-affirmative s14qd)
            (author :full-affirmative s14hu)
            (author :full-affirmative s14can)
            (author :full-affirmative s14yq)
            (author :full-affirmative s14ttk)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14zh)
            (author :full-negative s14nd)
            (author :full-affirmative s14fh)
            (author :full-affirmative s14jk)
            (author :full-affirmative s14id)
            (author :full-affirmative s14zh2)
            (author :full-affirmative s14hm)
            (author :full-negative s14hw)
            (author :full-negative s15sy)
            (author :full-affirmative s15sh)
            (author :full-affirmative s15rw)
            (author :full-affirmative s15zh)
            (author :full-affirmative s15jiang)
            (author :full-negative s15xu)
            (author :full-affirmative s15use)
            (author :full-affirmative s15gc)
            (s15w :full-affirmative s15zh))
    :coref ((s1h2 :same-entity s2hk)
            (s2hk :same-entity s12hk)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s5tw :same-entity s7tw)
            (s6gov :same-entity s14gov)
            (s11gov :same-entity s12gov)
            (s12yu :same-entity s13y)
            (s1w2 :same-entity s8sj)
            (s6q :same-event s14qd)
            (s6t :same-event s14ttk)
            (s10pf :same-event s11pf)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 重创-01
        :ARG0 (s1r / 暴雨)
        :ARG1 (s1a2 / and
            :op1 (s1hk / city
                :name (s1n / name
                    :op1 "香港"))
            :op2 (s1sz / city
                :name (s1n2 / name
                    :op1 "深圳")))
        :aspect performance)
    :op2 (s1c2 / 出现-01
        :ARG0 (s1dd / 多地)
        :ARG1 (s1a3 / and
            :op1 (s1sh / 水浸)
            :op2 (s1q / 倾泻-01
                :ARG1 (s1ms / 山泥)
                :aspect performance))
        :aspect performance)
    :op3 (s1c3 / 启动-01
        :ARG0 s1hk
        :ARG1 (s1ec / 情况
            :mod (s1jd / 极端))
        :duration (s1t / temporal-quantity
            :quant 16
            :unit (s1h / 小时))
        :aspect performance)
    :op4 (s1c4 / 形容-01
        :ARG0 (s1dg / 当局)
        :ARG1 (s1ys / 雨势)
        :ARG2 (s1yr / 遇
            :quant 1
            :mod (s1wn / 五百年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 影响-01
        :ARG0 (s2yd / 云带
            :mod (s2hd / 海葵)
            :mod (s2cy / 残留))
        :ARG1 (s2q / 区
            :mod (s2hk / city
                :name (s2n / name
                    :op1 "香港"))
            :mod (s2ge / 各))
        :aspect performance)
    :op2 (s2j / 降-03
        :ARG1 (s2bl / 暴雨)
        :temporal (s2d / date-entity
            :day 7)
        :manner (s2pu / 普遍)
        :aspect performance)
    :op3 (s2c / 涌入-01
        :ARG0 (s2h / 洪水)
        :ARG1 (s2a3 / and
            :op1 (s2dt / 大堂
                :part-of (s2st / station
                    :name (s2sn / name
                        :op1 "黄大仙")
                    :mod (s2mt / 港铁)))
            :op2 (s2yt / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3hc / 中心
            :mod (s3hd / location
                :name (s3hn / name
                    :op1 "黄大仙"))
            :mod (s3sta / 地铁站))
        :ARG2 (s3cw / 重灾区
            :mod (s3ye / 另)
            :quant 1
            :unit (s3g / 个))
        :aspect state)
    :op2 (s3sub / 淹没-01
        :ARG1 (s3cy / 餐厅
            :mod (s3dx / 底层
                :mod (s3di / 地下)))
        :temporal (s3d / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3js / 浸泡-01
        :ARG0 (s3hw / 洪水)
        :ARG1 (s3ft / 电梯
            :mod (s3fs / 扶手))
        :aspect performance)
    :op4 (s3pf / 漂浮-01
        :ARG0 (s3zw / 杂物
            :example (s3zy / 桌椅))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4t / 暂停-01
        :ARG1 (s4s / 服务
            :mod (s4bd / and
                :op1 (s4bus / 巴士)
                :op2 (s4tr / 电车))
            :mod (s4js / 所有)
            :mod (s4jh / 几乎)
            :place (s4hk / city
                :name (s4n / name
                    :op1 "香港")))
        :duration (s4du / temporal-quantity
            :quant 数
            :unit (s4xs / 小时))
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4s
        :temporal (s4z / 直到
            :op1 (s4pm / date-entity
                :dayperiod 下午))
        :aspect performance)
    :op3 (s4x / 需要-02
        :ARG0 (s4zd / 站点
            :mod (s4mtr / 港铁)
            :quant (s4qm / 多))
        :ARG2 (s4cl / 关闭-01
            :ARG1 s4zd
            :aspect process)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / organization
            :name (s5n / name
                :op1 "天文台")
            :mod (s5qx / 气象机构))
        :ARG1 (s5x / 信号
            :mod (s5hl / 警告)
            :mod (s5hy / 黄色)
            :mod (s5hr / 红色)
            :mod (s5hk / 黑色)
            :mod (s5bl / 暴雨))
        :temporal (s5tq / temporal-quantity
            :quant 2
            :unit (s5h / 小时))
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5hei / 黑雨)
        :duration (s5ch / 超过-01
            :ARG1 (s5ti / temporal-quantity
                :quant 16
                :unit (s5h2 / 小时))
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6q / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6ec / 情况
            :mod (s6jd / 极端))
        :ord (s6o / ordinal-entity
            :value 1)
        :mod (s6you / 又)
        :aspect performance)
    :op2 (s6t / 停课-01
        :ARG0 (s6xx / 学校
            :mod (s6qg / 全)
            :mod (s6gg / 港))
        :aspect performance)
    :op3 (s6xu / 需要-01
        :polarity -
        :ARG0 (s6sb / 上班族
            :quant (s6dbf / 大部分))
        :ARG1 (s6sb2 / 上班-01
            :ARG0 s6sb
            :aspect performance)
        :aspect state)
    :op4 (s6zhi / 指-02
        :ARG0 (s6yg / organization
            :name (s6yn / name
                :op1 "医管局")
            :mod (s6yl / 医疗)
            :mod (s6gy / 公立))
        :ARG1 (s6ex / exist-91
            :ARG1 (s6fr / date-entity
                :weekday 星期五
                :dayperiod 下午)
            :ARG2 (s6pp / 人
                :quant 110)
            :aspect state)
        :aspect performance)
    :op5 (s6sh / 受伤-01
        :ARG0 s6pp
        :place (s6rb / 暴雨)
        :aspect performance)
    :op6 (s6sj / 送院-00
        :ARG1 s6pp
        :aspect performance)
    :op7 (s6hm / have-mod-91
        :ARG1 (s6qq / 情况
            :quant 4
            :unit (s6rn / 人))
        :ARG2 (s6yan / 严重)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 录得-01
        :ARG0 (s7t / organization
            :name (s7tn / name
                :op1 "天文台"))
        :ARG1 (s7rr / rate-entity-91
            :ARG1 (s7rq / 雨量
                :quant 158.1
                :unit (s7mm / 毫米))
            :ARG2 (s7hr / 小时))
        :temporal (s7d / date-entity
            :weekday 星期四
            :dayperiod 晚)
        :aspect performance)
    :op2 (s7cs / 创下-01
        :ARG0 s7rr
        :ARG1 (s7jl / 纪录
            :ARG1-of (s7hd / have-degree-91
                :ARG2 高
                :ARG3 最)
            :range (s7yl / 以来
                :op1 (s7y / date-entity
                    :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8r / 暴雨)
        :ARG1 (s8sz / city
            :name (s8n / name
                :op1 "深圳"))
        :manner (s8tg / 同样)
        :aspect performance)
    :op2 (s8wz / 位于-01
        :ARG0 (s8st / station
            :name (s8sn / name
                :op1 "深圳"
                :op2 "火车站"))
        :ARG1 (s8lh / city-district
            :name (s8ln / name
                :op1 "罗湖"))
        :aspect state)
    :op3 (s8yy / 遭遇-01
        :ARG0 (s8cr / 出入口)
        :ARG1 (s8sw / 水浸)
        :mod (s8tg2 / 同样)
        :aspect performance)
    :op4 (s8kn / 困-01
        :ARG1 (s8pp / 人
            :quant (s8yue / 约
                :op1 100))
        :ARG2 (s8zn / 站内)
        :aspect performance)
    :op5 (s8kd / 开往-01
        :ARG0 (s8lc / 列车)
        :ARG1 s8sz
        :ARG2 (s8dd / 地
            :quant (s8duo / 多))
        :aspect performance)
    :op6 (s8tp / 停驶-00
        :ARG1 s8lc
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9l / 录得-01
        :ARG1 (s9rf / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米)
            :duration (s9tq / temporal-quantity
                :quant 12
                :unit (s9hr / 小时)))
        :temporal (s9d / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9cx / 创下-01
        :ARG0 (s9dd / 当地)
        :ARG1 (s9xg / 新高
            :range (s9yl / 以来
                :op1 (s9jl / 纪录)))
        :mod (s9tg / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10bg / 表示-01
        :ARG0 (s10sz / city
            :name (s10n / name
                :op1 "深圳"))
        :ARG1 (s10kai / 开始-01
            :ARG1 (s10px / 排洪-01
                :ARG0 s10sz
                :aspect performance)
            :temporal (s10td / date-entity
                :time (s10h / h0m15))
            :quote s10bg
            :aspect performance)
        :temporal (s10wk / date-entity
            :weekday 星期五
            :dayperiod 午夜)
        :aspect performance)
    :op2 (s10jj / 加大-01
        :ARG0 s10sz
        :ARG1 (s10ll / 流量
            :mod (s10px2 / 排洪-01
                :ARG0 s10sz
                :aspect performance))
        :temporal (s10aft / 后
            :op1 (s10tq / temporal-quantity
                :quant 3
                :unit (s10hh / 小时)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gf / 港府)
        :ARG1 (s11px / 排洪-01
            :temporal (s11zs / date-entity
                :time (s11h / h0m0))
            :aspect performance)
        :temporal (s11d / date-entity
            :day 7
            :time (s11h2 / h23m44))
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11gy / 官员)
        :ARG1 (s11jh / 接获-01
            :ARG0 s11gy
            :ARG1 (s11tz / 通知-01
                :ARG0 (s11sz / city
                    :name (s11n / name
                        :op1 "深圳"))
                :aspect performance)
            :temporal (s11q / 提早
                :op1 (s11mt / temporal-quantity
                    :quant 45
                    :unit (s11mn / 分钟)))
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11gf
        :ARG1 (s11bm / 部门
            :quant (s11ge / 各))
        :ARG2 (s11zb / 准备-01
            :ARG0 s11gf
            :aspect process)
        :aspect performance)
    :op4 (s11bh / 表示-01
        :ARG0 s11gf
        :ARG1 (s11rl / 有-03
            :polarity -
            :ARG0 (s11sw / 水浸
                :mod (s11qd / 多区))
            :ARG1 s11px
            :mod (s11zj / 直接)
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12xs / 形容-01
        :ARG0 (s12gf / 港府)
        :ARG1 (s12ys / 雨势
            :possessor (s12hk / city
                :name (s12n / name
                    :op1 "香港")))
        :ARG2 (s12yr / 遇
            :quant 1
            :mod (s12wn / 五百年))
        :aspect performance)
    :op2 (s12jz / 记载-01
        :ARG1 (s12rf / 雨量)
        :aspect performance)
    :op3 (s12gl / 达到-01
        :ARG0 (s12pr / 概率
            :quant 0.002)
        :ARG1 (s12rs / 雨势
            :mod (s12ru / 如此))
        :aspect performance)
    :op4 (s12yd / 应对-01
        :ARG0 s12gf
        :ARG1 (s12yy / 提早
            :mod (s12fd / 大幅))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13p / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13ro / have-org-role-91
            :ARG2 (s13go / government-organization
                :name (s13gn / name
                    :op1 "政务司"))
            :ARG3 (s13sz / 司长)))
    :ARG1 (s13and / and
        :op1 (s13dm / have-mod-91
            :ARG1 (s13ys / 雨势)
            :ARG2 (s13big / 大
                :degree intensifier)
            :aspect state)
        :op2 (s13id / identity-91
            :ARG1 (s13y / 雨)
            :ARG2 (s13yr / 遇
                :quant 1
                :mod (s13w / 五百年))
            :aspect state)
        :op3 (s13yc / 预测-01
            :ARG1 (s13cd / 程度
                :mod (s13lo / 低))
            :quote s13a
            :aspect state)
        :op4 (s13ty / 提及-01
            :ARG0 (s13tp / 同事)
            :ARG1 (s13dy / 大雨)
            :aspect performance)
        :op5 (s13yd / 应对-01
            :ARG0 (s13wm / person
                :refer-person 1st
                :refer-number plural)
            :ARG1 (s13tf / natural-disaster
                :name (s13sl / name
                    :op1 "苏拉"))
            :polarity -
            :aspect process
            :quote s13a)))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14xc / 宣布-01
        :ARG0 (s14g / 政府)
        :ARG1 (s14qi / 启动-01
            :ARG0 s14g
            :ARG1 (s14ec / 状况
                :mod (s14jd / 极端))
            :temporal (s14td / date-entity
                :dayperiod 清晨
                :time (s14h / h5m30))
            :aspect performance)
        :aspect performance)
    :op2 (s14bu / but-91
        :ARG1 (s14yq / 要求-01
            :ARG0 s14g
            :ARG1 (s14xx / 学校
                :mod (s14sx / 所有))
            :ARG2 (s14tk / 停课-01
                :ARG0 s14xx
                :aspect process)
            :aspect state)
        :ARG2 (s14hy / 呼吁-01
            :ARG0 s14g
            :ARG1 (s14em / 雇主)
            :ARG2 (s14cy / 参考-01
                :ARG0 s14em
                :ARG1 (s14tf / 情况
                    :mod (s14tf2 / 台风))
                :aspect process)
            :aspect performance))
    :op3 (s14fa / 发-02
        :ARG0 s14g
        :ARG1 (s14zd / 指引)
        :temporal (s14pt / 直至
            :op1 (s14tm / date-entity
                :dayperiod 早上
                :time (s14h2 / h7m)))
        :aspect performance)
    :op4 (s14zh / 指-02
        :ARG0 s14zd
        :ARG1 (s14yq2 / 要求-01
            :polarity -
            :ARG0 s14zd
            :ARG1 (s14xr / 雇员)
            :ARG2 (s14fh / 返回-01
                :ARG0 s14xr
                :ARG1 (s14dd / 地点
                    :mod (s14gz / 工作))
                :aspect process)
            :aspect state)
        :aspect performance)
    :op5 (s14jc / 解释-01
        :ARG0 (s14dg / 当局)
        :ARG1 (s14id / identity-91
            :ARG1 s14zd
            :ARG2 (s14zl / 资料
                :mod (s14bc / 补充))
            :aspect state)
        :aspect performance)
    :op6 (s14zh2 / 指-02
        :ARG0 s14dg
        :ARG1 (s14hm / have-mod-91
            :ARG1 (s14jz / 机制)
            :ARG2 (s14xy / 行之有效)
            :aspect state)
        :aspect performance)
    :op7 (s14hu / 回应-01
        :polarity -
        :ARG0 s14dg
        :ARG1 (s14uq / umr-unknown)
        :manner (s14zm / 正面)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15sj / 使用-01
        :polarity -
        :ARG1 (s15sy / 系统
            :mod (s15jj / 紧急)
            :mod (s15dx / 短讯)
            :ARG1-of (s15bs / 搭建-01
                :other-role (s15mq / monetary-quantity
                    :quant 150000000
                    :unit (s15hk / 港元))
                :aspect performance))
        :place (s15rn / 暴雨)
        :aspect performance)
    :op2 (s15sy2 / 说-01
        :ARG0 (s15zy / individual-person
            :name (s15zn / name
                :op1 "卓永兴")
            :ARG1-of (s15ro / have-org-role-91
                :ARG2 (s15gg / government-organization
                    :name (s15gn / name
                        :op1 "政务司"))
                :ARG3 (s15fz / 司长
                    :mod (s15fu / 副))))
        :ARG1 (s15rr / 认为-01
            :ARG0 (s15wo / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15zk / 知道-01
                :ARG0 (s15gz / 公众
                    :mod (s15qg / 所有)
                    :mod (s15qq / 清醒))
                :ARG1 (s15bu / 暴雨)
                :aspect state)
            :quote s15sy2
            :aspect state)
        :aspect performance)
    :op3 (s15ev / have-mod-91
        :polarity -
        :ARG1 (s15gg2 / 告知-01
            :ARG0 s15sy
            :ARG1 (s15qn / 情况
                :mod (s15mn / 明显)
                :mod (s15rj / 如此))
            :ARG2 (s15sm / 市民)
            :aspect process)
        :ARG2 (s15bx / 必要)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
        (s1c :after s2c)
        (document-creation-time :before s3d)
        (s3d :overlap s3sub)
        (s2c :after s3sub)
        (s3sub :after s4t)
        (s4t :after s5f)
        (s5f :after s6q)
        (document-creation-time :before s7d)
        (s7d :overlap s7l)
        (s6q :after s7l)
        (s7l :after s8yy)
        (s8yy :after s9l)
        (document-creation-time :before s9d)
        (s9d :overlap s9l)
        (s9l :after s10bg)
        (s10bg :after s11yg)
        (document-creation-time :before s11d)
        (s11d :overlap s11yg)
        (s11yg :after s12xs)
        (s12xs :after s13a)
        (s13a :after s14xc)
        (s14xc :after s15sy2))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1q)
        (author :full-affirmative s1c2)
        (author :full-affirmative s1c3)
        (author :full-affirmative s1c4)
        (author :full-affirmative s2y)
        (author :full-affirmative s2j)
        (author :full-affirmative s2c)
        (author :full-affirmative s3i)
        (author :full-affirmative s3sub)
        (author :full-affirmative s3js)
        (author :full-affirmative s3pf)
        (author :full-affirmative s4t)
        (author :full-affirmative s4r)
        (author :full-affirmative s4x)
        (author :full-affirmative s4cl)
        (author :full-affirmative s5f)
        (author :full-affirmative s5w)
        (author :full-affirmative s5ch)
        (author :full-affirmative s6q)
        (author :full-affirmative s6t)
        (author :full-negative s6xu)
        (author :full-affirmative s6sb2)
        (author :full-affirmative s6zhi)
        (author :full-affirmative s6ex)
        (author :full-affirmative s6sh)
        (author :full-affirmative s6sj)
        (author :full-affirmative s6hm)
        (author :full-affirmative s7l)
        (author :full-affirmative s7cs)
        (author :full-affirmative s8y)
        (author :full-affirmative s8wz)
        (author :full-affirmative s8yy)
        (author :full-affirmative s8kn)
        (author :full-affirmative s8kd)
        (author :full-affirmative s8tp)
        (author :full-affirmative s9l)
        (author :full-affirmative s9cx)
        (author :full-affirmative s10bg)
        (author :full-affirmative s10kai)
        (author :full-affirmative s10px)
        (author :full-affirmative s10jj)
        (author :full-affirmative s10px2)
        (author :full-affirmative s11yg)
        (author :full-affirmative s11px)
        (author :full-affirmative s11zh)
        (author :full-affirmative s11jh)
        (author :full-affirmative s11tz)
        (author :full-affirmative s11lk)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bh)
        (author :full-negative s11rl)
        (author :full-affirmative s12xs)
        (author :full-affirmative s12jz)
        (author :full-affirmative s12gl)
        (author :neutral-negative s12yd)
        (author :full-affirmative s13a)
        (author :full-affirmative s13dm)
        (author :full-affirmative s13id)
        (author :neutral-affirmative s13yc)
        (author :full-affirmative s13ty)
        (author :full-negative s13yd)
        (author :full-affirmative s14xc)
        (author :full-affirmative s14qi)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14hy)
        (author :full-affirmative s14cy)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14zh)
        (author :full-negative s14yq2)
        (author :full-affirmative s14fh)
        (author :full-affirmative s14jc)
        (author :full-affirmative s14id)
        (author :full-affirmative s14zh2)
        (author :full-affirmative s14hm)
        (author :full-negative s14hu)
        (author :full-affirmative s15sy2)
        (author :full-affirmative s15rr)
        (author :full-affirmative s15zk)
        (author :full-negative s15sj)
        (author :full-negative s15ev)
        (author :full-affirmative s15gg2)
        (author :full-affirmative s15bs))
    :coref ((s1hk :same-entity s2hk)
        (s2hk :same-entity s4hk)
        (s4hk :same-entity s12hk)
        (s1sz :same-entity s8sz)
        (s8sz :same-entity s10sz)
        (s10sz :same-entity s11sz)
        (s5t :same-entity s7t)
        (s6g :same-entity s14g)
        (s11gf :same-entity s12gf)
        (s1ys :same-entity s12ys)
        (s12ys :same-entity s13ys)
        (s1ec :same-entity s6ec)
        (s6ec :same-entity s14ec)
        (s10px :same-event s11px)
        (s1c3 :same-event s6q)
        (s6q :same-event s14qi)
        (s6t :same-event s14tk)))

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
  the gold has, you do not: and :snt1 and; 出现-01 :ARG0 地; 地 :part and; 地 :mod 多; and; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; 倾泻-01 :aspect process; and :snt2 and; and; and :op1 启动-01 ... (28 more)
  you have, the gold does not: and :op1 水浸; 水浸; 倾泻-01 :aspect performance; 出现-01 :place 地; 地 :quant 多
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; natural-disaster; natural-disaster :name name; name :op1 海葵 ... (13 more)
  you have, the gold does not: and :op1 影响-01; 残留-01 :ARG1 云带; 残留-01 :ARG0 风暴; 风暴 :name name; name :op1 "海葵"; and :op2 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :mod city; 区 :quant 各; 各; 降-03 :mod 普遍 ... (11 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01 :aspect state; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG1 电梯; 电梯 ... (12 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod 黄大仙; 黄大仙; 邻近-01 :ARG1 中心; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :ARG1 扶手电梯; 扶手电梯; 浸泡-01 :aspect performance; and :op4 漂浮-01; 杂物 :example 桌椅 ... (1 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; city; city :name name; name :op1 "香港"; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 直至 :op1 下午 ... (11 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 直至 :op1 date-entity; date-entity; date-entity :dayperiod 下午; and :op3 需要-02 ... (11 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高 ... (11 more)
  you have, the gold does not: 发出-01 :ARG0 天文台; 天文台; 天文台 :mod 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 黑雨; 黑雨; temporal-quantity; temporal-quantity :unit 小时; 维持-01 :mod 一共; 一共
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班-01; 上班-01 :ARG0 上班族; 上班族 :mod 大部分; 上班-01 :polarity -; 上班-01 :aspect state; ordinal-entity :unit 次; 次; and :op2 指-02 ... (26 more)
  you have, the gold does not: and :op2 停课-01; 学校 :quant 全; 学校 :mod 港; and :op3 需要-01; 需要-01; 需要-01 :polarity -; 需要-01 :ARG0 上班族; 上班族 :quant 大部分; 需要-01 :aspect state; and :op4 指-02; 指-02 :ARG0 organization; organization; organization :name name; organization :mod 医疗 ... (17 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; 雨量 :frequency 每小时; 每小时; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91 ... (10 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 天文台; 天文台; 雨量 :mod 小时; 小时; 小时 :mod 每; 每; 录得-01 :temporal between; between; between :op1 date-entity; date-entity :time h23m00; h23m00; between :op2 date-entity ... (7 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; and :op2 遭遇-01; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; 遭遇-01 :ARG1 浸-01; 浸-01; 浸-01 :ARG2 水 ... (14 more)
  you have, the gold does not: and :op2 have-place-91; have-place-91; have-place-91 :ARG1 station; have-place-91 :ARG2 city-district; have-place-91 :aspect state; and :op3 遭遇-01; 遭遇-01 :ARG1 水浸; 水浸; and :op4 困-01; 约 :op1 100; 困-01 :aspect performance; and :op5 停驶-00; 开往-01 :ARG1 列车; 开往-01 :ARG1 city ... (2 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地; 当地
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG1 高; 高 :mod 新; 创下-01 :place 地; 地; 地 :mod 当; 当 ... (4 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance; 加大-01 :aspect performance; 星期五; 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect process; 加大-01 :ARG0 city; 排洪-01 :aspect performance; 加大-01 :mod 并; 并; 加大-01 :aspect process
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :temporal 提早-01; 提早-01; 提早-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 分钟; temporal-quantity :quant 45 ... (28 more)
  you have, the gold does not: date-entity :time h00m00; h00m00; 排洪-01 :aspect performance; date-entity :time h23m44; h23m44; 指-02 :ARG1 接获-01; 接获-01 :ARG0 官员; 接获-01 :temporal 早; 早; 早 :quant 45; 早 :unit 分钟; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 官员 ... (19 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91 ... (22 more)
  you have, the gold does not: and; and :op1 形容-01; 形容-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 雨势; 雨势 :possessor city; identity-91 :ARG2 遇; 遇; 遇 :temporal temporal-quantity; identity-91 :aspect state; 形容-01 :aspect performance; and :op2 达到-01; 达到-01 :ARG0 概率; 概率 :quant 0.002 ... (6 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG1 and; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; 大-01 :aspect state; and :op2 提及-01 ... (56 more)
  you have, the gold does not: 说-01 :ARG1 have-reason-91; person :refer-person 1st; 预告-01 :mod 大幅; 预告-01 :aspect state; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree intensifier; have-mod-91 :aspect state; and :op2 identity-91; identity-91; identity-91 :ARG1 thing ... (15 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; 清晨; date-entity :time 05h30m; 05h30m; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01; 雇主; 台风 :possessor 情况 ... (68 more)
  you have, the gold does not: 启动-01 :ARG0 政府; date-entity :time h05m30; h05m30; but-91 :ARG1 呼吁-01; 情况 :mod 台风; 参考-01 :ARG2 安排; 安排; 安排 :mod 弹性; 安排 :mod 工作; 工作; 参考-01 :aspect process; 呼吁-01 :mod 只; 只; but-91 :ARG2 要求-02 ... (39 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG3 副司长; 副司长; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 必要-01 :polarity - ... (9 more)
  you have, the gold does not: 系统 :mod 紧急; 系统 :other-role monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :place 暴雨; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 认为-01 :ARG1 知道-01; 公众 :quant 所有; 知道-01 :ARG1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :aspect performance ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 启动-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)) ... (136 more)
  you have, the gold does not: (重创-01(s1) :overlap 降-03(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-03(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (author :full-affirmative 需要-02(s4)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap exist-91(s6)); (author :full-negative 需要-01(s6)); (author :full-affirmative exist-91(s6)); (author :full-affirmative have-mod-91(s6)); (document-creation-time :before between(s7)); (between(s7) :overlap 录得-01(s7)); (author :full-affirmative 创下-01(s7)); (author :full-affirmative have-degree-91(s7)); (天文台(s5) :same-entity 天文台(s7)); (author :full-affirmative have-place-91(s8)); (author :full-affirmative 开往-01(s8)); (city(s1) :same-entity city(s8)); (水浸(s1) :same-entity 水浸(s8)); (date-entity(s9) :overlap 录得-01(s9)); (author :full-affirmative 创下-01(s9)); (date-entity(s10) :overlap 表示-01(s10)); (author :full-affirmative 开始-01(s10)); (author :full-affirmative 排洪-01(s10)); (city(s8) :same-entity city(s10)) ... (30 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; and; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; 倾泻-01 :aspect process; and :snt2 and ... (18 more)
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; and :op1 水浸; 水浸; 倾泻-01 :aspect performance; and :op3 启动-01; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; and :op4 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势; 形容-01 :ARG2 遇; 遇 ... (4 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; natural-disaster; natural-disaster :name name ... (14 more)
  you have, the gold does not: and :op1 影响-01; 云带 :mod 海葵; 云带 :mod 残留; 残留; 影响-01 :ARG1 区; 区; 区 :mod city; 区 :mod 各; 各; and :op2 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :temporal date-entity; 降-03 :manner 普遍 ... (6 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; and-91 :op2 淹没-01; 餐厅 :place 底层; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水 ... (9 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod location; location; location :name name; 中心 :mod 地铁站; and :op2 淹没-01; 餐厅 :mod 底层; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; and :op4 漂浮-01; 杂物 :example 桌椅 ... (1 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; 暂停-01 :mod 都; 都; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至 ... (12 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :mod 所有; 服务 :mod 几乎; 服务 :place city; temporal-quantity :quant 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 直到; 直到; 直到 :op1 date-entity ... (11 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 气象; 信号 :mod and; and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高 ... (15 more)
  you have, the gold does not: organization :mod 气象机构; 气象机构; 信号 :mod 黄色; 信号 :mod 红色; 信号 :mod 黑色; 发出-01 :temporal temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 黑雨; 黑雨; temporal-quantity; temporal-quantity :unit 小时; 维持-01 :aspect performance
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :polarity -; 上班-01 :aspect state; ordinal-entity :unit 次; 次; and :op2 指-02; 指-02 :ARG0 government-organization; government-organization ... (25 more)
  you have, the gold does not: and :op2 停课-01; 学校 :mod 全; 学校 :mod 港; and :op3 需要-01; 需要-01; 需要-01 :polarity -; 需要-01 :ARG0 上班族; 上班族 :quant 大部分; 需要-01 :ARG1 上班-01; 上班-01 :aspect performance; 需要-01 :aspect state; and :op4 指-02; 指-02 :ARG0 organization; organization ... (20 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG1 雨量; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; 高; 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity ... (10 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG1 rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 雨量; rate-entity-91 :ARG2 小时; 小时; 录得-01 :temporal date-entity; and :op2 创下-01; 创下-01; 创下-01 :ARG0 rate-entity-91; 创下-01 :ARG1 纪录; have-degree-91 :ARG1 纪录; 纪录 :range 以来 ... (2 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :mod 同样; and :op2 遭遇-01; 出入口 :part station; 遭遇-01 :ARG1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process ... (11 more)
  you have, the gold does not: 影响-01 :manner 同样; and :op2 位于-01; 位于-01 :aspect state; and :op3 遭遇-01; 遭遇-01 :ARG1 水浸; 水浸; and :op4 困-01; 约 :op1 100; 困-01 :aspect performance; and :op5 开往-01; 开往-01 :ARG1 city; 地 :quant 多; 开往-01 :aspect performance; and :op6 停驶-00 ... (1 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 当地; 创下-01 :ARG1 新高; 新高; 新高 :range 以来; 创下-01 :mod 同样; 同样 ... (1 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance; 星期五; 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect performance; 开始-01 :temporal date-entity; date-entity :time h0m15; h0m15; 开始-01 :quote 表示-01; 开始-01 :aspect performance; 加大-01 :ARG0 city; 排洪-01 :ARG0 city; 排洪-01 :aspect performance
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知 ... (36 more)
  you have, the gold does not: 预告-01 :ARG0 港府; 港府; date-entity :time h0m0; h0m0; 排洪-01 :aspect performance; date-entity :time h23m44; h23m44; 指-02 :ARG1 接获-01; 接获-01 :ARG0 官员; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 通知-01 :aspect performance; 接获-01 :temporal 提早 ... (22 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; city :possessor 雨势; name; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 500 ... (32 more)
  you have, the gold does not: and; and :op1 形容-01; 形容-01 :ARG0 港府; 港府; 雨势 :possessor city; 形容-01 :ARG2 遇; 遇; 遇 :quant 1; 遇 :mod 五百年; 五百年; 形容-01 :aspect performance; and :op2 记载-01; and :op3 达到-01; 达到-01 :ARG0 概率 ... (8 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; 大-01 :aspect state; and :op2 提及-01; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (57 more)
  you have, the gold does not: and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree intensifier; have-mod-91 :aspect state; and :op2 identity-91; identity-91; identity-91 :ARG1 雨; 雨; identity-91 :ARG2 遇; 遇; 遇 :quant 1 ... (19 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; 宣布-01 :temporal date-entity; 清晨; date-entity :time 05h30m; 05h30m; 要求-01 :ARG1 停课-01; 停课-01 :aspect performance; 要求-01 :aspect performance; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主 ... (70 more)
  you have, the gold does not: 启动-01 :ARG0 政府; 启动-01 :temporal date-entity; date-entity :time h5m30; h5m30; 要求-01 :ARG1 学校; 要求-01 :ARG2 停课-01; 停课-01 :aspect process; 要求-01 :aspect state; 情况 :mod 台风; 参考-01 :aspect process; and :op3 发-02; 发-02; 发-02 :ARG0 政府; 发-02 :ARG1 指引 ... (32 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG3 副司长; 副司长; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 告知-01 :aspect performance ... (9 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :other-role monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :place 暴雨; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 认为-01 :ARG1 知道-01; 知道-01 :ARG1 暴雨; 认为-01 :quote 说-01; 认为-01 :aspect state; 说-01 :aspect performance; and :op3 have-mod-91 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)) ... (137 more)
  you have, the gold does not: (author :full-affirmative 形容-01(s1)); (重创-01(s1) :after 涌入-01(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (涌入-01(s2) :after 淹没-01(s3)); (淹没-01(s3) :after 暂停-01(s4)); (author :full-affirmative 需要-02(s4)); (city(s2) :same-entity city(s4)); (暂停-01(s4) :after 发出-01(s5)); (发出-01(s5) :after 启动-01(s6)); (author :full-negative 需要-01(s6)); (author :full-affirmative 上班-01(s6)); (author :full-affirmative exist-91(s6)); (author :full-affirmative have-mod-91(s6)); (情况(s1) :same-entity 情况(s6)); (启动-01(s1) :same-event 启动-01(s6)); (document-creation-time :before date-entity(s7)); (date-entity(s7) :overlap 录得-01(s7)); (启动-01(s6) :after 录得-01(s7)); (author :full-affirmative 创下-01(s7)); (organization(s5) :same-entity organization(s7)); (录得-01(s7) :after 遭遇-01(s8)); (author :full-affirmative 位于-01(s8)); (author :full-affirmative 开往-01(s8)); (city(s1) :same-entity city(s8)); (遭遇-01(s8) :after 录得-01(s9)) ... (38 more)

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
    :op1 (s1b / identity-91
        :ARG1 (s1c / 内战
            :mod (s1d / country
                :name (s1e / name :op1 "缅甸"))
            :temporal (s1f / date-entity :year 2021))
        :ARG2 (s1g / 内战
            :quant 1
            :unit (s1h / 场)
            :mod (s1i / 持续)
            :ARG0-of (s1j / 伴随-01
                :ARG1 (s1k / 内乱
                    :mod (s1l / 长期)
                    :mod s1d)
                :aspect state))
        :aspect state)
    :op2 (s1m / 称为-01
        :ARG1 s1c
        :ARG2 (s1n / and
            :op1 (s1o / 革命
                :mod (s1p / 春季))
            :op2 (s1q / 保卫战
                :mod (s1r / 人民)))
        :aspect state)
    :op3 (s1t / 升级-01
        :ARG1 (s1u / 内乱
            :mod s1d)
        :mod (s1ds / 大幅)
        :cause (s1x / and
            :op1 (s1v / 政变
                :mod (s1w / 军事)
                :temporal s1f
                :aspect performance)
            :op2 (s1y / 镇压-01
                :manner (s1z / 暴力)
                :ARG1 (s1a2 / 活动
                    :ARG1-of (s1b2 / 抗议-01
                        :ARG2 s1v
                        :aspect performance))
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 包括-01
    :ARG0 (s2c / 降-04
        :ARG0 (s2d / 士兵
            :quant (s2q / 数 :op1 1000)
            :unit (s2u / 名))
        :aspect performance)
    :ARG1 (s2e / 将军
        :quant 6
        :unit (s2f / 名)
        :possessor (s2h / armed-organization
            :name (s2n / name :op1 "缅甸" :op2 "国防军")))
    :temporal (s2t / 截至 :op1 (s2dt / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant 1
        :unit (s3g / 群))
    :ARG1 (s3a / and
        :op1 (s3h / have-mod-91
            :ARG1 (s3m / 军队
                :possessor (s3mm / armed-organization
                    :name (s3mn / name :op1 "缅军")))
            :ARG2 (s3k / and
                :op1 (s3q / 强大)
                :op2 (s3r / 装备-01
                    :ARG1 s3m
                    :mod (s3z / 精良)
                    :aspect state))
            :mod (s3s / 仍然)
            :aspect state
            :quote s3w)
        :op2 (s3p / 拥有-01
            :ARG0 s3m
            :ARG1 (s3x / and
                :op1 (s3al / 盟友
                    :mod (s3ex / 外部))
                :op2 (s3res / 资源
                    :mod (s3ec / 经济)))
            :aspect state
            :quote s3w))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国"))
    :ARG1 (s4a / and
        :op1 (s4h / have-91
            :ARG1 (s4c / country
                :name (s4cn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 17600000
                :ARG0-of (s4nd / 需要-01
                    :ARG1 (s4aid / 援助
                        :mod (s4rd / 人道))
                    :aspect state))
            :aspect state)
        :op2 (s4lp / 流离失所-01
            :ARG0 (s4p2 / 人
                :quant 1600000)
            :place (s4in / 境内)
            :aspect state)
        :op3 (s4bd / 摧毁-01
            :ARG1 (s4bl / 建筑
                :quant (s4mo / more-than :op1 55000)
                :unit (s4z / 座)
                :mod (s4mi / 民用))
            :aspect performance))
    :temporal (s4t / 截至 :op1 (s4dt / date-entity :year 2023 :month 3))
    :range (s4yl / 以来
        :op1 (s4cu / 政变
            :temporal (s4d2 / date-entity :year 2021 :month 2)
            :aspect performance))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5o / international-organization
        :name (s5on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5e / 逃往-01
        :ARG0 (s5p / 人
            :quant (s5mo / more-than :op1 40000))
        :ARG1 (s5n / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5cn / name :op1 "孟加拉"))
                :op2 (s5i / country
                    :name (s5in / name :op1 "印度"))
                :op3 (s5t / country
                    :name (s5tn / name :op1 "泰国"))))
        :mod (s5yi / 已)
        :quote s5b
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 开始-01
        :ARG1 (s6c / 联合-03
            :ARG1 (s6d / 反对派)
            :place (s6p / 周围
                :op1 (s6g / government-organization
                    :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect performance)
        :aspect performance)
    :op2 (s6e / 发起-01
        :ARG0 s6d
        :ARG1 (s6f / 进攻
            :aspect performance)
        :goal (s6h / 军政府)
        :aspect performance)
    :temporal (s6t / 后
        :op1 (s6pv / 政变
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7d / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7b / 大片)
        :ARG1-of (s7r / have-mod-91
            :ARG1 (s7pp / 人口)
            :ARG2 (s7r2 / 稀少)
            :aspect state))
    :temporal (s7y / date-entity :year 2022)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8g / 军政府)
        :place (s8p / and
            :op1 (s8v / 村庄
                :quant (s8q / 许多))
            :op2 (s8t / 城镇))
        :aspect performance)
    :ARG1 (s8d / 驱逐-01
        :ARG1 (s8e / 人
            :quant (s8f / 数 :op1 10000))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-92
            :ARG2 (s9g / government-organization
                :name (s9gn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9ch / 主席)
            :aspect state))
    :ARG1 (s9lo / 失去-01
        :ARG0 s9p
        :ARG1 (s9ct / 控制-01
            :ARG0 s9p
            :ARG1 (s9z / 镇区
                :quant (s9mo / more-than
                    :op1 (s9fr / 三分之一)))
            :mod (s9st / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10i / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / have-mod-91
            :ARG1 (s10d / 数字
                :mod (s10e / 实际))
            :ARG2 (s10g / 高)
            :aspect state)
        :op2 (s10cc / have-concession-91
            :ARG1 (s10c / 控制-01
                :ARG0 (s10m / armed-organization
                    :name (s10mn / name :op1 "缅军"))
                :ARG1 (s10f / 镇区
                    :quant 72
                    :unit (s10u / 个)
                    :part-of (s10w / 镇区
                        :quant 330
                        :unit s10u))
                :mod (s10r / 仍)
                :aspect state)
            :ARG2 (s10inc / 包括-01
                :ARG0 (s10t / 镇区
                    :mod (s10dt / 这些))
                :ARG1 (s10x / 中心
                    :mod (s10y / 主要)
                    :mod (s10pp / 人口)
                    :quant (s10all / 所有))
                :aspect state))))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11cc / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11m / armed-organization
            :name (s11mn / name :op1 "缅军"))
        :ARG1 (s11t / 领土
            :quant (s11lt / less-than
                :op1 (s11pc / percentage-entity :value 40)))
        :temporal (s11d / 截至
            :op1 (s11dd / date-entity :year 2023 :month 10))
        :aspect performance)
    :ARG2 (s11g / 坚称-01
        :ARG0 (s11they / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s11c2 / 控制-01
            :ARG0 s11they
            :ARG1 (s11x / 乡镇
                :quant (s11yue / 约
                    :op1 (s11fr / 三分之二))
                :part-of (s11vt / 乡镇
                    :quant 330
                    :unit (s11u / 个))
                :place (s11ct / 国家))
            :aspect state)
        :aspect performance)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 占领-01
        :ARG0 (s12g / armed-organization
            :name (s12gn / name :op1 "钦兰" :op2 "国防军")
            :place (s12st / state
                :name (s12stn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :quant (s12mj / 大部分)
            :part-of (s12bg / 邦
                :mod (s12x / 该)))
        :temporal (s12t / date-entity :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12pl / and
            :op1 (s12cy / 地区
                :mod (s12ct / 城市))
            :op2 (s12bd / 沿线
                :mod (s12bi / 边境
                    :mod (s12im / 印缅))))
        :ARG2 (s12f / 分子
            :mod (s12ff / 顽固)
            :quant (s12sh / 少数))
        :mod (s12j / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 开始-01
        :ARG0 (s13m / armed-organization
            :name (s13mn / name :op1 "缅军"))
        :ARG1 (s13c / 面临-01
            :ARG0 s13m
            :ARG1 (s13d / 问题
                :mod (s13e / 人力))
            :aspect performance)
        :temporal (s13f / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13g / have-mod-91
        :ARG1 (s13h / 情况
            :mod (s13i / 开小差)
            :mod (s13j / 士气低落))
        :ARG2 (s13k / 普遍
            :degree intensifier)
        :aspect state)
    :op3 (s13l / 发动-01
        :ARG0 (s13n / and
            :op1 (s13o / armed-organization
                :name (s13on / name :op1 "人民" :op2 "防卫军"))
            :op2 (s13p / armed-organization
                :name (s13pn / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13q / 攻势
            :mod (s13r / 大规模)
            :mod (s13s / 叛军)
            :ARG1-of (s13t / identity-91
                :ARG2 (s13u / 行动
                    :name (s13un / name :op1 "1027"))
                :aspect state))
        :place (s13w / 西部
            :mod (s13x / 国家))
        :aspect performance)
    :op4 (s13y / 占领-01
        :ARG0 s13u
        :ARG1 (s13z / and
            :op1 (s13za / 基地
                :quant 80
                :unit (s13zb / 个))
            :op2 (s13zc / 阵地
                :quant 220
                :unit s13zb
                :mod (s13zd / 军政府))
            :op3 (s13ze / 城镇
                :quant (s13zf / 几个)))
        :temporal (s13zh / 之前
            :op1 (s13zi / date-entity :year 2023 :month 11 :day 28))
        :mod (s13zg / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 发生-01
        :ARG1 (s14c / 反攻
            :mod (s14s / 一系列)
            :ARG0-of (s14d / 包括-01
                :ARG1 (s14e / and
                    :op1 (s14f / 行动
                        :name (s14fn / name :op1 "1111")
                        :ARG0-of (s14g / 围困-01
                            :ARG1 (s14k / city
                                :name (s14kn / name :op1 "垒固")
                                :mod (s14l / 首府
                                    :mod (s14lz / 州)))
                            :aspect performance))
                    :op2 (s14r / 爆发-01
                        :ARG0 (s14ob / 部队
                            :ARG0-of (s14ag / 反-01
                                :ARG1 (s14gm / 军政府)
                                :aspect state))
                        :place (s14pl / and
                            :op1 (s14st / state
                                :name (s14stn / name :op1 "若开" :op2 "邦"))
                            :op2 (s14bn / 北部
                                :part-of (s14cb / state
                                    :name (s14cbn / name :op1 "钦" :op2 "邦"))))
                        :mod (s14cc / 重新)
                        :ARG1 (s14cf / 冲突)
                        :aspect performance)))
            :aspect performance)
        :temporal (s14tt / and
            :op1 (s14tm / date-entity :year 2023 :month 10)
            :op2 (s14tn / date-entity :year 2023 :month 11))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15f / 夺取-01
        :ARG0 (s15w / 武装
            :ARG0-of (s15wr / 反-01
                :ARG1 (s15jg / 军政府)
                :aspect state))
        :ARG1 (s15g / city
            :name (s15gn / name :op1 "高林")
            :mod (s15gc / 县级))
        :place (s15sh / local-region
            :name (s15shn / name :op1 "实皆"))
        :temporal (s15t / date-entity :year 2023 :month 11 :dayperiod 上旬)
        :aspect performance)
    :op2 (s15rr / 收复-01
        :ARG0 (s15jd / 部队
            :mod s15jg)
        :ARG1 s15g
        :aspect performance)
    :op3 (s15oc / 占领-01
        :ARG0 s15w
        :ARG1 (s15lj / city
            :name (s15ljn / name :op1 "老街")
            :mod (s15gsz / 首府
                :mod (s15gg / 自治区
                    :name (s15ggn / name :op1 "果敢"))))
        :temporal (s15t2 / date-entity :year 2024 :month 1 :dayperiod 上旬)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 继续-01
        :ARG1 (s16c / 进行-02
            :ARG1 (s16d / 行动
                :name (s16dn / name :op1 "1027"))
            :temporal (s16e / 后
                :op1 (s16f / 停火-01
                    :place (s16g / 北部
                        :part-of (s16h / state
                            :name (s16hn / name :op1 "掸邦")))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s16x / 落入-01
        :ARG0 (s16m / 地区
            :name (s16mn / name :op1 "谬杭"))
        :ARG1 (s16r / 手
            :possessor (s16t / armed-organization
                :name (s16tn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16dt / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :after s2b)
               (s2b :after s3w)
               (s3w :after s4e)
               (s4e :after s5b)
               (s5b :after s6b)
               (s6b :after s7c)
               (s7c :after s8c)
               (s8c :after s9r)
               (s9r :after s10p)
               (s10p :after s11c)
               (s11c :after s12c)
               (s12c :after s13b)
               (s13b :after s14b)
               (s14b :after s15f)
               (s15f :after s16b))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-affirmative s1m)
            (author :full-affirmative s1t)
            (author :full-affirmative s1v)
            (author :full-affirmative s1y)
            (author :full-affirmative s1b2)
            (author :full-affirmative s2c)
            (author :full-affirmative s2b)
            (author :full-affirmative s3w)
            (author :full-affirmative s3h)
            (author :full-affirmative s3r)
            (author :full-affirmative s3p)
            (s3w :full-affirmative s3h)
            (s3w :full-affirmative s3p)
            (author :full-affirmative s4e)
            (author :full-affirmative s4h)
            (author :full-affirmative s4nd)
            (author :full-affirmative s4lp)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4cu)
            (author :full-affirmative s5b)
            (author :full-affirmative s5e)
            (s5b :full-affirmative s5e)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6e)
            (author :full-affirmative s6f)
            (author :full-affirmative s6pv)
            (author :full-affirmative s7c)
            (author :full-affirmative s7r)
            (author :full-affirmative s8c)
            (author :full-affirmative s8a)
            (author :full-affirmative s8d)
            (author :full-affirmative s9r)
            (author :full-affirmative s9lo)
            (author :full-affirmative s9ct)
            (author :full-affirmative s9h)
            (author :full-affirmative s10p)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10c)
            (author :full-affirmative s10cc)
            (author :full-affirmative s10inc)
            (author :full-affirmative s11cc)
            (author :full-affirmative s11c)
            (author :full-affirmative s11g)
            (author :full-affirmative s11c2)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-affirmative s13b)
            (author :full-affirmative s13c)
            (author :full-affirmative s13g)
            (author :full-affirmative s13l)
            (author :full-affirmative s13t)
            (author :full-affirmative s13y)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s14g)
            (author :full-affirmative s14r)
            (author :full-affirmative s14ag)
            (author :full-affirmative s15f)
            (author :full-affirmative s15wr)
            (author :full-affirmative s15rr)
            (author :full-affirmative s15oc)
            (author :full-affirmative s16b)
            (author :full-affirmative s16c)
            (author :full-affirmative s16f)
            (author :full-affirmative s16x))
    :coref ((s1d :same-entity s4c)
            (s2h :same-entity s3mm)
            (s3mm :same-entity s10m)
            (s10m :same-entity s11m)
            (s11m :same-entity s13m)
            (s6d :same-entity s7d)
            (s6h :same-entity s8g)
            (s8g :same-entity s14gm)
            (s1v :same-event s4cu)
            (s4cu :same-event s6pv)
            (s13u :same-event s16d)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1r / and
    :op1 (s1i / identity-91
        :aspect state
        :ARG1 (s1w / 内战
            :mod (s1c / country
                :name (s1cn / name :op1 "缅甸"))
            :temporal (s1t / 至今
                :op1 (s1d / date-entity :year 2021))
            :ARG0-of (s1z / 伴随-01
                :aspect state
                :ARG1 (s1l / 内乱
                    :mod s1c)))
        :ARG2 (s1and / and
            :op1 (s1rv / 革命
                :mod (s1sp / 春季)
                :mod s1c)
            :op2 (s1bw / 保卫战
                :mod (s1rm / 人民))))
    :op2 (s1sh / 升级-01
        :aspect performance
        :ARG1 s1l
        :cause (s1ca / and
            :op1 (s1zb / 政变
                :mod (s1jn / 军事)
                :temporal (s1dz / date-entity :year 2021))
            :op2 (s1zs / 镇压-01
                :aspect performance
                :ARG1 (s1hd / 活动
                    :mod (s1ka / 抗议-01
                        :aspect performance
                        :ARG1 s1zb
                        :mod (s1fq / 反-01 :ARG1 s1zb))))))

# ::snt 2
# sentence level graph:
(s2r / 包括-01
    :aspect state
    :ARG0 (s2sur / 投降-01
        :aspect performance
        :ARG1 (s2sol / 士兵
            :quant (s2sh / 数
                :op1 1000)
            :unit (s2mg / 名))
        :manner (s2bz / 战-01
            :aspect performance
            :polarity -)
        :temporal (s2jz / 截至
            :op1 (s2dt / date-entity :year 2024 :month 2)))
    :ARG1 (s2jg / 将军
        :quant 6
        :unit (s2gm / 名)
        :possessor (s2gf / armed-organization
            :name (s2gfn / name :op1 "缅甸" :op2 "国防军"))))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :aspect performance
    :ARG0 (s3g / 观察家
        :quant 1
        :unit (s3q / 群))
    :ARG1 (s3and / and
        :op1 (s3q2 / 强大-01
            :aspect state
            :ARG1 (s3jd / 军队
                :mod (s3mj / 缅军))
            :mod (s3rs / 仍)
            :quote s3w)
        :op2 (s3zb / 装备-01
            :aspect state
            :ARG1 s3jd
            :quote s3w)
        :op3 (s3yy / 拥有-01
            :aspect state
            :ARG0 s3jd
            :ARG1 (s3and2 / and
                :op1 (s3ly / 盟友
                    :mod (s3wb / 外部))
                :op2 (s3zy / 资源
                    :mod (s3jj / 经济)))
            :quote s3w))

# ::snt 4
# sentence level graph:
(s4g / 估计-01
    :aspect state
    :temporal (s4jz / 截至
        :op1 (s4dt / date-entity :year 2023 :month 3))
    :ARG0 (s4un / international-organization
        :name (s4unn / name :op1 "联合国"))
    :ARG1 (s4y / have-91
        :aspect state
        :ARG1 (s4c / country
            :name (s4cn / name :op1 "缅甸"))
        :ARG2 (s4p / person
            :quant 17600000
            :ARG0-of (s4x / 需要-01
                :aspect state
                :ARG1 (s4a / 援助
                    :mod 人道))))
    :ARG2 (s4l / 流离失所-01
        :aspect state
        :ARG0 (s4p2 / person
            :quant 1600000
            :place (s4j / 境内)))
    :ARG3 (s4d / 摧毁-01
        :aspect performance
        :ARG1 (s4jz2 / 建筑
            :quant 55000
            :mod 民用
            :temporal (s4zb / 政变
                :temporal (s4dz / 以来
                    :op1 (s4dz2 / date-entity :year 2021 :month 2)))))

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :aspect performance
    :ARG0 (s5o / international-organization
        :name (s5on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调厅"))
    :ARG1 (s5f / 逃往-01
        :aspect performance
        :mod (s5y / 已)
        :ARG0 (s5p / person
            :quant 40000
            :ARG0-of (s5mh / 逃往-01 :aspect performance))
        :goal (s5and / and
            :op1 (s5bg / country :name (s5bgn / name :op1 "孟加拉"))
            :op2 (s5in / country :name (s5inn / name :op1 "印度"))
            :op3 (s5th / country :name (s5thn / name :op1 "泰国")))
        :quote s5b)

# ::snt 6
# sentence level graph:
(s6k / 开始-01
    :aspect performance
    :ARG0 (s6o / 反对派)
    :ARG1 (s6l / 联合-01
        :aspect process
        :ARG0 s6o
        :place (s6zw / 周围
            :op1 (s6gv / government-organization
                :name (s6gvn / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :mod (s6xq / 起来)
        :temporal (s6hs / 后
            :op1 (s6zb / 政变)))
    :ARG2 (s6fq / 发起-01
        :aspect performance
        :ARG0 s6o
        :ARG1 (s6jg / 进攻-01
            :aspect performance
            :ARG0 s6o
            :ARG1 (s6jz / 军政府)))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :aspect performance
    :ARG0 (s7o / 反对派)
    :ARG1 (s7lt / 领土
        :mod (s7dk / 大片)
        :ARG1-of (s7hm / have-mod-91
            :aspect state
            :ARG2 (s7xs / 稀少
                :mod (s7rk / 人口))))
    :temporal (s7d / date-entity :year 2022))

# ::snt 8
# sentence level graph:
(s8xj / 袭击-01
    :aspect performance
    :ARG0 (s8jz / 军政府)
    :place (s8and / and
        :op1 (s8cv / 村庄
            :quant (s8xd / 许多))
        :op2 (s8ct / 城镇))
    :cause-of (s8dq / 驱逐-01
        :aspect performance
        :ARG1 (s8pp / person
            :quant (s8ws / 数
                :op1 10000))))

# ::snt 9
# sentence level graph:
(s9ac / 承认-01
    :aspect performance
    :ARG0 (s9mal / individual-person
        :name (s9mn / name :op1 "敏昂莱")
        :ARG1-of (s9hr / have-org-role-91
            :aspect state
            :ARG2 (s9go / government-organization
                :name (s9gon / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9zx / 主席)))
    :temporal (s9bj / 之际
        :op1 (s9zb / 周年
            :mod (s9zb2 / 政变)
            :quant 2))
    :ARG1 (s9lq / 失去-01
        :aspect performance
        :ARG0 s9mal
        :ARG1 (s9kz / 控制-01
            :aspect state
            :ARG1 (s9zz / 镇区
                :quant (s9fr / 超过
                    :op1 (s9sf / 三分之一)))))

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :aspect performance
    :ARG0 (s10gv / 观察员
        :mod (s10dl / 独立))
    :ARG1 (s10and / and
        :op1 (s10h / have-degree-91
            :aspect state
            :ARG1 (s10sh / 数字
                :mod (s10sj / 实际))
            :ARG2 (s10gao / 高)
            :mod (s10kn / 可能))
        :op2 (s10cc / have-concession-91
            :ARG1 (s10k / 控制-01
                :aspect state
                :ARG0 (s10mj / 缅军)
                :ARG1 (s10q / 镇区
                    :quant 72
                    :mod (s10ss / 仍)))
            :ARG2 (s10bao / 包括-01
                :aspect state
                :ARG0 s10q
                :ARG1 (s10zx / 中心
                    :quant (s10sm / 所有)
                    :mod (s10zy / 主要)
                    :mod (s10rk / 人口)))))

# ::snt 11
# sentence level graph:
(s11cc / have-concession-91
    :ARG1 (s11k / 控制-01
        :aspect state
        :temporal (s11jz / 截至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :ARG0 (s11mj / 缅军)
        :ARG1 (s11t / 领土
            :quant (s11l / less-than
                :op1 (s11p / percentage-entity :value 40))
            :part-of (s11gj / 国家)))
    :ARG2 (s11j / 坚称-01
        :aspect state
        :ARG0 s11mj
        :ARG1 (s11k2 / 控制-01
            :aspect state
            :ARG0 s11mj
            :ARG1 (s11xz / 乡镇
                :quant 330
                :quant (s11yy / 约
                    :op1 (s11ff / 三分之二)))))

# ::snt 12
# sentence level graph:
(s12o / 占领-01
    :aspect performance
    :ARG0 (s12jm / armed-organization
        :name (s12jmn / name :op1 "钦兰" :op2 "国防军"))
    :ARG1 (s12dq / 地区
        :quant (s12dd / 大部分)
        :part-of (s12bp / state
            :name (s12bpn / name :op1 "钦邦"))
        :temporal (s12t / date-entity :year 2023))
    :ARG2 (s12y / exist-91
        :aspect state
        :ARG1 (s12ff / 沿线
            :op1 (s12ds / 边境
                :mod (s12im / 印缅)))
        :ARG2 (s12fz / 分子
            :quant (s12sh / 少数)
            :mod (s12gw / 顽固)
            :mod (s12jn / 仅)))

# ::snt 13
# sentence level graph:
(s13b / 开始-01
    :aspect performance
    :ARG0 (s13mj / 缅军)
    :ARG1 (s13m / 面临-01
        :aspect state
        :ARG0 s13mj
        :ARG1 (s13wq / 问题
            :mod (s13rl / 人力))
        :temporal (s13dt / date-entity :year 2023 :month 10))
    :ARG2 (s13mx / 普遍
        :aspect state
        :ARG1 (s13qk / 情况
            :mod (s13kt / 开小差)))
    :mod (s13dd / 成功-01)
    :ARG3 (s13f / 发动-01
        :aspect performance
        :ARG0 (s13jm / and
            :op1 (s13pd / organization :name (s13pdn / name :op1 "人民" :op2 "防卫军"))
            :op2 (s13lm / alliance :name (s13lmn / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13x / 攻势
            :mod (s13lr / 叛军)
            :mod (s13dm / 大规模)
            :ARG1-of (identity-91 :ARG2 (s13xn / 行动 :mod 1027)))
        :place (s13xb / 西部))
    :ARG4 (s13o / 占领-01
        :aspect performance
        :ARG0 s13x
        :ARG1 (s13base / 基地 :quant 80)
        :temporal (s13bf / 之前
            :op1 (s13dd2 / date-entity :year 2023 :month 11 :day 28)))

# ::snt 14
# sentence level graph:
(s14b / 包括-01
    :aspect state
    :ARG0 (s14fg / 反攻-01
        :aspect performance
        :quant (s14xl / 系列)
        :temporal (s14t / and
            :op1 (s14dt / date-entity :year 2023 :month 10)
            :op2 (s14dt2 / date-entity :year 2023 :month 11)))
    :ARG1 (s14and / and
        :op1 (s14w / 围困-01
            :aspect performance
            :ARG0 (s14act / 行动 :name (s14an / name :op1 "1111"))
            :ARG1 (s14cc / city
                :name (s14cn / name :op1 "垒固")))
        :op2 (s14bf / 爆发-01
            :aspect performance
            :ARG0 (s14fz / 部队
                :mod (s14fx / 反-01
                    :ARG1 (s14jz / 军政府)))
            :ARG1 (s14ct / 冲突)
            :place (s14st / and
                :op1 (s14rk / state :name (s14rkn / name :op1 "若开" :op2 "邦"))
                :op2 (s14qb / 北部
                    :part-of (s14bp / state :name (s14bpn / name :op1 "钦" :op2 "邦")))))))

# ::snt 15
# sentence level graph:
(s15d / 夺取-01
    :aspect performance
    :ARG0 (s15wz / 武装
        :mod (s15fs / 反-01
            :ARG1 (s15jz / 军政府)))
    :ARG1 (s15gx / 城镇
        :name (s15gxn / name :op1 "高林")
        :mod (s15xj / 县级)
        :mod (s15sj / 实皆))
    :temporal (s15dt / date-entity :year 2023 :month 11)
    :source (s15k / 攻势
        :source (s15ac / 行动
            :name (s15acn / name :op1 "1027")))
    :ARG2-of (s15r / 收复-01
        :aspect performance
        :ARG0 (s15g / 部队
            :mod (s15jz2 / 军政府))
        :ARG1 s15gx)
    :ARG1-of (s15o / 占领-01
        :aspect performance
        :ARG0 s15wz
        :ARG1 (s15lj / city
            :name (s15ljn / name :op1 "老街")
            :mod (s15zm / 首府
                :part-of (s15gg / state :name (s15ggn / name :op1 "果敢" :op2 "自治区")))
            :temporal (s15dt2 / date-entity :year 2024 :month 1)))

# ::snt 16
# sentence level graph:
(s16c / 继续-01
    :aspect process
    :ARG1 (s16j / 进行-02
        :aspect activity
        :ARG1 (s16xg / 行动
            :name (s16xgn / name :op1 "1027"))
        :temporal (s16t / 后
            :op1 (s16tt / 停火-01
                :aspect performance
                :place (s16st / state
                    :name (s16stn / name :op1 "掸邦")
                    :mod (s16bf / 北部)))))
    :ARG2 (s16l / 落入-01
        :aspect performance
        :ARG0 (s16dq / 地区
            :name (s16dqn / name :op1 "谬杭"))
        :ARG1 (s16ra / 部队
            :mod (s16rz / 若开)
            :mod (s16rk / 军))
        :temporal (s16dt / date-entity :year 2024 :month 2)))

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1t)
               (s1t :contained s1i)
               (s1zs :after s1sh)
               (document-creation-time :before s2dt)
               (s2dt :overlap s2r)
               (document-creation-time :before s4dt)
               (s4dt :overlap s4g)
               (document-creation-time :before s9dt)
               (s9dt :overlap s9ac)
               (document-creation-time :before s13dt)
               (s13dt :overlap s13m)
               (s6fq :after s7k)
               (s7k :after s8xj)
               (s8xj :after s9ac)
               (s9ac :after s10z)
               (s10z :after s11k)
               (s11k :after s12o)
               (s12o :after s13f)
               (s13f :after s14b)
               (s14b :after s15d)
               (s15d :after s16c)
               (document-creation-time :before s16c)
               (s16c :overlap s16j))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1sh)
            (author :full-affirmative s1zs)
            (author :full-affirmative s1z)
            (author :full-affirmative s2r)
            (author :full-affirmative s2sur)
            (author :full-affirmative s2bz)
            (author :full-negative s2bz)
            (s3g :full-affirmative s3q2)
            (author :full-affirmative s3w)
            (author :full-affirmative s3zb)
            (author :full-affirmative s3yy)
            (author :full-affirmative s4g)
            (author :full-affirmative s4y)
            (author :full-affirmative s4x)
            (author :full-affirmative s4l)
            (author :full-affirmative s4d)
            (author :full-affirmative s5b)
            (s5b :full-affirmative s5f)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6fq)
            (author :full-affirmative s6jg)
            (author :full-affirmative s7k)
            (author :full-affirmative s7hm)
            (author :full-affirmative s8xj)
            (author :full-affirmative s8dq)
            (author :full-affirmative s9ac)
            (author :full-affirmative s9lq)
            (author :full-affirmative s9kz)
            (author :full-affirmative s9hr)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10z)
            (author :full-affirmative s10k)
            (author :full-affirmative s10bao)
            (author :full-affirmative s11k)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k2)
            (author :full-affirmative s12o)
            (author :full-affirmative s12y)
            (author :full-affirmative s13b)
            (author :full-affirmative s13m)
            (author :full-affirmative s13f)
            (author :full-affirmative s13o)
            (author :full-affirmative s13dd)
            (author :full-affirmative s14b)
            (author :full-affirmative s14fg)
            (author :full-affirmative s14w)
            (author :full-affirmative s14bf)
            (author :full-affirmative s15d)
            (author :full-affirmative s15r)
            (author :full-affirmative s15o)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s16l))
    :coref ((s1c :same-entity s4c)
            (s2gf :same-entity s3jd)
            (s3jd :same-entity s10mj)
            (s10mj :same-entity s11mj)
            (s11mj :same-entity s13mj)
            (s6o :same-entity s7o)
            (s6jz :same-entity s8jz)
            (s1zb :same-event s4zb)
            (s4zb :same-event s6zb)
            (s6zb :same-event s9zb2)
            (s13x :same-event s15ac)
            (s15ac :same-event s16xg))
)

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
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :mod 也; 也; war :temporal 至今-01; 至今-01 ... (34 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 内战; 内战 :mod country; 内战 :temporal date-entity; 内战; 内战 :mod 持续; 持续; 伴随-01 :ARG0 内战; 伴随-01 :ARG1 内乱; 内乱 :mod country; 伴随-01 :aspect state; identity-91 :aspect state; and :op2 称为-01; 称为-01 :ARG1 内战 ... (24 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; 士兵 :quant 数千; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 政权; 政权 :mod 该 ... (8 more)
  you have, the gold does not: 包括-01; 包括-01 :ARG0 降-04; 降-04; 降-04 :ARG0 士兵; 士兵 :quant 数; 数; 数 :op1 1000; 降-04 :aspect performance; 包括-01 :ARG1 将军; 将军 :possessor armed-organization; armed-organization; armed-organization :name name; 包括-01 :temporal 截至; 包括-01 :aspect performance
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; and :op1 强大-01; 强大-01; 强大-01 :ARG0 军队; 军队 :part military; military; military :name name; 强大-01 :aspect state; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然 ... (5 more)
  you have, the gold does not: and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 军队; 军队 :possessor armed-organization; armed-organization; armed-organization :name name; have-mod-91 :ARG2 and; and :op1 强大; 强大; and :op2 装备-01; 装备-01; 装备-01 :ARG1 军队; 装备-01 :mod 精良; 精良 ... (10 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 建筑 :quant 55000; 55000 ... (9 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 country; have-91 :ARG2 人; 人 :quant 17600000; 需要-01 :ARG0 人; have-91 :aspect state; 流离失所-01 :ARG0 人; 人 :quant 1600000; 建筑 :quant more-than; more-than; more-than :op1 55000; 截至 :op1 date-entity; 估计-01 :range 以来 ... (5 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: 逃往-01 :ARG0 人; 人 :quant more-than; more-than; more-than :op1 40000; 逃往-01 :mod 已; 逃往-01 :quote 表示-01
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 发起-01 :ARG1 进攻-01; 进攻-01; 进攻-01 :ARG1 军政府; 进攻-01 :aspect performance; consecutive :duration temporal-quantity ... (10 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :aspect performance; and :op2 发起-01; 发起-01 :ARG1 进攻; 进攻; 进攻 :aspect performance; 发起-01 :goal 军政府; and :temporal 后 ... (3 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod 大片; have-mod-91 :ARG1 领土; have-mod-91; have-mod-91 :ARG1 人口; have-mod-91 :ARG2 稀少; 稀少; have-mod-91 :aspect state; 控制-01 :temporal date-entity
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 村庄 :quant 许多; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数; 数; 数 :op1 10000
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 镇区 :quant 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2 ... (4 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; have-org-role-92 :aspect state; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 镇区 :quant more-than; more-than; more-than :op1 三分之一; 控制-01 :mod 稳定; 控制-01 :aspect state
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有 ... (11 more)
  you have, the gold does not: and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 数字; have-mod-91 :ARG2 高; 高; have-mod-91 :aspect state; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "缅军" ... (9 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02; 控制-02; 控制-02 :ARG1 乡镇; 乡镇 :possessor 该国 ... (4 more)
  you have, the gold does not: 控制-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "缅军"; 领土 :quant less-than; less-than; less-than :op1 percentage-entity; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 person; 控制-01 :ARG1 乡镇; 乡镇 :quant 约; 约 ... (9 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 占领-01 :temporal 下半年; 下半年; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市 ... (7 more)
  you have, the gold does not: 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; armed-organization :place state; state; state :name name; name :op1 "钦邦"; 邦 :part 地区; 邦; 邦 :mod 该; 该; 占领-01 :temporal date-entity; date-entity; date-entity :year 2023 ... (8 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :ARG0 military; military; military :name name; 面临-01 :temporal date-entity; 面临-01 :aspect state; and :op2 普遍-01; 普遍-01; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; 情况 :mod and; and :op1 开小差-00 ... (39 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 面临-01 :ARG0 armed-organization; 面临-01 :aspect performance; 开始-01 :temporal date-entity; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 情况; 情况 :mod 开小差; 开小差; 情况 :mod 士气低落; 士气低落 ... (24 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war; war; war :name name; name :op2 "行动"; war :place city ... (12 more)
  you have, the gold does not: and :op1 发生-01; 反攻 :mod 一系列; 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; and :op1 行动; 行动; 行动 :name name; 围困-01 :ARG0 行动; 围困-01; 围困-01 :ARG1 city; 首府 :mod 州; 州; 围困-01 :aspect performance ... (21 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (28 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 反-01 :ARG0 武装; 反-01; 反-01 :ARG1 军政府; 军政府; 反-01 :aspect state; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; 夺取-01 :place local-region; local-region; local-region :name name ... (17 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; name :op2 "行动"; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01 ... (7 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 行动; 行动; 行动 :name name; 进行-02 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 进行-02 :aspect performance ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :before 写道-01(s3)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 强大-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 表示-01(s5)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)) ... (31 more)
  you have, the gold does not: (document-creation-time :before 升级-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 政变(s1)); (author :full-affirmative 抗议-01(s1)); (升级-01(s1) :after 包括-01(s2)); (author :full-affirmative 降-04(s2)); (author :full-affirmative 包括-01(s2)); (包括-01(s2) :after 写道-01(s3)); (author :full-affirmative have-mod-91(s3)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative 拥有-01(s3)); (写道-01(s3) :full-affirmative have-mod-91(s3)); (写道-01(s3) :full-affirmative 拥有-01(s3)); (armed-organization(s2) :same-entity armed-organization(s3)); (写道-01(s3) :after 估计-01(s4)); (author :full-affirmative have-91(s4)); (author :full-affirmative 政变(s4)); (country(s1) :same-entity country(s4)); (政变(s1) :same-event 政变(s4)); (估计-01(s4) :after 表示-01(s5)); (表示-01(s5) :full-affirmative 逃往-01(s5)); (表示-01(s5) :after 开始-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 联合-03(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻(s6)); (author :full-affirmative 政变(s6)) ... (34 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; 称为-01; 称为-01 :ARG2 and; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :aspect state; 称为-01 :mod 也 ... (47 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :aspect state; identity-91 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; 伴随-01 :ARG0 内战; 伴随-01 :aspect state; 伴随-01 :ARG1 内乱; 内乱 :mod country; identity-91 :ARG2 and; and :op1 革命; 革命 ... (25 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; 士兵 :quant 数千; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 政权; 政权 :mod 该 ... (8 more)
  you have, the gold does not: 包括-01; 包括-01 :aspect state; 包括-01 :ARG0 投降-01; 投降-01; 投降-01 :aspect performance; 投降-01 :ARG1 士兵; 士兵 :quant 数; 数; 数 :op1 1000; 投降-01 :manner 战-01; 战-01; 战-01 :aspect performance; 战-01 :polarity -; 投降-01 :temporal 截至 ... (4 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 强大-01 :ARG0 军队; 军队 :part military; military; military :name name; name; name :op1 "缅军"; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; 仍然 ... (6 more)
  you have, the gold does not: 强大-01 :ARG1 军队; 军队 :mod 缅军; 缅军; 强大-01 :mod 仍; 仍; 强大-01 :quote 写道-01; and :op2 装备-01; 装备-01; 装备-01 :aspect state; 装备-01 :ARG1 军队; 装备-01 :quote 写道-01; and :op3 拥有-01; 拥有-01; 拥有-01 :aspect state ... (3 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 估计-01 :ARG1 and; and; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 人; 人道; and :op2 流离失所-01; 流离失所-01 :ARG0 have-quant-91; have-quant-91 ... (20 more)
  you have, the gold does not: 估计-01 :aspect state; 截至 :op1 date-entity; 估计-01 :ARG1 have-91; have-91; have-91 :aspect state; have-91 :ARG1 country; have-91 :ARG2 person; person; person :quant 17600000; 需要-01 :ARG0 person; 估计-01 :ARG2 流离失所-01; 流离失所-01 :ARG0 person; person; person :quant 1600000 ... (7 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op4 "协调"; name :op5 "厅"; name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 逃往-01 :ARG1 邻国 ... (2 more)
  you have, the gold does not: name :op4 "协调厅"; 逃往-01 :mod 已; 逃往-01 :ARG0 person; person; person :quant 40000; 逃往-01 :ARG0 person; 逃往-01; 逃往-01 :aspect performance; 逃往-01 :goal and; 逃往-01 :quote 表示-01
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01 :place government-organization; government-organization :mod 周围; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; 后 :op1 政变-01; 政变-01; temporal-quantity :mod 里; 里; temporal-quantity :quant 几 ... (3 more)
  you have, the gold does not: 开始-01 :ARG0 反对派; 联合-01 :aspect process; 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :mod 起来; 起来; 联合-01 :temporal 后; 后 :op1 政变; 政变; 开始-01 :ARG2 发起-01; 进攻-01 :ARG0 反对派
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod 大片; have-mod-91 :ARG1 领土; have-mod-91; have-mod-91 :aspect state; have-mod-91 :ARG2 稀少; 稀少; 稀少 :mod 人口; 控制-01 :temporal date-entity
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人; 人; 导致-01 :aspect performance
  you have, the gold does not: 村庄 :quant 许多; 驱逐-01 :cause 袭击-01; 驱逐-01 :ARG1 person; person; person :quant 数; 数; 数 :op1 10000
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 稳定; 承认-01 :temporal date-entity; date-entity; date-entity :year 2023; date-entity :month 2; 政变-01 :temporal date-entity; 政变-01 ... (4 more)
  you have, the gold does not: have-org-role-91 :aspect state; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :mod 政变; 政变; 周年 :quant 2; 失去-01 :ARG0 individual-person; 控制-01 :aspect state; 镇区 :quant 超过; 超过 :op1 三分之一
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; and :op2 控制-01; 镇区 :unit 个; 个; 镇区 :mod 只有; 只有 ... (13 more)
  you have, the gold does not: 指出-01 :aspect performance; and :op1 have-degree-91; have-degree-91; have-degree-91 :aspect state; have-degree-91 :ARG1 数字; have-degree-91 :ARG2 高; 高; have-degree-91 :mod 可能; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :aspect state; 镇区 :mod 仍; have-concession-91 :ARG2 包括-01 ... (2 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02 ... (8 more)
  you have, the gold does not: 控制-01 :aspect state; 领土 :quant less-than; less-than; less-than :op1 percentage-entity; 国家 :part 领土; 国家; 坚称-01 :ARG0 缅军; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :aspect state; 控制-01 :ARG0 缅军; 控制-01 :ARG1 乡镇; 乡镇 :quant 330; 乡镇 :quant 约 ... (2 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: and; and :op1 占领-01; 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 占领-01 :temporal 下半年; 下半年; 下半年 :year 2023; and :op2 exist-91 ... (14 more)
  you have, the gold does not: 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; state :part 地区; state; state :name name; name :op1 "钦邦"; 地区 :temporal date-entity; date-entity; date-entity :year 2023; 占领-01 :ARG2 exist-91; exist-91 :ARG1 沿线; 沿线 :op1 边境; 边境 :mod 印缅 ... (3 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and; and :op1 面临-01; 面临-01 :ARG0 military; military; military :name name; name :op1 "缅军"; and :op2 普遍-01; 普遍-01; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; 情况 :mod and; and ... (57 more)
  you have, the gold does not: 开始-01 :ARG0 缅军; 缅军; 面临-01 :ARG0 缅军; 开始-01 :ARG2 普遍; 普遍; 普遍 :aspect state; 普遍 :ARG1 情况; 情况 :mod 开小差; 开小差; 开始-01 :mod 成功-01; 成功-01; 开始-01 :ARG3 发动-01; 发动-01 :aspect performance; and :op1 organization ... (13 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01; 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war ... (19 more)
  you have, the gold does not: 包括-01; 包括-01 :aspect state; 包括-01 :ARG0 反攻-01; 反攻-01; 反攻-01 :aspect performance; 反攻-01 :quant 系列; 系列; 反攻-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :year 2023; date-entity :month 11 ... (17 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: and; and :op1 夺取-01; 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 城镇 :place 地区; 地区; 地区 :name 实皆; 城镇 :level 县级; military :possessor 部队; military ... (24 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反-01; 反-01; 反-01 :ARG1 军政府; 军政府; 城镇 :mod 县级; 城镇 :mod 实皆; 夺取-01 :source 攻势; 攻势 :source 行动; 行动; 行动 :name name; 收复-01 :ARG2 夺取-01; 收复-01 :aspect performance ... (14 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; name :op2 "行动"; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01 ... (9 more)
  you have, the gold does not: 继续-01 :aspect process; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :aspect activity; 进行-02 :ARG1 行动; 行动; 行动 :name name; 进行-02 :temporal 后; 停火-01 :place state; state; state :name name; name :op1 "掸邦"; state :mod 北部; 继续-01 :ARG2 落入-01 ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 称为-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :before 写道-01(s3)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 强大-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 表示-01(s5)); (document-creation-time :before 逃往-01(s5)); (author :full-affirmative 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)) ... (36 more)
  you have, the gold does not: (document-creation-time :depends-on 至今(s1)); (至今(s1) :contained identity-91(s1)); (镇压-01(s1) :after 升级-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (author :full-affirmative 投降-01(s2)); (author :full-affirmative 战-01(s2)); (author :full-negative 战-01(s2)); (观察家(s3) :full-affirmative 强大-01(s3)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative 拥有-01(s3)); (armed-organization(s2) :same-entity 军队(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (author :full-affirmative have-91(s4)); (country(s1) :same-entity country(s4)); (政变(s1) :same-event 政变(s4)); (表示-01(s5) :full-affirmative 逃往-01(s5)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 联合-01(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻-01(s6)); (政变(s4) :same-event 政变(s6)); (发起-01(s6) :after 控制-01(s7)); (author :full-affirmative have-mod-91(s7)) ... (32 more)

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
