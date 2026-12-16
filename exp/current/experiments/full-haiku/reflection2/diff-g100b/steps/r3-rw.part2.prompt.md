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

- Output only the annotation: one `# ::snt N` / `# sentence level graph:` block per sentence, then the document block. Never write prose, notes, "corrections", apologies or a summary saying the work is incomplete. Placeholders such as `:modal-placeholder-none`, `:subset-of-placeholder none` or `(用作-02? )` break the parse. So do variables you never defined, like `设计师-s7` or `s30ps`. If you are unsure, still write a well-formed best guess.
- Every node, without exception, is `(variable / concept)`. This is still the biggest error in every run, and one bad node can make a whole sentence count as empty.
  - It covers `and`, `or`, `consecutive`, `identity-91`, `have-91`, `have-mod-91`, `exist-91`, `ordinal-entity`, quantities and `name` nodes, wherever they sit. Last run wrote all of these without a variable, and each counted as wrong:
    - `:ord (and :op1 …)`
    - `:example (and :op1 …)`
    - `:ARG1-of (identity-91 …)`
    - `:op1 (have-91 …)`
    - `:op1 (have-mod-91 …)`
    - `:ord (ordinal-entity :value 11 …)`
  - It covers every bare word, wherever it sits:
    - `:mod (s1x5 / 同性)`
    - `:ARG3 (s1x18 / 教宗)`
    - `:op1 (s2x16 / 男 :quant (s2x17 / 一))`
    - `:temporal (s9x9 / 事先)`
    - `:mod (s4x11 / 曾)`
    - `:frequency (s4x10 / 多次)`
    - `:op4 (s7x12 / 等)`
  - A node written without a variable (`(and :op1 男 :op2 女)`, `:mod 同性`, `(庆典 :mod 重大)`, `:mod (曾)`, `:mod 70 多岁`) counts as wrong in every one of its relations. Before you output, check every `:role` line: what follows must be `(var / …)`, a variable already defined, a quoted string, a number, or `-`/`+`.
  - A node used again in the same sentence is its variable alone, and that variable must be defined in that sentence. When the same noun is repeated (所有 人 … 所有 人), use one node and re-enter it.
  - Document-level triples may only use variables defined in the graphs. Never use a sentence number like `s21`, a variable from another sentence's graph used inside a graph (`:ARG1 s35d` in snt 36), or a concept name.
- Each sentence gets exactly ONE rooted graph, with no second top-level graph and no empty graph. Never stop early: the last sentences count as much as the first. Close every `(`.
  - If one line holds two sentences (…。虽然…), use one root with `:snt1`/`:snt2` (`multi-sentence`).
- Put `:aspect` on every event in the graph, but not on have-org-role-91. Never put `:modal-strength` in the graph. Give modality at document level instead:
  - `(author :full-affirmative X)` for EVERY event, including events in relative clauses, purposes and `identity-91`/`have-91`/`have-org-role-91` nodes, not just the main one.
  - `:full-negative` for an event with `:polarity -`.
  - 可/可以 (may/can) on the permitted event (批准 神父 可以 祝福 …): gold gave the event `full-affirmative`, not neutral.
  - Never give a modal triple to a root `and`/`consecutive`/`but-91`, a person, a name or another non-event.
- Use only roles from the spec. The following have all been written and are all wrong:
  - `:location` and `:location-place`: use `:place`.
  - `:poss`: use `:possessor`.
  - `:conj`, `:publication`, `:consecutive-cause`, `:ARGM-ADV`, `:tool`, `:destination`, `:benefactive`, `:audience`.
  - `:time` outside date-entity.
  - Anything ending in `?`, and `...`.
- Time values:
  - Write the clock time as one quoted string in `:time`. The gold has used `"07:58:09"` and `"7h58m09s"`.
  - 上午 → `:dayperiod 上午` or `:mod 上午` on the event.
- Concepts are the Chinese tokens as written: 后, 之前, 从小, 多次, 孩子, 美元, 天, 妻子, 年, 地震, 人们, 只能, 可能.
  - Never translate them: no dollar, `committee`, `competition`, `we`, `earthquake` for 地震, or `奖`→award as a concept.
  - English type words are only named-entity types: a named quake "恒春 地震" → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
  - Do not merge space-separated tokens into one concept: 团长 :mod 副, 总监 :mod 音乐, 教授 :mod 兼职, 人 :ARG0-of 建议-01 (not 建议人), 音乐家 :mod 老 (not 老音乐家), 者 :mod 同性恋 (not 同性恋者), 动作 :mod 指挥.
  - Do not split one token either. Exception (gold, every time): 淘汰 豁免权 / 下一场 挑战 的 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod 下一场)) :aspect process))`.
  - Further cases:
    - The gold also splits 天主教堂 → `(教堂 :mod (天主))`.
    - 非 传统 → `(非 :mod (传统))`, not `传统 :polarity -`.
    - 不尊重 → `(尊重 :polarity -)`.
    - 一部分 → `(部分 :quant 1)`.
  - A name keeps the tokens as they are: "海蒂·克隆" is one `:op1`; "解放军报" is one `:op1`.
- Heading lines such as "争议 ：" → the bare noun `(s8a / 争议)`, with no -00 sense and no aspect.
- People:
  - An overt 他 is ALWAYS `(individual-person :refer-person 3rd :refer-number singular)`, never implicit-argument.
  - A dropped subject:
    - If it is clearly an entity of the same sentence, re-enter that variable: 方济各 批准 …，认为 … → `认为-01 :ARG0 s1p2`.
    - Otherwise, and only then, use `(sX / implicit-argument)`, with no refer attributes. Never invent a 他 node when the text has no 他 (2004 年 自办 …; 翌年 举办 …).
    - A passive with no agent (不应该 被 要求, 被 推举 为) gets no ARG0 at all.
  - Named persons:
    - Biographies: the gold uses `individual-person`.
    - The news document (方济各, 费尔南德斯) used `person`.
    - Prefer `person` in news reports.
  - 我们 is `(person :refer-person 1st :refer-number plural)`; 咱 is `incl`. 评审们 → `(评审 :refer-number plural)`.
  - 上帝, 天主 are plain concepts `(上帝)`, not named persons. 人们 → `(人们)`. 那些 人 → `(人 :mod (那些))`. 一些 人 → `(人 :quant (一些))`. 老师, 别人 → plain concepts.
- Named entities:
  - A proper name of an organization, event or festival made of several tokens is ONE named entity with every token as an `:opN`:
    - 全国 政协 → `political-organization` (or `government-organization`) "全国" "政协".
    - 中国 音协 管乐 学会 / 中国 音乐家 协会 / 全国 文联 → `organization` (or `association`), all tokens.
    - 全国 艺术 教育 委员会, 全国 人大 常委会 → `government-organization`.
    - 国务院 → `government-organization`.
    - "中国 首届 … 展演" in quotes → `(show :name …)`.
    - 南昌 国际 军乐 节 / 中国 青岛 青少年 管乐 夏令营 → `festival`, all tokens (夏令营 included).
    - 美丽 佳人 杂志 → magazine "美丽" "佳人" "杂志"; 美丽佳人 美国版 → magazine "美丽佳人" "美国版".
    - Lexus GS 汽车 → `(vehicle :name "Lexus" "GS" "汽车")`.
    - 教义 部 → `(organization :name (name :op1 "教义部"))`.
    - 《中华 人民 共和国 国歌 法》 → `(law :name "中华" "人民" "共和国" "国歌" "法")`.
  - A chain of place tokens written together is one named entity with all tokens, suffixes included:
    - 台湾 花莲 县 → `(county :name "台湾" "花莲" "县")`.
    - 花莲 县 秀林 乡 和平 村 → one county name with all six tokens.
    - 全 台 → `(region :name "全" "台")`.
    - Exception: 山东 日照 → `city 日照 :place province 山东`.
  - A bare common noun stays a plain concept: 军乐团 alone, 教育部, 工程兵 → `(兵 :topic 工程)`, 会上.
    - 临县 → `(县 :mod (临))`.
    - 教会, 天主教堂 → `(教堂 :mod 天主)`.
    - 罗马 天主教会 → `(天主教会 :place (罗马))`.
    - In the gold these are NOT religious-organization names. 天主教 教宗 方济各 → `have-org-role-91 :ARG2 (religious-organization :name "天主教") :ARG3 (教宗)`; later bare 教宗 方济各 → have-org-role-91 with only `:ARG3 (教宗)`.
  - A sub-unit is a plain noun that is `:part` of the named body: 解放军 总 政治部 → `(政治部 :mod 总 :part (armed-organization :name "解放军"))`.
  - Types:
    - magazine (美丽佳人, 音乐周报)
    - newspaper (报)
    - region (台湾)
    - road
    - company (惠普公司, 欧莱雅, SPiN)
    - organization (teams such as 梦之队, 保持真我队)
    - armed-organization (解放军, 解放军 军乐团)
    - country (中国, 中华 人民 共和国, 梵蒂冈)
    - university/school (学院/大学)
    - museum (美术馆)
    - show (programmes; 天桥 骄子 第十一季 → `show "天桥" "骄子" :ord (ordinal-entity :value 11 :unit 季)`)
    - festival
    - award (honours: "北京 十大 杰出 青年" with `:ord (ordinal-entity :value 4 :unit 届)`, not "第四届" in the name)
    - law (国歌法)
  - A quoted title that is a description, not a proper name, is not an award: 授予 "德艺双馨 的 名师 名家" → `(and :op1 (名师 :mod X) :op2 (名家 :mod X))`, where X is `(德艺双馨)` defined once.
  - A foreign name in brackets after a Chinese name → `:ARG1-of (identity-91 :ARG2 (person :name (name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández")))`.
- Office and role nouns: every post held in an organization is the role noun with `:ARG3-of (have-org-role-91 :ARG2 org)`. The gold writes `-91` here, not `-92`.
  - Do NOT add `:ARG1 person` inside have-org-role-91; the gold leaves it out.
  - This covers 委员, 演奏员, 指挥, 团长, 总监 (美丽佳人 杂志 总监), 编辑, 理事, 主席, 常委, 执委, 评委.
  - 指挥家 counts too: 中华 人民 共和国 军旅 指挥家 → `(指挥家 :ARG3-of (have-org-role-91 :ARG2 (军旅 :place (country "中华" "人民" "共和国"))))`.
  - An ordinal of the body (第十一届 全国 政协 委员) goes on the organization, not on the post: `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name … :ord (s3o / ordinal-entity :value 11 :unit (s3u / 届)))))`. 第十一届、十二届 → `:ord (s3a4 / and :op1 ordinal :op2 ordinal)` on the organization.
  - Several posts listed together for one person (教义 部 部长、总 主教) → ONE have-org-role-91 with `:ARG3 (and :op1 (部长) :op2 (主教 …))`.
  - Several posts in the same organization share one have-org-role-91 node, re-entered: `(s2x3 / 指挥 :ARG3-of s2h)`.
  - Never just `:mod 政协`, `:possessor org` or `:part-of org`.
  - For a spouse: `(徐榛蔚 :ARG1-of (have-rel-role-91 :ARG2 husband :ARG4 妻子))`.
- Biography openings ("X，A人，B，C，毕业于…，考入…"): each apposed descriptor is its own `identity-91 :ARG1 X :ARG2 descriptor` (aspect state), as an `:opN` of the root `and`, followed by the verbs.
  - X 人 → `(人 :place (city 日照 :place (province 山东)))`.
  - 陆军 少将 军衔 → `(军衔 :ARG1-of (identity-91 :ARG2 (少将 :mod (陆军))))`.
- Copulas 是/为 → `identity-91 :ARG1 subject :ARG2 predicate`, with `:aspect state`. Never `have-role-91`, 是-01 or 教授-00.
  - "X 是 N所大学的兼职教授" → `(identity-91 :ARG1 X :ARG2 (教授 :mod 兼职 :place (大学 …)))`. Never make 兼职 the root.
  - A noun apposed to a name (超级名模 海蒂·克隆) → `(individual-person :ARG1-of (identity-91 :ARG2 名模))`.
  - "A 与 B 不是 罪" → `identity-91 :ARG1 (and :op1 A :op2 B) :ARG2 (罪) :polarity -`.
- Holding posts:
  - 任/担任 → 任-01/担任-01 `:ARG1` post. Aspect:
    - Holding a post over a span (with a duration, 现任, 不再 担任) is `state`.
    - A single act of serving (担任 评委 at a contest) is `performance`; so is 多次 担任.
  - 现任 = 现任-01, not 任 :mod 现.
  - A list of posts held one after another (任 A、B、C, with or without 先后) → `:ARG1 (consecutive :op1 A :op2 B …)`.
  - The span during which a post was held is `:duration (间 :op1 date :op2 date)` or `(between …)`, not `:temporal`.
  - 至 X 不再 担任 → `(不再-01 :ARG0 (担任-01 :ARG1 post) :temporal (至 :op1 date))`, both with aspect state. Re-enter the post node from earlier in the sentence.
- Predicate senses: look the lemma up before writing -00. Senses checked so far:
  - 进行: 以 X 形式 进行 / 比赛 进行 → `进行-04 :ARG0 thing :manner (形式 :mod 队制)`, aspect performance. 进行 + an activity noun (进行 对比) → 进行-01 :ARG1 activity.
  - Light verb 做出 + event noun: 做出 决定 → just `决定-01` (no 做出 node).
  - 来到-01 (ARG0 comer, ARG1 place); 前往-01 and 赴-01 (ARG0, ARG1 goal).
  - 回到-01, 胜出-01, 包含-01 (ARG0 whole, ARG1 part; aspect state), 用作-01 (ARG1 thing, ARG2 use; aspect state), 作为-01, 协助-02 (ARG0 helper, ARG1 person helped, ARG2 task).
  - 有别于 Y → `有别-01 :ARG0 X :ARG1 Y`. 分为 两队 → `分-01 :ARG0 divider :ARG1 thing :ARG2 parts`.
  - 争取 X → `争取-01 :ARG0 :ARG2 X` (gold).
  - 取代 Y 在 Z 的 位置 → `取代-01 :ARG0 replacer :ARG1 Y :ARG2 位置`.
  - 称:
    - 称 "…" (says, claims) → `称-02 :ARG0 speaker :ARG1 content`.
    - 称 X 为 "…" and 称其 "…" (describes X as) → `称-01 :ARG0 :ARG1 X :ARG2 description`.
  - 认为: the gold has used both -01 and -02 for a content clause. Default 认为-01 with ARG1 the clause.
  - 通过:
    - 通过 a test (体检, 政审) = 通过-03, with the test as a plain noun `(体检)`.
    - 通过 a law = 通过-01. 表决 通过 a law → `(表决-01 :ARG0 会议 :ARG1 (通过-01 :ARG1 law))`.
    - 通过 X 来 V (by means of) → no 通过 node: `V :manner X-event` (通过 改变 教义 来 吸引 群体 → `吸引-01 :manner 改变-01`). With 立法, the gold used `:medium 立法-01`.
  - 获评/评为 → 评为-01 (ARG1 person, ARG2 title), never 获评-01. 评选 为 → `评选-01 :ARG0 :ARG1 title :ARG2 person`. 评价 → 评价-02.
  - 满-02 (ARG0 entity, ARG1 point reached):
    - 未满 年龄 要求 → `满-02 :ARG0 (年龄) :ARG1 (要求) :polarity -`.
    - 未满 15 岁 的 他 → `(他 :ARG0-of (满-02 :ARG1 (temporal-quantity :quant 15 :unit 岁) :polarity - :aspect state))`.
  - 立法-01: 为 国歌 立法 → `立法-01 :affectee 国歌` (aspect process).
  - 提案 is an event: 为 X 立法 的 提案 → `(提案-01 :ARG0 proposer :ARG1 (立法-01 :affectee X))`, never a noun 提案.
  - 以 X 为主 → `为主-01 :ARG0 the whole :ARG1 the main part`. 自己 的 摸索 → 摸索-02. 了解 (know) → 了解-02.
  - 反映 出来 (bring out) → 反映-02. 渗透 → 渗透-01. 最具 X → `具-01 :ARG1 X` (state).
  - 受到 欢迎 → `受到-02 :ARG1 (欢迎 :mod 热烈)`. 理应 → `理应-00 :ARG0 event` (gold).
  - 专访 → `专访-01 :ARG0 magazine :ARG1 person`. 价值 X → `价值-01 :ARG1 monetary-quantity` (state). 给予-01 (ARG0 giver, ARG2 recipient).
  - 离谱 → `离谱-01 :ARG0 thing :degree intensifier` (not have-mod-91). 坚定 → `坚定-01 :ARG1 thing` (state), not have-mod-91.
  - 不足 一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit 天)))`.
  - 批准 a document → 批准-02 (gold) and 批准 an act → 批准-01. 吸引 Y 进入 Z → `吸引-01 :ARG1 (Y :ARG0-of (进入-01 :ARG1 Z))`.
  - 视 X 为 Y → gold `视-01 :ARG0 :ARG1 X :ARG2 Y`.
  - 阻止 someone from V → `阻止-02 :ARG0 preventer :ARG1 party :ARG2 V`.
  - 祝福 X 结合 (blessing the union) → `祝福-01 :ARG1 (结合-01 :ARG1 X)`.
  - A noun use with no verb sense in context (接受 祝福, 祝福 是 仪式, 有 缓和, 民事 结合) is a plain noun: `(祝福)`, `(缓和)`, `(结合 :mod 民事)`.
  - 现任-01, 自办-01, 连任-01, 带队-01, 放到-01, 写下-01, 脱颖而出-01, 经历-01, 存在-01, 喝彩-01, 罹难-01, 受伤-01, 倒塌-01.
  - 接触-00, 吹奏-00, 投选-00, 晋身-00 (ARG1 时装周), 尽显-00. 成长-01 (performance). 出生-01 `:place`.
- Modal verbs that are words of the sentence:
  - 必须 → `(必须-01 :ARG0 event)` (ARG0 = what is necessary), in normative or legal text.
    - In reported speech (文件 指出 神父 必须 做出 决定), the gold dropped it: `指出-01 :ARG1 决定-01`.
  - 须 → `(须-01 :ARG0 subject :ARG1 event)`. Give it `:aspect state`, `(author :full-affirmative 须)` and `(须 :unspecified event)` for each event under it.
  - 要 inside 呼吁 (呼吁 要 让 …) is not a concept: `(呼吁-01 :ARG2 让-02)`.
  - 可/可以/能/应该 are not concepts (never 能-00). 可能 used as an adverb inside a clause → `:mod (可能)`.
  - 会 (future or habitual) adds nothing.
  - 不应/不可/不能/不应该 → `:polarity -` on the event.
  - 只能 → `:mod (只能)`.
- Quantities:
  - A classifier becomes `:unit` on its noun: `(设计师 :quant 16 :unit 位)`, also 款, 名, 个, 辆, 部, 套, 则, 次, 所, 处, 份.
    - 几次 变动 → `(变动 :quant (几) :unit (次))`.
    - 几十处 错误 → `:quant (几十) :unit (处)`.
  - 一位/一个/一辆/一份 → `:quant 1 :unit 位/个/份`. 这 一 变化 → `(变化 :mod (这) :quant 1)`.
  - An ordinal with a measure word: `(ordinal-entity :value 11 :unit 届/季/次)`.
  - Money written as a digit plus a unit token stays as written: 5.6 万元 → `:quant 5.6 :unit 万元`; 1000 美元 → `:quant 1000 :unit 美元`.
  - Money written in Chinese numerals inside one token is converted: 五万美元 → `:quant 50000 :unit 美元`, 二万五千美元 → 25000, 一 万美元 → 10000.
  - 一些/许多/所有/几/几十/十余/数/更多 go in `:quant`.
  - 每/每位/某些/各种/这/该/那些 go in `:mod` (`(情况 :mod (某些))`, `(教义 :mod (某些))`). 每天 → `:frequency (每天)`.
  - 一 男 一 女 → `(男 :quant (一))`.
  - 每队 设计师 → `(设计师 :part (每队))` (gold, consistently).
  - Years and days: `temporal-quantity :unit 年/天`; 十年 → `(temporal-quantity :quant 10 :unit (年))`. Age: `:age (temporal-quantity :quant 13 :unit 岁)`. 70 多岁 → `:age (多 :op1 70)`.
- "X 有 N 美元 的 预算 和 M 天 的 时间 完成 作品" → `(have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 monetary-quantity)) :op2 (时间 :ARG1-of (identity-91 :ARG2 temporal-quantity))) :purpose (完成-01 :ARG0 X :ARG1 作品))`. Every one of these nodes needs a variable.
- Existence and properties:
  - 有 meaning "there is Y at/in X" → `exist-91 :ARG1 location :ARG2 theme` (never 有-01, never have-91). 只 goes in `:mod`; 没有 gets `:polarity -`.
    - 国歌 中 有 Y → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 Y)`. Define `中` once and re-enter it for a second 国歌 中 有 Z.
    - 整个 高密 只有 8 个 名额 → `(exist-91 :ARG1 (city 高密 :mod 整个) :ARG2 名额 :mod 只)`.
    - 立场 有 了 一定 的 缓和 → `(exist-91 :ARG1 立场 :ARG2 (缓和 :mod 一定))`.
    - 在 A、B 等 方面 没有 统一 标准 → `(exist-91 :ARG1 (方面 :example (and A B 等)) :ARG2 (标准 :mod 统一) :polarity -)`.
  - A presentational 有 followed by a verb ("本季 有 16 位 设计师 争取 冠军 头衔") is not a node. The verb is the root, and the time or place is `:temporal`/`:place`: `(争取-01 :ARG0 (设计师 :quant 16 :unit 位) :ARG2 头衔 :temporal 本季)`.
  - 婚姻 是 一男一女 之间 → `(exist-91 :ARG1 (之间 :op1 (and :op1 男 :op2 女)) :ARG2 婚姻)`.
  - An adjective predicate with no PropBank entry (人数不均, 版本 不 统一, 灾情 严重) → `have-mod-91`, with `:polarity -` on the have-mod-91 node for 不. 知名 → 知名-01. Check PropBank first (坚定-01 exists).
  - Possession (学员 只有 时间) → `have-91`.
- Subsets: X 当中 的 Y, and "N：A、B、C" naming members → `Y :ARG1-of (include-91 :ARG2 X)`.
  - 时尚之都：伦敦、巴黎… → `(时尚之都 :place (continent 欧洲) :ARG1-of (include-91 :ARG2 (and city …)))`.
- Relative clauses: the modified noun stays the node in its slot, and the verb hangs from it with `:ARGn-of`.
  - 由惠普公司提供的软件 → `(软件 :ARG1-of (提供-01 :ARG0 company))`.
  - Never put the verb in a list where the noun should be.
  - 机会 to do V, 新闻 that S → `(机会 :ARG1-of (identity-91 :ARG2 V))`, `(新闻 :ARG1-of (identity-91 :ARG1 S-event))`.
  - Time words for a span of an event: 别人 休息 的 时间 → `(时间 :duration-of (休息-01 :ARG0 别人))`; 院校 学习 阶段 → `(阶段 :duration-of (学习-01 :place 院校))`.
  - In "X 的 Y", X is `:possessor` (a person or organization) or `:mod`/`:topic` (a thing). X 的 标志 (sign of X) → `标志 :mod X`. X 活动 的 Y → `Y :place 活动`.
  - Event nouns modifying a noun become events: 国歌 演奏 指挥 → `(指挥 :mod (演奏-01 :ARG1 国歌))`. 国歌 的 使用 → `(使用-01 :ARG1 国歌)`.
  - 2009 中国 音乐 年度 人物 → `(人物 :mod 年度 :temporal (date-entity :year 2009) :topic 音乐 :place (country 中国))`.
  - Quoted content introduced by a noun (写下 感慨：“…”) → `(感慨 :ARG1-of (identity-91 :ARG2 content))`.
- Clause links:
  - 因…而 / 因为 / 由于 / 鉴于 / 所以 → root `(have-reason-91 :ARG1 result :ARG2 reason)`, with aspect state on the have-reason-91. Inside a larger structure (under but-91, or the ARG1 of 认为) use have-reason-91 there too. Use `:reason` only for short phrases.
  - 因为 inside reported speech → the gold has used `:cause` on the main event (`祝福-01 :cause 祝福-01`).
  - A physical cause may be `:cause` (受 地震 影响 而 封闭 → `封闭-01 :cause (影响-01 :ARG0 地震)`).
  - "A，他 只好 B" → A is the `:reason` of B.
  - 凭借 X → `:reason (凭借-01 :ARG0 person :ARG1 X)`, not `:manner`.
  - 为此 (for this reason) → `:reason (thing :refer-person 3rd :refer-number singular)`.
  - 但/不过/却/虽然…但:
    - 虽然…但, and a 但 that joins two main clauses or two speech acts → `but-91 :ARG1 first :ARG2 second`.
      - 梵蒂冈 表示 A，但 该 文件 指出 B → root `but-91 :ARG1 表示-01 :ARG2 指出-01`.
    - A sentence-initial 不过/但 that contrasts with the previous sentence → root `(but-91 :ARG2 main-event)` with no ARG1.
    - A contrast inside reported or taught content (A 不是 罪，但 B 却 是; X 是…，而 Y 不应…) → `contrast-91 :ARG1 :ARG2`. Drop 却 there.
    - A 却 inside an `and` list can stay `:mod 却`.
    - Never `and-contrast`, never `have-concession-91`, and never a third `:op3` on but-91.
  - Narrative sequences → `consecutive`. Use `and` only for parallel facts.
    - Markers: 并, 之后, 后来, 从此, 随后, 结果, 并于, A 之后 才 B.
    - Biography sentences that chain steps are consecutive at the root: 任…，出任…，至…不再 担任; 自办…，并 被 推举; 当选…，从此 进入…，并于…连任; 后来 通过…，并 考入.
  - 进入 政界 参政 → `进入-01 :purpose 参政-01`.
  - Sentence-initial 例如 → `(have-example-91 :ARG2 main event)`.
  - 在 某些 情况 下 (conditions under which something is allowed) → `:condition (情况 :mod (某些))`.
  - 这 对 X 具有 意义 → `(event :ARG0-of (具有-01 :ARG1 (意义 :mod 重要) :affectee X))`.
  - 根据 这份 声明 → gold `:place (声明 :mod (这份))`.
  - 在 X 方面 → `:topic X` (no 方面 node). 在 Y 的 基础 上 → `:place (基础 …)`. 道德 上 的 完美 → `(完美 :place (道德))`.
  - 以 《X》 为题 评价 Y → `(评价-02 :ARG0 … :ARG1 Y :instrument (题 :ARG0-of (为-01 :ARG1 X)))`.
- Temporal clauses:
  - A clause with 后/之前 takes its event as `:op1` of the Chinese word, attached with `:temporal` on the event of the main clause: `(后 :op1 当选-01)`, `(之前 :op1 离开-01)`, `(截至 :op1 date-entity)`, `(期间 :op1 地震)`.
  - Never make the 后-clause a separate op of a `consecutive` (except A 之后 才 B).
  - 在 X 时 / 在 X 中: the gold puts the clause's event directly under `:temporal` (`表示-01 :temporal 发表-01`, `看到-01 :temporal 提交-01`). Do the same.
  - 在 之后 的 考核 中 脱颖而出 → `脱颖而出-01 :ARG1 (考核 :temporal 之后)`.
  - 自 2008 年 当选 … 后 → `(后 :op1 (当选-01 :temporal date-entity))`; there is no 自 node.
  - 数天 后 → `(后 :op1 (temporal-quantity :quant (数) :unit (天)))`. 四个月内 → `(内 :op1 temporal-quantity)`.
  - 1968 年 底 → `(底 :part-of date-entity)`.
  - 2010 年 7 月 后，A，B，C → `(后 :op1 date)` as `:temporal` on the root `and`.
  - 翌年, 事先, 早前, 当时, 当年, 近年来, 最后, 同时, 一直, 从此 → their own concepts, under `:temporal`.
  - 在 会上 / 在 本次 挑战 中 → `:place 会上` / `:place (挑战 :mod 本次)`.
- Adverbs:
  - 先后, 曾, 才, 也, 还, 甚至, 同样, 并, 都, 却, 仍然, 分别, 只好, 不仅, 均, 结果, 成功, 通常 → `:mod` on the event.
  - 再次, 多次, 经常 → `:frequency`; 连续 → `:frequency` or `:mod`.
  - 亲自, 一同, 顺利 → `:manner`.
  - 开始 V → `(开始-01 :ARG0 :ARG1 V-event)`, never `:mod 开始`.
- Lists ending in 等: the head noun is the node, with `:example (sX / and :op1 … :opN (sY / 等))`.
  - 北京大学、…等十余所大学 → `(大学 :quant 十余 :unit 所 :example (and :op1 school … :op4 等))`.
  - 策划 A、B、C 等大型活动 → `(活动 :mod 大型 :example (and … 等))`.
  - 竹笛、口琴、二胡等民族乐器 → `(乐器 :mod 民族 :example (and … 等))`.
  - 例如/如 → `:example`: 出现 了 一些 乱象，如 A；B；C → `(乱象 :quant 一些 :example (and :op1 A :op2 B :op3 C))`.
- Purpose and causatives:
  - 到 X 招生 → `到-01 :ARG1 X :purpose 招生-01`. 带队 在 … 演出 → `带队-01 :purpose (演出-01 :place …)`.
  - 以 X 为 灵感, 设计 Y → `(为-02 :ARG0 X :ARG1 灵感 :purpose (设计-01 …) :aspect state)`.
  - 以 X 作为 材料, 设计 Y → `(作为-01 :ARG1 X :ARG2 材料 :purpose 设计-01 :aspect state)`.
  - 运用 X 设计 Y, 利用 X 练习 Y → `运用-01/利用-01 :purpose 设计-01/练习-01`.
  - 赴/前往 X 担任/汲取 → `:purpose`; several purposes go under one `and`.
  - 让 → `让-02 :ARG1 causee :ARG2 event`. A 通知 that tells someone to do something → `(通知 :ARG0-of (让-02 …))`.
  - 呼吁 → `呼吁-01 :ARG2 action` (让-02 under it: aspect endeavor).
  - 被 允许 V → `允许-01 :ARG1 V-event`, with the permitted person only as ARG0 inside V. Do not also make the person ARG1 of 允许.
  - 被 X 分配 吹奏 Y → `(分配-01 :ARG0 X :ARG1 (吹奏-00 :aspect habitual) :ARG2 person)`.
  - For a design made for someone (为 X 设计), attach X as `:affectee`.
- Aspect:
  - A single act is `performance`, even a contest entry or a scheduled event ("所有 挑战赛 以 队制 形式 进行"), and even with 多次.
  - Norms, prohibitions and general statements (不应 受到 考究, 仪式 不应 与 … 同时 进行, 不可 出现, 人们 不应该 阻止, 改变 立场 :polarity -, 教导) are `state`. Standing permissions (神父 可以 被 允许 祝福) are `habitual`.
  - Repeated acts over years (连续十年提出, regular playing of an instrument, 一直 试图 吸引) are `habitual`.
  - Holding a post, possession, identity, 包含, 用作, 享受, 知名, 喜欢, 坚定, 视, 连任 and 出现 (乱象) are `state`.
  - A learning process is `process`. Self-teaching and joining a team over a period (自学, 参加 宣传队) are `endeavor`.
  - Don't call a single event `activity`.
- Reported speech (表示, 称, 认为, 宣布, 指出): the content clause is ARG1. Do not write `:quote`. "在 Y 时 表示 Z" → `(表示-01 :ARG1 Z :temporal Y-event)`.
  - A quotation after 宣布/批准 with no reporting verb of its own → `:op` of the root `and`, as its own clause.
- Meetings: 第十二届 X 常务 委员会 第二十九次 会议 → `(会议 :ord (ordinal-entity :value 29 :unit 次) :part (political-organization :name … :ord (ordinal-entity :value 12 :unit 届)))`.
- Document-level temporal:
  - For a past narrative, biography or programme description, link each sentence's main event `(document-creation-time :before main-event)`. Use `:overlap` only for a state still true (现任, 知名).
  - Do not use `present-reference`/`future-reference` for events, only for vague time words like 如今.
  - Link each date-entity to its event: `(date :overlap event)`. Do not add `root :contained` triples for dates; the gold does not use them.
  - Link every other event of the sentence (embedded ones too) to the main event with `:overlap`/`:before`/`:after`. Every event needs a temporal parent.
- Coreference:
  - Chain every entity mentioned again across sentences, always earlier `:same-entity` later, sentence by sentence.
  - This covers people (pronouns and implicit-argument nodes included) and places (日照 in snt 1 and snt 6). Where they recur, it also covers organizations, magazines, companies, laws, 本季 (and the show), teams, 评审 and the recurring 设计师 group.
  - Use entity variables only, never a name node or a root.
  - An event mentioned again (通过 the law, the same 地震) is `:same-event`.
  - A subgroup (剩下 的 十强 设计师) is `:subset-of`.

The practice material is given to you in 3 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 2 (zh-t0006)

The document, one sentence per line: the sentence number, a tab, its words.

1	天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播
2	本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行
3	本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取代 迈可·寇斯 在 常座 评审 的 位置 ， 而 提姆·冈恩 却 为 设计师 的 指导 顾问
4	本季 有 16 位 设计师 争取 冠军 的 头衔
5	而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 科技 和 设备 、 由 欧莱雅 提供 的 十万美元 创业金 ， 以及 获得 在 罗德与泰勒 销售 其 设计 的 成衣 的 机会
6	而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元
7	16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队
8	本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装
9	每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
10	每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ， 而 本次 挑战 并 会 采用 3名 女模特儿 和 2名 男模特儿
11	每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计 并会 作为 SPiN 的 工作 制服
12	两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍摄 电视广告 的 礼服 和 2 款 用作 出席 香水 发布会 的 礼服
13	每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 海迪 并 分别 会 穿着 两款 优胜 设计 拍摄 电视广告 和 出席 香水 发布会
14	每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列
15	每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
16	鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layana 和 Stanley
17	而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle
18	剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙
19	本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并 会 以 投票 方式 投选 其 心爱 设计
20	而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权
21	设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， 并 运用 其 布料 设计 一款 前卫派 时装 和 一款 成衣
22	每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品
23	而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元
24	剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战 会 有 缝纫 助手 协助 设计师 完成 作品 ， 而 缝纫 助手 却 为 早前 被 淘汰 的 设计师
25	本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品
26	而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上
27	设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装
28	而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 纽约市 找寻 灵感
29	而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品
30	本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师
31	剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲自 拜访 和 指导 四强 设计师 ， 而 设计师 回到 纽约 后 并 会 有 缝纫 助手 协助 设计师 完成 设计
32	但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选出 能够 晋身 时装周 的 设计师
33	三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ， 最后 在 时装周 展示 其 时装 系列
34	最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军
35	本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事

### The annotator's annotation, run 1

I looked up the PropBank rolesets and checked the guidelines. The annotation follows; it is not fully verified against the gold.

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1s / show
            :name (s1n / name :op1 "天桥" :op2 "骄子")
            :ord (s1o / ordinal-entity :value 11 :unit 季))
        :ARG2 (s1p / 节目
            :mod (s1r / 竞赛 :mod (s1e / 实境))
            :topic (s1d / 设计 :mod (s1t / 时装)))
        :aspect state)
    :op2 (s1f / 首播-01
        :ARG0 (s1c / country :name (s1cn / name :op1 "美国"))
        :ARG1 s1s
        :temporal (s1dt / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有别-01
        :ARG0 (s2j / 季 :mod (s2b / 本))
        :ARG1 (s2x / 季 :mod (s2w / 以往) :mod (s2g / 各))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2j
        :ARG2 (s2t / 赛季 :mod (s2tt / 团体))
        :aspect state)
    :op3 (s2q / 进行-04
        :ARG0 (s2c / 挑战赛 :quant (s2sy / 所有))
        :manner (s2f / 形式 :mod (s2qd / 队制))
        :mod (s2d / 都)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人 :mod (s3j / 季 :mod (s3jb / 本)))
        :ARG2 (s3p / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3q / identity-91 :ARG2 (s3m0 / 名模 :mod (s3ch / 超级))))
        :mod (s3ts / 同样)
        :aspect state)
    :op2 (s3c / 联同-00
        :ARG0 s3p
        :companion (s3mg / 总监
            :mod (s3z / 专栏 :mod (s3sx / 时尚))
            :ARG3-of (s3o / have-org-role-91
                :ARG2 (s3mag / magazine :name (s3mn / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
        :aspect performance)
    :op3 (s3d0 / 担任-01
        :ARG0 s3p
        :ARG1 (s3rv / 评审 :mod (s3cz / 常座))
        :aspect performance)
    :op4 (s3k / 取代-01
        :ARG0 (s3d / 设计师)
        :ARG1 (s3ms / individual-person :name (s3mn2 / name :op1 "迈可·寇斯"))
        :ARG2 (s3w / 位置 :topic s3rv)
        :temporal (s3qi / 起 :op1 s3j)
        :aspect performance)
    :op5 (s3y / identity-91
        :ARG1 (s3g / individual-person :name (s3gn / name :op1 "提姆·冈恩"))
        :ARG2 (s3gg / 顾问 :mod (s3gz / 指导) :possessor s3d)
        :mod (s3que / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4c / 争取-01
    :ARG0 (s4d / 设计师 :quant 16 :unit 位)
    :ARG2 (s4h / 头衔 :mod (s4m / 冠军))
    :temporal (s4j / 季 :mod (s4jb / 本))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5g / 得到-01
    :ARG0 (s5w / 设计师 :mod (s5cg / 冠军))
    :ARG1 (s5a / and
        :op1 (s5sp / 专访
            :mod (s5tx / 特别)
            :mod (s5nei / 内页)
            :possessor (s5mag / magazine :name (s5mn / name :op1 "美丽" :op2 "佳人" :op3 "杂志")))
        :op2 (s5car / vehicle
            :name (s5cn / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
            :quant 1 :unit 辆
            :mod (s5xing / 型 :temporal (s5y / date-entity :year 2013)))
        :op3 (s5tc / and
            :op1 (s5kj / 科技
                :ARG1-of (s5hp0 / 提供-01
                    :ARG0 (s5hp / company :name (s5hpn / name :op1 "惠普" :op2 "公司"))
                    :aspect performance)
                :ARG1-of (s5jz / 价值-01
                    :ARG1 (s5m1 / monetary-quantity :quant 50000 :unit 美元)
                    :aspect state))
            :op2 (s5sb / 设备 :ARG1-of (s5hp2 / 提供-01 :ARG0 s5hp :aspect performance)))
        :op4 (s5cy / 创业金
            :quant 100000 :unit 美元
            :ARG1-of (s5ol0 / 提供-01
                :ARG0 (s5ol / company :name (s5oln / name :op1 "欧莱雅"))
                :aspect performance))
        :op5 (s5jh / 获得-01
            :ARG0 s5w
            :ARG1 (s5ji / 机会
                :ARG1-of (s5id / identity-91
                    :ARG2 (s5xs / 销售-01
                        :ARG0 (s5lt / company :name (s5ltn / name :op1 "罗德与泰勒"))
                        :ARG1 (s5cl / 成衣 :mod (s5sj / 设计 :possessor s5w))
                        :aspect performance))))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w2 / 胜出-01
            :companion (s6d / 设计师 :mod (s6cg / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6ap / 机会
            :ARG1-of (s6id / identity-91
                :ARG2 (s6pub / 刊登-01
                    :ARG0 (s6mag2 / magazine :name (s6mn2 / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))
                    :ARG2 s6m
                    :aspect performance)))
        :op2 (s6mq / monetary-quantity
            :quant 25000 :unit 美元
            :ARG1-of (s6oy / 提供-01
                :ARG0 (s6oy2 / company :name (s6oy3 / name :op1 "欧莱雅"))
                :aspect performance)))
    :mod (s6b / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 来到-01
        :ARG0 (s7d / 设计师 :quant 16 :unit 位)
        :ARG1 (s7n / city :name (s7nn / name :op1 "纽约"))
        :mod (s7b / 并)
        :aspect performance)
    :op2 (s7t / 告知-01
        :ARG2 s7d
        :ARG1 (s7i / identity-91
            :ARG1 (s7h / 季 :mod (s7hb / 本))
            :ARG2 (s7gr / 赛季 :mod (s7gt / 团体))
            :aspect state)
        :aspect performance)
    :op3 (s7f / 分-01
        :ARG0 (s7pg / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队 :quant 2)
        :mod (s7bb / 并)
        :temporal (s7sj / 事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8v / 须-01
    :ARG0 (s8d / 设计师 :mod (s8ge / 每位))
    :ARG1 (s8w / 为-02
        :ARG0 (s8ny / city :name (s8nyn / name :op1 "纽约"))
        :ARG1 (s8g / 灵感)
        :purpose (s8e / 设计-01
            :ARG0 s8d
            :ARG1 (s8sy / 时装 :quant 1 :unit 款
                :ARG0-of (s8r / 代表-01
                    :ARG1 (s8fg / 风格 :possessor s8d)))
            :aspect performance)
        :aspect state)
    :temporal (s8c / 挑战 :mod (s8bc / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师 :part (s9mq / 每队))
        :ARG2 (s9and / and
            :op1 (s9yu / 预算 :ARG1-of (s9i / identity-91 :ARG2 (s9mo / monetary-quantity :quant 1000 :unit 美元)))
            :op2 (s9sj / 时间 :ARG1-of (s9i2 / identity-91 :ARG2 (s9tq / temporal-quantity :quant 1 :unit 天))))
        :purpose (s9w / 完成-01 :ARG0 s9d :ARG1 (s9z / 作品) :aspect performance)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9yz / 优胜者)
        :ARG1 (s9q / 权 :mod (s9x / 豁免-01
            :ARG1 (s9t / 淘汰-01 :place (s9ct / 挑战 :mod (s9xy / 下一场)) :aspect process)
            :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10v / 须-01
        :ARG0 (s10d / 设计师 :part (s10mq / 每队))
        :ARG1 (s10de / 设计-01
            :ARG0 s10d
            :ARG1 (s10u / 制服 :quant 5 :unit 款 :mod (s10gz / 工作))
            :affectee (s10club / 俱乐部
                :mod (s10pp / 乒乓) :mod (s10ss / 社交)
                :ARG1-of (s10cr2 / 创办-01
                    :ARG0 (s10su / individual-person
                        :name (s10sn / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10id / identity-91 :ARG2 (s10yy / 演员 :mod (s10zh / 知名))))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10bh / 包含-01
        :ARG0 s10u
        :ARG1 (s10and / and
            :op1 (s10f1 / 服 :mod (s10m1 / 男) :mod (s10sh / 侍应))
            :op2 (s10f2 / 服 :mod (s10f / 女) :mod (s10sh2 / 侍应))
            :op3 (s10f3 / 服 :mod (s10q / 球童)))
        :aspect state)
    :op3 (s10cr / 采用-01
        :ARG0 (s10bc / 挑战 :mod (s10bcn / 本次))
        :ARG1 (s10and2 / and
            :op1 (s10mdl / 模特儿 :quant 3 :unit 名 :mod (s10nv / 女))
            :op2 (s10mdl2 / 模特儿 :quant 2 :unit 名 :mod (s10nm / 男)))
        :mod (s10bing / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师 :part (s11mq / 每队))
        :ARG2 (s11and / and
            :op1 (s11yu / 预算 :ARG1-of (s11i / identity-91 :ARG2 (s11mo / monetary-quantity :quant 500 :unit 美元)))
            :op2 (s11sj / 时间 :ARG1-of (s11i2 / identity-91 :ARG2 (s11tq / temporal-quantity :quant 1 :unit 天))))
        :purpose (s11w / 完成-01 :ARG0 s11d :ARG1 (s11z / 作品) :aspect performance)
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11yz / 优胜者)
        :ARG1 (s11q / 权 :mod (s11x / 豁免-01
            :ARG1 (s11t / 淘汰-01 :place (s11ct / 挑战 :mod (s11xy / 下一场)) :aspect process)
            :aspect process))
        :mod (s11bu / 不仅)
        :aspect performance)
    :op3 (s11zz / 作为-01
        :ARG1 (s11sj2 / 设计 :mod (s11yw / 优胜) :possessor s11yz)
        :ARG2 (s11zhi / 制服 :mod (s11gg / 工作) :possessor (s11sp / company :name (s11spn / name :op1 "SPiN")))
        :mod (s11bing / 并)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12v / 须-01
        :ARG0 (s12d / 设计师 :part (s12lq / 队 :quant 2))
        :ARG1 (s12de / 设计-01
            :ARG0 s12d
            :ARG1 (s12dr / 礼服 :quant 2 :unit 款
                :ARG1-of (s12yo / 用作-01
                    :ARG2 (s12xc / 宣传-01
                        :ARG1 (s12pb / product
                            :name (s12pn / name :op1 "Surprise")
                            :mod (s12xs / 香水)
                            :possessor (s12h / individual-person :name (s12hn / name :op1 "海蒂·克隆")))
                        :aspect performance)
                    :aspect state))
            :affectee s12h
            :aspect performance)
        :aspect state)
    :op2 (s12v2 / 须-01
        :ARG0 s12d
        :ARG1 (s12de2 / 设计-01
            :ARG0 s12d
            :ARG1 (s12and2 / and
                :op1 (s12dr2 / 礼服 :quant 4 :unit 款
                    :ARG1-of (s12yo2 / 用作-01
                        :ARG2 (s12pz / 拍摄-01
                            :ARG1 (s12ad / 广告 :mod (s12tv / 电视))
                            :aspect performance)
                        :aspect state))
                :op2 (s12dr3 / 礼服 :quant 2 :unit 款
                    :ARG1-of (s12yo3 / 用作-01
                        :ARG2 (s12cx / 出席-01
                            :ARG1 (s12fb / 发布会 :mod (s12xs2 / 香水))
                            :aspect performance)
                        :aspect state)))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13d / 设计师 :part (s13mq / 每队))
        :ARG2 (s13and / and
            :op1 (s13yu / 预算 :ARG1-of (s13i / identity-91 :ARG2 (s13mo / monetary-quantity :quant 1200 :unit 美元)))
            :op2 (s13sj / 时间 :ARG1-of (s13i2 / identity-91 :ARG2 (s13tq / temporal-quantity :quant 1 :unit 天))))
        :purpose (s13w / 完成-01 :ARG0 s13d :ARG1 (s13z / 作品) :aspect performance)
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13yz / 设计师 :quant 2 :unit 位 :mod (s13yw / 优胜))
        :ARG1 (s13q / 权 :mod (s13x / 豁免-01
            :ARG1 (s13t / 淘汰-01 :place (s13ct / 挑战 :mod (s13xy / 下一场)) :aspect process)
            :aspect process))
        :mod (s13bu / 不仅)
        :aspect performance)
    :op3 (s13m / 穿-01
        :ARG0 (s13hd / individual-person :name (s13hn / name :op1 "海迪"))
        :ARG1 (s13ds / 设计 :quant 2 :unit 款 :mod (s13yw2 / 优胜))
        :mod (s13bi / 并)
        :mod (s13fb / 分别)
        :purpose (and-x / and
            :op1 (s13pz / 拍摄-01 :ARG0 s13hd :ARG1 (s13ad / 广告 :mod (s13tv / 电视)) :aspect performance)
            :op2 (s13cx / 出席-01 :ARG0 s13hd :ARG1 (s13fb2 / 发布会 :mod (s13xs / 香水)) :aspect performance))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 须-01
    :ARG0 (s14d / 设计师 :part (s14mq / 每队))
    :ARG1 (s14zz / 作为-01
        :ARG1 (s14and / and
            :op1 (s14hua / 花)
            :op2 (s14sc / 素材 :mod (s14wj / 五金)))
        :ARG2 (s14cl / 材料 :topic (s14tz / 挑战 :mod (s14bc / 本次)))
        :purpose (s14sj / 设计-01
            :ARG0 s14d
            :ARG1 (s14xl / 系列 :quant 1 :unit 个
                :ARG0-of (s14bh / 包含-01
                    :ARG1 (s14sh / 设计 :quant 6 :unit 款)))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师 :part (s15mq / 每队))
        :ARG2 (s15and / and
            :op1 (s15yu / 预算 :ARG1-of (s15i / identity-91 :ARG2 (s15mo / monetary-quantity :quant 2500 :unit 美元)))
            :op2 (s15sj / 时间 :ARG1-of (s15i2 / identity-91 :ARG2 (s15tq / temporal-quantity :quant 2 :unit 天))))
        :purpose (s15w / 完成-01 :ARG0 s15d :ARG1 (s15z / 作品) :aspect performance)
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15yz / 优胜者)
        :ARG1 (s15q / 权 :mod (s15x / 豁免-01
            :ARG1 (s15t / 淘汰-01 :place (s15ct / 挑战 :mod (s15xy / 下一场)) :aspect process)
            :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16r / have-reason-91
        :ARG1 (s16x / 选择-01
            :ARG0 (s16ds / 设计师 :mod (s16tm / 梦之队 :name? ))
            :aspect performance)
        :ARG2 (s16hm / have-mod-91 :ARG1 (s16rn / 人数 :mod (s16two / 两队)) :ARG2 (s16bj / 不均)))
    :op2 (s16s / 选择-01
        :ARG0 (s16tm2 / team :name (s16tmn / name :op1 "梦之队"))
        :ARG1 (s16and / and
            :op1 (individual-person :name (s16n1 / name :op1 "Layana"))
            :op2 (s16n2 / individual-person :name (s16nn / name :op1 "Stanley")))
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17s / 选择-01
        :ARG0 (s17tm / team :name (s17tn / name :op1 "保持真我队"))
        :ARG1 (s17j / 加入-01
            :ARG0 (s17q / 队员 :quant 1 :unit 名 :part-of (s17tm2 / team :name (s17tn2 / name :op1 "梦之队")))
            :ARG1 s17tm
            :aspect performance)
        :mod (s17b / 同样)
        :aspect performance)
    :op2 (s17s2 / 选择-01
        :ARG0 (s17p / individual-person :refer-person 3rd :refer-number plural)
        :ARG1 (s17m / individual-person :name (s17mn / name :op1 "Michelle"))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18v / 须-01
    :ARG0 (s18d / 设计师 :part (s18mq / 每队))
    :ARG1 (s18zz / 作为-01
        :ARG1 (s18gj / 胶带)
        :ARG2 (s18cl / 材料 :topic (s18tz / 挑战 :mod (s18bc / 本次)))
        :purpose (s18sj / 设计-01
            :ARG0 s18d
            :ARG1 (s18lq / 礼裙 :quant 1 :unit 款 :mod (s18ws / 晚会 :mod (s18by / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18hu / 后
        :op1 (s18xz / 选择-01
            :ARG0 (s18sh / 设计师 :mod (s18sy / 剩下) :mod (s18sr / 十强))
            :ARG1 (s18pt / 拍档 :mod (s18qi / 其))
            :mod (s18cx / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师 :mod (s19bc / 本次) :mod (s19ch / 挑战))
        :ARG2 (s19tm / 时间 :ARG0-of (s19bu / 不足-01 :ARG2 (s19tq / temporal-quantity :quant 1 :unit 天)))
        :purpose (s19w / 完成-01 :ARG0 s19d :ARG1 (s19z / 作品) :aspect performance)
        :aspect state)
    :op2 (s19g / 前往-01
        :ARG0 s19d
        :ARG1 (s19ws / 晚会 :mod (s19by / 毕业) :possessor (s19sc / 学校 :mod (s19mo / 某)))
        :temporal (s19ev / 晚上)
        :mod (s19gg / 更)
        :purpose (s19zs / 展示-01 :ARG0 s19d :ARG1 (s19ds / 设计 :possessor s19d) :recipient (s19gs / 高中生) :aspect performance)
        :aspect performance)
    :op3 (s19t / 投选-00
        :ARG0 (s19gz / 高中生)
        :ARG1 (s19xs / 设计 :mod (s19xn / 心爱) :possessor (s19ss / 人 :ARG0-of? ))
        :manner (s19f / 方式 :mod (s19vt / 投票-01 :ARG0 s19gz))
        :mod (s19bi / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20y / 优胜者 :topic (s20c / 挑战 :mod (s20bc / 本次)))
    :ARG1 (s20q / 权 :mod (s20x / 豁免-01
        :ARG1 (s20t / 淘汰-01
            :place (s20ct / 挑战 :mod (s20xy / 下一场) :mod (s20zx / 最后) :quant 1 :unit 个 :mod (s20bj / 本季))
            :aspect process)
        :aspect process))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21v / 须-01
        :ARG0 (s21d / 设计师 :quant 2 :unit 人)
        :ARG1 (s21ws / 为-02
            :ARG0 (s21mu / museum :name (s21mn / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21g / 灵感)
            :aspect state)
        :aspect state)
    :op2 (s21y / 运用-01
        :ARG0 s21d
        :ARG1 (s21sw / 软件 :mod (s21sd / 设计 :mod (s21bu / 布料))
            :ARG1-of (s21tg / 提供-01 :ARG0 (s21hp / company :name (s21hpn / name :op1 "惠普" :op2 "公司")) :aspect performance))
        :purpose (s21de / 设计-01 :ARG0 s21d :ARG1 (s21hw / 布料 :mod (s21hh / 花纹)) :aspect performance)
        :aspect performance)
    :op3 (s21y2 / 运用-01
        :ARG0 s21d
        :ARG1 (s21bu2 / 布料)
        :purpose (s21de2 / 设计-01
            :ARG0 s21d
            :ARG1 (s21and / and
                :op1 (s21sh / 时装 :quant 1 :unit 款 :mod (s21qy / 前卫派))
                :op2 (s21cf / 成衣 :quant 1 :unit 款))
            :aspect performance)
        :mod (s21bing / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / have-91
    :ARG1 (s22d / 设计师 :part (s22mq / 每队))
    :ARG2 (s22and / and
        :op1 (s22yu / 预算 :ARG1-of (s22i / identity-91 :ARG2 (s22mo / monetary-quantity :quant 200 :unit 美元)))
        :op2 (s22sj / 时间 :ARG1-of (s22i2 / identity-91 :ARG2 (s22tq / temporal-quantity :quant 2 :unit 天))))
    :purpose (s22and2 / and
        :op1 (s22gm / 购买-01 :ARG0 s22d :ARG1 (s22qt / 布料 :mod (s22qs / 其他)) :aspect performance)
        :op2 (s22w / 完成-01 :ARG0 s22d :ARG1 (s22z / 作品) :aspect performance))
    :mod (s22bn / 并)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23y / 优胜者)
    :ARG1 (s23and / and
        :op1 (s23jsj / 计算机 :quant 1 :unit 部 :mod (s23bj / 笔记本))
        :op2 (s23m / monetary-quantity :quant 10000 :unit 美元
            :ARG1-of (s23tg / 提供-01 :ARG0 (s23hp / company :name (s23hpn / name :op1 "惠普" :op2 "公司")) :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24t / 告知-01
        :ARG2 (s24d / 设计师 :quant 5 :unit 位 :mod (s24x / 剩下) :mod (s24y / 五强))
        :ARG1 (s24p / 进行-04
            :ARG0 (s24c / 挑战 :quant (s24sy / 所有))
            :manner (s24f / 形式 :mod (s24qd / 队制))
            :polarity -
            :temporal (s24qi / 起 :op1 (s24bc / 挑战 :mod (s24bn / 本次)))
            :aspect state)
        :aspect performance)
    :ARG2 (s24r / have-reason-91
        :ARG1 (s24hz / 协助-02
            :ARG0 (s24zj / 助手 :mod (s24fz / 缝纫))
            :ARG1 s24d
            :ARG2 (s24wc / 完成-01 :ARG0 s24d :ARG1 (s24zz / 作品) :aspect performance)
            :temporal (s24ht / 其后)
            :aspect performance)
        :ARG2 (s24gt / identity-91 :ARG1 (s24ch / 季 :mod (s24cb / 本)) :ARG2 (s24tz / 赛季 :mod (s24tt / 团体)) :aspect state)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25d / 设计-01
        :ARG0 (s25ds / 设计师 :mod (s25bc / 本次) :mod (s25wz / 挑战))
        :ARG1 (s25sh / 时装 :quant 1 :unit 套 :mod (s25fm / 封面 :part-of? ))
        :affectee (s25mg / magazine :name (s25mn / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25mt / 设计师 :part (s25mq / 每位))
        :ARG2 (s25and / and
            :op1 (s25yu / 预算 :ARG1-of (s25i / identity-91 :ARG2 (s25mo / monetary-quantity :quant 250 :unit 美元)))
            :op2 (s25sj / 时间 :ARG1-of (s25i2 / identity-91 :ARG2 (s25tq / temporal-quantity :quant 1 :unit 天))))
        :purpose (s25w / 完成-01 :ARG0 s25mt :ARG1 (s25z / 作品) :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26c / 穿-01
        :ARG0 (s26j / individual-person :name (s26jn / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26sj / 设计 :mod (s26yw / 优胜))
        :aspect performance)
    :op2 (s26p / 刊载-01
        :ARG0 (s26mg / magazine :name (s26mn / name :op1 "美丽佳人" :op2 "美国版"))
        :ARG1 (s26sj2 / 设计 :mod (s26yw2 / 优胜))
        :place (s26fc / 封面)
        :temporal (s26dt / date-entity :year 2013 :month 5)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27v / 须-01
    :ARG0 (s27d / 设计师)
    :ARG1 (s27qz / 前往-01
        :ARG0 (s27dd / 设计师 :companion (s27h / 助手 :mod (s27fz / 缝纫)))
        :ARG1 (s27sc / 时尚之都 :place (s27eu / continent :name (s27eun / name :op1 "欧洲"))
            :ARG1-of (s27in / include-91
                :ARG2 (s27and / and
                    :op1 (s27ld / city :name (s27ldn / name :op1 "伦敦"))
                    :op2 (s27bl / city :name (s27bln / name :op1 "巴黎"))
                    :op3 (s27bl2 / city :name (s27blb / name :op1 "柏林"))
                    :op4 (s27bs / city :name (s27bsn / name :op1 "巴塞罗那")))))
        :mod (s27fb / 分别)
        :purpose (s27and2 / and
            :op1 (s27hx / 汲取-01 :ARG0 s27dd :ARG1 (s27lg / 灵感) :aspect performance)
            :op2 (s27sj / 设计-01
                :ARG0 s27dd
                :ARG1 (s27sh / 时装 :quant 1 :unit 款 :mod (s27gd / 高级) :mod (s27dz / 定制))
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28i / identity-91
        :ARG1 (s28bc / 挑战 :mod (s28bn / 本次))
        :ARG2 (s28g / 生死战
            :ARG1-of (s28y / 运用-01
                :ARG0 (s28m / individual-person
                    :name (s28mn / name :op1 "Michelle")
                    :ARG1-of (s28tt / 淘汰-01 :mod (s28xn / 险) :temporal (s28sh / 挑战 :mod (s28sg / 上场)) :aspect performance))
                :ARG1 (s28j / 机会 :ord (s28o / ordinal-entity :value 2 :unit 次)
                    :ARG1-of (s28gv / 给予-01 :ARG0 (s28pl / 评审 :refer-number plural) :ARG2 s28m :aspect performance))
                :aspect performance))
        :mod (s28tg / 同样)
        :aspect state)
    :op2 (s28v / 须-01
        :ARG0 s28m
        :ARG1 (s28l / 留-01
            :ARG0 s28m
            :ARG1 (s28cy / city :name (s28cyn / name :op1 "纽约市"))
            :purpose (s28zh / 找寻-01 :ARG0 s28m :ARG1 (s28lg / 灵感) :aspect performance)
            :aspect state)
        :mod (s28qu / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29h / have-91
        :ARG1 (s29d / 设计师 :part (s29mq / 每位))
        :ARG2 (s29and / and
            :op1 (s29yu / 预算 :ARG1-of (s29i / identity-91 :ARG2 (s29mo / monetary-quantity :quant 1000 :unit 美元)))
            :op2 (s29sj / 时间 :ARG1-of (s29i2 / identity-91 :ARG2 (s29tq / temporal-quantity :quant 2 :unit 天))))
        :purpose (s29w / 完成-01 :ARG0 s29d :ARG1 (s29z / 作品) :aspect performance)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30a / identity-91
    :ARG1 (s30bc / 挑战 :mod (s30bn / 本次))
    :ARG2 (s30z / 挑战 :mod (s30zc / 最后) :mod (s30bj / 本季) :quant 1 :unit 场)
    :mod (s30tg / 同样)
    :aspect state)

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31v / 须-01
        :ARG0 (s31d / 设计师 :mod (s31sy / 剩下) :mod (s31sq / 四强))
        :ARG1 (s31y / 运用-01
            :ARG0 s31d
            :ARG1 (s31yu / 预算 :ARG1-of (s31i / identity-91 :ARG2 (s31mo / monetary-quantity :quant 10000 :unit 美元)))
            :purpose (s31sj / 设计-01
                :ARG0 s31d
                :ARG1 (s31xl / 系列 :quant 1 :unit 个 :mod (s31qz / 秋装)
                    :ARG0-of (s31bh / 包含-01 :ARG1 (s31sh / 设计 :quant 12 :unit 款)))
                :aspect performance)
            :aspect performance)
        :temporal (s31nei / 内 :op1 (s31tq / temporal-quantity :quant 4 :unit 月))
        :aspect state)
    :op2 (s31b / and
        :op1 (s31bai / 拜访-01 :ARG0 (s31tm / individual-person :name (s31tmn / name :op1 "提姆·冈恩")) :ARG1 s31d :manner (s31zq / 亲自) :aspect performance)
        :op3 (s31zd / 指导-01 :ARG0 s31tm :ARG1 s31d :aspect performance))
    :op3 (s31xs / 协助-02
        :ARG0 (s31zj / 助手 :mod (s31fz / 缝纫))
        :ARG1 s31d
        :ARG2 (s31wc / 完成-01 :ARG0 s31d :ARG1 (s31zz / 设计) :aspect performance)
        :temporal (s31hz / 后 :op1 (s31hw / 回到-01 :ARG0 s31d :ARG1 (s31ny / city :name (s31nn / name :op1 "纽约")) :aspect performance))
        :mod (s31bb / 并)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / but-91
    :ARG2 (s32r / have-reason-91
        :ARG1 (s32a / and
            :op1 (s32v / 须-01
                :ARG0 (s32d / 设计师 :mod (s32sq / 四强))
                :ARG1 (s32zs / 展示-01
                    :ARG0 s32d
                    :ARG1 (s32xl / 设计 :quant 3 :unit 款 :part-of (s32xs / 系列))
                    :recipient (s32pl / 评审 :refer-number plural)
                    :temporal (s32hz / 后 :op1 (s32hw / 回到-01 :ARG0 s32d :ARG1 (s32ny / city :name (s32nn / name :op1 "纽约"))))
                    :aspect performance)
                :aspect state)
            :op2 (s32x / 选出-01
                :ARG0 (s32pl2 / 评审 :refer-number plural)
                :ARG1 (s32sd / 设计师 :ARG0-of (s32jn / 晋身-00 :ARG1 (s32zs2 / 时装周)))
                :aspect performance))
        :ARG2 (s32jm / 晋身-00
            :ARG0 (s32rn / 人 :quant 3 :mod (s32zh / 只))
            :ARG1 (s32zs3 / 时装周)
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33v / 须-01
    :ARG0 (s33d / 设计师 :mod (s33sq / 三强))
    :ARG1 (s33a / and
        :op1 (s33y / 运用-01
            :ARG0 s33d
            :ARG1 (s33sj / 时间 :mod (s33sy / 剩下))
            :purpose (s33w / 完成-01
                :ARG0 s33d
                :ARG1 (s33gz / 工作 :mod (s33zb / 准备)
                    :topic (s33xl / 系列 :mod (s33zh / 最后) :mod (s33sf / 时装周)))
                :aspect performance)
            :aspect performance)
        :op2 (s33sh / 试衣-01 :ARG0 s33d :affectee (s33mx / 模特儿) :aspect performance)
        :op3 (s33tl / 讨论-01
            :ARG0 s33d
            :ARG1 (s33sj2 / 设计 :topic (s33fh / and :op1 (s33fx / 发型) :op2 (s33hu / 化妆)))
            :companion (s33zs / 造型师)
            :aspect performance)
        :op4 (s33zs2 / 展示-01
            :ARG0 s33d
            :ARG1 (s33xl2 / 系列 :possessor s33d :mod (s33sz / 时装))
            :place (s33sf2 / 时装周)
            :temporal (s33zj / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34pl / 评审 :refer-number plural)
    :ARG1 (s34cj / 冠军 :mod (s34bj / 本季))
    :manner (s34dz / 点出-01
        :ARG0 s34pl
        :ARG1 (s34yq / 优缺点 :topic (s34xl / 系列 :possessor s34pl2? ))
        :aspect performance)
    :temporal (s34zj / 最后)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35i / identity-91
    :ARG1 (s35jb / 集 :mod (s35bj / 本))
    :ARG2 (s35hg / 回顾-01 :ARG1 (s35jd / 季 :ord (s35o / ordinal-entity :value 11 :unit 季)))
    :aspect state)
(s35r / 回顾-01
    :ARG0 (s35d / 设计师 :topic (s35jd2 / 季 :ord (s35o2 / ordinal-entity :value 11 :unit 季)) :mod (s35sy / 所有))
    :companion (s35ed / 编辑 :mod (s35gj / 高级) :mod (s35sh / 时尚)
        :ARG3-of (s35hz / have-org-role-91 :ARG2 (s35mg / magazine :name (s35mn / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
    :ARG1 (s35wz / 往事 :mod (s35bj2 / 本季))
    :manner (s35yt / 一同)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (root :contained s1dt)
               (s1dt :overlap s1f)
               (s1f :overlap s1i)
               (document-creation-time :before s2q)
               (document-creation-time :before s3k)
               (document-creation-time :before s4c)
               (document-creation-time :before s5g)
               (document-creation-time :before s6g)
               (document-creation-time :before s7c)
               (document-creation-time :before s8v)
               (document-creation-time :before s9h)
               (document-creation-time :before s10v)
               (document-creation-time :before s11h)
               (document-creation-time :before s12v)
               (document-creation-time :before s13a)
               (document-creation-time :before s14a)
               (document-creation-time :before s15h)
               (document-creation-time :before s16s)
               (document-creation-time :before s17s)
               (document-creation-time :before s18v)
               (document-creation-time :before s19h)
               (document-creation-time :before s20g)
               (document-creation-time :before s21v)
               (document-creation-time :before s22a)
               (document-creation-time :before s23g)
               (document-creation-time :before s24b)
               (document-creation-time :before s25d)
               (document-creation-time :before s26a)
               (document-creation-time :before s27v)
               (document-creation-time :before s28a)
               (document-creation-time :before s29h)
               (document-creation-time :before s30a)
               (document-creation-time :before s31a)
               (document-creation-time :before s32b)
               (document-creation-time :before s33v)
               (document-creation-time :before s34x)
               (document-creation-time :before s35i)
               (s5g :overlap s5jh)
               (s6g :overlap s6id)
               (s9h :overlap s9g)
               (s11h :overlap s11g)
               (s13a :overlap s13g)
               (s24t :overlap s24p)
               (s31v :overlap s31y)
               (s33v :overlap s33y))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1f)
            (author :full-affirmative s2y)
            (author :full-affirmative s2i)
            (author :full-affirmative s2q)
            (author :full-affirmative s3i)
            (author :full-affirmative s3c)
            (author :full-affirmative s3d0)
            (author :full-affirmative s3k)
            (author :full-affirmative s3y)
            (author :full-affirmative s4c)
            (author :full-affirmative s5g)
            (author :full-affirmative s5jh)
            (author :full-affirmative s6g)
            (author :full-affirmative s6w2)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7f)
            (author :full-affirmative s8v)
            (author :full-affirmative s8w)
            (author :full-affirmative s8e)
            (author :full-affirmative s9h)
            (author :full-affirmative s9g)
            (author :full-affirmative s10v)
            (author :full-affirmative s10de)
            (author :full-affirmative s10cr)
            (author :full-affirmative s11h)
            (author :full-affirmative s11g)
            (author :full-affirmative s11zz)
            (author :full-affirmative s12v)
            (author :full-affirmative s12de)
            (author :full-affirmative s13a)
            (author :full-affirmative s13g)
            (author :full-affirmative s13m)
            (author :full-affirmative s14a)
            (author :full-affirmative s15h)
            (author :full-affirmative s15g)
            (author :full-affirmative s16s)
            (author :full-affirmative s17s)
            (author :full-affirmative s18v)
            (author :full-affirmative s19h)
            (author :full-affirmative s19g)
            (author :full-affirmative s20g)
            (author :full-affirmative s21v)
            (author :full-affirmative s21y)
            (author :full-affirmative s22a)
            (author :full-affirmative s23g)
            (author :full-affirmative s24b)
            (author :full-affirmative s24t)
            (author :full-affirmative s25d)
            (author :full-affirmative s26c)
            (author :full-affirmative s26p)
            (author :full-affirmative s27v)
            (author :full-affirmative s28a)
            (author :full-affirmative s28y)
            (author :full-affirmative s29h)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (author :full-affirmative s32b)
            (author :full-affirmative s33v)
            (author :full-affirmative s34x)
            (author :full-affirmative s35i)
            (author :full-affirmative s35r))
    :coref ((s1s :same-entity s2j)
            (s2j :same-entity s3j)
            (s3j :same-entity s4jb)
            (s3d :same-entity s4d)
            (s3p :same-entity s12h)
            (s3mag :same-entity s5mag)
            (s5mag :same-entity s6mag2)
            (s6mag2 :same-entity s25mg)
            (s25mg :same-entity s26mg)
            (s26mg :same-entity s35mg)
            (s4d :same-entity s5w)
            (s5w :subset-of s4d)
            (s6d :same-entity s5w)
            (s7d :same-entity s8d)
            (s8d :same-entity s9d)
            (s9d :same-entity s10d)
            (s10d :same-entity s11d)
            (s11d :same-entity s12d)
            (s12d :same-entity s13d)
            (s13d :same-entity s14d)
            (s14d :same-entity s15d)
            (s15d :same-entity s18d)
            (s18d :same-entity s19d)
            (s19d :same-entity s21d)
            (s21d :same-entity s22d)
            (s22d :same-entity s24d)
            (s24d :same-entity s25ds)
            (s25ds :same-entity s27d)
            (s27d :same-entity s31d)
            (s31d :same-entity s32d)
            (s32d :same-entity s33d)
            (s7n :same-entity s8ny)
            (s8ny :same-entity s27eu)
            (s31tm :same-entity s3g)
            (s3g :same-entity s31tm)
            (s28m :same-entity s28m)
            (s16tm2 :same-entity s17tm2)
            (s17tm :same-entity s17tm)
            (s5hp :same-entity s21hp)
            (s21hp :same-entity s23hp)
            (s32pl :same-entity s34pl)
            (s28pl :same-entity s34pl)
            (s32pl2 :same-entity s34pl)
            (s34pl :same-entity s34pl))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1h / 首播-01
    :ARG0 (s1c / country
        :name (s1cn / name :op1 "美国"))
    :ARG1 (s1s / show
        :name (s1sn / name :op1 "天桥" :op2 "骄子")
        :ord (s1o / ordinal-entity :value 11 :unit 季)
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 节目
                :mod (s1j / 竞赛
                    :mod (s1x / 实境)
                    :topic (s1k / 设计-01
                        :ARG1 (s1t / 时装)
                        :aspect performance)))
            :aspect state
            :modal-strength full-affirmative)))
    :temporal (s1d / date-entity :year 2013 :month 1 :day 24)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有别-01
        :ARG0 (s2s / 季 :mod (s2b / 本))
        :ARG1 (s2p / 季
            :mod (s2q / 以往)
            :quant (s2r / 各))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2s
        :ARG2 (s2g / 赛季 :mod (s2t / 团体))
        :aspect state)
    :op3 (s2c / 进行-04
        :ARG0 (s2h / 挑战赛 :quant 所有)
        :manner (s2f / 形式 :mod (s2m / 队制))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p0 / 主持人 :topic (s3s / 季 :mod 本))
        :ARG2 (s3h / individual-person
            :name (s3hn / name :op1 "海蒂·克隆")
            :ARG1-of (s3m0 / identity-91
                :ARG2 (s3m / 名模 :mod (s3j / 超级))
                :aspect state))
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 s3h
        :ARG1 (s3r / 评审 :mod (s3q / 常座))
        :manner (s3l / 联同-00
            :actor s3h
            :companion (s3k / 总监
                :mod (s3t / 专栏 :mod (时尚))
                :ARG3-of (s3ho / have-org-role-91
                    :ARG2 (s3mag / magazine
                        :name (s3mn / name :op1 "美丽" :op2 "佳人" :op3 "杂志")))))
        :aspect performance)
    :op3 (s3ca / 取代-01
        :ARG0 (s3dz / 设计师)
        :ARG1 (s3mk / individual-person
            :name (s3mkn / name :op1 "迈可·寇斯"))
        :ARG2 (s3w / 位置 :topic s3r)
        :temporal (s3f / 起 :op1 s3s)
        :aspect performance)
    :op4 (s3ga / identity-91
        :ARG1 (s3tg / individual-person
            :name (s3tgn / name :op1 "提姆·冈恩"))
        :ARG2 (s3gw / 顾问
            :ARG0-of (s3zd / 指导-01
                :ARG1 (s3dz2 / 设计师)
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4c / 争取-01
    :ARG0 (s4d / 设计师 :quant 16 :unit 位)
    :ARG2 (s4t / 头衔 :mod (s4ch / 冠军))
    :temporal (s4s / 季 :mod (s4b / 本))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5g / 得到-01
        :ARG0 (s5w / 设计师 :mod (s5cw / 冠军))
        :ARG1 (s5k / and
            :op1 (s5zj / 专访-01
                :ARG0 (s5mg / magazine
                    :name (s5mn / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))
                :ARG1 s5w
                :mod (s5ne / 内页)
                :mod (s5tb / 特别)
                :aspect performance)
            :op2 (s5car / vehicle
                :quant 1
                :unit 辆
                :mod (s5yy / 2013年)
                :name (s5vn / name :op1 "Lexus" :op2 "GS" :op3 "汽车"))
            :op3 (s5hp / 提供-01
                :ARG0 (s5hpc / company
                    :name (s5hpn / name :op1 "惠普公司"))
                :ARG1 (s5kt / and
                    :op1 (s5ke / 科技)
                    :op2 (s5sb / 设备)
                    :ARG1-of (s5v / 价值-01
                        :ARG1 (s5m / monetary-quantity :quant 50000 :unit 美元)
                        :aspect state))
                :aspect performance)
            :op4 (s5ol / 提供-01
                :ARG0 (s5oc / company
                    :name (s5ocn / name :op1 "欧莱雅"))
                :ARG1 (s5cj / 创业金 :quant 100000 :unit 美元)
                :aspect performance))
        :aspect performance)
    :op2 (s5hd / 获得-01
        :ARG0 s5w
        :ARG1 (s5jh / 机会
            :ARG1-of (s5id / identity-91
                :ARG2 (s5xs / 销售-01
                    :ARG0 (s5rt / company
                        :name (s5rtn / name :op1 "罗德与泰勒"))
                    :ARG1 (s5cy2 / 成衣
                        :ARG1-of (s5sj / 设计-01 :ARG0 s5w :aspect performance))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6g / 得到-01
        :ARG0 (s6m / 模特儿
            :ARG0-of (s6w / 胜出-01
                :companion (s6dc / 设计师 :mod (s6cw / 冠军))
                :aspect performance))
        :ARG1 (s6ch / 机会
            :ARG1-of (s6id / identity-91
                :ARG2 (s6kb / 刊登-01
                    :ARG0 (s6mg / magazine
                        :name (s6mn / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))
                    :ARG2 s6m
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op2 (s6pv / 提供-01
        :ARG0 (s6oc / company
            :name (s6ocn / name :op1 "欧莱雅"))
        :ARG1 (s6mq / monetary-quantity :quant 25000 :unit 美元)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 来到-01
        :ARG0 (s7d / 设计师 :quant 16 :unit 位)
        :ARG1 (s7c / city :name (s7cn / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG1 (s7i / identity-91
            :ARG1 (s7s / 季 :mod (s7b / 本))
            :ARG2 (s7t / 赛季 :mod (s7u / 团体))
            :aspect state)
        :ARG2 s7d
        :aspect performance)
    :op3 (s7f / 分-01
        :ARG0 (s7jm / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队 :quant 2)
        :temporal (s7e / 事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8s / 须-01
        :ARG0 (s8d / 设计师 :mod (s8m / 每位))
        :ARG1 (s8w / 设计-01
            :ARG1 (s8dr / 时装 :quant 1 :unit 款
                :ARG1-of (s8c / 能够-00
                    :ARG0 (s8r / 代表-01
                        :ARG1 (s8sf / 风格 :poss s8d :mod (s8z / 设计))
                        :aspect state)))
            :ARG2 (s8ny / 纽约)
            :aspect performance)
        :aspect state)
    :op2 (s8ch / 挑战 :mod (s8bc / 本次))
    :op3 (s8ins / 以 灵感 :mod 纽约))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / 有-00
        :ARG0 (s9d / 设计师 :part (s9q / 每队))
        :ARG1 (s9b / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit 美元)))
        :aspect state)
    :op2 (s9c / 完成-01
        :ARG0 s9d
        :ARG1 (s9w / 作品)
        :temporal (s9t / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天)))
        :aspect performance)
    :op3 (s9g / 获得-01
        :ARG0 (s9y / 优胜者)
        :ARG1 (s9x / 豁免权 :mod (s9p / 淘汰) :topic (s9z / 挑战 :mod (s9n / 下一场)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 须-01
        :ARG0 (s10d / 设计师 :part (s10q / 每队))
        :ARG1 (s10e / 设计-01
            :ARG1 (s10f / 制服 :quant 5 :unit 款 :mod (s10g / 工作))
            :ARG2 (s10h / 为 :op1 (s10i / 社交 :mod (s10j / 俱乐部 :mod 乒乓)))
            :aspect performance)
        :aspect state)
    :op2 (s10k / 包含-01
        :ARG0 (s10l / 制服 :mod (s10m / 工作) :quant 5 :unit 款)
        :ARG1 (s10n / and
            :op1 (s10o / 服 :mod (s10p / 侍应) :mod (s10r / 男))
            :op2 (s10s / 服 :mod (s10t / 侍应) :mod (s10u / 女))
            :op3 (s10v / 服 :mod (s10w / 球童)))
        :aspect state)
    :op3 (s10x / 采用-01
        :ARG0 (s10y / 挑战 :mod (s10z / 本次))
        :ARG1 (s10aa / and
            :op1 (s10ab / 模特儿 :quant 3 :unit 名 :mod 女)
            :op2 (s10ac / 模特儿 :quant 2 :unit 名 :mod 男))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 有-00
        :ARG0 (s11c / 设计师 :part (s11d / 每队))
        :ARG1 (s11e / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 500 :unit 美元)))
        :aspect state)
    :op2 (s11f / 完成-01
        :ARG0 s11c
        :ARG1 (s11g / 作品)
        :temporal (s11h / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天)))
        :aspect performance)
    :op3 (s11i / 获得-01
        :ARG0 (s11j / 优胜者)
        :ARG1 (s11k / 豁免权 :mod (s11l / 淘汰) :topic (s11m / 挑战 :mod (s11n / 下一场)))
        :mod (s11o / 不仅)
        :aspect performance)
    :op4 (s11p / 作为-01
        :ARG1 (s11q / 设计 :poss (s11r / 优胜))
        :ARG2 (s11s / 制服 :mod (s11t / 工作) :topic (s11u / SPiN))
        :mod (s11v / 并)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 须-01
        :ARG0 (s12c / 设计师 :part (s12d / 两队))
        :ARG1 (s12e / 设计-01
            :ARG1 (s12f / 礼服 :quant 2 :unit 款
                :ARG1-of (s12g / 用作-01
                    :ARG1 s12f
                    :ARG2 (s12h / 宣传-01
                        :ARG0 s12f
                        :ARG1 (s12i / 香水品牌 :poss (s12j / 人 :name-of-placeholder-none)))
                    :aspect state)))
            :ARG2 (s12k / 人 :name (s12kn / name :op1 "海蒂·克隆"))
            :aspect performance)
        :aspect state)
    :op2 (s12l / 须-01
        :ARG0 s12c
        :ARG1 (s12m / 设计-01
            :ARG1 (s12n / 礼服 :quant 4 :unit 款
                :ARG1-of (s12o / 用作-01 :ARG2 (s12p / 拍摄-01 :ARG1 (s12q / 电视广告)) :aspect state))
            :ARG1 (s12r / 礼服 :quant 2 :unit 款
                :ARG1-of (s12s / 用作-01 :ARG2 (s12t / 出席-01 :ARG1 (s12u / 发布会 :mod 香水)) :aspect state))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 有-00
        :ARG0 (s13c / 设计师 :part (s13d / 每队))
        :ARG1 (s13e / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1200 :unit 美元)))
        :aspect state)
    :op2 (s13f / 完成-01
        :ARG0 s13c
        :ARG1 (s13g / 作品)
        :temporal (s13h / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天)))
        :aspect performance)
    :op3 (s13i / 获得-01
        :ARG0 (s13j / 设计师 :quant 2 :unit 位 :ARG1-of (s13k / 优胜))
        :ARG1 (s13l / 豁免权 :mod (s13m / 淘汰) :topic (s13n / 挑战 :mod (s13o / 下一场)))
        :mod (s13p / 不仅)
        :aspect performance)
    :op4 (s13q / 穿着-01
        :ARG0 (s13r / 海迪 :ARG0-of? )
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 须-01
        :ARG0 (s14c / 设计师 :part (s14d / 每队))
        :ARG1 (s14e / 作为-01
            :ARG1 (s14f / 花 :op? )
            :ARG2 (s14g / 材料 :topic (s14h / 挑战 :mod (s14i / 本次)))
            :aspect state)
        :aspect state)
    :op2 (s14j / 设计-01
        :ARG0 s14c
        :ARG1 (s14k / 系列 :quant 1 :unit 个
            :ARG1-of (s14l / 包含-01 :ARG0 s14k :ARG1 (s14m / 设计 :quant 6 :unit 款)))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 有-00
        :ARG0 (s15c / 设计师 :part (s15d / 每队))
        :ARG1 (s15e / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 2500 :unit 美元)))
        :aspect state)
    :op2 (s15f / 完成-01
        :ARG0 s15c
        :ARG1 (s15g / 作品)
        :temporal (s15h / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天)))
        :aspect performance)
    :op3 (s15i / 获得-01
        :ARG0 (s15j / 优胜者)
        :ARG1 (s15k / 豁免权 :mod (s15l / 淘汰) :topic (s15m / 挑战 :mod (s15n / 下一场)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / 鉴于-00
    :ARG1 (s16b / 关系
        :topic (s16c / 人数 :ARG1-of (s16d / have-mod-91 :ARG2 (s16e / 不均) :ARG1 (s16f / 两队))))
    :ARG2 (s16g / 结果-01
        :ARG1 (s16h / 选择-01
            :ARG0 (s16i / 设计师 :mod (s16j / 梦之队))
            :ARG1 (s16k / 队员 :quant 2 :unit 名 :ARG1-of (s16l / 保持真我队-role))
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 选择-01
        :ARG0 (s17c / 保持真我队)
        :ARG1 (s17d / 队员 :quant 1 :unit 名 :ARG1-of (s17e / 梦之队-role))
        :mod (s17f / 同样)
        :aspect performance)
    :op2 (s17g / 选择-01
        :ARG0 (s17h / 他们)
        :ARG1 (s17i / individual-person :name (s17in / name :op1 "Michelle"))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 选择-01
        :ARG0 (s18c / 设计师 :mod (s18d / 十强) :mod (s18e / 剩下))
        :ARG1 (s18f / 拍档 :poss s18c)
        :temporal (s18g / 后 :op1 (s18h / 重新-00 :ARG1 s18f))
        :aspect performance)
    :op2 (s18i / 须-01
        :ARG0 (s18j / 设计师 :part (s18k / 每队))
        :ARG1 (s18l / 设计-01
            :ARG1 (s18m / 礼裙 :quant 1 :unit 款 :mod (s18n / 毕业 :mod? (s18o / 晚会)))
            :ARG2 (s18p / 作为-01 :ARG1 (s18q / 胶带) :ARG2 (s18r / 材料 :topic (s18s / 挑战 :mod (s18t / 本次))))
            :aspect performance)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 有-00
        :ARG0 (s19c / 设计师 :topic (s19d / 挑战 :mod (s19e / 本次)))
        :ARG1 (s19f / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天 :mod (s19g / 不足))))
        :aspect state)
    :op2 (s19h / 完成-01
        :ARG0 s19c
        :ARG1 (s19i / 作品)
        :aspect performance)
    :op3 (s19j / 前往-01
        :ARG0 s19c
        :ARG1 (s19k / 毕业 :mod? (s19l / 晚会 :place (s19m / 学校 :mod (s19n / 某))))
        :temporal (s19o / 晚上)
        :mod (s19p / 更)
        :purpose (s19q / 展示-01
            :ARG0 s19c
            :ARG1 (s19r / 设计 :poss s19c)
            :ARG2 (s19s / 高中生))
        :aspect performance)
    :op4 (s19t / 投选-00
        :ARG0 (s19u / 高中生)
        :manner (s19v / 投票 :mod? (s19w / 方式))
        :ARG1 (s19x / 设计 :poss s19c :mod (s19y / 心爱))
        :mod (s19z / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20b / 优胜者 :topic (s20c / 挑战 :mod (s20d / 本次)))
    :ARG1 (s20e / 豁免权 :mod (s20f / 淘汰)
        :topic (s20g / 挑战 :mod (s20h / 下一场) :mod (s20i / 最后) :quant 1 :unit 个
            :mod (s20j / 本季)))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 须-01
        :ARG0 (s21c / 设计师)
        :ARG1 (s21d / 队 :quant 2 :unit 名 :mod (s21e / 两人))
        :aspect state)
    :op2 (s21f / 须-01
        :ARG0 (s21g / 设计师 :part (s21h / 每队))
        :ARG1 (s21i / 灵感 :ARG1-of (s21j / 以-00 :ARG2 (s21k / 美术馆 :name (s21kn / name :op1 "所罗门·R·古根汉")))))
        :aspect state)
    :op3 (s21l / 运用-01
        :ARG0 s21g
        :ARG1 (s21m / 软件 :ARG1-of (s21n / 提供-01 :ARG0 (s21o / company :name (s21on / name :op1 "惠普公司"))) :mod (s21p / 布料 :ARG1-of (s21q / 设计-01 :ARG0 s21g)))
        :ARG2 (s21r / 设计-01 :ARG1 (s21s / 花纹 布料) :aspect performance)
        :aspect performance)
    :op4 (s21t / 运用-01
        :ARG0 s21g
        :ARG1 (s21u / 布料 :poss s21g)
        :ARG2 (s21v / 设计-01
            :ARG1 (s21w / 时装 :mod (s21x / 前卫派) :quant 1 :unit 款)
            :ARG1 (s21y / 成衣 :quant 1 :unit 款)
            :aspect performance)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 有-00
        :ARG0 (s22c / 设计师 :part (s22d / 每队))
        :ARG1 (s22e / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 200 :unit 美元)))
        :purpose (s22f / 购买-01 :ARG0 s22c :ARG1 (s22g / 布料 :mod (s22h / 其他)))
        :mod (s22i / 并)
        :aspect state)
    :op2 (s22j / 完成-01
        :ARG0 s22c
        :ARG1 (s22k / 作品)
        :temporal (s22l / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天)))
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 获得-01
        :ARG0 (s23c / 优胜者)
        :ARG1 (s23d / 笔记本计算机 :quant 1 :unit 部)
        :aspect performance)
    :op2 (s23e / 提供-01
        :ARG0 (s23f / company :name (s23fn / name :op1 "惠普公司"))
        :ARG1 (s23g / monetary-quantity :quant 10000 :unit 美元)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 告知-01
        :ARG1 (s24c / 进行-04
            :ARG0 (s24d / 挑战 :mod (s24e / 所有)) :mod (s24f / 不会)
            :manner (s24g / 形式 :mod (s24h / 队制))
            :aspect performance)
        :ARG2 (s24i / 设计师 :quant 5 :unit 位 :mod (s24j / 剩下))
        :aspect performance)
    :op2 (s24k / 协助-02
        :ARG0 (s24l / 助手 :mod (s24m / 缝纫))
        :ARG1 (s24n / 设计师 :topic (s24o / 挑战 :mod (s24p / 其后)))
        :ARG2 (s24q / 完成-01 :ARG1 (s24r / 作品) :aspect performance)
        :temporal (s24s / 后 :op1 (s24t / 设计师 :ARG0-of ...))
        :aspect performance)
    :op3 (s24u / 淘汰-01
        :ARG1 (s24v / 设计师 :mod (s24w / 早前))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 设计-01
        :ARG0 (s25c / 设计师 :mod (s25d / 本次 挑战))
        :ARG1 (s25e / 时装 :mod (s25f / 封面) :quant 1 :unit 套 :mod (s25g / 杂志))
        :ARG2 (s25h / 美丽佳人 :mod (s25i / 杂志))
        :aspect performance)
    :op2 (s25j / 有-00
        :ARG0 (s25k / 设计师 :quant 1 :unit 位 :mod (s25l / 每位))
        :ARG1 (s25m / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 250 :unit 美元)))
        :aspect state)
    :op3 (s25n / 完成-01
        :ARG0 s25k
        :ARG1 (s25o / 作品)
        :temporal (s25p / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天)))
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿-01
        :ARG0 (s26c / individual-person :name (s26cn / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 s26d
        :aspect performance)
    :op2 (s26e / 刊载-01
        :ARG0 (s26f / magazine :name (s26fn / name :op1 "美丽佳人" :op2 "美国版"))
        :ARG1 s26d
        :location (s26g / 封面 :mod (s26h / 期 :temporal (s26i / date-entity :year 2013 :month 5)))
        :aspect performance)
    :op3 (s26j / identity-91 :ARG1 s26d :ARG2 (s26k / 优胜 设计) :aspect state))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / 前往-01
        :ARG0 (s27c / 设计师 :part (s27d / 本次))
        :ARG1 (s27e / 时尚之都 :place (s27f / continent :name (s27fn / name :op1 "欧洲")))
        :ARG1-of (s27g / include-91
            :ARG2 (s27h / and :op1 (s27i / city :name (s27in / name :op1 "伦敦"))
                :op2 (s27j / city :name (s27jn / name :op1 "巴黎"))
                :op3 (s27k / city :name (s27kn / name :op1 "柏林"))
                :op4 (s27l / city :name (s27ln / name :op1 "巴塞罗那"))))
        :mod (s27m / 分别)
        :aspect performance)
    :op2 (s27n / 汲取-01
        :ARG0 s27c
        :ARG1 (s27o / 灵感)
        :aspect performance)
    :op3 (s27p / 设计-01
        :ARG0 s27c
        :ARG1 (s27q / 时装 :quant 1 :unit 款 :mod (s27r / 高级) :mod (s27s / 定制))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 运用-01
        :ARG0 (s28c / individual-person :name (s28cn / name :op1 "Michelle"))
        :ARG1 (s28d / 机会 :quant 2 :unit 次
            :ARG1-of (s28e / 给予-01 :ARG0 (s28f / 评审) :ARG2 s28c))
        :ARG2 (s28g / 生死战 :mod (s28h / 挑战 :mod (s28i / 本次)))
        :mod (s28j / 同样)
        :aspect performance)
    :op2 (s28k / 留-01
        :ARG0 s28c
        :ARG1 (s28l / 纽约市)
        :mod (s28m / 却)
        :aspect performance)
    :op3 (s28n / 找寻-01
        :ARG0 s28c
        :ARG1 (s28o / 灵感)
        :aspect performance)
    :op4 (s28p / 淘汰-01
        :ARG1 s28c
        :mod (s28q / 险)
        :temporal (s28r / 上场 :mod (s28s / 挑战中 ))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 有-00
        :ARG0 (s29c / 设计师 :mod (s29d / 每位))
        :ARG1 (s29e / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit 美元)))
        :aspect state)
    :op2 (s29f / 完成-01
        :ARG0 s29c
        :ARG1 (s29g / 作品)
        :temporal (s29h / 时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天)))
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / identity-91
        :ARG1 (s30c / 挑战 :mod (s30d / 本次))
        :ARG2 (s30e / 最后 :mod (s30f / 场 :quant 1 :mod (s30g / 季)))
        :mod (s30h / 同样)
        :aspect state)
    :op2 (s30i / 选出-01
        :ARG0 (s30j / 评审)
        :ARG1 (s30k / 设计师 :ARG1-of (s30l / 晋身-00 :ARG1 (s30m / 时装周)))
        :temporal (s30n / 挑战 :mod (s30o / 本次))
        :mod (s30p / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 须-01
        :ARG0 (s31c / 设计师 :mod (s31d / 剩下) :mod (s31e / 四强))
        :ARG1 (s31f / 设计-01
            :ARG1 (s31g / 系列 :mod (s31h / 秋装) :quant 1 :unit 个
                :ARG1-of (s31i / 包含-01 :ARG0 s31g :ARG1 (s31j / 设计 :quant 12 :unit 款)))
            :ARG2 (s31k / 预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 10000 :unit 美元)))
            :temporal (s31l / 内 :op1 (s31m / temporal-quantity :quant 4 :unit 个月))
            :aspect performance)
        :aspect state)
    :op2 (s31n / 拜访-01
        :ARG0 (s31o / individual-person :name (s31on / name :op1 "提姆" :op2 "冈恩"))
        :ARG1 s31c
        :mod (s31p / 亲自)
        :temporal (s31q / 工作 :mod (s31r / 期间))
        :aspect performance)
    :op3 (s31s / 指导-01
        :ARG0 s31o
        :ARG1 s31c
        :aspect performance)
    :op4 (s31t / 回到-01
        :ARG0 s31c
        :ARG1 (s31u / city :name (s31un / name :op1 "纽约"))
        :temporal (s31v / 后 :op1 s31t)
        :mod (s31w / 并)
        :aspect performance)
    :op5 (s31x / 协助-02
        :ARG0 (s31y / 助手 :mod (s31z / 缝纫))
        :ARG1 s31c
        :ARG2 (s31aa / 完成-01 :ARG1 (s31ab / 设计) :aspect performance)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / 但-01
    :ARG1 (s32b / 鉴于-00
        :ARG1 (s32c / 晋身-00 :ARG1 (s32d / 时装周) :ARG0 (s32e / 人 :quant 3 :unit 位)))
    :ARG2 (s32f / and
        :op1 (s32g / 展示-01
            :ARG0 (s32h / 设计师 :quant 4 :unit 位 :mod (s32i / 四强))
            :ARG1 (s32j / 款 :quant 3 :unit 款 :part-of (s32k / 系列))
            :temporal (s32l / 后 :op1 (s32m / 回到-01 :ARG0 s32h :ARG1 (s32n / city :name (s32nn / name :op1 "纽约"))))
            :ARG2 (s32o / 评审)
            :aspect performance)
        :op2 (s32p / 选出-01
            :ARG0 s32o
            :ARG1 (s32q / 设计师 :ARG1-of (s32r / 晋身-00 :ARG1 (s32s / 时装周)))
            :aspect performance)
        :mod (s32t / 并)))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33b / 完成-01
        :ARG0 (s33c / 设计师 :quant 3 :unit 位 :mod (s33d / 三强))
        :ARG1 (s33e / 系列 :mod (s33f / 时装周) :mod (s33g / 最后) :topic (s33h / 准备-01 :ARG1 (s33i / 工作)))
        :temporal (s33j / 剩下 :mod? (s33k / 时间))
        :aspect performance)
    :op2 (s33l / 试衣-00
        :ARG0 (s33m / 设计师 :quant 3 :unit 位 :mod (s33n / 三强))
        :ARG1 (s33o / 模特儿)
        :aspect performance)
    :op3 (s33p / 讨论-01
        :ARG0 (s33q / 设计师 :quant 3 :unit 位 :mod (s33r / 三强))
        :ARG1 (s33s / 设计 :topic (s33t / 发型) :topic (s33u / 化妆))
        :companion (s33v / 造型师)
        :aspect performance)
    :op4 (s33w / 展示-01
        :ARG0 s33q
        :ARG1 (s33x / 系列 :mod (s33y / 时装))
        :location (s33z / 时装周)
        :aspect performance))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 点出-01
        :ARG0 (s34c / 评审)
        :ARG1 (s34d / 优缺点 :poss (s34e / 系列))
        :manner (s34f / 透过-00)
        :aspect performance)
    :op2 (s34g / 选出-01
        :ARG0 s34c
        :ARG1 (s34h / 冠军 :poss (s34i / 季 :mod (s34j / 本)))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 回顾-01
    :ARG0 (s35b / 设计师 :mod (s35c / 所有) :ARG1-of (s35d / 第十一季-role))
    :ARG1 (s35e / 往事 :mod (s35f / 本季))
    :accompanist (s35g / 编辑 :mod (s35h / 高级 :mod 时尚) :ARG3-of (s35i / have-org-role-91 :ARG2 (s35j / magazine :name (s35k / name :op1 "美丽" :op2 "佳人"))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1h)
               (s1h :overlap s2y)
               (s1d :overlap s1h)
               (s1h :overlap s1s)
               (s2a :overlap s2s)
               (s3a :overlap s3s)
               (s4c :overlap s4s)
               (s4c :overlap s4d)
               (s5g :after s5w)
               (s7l :before s7d)
               (s8s :after s8w)
               (s9c :after s9d)
               (s11f :after s11c)
               (s13f :after s13c)
               (s15f :after s15c)
               (s19h :after s19c)
               (s24b :after s24c)
               (s25b :after s25k)
               (s26a :overlap s26d)
               (s27b :after s27c)
               (s28b :after s28c)
               (s29f :after s29c)
               (s30i :overlap s30n)
               (s31t :after s31c)
               (s32g :after s32o)
               (s33a :after s33c)
               (s34b :overlap s34c)
               (s35a :after s35b))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s1k)
            (author :full-affirmative s1i)
            (author :full-affirmative s2y)
            (author :full-affirmative s2c)
            (author :full-affirmative s3ca)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s3i)
            (author :full-affirmative s4c)
            (author :full-affirmative s5g)
            (author :full-affirmative s5hp)
            (author :full-affirmative s5hd)
            (author :full-affirmative s6g)
            (author :full-affirmative s7l)
            (author :full-affirmative s7g)
            (author :full-affirmative s7f)
            (author :full-affirmative s8s)
            (author :full-affirmative s9c)
            (author :full-affirmative s9g)
            (author :full-affirmative s10b)
            (author :full-affirmative s11f)
            (author :full-affirmative s12b)
            (author :full-affirmative s13f)
            (author :full-affirmative s14b)
            (author :full-affirmative s15f)
            (author :full-affirmative s16h)
            (author :full-affirmative s17a)
            (author :full-affirmative s18b)
            (author :full-affirmative s19h)
            (author :full-affirmative s20a)
            (author :full-affirmative s21l)
            (author :full-affirmative s22j)
            (author :full-affirmative s23a)
            (author :full-affirmative s24k)
            (author :full-affirmative s25n)
            (author :full-affirmative s26a)
            (author :full-affirmative s27b)
            (author :full-affirmative s28b)
            (author :full-affirmative s29f)
            (author :full-affirmative s30i)
            (author :full-affirmative s31n)
            (author :full-affirmative s32g)
            (author :full-affirmative s33b)
            (author :full-affirmative s34g)
            (author :full-affirmative s35a))
    :coref ((s1s :same-entity s2s)
            (s2s :same-entity s3s)
            (s3s :same-entity s4s)
            (s3h :same-entity s12k)
            (s3mag :same-entity s5mg)
            (s5mg :same-entity s6mg)
            (s6mg :same-entity s26f)
            (s5w :same-entity s6m)
            (s3r :same-entity s28f)
            (s5oc :same-entity s6oc)
            (s6oc :same-entity s26h)
            (s28c :same-entity s26c)
            (s3dz :same-entity s7d)
            (s7d :same-entity s8d)
            (s8d :same-entity s12c)
            (s12c :same-entity s14c)
            (s14c :same-entity s18j)
            (s18j :same-entity s21c)
            (s21c :same-entity s24i)
            (s24i :same-entity s25k)
            (s25k :same-entity s27c)
            (s27c :same-entity s31c)
            (s31c :same-entity s32h)
            (s30j :same-entity s32o)
            (s32o :same-entity s34c)
            (s26d :same-event s26a)
            (s3ca :same-event s3ca)
            (s7l :same-event s16h)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1s / show
        :name (s1n / name
            :op1 "天桥"
            :op2 "骄子")
        :ARG0-of (s1x / 首播-01
            :place (s1c / country
                :name (s1n2 / name
                    :op1 "美国"))
            :temporal (s1d / date-entity
                :year 2013
                :month 1
                :day 24)
            :aspect performance)
        :ord (s1o / ordinal-entity
            :value 11
            :unit (s1x9 / 季)))
    :ARG2 (s1x2 / 节目
        :mod (s1x3 / 竞赛-01
            :aspect performance)
        :mod (s1x4 / 实境)
        :quant 1
        :unit (s1x5 / 个)
        :ARG0-of (s1x6 / 有关-01
            :ARG2 (s1x7 / 设计-01
                :ARG1 (s1x8 / 时装)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 有别-01
        :ARG0 (s2x2 / 本季)
        :ARG1 (s2x3 / 各季
            :temporal (s2x4 / 以往))
        :aspect state)
    :op2 (s2i2 / identity-91
        :ARG1 s2x2
        :ARG2 (s2x5 / 赛季
            :mod (s2x7 / 团体)))
    :op3 (s2x6 / 进行-04
        :ARG0 (s2x17 / 挑战赛
            :quant (s2x9 / 所有))
        :manner (s2x19 / 形式
            :mod (s2x20 / 队制))
        :mod (s2x8 / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3x / 主持人
            :mod (s3x2 / 本季))
        :ARG2 (s3i4 / individual-person
            :name (s3n2 / name
                :op1 "海蒂·克隆")
            :ARG1-of (s3i3 / identity-91
                :ARG2 (s3x4 / 名模
                    :mod (s3x5 / 超级))))
        :mod (s3x3 / 同样)
        :aspect state)
    :op2 (s3x23 / 担任-01
        :ARG0 s3i4
        :ARG1 (s3x6 / 评审
            :mod (s3x25 / 常座))
        :companion (s3x8 / 总监
            :mod (s3x10 / 专栏
                :mod (s3x11 / 时尚))
            :ARG3-of (s3h / have-org-role-91
                :ARG2 (s3m / magazine
                    :name (s3n / name
                        :op1 "美丽"
                        :op2 "佳人"
                        :op3 "杂志"))))
        :aspect performance)
    :op3 (s3x15 / 取代-01
        :ARG0 (s3x16 / 设计师)
        :ARG1 (s3p4 / person
            :name (s3n3 / name
                :op1 "迈可·寇斯"))
        :ARG2 (s3x17 / 位置
            :ARG1-of (s3i6 / identity-91
                :ARG2 (s3x12 / 评审
                    :mod (s3x13 / 常座))
                :aspect state))
        :aspect performance)
    :op4 (s3i7 / identity-91
        :ARG1 (s3i8 / individual-person
            :name (s3n4 / name
                :op1 "提姆·冈恩"))
        :ARG2 (s3x9 / 顾问
            :ARG0-of (s3x14 / 指导-02
                :ARG1 (s3x18 / 设计师)
                :aspect performance))
        :aspect state
        :mod (s3x7 / 却)))

# ::snt 4
# sentence level graph:
(s4x / 争取-01
    :ARG0 (s4x2 / 设计师
        :quant 16
        :unit (s4x6 / 位))
    :ARG2 (s4x4 / 头衔
        :mod (s4x5 / 冠军))
    :aspect performance
    :temporal (s4x3 / 本季))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 得到-01
        :ARG0 (s5x2 / 设计师
            :mod (s5x3 / 冠军))
        :ARG1 (s5a2 / and
            :op1 (s5x4 / 专访-01
                :ARG0 (s5m3 / magazine
                    :name (s5n / name
                        :op1 "美丽佳人"))
                :ARG1 s5x2
                :mod (s5x5 / 内页
                    :part (s5x6 / 杂志))
                :mod (s5x8 / 特别)
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name
                    :op1 "Lexus"
                    :op2 "GS"
                    :op3 "汽车")
                :mod (s5x9 / 型
                    :temporal (s5d / date-entity
                        :year 2013))
                :quant 1
                :unit (s5x10 / 辆))
            :op3 (s5a3 / and
                :op1 (s5x11 / 科技)
                :op2 (s5x12 / 设备)
                :ARG1-of (s5x13 / 提供-01
                    :ARG0 (s5c / company
                        :name (s5n3 / name
                            :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5x14 / 价值-01
                    :ARG1 (s5m / monetary-quantity
                        :unit (s5x15 / 美元)
                        :quant (s5x7 / 50000))
                    :aspect state))
            :op4 (s5x17 / 创业金
                :ARG1-of (s5x20 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5n4 / name
                            :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i2 / identity-91
                    :ARG2 (s5m2 / monetary-quantity
                        :unit (s5x16 / 美元)
                        :quant (s5x18 / 100000))
                    :aspect state)))
        :aspect performance)
    :op2 (s5x27 / 获得-01
        :ARG0 s5x2
        :ARG1 (s5x21 / 机会
            :ARG1-of (s5i3 / identity-91
                :ARG1 (s5x22 / 销售-01
                    :ARG1 (s5x23 / 成衣
                        :ARG1-of (s5x24 / 设计-01
                            :ARG0 s5x2
                            :aspect performance))
                    :place (s5c3 / company
                        :name (s5n5 / name
                            :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 得到-01
    :ARG0 (s6x9 / 模特儿
        :ARG0-of (s6x10 / 胜出-01
            :companion (s6x11 / 设计师
                :mod (s6x12 / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6x4 / 机会
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x2 / 刊登-01
                    :ARG0 (s6m2 / magazine
                        :name (s6n / name
                            :op1 "美丽佳人"))
                    :aspect performance)))
        :op2 (s6m / monetary-quantity
            :quant (s6x3 / 25000)
            :unit (s6x7 / 美元)
            :ARG1-of (s6x8 / 提供-01
                :ARG0 (s6c / company
                    :name (s6n2 / name
                        :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 来到-01
        :ARG0 (s7x13 / 设计师
            :quant 16
            :unit (s7x14 / 位))
        :ARG1 (s7c / city
            :name (s7n / name
                :op1 "纽约"))
        :aspect performance)
    :op2 (s7x2 / 告知-01
        :ARG1 s7x13
        :ARG2 (s7i2 / identity-91
            :ARG1 (s7x6 / 本季)
            :ARG2 (s7x15 / 赛季
                :manner (s7x16 / 团体)))
        :aspect performance)
    :op3 (s7x3 / 分-01
        :ARG0 (s7x4 / 节目组)
        :ARG1 s7x13
        :ARG2 (s7x5 / 队
            :quant 2)
        :temporal (s7x8 / 事先)
        :mod (s7x10 / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8x15 / 设计师
        :mod (s8x16 / 每位))
    :ARG1 (s8x8 / 为-02
        :ARG0 (s8c / city
            :name (s8n / name
                :op1 "纽约"))
        :ARG1 (s8x7 / 灵感)
        :aspect state
        :purpose (s8x2 / 设计-01
            :ARG0 s8x15
            :ARG1 (s8x5 / 时装
                :ARG0-of (s8x6 / 代表-01
                    :ARG1 (s8x9 / 风格
                        :manner-of (s8x10 / 设计-01
                            :ARG0 s8x15
                            :aspect performance))
                    :aspect state)
                :unit (s8x3 / 款)
                :quant 1)
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9x14 / 设计师
            :part-of (s9x16 / 每队))
        :ARG1 (s9a2 / and
            :op1 (s9x8 / 预算
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9m / monetary-quantity
                        :unit (s9x9 / 美元)
                        :quant 1000)
                    :aspect state))
            :op2 (s9x6 / 时间
                :ARG1-of (s9i3 / identity-91
                    :ARG2 (s9t / temporal-quantity
                        :unit (s9x7 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s9x18 / 完成-01
            :ARG0 s9x14
            :ARG1 (s9x19 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s9x11 / 获得-01
        :ARG0 (s9x12 / 优胜者)
        :ARG1 (s9x13 / 权
            :mod (s9x4 / 豁免-01
                :ARG1 (s9x15 / 淘汰-01
                    :ARG1 s9x12
                    :aspect process
                    :place (s9x / 挑战
                        :mod (s9x2 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10x3 / 设计师
            :part (s10x31 / 队
                :mod (s10x32 / 每)))
        :ARG1 (s10x15 / 设计-01
            :ARG0 s10x3
            :ARG1 (s10x16 / 制服
                :ARG0-of (s10x19 / 包含-01
                    :ARG1 (s10a4 / and
                        :op1 (s10x17 / 侍应服
                            :mod (s10x21 / 男))
                        :op2 (s10x20 / 侍应服
                            :mod (s10x29 / 女))
                        :op3 (s10x18 / 球童服))
                    :aspect state)
                :unit (s10x23 / 款)
                :quant 5
                :mod (s10x24 / 工作))
            :affectee (s10x25 / 俱乐部
                :ARG1-of (s10x26 / 创办-01
                    :ARG0 (s10i2 / individual-person
                        :name (s10n / name
                            :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i3 / identity-91
                            :ARG2 (s10x22 / 演员
                                :mod (s10x30 / 知名))))
                    :aspect performance)
                :topic (s10x27 / 社交
                    :mod (s10x28 / 乒乓)))
            :aspect performance)
        :aspect state)
    :op2 (s10x2 / 采用-01
        :ARG0 (s10x12 / 挑战
            :mod (s10x13 / 本次))
        :ARG1 (s10a3 / and
            :op1 (s10x9 / 模特儿
                :mod (s10x10 / 女)
                :quant 3
                :unit (s10x11 / 名))
            :op2 (s10x6 / 模特儿
                :mod (s10x7 / 男)
                :quant 2
                :unit (s10x8 / 名)))
        :mod (s10x5 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11x31 / 设计师
            :part (s11x32 / 每队))
        :ARG1 (s11a5 / and
            :op1 (s11x33 / 预算
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11m2 / monetary-quantity
                        :unit (s11x34 / 美元)
                        :quant 500)
                    :aspect state))
            :op2 (s11x35 / 时间
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11t2 / temporal-quantity
                        :unit (s11x36 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s11x37 / 完成-01
            :ARG0 s11x31
            :ARG1 (s11x38 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s11x3 / 获得-01
        :ARG0 (s11x11 / 优胜者)
        :ARG1 (s11x4 / 权
            :mod (s11x6 / 豁免-01
                :ARG1 (s11x10 / 淘汰-01
                    :ARG0 s11x11
                    :aspect process
                    :place (s11x7 / 挑战
                        :mod (s11x8 / 下一场)))
                :aspect process))
        :aspect performance)
    :op3 (s11x5 / 作为-02
        :ARG0 (s11x / 设计-01
            :ARG0 s11x11
            :mod (s11x21 / 优胜)
            :aspect performance)
        :ARG1 (s11x2 / 制服
            :mod (s11x18 / 工作)
            :possessor (s11c / company
                :name (s11n / name
                    :op1 "SPiN")))
        :aspect state
        :mod (s11x9 / 并)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12x18 / 设计师
            :part (s12x19 / 队
                :quant 2))
        :ARG1 (s12x17 / 设计-01
            :ARG0 s12x18
            :ARG1 (s12x20 / 礼服
                :ARG1-of (s12x21 / 用作-01
                    :ARG2 (s12x22 / 宣传-01
                        :ARG1 (s12c2 / company
                            :name (s12n3 / name
                                :op1 "Surprise")
                            :ARG1-of (s12i3 / identity-91
                                :ARG2 (s12x23 / 品牌
                                    :name (s12n / name
                                        :op1 (s12s / surprise))
                                    :topic (s12x24 / 香水)
                                    :possessor s12i2)))
                        :aspect process)
                    :aspect state)
                :unit (s12x26 / 款)
                :quant 2)
            :affectee (s12i2 / individual-person
                :name (s12n2 / name
                    :op1 "海蒂"
                    :op2 "克隆"))
            :aspect performance))
    :op2 (s12x27 / 须-01
        :ARG0 (s12x15 / 设计师
            :mod (s12x16 / 每队))
        :ARG1 (s12x2 / 设计-01
            :ARG0 s12x15
            :ARG1 (s12a3 / and
                :op1 (s12x9 / 礼服
                    :ARG1-of (s12x10 / 用作-01
                        :ARG2 (s12x11 / 拍摄-01
                            :ARG1 (s12x12 / 广告
                                :mod (s12x13 / 电视))
                            :aspect process)
                        :aspect state)
                    :quant 4
                    :unit (s12x14 / 款))
                :op2 (s12x3 / 礼服
                    :unit (s12x4 / 款)
                    :quant 2
                    :ARG1-of (s12x5 / 用作-01
                        :ARG2 (s12x6 / 出席-01
                            :ARG1 (s12x7 / 发布会
                                :topic (s12x8 / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13x14 / 设计师
            :part (s13x15 / 每队))
        :ARG1 (s13a3 / and
            :op1 (s13x16 / 预算
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13m / monetary-quantity
                        :unit (s13x17 / 美元)
                        :quant 1200)
                    :aspect state))
            :op2 (s13x18 / 时间
                :ARG1-of (s13i3 / identity-91
                    :ARG2 (s13t / temporal-quantity
                        :unit (s13x19 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s13x20 / 完成-01
            :ARG0 s13x14
            :ARG1 (s13x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s13x7 / 获得-01
        :ARG0 (s13x8 / 优胜者
            :unit (s13x26 / 位)
            :quant 2)
        :ARG1 (s13x9 / 权
            :mod (s13x10 / 豁免-01
                :ARG1 (s13x11 / 淘汰-01
                    :aspect process
                    :place (s13x12 / 挑战
                        :mod (s13x13 / 下一场)))
                :aspect process))
        :aspect performance
        :mod (s13x49 / 不仅))
    :op3 (s13a2 / and
        :op1 (s13x / 穿-01
            :ARG0 (s13i4 / individual-person
                :name (s13n / name
                    :op1 "海迪"))
            :ARG1 (s13x4 / 设计-01
                :ARG0 s13x8
                :mod (s13x6 / 优胜)
                :aspect performance
                :unit (s13x27 / 款)
                :quant 2)
            :mod (s13x5 / 分别)
            :aspect performance)
        :op2 (s13x2 / 拍摄-00
            :ARG1 s13i4
            :ARG2 (s13x22 / 广告
                :mod (s13x23 / 电视))
            :aspect performance)
        :op3 (s13x3 / 出席-01
            :ARG0 s13i4
            :ARG1 (s13x24 / 发布会
                :topic (s13x25 / 香水))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14x15 / 设计师
        :part (s14x16 / 每队))
    :ARG1 (s14x8 / 作为-01
        :ARG1 (s14a2 / and
            :op1 (s14x11 / 花)
            :op2 (s14x12 / 素材
                :material (s14x13 / 五金)))
        :ARG2 (s14x14 / 材料
            :place (s14x17 / 挑战
                :mod (s14x18 / 本次)))
        :purpose (s14x2 / 设计-01
            :ARG0 s14x15
            :ARG1 (s14x3 / 系列
                :ARG0-of (s14x4 / 包含-01
                    :ARG1 (s14x5 / 设计
                        :quant 6
                        :unit (s14x6 / 款))
                    :aspect state)
                :quant 1
                :unit (s14x7 / 个))
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15x14 / 设计师
            :part (s15x15 / 每队))
        :ARG1 (s15a3 / and
            :op1 (s15x16 / 预算
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15m / monetary-quantity
                        :unit (s15x17 / 美元)
                        :quant 2500)
                    :aspect state))
            :op2 (s15x18 / 时间
                :ARG1-of (s15i3 / identity-91
                    :ARG2 (s15t / temporal-quantity
                        :unit (s15x19 / 天)
                        :quant 2)
                    :aspect state)))
        :purpose (s15x20 / 完成-01
            :ARG0 s15x14
            :ARG1 (s15x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15x7 / 获得-01
        :ARG0 (s15x8 / 优胜者)
        :ARG1 (s15x9 / 权
            :mod (s15x10 / 豁免-01
                :ARG1 (s15x11 / 淘汰-01
                    :ARG1 s15x8
                    :aspect process
                    :place (s15x12 / 挑战
                        :mod (s15x13 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 选择-01
        :ARG0 (s16x3 / 设计师
            :part (s16o2 / organization
                :name (s16n4 / name
                    :op1 "梦之队")))
        :ARG1 (s16x4 / 队员
            :quant 2
            :unit (s16x5 / 名)
            :part-of (s16o3 / organization
                :name (s16n5 / name
                    :op1 "保持真我队"))
            :ARG0-of (s16x6 / 加入-01
                :ARG1 s16o2
                :aspect performance))
        :place (s16x7 / 挑战
            :mod (s16x8 / 本次))
        :aspect performance
        :reason (s16h / have-mod-91
            :ARG0 (s16x10 / 人数
                :part (s16x11 / 队
                    :quant 2))
            :ARG2 (s16x12 / 不均)))
    :op2 (s16x / 选择-01
        :ARG0 s16o2
        :ARG1 (s16a / and
            :op1 (s16i2 / individual-person
                :name (s16n2 / name
                    :op1 "Layana"))
            :op2 (s16i3 / individual-person
                :name (s16n / name
                    :op1 "Stanley")))
        :aspect performance
        :mod (s16x9 / 结果)))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17x4 / 选择-01
        :ARG0 (s17o / organization
            :name (s17n2 / name
                :op1 "保持真我队"))
        :ARG1 (s17x5 / 队员
            :unit (s17x6 / 名)
            :quant 1
            :part (s17o2 / organization
                :name (s17n3 / name
                    :op1 "梦之队"))
            :ARG0-of (s17x3 / 加入-01
                :ARG1 s17o))
        :aspect performance
        :mod (s17x7 / 同样))
    :ARG2 (s17x / 选择-01
        :ARG0 s17o
        :ARG1 (s17i2 / individaul-person
            :name (s17n / name
                :op1 "Michelle"))
        :aspect performance
        :mod (s17x2 / 结果)))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18x8 / 设计师
        :part (s18x9 / 每队))
    :ARG1 (s18x7 / 作为-01
        :ARG1 (s18x10 / 胶带)
        :ARG2 (s18x11 / 材料
            :place (s18x12 / 挑战
                :mod (s18x13 / 本次)))
        :purpose (s18x2 / 设计-01
            :ARG0 s18x8
            :ARG1 (s18x3 / 礼裙
                :quant 1
                :unit (s18x4 / 款)
                :topic (s18x5 / 晚会
                    :mod (s18x6 / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18x21 / 后
        :op1 (s18x18 / 选择-01
            :ARG0 (s18x15 / 设计师
                :mod (s18x16 / 剩下)
                :mod (s18x17 / 十强))
            :ARG1 (s18x19 / 拍档
                :mod s18x15)
            :mod (s18x14 / 重新)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19x14 / 设计师)
        :ARG2 (s19x15 / 时间
            :ARG0-of (s19x16 / 不足-01
                :ARG2 (s19t / temporal-quantity
                    :unit (s19x17 / 天)
                    :quant 1)
                :aspect state))
        :purpose (s19x20 / 完成-01
            :ARG1 (s19x21 / 作品)
            :aspect performance)
        :aspect state
        :place (s19x18 / 挑战
            :mod (s19x19 / 本次)))
    :op2 (s19x / 前往-01
        :ARG0 s19x14
        :ARG1 (s19x7 / 晚会
            :topic (s19x8 / 毕业)
            :place (s19x9 / 学校
                :mod (s19x10 / 某)))
        :purpose (s19x3 / 展示-01
            :ARG1 (s19x2 / 设计-01
                :ARG0 s19x14)
            :ARG2 (s19x4 / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19x5 / 投选-00
        :ARG0 s19x4
        :ARG1 (s19x6 / 设计-01
            :ARG0 s19x14
            :ARG1-of (s19x11 / 心爱-01
                :ARG0 s19x4))
        :aspect performance
        :manner (s19x12 / 投票-01
            :ARG0 s19x4)))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 获得-01
        :ARG0 (s20x7 / 优胜者
            :place (s20x8 / 挑战
                :mod (s20x9 / 本次)))
        :ARG1 (s20x2 / 权
            :mod (s20x3 / 豁免-01
                :ARG1 (s20x6 / 淘汰-01
                    :aspect process)
                :ARG2 (s20x4 / 挑战
                    :mod (s20x5 / 下一场)
                    :ord (s20o / ordinal-entity
                        :quant 1
                        :unit (s20x10 / 个)
                        :range (s20x11 / 本季)
                        :mod (s20x12 / 最后)))
                :aspect process))
        :aspect state
        :modal-strength full-affirmative))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 须-01
        :ARG0 (s21x3 / 设计师)
        :ARG1 (s21i2 / implicit-predicate
            :ARG0 (s21x4 / 人
                :quant 2)
            :ARG2 (s21x5 / 队
                :quant 1)
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 须-01
        :ARG1 (s21a2 / and
            :op1 (s21x23 / 为-01
                :ARG0 (s21m / museum
                    :name (s21n2 / name
                        :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21x24 / 灵感)
                :aspect state)
            :op2 (s21x18 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x19 / 软件
                    :ARG1-of (s21x20 / 提供-01
                        :ARG0 (s21c / company
                            :name (s21n / name
                                :op1 "惠普公司"))
                        :aspect performance)
                    :topic (s21x21 / 设计-01
                        :ARG1 (s21x22 / 布料)
                        :aspect process))
                :purpose (s21x15 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21x28 / 布料
                        :mod (s21x29 / 花纹))
                    :aspect performance)
                :aspect performance)
            :op3 (s21x7 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x8 / 布料
                    :ARG1-of (s21i3 / implicit-predicate
                        :ARG0 s21x3
                        :aspect performance))
                :purpose (s21x6 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21a4 / and
                        :op1 (s21x10 / 时装
                            :mod (s21x11 / 前卫派)
                            :quant 1
                            :unit (s21x12 / 款))
                        :op2 (s21x13 / 成衣
                            :quant 1
                            :unit (s21x14 / 款)))
                    :aspect performance)
                :aspect performance))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22h / have-91
        :ARG1 (s22x27 / 设计师
            :part (s22x28 / 每队))
        :ARG2 (s22x8 / 预算
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22m / monetary-quantity
                    :quant 200
                    :unit (s22x9 / 美元))
                :aspect state))
        :aspect state
        :purpose (s22x4 / 购买-01
            :ARG0 s22x27
            :ARG1 (s22x6 / 布料
                :mod (s22x7 / 其他))
            :aspect performance))
    :op2 (s22h2 / have-91
        :ARG1 s22x27
        :ARG2 (s22x / 时间
            :ARG1-of (s22i3 / identity-91
                :ARG2 (s22t2 / temporal-quantity
                    :quant 2
                    :unit (s22x5 / 天))
                :aspect state))
        :purpose (s22x2 / 完成-01
            :ARG0 s22x27
            :ARG1 (s22x3 / 作品)
            :aspect performance)
        :aspect state))

# ::snt 23
# sentence level graph:
(s23x / 获得-01
    :ARG0 (s23x2 / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23x3 / 计算机
            :mod (s23x5 / 笔记本)
            :quant 1
            :unit (s23x6 / 部))
        :op2 (s23m / monetary-quantity
            :value 10000
            :unit (s23x4 / 美元)
            :ARG1-of (s23x7 / 提供-01
                :ARG0 (s23c / company
                    :name (s23n / name
                        :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 告知-01
    :ARG1 (s24a / and
        :op1 (s24x5 / 进行-04
            :ARG0 (s24x10 / 挑战
                :quant (s24x11 / 所有))
            :ARG1-of (s24h / have-manner-91
                :ARG2 (s24x12 / 队制)
                :polarity -
                :aspect state)
            :range (s24x7 / 起
                :op1 (s24x8 / 挑战
                    :mod (s24x9 / 本次)))
            :aspect performance)
        :op2 (s24x6 / 协助-02
            :ARG0 (s24x13 / 助手
                :topic (s24x14 / 缝纫))
            :ARG1 (s24x15 / 设计师)
            :ARG2 (s24x16 / 完成-01
                :ARG1 (s24x17 / 作品)
                :aspect performance)
            :place (s24x18 / 挑战
                :mod (s24x19 / 其后))
            :ARG1-of (s24h2 / have-reason-91
                :ARG2 (s24i3 / identity-91
                    :ARG1 (s24x20 / 本季)
                    :ARG2 (s24x21 / 赛季
                        :manner (s24x22 / 团体)))
                :aspect state)
            :aspect performance)
        :op3 (s24i2 / identity-91
            :ARG1 s24x13
            :ARG2 (s24x23 / 设计师
                :ARG1 (s24x24 / 淘汰-01
                    :temporal (s24x25 / 早前)
                    :aspect performance))
            :aspect state
            :mod (s24x26 / 却)))
    :ARG2 (s24x2 / 设计师
        :mod (s24x3 / 五强)
        :ARG0-of (s24x4 / 剩下-01
            :aspect state))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25x / 设计-01
        :ARG0 (s25x13 / 设计师)
        :ARG1 (s25x2 / 时装
            :unit (s25x5 / 套)
            :quant 1
            :mod (s25x11 / 封面
                :part (s25x12 / 杂志)))
        :affectee (s25p / publication
            :name (s25n / name
                :op1 "美丽佳人"))
        :place (s25x3 / 挑战
            :mod (s25x4 / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25x10 / 设计师
            :mod (s25x14 / 每位))
        :ARG2 (s25a2 / and
            :op1 (s25x8 / 预算
                :mod (s25m / monetary-quantity
                    :unit (s25x9 / 美元)
                    :quant 250))
            :op2 (s25x6 / 时间
                :mod (s25t / temporal-quantity
                    :unit (s25x7 / 天)
                    :quant 1)))
        :aspect state
        :purpose (s25x15 / 完成-01
            :ARG0 s25x10
            :ARG1 (s25x16 / 作品)
            :aspect performance)))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 穿-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26x2 / 设计
            :mod (s26x3 / 优胜))
        :aspect performance)
    :op2 (s26x4 / 刊载-01
        :ARG0 (s26x5 / 封面
            :part (s26m / magazine
                :name (s26n2 / name
                    :op1 "美丽佳人"
                    :op2 "美国版")
                :time (s26d / date-entity
                    :year 2013
                    :month 5)))
        :ARG1 s26x
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27x14 / 设计师)
    :ARG1 (s27x7 / 前往-01
        :ARG0 s27x14
        :ARG1 (s27x9 / 时尚之都
            :place (s27c / continent
                :name (s27n / name
                    :op1 "欧洲"))
            :ARG1-of (s27i2 / include-91
                :ARG2 (s27a2 / and
                    :op1 (s27c2 / city
                        :name (s27n2 / name
                            :op1 "伦敦"))
                    :op2 (s27c3 / city
                        :name (s27n3 / name
                            :op1 "巴黎"))
                    :op3 (s27c4 / city
                        :name (s27n4 / name
                            :op1 "柏林"))
                    :op4 (s27c5 / city
                        :name (s27n5 / name
                            :op1 "巴塞罗那")))))
        :companion (s27x10 / 助手
            :topic (s27x11 / 缝纫)
            :ARG1-of (s27i3 / implicit-predicate
                :ARG0 s27x14))
        :purpose (s27a3 / and
            :op1 (s27x8 / 汲取-01
                :ARG0 s27x14
                :ARG1 (s27x12 / 灵感)
                :aspect performance)
            :op2 (s27x2 / 设计-01
                :ARG0 s27x14
                :ARG1 (s27x3 / 时装
                    :manner (s27x4 / 定制)
                    :quant 1
                    :unit (s27x6 / 款)
                    :mod (s27x5 / 高级))
                :aspect performance))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28i2 / identity-91
    :ARG1 (s28x / 挑战
        :mod (s28x4 / 本次))
    :ARG2 (s28x3 / 生死战
        :ARG1-of (s28i3 / identity-91
            :ARG2 (s28a / and
                :op1 (s28x5 / 运用-01
                    :ARG0 (s28i4 / individual-person
                        :name (s28n / name
                            :op1 "Michelle")
                        :ARG1-of (s28x7 / 淘汰-01
                            :mod (s28x8 / 险)
                            :aspect performance))
                    :ARG1 (s28x9 / 机会
                        :ord (s28o / ordinal-entity
                            :value 2
                            :unit (s28x10 / 次))
                        :ARG1-of (s28x11 / 给予-01
                            :ARG0 (s28x12 / 评审
                                :refer-number plural)
                            :ARG2 s28i4))
                    :aspect performance)
                :op2 (s28x6 / 须-01
                    :ARG0 s28i4
                    :ARG1 (s28x13 / 留-01
                        :ARG0 s28i4
                        :ARG1 (s28c / city
                            :name (s28n2 / name
                                :op1 "纽约市"))
                        :mod (s28x14 / 却)
                        :purpose (s28x15 / 找寻-01
                            :ARG0 s28i4
                            :ARG1 (s28x16 / 灵感)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect state))
    :mod (s28x2 / 同样))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG0 (s29x8 / 设计师
        :mod (s29x9 / 每位))
    :ARG1 (s29a / and
        :op1 (s29x3 / 预算
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29m / monetary-quantity
                    :quant 1000
                    :unit (s29x4 / 美元))
                :aspect state))
        :op2 (s29x5 / 时间
            :ARG1-of (s29i3 / identity-91
                :ARG2 (s29t / temporal-quantity
                    :quant 2
                    :unit (s29x6 / 天))
                :aspect state)))
    :purpose (s29x / 完成-01
        :ARG0 s29x8
        :ARG1 (s29x7 / 作品)
        :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i2 / identity-91
        :ARG1 (s30x2 / 挑战
            :mod (s30x3 / 本次))
        :ARG2 (s30x / 挑战
            :ord (s30o / ordinal-entity
                :range (s30x11 / 本季)
                :value 1
                :mod (s30x12 / 最后)
                :unit (s30x13 / 场)))
        :mod (s30x14 / 同样)
        :aspect state)
    :op2 (s30x4 / 选出-01
        :ARG0 (s30x10 / 评审
            :refer-number plural)
        :ARG1 (s30x5 / 设计师
            :ARG1 (s30x6 / 晋身-00
                :ARG1 (s30x7 / 时装周)
                :aspect performance))
        :place (s30x8 / 挑战
            :mod (s30x9 / 本次))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x30 / 须-01
        :ARG0 (s31x2 / 设计师
            :mod (s31x3 / 四强)
            :ARG0-of (s31x4 / 剩下-01
                :aspect state))
        :ARG1 (s31x5 / 运用-01
            :ARG0 s31x2
            :ARG1 (s31x6 / 预算
                :ARG1-of (s31i2 / identity-91
                    :ARG2 (s31m / monetary-quantity
                        :unit (s31x8 / 美元)
                        :quant 10000)
                    :aspect state))
            :purpose (s31x / 设计-01
                :ARG0 s31x2
                :ARG1 (s31x13 / 系列
                    :ARG0-of (s31x14 / 包含-01
                        :ARG1 (s31x31 / 设计
                            :unit (s31x32 / 款)
                            :quant 12)
                        :aspect state)
                    :unit (s31x33 / 个)
                    :quant 1
                    :topic (s31x34 / 秋装))
                :aspect performance
                :range (s31x7 / 内
                    :op1 (s31t2 / temporal-quantity
                        :quant 4
                        :unit (s31x9 / 月))))
            :aspect performance))
    :op2 (s31x10 / 拜访-01
        :ARG0 (s31i3 / individual-person
            :name (s31n / name
                :op1 "提姆·冈恩"))
        :ARG1 s31x2
        :aspect performance
        :manner (s31x12 / 亲自)
        :temporal (s31x11 / 期间
            :op1 (s31x15 / 工作-01
                :ARG0 s31x2)))
    :op3 (s31x16 / 指导-01
        :ARG0 s31i3
        :ARG1 s31x2
        :temporal s31x11
        :manner s31x12
        :aspect performance)
    :op4 (s31x19 / 协助-02
        :ARG0 (s31x26 / 助手
            :topic (s31x27 / 缝纫))
        :ARG1 s31x2
        :ARG2 (s31x20 / 完成-01
            :ARG1 (s31x22 / 设计)
            :aspect performance)
        :temporal (s31x17 / 后
            :op1 (s31x18 / 回到-01
                :ARG0 s31x2
                :ARG1 (s31c / city
                    :name (s31n2 / name
                        :op1 "纽约"))
                :aspect performance))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32x16 / 设计师
            :mod (s32x17 / 四强))
        :ARG2 (s32x9 / 展示-00
            :ARG0 s32x16
            :ARG1 (s32x2 / 设计-01
                :ARG0 s32x16
                :quant 3
                :unit (s32x11 / 款)
                :ARG1-of (s32i2 / include-91
                    :ARG2 (s32x3 / 系列
                        :possessor s32x16)
                    :aspect state)
                :aspect performance)
            :ARG2 (s32x19 / 评审
                :refer-number plural)
            :aspect performance)
        :temporal (s32x18 / 后
            :op1 (s32x15 / 回到-01
                :ARG0 s32x16
                :ARG1 (s32c / city
                    :name (s32n / name
                        :op1 "纽约"))
                :aspect performance))
        :ARG1-of (s32h / have-reason-91
            :ARG2 (s32x10 / 晋身-00
                :ARG0 (s32x12 / 人
                    :quant 3
                    :mod (s32x14 / 只有))
                :ARG1 (s32x13 / 时装周)
                :aspect performance)
            :aspect state))
    :op2 (s32x5 / 选出-01
        :ARG0 (s32x4 / 评审)
        :ARG1 (s32x6 / 设计师
            :ARG0-of (s32x7 / 晋身-00
                :ARG1 (s32x8 / 时装周)
                :aspect performance))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33x24 / 设计师
        :mod (s33x25 / 三强))
    :ARG1 (s33a3 / and
        :op1 (s33x9 / 运用-01
            :ARG0 s33x24
            :ARG1 (s33x10 / 时间
                :mod (s33x11 / 剩下))
            :purpose (s33x4 / 完成-01
                :ARG0 s33x24
                :ARG1 (s33x8 / 工作
                    :ARG1-of (s33i2 / include-91
                        :ARG2 (s33a / and
                            :op1 (s33x17 / 试-01
                                :ARG0 (s33x18 / 模特儿)
                                :ARG1 (s33x22 / 衣)
                                :aspect performance)
                            :op2 (s33x12 / 讨论-01
                                :ARG0 s33x24
                                :ARG1 (s33x14 / 设计-01
                                    :topic (s33x16 / 发型)
                                    :topic (s33x15 / 化妆)
                                    :aspect performance)
                                :companion (s33x13 / 造型师)
                                :aspect performance))
                        :aspect state)
                    :ARG1-of (s33i3 / identity-91
                        :ARG2 (s33x7 / 准备-01
                            :ARG0 s33x24
                            :ARG1 (s33x19 / 系列
                                :part-of (s33x20 / 时装周
                                    :mod (s33x21 / 最后)))
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s33x2 / 展示-01
            :ARG0 s33x24
            :ARG1 (s33x3 / 系列
                :topic (s33x5 / 时装)
                :possessor s33x24)
            :place (s33x6 / 时装周)
            :temporal (s33x23 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34x11 / 评审
        :refer-number plural)
    :ARG1 (s34x3 / 冠军
        :mod (s34x4 / 本季))
    :aspect performance
    :purpose-of (s34x2 / 点出-01
        :ARG0 s34x11
        :ARG1 (s34a2 / and
            :op1 (s34x6 / 优点)
            :op2 (s34x7 / 缺点)
            :part (s34x8 / 系列
                :mod (s34x9 / 其)))
        :aspect performance)
    :temporal (s34x5 / 最后))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i2 / identity-91
        :ARG1 (s35x2 / 本集)
        :ARG2 (s35x / 回顾-01
            :ARG1 (s35i3 / implicit-argument
                :ord (s35o2 / ordinal-entity
                    :value 11
                    :unit (s35x11 / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35x3 / 回顾-01
        :ARG0 (s35x6 / 设计师
            :quant (s35x7 / 所有)
            :part s35i3)
        :ARG1 (s35x4 / 往事
            :mod (s35x5 / 本季))
        :manner (s35x12 / 一同)
        :companion (s35x8 / 编辑
            :topic (s35x9 / 时尚)
            :ARG3-of (s35h / have-org-role-91
                :ARG2 (s35m / magazine
                    :name (s35n / name
                        :op1 "美丽佳人")))
            :mod (s35x10 / 高级))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :overlap s1i2)
        (document-creation-time :before s2x)
        (s2x :overlap s2i2)
        (s2i2 :overlap s2x6)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x23)
        (s3x23 :overlap s3x15)
        (s3x15 :overlap s3i7)
        (document-creation-time :before s4x)
        (document-creation-time :before s5x)
        (s5x :overlap s5x4)
        (s5x :overlap s5x13)
        (s5x :overlap s5x14)
        (s5x :overlap s5x20)
        (s5x :overlap s5x27)
        (s5x27 :overlap s5x22)
        (s5x22 :before s5x24)
        (document-creation-time :before s6x)
        (s6x :overlap s6x2)
        (s6x :overlap s6x8)
        (document-creation-time :before s7x)
        (s7x :overlap s7x2)
        (s7x2 :before s7x3)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x8 :overlap s8x2)
        (s8x2 :overlap s8x6)
        (s8x6 :overlap s8x10)
        (document-creation-time :before s9h)
        (s9h :overlap s9x18)
        (s9h :after s9x11)
        (s9x11 :overlap s9x4)
        (s9x4 :overlap s9x15)
        (document-creation-time :before s10x)
        (s10x :overlap s10x15)
        (s10x15 :overlap s10x19)
        (s10x15 :before s10x26)
        (s10x :overlap s10x2)
        (document-creation-time :before s11h)
        (s11h :overlap s11x37)
        (s11h :after s11x3)
        (s11x3 :overlap s11x6)
        (s11x6 :overlap s11x10)
        (s11x3 :overlap s11x5)
        (s11x5 :before s11x)
        (document-creation-time :before s12x)
        (s12x :overlap s12x17)
        (s12x17 :overlap s12x21)
        (s12x21 :overlap s12x22)
        (s12x :overlap s12x27)
        (s12x27 :overlap s12x2)
        (s12x10 :overlap s12x11)
        (s12x2 :overlap s12x6)
        (s12x2 :after s12x5)
        (s12x2 :after s12x5)
        (document-creation-time :before s13h)
        (s13h :overlap s13x20)
        (s13h :after s13x7)
        (s13x7 :overlap s13x10)
        (s13x10 :overlap s13x11)
        (s13x7 :after s13x)
        (s13x :before s13x4)
        (s13x :overlap s13x2)
        (s13x :overlap s13x3)
        (s14x8 :overlap s14x2)
        (document-creation-time :before s15h)
        (s15h :overlap s15x20)
        (s15h :after s15x7)
        (s15x7 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (document-creation-time :before s16x2)
        (s16x2 :overlap s16x6)
        (s16x2 :overlap s16x)
        (document-creation-time :before s17x4)
        (s17x4 :overlap s17x3)
        (s17x4 :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :overlap s18x7)
        (s18x7 :overlap s18x2)
        (s18x2 :before s18x18)
        (document-creation-time :before s19h)
        (s19h :overlap s19x16)
        (s19h :overlap s19x20)
        (s19x20 :after s19x)
        (s19x :overlap s19x3)
        (s19x3 :before s19x2)
        (s19x :after s19x5)
        (s19x5 :before s19x6)
        (s19x5 :overlap s19x11)
        (s19x5 :overlap s19x12)
        (document-creation-time :before s20x)
        (document-creation-time :overlap s21x)
        (s21x :overlap s21i2)
        (s21x :overlap s21x2)
        (s21x2 :overlap s21x23)
        (s21x2 :overlap s21x18)
        (s21x18 :overlap s21x20)
        (s21x18 :overlap s21x15)
        (s21x2 :overlap s21x7)
        (s21x7 :overlap s21i3)
        (s21x7 :overlap s21x6)
        (document-creation-time :before s22h)
        (s22h :overlap s22x4)
        (s22h :overlap s22h2)
        (s22h2 :overlap s22x2)
        (s22x2 :after s23x)
        (s23x :overlap s23x7)
        (document-creation-time :before s24x)
        (s24x :after s24x5)
        (s24x :after s24x6)
        (s24x6 :overlap s24x16)
        (s24x :after s24i2)
        (s24i2 :before s24x24)
        (s24x :overlap s24x4)
        (document-creation-time :before s25x)
        (s25x :overlap s25h)
        (s25h :overlap s25x15)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (document-creation-time :before s27x)
        (s27x :overlap s27x7)
        (s27x7 :overlap s27i2)
        (s27x7 :overlap s27x8)
        (s27x7 :overlap s27x2)
        (document-creation-time :before s28i2)
        (s28i2 :overlap s28x5)
        (s28x5 :before s28x7)
        (s28x7 :overlap s28x11)
        (s28x5 :overlap s28x6)
        (s28x6 :overlap s28x13)
        (s28x13 :overlap s28x15)
        (document-creation-time :before s29h)
        (s29h :overlap s29x)
        (document-creation-time :before s30i2)
        (s30i2 :overlap s30x4)
        (s30x4 :overlap s30x6)
        (document-creation-time :before s31x30)
        (s31x30 :overlap s31x4)
        (s31x30 :overlap s31x5)
        (s31x5 :overlap s31x)
        (s31x :overlap s31x14)
        (s31x30 :overlap s31x10)
        (s31x10 :overlap s31x15)
        (s31x10 :overlap s31x16)
        (s31x16 :overlap s31x19)
        (s31x19 :overlap s31x20)
        (s31x19 :before s31x18)
        (document-creation-time :before s32x)
        (s32x :overlap s32x9)
        (s32x9 :before s32x2)
        (s32x9 :overlap s32i2)
        (s32x9 :before s32x15)
        (s32x :overlap s32x5)
        (s32x :after s32x5)
        (s32x5 :overlap s32x7)
        (document-creation-time :before s33x)
        (s33x :overlap s33x9)
        (s33x9 :overlap s33x4)
        (s33x4 :overlap s33i2)
        (s33i2 :overlap s33x17)
        (s33x17 :overlap s33x12)
        (s33x12 :overlap s33x14)
        (s33i2 :overlap s33i3)
        (s33i3 :overlap s33x7)
        (s33x9 :after s33x2)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (document-creation-time :before s35i2)
        (s35i2 :overlap s35x)
        (s35x :overlap s35x3))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x6)
        (root :modal author)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x23)
        (author :full-affirmative s3i6)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3i7)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x20)
        (author :full-affirmative s5i2)
        (author :neutral-affirmative s5x)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x22)
        (author :full-affirmative s5i3)
        (author :neutral-affirmative s5x27)
        (root :modal author)
        (author :full-affirmative s6x10)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x3)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x10)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (s9x14 :full-affirmative s9x4)
        (s9x4 :unspecified s9x15)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (root :modal author)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x26)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x2)
        (root :modal author)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (s11x31 :full-affirmative s11x6)
        (s11x6 :unspecified s11x10)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (root :modal author)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x)
        (s12x :unspecified s12x17)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x27)
        (s12x27 :unspecified s12x2)
        (author :full-affirmative s12x18)
        (root :modal author)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (s13x14 :full-affirmative s13x10)
        (s13x10 :unspecified s13x11)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (root :modal author)
        (author :full-affirmative s14x15)
        (s14x15 :full-affirmative s14x)
        (s14x :unspecified s14x2)
        (author :full-affirmative s14x15)
        (root :modal author)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (s15x14 :full-affirmative s15x10)
        (s15x10 :unspecified s15x11)
        (s15x14 :full-affirmative s15x7)
        (s15x7 :unspecified s15x10)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :neutral-affirmative s16x2)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :neutral-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x2)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x7)
        (author :full-affirmative s18x8)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x20)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x5)
        (root :modal author)
        (s21x3 :full-affirmative s21x)
        (s21x :unspecified s21i2)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x23)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x15)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x18)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x6)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x7)
        (root :modal author)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22h)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22i3)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22h2)
        (root :modal author)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x16)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x6)
        (author :full-affirmative s24x24)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x4)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x15)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x4)
        (root :modal author)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x8)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x2)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x7)
        (root :modal author)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x15)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x13)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (author :full-negative s28i4)
        (root :modal author)
        (author :full-affirmative s29i2)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29h)
        (root :modal author)
        (author :full-affirmative s30i2)
        (author :neutral-affirmative s30x6)
        (author :full-affirmative s30x4)
        (root :modal author)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (s32x16 :full-affirmative s32x)
        (s32x :unspecified s32x9)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :partial-affirmative s32x16)
        (author :full-affirmative s32x16)
        (root :modal author)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x17)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x14)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x12)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x4)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x9)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x2)
        (author :full-affirmative s33x24)
        (root :modal author)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35i2)
        (author :full-affirmative s35x3))
    :coref ((s1s :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4x3)
        (s5x2 :same-entity s6x11)
        (s5m3 :same-entity s6m2)
        (s5c2 :same-entity s6c)
        (s4x3 :same-entity s7x6)
        (s4x2 :same-entity s7x13)
        (s7c :same-entity s8c)
        (s7x13 :same-entity s8x15)
        (s9x14 :same-entity s10x3)
        (s11x31 :same-entity s12x18)
        (s12x18 :same-entity s12x15)
        (s3i4 :same-entity s12i2)
        (s12x15 :same-entity s13x14)
        (s12i2 :same-entity s13i4)
        (s13x14 :same-entity s14x15)
        (s14x15 :same-entity s15x14)
        (s7x5 :same-entity s16x11)
        (s16o3 :same-entity s17o)
        (s16o2 :same-entity s17o2)
        (s18x8 :same-entity s19x14)
        (s7x6 :same-entity s20x11)
        (s21x3 :same-entity s22x27)
        (s21c :same-entity s23c)
        (s24x2 :same-entity s25x13)
        (s3m :same-entity s25p)
        (s25p :same-entity s26m)
        (s25x13 :same-entity s27x14)
        (s24x13 :same-entity s27x10)
        (s17i2 :same-entity s28i4)
        (s8c :same-entity s28c)
        (s27x14 :same-entity s29x8)
        (s1s :same-entity s30x13)
        (s24x20 :same-entity s30x11)
        (s28x12 :same-entity s30x10)
        (s3i8 :same-entity s31i3)
        (s28c :same-entity s31c)
        (s31x2 :same-entity s32x16)
        (s30x10 :same-entity s32x4)
        (s31c :same-entity s32c)
        (s32x12 :same-entity s33x24)
        (s32x4 :same-entity s34x11)
        (s33x3 :same-entity s34x8)
        (s1s :same-entity s35i3)
        (s4x2 :same-entity s35x6)
        (s26m :same-entity s35m)))

### Differences between run 1 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 节目 :quant 1; 节目 :unit 个; 个; 有关-01 :ARG0 节目; 有关-01; 有关-01 :ARG2 设计-01; 设计-01 ... (3 more)
  you have, the gold does not: and; and :op1 identity-91; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 节目 :topic 设计; 设计; 设计 :mod 时装; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: 有别-01 :ARG0 本季; 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; identity-91 :ARG1 本季; 进行-04 :aspect performance
  you have, the gold does not: 有别-01 :ARG0 季; 季; 季 :mod 本; 本; 有别-01 :ARG1 季; 季; 季 :mod 以往; 季 :mod 各; 各; identity-91 :ARG1 季; identity-91 :aspect state; 进行-04 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 本季; and :op2 担任-01; 担任-01 :companion 总监; and :op3 取代-01; 取代-01 :ARG1 person; person; person :name name; identity-91 :ARG1 位置; identity-91 :ARG2 评审; 评审; 评审 :mod 常座; 常座; and :op4 identity-91 ... (7 more)
  you have, the gold does not: 主持人 :mod 季; 季; 季 :mod 本; 本; and :op2 联同-00; 联同-00; 联同-00 :ARG0 individual-person; 联同-00 :companion 总监; 联同-00 :aspect performance; and :op3 担任-01; and :op4 取代-01; 取代-01 :ARG1 individual-person; 位置 :topic 评审; 取代-01 :temporal 起 ... (8 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 位; 争取-01 :temporal 本季; 本季
  you have, the gold does not: 争取-01 :temporal 季; 季; 季 :mod 本; 本
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 得到-01; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; name :op1 "美丽佳人"; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别; 专访-01 :aspect performance; 辆; and; 提供-01 :ARG1 and ... (23 more)
  you have, the gold does not: and :op1 专访; 专访; 专访 :mod 特别; 专访 :mod 内页; 专访 :possessor magazine; name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志"; 提供-01 :ARG1 科技; name :op1 "惠普"; name :op2 "公司"; 价值-01 :ARG1 科技; 提供-01 :ARG1 设备; 创业金 :quant 100000 ... (11 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: name :op1 "美丽佳人"; 25000; 美元
  you have, the gold does not: name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志"; 刊登-01 :ARG2 模特儿; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 位; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; identity-91 :ARG1 本季; 本季; 赛季 :manner 团体
  you have, the gold does not: 来到-01 :mod 并; 告知-01 :ARG2 设计师; 告知-01 :ARG1 identity-91; identity-91 :ARG1 季; 季; 季 :mod 本; 本; 赛季 :mod 团体; identity-91 :aspect state; 并
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 代表-01 :aspect state; 款; 设计-01 :aspect performance
  you have, the gold does not: 风格 :possessor 设计师; 须-01 :temporal 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; 美元; identity-91 :aspect state; 天; identity-91 :aspect state; 淘汰-01 :ARG1 优胜者
  you have, the gold does not: 设计师 :part 每队; have-91 :ARG2 and
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; and :op1 侍应服; 侍应服; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女; and :op3 球童服; 球童服; 款; 俱乐部 :topic 社交 ... (4 more)
  you have, the gold does not: 设计师 :part 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; and :op2 包含-01; and :op1 服; 服; 服 :mod 男; 服 :mod 侍应; 侍应; and :op2 服; 服; 服 :mod 女; 服 :mod 侍应 ... (6 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: have-91 :ARG1 and; 美元; identity-91 :aspect state; 天; identity-91 :aspect state; 淘汰-01 :ARG0 优胜者; and :op3 作为-02; 作为-02; 作为-02 :ARG0 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜; 设计-01 :aspect performance; 作为-02 :ARG1 制服 ... (2 more)
  you have, the gold does not: have-91 :ARG2 and; 获得-01 :mod 不仅; 不仅; and :op3 作为-01; 作为-01; 作为-01 :ARG1 设计; 设计; 设计 :mod 优胜; 设计 :possessor 优胜者; 作为-01 :ARG2 制服; 作为-01 :mod 并; 作为-01 :aspect state
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name :op1 surprise; surprise; 品牌 :topic 香水; 品牌 :possessor individual-person; 宣传-01 :aspect process; 款 ... (12 more)
  you have, the gold does not: 宣传-01 :ARG1 product; product; product :name name; product :mod 香水; product :possessor individual-person; name :op1 "海蒂·克隆"; 宣传-01 :aspect performance; 拍摄-01 :aspect performance; 发布会 :mod 香水; 出席-01 :aspect performance; 设计-01 :aspect performance; 须-01 :aspect state
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: have-91 :ARG1 and; 美元; identity-91 :aspect state; 天; identity-91 :aspect state; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :unit 位; 位; 优胜者 :quant 2; and :op3 and; and :op1 穿-01; 穿-01 :ARG1 设计-01; 设计-01 ... (13 more)
  you have, the gold does not: have-91 :ARG2 and; 获得-01 :ARG0 设计师; 设计师; 设计师 :quant 2; 设计师 :unit 位; 设计师 :mod 优胜; and :op3 穿-01; 穿-01 :ARG1 设计; 设计; 设计 :quant 2; 设计 :unit 款; 设计 :mod 优胜; 优胜; 穿-01 :mod 并 ... (9 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 素材 :material 五金; 材料 :place 挑战; 款; 包含-01 :aspect state; 个
  you have, the gold does not: 素材 :mod 五金; 材料 :topic 挑战; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: have-91 :ARG1 and; 美元; identity-91 :aspect state; 天; identity-91 :aspect state; 淘汰-01 :ARG1 优胜者
  you have, the gold does not: have-91 :ARG2 and
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive :op1 选择-01; 设计师 :part organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员; 队员 :quant 2; 队员 :unit 名; 名; organization :part 队员; organization; organization :name name; name :op1 "保持真我队"; 加入-01 :ARG0 队员 ... (22 more)
  you have, the gold does not: consecutive :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 选择-01; 设计师 :mod 梦之队; 梦之队; 梦之队 :name? None; have-reason-91 :ARG2 have-mod-91; have-mod-91 :ARG1 人数; 人数 :mod 两队; 两队; 选择-01 :ARG0 team; team; team :name name; and :op1 None ... (5 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: 选择-01 :ARG0 organization; organization; organization :name name; 选择-01 :ARG1 队员; 名; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name ... (2 more)
  you have, the gold does not: 选择-01 :ARG0 team; team; team :name name; 选择-01 :ARG1 加入-01; team :part 队员; team; team :name name; 加入-01 :ARG1 team; 加入-01 :aspect performance; consecutive :op2 选择-01; 选择-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number plural ... (3 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 材料 :place 挑战; 款; 礼裙 :topic 晚会; 拍档 :mod 设计师
  you have, the gold does not: 材料 :topic 挑战; 礼裙 :mod 晚会; 拍档 :mod 其; 其; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 天; 不足-01 :aspect state; have-91 :place 挑战; 挑战 :mod 本次; 晚会 :topic 毕业; 晚会 :place 学校; 展示-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 展示-01 :ARG2 高中生; 投选-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 心爱-01 :ARG1 设计-01 ... (3 more)
  you have, the gold does not: 设计师 :mod 本次; 设计师 :mod 挑战; 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 晚会 :possessor 学校; 前往-01 :temporal 晚上; 晚上; 前往-01 :mod 更; 更; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :possessor 设计师; 展示-01 :recipient 高中生 ... (13 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1; ordinal-entity :unit 个; 个; ordinal-entity :range 本季; ordinal-entity :mod 最后; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 优胜者 :topic 挑战; 淘汰-01 :place 挑战; 挑战 :mod 最后; 挑战 :quant 1; 挑战 :unit 个; 挑战 :mod 本季; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队; 队 :quant 1; implicit-predicate :aspect state; and :op2 须-01; 须-01; 须-01 :ARG1 and; and :op1 为-01; 为-01 ... (15 more)
  you have, the gold does not: 设计师 :quant 2; 设计师 :unit 人; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :aspect state; 软件 :mod 设计; 设计; 设计 :mod 布料; name :op1 "惠普"; name :op2 "公司"; 运用-01 :mod 并; 并
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91 :ARG2 预算; 美元; identity-91 :aspect state; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; 天; identity-91 :aspect state; have-91 :purpose 完成-01; have-91 :aspect state
  you have, the gold does not: have-91 :ARG2 and; and :op1 预算; and :op2 时间; have-91 :purpose and; and; and :op1 购买-01; and :op2 完成-01; have-91 :mod 并; 并
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 部; monetary-quantity :value 10000; 美元; name :op1 "惠普公司"
  you have, the gold does not: monetary-quantity :quant 10000; name :op1 "惠普"; name :op2 "公司"
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and; and :op1 进行-04; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 进行-04 :aspect performance; and :op2 协助-02; 助手 :topic 缝纫; 协助-02 :place 挑战; 挑战 ... (21 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 设计师 :quant 5; 设计师 :unit 位; 设计师 :mod 剩下; 剩下; 告知-01 :ARG1 进行-04; 进行-04 :manner 形式; 形式; 形式 :mod 队制; 进行-04 :polarity -; 进行-04 :temporal 起; 进行-04 :aspect state; but-91 :ARG2 have-reason-91 ... (8 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: 套; 封面 :part 杂志; 杂志; 设计-01 :affectee publication; publication; publication :name name; name :op1 "美丽佳人"; 设计-01 :place 挑战; 挑战 :mod 本次; 设计师 :mod 每位; 预算 :mod monetary-quantity; 美元; 时间 :mod temporal-quantity; 天
  you have, the gold does not: 设计师 :mod 本次; 设计师 :mod 挑战; 封面 :part-of? None; 设计-01 :affectee magazine; magazine; magazine :name name; name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志"; 设计师 :part 每位; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :ARG1 时间 ... (2 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 刊载-01 :ARG0 封面; 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: 刊载-01 :ARG0 magazine; 刊载-01 :ARG1 设计; 设计; 设计 :mod 优胜; 优胜; 刊载-01 :place 封面; 刊载-01 :temporal date-entity
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 前往-01 :companion 助手; 助手 :topic 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 时装 :manner 定制; 款
  you have, the gold does not: 设计师; 设计师 :companion 助手; 助手 :mod 缝纫; 前往-01 :mod 分别; 分别; 时装 :mod 定制; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 次; 留-01 :mod 却
  you have, the gold does not: and :op1 identity-91; 运用-01 :ARG1 生死战; 淘汰-01 :temporal 挑战; 挑战; 挑战 :mod 上场; 上场; 给予-01 :aspect performance; 须-01 :mod 却
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; 设计师 :mod 每位; have-91 :ARG1 and; 美元; identity-91 :aspect state; 天; identity-91 :aspect state
  you have, the gold does not: and :op1 have-91; have-91 :ARG1 设计师; 设计师 :part 每位; have-91 :ARG2 and; and
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: and; and :op1 identity-91; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; ordinal-entity :unit 场; 场; and :op2 选出-01; 选出-01; 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural ... (12 more)
  you have, the gold does not: 挑战 :mod 最后; 挑战 :mod 本季; 挑战 :quant 1; 挑战 :unit 场
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 美元; identity-91 :aspect state; 款; 包含-01 :aspect state; 个; 系列 :topic 秋装; 设计-01 :range 内; 月; and :op2 拜访-01; 拜访-01 :temporal 期间; 期间 ... (7 more)
  you have, the gold does not: 设计师 :mod 剩下; 剩下; 系列 :mod 秋装; 须-01 :temporal 内; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; and :op3 协助-02; 助手 :mod 缝纫; 完成-01 :ARG0 设计师; 协助-02 :mod 并; 并
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列; 系列 :possessor 设计师; include-91 :aspect state ... (10 more)
  you have, the gold does not: but-91; but-91 :ARG2 have-reason-91; have-reason-91 :ARG1 and; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 系列 :part 设计; 展示-01 :recipient 评审; 展示-01 :temporal 后; 展示-01 :aspect performance ... (4 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣; 试-01 :aspect performance; and :op2 讨论-01; 讨论-01 :ARG1 设计-01; 设计-01; 设计-01 :topic 发型; 设计-01 :topic 化妆 ... (14 more)
  you have, the gold does not: 工作 :mod 准备; 准备; 工作 :topic 系列; 系列 :mod 最后; 系列 :mod 时装周; and :op2 试衣-01; 试衣-01; 试衣-01 :ARG0 设计师; 试衣-01 :affectee 模特儿; 试衣-01 :aspect performance; and :op3 讨论-01; 讨论-01 :ARG1 设计; 设计; 设计 :topic and ... (4 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其
  you have, the gold does not: 选出-01 :manner 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :topic 系列; 系列 :possessor s34pl2?
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 本集; 本集; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 回顾-01 :aspect performance; and :op2 回顾-01; 回顾-01; 回顾-01 :ARG0 设计师; 设计师; 设计师 :quant 所有; 所有 ... (21 more)
  you have, the gold does not: identity-91 :ARG1 集; 集; 集 :mod 本; 本; 回顾-01 :ARG1 季; 季 :ord ordinal-entity
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (本季(s3) :same-entity 本季(s4)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 提供-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative 提供-01(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 得到-01(s5)) ... (324 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (root :contained date-entity(s1)); (首播-01(s1) :overlap identity-91(s1)); (document-creation-time :before 进行-04(s2)); (author :full-affirmative identity-91(s2)); (show(s1) :same-entity 季(s2)); (document-creation-time :before 取代-01(s3)); (author :full-affirmative 联同-00(s3)); (季(s2) :same-entity 季(s3)); (季(s3) :same-entity 本(s4)); (设计师(s3) :same-entity 设计师(s4)); (author :full-affirmative 得到-01(s5)); (author :full-affirmative 获得-01(s5)); (magazine(s3) :same-entity magazine(s5)); (设计师(s4) :same-entity 设计师(s5)); (设计师(s5) :subset-of 设计师(s4)); (得到-01(s6) :overlap identity-91(s6)); (设计师(s6) :same-entity 设计师(s5)); (have-91(s9) :overlap 获得-01(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative 获得-01(s9)); (设计师(s8) :same-entity 设计师(s9)); (have-91(s11) :overlap 获得-01(s11)); (author :full-affirmative have-91(s11)); (author :full-affirmative 获得-01(s11)); (author :full-affirmative 作为-01(s11)); (设计师(s10) :same-entity 设计师(s11)); (author :full-affirmative 须-01(s12)) ... (46 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; 首播-01 :temporal date-entity; date-entity; date-entity :year 2013; date-entity :month 1; date-entity :day 24; 首播-01 :aspect performance; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 节目 :quant 1 ... (6 more)
  you have, the gold does not: 首播-01 :ARG0 country; 首播-01 :ARG1 show; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 竞赛 :topic 设计-01; identity-91 :modal-strength full-affirmative
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: 有别-01 :ARG0 本季; 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; identity-91 :ARG1 本季; 所有; 进行-04 :mod 都; 都
  you have, the gold does not: 有别-01 :ARG0 季; 季; 季 :mod 本; 本; 有别-01 :ARG1 季; 季; 季 :mod 以往; 季 :quant 各; 各; identity-91 :ARG1 季; identity-91 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 本季; identity-91 :mod 同样; 同样; 担任-01 :companion 总监; 专栏 :mod 时尚; 时尚; 取代-01 :ARG1 person; person; person :name name; identity-91 :ARG1 位置; identity-91 :ARG2 评审; 评审; 评审 :mod 常座 ... (8 more)
  you have, the gold does not: 主持人 :topic 季; 季; 季 :mod 本; 担任-01 :manner 联同-00; 联同-00; 联同-00 :actor individual-person; 联同-00 :companion 总监; 专栏 :mod None; None; 取代-01 :ARG1 individual-person; 位置 :topic 评审; 取代-01 :temporal 起; 起; 起 :op1 季 ... (6 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 位; 争取-01 :temporal 本季; 本季
  you have, the gold does not: 争取-01 :temporal 季; 季; 季 :mod 本; 本
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: name :op1 "美丽佳人"; 内页 :part 杂志; 杂志; vehicle :mod 型; 型; 型 :temporal date-entity; date-entity; date-entity :year 2013; 辆; and :op3 and; 价值-01 :ARG0 and; 美元; 50000; and :op4 创业金 ... (11 more)
  you have, the gold does not: name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志"; vehicle :mod 2013年; 2013年; and :op3 提供-01; 价值-01 :ARG1 and; and :op4 提供-01; 创业金 :quant 100000; 创业金 :unit 美元; identity-91 :ARG2 销售-01; 销售-01 :ARG0 company
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 得到-01 :ARG1 and; and :op1 机会; name :op1 "美丽佳人"; and :op2 monetary-quantity; 25000; 美元
  you have, the gold does not: and :op1 得到-01; 得到-01 :ARG1 机会; name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志"; 刊登-01 :ARG2 模特儿; identity-91 :aspect state; and :op2 提供-01
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 位; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; identity-91 :ARG1 本季; 本季; 赛季 :manner 团体; 分-01 :mod 并; 并
  you have, the gold does not: 告知-01 :ARG1 identity-91; identity-91 :ARG1 季; 季; 季 :mod 本; 本; 赛季 :mod 团体; identity-91 :aspect state; 告知-01 :ARG2 设计师
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 每位; 每位; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 city; city; city :name name; name; name :op1 "纽约"; 为-02 :ARG1 灵感; 灵感 ... (20 more)
  you have, the gold does not: empty
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 每队 :part 设计师; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 1000 ... (23 more)
  you have, the gold does not: and :op1 有-00; 有-00; 有-00 :ARG0 设计师; 设计师 :part 每队; 有-00 :ARG1 预算; None :ARG1 预算; None; None :ARG2 None; None; None :quant 1000; None :unit 美元; None :ARG2 None; None; None :quant 1 ... (11 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; 设计-01 :ARG0 设计师; and :op1 侍应服; 侍应服; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女; and :op3 球童服; 球童服; 款 ... (25 more)
  you have, the gold does not: 设计师 :part 每队; 每队; 设计-01 :ARG2 为; 为; 为 :op1 社交; 社交 :mod 俱乐部; 俱乐部 :mod 乒乓; and :op2 包含-01; 制服; 制服 :mod 工作; 工作; 制服 :quant 5; 制服 :unit 款; and :op1 服 ... (14 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 500; identity-91 :aspect state ... (37 more)
  you have, the gold does not: and :op1 有-00; 有-00; 有-00 :ARG0 设计师; 有-00 :ARG1 预算; None :ARG1 预算; None; None :ARG2 None; None; None :quant 500; None :unit 美元; None :ARG2 None; None; None :quant 1; None :unit 天 ... (22 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 设计师 :part 队; 队; 队 :quant 2; 设计-01 :ARG0 设计师; 宣传-01 :ARG1 company; company; company :name name; name :op1 "Surprise"; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name ... (56 more)
  you have, the gold does not: 设计师 :part 两队; 两队; 宣传-01 :ARG0 礼服; 宣传-01 :ARG1 香水品牌; 香水品牌; 香水品牌 :poss 人; 人; 人 :name-of-placeholder-none None; 须-01 :ARG2 人; 人; 人 :name name; name :op1 "海蒂·克隆"; 须-01 :aspect performance; and :aspect state
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 1200; identity-91 :aspect state ... (62 more)
  you have, the gold does not: and :op1 有-00; 有-00; 有-00 :ARG0 设计师; 有-00 :ARG1 预算; None :ARG1 预算; None; None :ARG2 None; None; None :quant 1200; None :unit 美元; None :ARG2 None; None; None :quant 1; None :unit 天 ... (21 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 作为-01 :ARG1 and; and :op1 花; and :op2 素材; 素材; 素材 :material 五金; 五金; 材料 :place 挑战; 作为-01 :purpose 设计-01; 款; 包含-01 :aspect state; 个
  you have, the gold does not: and :op1 须-01; 作为-01 :ARG1 花; 花 :op? None; 材料 :topic 挑战; 须-01 :aspect state; and :op2 设计-01; 包含-01 :ARG1 系列
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 2500; identity-91 :aspect state ... (22 more)
  you have, the gold does not: and :op1 有-00; 有-00; 有-00 :ARG0 设计师; 有-00 :ARG1 预算; None :ARG1 预算; None; None :ARG2 None; None; None :quant 2500; None :unit 美元; None :ARG2 None; None; None :quant 2; None :unit 天 ... (10 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; organization; organization :name name; name; name :op1 "梦之队"; 名; organization :part 队员; organization; organization :name name; name; name :op1 "保持真我队"; 加入-01 :ARG0 队员 ... (30 more)
  you have, the gold does not: 鉴于-00; 鉴于-00 :ARG1 关系; 关系; 关系 :topic 人数; have-mod-91 :ARG1 人数; have-mod-91 :ARG1 两队; 两队; 鉴于-00 :ARG2 结果-01; 结果-01; 结果-01 :ARG1 选择-01; 设计师 :mod 梦之队; 梦之队; 保持真我队-role :ARG1 队员; 保持真我队-role ... (1 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; name :op1 "保持真我队"; 名; 队员 :part organization; organization; organization :name name; name; name :op1 "梦之队"; 加入-01 :ARG0 队员; 加入-01 ... (9 more)
  you have, the gold does not: and; and :op1 选择-01; 选择-01 :ARG0 保持真我队; 保持真我队; 梦之队-role :ARG1 队员; 梦之队-role; and :op2 选择-01; 选择-01 :ARG0 他们; 他们; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01 :ARG1 作为-01; 材料 :place 挑战; 作为-01 :purpose 设计-01; 设计-01 :ARG0 设计师; 款; 礼裙 :topic 晚会; 晚会 :mod 毕业; 作为-01 :aspect state; 须-01 :temporal 后; 后 :op1 选择-01; 拍档 :mod 设计师; 选择-01 :mod 重新; 重新
  you have, the gold does not: and; and :op1 选择-01; 拍档 :poss 设计师; 选择-01 :temporal 后; 后 :op1 重新-00; 重新-00; 重新-00 :ARG1 拍档; and :op2 须-01; 须-01 :ARG1 设计-01; 礼裙 :mod 毕业; 毕业 :mod? 晚会; 设计-01 :ARG2 作为-01; 材料 :topic 挑战; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1; 不足-01 :aspect state; have-91 :purpose 完成-01; have-91 :aspect state ... (18 more)
  you have, the gold does not: and :op1 有-00; 有-00; 有-00 :ARG0 设计师; 设计师 :topic 挑战; 有-00 :ARG1 时间; None :ARG1 时间; None; None :ARG2 None; None; None :quant 1; None :unit 天; None :mod 不足; 不足; 有-00 :aspect state ... (26 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1 ... (7 more)
  you have, the gold does not: 优胜者 :topic 挑战; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod 淘汰; 淘汰; 豁免权 :topic 挑战; 挑战 :mod 最后; 挑战 :quant 1; 挑战 :unit 个; 挑战 :mod 本季; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队 :quant 1; implicit-predicate :aspect state; 须-01 :ARG1 and; and; and :op1 为-01; 为-01; 为-01 :ARG0 museum; museum ... (59 more)
  you have, the gold does not: 须-01 :ARG1 队; 队 :quant 2; 队 :unit 名; 队 :mod 两人; 两人; 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 灵感; 以-00 :ARG1 灵感; 以-00; 以-00 :ARG2 美术馆; 美术馆 ... (3 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 200; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; have-91 :aspect state; have-91 :purpose 购买-01 ... (15 more)
  you have, the gold does not: and :op1 有-00; 有-00; 有-00 :ARG0 设计师; 有-00 :ARG1 预算; None :ARG1 预算; None; None :ARG2 None; None; None :quant 200; None :unit 美元; None :ARG2 None; None; None :quant 2; None :unit 天 ... (7 more)
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG1 and; and :op1 计算机; 计算机; 计算机 :mod 笔记本; 笔记本; 计算机 :quant 1; 计算机 :unit 部; 部; and :op2 monetary-quantity; monetary-quantity :value 10000; 美元
  you have, the gold does not: and :op1 获得-01; 获得-01 :ARG1 笔记本计算机; 笔记本计算机; 笔记本计算机 :quant 1; 笔记本计算机 :unit 部; and :op2 提供-01; monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; 挑战 :quant 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 起; 起 :op1 挑战; 挑战 :mod 本次; 本次; 助手 :topic 缝纫 ... (27 more)
  you have, the gold does not: and :op1 告知-01; 告知-01 :ARG1 进行-04; 挑战 :mod 所有; 进行-04 :mod 不会; 不会; 进行-04 :manner 形式; 形式; 形式 :mod 队制; 设计师 :quant 5; 设计师 :unit 位; 设计师 :mod 剩下; 剩下; 助手 :mod 缝纫; 设计师 :topic 挑战 ... (8 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计师; 设计-01 :ARG1 时装; 时装; 时装 :unit 套; 套; 时装 :quant 1; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志 ... (39 more)
  you have, the gold does not: empty
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and; and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "乔丹娜·布鲁斯特"; 穿-01 :ARG1 设计; 设计; 设计 :mod 优胜; 优胜; 穿-01 :aspect performance; and :op2 刊载-01 ... (15 more)
  you have, the gold does not: empty
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 前往-01; include-91 :ARG1 时尚之都; 前往-01 :companion 助手; 助手; 助手 :topic 缝纫; 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and :op1 汲取-01; and :op2 设计-01 ... (2 more)
  you have, the gold does not: and :op1 前往-01; 设计师 :part 本次; 本次; include-91 :ARG1 前往-01; 前往-01 :mod 分别; 分别; and :op2 汲取-01; and :op3 设计-01; 时装 :mod 定制
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; identity-91 :ARG2 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; 机会 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; ordinal-entity :unit 次; 次; 评审 :refer-number plural; and :op2 须-01; 须-01 ... (12 more)
  you have, the gold does not: 机会 :quant 2; 机会 :unit 次; 运用-01 :ARG2 生死战; 生死战 :mod 挑战; 运用-01 :mod 同样; and :op2 留-01; 留-01 :ARG1 纽约市; 纽约市; 留-01 :aspect performance; and :op3 找寻-01; and :op4 淘汰-01; 淘汰-01 :temporal 上场; 上场; 上场 :mod 挑战中 ... (1 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91; have-91 :ARG0 设计师; have-91 :ARG1 and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 1000; monetary-quantity :unit 美元; 美元; identity-91 :aspect state; and :op2 时间; identity-91 :ARG1 时间 ... (9 more)
  you have, the gold does not: and :op1 有-00; 有-00; 有-00 :ARG0 设计师; 有-00 :ARG1 预算; None :ARG1 预算; None; None :ARG2 None; None; None :quant 1000; None :unit 美元; None :ARG2 None; None; None :quant 2; None :unit 天 ... (4 more)
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: identity-91 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; ordinal-entity :unit 场; 评审 :refer-number plural; 设计师 :ARG1 晋身-00; 晋身-00 :aspect performance; 选出-01 :place 挑战; 挑战
  you have, the gold does not: identity-91 :ARG2 最后; 最后 :mod 场; 场 :quant 1; 场 :mod 季; 季; 晋身-00 :ARG1 设计师; 选出-01 :temporal 挑战; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 10000 ... (22 more)
  you have, the gold does not: 设计师 :mod 剩下; 剩下; 须-01 :ARG1 设计-01; 系列 :mod 秋装; 包含-01 :ARG1 系列; 设计-01 :ARG2 预算; None :ARG1 预算; None; None :ARG2 None; None; None :quant 10000; None :unit 美元; 设计-01 :temporal 内; temporal-quantity :unit 个月 ... (13 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列 ... (18 more)
  you have, the gold does not: 但-01; 但-01 :ARG1 鉴于-00; 鉴于-00; 鉴于-00 :ARG1 晋身-00; 人 :unit 位; 但-01 :ARG2 and; and :op1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 设计师 :quant 4; 设计师 :unit 位; 展示-01 :ARG1 款; 款 :quant 3; 款 :unit 款 ... (7 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 and; and :op1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 时间; 时间 :mod 剩下; 运用-01 :purpose 完成-01; 完成-01 :ARG1 工作; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and ... (30 more)
  you have, the gold does not: and :op1 完成-01; 设计师 :quant 3; 设计师 :unit 位; 完成-01 :ARG1 系列; 系列 :mod 时装周; 系列 :mod 最后; 系列 :topic 准备-01; 准备-01 :ARG1 工作; 完成-01 :temporal 剩下; 剩下 :mod? 时间; and :op2 试衣-00; 试衣-00; 试衣-00 :ARG0 设计师; 设计师 ... (19 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 评审 :refer-number plural; 冠军 :mod 本季; 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 选出-01 :temporal 最后; 最后
  you have, the gold does not: and :op1 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :poss 系列; 点出-01 :manner 透过-00; 透过-00; and :op2 选出-01; 冠军 :poss 季; 季; 季 :mod 本; 本
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 本集; 本集; identity-91 :ARG2 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; identity-91 :aspect state ... (11 more)
  you have, the gold does not: 设计师 :mod 所有; 第十一季-role :ARG1 设计师; 第十一季-role; 回顾-01 :accompanist 编辑; 高级 :mod 时尚; name :op1 "美丽"; name :op2 "佳人"
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 首播-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (document-creation-time :before 争取-01(s4)); (本季(s3) :same-entity 本季(s4)); (document-creation-time :before 得到-01(s5)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 价值-01(s5)) ... (377 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (首播-01(s1) :overlap show(s1)); (首播-01(s1) :overlap 有别-01(s2)); (and(s2) :overlap 季(s2)); (show(s1) :same-entity 季(s2)); (and(s3) :overlap 季(s3)); (author :full-affirmative 联同-00(s3)); (季(s2) :same-entity 季(s3)); (取代-01(s3) :same-event 取代-01(s3)); (争取-01(s4) :overlap 季(s4)); (争取-01(s4) :overlap 设计师(s4)); (季(s3) :same-entity 季(s4)); (得到-01(s5) :after 设计师(s5)); (author :full-affirmative 得到-01(s5)); (author :full-affirmative 获得-01(s5)); (magazine(s3) :same-entity magazine(s5)); (设计师(s5) :same-entity 模特儿(s6)); (来到-01(s7) :before 设计师(s7)); (设计师(s3) :same-entity 设计师(s7)); (完成-01(s9) :after 设计师(s9)); (author :full-affirmative 完成-01(s9)); (author :full-affirmative 获得-01(s9)); (完成-01(s11) :after 设计师(s11)); (author :full-affirmative 完成-01(s11)); (author :full-affirmative 须-01(s12)); (individual-person(s3) :same-entity 人(s12)); (完成-01(s13) :after 设计师(s13)); (author :full-affirmative 完成-01(s13)) ... (30 more)

## Practice document 3 (zh-t0013)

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
    :ARG0 (s1q / 地震
        :mod (s1x / 逆冲))
    :place (s1h / 近海
        :mod (s1c / county
            :name (s1n / name :op1 "台湾" :op2 "花莲" :op3 "县")))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod "上午" :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2r / 显示-01
    :ARG0 (s2z / 资料
        :source (s2gov / government-organization
            :name (s2gn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2b / 位于-01
            :ARG0 (s2zx / 震中)
            :ARG1 (s2a2 / and
                :op1 (s2la / angle-quantity :quant 23.77 :unit (s2du / 度) :mod (s2nb / 北纬))
                :op2 (s2lo / angle-quantity :quant 121.66 :unit (s2du2 / 度) :mod (s2db / 东经)))
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2m / 震级 :mod (s2li / 里氏) :possessor (s2eq / 地震 :mod (s2ot / 其)))
            :ARG1 (s2ml / numerical-quantity :quant 7.2 :unit (s2jj / 级) :mod (s2mlx / ML))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2dp / 深度 :possessor (s2src / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2qk / 千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :ARG0 s2gov
            :ARG1 (s2a3 / and
                :op1 (s2e1 / 地震 :mod (s2ax / 最大) :ARG1-of (s2ii / 烈度 :quant 6 :mod (s2qq / 强)))
                :op2 (s2e2 / 地震 :mod (s2mg / 麦加利))
                :op3 (s2dg / 度 :quant 8 :mod (s2vi / VIII) :part-of (s2tb / 表 :mod (s2tt / 烈度 :mod (s2mg2 / 地震)))))
            :place (s2vil / county
                :name (s2vn / name :op1 "花莲" :op2 "县" :op3 "秀林" :op4 "乡" :op5 "和平" :op6 "村"))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3r / region :name (s3rn / name :op1 "全" :op2 "台"))
    :ARG1 (s3w / 警报 :quant 2 :unit (s3dd / 则) :mod (s3gj / 国家) :mod (s3jj / 级))
    :temporal (s3p / 期间 :op1 (s3q2 / 地震))
    :temporal (s3a / and
        :op1 (s3t1 / date-entity :dayperiod "上午" :time "07:58:18")
        :op2 (s3t2 / date-entity :dayperiod "上午" :time "07:58:24"))
    :mod (s3g / 共)
    :mod (s3fb / 分别)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4f / 造成-01
        :ARG0 (s4q / 地震 :mod (s4g / 该) :mod (s4ci / 次))
        :ARG1 (s4a2 / and
            :op1 (s4l / 罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4sh / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4ld / 留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
            :op4 (s4sl / 失联-00 :ARG1 (s4p4 / 人 :quant 2) :aspect state))
        :place (s4reg / region :name (s4rn / name :op1 "全" :op2 "台"))
        :temporal (s4z / 截至
            :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
        :aspect performance)
    :op2 (s4or / or
        :op1 (s4dq / 倒塌-01
            :ARG0 (s4h / 房屋 :quant (s4mo / 多) :unit (s4dong / 栋))
            :aspect performance)
        :op2 (s4bd / 半倒-00 :ARG1 s4h :aspect performance))
    :op3 (s4sd / 受到-01
        :ARG0 (s4inf / 基建
            :example (s4ex / and
                :op1 (s4rd / 道路)
                :op2 (s4br / 桥梁)
                :op3 (s4lsl / 流水线 :mod (s4wsh / 维生))
                :op4 (s4xx / 学校)
                :op5 (s4dd / 等)))
        :ARG1 (s4dam / 损毁-01 :ARG1 s4inf :mod (s4bt / 不同) :aspect performance)
        :aspect performance)
    :op4 (s4hm / have-mod-91
        :ARG1 (s4zh / 灾情
            :mod (s4ee / 东部 :part-of (s4rg / region :name (s4tn / name :op1 "台湾"))))
        :ARG2 (s4yz / 严重 :degree intensifier)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5f / 停驶-00
        :ARG1 (s5a2 / and
            :op1 (s5tr / railway-line :name (s5tn / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5hr / 高铁)
            :op3 (s5sy2 / 系统 :mod (s5ge / 各) :mod (s5jy / 捷运)))
        :mod (s5yd / 一度)
        :mod (s5lm / 全面)
        :mod (s5ld / 另外)
        :reason (s5tm / 时
            :op1 (s5fa / 发生-01
                :ARG0 (s5q2 / 地震)
                :temporal (s5ap / 适逢-00
                    :ARG1 (s5sd / 时段 :mod (s5tqf / 高峰 :mod (s5tg / 通勤)))
                    :aspect state)
                :aspect performance))
        :aspect performance)
    :op2 (s5qi / 启动-01
        :ARG0 (s5b / 业者 :mod (s5kv / 客运) :quant (s5dj / 多家))
        :ARG1 (s5jb / 接驳 :mod (s5lsj / 临时)
            :purpose (s5sy / 疏运-00 :ARG1 (s5rc / 人潮 :mod (s5tg2 / 通勤))))
        :temporal (s5h / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6rd1 / road :name (s6rn1 / name :op1 "中横公路"))
        :op2 (s6rd2 / road :name (s6rn2 / name :op1 "苏花公路"))
        :op3 (s6rd3 / road :name (s6rn3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :cause (s6y / 影响-01
        :ARG0 (s6q / 地震)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG1 (s7rg / region :name (s7rn / name :op1 "台湾"))
        :ARG0 (s7q / 地震 :quant 7 :unit (s7ci / 次)
            :mod (s7gm / 规模
                :ARG1-of (s7d / 达到-01
                    :ARG1 (s7nq / numerical-quantity :quant 7.0 :mod (s7sh / 以上))
                    :aspect state)))
        :temporal (s7tb / 间
            :op1 (s7tq / temporal-quantity :quant 50 :unit (s7nn / 年) :mod (s7gq / 过去)))
        :mod (s7gn / 共)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7l / 地震 :mod (s7zj / 最近) :quant 1 :unit (s7ci2 / 次)
            :mod (s7z / 震级
                :ARG1-of (s7d2 / 达到-01
                    :ARG1 (s7nq2 / numerical-quantity :quant 7.0 :mod (s7sh2 / 以上))
                    :aspect state)))
        :ARG2 (s7e / earthquake
            :name (s7en / name :op1 "恒春" :op2 "地震")
            :temporal (s7yr / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴-01
        :ARG0 (s9f / person :name (s9fn / name :op1 "傅崐萁")
            :ARG1-of (have-org-role-91
                :ARG2 (s9lg / government-organization
                    :name (s9ln / name :op1 "花莲" :op2 "县" :op3 "立法"))
                :ARG3 (s9m / 委员))
            :ARG1-of (have-org-role-91
                :ARG2 (s9p / political-party
                    :name (s9pn / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9mb / 籍)))
        :ARG1 (s9st / 状况 :mod (s9zj / 灾情) :mod (s9zi / 自家))
        :medium (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9wq / 外宿-00
        :ARG0 s9f
        :companion (s9x / person :name (s9xn / name :op1 "徐榛蔚")
            :ARG1-of (have-rel-role-92 :ARG2 s9f :ARG3 (s9wf / 妻子) :ARG4 (s9hb / 丈夫))
            :ARG1-of (have-org-role-91
                :ARG2 (s9cn / county :name (s9cnn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9cz / 县长)))
        :mod (s9zi2 / 只好)
        :reason (s9ex / 散落-01
            :ARG0 (s9wp / 物品 :mod (s9wu / 屋中))
            :ARG1 (s9de / 地 :quant 1)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10pb / 批评-02
        :ARG0 (s10dw / 网友 :quant (s10dq / 大批))
        :ARG1 (s10o / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s10and / and
            :op1 (s10sh / 收礼-00 :ARG0 s10o :mod (s10sm / 手软) :aspect performance)
            :op2 (s10id / identity-91 :ARG1 s10o :ARG2 (s10mf / 民脂民膏) :mod (s10du / 都) :aspect state))
        :temporal (s10hh / 后
            :op1 (s10fb / 发布-01 :ARG1 (s10sp / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10yc / 移除-00
        :ARG0 (s10f / person :name (s10fn / name :op1 "傅崐萁"))
        :ARG1 s10sp
        :aspect performance)
    :op3 (s10bs / 表示-01
        :ARG0 s10f
        :temporal (s10sh2 / 时
            :op1 (s10js / 接受-01
                :ARG0 s10f
                :ARG1 (s10fw / 访问-01 :ARG0 (s10mt / 媒体) :ARG1 s10f :aspect performance)
                :temporal (s10d / date-entity :month 4 :day 6)
                :aspect performance))
        :topic (s10dy / 大灾 :mod (s10dn / 大难))
        :temporal (s10xl / 以来 :op1 (s10gu / 自古))
        :ARG1 (s10and2 / and
            :op1 (s10wx / 惜福-00 :ARG0 (s10wm / person :refer-person 1st :refer-number plural) :aspect state)
            :op2 (s10xz / 息灾-00 :ARG0 s10wm :condition s10wx :mod (s10cn / 才能) :aspect state)
            :op3 (s10zy / 造-01 :ARG0 s10wm :ARG1 (s10kk / 口业 :mod (s10rn / 任何)) :aspect state)
            :op4 (s10hz / 祸延-00 :ARG1 (s10zs / 子孙) :condition s10zy :mod (s10du2 / 都) :aspect state))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11yy / 议员 :quant 28 :unit (s11wei / 位)
        :example (s11ex / and
            :op1 (s11zw / person :name (s11zwn / name :op1 "张维倩")
                :ARG1-of (have-org-role-91
                    :ARG2 (s11dp / political-party
                        :name (s11dpn / name :op1 "民主" :op2 "进步" :op3 "党"))
                    :ARG3 (s11t / 总召 :mod (s11dt / 党团))))
            :op2 (s11dd / 等)))
    :ARG1 (s11a / and
        :op1 (s11j / 捐出-01
            :ARG0 s11yy
            :ARG1 (s11xz / 薪资 :quant 2000 :unit (s11yuan / 元))
            :mod (s11mr / 每)
            :aspect performance)
        :op2 (s11qq / 钱 :quant 5.6 :unit (s11wan / 万元) :mod (s11gg / 共)))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12j / 进行-01
        :ARG0 (s12a2 / and
            :op1 (s12zk / person :name (s12zkn / name :op1 "张启楷")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12pp / political-party
                        :name (s12ppn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (s12lw / 委员 :mod (s12lj / 立法))))
            :op2 (s12w / person :name (s12wn / name :op1 "王如意")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12gov / government-organization
                        :name (s12gn / name :op1 "国会" :op2 "办公室"))
                    :ARG3 (s12zr / 主任))))
        :ARG1 (s12d / 对比-01
            :ARG1 (s12hx / 捐-01
                :ARG0 (s12zz / 职员 :mod (s12qt / 全体)
                    :part-of (s12ks / 议会 :mod (s12kx / 金门县)))
                :ARG1 (s12sl / 所得
                    :mod (s12xz / 薪资
                        :temporal (s12tq / temporal-quantity :quant 1 :unit (s12ri / 日))))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s12c / 称-02
        :ARG0 s12w
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12je / 金额 :quant 5.6 :unit (s12wan / 万元))
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op3 (s12q / 质疑-01
        :ARG0 (s12pub / 公众 :mod (s12gu / 广))
        :ARG1 (s12fy / 发言 :possessor s12w)
        :ARG2 (s12id / identity-91
            :ARG1 s12fy
            :ARG2 (s12bx / 勒索 :mod (s12dg / 道德))
            :aspect state)
        :temporal (s12ah / 其后)
        :aspect performance)
    :op4 (s12y / 引用-01
        :ARG0 (s12nm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12k / person :name (s12kn / name :op1 "柯文哲")
                :ARG1-of (have-org-role-91
                    :ARG2 s12pp
                    :ARG3 (s12zx / 主席 :mod (s12dz / 党))))
            :mod (s12gw / 过往)
            :temporal (s12rz / 任内
                :op1 (s12cb / 市长 :mod (s12tbs / city :name (s12tbn / name :op1 "台北")))))
        :aspect performance)
    :op5 (s12pz / 批评-01
        :ARG0 s12nm
        :ARG1 (s12a3 / and
            :op1 (s12ds / 讨厌-01
                :ARG0 s12k
                :ARG1 (s12yy / 遇到-00
                    :ARG1 (s12zn / 灾难
                        :example (s12a4 / and :op1 (s12di / 地震) :op2 (s12dl / 等))))
                :mod (s12zk2 / 最)
                :aspect state)
            :op2 (s12jb / 捐-01
                :ARG0 (s12ren / 人)
                :ARG1 (s12xl / 薪水 :quant 1 :unit (s12ge / 个月))
                :aspect performance)
            :op3 (s12tw / 贪污-01 :ARG0 s12k :polarity - :mod (s12yh / 又) :aspect performance)
            :op4 (s12hv / have-91
                :ARG1 s12k
                :ARG2 (s12qian / 钱 :quant (s12duo / 多) :mod (s12na / 那么))
                :mod (s12zz3 / 怎么)
                :aspect state))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / person :name (s13zn / name :op1 "张启楷"))
    :ARG1 (s13a / and
        :op1 (s13j / 捐-01
            :ARG0 (s13r / 人 :mod (s13mg / 每个))
            :ARG1 (s13qq / 钱 :quant (s13dd / 多少))
            :temporal (s13tt / 节骨眼 :mod (s13gx / 这) :mod (s13jj / 救灾))
            :aspect performance)
        :op2 (s13id / identity-91
            :ARG1 s13j
            :ARG2 (s13xy / 心意 :quant 1 :unit (s13fen / 份))
            :mod (s13du / 都)
            :aspect state)
        :op3 (s13wt / 问题 :mod (s13dq / 多少) :polarity -)
        :op4 (s13y / 一心-01
            :ARG0 (s13tw / person :refer-person incl :refer-number plural
                :mod (s13tn / region :name (s13tnn / name :op1 "台湾"))
                :mod (s13dk / 大家))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((root :contained s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s1f)
               (s3t1 :overlap s3f)
               (s3t2 :overlap s3f)
               (document-creation-time :before s3f)
               (document-creation-time :before s2r)
               (s2b :overlap s2r)
               (s2d :overlap s2r)
               (s2i :overlap s2r)
               (s2ob :overlap s2r)
               (document-creation-time :before s4f)
               (root :contained s4d)
               (s4l :overlap s4f)
               (s4sh :overlap s4f)
               (s4ld :overlap s4f)
               (s4sl :overlap s4f)
               (s4dq :overlap s4f)
               (s4bd :overlap s4f)
               (s4sd :overlap s4f)
               (s4dam :overlap s4f)
               (s4hm :overlap s4f)
               (document-creation-time :before s5f)
               (s5fa :overlap s5f)
               (s5ap :overlap s5f)
               (s5qi :after s5f)
               (s5sy :overlap s5qi)
               (document-creation-time :before s6c)
               (s6y :before s6c)
               (document-creation-time :before s7f)
               (s7i :overlap s7f)
               (s7d :overlap s7f)
               (s7d2 :overlap s7f)
               (root :contained s7yr)
               (document-creation-time :before s9t)
               (s9d :overlap s9t)
               (s9wq :overlap s9t)
               (s9ex :before s9wq)
               (document-creation-time :before s10bs)
               (s10fb :before s10pb)
               (s10pb :before s10yc)
               (s10yc :before s10js)
               (s10js :before s10bs)
               (s10fw :overlap s10js)
               (s10d :overlap s10js)
               (s10sh :overlap s10pb)
               (s10id :overlap s10bs)
               (s10wx :overlap s10bs)
               (s10xz :overlap s10bs)
               (s10zy :overlap s10bs)
               (s10hz :overlap s10bs)
               (document-creation-time :before s11x)
               (s11j :overlap s11x)
               (s11d :overlap s11x)
               (document-creation-time :before s12j)
               (s12d :overlap s12j)
               (s12hx :overlap s12d)
               (s12c :overlap s12j)
               (s12l :overlap s12c)
               (s12q :after s12c)
               (s12id :overlap s12q)
               (s12y :after s12q)
               (s12pz :overlap s12y)
               (s12ds :overlap s12pz)
               (s12yy :overlap s12pz)
               (s12jb :overlap s12pz)
               (s12tw :overlap s12pz)
               (s12hv :overlap s12pz)
               (document-creation-time :before s13c)
               (s13j :overlap s13c)
               (s13id :overlap s13c)
               (s13y :overlap s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2r)
            (author :full-affirmative s2b)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2ob)
            (author :full-affirmative s3f)
            (author :full-affirmative s4f)
            (author :full-affirmative s4l)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4ld)
            (author :full-affirmative s4sl)
            (author :full-affirmative s4dq)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4sd)
            (author :full-affirmative s4dam)
            (author :full-affirmative s4hm)
            (author :full-affirmative s5f)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5ap)
            (author :full-affirmative s5qi)
            (author :full-affirmative s5sy)
            (author :full-affirmative s6c)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s7d2)
            (author :full-affirmative s9t)
            (author :full-affirmative s9wq)
            (author :full-affirmative s9ex)
            (author :full-affirmative s10pb)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10id)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10yc)
            (author :full-affirmative s10bs)
            (author :full-affirmative s10js)
            (author :full-affirmative s10fw)
            (author :full-affirmative s10wx)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10zy)
            (author :full-affirmative s10hz)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s12j)
            (author :full-affirmative s12d)
            (author :full-affirmative s12hx)
            (author :full-affirmative s12c)
            (author :full-affirmative s12l)
            (author :full-affirmative s12q)
            (author :full-affirmative s12id)
            (author :full-affirmative s12y)
            (author :full-affirmative s12pz)
            (author :full-affirmative s12ds)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12jb)
            (author :full-negative s12tw)
            (author :full-affirmative s12hv)
            (author :full-affirmative s13c)
            (author :full-affirmative s13j)
            (author :full-affirmative s13id)
            (author :full-affirmative s13y))
    :coref ((s1q :same-event s2eq)
            (s1q :same-event s3q2)
            (s1q :same-event s4q)
            (s1q :same-event s5q2)
            (s1q :same-event s6q)
            (s1c :same-entity s9cn)
            (s9f :same-entity s10f)
            (s9f :same-entity s10o)
            (s12zk :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG1 (s1q / 地震
        :mod (s1rl / 逆冲))
    :place (s1j / 近海
        :mod (s1c / county
            :name (s1n / name :op1 "台湾" :op2 "花莲" :op3 "县")))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod 上午 :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2d / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2o / 观测)
        :possessor (s2g / government-organization
            :name (s2gn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2p / 位于-01
            :ARG0 (s2e / 震中)
            :ARG1 (s2l / and
                :op1 (s2la / 北纬 :quant 23.77 :unit 度)
                :op2 (s2lb / 东经 :quant 121.66 :unit 度))
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2m / 震级
                :mod (s2ls / 里氏)
                :possessor (s2q / 地震 :mod (s2qi / 其)))
            :ARG1 (s2mag / seismic-quantity :quant 7.2 :scale (s2ml / ML))
            :aspect performance)
        :op3 (s2id / identity-91
            :ARG1 (s2dp / 深度 :mod (s2fs / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit 千米)
            :aspect state)
        :op4 (s2ob / 观测-01
            :ARG0 s2g
            :ARG1 (s2io / and
                :op1 (s2i1 / 地震
                    :mod (s2i1a / 烈度
                        :quant 6
                        :mod (s2i1c / 强)
                        :mod (s2i1b / 最大)))
                :op2 (s2i2 / 烈度
                    :quant 8
                    :unit 度
                    :mod (s2mc / 麦加利)
                    :mod (s2vm / VIII)))
            :place (s2c / county
                :name (s2cn / name :op1 "花莲" :op2 "县" :op3 "秀林" :op4 "乡" :op5 "和平" :op6 "村"))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3f / 发布-01
        :ARG0 (s3t / region :name (s3tn / name :op1 "全" :op2 "台"))
        :ARG1 (s3w / 警报 :quant 2 :unit 则 :mod (s3g / 国家) :mod (s3j / 级))
        :temporal (s3q / 期间 :op1 (s3e / 地震))
        :mod (s3gg / 共)
        :aspect performance)
    :op2 (s3id / identity-91
        :ARG1 s3w
        :ARG2 (s3dt / and
            :op1 (s3d1 / date-entity :dayperiod 上午 :time "07:58:18")
            :op2 (s3d2 / date-entity :time "07:58:24"))
        :mod (s3fb / 分别)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4q / 地震 :mod (s4qz / 该))
        :place (s4reg / region :name (s4rn / name :op1 "全" :op2 "台"))
        :ARG1 (s4l / and
            :op1 (s4r1 / 罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4r2 / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4r3 / 留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
            :op4 (s4r4 / 失联-00 :ARG0 (s4p4 / 人 :quant 2) :aspect performance))
        :temporal (s4ti / 截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
        :aspect performance)
    :op2 (s4or / or
        :op1 (s4bb / 倒塌-01
            :ARG0 (s4h / 房屋 :quant 多 :unit 栋)
            :mod (s4ly / 另有)
            :aspect performance)
        :op2 (s4bb2 / 倒-01
            :ARG1 s4h
            :mod (s4bn / 半)
            :aspect performance))
    :op3 (s4rd / 受到-01
        :ARG0 (s4inf / 基建
            :quant 许多
            :example (and
                :op1 (s4dao / 道路)
                :op2 (s4qiao / 桥梁)
                :op3 (s4lsx / 流水线 :mod (s4wsh / 维生))
                :op4 (s4xx / 学校)
                :op5 (s4dd / 等)))
        :ARG1 (s4dam / 损毁 :mod (s4dg / 程度 :mod (s4bt / 不同)))
        :aspect performance)
    :op4 (s4hm / have-mod-91
        :ARG1 (s4cz / 灾情
            :place (s4tw / region :name (s4twn / name :op1 "台湾" :op2 "东部")))
        :ARG2 (s4yz / 严重 :degree intensifier)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :mod (s5lw / 另外)
    :op1 (s5t / 停驶-00
        :ARG1 (s5rr / and
            :op1 (s5rl / railway-line :name (s5rn / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5hs / 高铁)
            :op3 (s5sy / 系统 :mod (s5jy / 捷运) :mod (s5ge / 各)))
        :mod (s5yd / 一度)
        :mod (s5qm / 全面)
        :reason (s5ap / 适逢-01
            :ARG0 (s5sh / 发生-01 :ARG1 (s5eq / 地震))
            :ARG1 (s5ps / 时段 :mod (s5tp / 高峰) :mod (s5tc / 通勤)))
        :aspect performance)
    :op2 (s5a / 启动-01
        :ARG0 (s5b / 业者 :mod (s5ky / 客运) :quant 多 :unit 家)
        :ARG1 (s5and / and
            :op1 (s5jj / 接驳-01
                :ARG0 s5b
                :mod (s5lt / 临时)
                :ARG1 (s5pc / 人潮 :mod (s5tc2 / 通勤)))
            :op2 (s5ss / 疏运-00 :ARG0 s5b :ARG1 s5pc))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6and / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :cause (s6y / 影响-01 :ARG0 (s6q / 地震))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7fa / 发生-01
        :ARG1 (s7eq / 地震
            :quant 7
            :unit 次
            :ARG1-of (s7dc / 达到-01
                :ARG0 (s7gm / 规模)
                :ARG1 (s7mg / seismic-quantity :quant (s7al / at-least :op1 7.0))
                :aspect performance))
        :place (s7tw / region :name (s7twn / name :op1 "台湾"))
        :temporal (s7jian / 间
            :mod (s7gq / 过去)
            :op1 (s7yr / temporal-quantity :quant 50 :unit 年))
        :mod (s7gong / 共)
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7eq2 / 地震
            :mod (s7zj / 最近)
            :quant 1
            :unit 次
            :ARG1-of (s7dc2 / 达到-01
                :ARG0 (s7lv / 震级)
                :ARG1 (s7mg2 / seismic-quantity :quant (s7al2 / at-least :op1 7.0))
                :aspect performance))
        :ARG2 (s7e2 / earthquake
            :name (s7nn / name :op1 "恒春" :op2 "地震")
            :temporal (s7d2 / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9cs / consecutive
    :op1 (s9e / 贴出-01
        :ARG0 (s9p / person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9h / have-org-role-91
                :ARG2 (s9lg / government-organization :name (s9ln / name :op1 "立法院"))
                :ARG3 (s9wy / 委员
                    :mod (s9lw / 立法)
                    :mod (s9cty / county :name (s9cn / name :op1 "花莲" :op2 "县"))))
            :ARG1-of (s9bl / belong-91
                :ARG2 (s9pp / political-party :name (s9pn / name :op1 "中国" :op2 "国民党"))))
        :ARG1 (s9zk / 状况 :mod (s9zq / 灾情) :mod (s9zj / 自家))
        :ARG2 (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9ws / 外宿-00
        :ARG0 s9p
        :reason (s9sl / 散落-01
            :ARG0 (s9wp / 物品 :place (s9wu / 中 :op1 (s9wy2 / 屋)))
            :ARG1 (s9dy / 地 :quant 1)
            :aspect performance)
        :mod (s9zh / 只好)
        :companion (s9xw / person
            :name (s9xwn / name :op1 "徐榛蔚")
            :ARG1-of (s9oc / have-org-role-91
                :ARG2 (s9cc / county :name (s9ccn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9cz / 县长))
            :ARG1-of (s9rel / have-rel-role-91
                :ARG2 s9p
                :ARG4 (s9qi / 妻子)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10b / 遭-01
        :ARG0 (s10v / 视频
            :temporal (s10h / 后
                :op1 (s10fb / 发布-01 :ARG1 s10v :aspect performance)))
        :ARG1 (s10cr / 批评-02
            :ARG0 (s10w / 网友 :mod (s10dp / 大批))
            :ARG1 (s10p / person :name (s10n / name :op1 "傅崐萁"))
            :ARG2 (s10ct / and
                :op1 (s10ia / 收-08 :ARG0 s10p :ARG1 (s10lj / 礼) :aspect performance)
                :op2 (s10ib / identity-91
                    :ARG1 (s10all / thing)
                    :ARG2 (s10mm / 民脂民膏)
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s10rm / 移除-00 :ARG0 s10p :ARG1 s10v :aspect performance)
    :op3 (s10ac / 接受-01
        :ARG0 s10p
        :ARG1 (s10fv / 访问-01 :ARG0 (s10md / 媒体) :ARG1 s10p :aspect performance)
        :temporal (s10dd / date-entity :day 6)
        :aspect performance)
    :op4 (s10sa / 表示-01
        :ARG0 s10p
        :ARG1 (s10q / and
            :op1 (s10xf / 惜福-00
                :ARG0 (s10we / person :refer-person 1st :refer-number plural)
                :temporal (s10tm / 以来 :op1 (s10zj / 自古))
                :aspect state)
            :op2 (s10xz / 息灾-00 :cause s10xf :aspect state)
            :op3 (s10zo / 造-01
                :ARG0 s10we
                :ARG1 (s10kh / 口业 :mod (s10rn / 任何))
                :aspect performance)
            :op4 (s10hy / 祸延-00
                :ARG0 s10kh
                :ARG1 (s10zi / 子孙)
                :mod (s10dou / 都)
                :aspect habitual))
        :temporal s10dd
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11yl / 议员
        :quant 28
        :unit 位
        :part-of (s11ly / government-organization
            :name (s11lyn / name :op1 "新北市" :op2 "议会"))
        :example (and
            :op1 (s11p / person
                :name (s11n / name :op1 "张维倩")
                :ARG1-of (s11h / have-org-role-91
                    :ARG2 (s11pp / political-party
                        :name (s11pn / name :op1 "民主" :op2 "进步" :op3 "党"))
                    :ARG3 (s11zz / 总召 :mod (s11zt / 党团))))
            :op2 (s11dd / 等)))
    :ARG1 (s11and / and
        :op1 (s11dn / 捐出-01
            :ARG0 s11yl
            :ARG1 (s11sl / 薪资 :quant 2000 :unit 元)
            :mod (s11mei / 每)
            :aspect performance)
        :op2 (s11tt / monetary-quantity :quant 5.6 :unit 万元 :mod (s11gg / 共)))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12a / 进行-01
        :ARG0 (s12w / person
            :name (s12wn / name :op1 "王如意")
            :ARG1-of (s12h1 / have-org-role-91
                :ARG2 (s12ogo / organization
                    :name (s12ogn / name :op1 "国会" :op2 "办公室")
                    :possessor (s12z / person
                        :name (s12zn / name :op1 "张启楷")
                        :ARG1-of (s12h2 / have-org-role-91
                            :ARG2 (s12tp / political-party
                                :name (s12tpn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 委员 :mod (s12lp / 立法)))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12c / 对比-01
            :ARG1 (s12d / 捐-01
                :ARG0 (s12g / 职员
                    :mod (s12qt / 全体)
                    :possessor (s12jm / government-organization
                        :name (s12jmn / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12sx / 薪资 :quant 1 :unit 日 :mod (s12sd / 所得))
                :aspect performance)
            :aspect performance)
        :mod (s12ze / 则)
        :aspect performance)
    :op2 (s12b / 称-02
        :ARG0 s12w
        :ARG1 (s12q / 离谱-01
            :ARG0 (s12jj / 金额 :quant 5.6 :unit 万元)
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op3 (s12e / 质疑-01
        :ARG0 (s12pub / 公众)
        :ARG1 (s12id / identity-91
            :ARG1 (s12fy / 发言 :possessor s12w)
            :ARG2 (s12bl / 勒索 :mod (s12dd2 / 道德))
            :aspect state)
        :temporal (s12qy / 其后)
        :mod (s12gq / 广)
        :aspect performance)
    :op4 (s12y / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12jk / person
                :name (s12jkn / name :op1 "柯文哲")
                :ARG1-of (s12h3 / have-org-role-91
                    :ARG2 s12tp
                    :ARG3 (s12zx / 主席)))
            :mod (s12gg / 过往)
            :temporal (s12rn / 任内
                :op1 (s12tcm / 市长 :mod (s12tb / city :name (s12tbn / name :op1 "台北市"))))
            :ARG1-of (identity-91 :ARG2 (s12qq / 讨厌-01
                :ARG0 s12jk
                :mod (s12zm / 最)
                :ARG1 (s12ev / 遇到-01
                    :ARG1 (s12zh / 灾难 :example (and :op1 (地震) :op2 (s12dd3 / 等)))
                    :aspect performance)
                :aspect state)))
        :purpose (s12pk / 批评-01 :ARG0 s12wm :ARG1 s12yl :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13sh / 称-02
    :ARG0 (s13z / person
        :name (s13zn / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :temporal (s13jg / 节骨眼 :mod (s13jj / 救灾) :mod (s13zh / 这))
    :ARG1 (s13and / and
        :op1 (s13id / identity-91
            :ARG1 (s13jq / 捐-01
                :ARG0 (s13r / 人 :mod (s13m / 每个))
                :ARG1 (s13dx / 多少)
                :aspect performance)
            :ARG2 (s13xy / 心意 :quant 1 :unit 份)
            :mod (s13dou / 都)
            :aspect state)
        :op2 (s13pb / identity-91
            :ARG1 (s13wt / 问题 :mod (s13dm / 多少) :polarity -)
            :aspect state)
        :op3 (s13yx / 一心-00
            :ARG0 (s13we / person
                :refer-person incl
                :refer-number plural
                :mod (s13tw / 人 :mod (s13twn / region :name (s13twnn / name :op1 "台湾"))))
            :mod (s13bg / 不管)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (document-creation-time :before s2d)
               (document-creation-time :before s3f)
               (document-creation-time :before s4c)
               (document-creation-time :before s5t)
               (document-creation-time :before s6f)
               (document-creation-time :before s7fa)
               (document-creation-time :before s9e)
               (document-creation-time :before s10b)
               (document-creation-time :before s11a)
               (document-creation-time :before s12a)
               (document-creation-time :before s13sh)
               (root :contained s1d)
               (root :contained s4d)
               (root :contained s7d2)
               (s1d :overlap s1f)
               (s2d :overlap s2p)
               (s2d :overlap s2r)
               (s2d :overlap s2ob)
               (s3d1 :overlap s3f)
               (s3d2 :overlap s3f)
               (s3e :overlap s3f)
               (s4d :overlap s4c)
               (s4c :overlap s4r1)
               (s4c :overlap s4r2)
               (s4c :overlap s4r3)
               (s4c :overlap s4r4)
               (s4c :overlap s4bb)
               (s4c :overlap s4rd)
               (s4c :overlap s4hm)
               (s5t :overlap s5ap)
               (s5sh :before s5ap)
               (s5a :after s5t)
               (s5jj :overlap s5a)
               (s5ss :overlap s5a)
               (s6y :before s6f)
               (s7dc :overlap s7fa)
               (s7jian :overlap s7fa)
               (s9d :overlap s9e)
               (s9sl :before s9ws)
               (s9ws :after s9e)
               (s10fb :before s10b)
               (s10cr :overlap s10b)
               (s10rm :after s10b)
               (s10dd :overlap s10ac)
               (s10fv :overlap s10ac)
               (s10sa :overlap s10ac)
               (s10xf :overlap s10sa)
               (s11d :overlap s11a)
               (s11dn :overlap s11a)
               (s12qy :overlap s12e)
               (s12b :after s12a)
               (s12e :overlap s12a)
               (s12y :after s12b)
               (s13jq :overlap s13sh))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2d)
            (author :full-affirmative s2p)
            (author :full-affirmative s2r)
            (author :full-affirmative s2id)
            (author :full-affirmative s2ob)
            (author :full-affirmative s3f)
            (author :full-affirmative s3id)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r1)
            (author :full-affirmative s4r2)
            (author :full-affirmative s4r3)
            (author :full-affirmative s4r4)
            (author :full-affirmative s4bb)
            (author :full-affirmative s4bb2)
            (author :full-affirmative s4rd)
            (author :full-affirmative s4hm)
            (author :full-affirmative s5t)
            (author :full-affirmative s5ap)
            (author :full-affirmative s5sh)
            (author :full-affirmative s5a)
            (author :full-affirmative s5jj)
            (author :full-affirmative s5ss)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7fa)
            (author :full-affirmative s7dc)
            (author :full-affirmative s7id)
            (author :full-affirmative s7dc2)
            (author :full-affirmative s9e)
            (author :full-affirmative s9ws)
            (author :full-affirmative s9sl)
            (author :full-affirmative s10b)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10cr)
            (author :full-affirmative s10ia)
            (author :full-affirmative s10ib)
            (author :full-affirmative s10rm)
            (author :full-affirmative s10ac)
            (author :full-affirmative s10fv)
            (author :full-affirmative s10sa)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10zo)
            (author :full-affirmative s10hy)
            (author :full-affirmative s11a)
            (author :full-affirmative s11dn)
            (author :full-affirmative s11tt)
            (author :full-affirmative s12a)
            (author :full-affirmative s12c)
            (author :full-affirmative s12d)
            (author :full-affirmative s12b)
            (author :full-affirmative s12q)
            (author :full-affirmative s12e)
            (author :full-affirmative s12id)
            (author :full-affirmative s12y)
            (author :full-affirmative s12pk)
            (author :full-affirmative s12qq)
            (author :full-affirmative s13sh)
            (author :full-affirmative s13jq)
            (author :full-affirmative s13id)
            (author :full-affirmative s13pb)
            (author :full-affirmative s13yx))
    :coref ((s1q :same-event s2q)
            (s1q :same-event s3e)
            (s1q :same-event s4q)
            (s1q :same-event s5eq)
            (s1q :same-event s6q)
            (s1c :same-entity s2c)
            (s9cc :same-entity s1c)
            (s9p :same-entity s10p)
            (s12z :same-entity s13z)
            (s2c :subset-of s1c))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 近海 :mod county; 发生-01 :temporal date-entity; date-entity :dayperiod "上午"; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (44 more)
  you have, the gold does not: 资料 :source government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 angle-quantity; angle-quantity; angle-quantity :quant 23.77; angle-quantity :unit 度; angle-quantity :mod 北纬; 北纬; and :op2 angle-quantity; angle-quantity; angle-quantity :quant 121.66 ... (38 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 警报 :mod 国家; 国家; 警报 :mod 级; 级; 发布-01 :temporal and; date-entity :dayperiod "上午"; date-entity :time "07:58:18"; date-entity :dayperiod "上午"; date-entity :time "07:58:24"; 发布-01 :mod 共; 共; 发布-01 :mod 分别; 分别
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01; 半倒-01 :ARG1 房屋; 半倒-01 :aspect performance ... (16 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :mod 次; 次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op4 失联-00; 失联-00; 失联-00 :ARG1 人; 失联-00 :aspect state; 造成-01 :place region; date-entity :time "11:45"; and :op2 or ... (30 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance ... (12 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; 停驶-00 :mod 一度; 停驶-00 :mod 全面; 停驶-00 :mod 另外; 另外; 停驶-00 :reason 时; 发生-01 :temporal 适逢-00; 适逢-00; 适逢-00 :ARG1 时段; 适逢-00 :aspect state; 发生-01 :aspect performance ... (9 more)
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; 发生-01 :temporal 过去50年间; 过去50年间; 1; 地震 :mod seismic-quantity ... (3 more)
  you have, the gold does not: 发生-01 :ARG1 region; 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :mod 规模; 规模; 达到-01 :ARG1 规模; 达到-01; 达到-01 :ARG1 numerical-quantity; numerical-quantity; numerical-quantity :quant 7.0; numerical-quantity :mod 以上; 达到-01 :aspect state; 发生-01 :temporal 间; 间 ... (19 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法 ... (32 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :ARG0 person; person; person :name name; None :ARG1 person; None; None :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "县"; name :op3 "立法"; None :ARG3 委员; None :ARG1 person ... (42 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 收礼-01 :aspect performance ... (42 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 individual-person; individual-person :refer-number singular; 批评-02 :ARG2 and; and :op1 收礼-00; 收礼-00; 收礼-00 :ARG0 individual-person; 收礼-00 :mod 手软; 收礼-00 :aspect performance; identity-91 :ARG1 individual-person ... (41 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name; name :op1 "议会"; political-organization :possessor city; city; city :name name ... (12 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example and; and; and :op1 person; None :ARG1 person; None; None :ARG2 political-party; None :ARG3 总召; 总召 :mod 党团; and :op2 等; 等; 宣布-01 :ARG1 and; and ... (15 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person ... (72 more)
  you have, the gold does not: and :op1 进行-01; 进行-01 :ARG0 and; and :op1 person; None :ARG1 person; None; None :ARG2 political-party; political-party; political-party :name name; None :ARG3 委员; 委员; 委员 :mod 立法; 立法; None :ARG1 person; None :ARG2 government-organization ... (86 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: person :mod 本人; 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91 ... (10 more)
  you have, the gold does not: and :op1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 钱; 钱; 钱 :quant 多少; 节骨眼 :mod 这; 这; 节骨眼 :mod 救灾; 捐-01 :aspect performance; and :op2 identity-91; identity-91 ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 停驶-01(s5)) ... (61 more)
  you have, the gold does not: (root :contained date-entity(s1)); (位于-01(s2) :overlap 显示-01(s2)); (达到-01(s2) :overlap 显示-01(s2)); (identity-91(s2) :overlap 显示-01(s2)); (观测-01(s2) :overlap 显示-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (date-entity(s3) :overlap 发布-01(s3)); (date-entity(s3) :overlap 发布-01(s3)); (document-creation-time :before 发布-01(s3)); (地震(s1) :same-event 地震(s3)); (root :contained date-entity(s4)); (罹难-01(s4) :overlap 造成-01(s4)); (受伤-01(s4) :overlap 造成-01(s4)); (留置-01(s4) :overlap 造成-01(s4)); (失联-00(s4) :overlap 造成-01(s4)); (倒塌-01(s4) :overlap 造成-01(s4)); (半倒-00(s4) :overlap 造成-01(s4)); (受到-01(s4) :overlap 造成-01(s4)); (损毁-01(s4) :overlap 造成-01(s4)); (have-mod-91(s4) :overlap 造成-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)); (author :full-affirmative 受到-01(s4)); (author :full-affirmative have-mod-91(s4)); (地震(s1) :same-event 地震(s4)) ... (77 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 近海 :mod county; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; 度; location :quant 23.77; and :op2 location ... (47 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (26 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 则; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: and :op1 发布-01; 警报 :mod 国家; 国家; 警报 :mod 级; 级; 发布-01 :mod 共; 共; and :op2 identity-91; identity-91; identity-91 :ARG1 警报; identity-91 :ARG2 and; and; date-entity :dayperiod 上午; date-entity :time "07:58:18" ... (4 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; and :op2 受伤-01; 受伤-01 :ARG1 人; and :op3 留置-01; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and ... (28 more)
  you have, the gold does not: s4and; s4and :op1 造成-01; 地震 :mod 该; 该; 造成-01 :place region; 造成-01 :ARG1 s4and; s4and; s4and :op1 罹难-01; 罹难-01 :ARG0 人; s4and :op2 受伤-01; 受伤-01 :ARG0 人; s4and :op3 留置-01; s4and :op4 失联-00; 失联-00 ... (42 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 业者 :quant 多家; 多家; and; 接驳-01 :aspect performance; and :op2 疏运; 疏运; 疏运 :ARG1 人潮 ... (12 more)
  you have, the gold does not: consecutive; consecutive :mod 另外; 另外; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; 停驶-00 :mod 一度; 停驶-00 :mod 全面; 停驶-00 :reason 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :ARG1 地震; 时段 :mod 通勤; 停驶-00 :aspect performance; consecutive :op2 启动-01 ... (8 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 影响-01 :aspect performance
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 地震 :mod seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7; 发生-01 :temporal 过去50年间; 过去50年间; 次; 1; 地震 :mod seismic-quantity ... (3 more)
  you have, the gold does not: 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 seismic-quantity; seismic-quantity :quant at-least; at-least; at-least :op1 7.0; 达到-01 :aspect performance; 发生-01 :temporal 间; 间; 间 :mod 过去; 过去 ... (16 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; have-org-role-91 :aspect state; 贴出-01 :place platform ... (21 more)
  you have, the gold does not: consecutive; consecutive :op1 贴出-01; 贴出-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "立法院"; have-org-role-91 :ARG3 委员; 委员 :mod county; name :op2 "县"; belong-91 :ARG1 person ... (37 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到 ... (51 more)
  you have, the gold does not: consecutive :op1 遭-01; 遭-01; 遭-01 :ARG0 视频; 视频 :temporal 后; 遭-01 :ARG1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :mod 大批; 大批; 批评-02 :ARG1 person; 批评-02 :ARG2 and; and :op1 收-08; 收-08; 收-08 :ARG0 person ... (41 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name ... (9 more)
  you have, the gold does not: 议员 :unit 位; government-organization :part 议员; government-organization; government-organization :name name; name :op2 "议会"; 议员 :example None; None; None :op1 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 political-party; have-org-role-91 :ARG3 总召; 总召 :mod 党团; None :op2 等 ... (15 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and; and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person ... (79 more)
  you have, the gold does not: s12and; s12and :op1 进行-01; 进行-01 :ARG0 person; have-org-role-91 :ARG2 organization; organization; organization :name name; organization :possessor person; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 委员; 委员; 委员 :mod 立法 ... (63 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 份; 是-01 :aspect state; and :op2 have-91; have-91 ... (5 more)
  you have, the gold does not: 称-02 :temporal 节骨眼; 节骨眼 :mod 救灾; 节骨眼 :mod 这; 这; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :aspect performance; identity-91 :ARG2 心意; identity-91 :mod 都 ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (author :full-affirmative 损毁-01(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)) ... (59 more)
  you have, the gold does not: (root :contained date-entity(s1)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (county(s1) :same-entity county(s2)); (county(s2) :subset-of county(s1)); (document-creation-time :before 发布-01(s3)); (date-entity(s3) :overlap 发布-01(s3)); (date-entity(s3) :overlap 发布-01(s3)); (地震(s3) :overlap 发布-01(s3)); (author :full-affirmative identity-91(s3)); (地震(s1) :same-event 地震(s3)); (root :contained date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 受到-01(s4)); (造成-01(s4) :overlap have-mod-91(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 倒-01(s4)); (author :full-affirmative 受到-01(s4)) ... (59 more)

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
