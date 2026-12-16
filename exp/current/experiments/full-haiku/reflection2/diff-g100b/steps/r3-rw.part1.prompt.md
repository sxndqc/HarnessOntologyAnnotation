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
- Every node, without exception, is `(variable / concept)`. This is still the biggest error in every run.
  - It covers `and`, `or`, `consecutive`, `identity-91`, `have-91`, quantities and `name` nodes.
  - It covers every bare word, wherever it sits:
    - `:mod (s1x5 / 同性)`
    - `:ARG3 (s1x18 / 教宗)` inside have-org-role-91
    - `:op1 (s2x16 / 男 :quant (s2x17 / 一))`
    - `:ARG2 (s13x2 / 罪)`
    - `:temporal (s9x9 / 事先)`
    - `:ARG1 (s7x4 / 婚姻)`
    - `:op2 (s11x12 / 人民)`
  - A node written without a variable (`(and :op1 男 :op2 女)`, `:mod 同性`, `:ARG3 教宗`, `(考究 :mod 道德)`, `(情况 :mod 某些)`) counts as wrong in every one of its relations. Before you output, check every `:role` line: what follows must be `(var / …)`, a variable already defined, a quoted string, a number, or `-`/`+`.
  - A node used again in the same sentence is its variable alone, and that variable must be defined in that sentence. When the same noun is repeated (所有 人 … 所有 人), use one node and re-enter it.
  - Document-level triples may only use variables defined in the graphs. Never use a sentence number like `s21` or a concept name.
- Each sentence gets exactly ONE rooted graph, with no second top-level graph and no empty graph. Never stop early: the last sentences count as much as the first. Close every `(`.
  - If one line holds two sentences (…。虽然…), use one root with `:snt1`/`:snt2` (`multi-sentence`).
- Put `:aspect` on every event in the graph. Never put `:modal-strength` in the graph. Give modality at document level instead:
  - `(author :full-affirmative X)` for EVERY event, including events in relative clauses, purposes and `identity-91`/`have-91` nodes, not just the main one.
  - `:full-negative` for an event with `:polarity -`.
  - 可/可以 (may/can) on the permitted event (批准 神父 可以 祝福 …): gold gave the event `full-affirmative`, not neutral.
  - Never give a modal triple to a root `and`/`consecutive`, a person, a name or another non-event.
- Use only roles from the spec. The following have all been written and are all wrong:
  - `:location`: use `:place`.
  - `:poss`: use `:possessor`.
  - `:conj`, `:publication`, `:consecutive-cause`, `:ARGM-ADV`, `:tool`, `:destination`, `:benefactive`, `:audience`.
  - `:time` outside date-entity.
  - Anything ending in `?`, and `...`.
- Time values:
  - Write the clock time as one quoted string in `:time`. The gold has used `"07:58:09"` and `"7h58m09s"`.
  - 上午 → `:dayperiod 上午` or `:mod 上午` on the event.
- Concepts are the Chinese tokens as written: 后, 之前, 从小, 多次, 孩子, 美元, 天, 妻子, 年, 地震, 人们, 只能, 可能.
  - Never translate them. No dollar, `committee`, `we`, `earthquake` for 地震, or `奖`→award as a concept.
  - English type words are only named-entity types: a named quake "恒春 地震" → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
  - Do not merge space-separated tokens into one concept: 团长 :mod 副, 总监 :mod 音乐, 教授 :mod 兼职, 人 :ARG0-of 建议-01 (not 建议人), 音乐家 :mod 老 (not 老音乐家), 者 :mod 同性恋 (not 同性恋者).
  - Do not split one token either. Exception (gold, every time): 淘汰 豁免权 / 下一场 挑战 的 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod 下一场)) :aspect process))`.
  - Further cases:
    - The gold also splits 天主教堂 → `(教堂 :mod (天主))`.
    - 非 传统 → `(非 :mod (传统))`, not `传统 :polarity -`.
    - 一部分 → `(部分 :quant 1)`.
  - A name keeps the tokens as they are: "海蒂·克隆" is one `:op1`; "解放军报" is one `:op1`.
- Heading lines such as "争议 ：" → the bare noun `(s8a / 争议)`, with no -00 sense and no aspect.
- People:
  - An overt 他 is ALWAYS `(individual-person :refer-person 3rd :refer-number singular)`, never implicit-argument.
  - A dropped subject:
    - If it is clearly an entity of the same sentence, re-enter that variable: 方济各 批准 …，认为 … → `认为-01 :ARG0 s1p2`.
    - Otherwise, and only then, use `(sX / implicit-argument)`, with no refer attributes.
    - A passive with no agent (不应该 被 要求) gets no ARG0 at all.
  - Named persons:
    - Biographies: the gold uses `individual-person`.
    - The news document (方济各, 费尔南德斯) used `person`.
    - Prefer `person` in news reports.
  - 我们 is `(person :refer-person 1st :refer-number plural)`; 咱 is `incl`. 评审们 → `(评审 :refer-number plural)`.
  - 上帝, 天主 are plain concepts `(上帝)`, not named persons. 人们 → `(人们)`. 那些 人 → `(人 :mod (那些))`.
- Named entities:
  - A proper name of an organization, event or festival made of several tokens is ONE named entity with every token as an `:opN`:
    - 全国 政协 → `political-organization` (or `government-organization`) "全国" "政协".
    - 中国 音协 管乐 学会 → `organization`, all four tokens.
    - 全国 艺术 教育 委员会 → `government-organization`.
    - 国务院 → `government-organization`.
    - "中国 首届 … 展演" in quotes → `(show :name …)`.
    - 南昌 国际 军乐 节 → `(festival :name … :op4 "节")`.
    - 美丽 佳人 杂志 → magazine "美丽" "佳人" "杂志"; 美丽佳人 美国版 → magazine "美丽佳人" "美国版".
    - Lexus GS 汽车 → `(vehicle :name "Lexus" "GS" "汽车")`.
    - 教义 部 → `(organization :name (name :op1 "教义部"))`.
  - A chain of place tokens written together is one named entity with all tokens, suffixes included:
    - 台湾 花莲 县 → `(county :name "台湾" "花莲" "县")`.
    - 花莲 县 秀林 乡 和平 村 → one county name with all six tokens.
    - 全 台 → `(region :name "全" "台")`.
    - (Earlier gold also had 山东 日照 → `city 日照 :place province 山东`.)
  - A bare common noun stays a plain concept: 军乐团 alone, 教育部, 工程兵 → `(兵 :topic 工程)`, 会上.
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
  - A foreign name in brackets after a Chinese name → `:ARG1-of (identity-91 :ARG2 (person :name (name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández")))`.
- Office and role nouns: every post held in an organization is the role noun with `:ARG3-of (have-org-role-91 :ARG2 org)`. The gold writes `-91` here, not `-92`.
  - This covers 委员, 演奏员, 指挥, 团长, 总监 (美丽佳人 杂志 总监), 编辑, 理事, 主席, 常委, 执委, 评委 and 指挥家 (`:ARG2 军旅`).
  - Several posts listed together for one person (教义 部 部长、总 主教) → ONE have-org-role-91 with `:ARG3 (and :op1 (部长) :op2 (主教 …))`.
  - Several posts in the same organization share one have-org-role-91 node, re-entered: `(s2x3 / 指挥 :ARG3-of s2h)`.
  - Never just `:mod 政协`, `:possessor org` or `:part-of org`.
  - For a spouse: `(徐榛蔚 :ARG1-of (have-rel-role-91 :ARG2 husband :ARG4 妻子))`.
- Biography openings ("X，A人，B，C，毕业于…，考入…"): each apposed descriptor is its own `identity-91 :ARG1 X :ARG2 descriptor` (aspect state), as an `:opN` of the root `and`, followed by the verbs.
  - X 人 → `(人 :place (city 日照 :place (province 山东)))`.
- Copulas 是/为 → `identity-91 :ARG1 subject :ARG2 predicate`, with `:aspect state`. Never `have-role-91`, 是-01 or 教授-00.
  - "X 是 N所大学的兼职教授" → `(identity-91 :ARG2 (教授 :mod 兼职 :place (大学 …)))`.
  - A noun apposed to a name (超级名模 海蒂·克隆) → `(individual-person :ARG1-of (identity-91 :ARG2 名模))`.
  - "A 与 B 不是 罪" → `identity-91 :ARG1 (and :op1 A :op2 B) :ARG2 (罪) :polarity -`.
- Holding posts:
  - 任/担任 → 任-01/担任-01 `:ARG1` post (performance).
  - 现任 = 现任-01, not 任 :mod 现.
  - 先后 任 A、B、C (a series of posts) → `:ARG1 (consecutive :op1 A :op2 B …)`.
  - The span during which a post was held is `:duration (间 :op1 date :op2 date)` or `(between …)`, not `:temporal`.
  - 至 X 不再 担任 → `(不再-01 :ARG0 (担任-01 :ARG1 post) :temporal (至 :op1 date))`.
- Predicate senses: look the lemma up before writing -00. Senses checked so far:
  - 进行: 以 X 形式 进行 / 比赛 进行 → `进行-04 :ARG0 thing :manner (形式 :mod 队制)`, aspect performance. 进行 + an activity noun (进行 对比) → 进行-01 :ARG1 activity.
  - Light verb 做出 + event noun: 做出 决定 → just `决定-01` (no 做出 node).
  - 来到-01 (ARG0 comer, ARG1 place); 前往-01 and 赴-01 (ARG0, ARG1 goal).
  - 回到-01, 胜出-01, 包含-01 (ARG0 whole, ARG1 part; aspect state), 用作-01 (ARG1 thing, ARG2 use; aspect state), 作为-01, 协助-02 (ARG0 helper, ARG1 person helped, ARG2 task).
  - 有别于 Y → `有别-01 :ARG0 X :ARG1 Y`. 分为 两队 → `分-01 :ARG0 divider :ARG1 thing :ARG2 parts`.
  - 争取 X → `争取-01 :ARG0 :ARG2 X` (gold).
  - 取代 Y 在 Z 的 位置 → `取代-01 :ARG0 replacer :ARG1 Y :ARG2 位置`.
  - 称 "…" (says, claims) → `称-02 :ARG0 speaker :ARG1 content`. 称 X 为 "…" (names) → 称-01 (ARG0 namer, ARG1 X, ARG2 name).
  - 认为: the gold has used both -01 and -02 for a content clause. Default 认为-01 with ARG1 the clause.
  - 通过 a test = 通过-03, 通过 a law = 通过-01. 表决 通过 a law → `(表决-01 :ARG0 会议 :ARG1 (通过-01 :ARG1 law))`.
  - 通过 X 来 V (by means of) → no 通过 node: `V :manner X-event` (通过 改变 教义 来 吸引 群体 → `吸引-01 :manner 改变-01`).
  - 获评/评为 → 评为-01 (ARG1 person, ARG2 title). 评价 → 评价-02.
  - 满-02 (ARG0 entity, ARG1 point reached): 未满 15 岁 / 未满 年龄 要求 → `满-02 :polarity -`.
  - 立法-01: 为 国歌 立法 → `立法-01 :affectee 国歌`.
  - 专访 → `专访-01 :ARG0 magazine :ARG1 person`. 价值 X → `价值-01 :ARG1 monetary-quantity` (state). 给予-01 (ARG0 giver, ARG2 recipient).
  - 离谱 → `离谱-01 :ARG0 thing :degree intensifier` (not have-mod-91). 坚定 → `坚定-01 :ARG1 thing` (state), not have-mod-91.
  - 不足 一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit 天)))`.
  - 批准 a document → 批准-02 (gold) and 批准 an act → 批准-01. 吸引 Y 进入 Z → `吸引-01 :ARG1 (Y :ARG0-of (进入-01 :ARG1 Z))`.
  - 视 X 为 Y → gold `视-01 :ARG0 :ARG1 X :ARG2 Y`. 婚姻 是/为 一男一女之间 → Y = `(exist-91 :ARG1 (之间 :op1 (and …)))`.
  - 阻止 someone from V → `阻止-02 :ARG0 preventer :ARG1 party :ARG2 V`.
  - 祝福 X 结合 (blessing the union) → `祝福-01 :ARG1 (结合-01 :ARG1 X)`.
  - A noun use with no verb sense in context (接受 祝福, 祝福 是 仪式, 有 缓和, 民事 结合) is a plain noun: `(祝福)`, `(缓和)`, `(结合 :mod 民事)`.
  - 现任-01, 自办-01, 连任-01, 带队-01, 放到-01, 写下-01, 脱颖而出-01, 经历-01, 存在-01, 喝彩-01, 罹难-01, 受伤-01, 倒塌-01.
  - 接触-00, 吹奏-00, 投选-00, 晋身-00 (ARG1 时装周). 成长-01 (performance). 提案-01 (ARG0 proposer).
- Modal verbs that are words of the sentence:
  - 必须 → `(必须-01 :ARG0 event)` (ARG0 = what is necessary), in normative or legal text.
    - In reported speech (文件 指出 神父 必须 做出 决定), the gold dropped it: `指出-01 :ARG1 决定-01`.
  - 须 → `(须-01 :ARG0 subject :ARG1 event)`. Give it `:aspect state`, `(author :full-affirmative 须)` and `(须 :unspecified event)` for each event under it.
  - 要 inside 呼吁 (呼吁 要 让 …) is not a concept: `(呼吁-01 :ARG2 让-02)`.
  - 可/可以/能/应该 are not concepts. 可能 used as an adverb inside a clause → `:mod (可能)`.
  - 会 (future or habitual) adds nothing.
  - 不应/不可/不能/不应该 → `:polarity -` on the event.
  - 只能 → `:mod (只能)`.
- Quantities:
  - A classifier becomes `:unit` on its noun: `(设计师 :quant 16 :unit 位)`, also 款, 名, 个, 辆, 部, 套, 则, 次, 所, 处, 份.
  - 一位/一个/一辆/一份 → `:quant 1 :unit 位/个/份`. 这 一 变化 → `(变化 :mod (这) :quant 1)`.
  - An ordinal with a measure word: `(ordinal-entity :value 11 :unit 届/季/次)`. 第十一届、十二届 → `:ord (and :op1 ordinal :op2 ordinal)`.
  - Money written as a digit plus a unit token stays as written: 5.6 万元 → `:quant 5.6 :unit 万元`; 1000 美元 → `:quant 1000 :unit 美元`.
  - Money written in Chinese numerals inside one token is converted: 五万美元 → `:quant 50000 :unit 美元`, 二万五千美元 → 25000, 一 万美元 → 10000.
  - 一些/许多/所有/几/几十/十余/数 go in `:quant`.
  - 每/每位/某些/各种/这/该/那些 go in `:mod` (`(情况 :mod (某些))`, `(教义 :mod (某些))`).
  - 一 男 一 女 → `(男 :quant (一))`.
  - 每队 设计师 → `(设计师 :part (每队))` (gold, consistently).
  - Years and days: `temporal-quantity :unit 年/天`. Age: `:age (temporal-quantity :quant 13 :unit 岁)`. 70 多岁 → `:age (多 :op1 70)`.
- "X 有 N 美元 的 预算 和 M 天 的 时间 完成 作品" → `(have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 monetary-quantity)) :op2 (时间 :ARG1-of (identity-91 :ARG2 temporal-quantity))) :purpose (完成-01 :ARG0 X :ARG1 作品))`. Every one of these nodes needs a variable.
- Existence and properties:
  - 有 meaning "there is Y at/in X" → `exist-91 :ARG1 location :ARG2 theme` (never 有-01). 只 goes in `:mod`; 没有 gets `:polarity -`.
    - 国歌 中 有 Y → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 Y)`.
    - 整个 高密 只有 8 个 名额 → `(exist-91 :ARG1 (city 高密 :mod 整个) :ARG2 名额 :mod 只)`.
    - 立场 有 了 一定 的 缓和 → `(exist-91 :ARG1 立场 :ARG2 (缓和 :mod 一定))`.
  - A presentational 有 followed by a verb ("本季 有 16 位 设计师 争取 冠军 头衔") is not a node. The verb is the root, and the time or place is `:temporal`/`:place`: `(争取-01 :ARG0 (设计师 :quant 16 :unit 位) :ARG2 头衔 :temporal 本季)`.
  - 婚姻 是 一男一女 之间 → `(exist-91 :ARG1 (之间 :op1 (and :op1 男 :op2 女)) :ARG2 婚姻)`.
  - An adjective predicate with no PropBank entry (人数不均, 版本 不 统一, 灾情 严重) → `have-mod-91`. 知名 → 知名-01. Check PropBank first (坚定-01 exists).
  - Possession (学员 只有 时间) → `have-91`.
- Subsets: X 当中 的 Y, and "N：A、B、C" naming members → `Y :ARG1-of (include-91 :ARG2 X)`.
  - 时尚之都：伦敦、巴黎… → `(时尚之都 :place (continent 欧洲) :ARG1-of (include-91 :ARG2 (and city …)))`.
- Relative clauses: the modified noun stays the node in its slot, and the verb hangs from it with `:ARGn-of`.
  - 由惠普公司提供的软件 → `(软件 :ARG1-of (提供-01 :ARG0 company))`.
  - Never put the verb in a list where the noun should be.
  - 机会 to do V → `(机会 :ARG1-of (identity-91 :ARG2 V))`.
  - In "X 的 Y", X is `:possessor` (a person or organization) or `:mod`/`:topic` (a thing). X 的 标志 (sign of X) → `标志 :mod X`.
  - Quoted content introduced by a noun (写下 感慨：“…”) → `(感慨 :ARG1-of (identity-91 :ARG2 content))`.
- Clause links:
  - 因…而 / 由于 / 鉴于 → `have-reason-91 :ARG1 result :ARG2 reason`, or `:reason`.
  - 因为 inside reported speech → the gold has used `:cause` on the main event (`祝福-01 :cause 祝福-01`).
  - A physical cause may be `:cause` (受 地震 影响 而 封闭 → `封闭-01 :cause (影响-01 :ARG0 地震)`).
  - "A，他 只好 B" → A is the `:reason` of B.
  - 凭借 X → `:reason (凭借-01 :ARG0 person :ARG1 X)`, not `:manner`.
  - 但/不过/却/虽然…但:
    - 虽然…但, and a 但 that joins two main clauses or two speech acts → `but-91 :ARG1 first :ARG2 second`.
      - 梵蒂冈 表示 A，但 该 文件 指出 B → root `but-91 :ARG1 表示-01 :ARG2 指出-01`.
    - A sentence-initial 不过/但 that contrasts with the previous sentence → root `(but-91 :ARG2 main-event)` with no ARG1.
    - A contrast inside reported or taught content (A 不是 罪，但 B 却 是; X 是…，而 Y 不应…) → `contrast-91 :ARG1 :ARG2`. Drop 却 there.
    - A 却 inside an `and` list can stay `:mod 却`.
    - Never `and-contrast`, never `have-concession-91`.
  - Narrative sequences (并, 之后, 后来, 从此, 随后, 结果, A 之后 才 B) → `consecutive`. Use `and` only for parallel facts.
  - 进入 政界 参政 → `进入-01 :purpose 参政-01`.
  - Sentence-initial 例如 → `(have-example-91 :ARG2 main event)`.
  - 在 某些 情况 下 (conditions under which something is allowed) → `:condition (情况 :mod (某些))`.
  - 这 对 X 具有 意义 → `(event :ARG0-of (具有-01 :ARG1 (意义 :mod 重要) :affectee X))`.
  - 根据 这份 声明 → gold `:place (声明 :mod (这份))`.
  - 在 X 方面 → `:topic X` (no 方面 node). 在 Y 的 基础 上 → `:place (基础 …)`. 道德 上 的 完美 → `(完美 :place (道德))`.
- Temporal clauses take their event as `:op1` of the Chinese word, attached with `:temporal`: `(后 :op1 当选-01)`, `(之前 :op1 离开-01)`, `(时 :op1 发生-01)`, `(截至 :op1 date-entity)`, `(期间 :op1 地震)`. (The gold once put the 时-clause event directly under `:temporal`; the 时 node is still acceptable.)
  - 自 2008 年 当选 … 后 → `(后 :op1 (当选-01 :temporal date-entity))`; there is no 自 node.
  - 四个月内 → `(内 :op1 temporal-quantity)`.
  - 1968 年 底 → `(底 :part-of date-entity)`.
  - 翌年, 事先, 早前, 当时, 当年, 近年来, 最后, 同时, 一直 → their own concepts, under `:temporal`.
  - 在 会上 / 在 本次 挑战 中 → `:place 会上` / `:place (挑战 :mod 本次)`.
- Adverbs: 先后, 曾, 才, 也, 还, 甚至, 连续, 同样, 并, 都, 却, 仍然, 分别, 只好, 不仅, 均, 结果, 成功, 通常 → `:mod` on the event. 再次, 多次, 经常 → `:frequency`. 亲自, 一同 → `:manner`.
- Lists ending in 等: the head noun is the node, with `:example (and :op1 … :opN 等)`.
  - 北京大学、…等十余所大学 → `(大学 :quant 十余 :unit 所 :example (and :op1 school … :op4 等))`.
  - 策划 A、B、C 等大型活动 → `(活动 :mod 大型 :example (and … 等))`.
  - 竹笛、口琴、二胡等民族乐器 → `(乐器 :mod 民族 :example (and … 等))`.
  - 例如/如 → `:example`.
- Purpose and causatives:
  - 到 X 招生 → `到-01 :ARG1 X :purpose 招生-01`.
  - 以 X 为 灵感, 设计 Y → `(为-02 :ARG0 X :ARG1 灵感 :purpose (设计-01 …) :aspect state)`.
  - 以 X 作为 材料, 设计 Y → `(作为-01 :ARG1 X :ARG2 材料 :purpose 设计-01 :aspect state)`.
  - 运用 X 设计 Y → `运用-01 :purpose 设计-01`.
  - 赴/前往 X 担任/汲取 → `:purpose`; several purposes go under one `and`.
  - 让 → `让-02 :ARG1 causee :ARG2 event`. A 通知 that tells someone to do something → `(通知 :ARG0-of (让-02 …))`.
  - 呼吁 → `呼吁-01 :ARG2 action`.
  - 被 允许 V → `允许-01 :ARG1 V-event`, with the permitted person only as ARG0 inside V. Do not also make the person ARG1 of 允许.
  - 被 X 分配 吹奏 Y → `(分配-01 :ARG0 X :ARG1 吹奏-00 :ARG2 person)`.
  - For a design made for someone (为 X 设计), attach X as `:affectee`.
- Aspect:
  - A single act is `performance`, even a contest entry or a scheduled event ("所有 挑战赛 以 队制 形式 进行").
  - Norms, prohibitions and general statements (不应 受到 考究, 仪式 不应 与 … 同时 进行, 不可 出现, 人们 不应该 阻止, 改变 立场 :polarity -, 教导) are `state`. Standing permissions (神父 可以 被 允许 祝福) are `habitual`.
  - Repeated acts over years (连续十年提出, regular playing of an instrument, 一直 试图 吸引) are `habitual`.
  - Holding a post, possession, identity, 包含, 用作, 享受, 知名, 喜欢, 坚定 and 视 are `state`.
  - A learning process is `process`.
  - Don't call a single event `activity`.
- Reported speech (表示, 称, 认为, 宣布, 指出): the content clause is ARG1. Do not write `:quote`. "在 Y 时 表示 Z" → `(表示-01 :ARG1 Z :temporal Y-event)`.
  - A quotation after 宣布/批准 with no reporting verb of its own → `:op` of the root `and`, as its own clause.
- Document-level temporal:
  - For a past narrative, biography or programme description, link each sentence's main event `(document-creation-time :before main-event)`. Use `:overlap` only for a state still true (现任, 知名).
  - Do not use `present-reference`/`future-reference` for events, only for vague time words like 如今.
  - Link each date-entity to its event: `(date :overlap event)`. Link an absolute date to `root` with `:contained`.
  - Link every other event of the sentence (embedded ones too) to the main event with `:overlap`/`:before`/`:after`. Every event needs a temporal parent.
- Coreference: chain every entity mentioned again across sentences: people (pronouns and implicit-argument nodes included), organizations, places, magazines, companies, laws, 本季 (and the show), teams, 评审, and the recurring 设计师 group from sentence to sentence.
  - Always earlier `:same-entity` later, sentence by sentence.
  - Use entity variables only, never a name node or a root.
  - An event mentioned again (通过 the law, 当选, the same 地震) is `:same-event`.
  - A subgroup (剩下 的 十强 设计师) is `:subset-of`.

The practice material is given to you in 3 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0005)

The document, one sentence per line: the sentence number, a tab, its words.

1	于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， 1970 年 考入 中国 人民 解放军 军乐团 。
2	1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 。
3	他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院 颁发 的 政府 特殊 津贴 。
4	于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。
5	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 建议 人 。
6	于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。
7	在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐器 演奏 出 语录歌 和 样板戏 片段 。
8	幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。
9	1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。
10	虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。
11	1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。
12	于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。
13	后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。
14	考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。
15	在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。
16	进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。
17	由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的 时间 偷偷 练习 单簧管 ， 学习 视唱 练耳 和 音乐 理论 。
18	凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。
19	在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。
20	于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任 中国 人民 解放军 军乐团 团长 ， 至 2010 年 7 月 不再 担任 。
21	2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。
22	翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。
23	2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 全国 各地 的 部队 、 学校 、 机关 、 厂矿 演出 ， 受到 热烈 欢迎 。
24	他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国际 管乐 大赛 评委 ， 2010 年 被 教育部 聘为 全国 艺术 教育 委员会 常委 。
25	此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 管乐 节 、 中国 青岛 青少年 管乐 夏令营 等 大型 活动 ， 并 担任 艺术 总监 。
26	于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。
27	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。
28	他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； 在 婚丧 、 商业 活动 中 播放 国歌 。
29	还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。
30	而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。
31	2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 中 引用 的 一个 国歌 曲谱 版本 有 几十处 错误 的 新闻 ， 并 表示 “ 这些 现象 都 太 不 应该 了 ” 。
32	他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。
33	为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 国歌 。
34	他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。
35	2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌 法 》 。
36	在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩 ” 。
37	另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。
38	于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。
39	2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。
40	1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， 适度 严谨 ， 柔中 有 刚 ， 刚中 有 柔 ， 他 的 指挥棒 运行 的 点 和 线 之间 闪烁着 生命 的 活力 与 光彩 ” ， 被 乐评界 誉为 国内 “ 最具 人气 和 影响力 的 军旅 指挥家 ” 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i1 / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1cn / name :op1 "日照")
                :place (s1pr / province
                    :name (s1pn / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1g / 指挥家
            :mod (s1j / 军旅
                :mod (s1co / country
                    :name (s1con / name :op1 "中华" :op2 "人民" :op3 "共和国"))))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1z / 指挥
            :mod (s1gj / 国家)
            :mod (s1yj / 一级))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1ra / 军衔
            :mod (s1sh / 少将
                :mod (s1lu / 陆军)))
        :aspect state)
    :op5 (s1g3 / 毕业-01
        :ARG0 s1p
        :ARG1 (s1sc / and
            :op1 (s1xs / school
                :name (s1xsn / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1bj / university
                :name (s1bjn / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1jl / armed-organization
            :name (s1jln / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2r / and
    :op1 (s2t / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2a / and
            :op1 (s2y / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2o / armed-organization
                        :name (s2on / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s2z / 指挥 :ARG3-of s2h)
            :op3 (s2q / 队长 :mod 乐队 :ARG3-of s2h)
            :op4 (s2d / 团长 :mod 副 :ARG3-of s2h)
            :op5 (s2e / 团长 :ARG3-of s2h))
        :duration (s2b / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2c / 现任-01
        :ARG0 s2i
        :ARG1 (s2m / 总监 :mod 音乐 :ARG3-of s2h)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3an / and
            :op1 (s3c1 / 委员
                :ord (and :op1 (s3o1 / ordinal-entity :value 11 :unit 届)
                          :op2 (s3o2 / ordinal-entity :value 12 :unit 届))
                :ARG3-of (s3h1 / have-org-role-91
                    :ARG2 (s3po / political-organization
                        :name (s3pn / name :op1 "全国" :op2 "政协")) :aspect state))
            :op2 (s3c2 / 委员
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG2 (s3wl / association
                        :name (s3wln / name :op1 "全国" :op2 "文联")) :aspect state))
            :op3 (s3c3 / 主席
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG2 (s3yx / organization
                        :name (s3yxn / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会")) :aspect state))
            :op4 (s3c4 / 理事
                :ARG3-of (s3h4 / have-org-role-91
                    :ARG2 (s3yj / association
                        :name (s3yjn / name :op1 "中国" :op2 "音乐家" :op3 "协会")) :aspect state)))
        :temporal (s3tm / 同时)
        :aspect state)
    :op2 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod 政府
            :mod 特殊
            :ARG1-of (s3f / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3gn / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4z / 知名-01
    :ARG0 (s4p / individual-person :name (s4n / name :op1 "于海"))
    :reason (s4t / 担任-01
        :ARG0 s4p
        :ARG1 (s4r / 指挥
            :mod (s4ac / 活动
                :mod (庆典 :mod 重大 :mod 国家)
                :mod (国歌)))
        :mod (曾)
        :frequency (多次)
        :aspect habitual)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5q / 当选-01
        :ARG0 (s5p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5w / 委员
            :ARG3-of (s5h / have-org-role-91
                :ARG2 (s5o / political-organization
                    :name (s5on / name :op1 "全国" :op2 "政协"))))
        :temporal (后 :op1 (s5dy / date-entity :year 2008))
        :aspect performance)
    :op2 (s5r / 提出-01
        :ARG0 s5p
        :ARG1 (s5pa / 提案
            :ARG1-of (s5l / 立法-01
                :affectee (s5gq / 国歌)
                :aspect process))
        :place (s5hy / 会议
            :mod (s5zx / 政协 :mod 全国))
        :mod (连续)
        :duration (s5sy / 十年)
        :mod (都)
        :aspect habitual)
    :op3 (s5cy / 成为-01
        :ARG0 s5p
        :ARG1 (s5jy / 人
            :ARG0-of (s5jy2 / 建议-01 :ARG1 s5l)
            :mod (主要))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :location-place (s6c / city
            :name (s6cn / name :op1 "日照")
            :place (s6pr / province :name (s6pn / name :op1 "山东")))
        :aspect performance)
    :op2 (s6e / 成长-01
        :ARG0 s6p
        :place (s6g / city :name (s6gn / name :op1 "高密"))
        :aspect process)
    :op3 (s6f / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6x / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7j / 参加-01
        :ARG0 (s7p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s7y / 宣传队 :mod 学校)
        :temporal (s7nj / 年级 :mod 小学 :ord 3)
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7p
        :ARG1 (s7zs / 自学-01
            :ARG0 s7p
            :ARG1 (s7zq / and
                :op1 (s7zh / 竹笛)
                :op2 (s7kq / 口琴)
                :op3 (s7er / 二胡 :mod (民族 :mod 乐器))
                :example (s7dj / 等))
            :aspect process)
        :aspect performance)
    :op3 (s7n / 能-00
        :ARG0 s7p
        :ARG1 (s7yy / 演奏-01
            :ARG0 s7p
            :ARG1 (s7lg / and
                :op1 (s7lg2 / 语录歌)
                :op2 (s7yb / 片段 :mod 样板戏))
            :manner (s7yq / 出)
            :mod (已经)
            :aspect performance)
        :temporal (s7dy / 当时)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8m / 摸索-01
        :ARG0 (s8p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s8xx / 学习-01
            :ARG0 s8p
            :ARG1 (s8yy / 音乐)
            :temporal (s8yr / 幼年))
        :mod (主要)
        :aspect process)
    :op2 (s8z / 尽显-00
        :ARG1 (s8t / 天赋 :mod 音乐 :possessor s8p)
        :temporal (s8w / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9ag / temporal-quantity :quant 13 :unit 岁))
        :ARG1 (s9y / 年龄)
        :temporal (s9b / 底 :part-of (s9d / date-entity :year 1968))
        :aspect performance)
    :op2 (s9g / 报名-01
        :ARG0 s9p
        :purpose (s9c / 参加-01
            :ARG0 s9p
            :ARG1 (s9e / 兵 :topic (工程)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-01
        :ARG1 (s10x / and
            :op1 (s10ty / 体检)
            :op2 (s10zz / 政审))
        :mod (全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 (s10p / individual-person :refer-person 3rd :refer-number singular)
        :polarity -
        :reason (s10m / 满-02
            :ARG0 s10p
            :ARG1 (s10n / 年龄 :ARG1-of (s10r / 要求-01))
            :polarity -)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 到-01
        :ARG0 (s11o / armed-organization
            :name (s11on / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11sd / province :name (s11sdn / name :op1 "山东"))
        :purpose (s11z / 招生-01
            :ARG0 s11o)
        :temporal (s11t / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11g / city
            :name (s11gn / name :op1 "高密")
            :mod (整个))
        :ARG2 (s11m / 名额 :quant 8 :unit 个)
        :mod (只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12x / 入选-01
        :ARG0 (s12p / individual-person :name (s12n / name :op1 "于海"))
        :polarity -
        :reason (s12c / 导致-01
            :ARG0 (s12k / 咳嗽-00)
            :ARG1 (s12l / exist-91
                :ARG1 (s12f / 肺部)
                :ARG2 (s12h / 钙化点)
                :aspect state))
        :aspect performance)
    :ARG2 (s12e / 空缺-01
        :ARG0 (s12q / 名额 :quant 1 :unit 个)
        :reason (s12r / 由于)
        :place (s12lx / 县 :mod 临)
        :aspect state)
    :op3 (s12j / 接到-01
        :ARG0 s12p
        :ARG1 (s12tz / 通知 :ARG0-of (s12ray / 让-02
            :ARG1 s12p
            :ARG2 (s12tg / 体检-01
                :ARG0 s12p
                :frequency (再次)
                :aspect performance)))
        :temporal (s12h2 / 后 :mod (s12d / 天 :quant 数))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13c / 通过-01
        :ARG0 (s13p / individual-person :refer-person 3rd :refer-number singular :ARG1-of (s13y / 未满 :mod 15 :unit 岁))
        :ARG1 (s13t / 体检-01 :ARG0 s13p)
        :mod (顺利)
        :temporal (s13d / 当时)
        :aspect performance)
    :op2 (s13e / 考入-01
        :ARG0 s13p
        :ARG1 (s13j / armed-organization
            :name (s13jn / name :op1 "解放军" :op2 "军乐团"))
        :manner (s13m / 凭借-01
            :ARG0 s13p
            :ARG1 (s13g / and :op1 (s13q / 努力) :op2 (s13v / 天赋)))
        :mod (成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14e / 考入-01
        :ARG0 (s14p / individual-person :name (s14n / name :op1 "于海"))
        :ARG1 (s14j / armed-organization
            :name (s14jn / name :op1 "解放军" :op2 "军乐团"))
        :aspect performance)
    :op2 (s14l / 学习-01
        :ARG0 s14p
        :ARG1 (s14m / 音乐)
        :mod (才)
        :mod (正式)
        :mod (开始)
        :aspect process))

# ::snt 15
# sentence level graph:
(s15a / 接触-01
    :temporal (s15b / 之前 :op1 (s15c / 离开-01
        :ARG0 (s15p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s15h / 家乡)
        :aspect performance))
    :ARG0 s15p
    :polarity -
    :mod (完全)
    :temporal (s15ex / 过)
    :ARG1 (s15i / 乐器 :mod 西洋)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 进入-01
        :ARG0 (s16p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s16j / armed-organization :name (s16jn / name :op1 "军乐团"))
        :temporal (s16h / 后 :op1 s16b)
        :aspect performance)
    :op2 (s16d / 分配-01
        :ARG0 (s16t / person :name (s16tn / name :op1 "老师") :refer-person 3rd)
        :ARG1 (s16q / 吹奏-00
            :ARG0 s16p
            :ARG1 (s16w / 单簧管))
        :affectee s16p
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 处于-00
        :ARG0 (s17c / 当年)
        :ARG1 (s17d / 文化 :mod 大革命 :mod 时期))
    :op2 (s17e / 利用-01
        :ARG0 (s17p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s17f / 时间 :ARG1-of (s17g / 休息-01 :ARG0 (s17h / person :refer-number plural)))
        :mod (偷偷)
        :manner (s17i / 练习-01 :ARG0 s17p :ARG1 (s17j / 单簧管))
        :aspect performance)
    :op3 (s17k / 学习-01
        :ARG0 s17p
        :ARG1 (s17l / and :op1 (s17m / 视唱 :mod 练耳) :op2 (s17n / 理论 :mod 音乐))
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / 掌握-01
    :ARG0 (s18p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18q / 要领 :mod (乐器 :mod 西洋))
    :manner (s18b / 凭借-01 :ARG0 s18p :ARG1 (s18c / and :op1 (s18d / 勤奋) :op2 (s18e / 悟性)))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19b / 脱颖而出-01
        :ARG0 (s19p / individual-person :name (s19n / name :op1 "于海"))
        :temporal (s19c / 考核 :mod (s19d / 之后 :mod 在))
        :aspect performance)
    :op2 (s19e / 进入-01
        :ARG0 s19p
        :ARG1 (s19f / 阶段 :mod (s19g / 学习-01 :ARG0 s19p :mod (和 :op1 正规 :op2 紧张)) :mod 院校)
        :temporal (s19h / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 任-01
        :ARG0 (s20p / individual-person :name (s20n / name :op1 "于海"))
        :ARG1 (s20c / and
            :op1 (s20d / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20o / armed-organization
                        :name (s20on / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s20e / 指挥 :ARG3-of s20h)
            :op3 (s20f / 队长 :mod 乐队 :ARG3-of s20h)
            :op4 (s20g / 团长 :mod 副 :ARG3-of s20h))
        :temporal (s20t / 间
            :op1 (s20t1 / date-entity :year 1990)
            :op2 (s20t2 / date-entity :year 2003 :month 3))
        :mod (先后)
        :aspect state)
    :op2 (s20k / 出任-01
        :ARG0 s20p
        :ARG1 (s20l / 团长 :ARG3-of (s20m / have-org-role-91
            :ARG2 (s20mo / armed-organization
                :name (s20mon / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20tm / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20q / 不再-01
        :ARG0 (s20r / 担任-01 :ARG0 s20p :ARG1 (s20x / 团长 :ARG3-of s20m) :aspect state)
        :temporal (s20y / 至 :op1 (s20z / date-entity :year 2010 :month 7))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 自办-01
        :ARG0 (s21p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s21o / organization
            :name (s21on / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21t / date-entity :year 2004)
        :aspect performance)
    :op2 (s21c / 推举-01
        :ARG0 (s21d / person :refer-number plural)
        :ARG1 s21p
        :ARG2 (s21e / 主席 :mod 首任 :ARG3-of (s21f / have-org-role-91 :ARG2 s21o))
        :mod (并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 举办-01
    :ARG0 (s22p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s22e / show
        :name (s22en / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22t / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 放到-01
        :ARG0 (s23p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23e / 精力 :mod 更多)
        :ARG2 (s23n / 推广-01 :ARG1 (s23u / 管乐) :ARG0 s23p)
        :temporal (s23t / date-entity :year 2010 :month 7)
        :aspect performance)
    :op2 (s23c / 举办-01
        :ARG0 s23p
        :ARG1 (s23l / 讲座 :mod (音乐 :mod 普及))
        :location (s23h / 高校 :mod 各大)
        :mod (先后)
        :aspect performance)
    :op3 (s23d / 带队-01
        :ARG0 (s23m / 演出-01 :ARG0 s23p :place (s23s / 地方 :mod 全国))
        :mod (经常)
        :place (s23sp / 部队)
        :aspect habitual)
    :op4 (s23x / 受到-01
        :ARG0 s23p
        :ARG1 (s23z / 欢迎 :mod 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :ARG0 (s24p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24e / 执委 :ARG3-of (s24h / have-org-role-91
            :ARG2 (s24o / organization :name (s24on / name :op1 "解放军" :op2 "艺术" :op3 "系列" :op4 "资格" :op5 "评审")))
            :mod (副 :mod 主任))
        :aspect state)
    :op2 (s24c / 担任-01
        :ARG0 s24p
        :ARG1 (s24w / 评委 :ARG3-of (s24x / have-org-role-91 :ARG2 (s24y / competition :mod 全国性 :mod 音乐 :mod 许多)))
        :mod (许多)
        :aspect habitual)
    :op3 (s24d / 赴-01
        :ARG0 s24p
        :ARG1 (s24f / 国外)
        :purpose (s24g / 担任-01
            :ARG0 s24p
            :ARG1 (s24v / 评委 :ARG3-of (s24q / have-org-role-91 :ARG2 (s24r / competition :mod 国际 :mod 管乐 :mod 大赛))))
        :mod (多次)
        :aspect habitual)
    :op4 (s24z / 聘-01
        :ARG0 (s24ed / 教育部)
        :ARG1 s24p
        :ARG2 (s24m / 常委 :ARG3-of (s24n / have-org-role-91 :ARG2 (s24ca / committee :name (s24cn / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24tm / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 兼职 :mod (教授) :ARG1 (s25p / individual-person :name (s25n / name :op1 "于海")) :place (s25u1 / university :name (s25u1n / name :op1 "北京" :op2 "大学")))
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (s25d / 活动 :mod 大型 :example (s25e / and
            :op1 (s25f / festival :name (s25fn / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
            :op2 (s25g / festival :name (s25gn / name :op1 "上海" :op2 "管乐" :op3 "节"))
            :op3 (s25h / 夏令营 :mod (s25ha / 青少年 :mod 管乐))
            :op4 等))
        :aspect performance)
    :op3 (s25i / 担任-01
        :ARG0 s25p
        :ARG1 (s25j / 总监 :mod 艺术)
        :mod (并)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 当选-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员 :ord (ordinal-entity :value 11 :unit 届)
            :ARG3-of (s26h / have-org-role-91 :ARG2 (s26o / political-organization :name (s26on / name :op1 "全国" :op2 "政协"))))
        :temporal (s26t / date-entity :year 2008)
        :aspect performance)
    :op2 (s26c / 进入-01
        :ARG0 s26p
        :ARG1 (s26z / 政界)
        :purpose (s26y / 参政-01 :ARG0 s26p)
        :mod (从此)
        :aspect performance)
    :op3 (s26d / 连任-01
        :ARG0 s26p
        :temporal (s26e / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / consecutive
    :op1 (s27b / 当选-01
        :ARG0 (s27p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s27w / 委员 :ARG3-of (s27h / have-org-role-91 :ARG2 (s27o / political-organization :name (s27on / name :op1 "全国" :op2 "政协"))))
        :temporal (后 :op1 (s27y / date-entity :year 2008))
        :aspect performance)
    :op2 (s27c / 提出-01
        :ARG0 s27p
        :ARG1 (s27t / 提案
            :ARG1-of (s27l / 立法-01 :affectee (s27g / 国歌) :aspect process))
        :place (s27m / 会议 :mod (政协 :mod 全国))
        :mod (连续)
        :duration (s27n / 十年)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / 表示-01
    :ARG0 (s28p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28g / 使用 :poss (s28gu / 国歌) :mod (近年来))
        :ARG2 (s28x / 乱象 :mod 一些)
        :aspect state)
    :place (s28hu / 会上)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 作出-01
        :ARG0 (s29p / person :quant 一些 :refer-number plural)
        :ARG1 (s29t / 行为 :mod (不尊重 :mod 亵渎 :mod 侮辱))
        :mod (甚至)
        :aspect performance)
    :op2 (s29c / 篡改-01
        :ARG0 (s29q / person :quant 一些 :refer-number plural)
        :ARG1 (s29n / 国歌)
        :ARG2 (s29z / 歌 :mod (二奶) :mod (炒股))
        :example (s29e / 等)
        :polarity -
        :aspect performance)
    :example (s29x / 例如)
    :temporal (s29y / 还有))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 经历-01
        :ARG0 (s30c / 国歌)
        :ARG1 (s30d / 变动 :quant 几次)
        :temporal (s30e / 历史)
        :aspect performance)
    :op2 (s30f / exist-91
        :ARG1 (s30g / 版本 :mod 乐谱 :ARG1-of (s30h / 统一-01 :polarity -))
        :mod (不)
        :aspect state)
    :op3 (s30i / exist-91
        :ARG1 (s30j / 方面 :mod (唱奏 :mod 速度 :mod 力度))
        :ARG2 (s30k / 标准 :mod 统一 :polarity -)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 看到-01
        :ARG0 (s31p / individual-person :name (s31n / name :op1 "于海"))
        :ARG1 (s31c / 新闻 :ARG1-of (s31d / 发现-01
            :ARG0 (s31e / 老 :mod (音乐家 :quant 一位 :mod 70 多岁))
            :ARG1 (s31f / 错误 :quant 几十 :mod 曲谱版本)))
        :temporal (s31g / date-entity :year 2017 :month 6)
        :aspect performance)
    :op2 (s31h / 表示-01
        :ARG0 s31p
        :ARG1 (s31i / 应该 :polarity - :mod (这些 :mod 现象))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 发表-01
        :ARG0 (s32p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s32c / 文章)
        :location (s32d / publication :name (s32dn / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :op2 (s32e / 表示-01
        :ARG0 s32p
        :ARG1 (s32f / 存在-01
            :ARG1 (s32g / 意识 :mod 教育 :poss (s32h / 国歌))
            :ARG2 (s32i / 问题)
            :mod (也)
            :aspect state)
        :temporal (s32j / 当时)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / consecutive
    :op1 (s33b / 认为-01
        :ARG0 (s33p / individual-person :name (s33n / name :op1 "于海"))
        :ARG1 (s33c / identity-91
            :ARG1 (s33d / 国歌)
            :ARG2 (s33e / and
                :op1 (s33f / 第一 :mod 国家)
                :op2 (s33g / 标志 :mod 声音))
            :aspect state)
        :aspect performance)
    :op2 (s33h / 保护-01
        :ARG0 (s33i / 法律)
        :ARG1 s33d
        :aspect performance)
    :op3 (s33j / 必须-01
        :ARG0 (s33k / 立法-01 :ARG0 s33p :ARG1 s33d :affectee s33d)
        :aspect state))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 希望-01
        :ARG0 (s34p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s34c / 反映-01
            :ARG0 (s34d / 法律)
            :ARG1 (s34e / 精神 :mod (民族) :mod 爱国 :mod 故事)
            :purpose (s34f / 通过-01 :ARG0 s34p :ARG1 (s34g / 立法-01)))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 表决-01
    :ARG0 (s35b / 会议
        :mod (常务 :mod 委员会 :mod 人民 :mod 大会 :mod 第十二届 :mod 全国))
    :ARG1 (s35c / 通过-01
        :ARG1 (s35d / 国歌法 :mod 中华 :mod 人民 :mod 共和国)
        :temporal (s35e / date-entity :year 2017 :month 9 :day 1)
        :aspect performance)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 宣布-01
        :ARG1 (s36c / 通过-01 :ARG1 s35d)
        :temporal (s36d / 后)
        :aspect performance)
    :op2 (s36e / 写下-01
        :ARG0 (s36p / individual-person :name (s36n / name :op1 "于海"))
        :ARG1 (s36f / 感慨 :ARG1-of (s36g / identity-91 :ARG2 (s36h / 喝彩 :mod 国歌 :mod 立法)))
        :mod (也)
        :mod (为此)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37b / 呼吁-01
        :ARG0 (s37p / individual-person :name (s37n / name :op1 "于海"))
        :ARG2 (s37c / 让-02
            :ARG1 (s37d / 孩子 :quant (更多))
            :ARG2 (s37e / 喜欢-01 :ARG0 s37d :ARG1 (s37f / 艺术 :mod 管乐))))
        :place (s37g / 会上)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 获评-01
        :ARG0 (s38p / individual-person :name (s38n / name :op1 "于海"))
        :ARG1 (s38c / award :name (s38cn / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年") :ord (ordinal-entity :value 4 :unit 届))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38e / 评选-01
        :ARG0 (s38f / newspaper :name (s38fn / name :op1 "音乐" :op2 "周报"))
        :ARG1 s38p
        :ARG2 (s38g / 人物 :mod 年度 :mod (中国 :mod 音乐) :mod 2009)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / 授予-01
    :ARG0 (s39p / armed-organization :name (s39pn / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39c / 名师 :mod (名家 :mod 德艺双馨))
    :ARG2 (s39d / individual-person :name (s39dn / name :op1 "于海"))
    :temporal (s39t / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 出版-01
        :ARG0 (s40p / newspaper :name (s40pn / name :op1 "解放军报"))
        :temporal (s40t / date-entity :year 1995 :month 11 :day 20)
        :aspect performance)
    :op2 (s40c / 评价-02
        :ARG0 s40p
        :ARG1 (s40d / 军中 :mod 第一 :mod 青年)
        :ARG2 (s40e / individual-person :name (s40en / name :op1 "于海"))
        :aspect performance)
    :op3 (s40f / 称-02
        :ARG0 s40p
        :ARG1 (s40g / 动作 :mod 指挥 :mod 朴实 :mod 大方 :mod 严谨 :mod 适度)
        :aspect performance)
    :op4 (s40h / 誉为-01
        :ARG0 (s40i / 乐评界)
        :ARG1 (s40j / individual-person :name (s40jn / name :op1 "于海"))
        :ARG2 (s40k / 指挥家 :mod 军旅 :mod 人气 :mod 影响力)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1g3)
               (document-creation-time :before s2t)
               (document-creation-time :overlap s2c)
               (document-creation-time :before s3a)
               (document-creation-time :before s4z)
               (document-creation-time :before s5q)
               (document-creation-time :before s6b)
               (document-creation-time :before s7j)
               (document-creation-time :before s8m)
               (document-creation-time :before s9v)
               (document-creation-time :before s10b)
               (document-creation-time :before s11d)
               (document-creation-time :before s12b)
               (document-creation-time :before s13c)
               (document-creation-time :before s14e)
               (document-creation-time :before s15a)
               (document-creation-time :before s16b)
               (document-creation-time :before s17a)
               (document-creation-time :before s18a)
               (document-creation-time :before s19b)
               (document-creation-time :before s20b)
               (document-creation-time :before s21b)
               (document-creation-time :before s22a)
               (document-creation-time :before s23b)
               (document-creation-time :before s24b)
               (document-creation-time :before s25c)
               (document-creation-time :before s26b)
               (document-creation-time :before s27b)
               (document-creation-time :before s28a)
               (document-creation-time :before s29a)
               (document-creation-time :before s30a)
               (document-creation-time :before s31a)
               (document-creation-time :before s32a)
               (document-creation-time :before s33a)
               (document-creation-time :before s34b)
               (document-creation-time :before s35a)
               (document-creation-time :before s36a)
               (document-creation-time :before s37b)
               (document-creation-time :before s38b)
               (document-creation-time :before s39a)
               (document-creation-time :before s40b)
               (s1d :contained root)
               (s1g3 :overlap s1d)
               (s1k :overlap s1d)
               (s2d1 :overlap s2t)
               (s2d2 :overlap s2t)
               (s5dy :overlap s5q)
               (s6d :overlap s6b)
               (s7nj :overlap s7j)
               (s8yr :overlap s8m)
               (s9d :overlap s9v)
               (s11t :overlap s11d)
               (s20t1 :overlap s20b)
               (s20t2 :overlap s20b)
               (s26t :overlap s26b)
               (s26e :overlap s26d)
               (s35e :contained root)
               (s38d :overlap s38b)
               (s39t :overlap s39a)
               (s40t :contained root))
    :modal ((root :modal author)
            (author :full-affirmative s1i1)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1g3)
            (author :full-affirmative s1k)
            (author :full-affirmative s2t)
            (author :full-affirmative s2c)
            (author :full-affirmative s3i)
            (author :full-affirmative s3e)
            (author :full-affirmative s4t)
            (author :full-affirmative s4z)
            (author :full-affirmative s5q)
            (author :full-affirmative s5r)
            (author :full-affirmative s5cy)
            (author :full-affirmative s6b)
            (author :full-affirmative s6e)
            (author :full-affirmative s6f)
            (author :full-affirmative s7j)
            (author :full-affirmative s7k)
            (author :full-affirmative s7yy)
            (author :full-affirmative s8m)
            (author :full-affirmative s8z)
            (author :full-affirmative s9v)
            (author :full-affirmative s9g)
            (author :full-affirmative s10b)
            (author :full-affirmative s10l)
            (author :full-affirmative s11d)
            (author :full-affirmative s11e)
            (author :full-affirmative s12b)
            (author :full-affirmative s12x)
            (author :full-affirmative s13c)
            (author :full-affirmative s13e)
            (author :full-affirmative s14e)
            (author :full-affirmative s14l)
            (author :full-affirmative s15a)
            (author :full-affirmative s16b)
            (author :full-affirmative s16d)
            (author :full-affirmative s17a)
            (author :full-affirmative s18a)
            (author :full-affirmative s19b)
            (author :full-affirmative s19e)
            (author :full-affirmative s20b)
            (author :full-affirmative s20k)
            (author :full-affirmative s20q)
            (author :full-affirmative s21b)
            (author :full-affirmative s21c)
            (author :full-affirmative s22a)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s24b)
            (author :full-affirmative s24z)
            (author :full-affirmative s25c)
            (author :full-affirmative s26b)
            (author :full-affirmative s26c)
            (author :full-affirmative s26d)
            (author :full-affirmative s27b)
            (author :full-affirmative s27c)
            (author :full-affirmative s28a)
            (author :full-affirmative s29a)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (author :full-affirmative s32a)
            (author :full-affirmative s33a)
            (author :full-affirmative s34b)
            (author :full-affirmative s35a)
            (author :full-affirmative s36a)
            (author :full-affirmative s37b)
            (author :full-affirmative s38b)
            (author :full-affirmative s39a)
            (author :full-affirmative s40b))
    :coref ((s1p :same-entity s2i)
            (s2i :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s21p)
            (s21p :same-entity s22p)
            (s22p :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s29q)
            (s33p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s39d)
            (s39d :same-entity s40en)
            (s11o :same-entity s12t)
            (s1jl :same-entity s11o)
            (s11o :same-entity s13j)
            (s13j :same-entity s14j)
            (s14j :same-entity s20mo)
            (s20mo :same-entity s26o)
            (s26o :same-entity s27o)
            (s27o :same-entity s24o)
            (s20l :subset-of s20mo))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i1 / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "日照")
                :place (s1pv / province
                    :name (s1n3 / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1g / 指挥家
            :mod (s1j / 军旅)
            :place (s1co / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1gc / 指挥
            :mod (s1gu / 国家)
            :mod (s1lv / 一级))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1ra / 军衔
            :mod (s1sj / 少将)
            :mod (s1lj / 陆军))
        :aspect state)
    :op5 (s1g2 / 毕业-01
        :ARG0 s1p
        :ARG1 (s1u / and
            :op1 (s1u1 / university
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1ao / armed-organization
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2t / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2l / and
            :op1 (s2y / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG1 s2i
                    :ARG2 (s2ao / armed-organization
                        :name (s2n / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s2zh / 指挥
                :ARG3-of s2h)
            :op3 (s2dz / 队长
                :mod (s2yd / 乐队)
                :ARG3-of s2h)
            :op4 (s2fd / 团长
                :mod (s2f / 副)
                :ARG3-of s2h)
            :op5 (s2tz / 团长
                :ARG3-of s2h))
        :duration (s2j / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect performance)
    :op2 (s2c / 现任-01
        :ARG0 s2i
        :ARG1 (s2z / 总监
            :mod (s2yy / 音乐)
            :ARG3-of s2h)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3r / and
            :op1 (s3w1 / 委员
                :ord (and
                    :op1 (s3o1 / ordinal-entity :value 11 :unit 届)
                    :op2 (s3o2 / ordinal-entity :value 12 :unit 届))
                :ARG3-of (s3h1 / have-org-role-91
                    :ARG1 s3p
                    :ARG2 (s3po / political-organization
                        :name (s3pn / name :op1 "全国" :op2 "政协"))))
            :op2 (s3w2 / 委员
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG1 s3p
                    :ARG2 (s3wl / association
                        :name (s3wn / name :op1 "全国" :op2 "文联"))))
            :op3 (s3w3 / 主席
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG1 s3p
                    :ARG2 (s3xh / organization
                        :name (s3xn / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))))
            :op4 (s3w4 / 理事
                :ARG3-of (s3h4 / have-org-role-91
                    :ARG1 s3p
                    :ARG2 (s3yj / association
                        :name (s3yn / name :op1 "中国" :op2 "音乐家" :op3 "协会")))))
        :mod (s3t / 同时)
        :mod (s3al / 也)
        :aspect state)
    :op2 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3jt / 津贴
            :mod (s3zf / 政府)
            :mod (s3ts / 特殊)
            :ARG1-of (s3fp / 颁发-01
                :ARG0 (s3gg / government-organization
                    :name (s3gn / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 知名-01
    :ARG0 (s4p / individual-person :name (s4n / name :op1 "于海"))
    :reason (s4e / 担任-01
        :ARG0 s4p
        :ARG1 (s4g / 指挥
            :mod (s4y / 演奏
                :mod (s4gj / 国歌))
            :topic (s4hd / 活动
                :mod (s4qq / 庆典
                    :mod (s4gg / 国家)
                    :mod (s4zd / 重大))))
        :mod (s4z / 曾)
        :frequency (s4f / 多次)
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5ta / 提案
            :topic (s5lf / 立法-01
                :affectee (s5gg / 国歌)
                :aspect performance))
        :temporal (s5hh / 后
            :op1 (s5q / 当选-01
                :ARG0 s5p
                :ARG1 (s5w / 委员
                    :ARG3-of (s5h / have-org-role-91
                        :ARG1 s5p
                        :ARG2 (s5o / political-organization
                            :name (s5on / name :op1 "全国" :op2 "政协"))))
                :temporal (s5d / date-entity :year 2008)
                :aspect performance))
        :duration (s5y / temporal-quantity :quant 10 :unit 年)
        :mod (s5lx / 连续)
        :mod (s5du / 都)
        :place (s5mt / 会议
            :mod s5o)
        :aspect habitual)
    :op2 (s5c / 成为-01
        :ARG0 s5p
        :ARG1 (s5rj / 人
            :mod (s5zy / 主要)
            :ARG0-of (s5jy / 建议-01
                :ARG1 s5lf))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6o / 出生-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6cn / name :op1 "日照")
            :place (s6pv / province
                :name (s6pn / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6gx / city
            :name (s6gxn / name :op1 "高密"))
        :aspect process)
    :op3 (s6x / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6cy / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 参加-01
        :ARG0 (s7p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s7xd / 宣传队
            :mod (s7xx / 学校))
        :temporal (s7sh / 时
            :op1 (s7xg / 年级
                :mod (s7xs / 小学)
                :ord (and
                    :op1 (s7o3 / ordinal-entity :value 3)
                    :op2 (s7o4 / ordinal-entity :value 4))))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7p
        :ARG1 (s7zx / 自学-01
            :ARG0 s7p
            :ARG1 (s7ys / 乐器
                :mod (s7mz / 民族)
                :example (and
                    :op1 (s7zd / 竹笛)
                    :op2 (s7kq / 口琴)
                    :op3 (s7eh / 二胡)
                    :op4 (s7d / 等)))
            :aspect process)
        :mod (s7b / 并)
        :aspect performance)
    :op3 (s7yy / 演奏-01
        :ARG0 s7p
        :ARG1 (s7lg / and
            :op1 (s7yg / 语录歌)
            :op2 (s7pd / 片段
                :mod (s7ybx / 样板戏)))
        :instrument (s7yl / 乐器
            :quant (s7yi / 一些))
        :temporal (s7dd / 当时)
        :mod (s7yj / 已经)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8w / 为主-00
        :ARG1 (s8x / and
            :op1 (s8xx / 学习-01
                :ARG0 (s8p / individual-person :refer-person 3rd :refer-number singular)
                :ARG1 (s8mu / 音乐)
                :aspect process)
            :op2 (s8ll / 了解-01
                :ARG0 s8p
                :ARG1 s8mu
                :aspect state))
        :ARG2 (s8m / 摸索-01
            :ARG0 s8p
            :aspect process)
        :mod (s8zy / 主要)
        :temporal (s8yn / 幼年)
        :aspect state)
    :op2 (s8j / 尽显-00
        :ARG1 (s8tf / 天赋
            :mod (s8yy / 音乐)
            :possessor s8p)
        :temporal (s8zh / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9ag / temporal-quantity :quant 13 :unit 岁))
        :ARG1 (s9nl / 年龄)
        :temporal (s9b / 底
            :part-of (s9d / date-entity :year 1968))
        :aspect performance)
    :op2 (s9r / 报名-01
        :ARG0 s9p
        :purpose (s9cj / 参加-01
            :ARG0 s9p
            :ARG1 (s9bg / 兵
                :topic (s9gc / 工程)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10tg / 通过-03
        :ARG0 (s10p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s10ar / and
            :op1 (s10tj / 体检-01
                :ARG0 s10p
                :aspect performance)
            :op2 (s10zs / 政审-00
                :ARG0 s10p
                :aspect performance))
        :mod (s10qb / 全部)
        :aspect performance)
    :ARG2 (s10lq / 录取-01
        :ARG1 s10p
        :polarity -
        :reason (s10mz / 满-02
            :ARG0 s10p
            :ARG1 (s10yq / 要求
                :mod (s10nl / 年龄))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11c / 到-01
        :ARG0 (s11ao / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11pv / province
            :name (s11pn / name :op1 "山东"))
        :purpose (s11z / 招生-01
            :ARG0 s11ao
            :aspect performance)
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11x / city
            :name (s11xn / name :op1 "高密")
            :mod (s11w / 整个))
        :ARG2 (s11mm / 名额
            :quant 8
            :unit 个)
        :mod (s11o / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / 入选-01
        :ARG0 (s12p / individual-person :name (s12n / name :op1 "于海"))
        :polarity -
        :reason (s12c / 导致-01
            :ARG0 (s12ka / 咳嗽-00)
            :ARG1 (s12x / exist-91
                :ARG1 (s12lb / 肺部)
                :ARG2 (s12gh / 钙化点))
            :aspect performance)
        :aspect performance)
    :ARG2 (s12d / 接到-01
        :ARG0 s12p
        :ARG1 (s12t / 通知
            :ARG0-of (s12lr / 让-02
                :ARG1 s12p
                :ARG2 (s12ch / 体检-01
                    :ARG0 s12p
                    :frequency (s12z / 再次)
                    :aspect performance)))
        :temporal (s12h / 后
            :mod (s12ds / 数天))
        :reason (s12ec / 空缺-01
            :ARG0 (s12m / 名额
                :quant 1
                :unit 个
                :place (s12cy / county
                    :name (s12cyn / name :op1 "临县")))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13c / consecutive
        :op1 (s13t / 通过-03
            :ARG0 (s13p / individual-person :refer-person 3rd :refer-number singular)
            :ARG1 (s13tj / 体检-01
                :ARG0 s13p
                :aspect performance)
            :mod (s13sx / 顺利)
            :temporal (s13dz / 当时)
            :aspect performance)
        :op2 (s13k / 考入-01
            :ARG0 s13p
            :ARG1 (s13ao / armed-organization
                :name (s13n / name :op1 "解放军" :op2 "军乐团"))
            :mod (s13cg / 成功)
            :reason (s13pj / 凭借-01
                :ARG0 s13p
                :ARG1 (s13bj / and
                    :op1 (s13qq / 努力
                        :possessor s13p)
                    :op2 (s13tl / 天赋
                        :possessor s13p)))
            :aspect performance))
    :op2 (s13m / 满-02
        :ARG0 s13p
        :ARG1 (s13y / temporal-quantity :quant 15 :unit 岁)
        :polarity -
        :aspect state)
    :temporal (s13hl / 后来))

# ::snt 14
# sentence level graph:
(s14a / 开始-01
    :ARG0 (s14p / individual-person :name (s14n / name :op1 "于海"))
    :ARG1 (s14xx / 学习-01
        :ARG0 s14p
        :ARG1 (s14mu / 音乐)
        :mod (s14zh / 正式)
        :aspect process)
    :mod (s14c / 才)
    :temporal (s14h / 后
        :op1 (s14k / 考入-01
            :ARG0 s14p
            :ARG1 (s14ao / armed-organization
                :name (s14nn / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 接触-00
    :ARG0 (s15p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s15y / 乐器
        :mod (s15x / 西洋))
    :polarity -
    :mod (s15w / 完全)
    :temporal (s15bf / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15jx / 家乡)
            :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16sd / 吹奏-00
        :ARG0 (s16p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s16dr / 单簧管))
    :ARG2 s16p
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16jd / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17h / have-91
            :ARG1 (s17xs / 学员
                :part-of (s17ao / armed-organization
                    :name (s17n / name :op1 "解放军" :op2 "军乐团")))
            :ARG2 (s17sj / 时间
                :mod (s17zy / 专业)
                :duration (s17lx / temporal-quantity
                    :quant 1
                    :unit 小时
                    :mod (s17bd / 不到)))
            :mod (s17zc / 只)
            :frequency (s17tt / 天
                :mod (s17mz / 每))
            :reason (s17cy / 处于-01
                :ARG1 (s17sq / 时期
                    :mod (s17wh / 文化)
                    :mod (s17dg / 大革命))
                :temporal (s17ds / 当年)
                :aspect state)
            :aspect state)
        :ARG2 (s17ad / and
            :op1 (s17yo / 利用-01
                :ARG0 (s17p / individual-person :refer-person 3rd :refer-number singular)
                :ARG1 (s17bt / 时间
                    :possessor (s17bl / 别人)
                    :ARG1-of (s17xq / 休息-01
                        :ARG0 s17bl))
                :purpose (s17lt / 练习-01
                    :ARG0 s17p
                    :ARG1 (s17dr / 单簧管)
                    :manner (s17tou / 偷偷)
                    :aspect performance)
                :mod (s17ye / 也)
                :aspect performance)
            :op2 (s17xy / 学习-01
                :ARG0 s17p
                :ARG1 (s17lk / and
                    :op1 (s17sj2 / 视唱-00)
                    :op2 (s17ll / 练耳-00)
                    :op3 (s17lt2 / 理论
                        :mod (s17mu / 音乐)))
                :aspect process))))

# ::snt 18
# sentence level graph:
(s18m / 掌握-01
    :ARG0 (s18p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18yy / 要领
        :mod (s18xy / 乐器
            :mod (s18sy / 西洋)))
    :reason (s18w / 凭借-01
        :ARG0 s18p
        :ARG1 (s18wx / and
            :op1 (s18qq / 勤奋)
            :op2 (s18wy / 悟性)))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19p / individual-person :name (s19n / name :op1 "于海"))
        :temporal (s19x / 中
            :op1 (s19k / 考核-00
                :mod (s19z / 之后)))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19jd / 阶段
            :mod (s19yx / 院校)
            :mod (s19zq / 正规)
            :mod (s19jj / 紧张)
            :ARG1-of (s19xx / 学习-01
                :ARG0 s19p))
        :temporal (s19h / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20t / 任-01
        :ARG0 (s20p / individual-person :name (s20n / name :op1 "于海"))
        :ARG1 (s20l / and
            :op1 (s20y / 演奏员
                :ARG3-of (s20h1 / have-org-role-91
                    :ARG1 s20p
                    :ARG2 (s20ao / armed-organization
                        :name (s20an / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s20zh / 指挥
                :ARG3-of s20h1)
            :op3 (s20dz / 队长
                :mod (s20yd / 乐队)
                :ARG3-of s20h1)
            :op4 (s20fd / 团长
                :mod (s20f / 副)
                :ARG3-of s20h1))
        :mod (s20xd / 先后)
        :duration (s20j / 间
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :aspect performance)
    :op2 (s20c / 出任-01
        :ARG0 s20p
        :ARG1 (s20tz / 团长
            :ARG3-of (s20h2 / have-org-role-91
                :ARG1 s20p
                :ARG2 (s20ao2 / armed-organization
                    :name (s20n2 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20bz / 不再-01
        :ARG0 (s20dr / 担任-01
            :ARG0 s20p
            :ARG1 (s20tz2 / 团长
                :ARG3-of s20h2)
            :aspect performance)
        :temporal (s20zq / 至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21z / 自办-01
        :ARG0 (s21i / implicit-argument)
        :ARG1 (s21o / organization
            :name (s21on / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21i
        :ARG2 (s21zc / 主席
            :ord (ordinal-entity :value 1)
            :ARG3-of (s21h / have-org-role-91
                :ARG1 s21i
                :ARG2 s21o))
        :mod (s21b / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 举办-01
    :ARG0 (s22i / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23p0 / 放到-01
        :ARG0 (s23p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力
            :quant (s23m / 更多))
        :ARG2 (s23ag / and
            :op1 (s23tg / 推广-01
                :ARG1 (s23gy / 管乐))
            :op2 (s23pj / 普及-01
                :ARG1 s23gy))
        :temporal (s23h / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23ju / 举办-01
        :ARG0 s23p
        :ARG1 (s23jz / 讲座
            :mod (s23yy / 音乐)
            :mod (s23pu / 普及))
        :place (s23gx / 高校
            :mod (s23gd / 各大))
        :mod (s23xx / 先后)
        :aspect performance)
    :op3 (s23dq / 带队-01
        :ARG0 s23p
        :ARG1 (s23yc / 演出-01
            :ARG0 s23p
            :place (and
                :op1 (s23bd / 部队)
                :op2 (s23xk / 学校)
                :op3 (s23jg / 机关)
                :op4 (s23cc / 厂矿))
            :place (s23dd / 地方
                :mod (s23qg / 全国)
                :mod (s23ge / 各地))
            :aspect performance)
        :frequency (s23cy / 经常)
        :aspect performance)
    :op4 (s23hh / 欢迎-01
        :ARG1 s23p
        :mod (s23rl / 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24c1 / 担任-01
        :ARG0 (s24p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24l / and
            :op1 (s24zx / 执委
                :ARG3-of (s24h1 / have-org-role-91
                    :ARG1 s24p
                    :ARG2 (s24o / organization
                        :name (s24on / name :op1 "解放军" :op2 "艺术" :op3 "系列"))))
            :op2 (s24fz / 主任
                :mod (s24ff / 副)
                :ARG3-of s24h1))
        :mod (s24hh / 还)
        :aspect performance)
    :op2 (s24c2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24pj / 评委
            :quant (s24xu / 许多)
            :topic (s24bs / 比赛
                :mod (s24gm / 音乐)
                :mod (s24qg / 全国性)))
        :aspect performance)
    :op3 (s24g / 赴-01
        :ARG0 s24p
        :ARG1 (s24gu / 国外)
        :purpose (s24c3 / 担任-01
            :ARG0 s24p
            :ARG1 (s24pk / 评委
                :topic (s24gj / 大赛
                    :mod (s24gt / 国际)
                    :mod (s24gx / 管乐)))
            :aspect performance)
        :frequency (s24dd / 多次)
        :aspect performance)
    :op4 (s24ej / 聘-01
        :ARG0 (s24jy / 教育部)
        :ARG1 s24p
        :ARG2 (s24cm / 常委
            :ARG3-of (s24h2 / have-org-role-91
                :ARG1 s24p
                :ARG2 (s24gc / government-organization
                    :name (s24gn / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24dt / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i / identity-91
        :ARG1 (s25p / individual-person :name (s25n / name :op1 "于海"))
        :ARG2 (s25j / 教授
            :mod (s25jz / 兼职)
            :place (s25dx / 大学
                :quant (s25sh / 十余)
                :unit (s25u / 所)
                :example (and
                    :op1 (s25a1 / university
                        :name (s25n1 / name :op1 "北京" :op2 "大学"))
                    :op2 (s25a2 / university
                        :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                    :op3 (s25a3 / university
                        :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                    :op4 (s25d / 等))))
        :mod (s25yy / 也)
        :aspect state)
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (s25h / 活动
            :mod (s25dh / 大型)
            :example (and
                :op1 (s25f1 / festival
                    :name (s25fn / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25fn2 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                :op3 (s25f3 / 夏令营
                    :mod (s25zq / 中国)
                    :mod (s25qd / 青岛)
                    :mod (s25qn / 青少年)
                    :mod (s25gl / 管乐))
                :op4 (s25d2 / 等)))
        :aspect performance)
    :op3 (s25dd / 担任-01
        :ARG0 s25p
        :ARG1 (s25zz / 总监
            :mod (s25yt / 艺术))
        :mod (s25bb / 并)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26q / 当选-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ord (ordinal-entity :value 11 :unit 届)
            :ARG3-of (s26h / have-org-role-91
                :ARG1 s26p
                :ARG2 (s26o / political-organization
                    :name (s26on / name :op1 "全国" :op2 "政协"))))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26p
        :ARG1 (s26zj / 政界)
        :purpose (s26cy / 参政-01
            :ARG0 s26p
            :aspect performance)
        :temporal (s26ct / 从此)
        :aspect performance)
    :op3 (s26l / 连任-01
        :ARG0 s26p
        :ARG1 (s26w2 / 委员
            :ARG3-of (s26h2 / have-org-role-91
                :ARG1 s26p
                :ARG2 s26o))
        :temporal (s26d2 / date-entity :year 2013)
        :mod (s26bi / 并)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27t / 提出-01
        :ARG0 (s27p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s27ta / 提案
            :topic (s27lf / 立法-01
                :affectee (s27gg / 国歌)
                :aspect performance))
        :temporal (s27hh / 后
            :op1 (s27q / 当选-01
                :ARG0 s27p
                :ARG1 (s27w / 委员
                    :ARG3-of (s27h / have-org-role-91
                        :ARG1 s27p
                        :ARG2 (s27o / political-organization
                            :name (s27on / name :op1 "全国" :op2 "政协"))))
                :temporal (s27d / date-entity :year 2008)
                :aspect performance))
        :duration (s27y / temporal-quantity :quant 10 :unit 年)
        :mod (s27lx / 连续)
        :mod (s27du / 都)
        :place (s27mt / 会议
            :mod s27o)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / 表示-01
    :ARG0 (s28p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28l / 乱象
            :quant (s28yi / 一些)
            :example (and
                :op1 (s28g / 改变-01
                    :manner (s28sy / 随意)
                    :ARG1 (s28sd / 速度
                        :possessor (s28gj / 国歌))
                    :aspect performance)
                :op2 (s28xx / 嬉笑-00
                    :temporal (s28ys / 时
                        :op1 (s28yc / 演唱-00
                            :ARG1 s28gj
                            :aspect performance))
                    :aspect performance)
                :op3 (s28db / 打闹-00
                    :aspect performance)
                :op4 (s28bf / 播放-01
                    :ARG1 s28gj
                    :place (s28bx / 活动
                        :mod (s28hs / 婚丧)
                        :mod (s28sy2 / 商业))
                    :aspect performance)))
        :temporal (s28jn / 近年来)
        :aspect performance)
    :place (s28hs2 / 会上)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29a / have-example-91
    :ARG1 (s29b / 作出-01
        :ARG0 (s29p / 人
            :quant (s29yi / 一些))
        :ARG1 (s29xg / 行为
            :topic (s29gj / 国歌)
            :mod (s29mm / and
                :op1 (s29bu / 不尊重-00
                    :ARG1 s29gj)
                :op2 (s29ev / 亵渎-01
                    :ARG1 s29gj)
                :op3 (s29ho / 侮辱-01
                    :ARG1 s29gj
                    :mod (s29sh / 甚至))))
        :aspect performance)
    :ARG2 (s29cz / 篡改-01
        :ARG0 (s29p2 / 人
            :quant (s29yi2 / 一些))
        :ARG1 s29gj
        :ARG2 (s29gx / 歌
            :mod (s29ec / 二奶)
            :example (and
                :op1 (s29cy / 歌
                    :mod (s29sg / 炒股))
                :op2 (s29dg / 等)))
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30g / 经历-01
        :ARG0 (s30gj / 国歌)
        :ARG1 (s30bd / 变动
            :quant (s30jc / 几次))
        :place (s30ls / 历史)
        :aspect performance)
    :op2 (s30hm / have-mod-91
        :ARG1 (s30bb / 版本
            :mod (s30yp / 乐谱))
        :ARG2 (s30tn / 统一-00
            :polarity -)
        :aspect state)
    :op3 (s30hv / have-91
        :polarity -
        :ARG1 s30gj
        :ARG2 (s30sb / 标准
            :mod (s30tn2 / 统一-00))
        :topic (s30fm / 方面
            :mod (and
                :op1 (s30ss / 速度
                    :mod (s30cz / 唱奏))
                :op2 (s30lp / 力度)))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31v / 看到-01
        :ARG0 (s31p / individual-person :name (s31n / name :op1 "于海"))
        :ARG1 (s31m / 音乐家
            :quant (s31yi / 一位)
            :age (s31ag / 多
                :op1 70)
            :mod (s31ld / 老)
            :ARG0-of (s31fa / 发现-01
                :ARG1 (s31xw / 新闻
                    :topic (s31ce / 错误
                        :quant (s31jj / 几十)
                        :part-of (s31bp / 版本
                            :mod (s31qp / 曲谱)
                            :mod (s31gj2 / 国歌))))
                :aspect performance))
        :temporal (s31sh / 时
            :op1 (s31tj / 初审-01
                :ARG1 (s31gf / 草案
                    :mod (s31gfa / 国歌法))
                :ARG2 (s31rc / 常委会
                    :mod (s31qz / 人大))
                :temporal (s31d / date-entity :year 2017 :month 6)
                :aspect performance))
        :aspect performance)
    :op2 (s31b / 表示-01
        :ARG0 s31p
        :ARG1 (s31hm / have-mod-91
            :ARG1 (s31xx / 现象
                :mod (s31zh / 这些))
            :ARG2 (s31yg / 应该-00
                :polarity -
                :degree (s31tai / intensifier)))
        :mod (s31bn / 并)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / 表示-01
    :ARG0 (s32p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s32c / 存在-01
        :ARG1 (s32y / 问题)
        :topic (s32yy / 意识
            :mod (s32jy / 教育)
            :possessor (s32gj / 国歌))
        :mod (s32al / 也)
        :temporal (s32dg / 当时)
        :aspect state)
    :temporal (s32sh / 时
        :op1 (s32fb / 发表-01
            :ARG0 s32p
            :ARG1 (s32wz / 文章)
            :place (s32np / newspaper
                :name (s32nn / name :op1 "中国" :op2 "艺术" :op3 "报"))
            :aspect performance))
    :mod (s32hh / 还)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / consecutive
    :op1 (s33c / 认为-01
        :ARG0 (s33p / individual-person :name (s33n / name :op1 "于海"))
        :ARG1 (s33and / and
            :op1 (s33i / identity-91
                :ARG1 (s33g / 国歌)
                :ARG2 (s33v / 声音
                    :mod (s33gj / 国家)
                    :ord (ordinal-entity :value 1))
                :aspect state)
            :op2 (s33i2 / identity-91
                :ARG1 s33g
                :ARG2 (s33b / 标志
                    :mod (s33sy / 声音
                        :mod (s33gj2 / 国家)))
                :aspect state)
            :op3 (s33bh / 保护-01
                :ARG0 (s33fa / 法律)
                :ARG1 s33g
                :mod (s33lm / 理应)
                :aspect performance))
        :mod (s33wh / 为此)
        :aspect performance)
    :op2 (s33mb / 必须-01
        :ARG0 (s33li / 立法-01
            :ARG0 s33p
            :purpose (s33bh2 / 保护-01
                :ARG1 s33g
                :aspect performance)
            :aspect performance)))

# ::snt 34
# sentence level graph:
(s34a / 希望-01
    :ARG0 (s34p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s34r / 反映-01
        :ARG0 (s34gj / 国歌)
        :ARG1 (s34and / and
            :op1 (s34m / 精神
                :mod (s34mz / 民族))
            :op2 (s34q / 情结
                :mod (s34aq / 爱国)
                :mod (s34zz / 主义))
            :op3 (s34g2 / 故事
                :mod (s34zh / 中国)))
        :manner (s34l / 立法-01
            :ARG0 s34p
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35a / 表决-01
    :ARG0 (s35hu / 会议
        :mod (s35qq / 全体)
        :ord (ordinal-entity :value 3 :unit 次)
        :part-of (s35hh / 会议
            :ord (ordinal-entity :value 29 :unit 次)
            :part-of (s35ga / government-organization
                :name (s35gn / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会"))))
    :ARG1 (s35tg / 通过-01
        :ARG1 (s35lw / law
            :name (s35ln / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
        :aspect performance)
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36w / 写下-01
    :ARG0 (s36p / individual-person :name (s36n / name :op1 "于海"))
    :ARG1 (s36f / 感慨
        :ARG1-of (identity-91
            :ARG2 (s36c / and
                :op1 (have-91
                    :ARG1 (s36gj / 国歌)
                    :ARG2 (s36g / 故事
                        :mod (s36zh / 中国)))
                :op2 (have-91
                    :ARG1 s36gj
                    :ARG2 (s36ms / 精神
                        :mod (s36mz / 民族)))
                :op3 (s36lp / 喝彩-01
                    :ARG0 s36p
                    :ARG1 (s36li / 立法-01
                        :affectee (s36gj2 / 国歌
                            :possessor (s36we / person :refer-person 1st :refer-number plural))
                        :mod (s36zx / 终于)
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36d / 后
        :op1 (s36y / 宣布-01
            :ARG1 (s36tg / 通过-01
                :ARG1 (s36l / law
                    :name (s36ln / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
                :aspect performance)
            :aspect performance))
    :mod (s36also / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 呼吁-01
    :ARG0 (s37p / individual-person :name (s37n / name :op1 "于海"))
    :ARG2 (s37l / 让-02
        :ARG1 (s37k / 孩子
            :quant (s37mo / 更多))
        :ARG2 (s37xi / 喜欢-01
            :ARG0 s37k
            :ARG1 (s37ya / 艺术
                :mod (s37gy / 管乐))
            :aspect state)
        :aspect performance)
    :mod (s37ya2 / 也)
    :mod (s37ce / 曾)
    :place (s37hs / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38p1 / 评为-01
        :ARG1 (s38p / individual-person :name (s38n / name :op1 "于海"))
        :ARG2 (s38aw / award
            :name (s38an / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年")
            :ord (ordinal-entity :value 4 :unit 届))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38pj / 评选-01
        :ARG0 (s38mg / magazine
            :name (s38mn / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38rw / 人物
            :mod (s38yy / 年度)
            :mod (s38mu / 音乐)
            :mod (s38zh2 / 中国))
        :ARG2 s38p
        :temporal (s38y9 / date-entity :year 2009)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / 授予-01
    :ARG0 (s39zb / 政治部
        :mod (s39zz / 总)
        :part (s39ao / armed-organization
            :name (s39an / name :op1 "解放军")))
    :ARG1 (s39aw / award
        :name (s39awn / name :op1 "德艺双馨" :op2 "的" :op3 "名师" :op4 "名家"))
    :ARG2 (s39i / implicit-argument)
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40pj / 评价-02
        :ARG0 (s40np / newspaper
            :name (s40nn / name :op1 "解放军报")
            :ARG1-of (s40cb / 出版-01
                :temporal (s40dd / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40tl / publication
            :name (s40tn / name :op1 "军中" :op2 "第一" :op3 "青年" :op4 "指挥"))
        :ARG2 (s40p / individual-person :name (s40n / name :op1 "于海"))
        :aspect performance)
    :op2 (s40cy / 称-02
        :ARG0 s40np
        :ARG1 (s40cn / and
            :op1 (have-mod-91
                :ARG1 (s40dz / 动作
                    :mod (s40zh / 指挥))
                :ARG2 (s40sp / 朴实大方))
            :op2 (have-mod-91
                :ARG1 s40dz
                :ARG2 (s40sj / 适度严谨))
            :op3 (have-mod-91
                :ARG1 s40p
                :ARG2 (s40rz / 柔中有刚))
            :op4 (s40bk / 闪烁着
                :ARG1 (s40sh / 活力与光彩
                    :mod (s40sm / 生命))))
        :aspect performance)
    :op3 (s40yw / 誉为-01
        :ARG0 (s40yl / 乐评界)
        :ARG1 s40p
        :ARG2 (s40zj / 指挥家
            :mod (s40jr / 军旅)
            :place (s40gn / 国内)
            :ARG1-of (have-mod-91
                :ARG2 (and
                    :op1 (s40pq / 人气)
                    :op2 (s40ns / 影响力))))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
               (s1k :before s1g2)
               (root :contained s1d)
               (s1d :overlap s1k)
               (document-creation-time :before s2t)
               (document-creation-time :overlap s2c)
               (root :contained s2d1)
               (root :contained s2d2)
               (s2d1 :overlap s2t)
               (s2d2 :overlap s2t)
               (document-creation-time :overlap s3e)
               (s3e :before s3fp)
               (document-creation-time :overlap s4a)
               (document-creation-time :before s4e)
               (document-creation-time :before s5t)
               (s5t :before s5q)
               (root :contained s5d)
               (s5d :overlap s5q)
               (s5t :overlap s5lf)
               (s5t :overlap s5c)
               (s5c :overlap s5jy)
               (document-creation-time :before s6o)
               (s6o :overlap s6x)
               (s6g :before s6o)
               (root :contained s6d)
               (s6d :overlap s6o)
               (document-creation-time :before s7c)
               (s7k :before s7c)
               (s7k :overlap s7zx)
               (s7k :overlap s7yy)
               (document-creation-time :before s8w)
               (s8w :overlap s8xx)
               (s8j :before s8w)
               (root :contained s9d)
               (s9d :overlap s9v)
               (document-creation-time :before s9v)
               (s9r :before s9v)
               (s9r :overlap s9cj)
               (document-creation-time :before s10tg)
               (s10lq :before s10tg)
               (s10lq :overlap s10mz)
               (document-creation-time :before s11c)
               (root :contained s11d)
               (s11d :overlap s11c)
               (s11c :overlap s11z)
               (document-creation-time :before s12d)
               (s12a :before s12c)
               (s12d :before s12a)
               (s12d :overlap s12ec)
               (s12d :overlap s12lr)
               (s12c :overlap s12ka)
               (document-creation-time :before s13t)
               (s13k :before s13t)
               (s13k :overlap s13pj)
               (s13k :overlap s13m)
               (document-creation-time :before s14a)
               (s14a :overlap s14xx)
               (s14a :before s14k)
               (document-creation-time :before s15a)
               (s15a :before s15l)
               (document-creation-time :before s16a)
               (s16a :before s16j)
               (s16a :overlap s16sd)
               (document-creation-time :before s17yo)
               (s17yo :overlap s17lt)
               (s17yo :overlap s17xy)
               (s17yo :overlap s17h)
               (s17h :overlap s17cy)
               (document-creation-time :before s18m)
               (s18m :overlap s18w)
               (document-creation-time :before s19t)
               (s19t :overlap s19k)
               (s19j :before s19t)
               (document-creation-time :before s20t)
               (s20c :before s20t)
               (s20bz :before s20c)
               (root :contained s20d1)
               (root :contained s20d2)
               (root :contained s20d3)
               (root :contained s20d4)
               (s20d1 :overlap s20t)
               (s20d2 :overlap s20t)
               (s20d3 :overlap s20c)
               (s20d4 :overlap s20bz)
               (document-creation-time :before s21z)
               (s21t :before s21z)
               (root :contained s21d)
               (s21d :overlap s21z)
               (s21z :after s22a)
               (document-creation-time :before s22a)
               (document-creation-time :before s23p0)
               (s23p0 :overlap s23ag)
               (s23h :before s23p0)
               (s23ju :overlap s23p0)
               (s23dq :overlap s23p0)
               (document-creation-time :before s24c1)
               (s24c1 :overlap s24c2)
               (s24c2 :overlap s24c3)
               (s24ej :before s24c1)
               (root :contained s24dt)
               (s24dt :overlap s24ej)
               (document-creation-time :before s25c)
               (s25c :overlap s25i)
               (s25dd :overlap s25c)
               (document-creation-time :before s26q)
               (s26q :before s26j)
               (s26j :overlap s26l)
               (root :contained s26d)
               (root :contained s26d2)
               (s26d :overlap s26q)
               (s26d2 :overlap s26l)
               (document-creation-time :before s27t)
               (s27t :before s27q)
               (root :contained s27d)
               (s27d :overlap s27q)
               (document-creation-time :before s28a)
               (s28a :overlap s28c)
               (s28c :overlap s28g)
               (document-creation-time :before s31v)
               (s31v :overlap s31tj)
               (s31v :overlap s31fa)
               (root :contained s31d)
               (s31d :overlap s31tj)
               (document-creation-time :before s32a)
               (s32a :overlap s32c)
               (s32a :before s32fb)
               (document-creation-time :before s33c)
               (s33c :before s33mb)
               (s33mb :overlap s33li)
               (document-creation-time :before s34a)
               (s34a :overlap s34r)
               (s34r :overlap s34l)
               (document-creation-time :before s35a)
               (root :contained s35d)
               (s35d :overlap s35a)
               (s35a :overlap s35tg)
               (document-creation-time :before s36w)
               (s36w :overlap s36y)
               (s36y :before s36tg)
               (document-creation-time :before s37a)
               (s37a :overlap s37l)
               (s37l :overlap s37xi)
               (document-creation-time :before s38p1)
               (s38p1 :overlap s38pj)
               (root :contained s38y9)
               (root :contained s38d)
               (s38d :overlap s38p1)
               (s38y9 :overlap s38pj)
               (document-creation-time :before s39a)
               (root :contained s39d)
               (s39d :overlap s39a)
               (document-creation-time :before s40pj)
               (s40pj :overlap s40cy)
               (s40cy :overlap s40yw)
               (root :contained s40dd)
               (s40dd :overlap s40cb))
    :modal ((root :modal author)
            (author :full-affirmative s1i1)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1g2)
            (author :full-affirmative s1k)
            (author :full-affirmative s2t)
            (author :full-affirmative s2c)
            (author :full-affirmative s2h)
            (author :full-affirmative s3i)
            (author :full-affirmative s3e)
            (author :full-affirmative s3fp)
            (author :full-affirmative s4a)
            (author :full-affirmative s4e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5q)
            (author :full-affirmative s5c)
            (author :full-affirmative s5lf)
            (author :full-affirmative s5jy)
            (author :full-affirmative s6o)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7k)
            (author :full-affirmative s7zx)
            (author :full-affirmative s7yy)
            (author :full-affirmative s8w)
            (author :full-affirmative s8xx)
            (author :full-affirmative s8j)
            (author :full-affirmative s8m)
            (author :full-affirmative s9v)
            (author :full-affirmative s9r)
            (author :full-affirmative s10tg)
            (author :full-affirmative s10tj)
            (author :full-affirmative s10zs)
            (author :full-affirmative s10lq)
            (author :full-negative s10mz)
            (author :full-affirmative s11c)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-affirmative s12d)
            (author :full-negative s12a)
            (author :full-affirmative s12c)
            (author :full-affirmative s12ch)
            (author :full-affirmative s12lr)
            (author :full-affirmative s13t)
            (author :full-affirmative s13tj)
            (author :full-affirmative s13k)
            (author :full-affirmative s13pj)
            (author :full-negative s13m)
            (author :full-affirmative s14a)
            (author :full-affirmative s14xx)
            (author :full-affirmative s14k)
            (author :full-negative s15a)
            (author :full-affirmative s15l)
            (author :full-affirmative s16a)
            (author :full-affirmative s16sd)
            (author :full-affirmative s16j)
            (author :full-affirmative s17yo)
            (author :full-affirmative s17xy)
            (author :full-affirmative s17lt)
            (author :full-affirmative s17h)
            (author :full-affirmative s17cy)
            (author :full-affirmative s18m)
            (author :full-affirmative s18w)
            (author :full-affirmative s19t)
            (author :full-affirmative s19k)
            (author :full-affirmative s19j)
            (author :full-affirmative s20t)
            (author :full-affirmative s20c)
            (author :full-affirmative s20bz)
            (author :full-affirmative s20dr)
            (author :full-affirmative s21z)
            (author :full-affirmative s21t)
            (author :full-affirmative s22a)
            (author :full-affirmative s23p0)
            (author :full-affirmative s23ju)
            (author :full-affirmative s23dq)
            (author :full-affirmative s23yc)
            (author :full-affirmative s23hh)
            (author :full-affirmative s24c1)
            (author :full-affirmative s24c2)
            (author :full-affirmative s24c3)
            (author :full-affirmative s24g)
            (author :full-affirmative s24ej)
            (author :full-affirmative s25i)
            (author :full-affirmative s25c)
            (author :full-affirmative s25dd)
            (author :full-affirmative s26q)
            (author :full-affirmative s26j)
            (author :full-affirmative s26l)
            (author :full-affirmative s26cy)
            (author :full-affirmative s27t)
            (author :full-affirmative s27q)
            (author :full-affirmative s28a)
            (author :full-affirmative s28c)
            (author :full-affirmative s28g)
            (author :full-affirmative s31v)
            (author :full-affirmative s31tj)
            (author :full-affirmative s31b)
            (author :full-affirmative s32a)
            (author :full-affirmative s32c)
            (author :full-affirmative s32fb)
            (author :full-affirmative s33c)
            (author :full-affirmative s33i)
            (author :full-affirmative s33bh)
            (author :full-affirmative s33mb)
            (author :full-affirmative s33li)
            (author :full-affirmative s34a)
            (author :full-affirmative s34r)
            (author :full-affirmative s34l)
            (author :full-affirmative s35a)
            (author :full-affirmative s35tg)
            (author :full-affirmative s36w)
            (author :full-affirmative s36y)
            (author :full-affirmative s36tg)
            (author :full-affirmative s36lp)
            (author :full-affirmative s37a)
            (author :full-affirmative s37l)
            (author :full-affirmative s37xi)
            (author :full-affirmative s38p1)
            (author :full-affirmative s38pj)
            (author :full-affirmative s39a)
            (author :full-affirmative s40pj)
            (author :full-affirmative s40cy)
            (author :full-affirmative s40yw))
    :coref ((s1p :same-entity s2i)
            (s2i :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s21i)
            (s21i :same-entity s22i)
            (s22i :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s31p)
            (s31p :same-entity s32p)
            (s32p :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s39i)
            (s39i :same-entity s40p)
            (s1ao :same-entity s2ao)
            (s2ao :same-entity s11ao)
            (s11ao :same-entity s13ao)
            (s13ao :same-entity s14ao)
            (s5o :same-entity s26o)
            (s26o :same-entity s27o)
            (s5q :same-event s27q)
            (s5t :same-event s27t)
            (s5lf :same-event s27lf)
            (s5q :same-event s26q))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i5 / identity-91
        :ARG1 (s1i3 / individual-person
            :name (s1n4 / name
                :op1 "于海"))
        :ARG2 (s1x11 / 人
            :place (s1c2 / city
                :name (s1n3 / name
                    :op1 "日照")
                :place (s1p / province
                    :name (s1n2 / name
                        :op1 "山东"))))
        :aspect state)
    :op2 (s1i6 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x10 / 指挥家
            :ARG3-of (s1h3 / have-org-role-91
                :ARG2 (s1x12 / 军旅
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "中华"
                            :op2 "人民"
                            :op3 "共和国")))))
        :aspect state)
    :op3 (s1i7 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x6 / 指挥
            :mod (s1x7 / 国家)
            :mod (s1x8 / 一级))
        :aspect state)
    :op4 (s1i8 / implicit-predicate
        :ARG1 s1i3
        :ARG1 (s1x2 / 军衔
            :ARG1-of (s1i4 / identity-91
                :ARG2 (s1x3 / 少将
                    :mod (s1x4 / 陆军))))
        :aspect state)
    :op5 (s1x / 毕业-01
        :ARG0 s1i3
        :ARG1 (s1a2 / and
            :op1 (s1u / university
                :name (s1n5 / name
                    :op1 "中央"
                    :op2 "音乐"
                    :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name
                    :op1 "北京"
                    :op2 "大学")))
        :aspect performance)
    :op6 (s1x5 / 考入-01
        :ARG0 s1i3
        :ARG1 (s1o / organization
            :name (s1n7 / name
                :op1 "中国"
                :op2 "人民"
                :op3 "解放军"
                :op4 "军乐团"))
        :temporal (s1d2 / date-entity
            :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 任-01
        :ARG0 (s2i2 / implicit-argument)
        :ARG1 (s2c / consecutive
            :op1 (s2x2 / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2a3 / armed-organization
                        :name (s2n2 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s2x3 / 指挥
                :ARG3-of s2h)
            :op3 (s2x4 / 队长
                :mod (s2x8 / 乐队)
                :ARG3-of s2h)
            :op4 (s2x5 / 团长
                :mod (s2x9 / 副)
                :ARG3-of s2h)
            :op5 (s2x6 / 团长
                :ARG3-of s2h))
        :aspect state
        :duration (s2x14 / 间
            :op1 (s2d2 / date-entity
                :year 1990)
            :op2 (s2d3 / date-entity
                :month 7
                :year 2011)))
    :op2 (s2x10 / 现任-01
        :ARG0 s2i2
        :ARG1 (s2x11 / 总监
            :mod (s2x12 / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2a3))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3i3 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG2 (s3a3 / and
            :op1 (s3x10 / 委员
                :ARG3-of (s3h5 / have-org-role-91
                    :ARG2 (s3p3 / political-organization
                        :name (s3n6 / name
                            :op1 "全国"
                            :op2 "政协")
                        :ord (s3a4 / and
                            :op1 (s3o5 / ordinal-entity
                                :unit (s3x11 / 届)
                                :value 11)
                            :op2 (s3o6 / ordinal-entity
                                :unit (s3x12 / 届)
                                :value 12)))))
            :op2 (s3x8 / 委员
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG2 (s3o3 / organization
                        :name (s3n4 / name
                            :op1 "全国"
                            :op2 "文联"))))
            :op3 (s3x7 / 主席
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG2 (s3o2 / organization
                        :name (s3n3 / name
                            :op1 "中国"
                            :op2 "音协"
                            :op3 "管乐"
                            :op4 "学会"))))
            :op4 (s3x6 / 理事
                :ARG3-of (s3h / have-org-role-91
                    :ARG2 (s3o / organization
                        :name (s3n2 / name
                            :op1 "中国"
                            :op2 "音乐家"
                            :op3 "协会")))))
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3i3
        :ARG1 (s3x2 / 津贴
            :ARG1-of (s3x3 / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n / name
                        :op1 "国务院"))
                :aspect performance)
            :mod (s3x4 / 政府)
            :mod (s3x5 / 特殊))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4x9 / 知名-01
        :ARG0 (s4i3 / individual-person
            :name (s4n / name
                :op1 "于海"))
        :aspect state)
    :ARG2 (s4x / 担任-01
        :ARG0 s4i3
        :ARG1 (s4x2 / 指挥
            :mod (s4x3 / 演奏-01
                :ARG1 (s4x4 / 国歌)
                :aspect performance)
            :place (s4x5 / 活动
                :topic (s4x6 / 庆典
                    :mod (s4x7 / 重大)
                    :mod (s4x8 / 国家))))
        :frequency (s4x10 / 多次)
        :mod (s4x11 / 曾)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5x6 / 提出-01
        :ARG0 (s5i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s5x8 / 提案-01
            :ARG0 s5i2
            :ARG1 (s5x9 / 立法-01
                :affectee (s5x10 / 国歌)
                :aspect process)
            :aspect performance)
        :place (s5x7 / 会议
            :mod (s5g2 / government-organization
                :name (s5n2 / name
                    :op1 "全国"
                    :op2 "政协")))
        :temporal (s5x / 后
            :op1 (s5x2 / 当选-01
                :ARG0 s5i2
                :ARG1 (s5x3 / 委员
                    :ARG3-of (s5h / have-org-role-91
                        :ARG2 (s5g / government-organization
                            :name (s5n / name
                                :op1 "全国"
                                :op2 "政协"))))
                :temporal (s5d / date-entity
                    :year 2008)
                :aspect performance))
        :duration (s5t / temporal-quantity
            :quant 10
            :unit (s5x4 / 年))
        :frequency (s5x5 / 连续)
        :aspect habitual)
    :op2 (s5x11 / 成为-01
        :ARG0 s5i2
        :ARG1 (s5x12 / 人
            :ARG0-of (s5x13 / 建议-01
                :ARG1 (s5x15 / 立法-01
                    :affectee (s5x16 / 国歌)
                    :aspect process)
                :aspect performance)
            :mod (s5x14 / 主要))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 出生-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "于海"))
        :temporal (s6d / date-entity
            :year 1955
            :month 3)
        :place (s6c / city
            :name (s6n2 / name
                :op1 "日照")
            :place (s6p / province
                :name (s6n3 / name
                    :op1 "山东")))
        :aspect performance)
    :op2 (s6x2 / 成长-01
        :ARG0 s6x
        :place (s6c2 / city
            :name (s6n4 / name
                :op1 "高密"))
        :aspect performance)
    :op3 (s6x3 / 喜欢-01
        :ARG0 s6i2
        :ARG1 (s6x4 / 文艺)
        :temporal (s6x5 / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 参加-01
        :ARG0 (s7i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s7x25 / 宣传队
            :possessor (s7x26 / 学校))
        :temporal (s7b / between
            :op1 (s7x22 / 年级
                :ord (s7o / ordinal-entity
                    :value 3)
                :temporal (s7x24 / 小学))
            :op2 (s7x23 / 年级
                :value 4
                :temporal s7x24))
        :aspect endeavor)
    :op2 (s7x5 / 开始-01
        :ARG0 s7i2
        :ARG1 (s7x6 / 自学-01
            :ARG0 s7i2
            :ARG1 (s7x7 / 乐器
                :mod (s7x8 / 民族)
                :example (s7a2 / and
                    :op1 (s7x9 / 竹笛)
                    :op2 (s7x10 / 口琴)
                    :op3 (s7x11 / 二胡)
                    :op4 (s7x12 / 等)))
            :aspect endeavor)
        :aspect performance)
    :op3 (s7x13 / 演奏-01
        :ARG0 s7i2
        :ARG1 (s7a3 / and
            :op1 (s7x14 / 歌
                :topic (s7x18 / 语录))
            :op2 (s7x15 / 片段
                :part (s7x16 / 戏
                    :topic (s7x17 / 样板))))
        :instrument (s7x19 / 乐器
            :quant (s7x20 / 一些))
        :temporal (s7x21 / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x10 / 为主-01
        :ARG0 (s8a / and
            :op1 (s8x5 / 学习-01
                :ARG0 (s8i2 / individual-person
                    :mod (s8x7 / 幼年)
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8x6 / 音乐)
                :aspect performance)
            :op2 (s8x4 / 了解-02
                :ARG0 s8i2
                :ARG1 (s8s / s8x7)
                :aspect performance))
        :ARG1 (s8x8 / 摸索-02
            :ARG0 s8i2
            :aspect performance)
        :aspect state)
    :op2 (s8x / 尽显-00
        :ARG0 (s8x2 / 天赋
            :mod (s8x3 / 音乐)
            :possessor s8i2)
        :temporal (s8x9 / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9i2 / individual-person
            :name (s9n / name
                :op1 "于海")
            :age (s9t / temporal-quantity
                :quant 13
                :unit (s9x6 / 岁)))
        :ARG1 (s9x7 / 年龄)
        :temporal (s9x8 / 底
            :part-of (s9d / date-entity
                :year 1968))
        :aspect performance)
    :op2 (s9x2 / 报名-01
        :ARG0 (s9s / s9i2)
        :aspect performance
        :purpose (s9x3 / 参加-01
            :ARG0 s9i2
            :ARG1 (s9x4 / 兵
                :topic (s9x5 / 工程))
            :aspect performance)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10x / 通过-03
        :ARG0 (s10i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s10a / and
            :op1 (s10x2 / 体检)
            :op2 (s10x3 / 政审))
        :mod (s10x4 / 全部)
        :aspect performance)
    :ARG2 (s10x5 / 录取-01
        :ARG1 s10i2
        :reason (s10x6 / 满-02
            :ARG0 (s10x8 / 年龄)
            :ARG1 (s10x7 / 要求)
            :aspect state
            :polarity -)
        :aspect performance
        :polarity -))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 到-01
        :ARG0 (s11a2 / armed-organization
            :name (s11n4 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n / name
                :op1 "山东"))
        :aspect performance
        :temporal (s11d / date-entity
            :month 10
            :year 1969)
        :purpose (s11x2 / 招生-01
            :ARG0 s11a2
            :aspect performance))
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n2 / name
                :op1 "高密")
            :mod (s11x5 / 整个))
        :ARG2 (s11x6 / 名额
            :quant 8
            :unit (s11x7 / 个))
        :mod (s11x8 / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-01
    :ARG1 (s12h3 / have-reason-91
        :ARG1 (s12x6 / 接到-01
            :ARG0 (s12i3 / individual-person
                :name (s12n2 / name
                    :op1 "于海"))
            :ARG1 (s12x9 / 通知
                :ARG0-of (s12x10 / 让-02
                    :ARG1 s12i3
                    :ARG2 (s12x11 / 体检-01
                        :ARG1 s12i3
                        :frequency (s12x12 / 再次)
                        :aspect performance)))
            :temporal (s12x13 / 后
                :op1 (s12t / temporal-quantity
                    :quant (s12x14 / 数)
                    :unit (s12x15 / 天)))
            :aspect performance)
        :ARG2 (s12x5 / 空缺-01
            :place (s12x7 / 县
                :mod (s12x8 / 临))
            :aspect state))
    :ARG2 (s12h / have-reason-91
        :ARG1 (s12x / 入选-01
            :ARG0 s12i3
            :aspect performance
            :polarity -)
        :ARG2 (s12e / exist-91
            :ARG0 (s12x2 / 肺部)
            :ARG1 (s12x3 / 钙化点)
            :reason (s12x4 / 咳嗽-01
                :ARG0 s12i3
                :aspect habitual)
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 通过-03
        :ARG0 (s13i2 / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s13x4 / 满-02
                :ARG1 (s13t / temporal-quantity
                    :quant 15
                    :unit (s13x13 / 岁))
                :temporal (s13x5 / 当时)
                :aspect state
                :polarity -))
        :ARG1 (s13x7 / 体检)
        :manner (s13x6 / 顺利)
        :aspect performance)
    :op2 (s13x3 / 考入-01
        :ARG0 s13i2
        :ARG1 (s13a / armed-organization
            :name (s13n / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance
        :mod (s13x10 / 成功)
        :reason (s13x2 / 凭借-01
            :ARG0 s13i2
            :ARG1 (s13a2 / and
                :op1 (s13x9 / 努力
                    :possessor s13i2)
                :op2 (s13x8 / 天赋
                    :possessor s13i2))
            :aspect state)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 考入-01
        :ARG1 (s14a2 / armed-organization
            :name (s14n3 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance)
    :op2 (s14x2 / 开始-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "于海"))
        :ARG1 (s14x3 / 学习-01
            :ARG1 (s14x4 / 音乐)
            :aspect process)
        :mod (s14x7 / 才)
        :aspect activity))

# ::snt 15
# sentence level graph:
(s15x / 接触-00
    :ARG0 (s15i3 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15x2 / 乐器
        :mod (s15x3 / 西洋))
    :temporal (s15x4 / 之前
        :op1 (s15x5 / 离开-01
            :ARG0 s15i3
            :ARG1 (s15x6 / 家乡)
            :aspect performance))
    :aspect performance
    :polarity -)

# ::snt 16
# sentence level graph:
(s16x / 分配-01
    :ARG0 (s16x2 / 老师)
    :ARG1 (s16x3 / 吹奏-00
        :ARG0 (s16i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s16x4 / 单簧管)
        :aspect habitual)
    :ARG2 s16i3
    :temporal (s16x5 / 后
        :op1 (s16x6 / 进入-01
            :ARG0 s16i3
            :ARG1 (s16x7 / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-reason-91
        :ARG1 (s17h2 / have-91
            :ARG0 (s17x4 / 学员
                :part (s17a3 / armed-organization
                    :name (s17n2 / name
                        :op1 "解放军"
                        :op2 "军乐团")))
            :ARG1 (s17x5 / 时间
                :purpose (s17x7 / 学习-01
                    :ARG0 s17x4
                    :ARG1 (s17x8 / 专业)
                    :aspect performance)
                :ARG0-of (s17x6 / 到-01
                    :ARG0 (s17t / temporal-quantity
                        :quant 1
                        :unit (s17x9 / 小时))
                    :aspect state
                    :polarity -))
            :frequency (s17x11 / 每天)
            :aspect state)
        :ARG2 (s17x / 处于-01
            :ARG0 (s17x2 / 当年)
            :ARG1 (s17x3 / 时期
                :temporal-of (s17e / event
                    :name (s17n / name
                        :op1 "文化"
                        :op2 "大革命")))
            :aspect state))
    :ARG2 (s17x18 / 利用-01
        :ARG0 (s17i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17x19 / 时间
            :duration-of (s17x20 / 休息-01
                :ARG0 (s17x21 / 别人)
                :aspect state))
        :purpose (s17x16 / 练习-01
            :ARG0 s17i3
            :ARG1 (s17x17 / 单簧管)
            :aspect performance)
        :purpose (s17x10 / 学习-01
            :ARG0 s17i3
            :ARG1 (s17a2 / and
                :op1 (s17x23 / 视唱练耳)
                :op2 (s17x12 / 理论
                    :mod (s17x13 / 音乐)))
            :aspect performance)
        :aspect performance
        :mod (s17x22 / 也)))

# ::snt 18
# sentence level graph:
(s18h / have-91
    :ARG0 (s18i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s18x2 / 掌握-01
        :ARG0 s18i2
        :ARG1 (s18x3 / 要领
            :mod (s18x4 / 乐器
                :mod (s18x5 / 西洋)))
        :aspect state)
    :reason (s18x6 / 凭借-01
        :ARG0 s18i2
        :ARG1 (s18a / and
            :op1 (s18x7 / 勤奋)
            :op2 (s18x8 / 悟性))
        :aspect performance)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19x / 脱颖而出-01
        :ARG0 (s19i2 / individual-person
            :name (s19n / name
                :op1 "于海"))
        :ARG1 (s19x8 / 考核
            :temporal (s19x9 / 之后))
        :aspect performance)
    :op2 (s19x2 / 进入-01
        :ARG0 s19i2
        :ARG1 (s19x3 / 阶段
            :duration-of (s19x4 / 学习-01
                :ARG0 s19i2
                :place (s19x5 / 院校)
                :aspect process)
            :mod (s19x6 / 正规)
            :mod (s19x7 / 紧张))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / consecutive
    :op1 (s20x / 任-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "于海"))
        :ARG1 (s20a2 / and
            :op1 (s20x2 / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20a / armed-organization
                        :name (s20n4 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s20x6 / 指挥
                :ARG3-of s20h)
            :op3 (s20x7 / 队长
                :ARG3-of (s20h2 / have-org-role-91
                    :ARG2 (s20x11 / 乐队)))
            :op4 (s20x8 / 团长
                :ARG3 s20h
                :mod (s20x12 / 副)))
        :mod (s20x5 / 先后)
        :duration (s20b / between
            :op1 (s20d4 / date-entity
                :year 1990)
            :op2 (s20d5 / date-entity
                :year 2003
                :month 3))
        :aspect state)
    :op2 (s20x9 / 出任-01
        :ARG0 s20i2
        :ARG1 (s20x10 / 团长
            :ARG3-of (s20h3 / have-org-role-91
                :ARG2 (s20a3 / armed-organization
                    :name (s20n3 / name
                        :op1 "中国"
                        :op2 "人民"
                        :op3 "解放军"
                        :op4 "军乐团"))))
        :temporal (s20d / date-entity
            :year 2003
            :month 3)
        :aspect state)
    :op3 (s20x14 / 不再-01
        :ARG0 (s20x15 / 担任-01
            :ARG0 s20i2
            :ARG1 s20x10
            :aspect state)
        :aspect state
        :temporal (s20x4 / 至
            :op1 (s20d2 / date-entity
                :month 7
                :year 2010))))

# ::snt 21
# sentence level graph:
(s21c / consecutive
    :op1 (s21x / 自办-01
        :ARG0 (s21i2 / implicit-argument)
        :ARG1 (s21a / association
            :name (s21n / name
                :op1 "中国"
                :op2 "音乐家"
                :op3 "协会"
                :op4 "管乐"
                :op5 "学会"))
        :temporal (s21d / date-entity
            :year 2004)
        :aspect performance)
    :op2 (s21x2 / 推举-01
        :ARG1 s21i2
        :ARG2 (s21x3 / 主席
            :mod (s21x4 / 首任))
        :temporal s21d
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 举办-01
    :ARG0 (s22i2 / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name
            :op1 "中国"
            :op2 "首届"
            :op3 "非职业"
            :op4 "优秀"
            :op5 "管乐"
            :op6 "团队"
            :op7 "展演"))
    :temporal (s22x2 / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23x20 / 放到-01
        :ARG0 (s23i2 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23x21 / 精力
            :quant (s23x22 / 精力))
        :ARG2 (s23a4 / and
            :op1 (s23x23 / 推广-01
                :ARG0 s23i2
                :ARG1 (s23x25 / 管乐)
                :aspect performance)
            :op2 (s23x24 / 普及-01
                :ARG0 s23i2
                :ARG1 s23x25
                :aspect performance))
        :aspect performance)
    :op2 (s23x / 举办-01
        :ARG0 s23i2
        :ARG1 (s23x2 / 讲座
            :cause-of (s23x3 / 普及-01
                :ARG0 s23i2
                :ARG1 (s23x4 / 音乐)
                :aspect performance))
        :place (s23x5 / 高校
            :mod (s23x6 / 各大))
        :temporal (s23x7 / 先后)
        :aspect performance)
    :op3 (s23x8 / 带队-01
        :ARG0 s23i2
        :aspect performance
        :frequency (s23x9 / 经常)
        :purpose (s23x10 / 演出-01
            :ARG0 s23i2
            :aspect performance
            :ARG0-of (s23x11 / 受到-02
                :ARG1 (s23x12 / 欢迎
                    :mod (s23x13 / 热烈))
                :aspect performance)
            :place (s23a3 / and
                :op1 (s23x17 / 部队
                    :mod (s23x18 / 各地
                        :part (s23x19 / 全国)))
                :op2 (s23x16 / 学校
                    :mod s23x19)
                :op3 (s23x15 / 机关
                    :mod s23x19)
                :op4 (s23x14 / 厂矿
                    :mod s23x19))))
    :temporal (s23x26 / 后
        :op1 (s23d / date-entity
            :month 7
            :year 2010)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 担任-01
        :ARG0 (s24i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s24a2 / and
            :op1 (s24x7 / 执委
                :ARG3-of (s24h3 / have-org-role-91
                    :ARG2 (s24a3 / association
                        :name (s24n2 / name
                            :op1 "解放军"
                            :op2 "艺术"
                            :op3 "系列"
                            :op4 "（"
                            :op5 "音乐"
                            :op6 "专业"
                            :op7 "）"
                            :op8 "资格"
                            :op9 "评审"))))
            :op2 (s24x8 / 主任
                :mod (s24x9 / 副)
                :ARG3-of s24h3))
        :aspect performance)
    :op2 (s24x2 / 担任-01
        :ARG0 s24i2
        :ARG1 (s24x10 / 评委
            :place (s24x11 / 比赛
                :topic (s24x12 / 音乐)
                :mod (s24x13 / 全国性)
                :quant (s24x14 / 许多)))
        :aspect performance)
    :op3 (s24x3 / 赴-01
        :ARG0 s24i2
        :ARG1 (s24x17 / 国外)
        :aspect performance
        :frequency (s24x16 / 多次)
        :purpose (s24x15 / 担任-01
            :ARG0 s24i2
            :ARG1 (s24x18 / 评委
                :ARG3-of (s24h2 / have-org-role-91
                    :ARG2 (s24x19 / 大赛
                        :mod (s24x20 / 国际)
                        :topic (s24x21 / 管乐))))
            :aspect performance))
    :op4 (s24x4 / 聘-01
        :ARG0 (s24x5 / 教育部)
        :ARG1 s24i2
        :ARG2 (s24x6 / 常委
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24g / government-organization
                    :name (s24n / name
                        :op1 "全国"
                        :op2 "艺术"
                        :op3 "教育"
                        :op4 "委员会"))))
        :temporal (s24d / date-entity
            :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i2 / identity-91
        :ARG1 (s25i3 / individual-person
            :name (s25n4 / name
                :op1 "于海"))
        :ARG2 (s25x8 / 教授
            :mod (s25x9 / 兼职)
            :place (s25x10 / 大学
                :unit (s25x11 / 所)
                :example (s25a3 / and
                    :op1 (s25s / school
                        :name (s25n5 / name
                            :op1 "北京"
                            :op2 "大学"))
                    :op2 (s25s2 / school
                        :name (s25n6 / name
                            :op1 "中国"
                            :op2 "人民"
                            :op3 "大学"))
                    :op3 (s25s3 / school
                        :name (s25n7 / name
                            :op1 "中央"
                            :op2 "音乐"
                            :op3 "学院"))
                    :op4 (s25x12 / 等))
                :quant (s25x13 / 十余)))
        :aspect state)
    :op2 (s25x / 策划-01
        :ARG0 s25i3
        :ARG1 (s25x3 / 活动
            :mod (s25x4 / 大型)
            :example (s25a2 / and
                :op1 (s25f / festival
                    :name (s25n / name
                        :op1 "南昌"
                        :op2 "国际"
                        :op3 "军乐"
                        :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25n2 / name
                        :op1 "上海"
                        :op2 "管乐"
                        :op3 "节"))
                :op3 (s25f3 / festival
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "青岛"
                        :op3 "青少年"
                        :op4 "管乐"
                        :op5 "夏令营"))
                :op4 (s25x5 / 等)))
        :aspect performance)
    :op3 (s25x2 / 担任-01
        :ARG0 s25i3
        :ARG1 (s25x6 / 总监
            :mod (s25x7 / 艺术))
        :aspect state
        :place s25x3))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 当选-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "于海"))
        :ARG1 (s26x2 / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26x3 / 政协
                    :ord (s26o / ordinal-entity
                        :unit (s26x4 / 届)
                        :value 11)
                    :mod (s26x5 / 全国))))
        :temporal (s26d / date-entity
            :year 2008)
        :aspect performance)
    :op2 (s26x6 / 进入-01
        :ARG0 s26i2
        :ARG1 (s26x9 / 政界)
        :aspect performance
        :temporal (s26x7 / 从此)
        :purpose (s26x8 / 参政-01
            :ARG0 s26i2
            :aspect activity))
    :op3 (s26x10 / 连任-01
        :ARG0 s26i2
        :temporal (s26d2 / date-entity
            :year 2013)
        :aspect state))

# ::snt 27
# sentence level graph:
(s27x / 提出-01
    :ARG0 (s27i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s27x2 / 提案-01
        :ARG0 s27i2
        :ARG1 (s27x3 / 立法-01
            :affectee (s27x4 / 国歌)
            :aspect process)
        :aspect performance)
    :duration (s27t / temporal-quantity
        :quant 10
        :unit (s27x5 / 年))
    :mod (s27x6 / 连续)
    :temporal (s27x7 / 后
        :op1 (s27x8 / 当选-01
            :ARG0 s27i2
            :ARG1 (s27x9 / 委员
                :ARG3-of (s27h / have-org-role-91
                    :ARG2 (s27x10 / 政协
                        :mod (s27x11 / 全国))))
            :temporal (s27d / date-entity
                :year 2008)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28x / 表示-01
    :ARG0 (s28i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s28x2 / 出现-01
        :ARG0 (s28x3 / 使用-01
            :ARG1 (s28x4 / 国歌)
            :aspect performance)
        :ARG1 (s28x5 / 乱象
            :quant (s28x6 / 一些)
            :example (s28a / and
                :op1 (s28x7 / 改变-01
                    :ARG1 (s28a2 / and
                        :op1 (s28x9 / 速度
                            :mod s28x4)
                        :op2 (s28x10 / 情绪
                            :mod s28x4))
                    :manner (s28x8 / 随意)
                    :aspect performance)
                :op2 (s28a3 / and
                    :op1 (s28x12 / 嬉笑-00
                        :aspect performance)
                    :op2 (s28x13 / 打闹-00
                        :aspect performance)
                    :temporal (s28x14 / 演唱-01
                        :ARG1 s28x4
                        :aspect performance))
                :op3 (s28x16 / 播放-01
                    :ARG1 s28x4
                    :aspect performance
                    :place (s28o / or
                        :op1 (s28x20 / 婚丧)
                        :op2 (s28x21 / 活动
                            :topic (s28x22 / 商业))))))
        :aspect state
        :temporal (s28x15 / 近年来))
    :place (s28x11 / 上
        :op1 (s28x18 / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29x / 作出-01
    :ARG0 (s29x2 / 人
        :quant (s29x3 / 一些))
    :ARG1 (s29x4 / 行为
        :mod (s29o / or
            :op1 (s29x5 / 尊重
                :polarity -)
            :op2 (s29x6 / 亵渎)
            :op3 (s29x7 / 侮辱
                :mod (s29x8 / 甚至)))
        :example (s29x9 / 篡改-01
            :ARG0 (s29x10 / 人
                :quant (s29x11 / 一些))
            :ARG1 s29x12
            :aspect performance
            :end-state (s29h / have-example-91
                :ARG2 (s29a / and
                    :op1 (s29x14 / 歌
                        :topic (s29x16 / 二奶))
                    :op2 (s29x15 / 歌
                        :topic (s29x17 / 炒股))
                    :op3 (s29x13 / 等)))))
    :affectee (s29x12 / 国歌)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a2 / and
    :op1 (s30x / 经历-01
        :ARG0 (s30x2 / 国歌)
        :ARG1 (s30x3 / 变动
            :quant (s30x4 / 几)
            :unit (s30x5 / 次))
        :place (s30x6 / 历史)
        :aspect performance)
    :op2 (s30h / have-mod-91
        :ARG0 (s30x7 / 版本
            :mod (s30x8 / 乐谱))
        :ARG1 (s30x9 / 统一)
        :aspect state
        :polarity -)
    :op3 (s30e / exist-91
        :ARG1 (s30x12 / 方面
            :example (s30a / and
                :op1 (s30x13 / 速度
                    :mod (s30x14 / 唱奏))
                :op2 (s30x15 / 力度
                    :mod s30x14)
                :op3 (s30x16 / 等)))
        :ARG2 (s30x10 / 标准
            :mod (s30x11 / 统一))
        :aspect state
        :polarity -))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 看到-01
        :ARG0 (s31i2 / individual-person
            :name (s31n / name
                :op1 "于海"))
        :ARG1 (s31x25 / 新闻
            :ARG1-of (s31i3 / identity-91
                :ARG1 (s31x2 / 发现-01
                    :ARG0 (s31x14 / 音乐家
                        :age (s31x15 / 多
                            :op1 70)
                        :unit (s31x16 / 位)
                        :quant 1
                        :mod (s31x17 / 老))
                    :ARG1 (s31e / exist-91
                        :ARG1 (s31x7 / 版本
                            :ARG1-of (s31x8 / 引用-01
                                :ARG0 (s31x9 / 报道-01
                                    :ARG0 (s31x10 / 媒体)
                                    :aspect performance)
                                :aspect performance)
                            :mod (s31x11 / 曲谱
                                :part (s31x12 / 国歌))
                            :unit (s31x13 / 个)
                            :quant 1)
                        :ARG2 (s31x6 / 错误
                            :quant (s31x4 / 几十)
                            :unit (s31x5 / 处)))
                    :aspect state)))
        :temporal (s31x22 / 提交-01
            :ARG1 (s31x23 / 草案
                :mod (s31l / law
                    :name (s31n2 / name
                        :op1 "国歌法")))
            :ARG2 (s31g / government-organization
                :name (s31n3 / name
                    :op1 "全国"
                    :op2 "人大"
                    :op3 "常委会"))
            :purpose (s31x3 / 初审-00)
            :temporal (s31d / date-entity
                :year 2017
                :month 6)
            :aspect performance)
        :aspect state)
    :op2 (s31x18 / 表示-01
        :ARG0 s31i2
        :ARG1 (s31h2 / have-mod-91
            :ARG0 (s31x19 / 现象
                :quant (s31x20 / 这些))
            :ARG1 (s31x21 / 应该
                :degree intensifier)
            :aspect state)
        :aspect performance
        :temporal s31x22))

# ::snt 32
# sentence level graph:
(s32x / 表示-01
    :ARG0 (s32i2 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32x4 / 存在-01
        :ARG0 (s32x6 / 意识
            :mod (s32x7 / 教育
                :mod (s32x8 / 国歌)))
        :ARG1 (s32x10 / 问题)
        :mod (s32x5 / 也)
        :temporal (s32x9 / 当时)
        :aspect state)
    :temporal (s32x2 / 发表-01
        :ARG0 s32i2
        :ARG1 (s32x3 / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name
                :op1 "中国"
                :op2 "艺术"
                :op3 "报"))
        :aspect performance)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33x / 认为-02
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "于海"))
    :ARG1 (s33h / have-reason-91
        :ARG1 (s33x11 / 必须-01
            :ARG0 (s33x12 / 立法-01
                :purpose (s33x13 / 保护-01
                    :ARG1 (s33x14 / 国歌))))
        :ARG2 (s33h2 / have-reason-91
            :ARG1 (s33x17 / 理应-00
                :ARG0 (s33x3 / 受到-01
                    :ARG1 (s33x5 / 保护-01
                        :ARG0 (s33x16 / 法律)
                        :ARG1 s33x14
                        :aspect process)
                    :aspect performance)
                :aspect state)
            :ARG2 (s33a / and
                :op1 (s33i4 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x9 / 声音
                        :mod (s33x10 / 国家)
                        :ord (s33o / ordinal-entity
                            :value 1))
                    :aspect state)
                :op2 (s33i3 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x6 / 标志
                        :mod (s33x7 / 声音
                            :mod (s33x8 / 国家)))
                    :aspect state)))
        :aspect state)
    :reason (s33t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s34x2 / 反映-02
        :ARG1 (s34a / and
            :op1 (s34x8 / 精神
                :mod (s34x9 / 民族))
            :op2 (s34x5 / 情结
                :mod (s34x6 / 主义
                    :topic (s34x7 / 爱国)))
            :op3 (s34x4 / 故事
                :topic (s34c / country
                    :name (s34n / name
                        :op1 "中国")))
            :ARG0-of (s34x3 / 渗透-01
                :ARG1 (s34x10 / 国歌)
                :aspect performance))
        :medium (s34x11 / 立法-01
            :aspect process)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 表决-01
    :ARG0 (s35x4 / 会议
        :ord (s35o2 / ordinal-entity
            :value 29
            :unit (s35x6 / 次))
        :part (s35p / political-organization
            :name (s35n2 / name
                :op1 "全国"
                :op2 "人民"
                :op3 "代表"
                :op4 "大会"
                :op5 "常务"
                :op6 "委员会")
            :ord (s35o3 / ordinal-entity
                :value 12
                :unit (s35x7 / 届))))
    :ARG1 (s35x2 / 通过-01
        :ARG1 (s35l / law
            :name (s35n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "国歌"
                :op5 "法"))
        :aspect performance)
    :aspect performance
    :temporal (s35d / date-entity
        :year 2017
        :month 9
        :day 1)
    :mod (s35x3 / 全体)
    :ord (s35o / ordinal-entity
        :unit (s35x5 / 次)
        :value 3))

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36i2 / individual-person
        :name (s36n / name
            :op1 "于海"))
    :ARG1 (s36x2 / 感慨
        :ARG1-of (s36i3 / identity-91
            :ARG2 (s36a / and
                :op1 (s36e / exist-91
                    :ARG1 (s36x6 / 中
                        :op1 (s36x15 / 国歌))
                    :ARG2 (s36x7 / 故事
                        :topic (s36c / country
                            :name (s36n2 / name
                                :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36x6
                    :ARG2 (s36x9 / 精神
                        :mod (s36x10 / 民族))
                    :aspect state)
                :op3 (s36x11 / 喝彩-01
                    :ARG1 (s36x12 / 立法-01
                        :temporal (s36x13 / 终于)
                        :affectee (s36x14 / 国歌
                            :possessor (s36p / person
                                :refer-person 1st
                                :refer-number plural))
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36x3 / 后
        :op1 (s36x4 / 宣布-01
            :ARG1 (s36x5 / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 呼吁-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "于海"))
    :ARG2 (s37x2 / 让-02
        :ARG1 (s37x6 / 孩子
            :quant (s37x7 / 更多))
        :ARG2 (s37x3 / 喜欢-01
            :ARG0 s37x6
            :ARG1 (s37x4 / 艺术
                :mod (s37x5 / 管乐))
            :aspect state)
        :aspect endeavor)
    :place (s37x8 / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x5 / 评为-01
        :ARG1 (s38i3 / individual-person
            :name (s38n3 / name
                :op1 "于海"))
        :ARG2 (s38a2 / award
            :name (s38n / name
                :op1 "北京"
                :op2 "十大"
                :op3 "杰出"
                :op4 "青年")
            :ord (s38o / ordinal-entity
                :unit (s38x6 / 届)
                :value 4))
        :aspect performance
        :temporal (s38d2 / date-entity
            :year 2000))
    :op2 (s38x / 评选-01
        :ARG0 (s38m / magazine
            :name (s38n4 / name
                :op1 "音乐"
                :op2 "周报"))
        :ARG1 (s38x2 / 人物
            :mod (s38x3 / 年度)
            :temporal (s38d / date-entity
                :year 2009)
            :topic (s38x4 / 音乐)
            :place (s38c / country
                :name (s38n2 / name
                    :op1 "中国")))
        :ARG2 s38i3
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39x / 授予-01
    :ARG0 (s39x5 / 政治部
        :mod (s39x6 / 总)
        :part (s39a2 / armed-organization
            :name (s39n / name
                :op1 "解放军")))
    :ARG1 (s39a / and
        :op1 (s39x2 / 名师
            :mod (s39x4 / 德艺双馨))
        :op2 (s39x3 / 名家
            :mod s39x4))
    :ARG2 (s39i2 / implicit-argument)
    :temporal (s39d / date-entity
        :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40x / 评价-02
        :ARG0 (s40n / newspaper
            :name (s40n2 / name
                :op1 "解放军报")
            :ARG1-of (s40x4 / 出版-01
                :temporal (s40d / date-entity
                    :year 1995
                    :month 11
                    :day 20)
                :aspect performance))
        :ARG1 (s40i2 / individual-person
            :name (s40n3 / name
                :op1 "于海"))
        :aspect performance
        :instrument (s40x13 / 题
            :ARG0-of (s40x14 / 为-01
                :ARG1 (s40x15 / 指挥
                    :mod (s40x16 / 青年)
                    :place (s40x17 / 军中)
                    :ord (s40o / ordinal-entity
                        :value 1))
                :mod (s40x18 / 曾)
                :aspect state)))
    :op2 (s40x2 / 称-01
        :ARG0 s40n
        :ARG1 s40i2
        :ARG2 (s40a3 / and
            :op1 (s40x34 / 朴实-01
                :ARG0 (s40x19 / 动作
                    :ARG1-of (s40i3 / identity-91
                        :ARG2 (s40x20 / 指挥-01
                            :ARG0 s40i2))))
            :op2 (s40x35 / 大方-01
                :ARG0 s40x19)
            :op3 (s40x22 / 适度-01
                :ARG0 s40x19)
            :op4 (s40x36 / 严谨-01
                :ARG0 s40x19)
            :op5 (s40e / exist-91
                :ARG1 (s40x21 / 柔)
                :ARG2 (s40x23 / 刚)
                :topic s40x19)
            :op6 (s40e2 / exist-91
                :ARG2 (s40x24 / 刚)
                :ARG2 (s40x25 / 柔)
                :topic s40x19)
            :op7 (s40x26 / 闪烁-00
                :ARG0 (s40a5 / and
                    :op1 (s40x27 / 点
                        :mod (s40x29 / 运行-01
                            :ARG1 (s40x30 / 指挥棒
                                :possessor s40i2)))
                    :op2 (s40x28 / 线
                        :mod s40x27))
                :ARG1 (s40a6 / and
                    :op1 (s40x31 / 活力
                        :mod (s40x33 / 生命))
                    :op2 (s40x32 / 光彩
                        :mod s40x33))
                :aspect state))
        :aspect performance)
    :op3 (s40x3 / 誉为-01
        :ARG0 (s40x5 / 界
            :topic (s40x6 / 乐评))
        :ARG1 s40i2
        :ARG2 (s40x7 / 指挥家
            :mod (s40x8 / 军旅)
            :ARG0-of (s40x9 / 具-01
                :ARG1 (s40a2 / and
                    :op1 (s40x10 / 人气)
                    :op2 (s40x11 / 影响力))
                :aspect state)
            :place (s40x12 / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1i6 :overlap s1i7)
        (s1i7 :overlap s1i8)
        (s1i8 :before s1x)
        (s1d2 :overlap s1x5)
        (s2x14 :overlap s2x)
        (s2x :after s2x10)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x)
        (s3x :overlap s3x3)
        (document-creation-time :overlap s4x9)
        (s4x9 :before s4x)
        (s4x :overlap s4x3)
        (s5x :overlap s5x6)
        (s5x6 :overlap s5x8)
        (s5x6 :before s5x2)
        (s5x6 :after s5x11)
        (s5x11 :overlap s5x13)
        (s6d :overlap s6x)
        (s6x :after s6x2)
        (s6x2 :overlap s6x3)
        (document-creation-time :before s7x)
        (s7x :overlap s7x5)
        (s7x5 :overlap s7x6)
        (s7x5 :overlap s7x13)
        (document-creation-time :before s8x10)
        (s8x10 :overlap s8x5)
        (s8x10 :overlap s8x4)
        (s8x10 :overlap s8x8)
        (s8x10 :after s8x)
        (s9x8 :overlap s9x)
        (s9x :overlap s9x2)
        (s9x2 :overlap s9x3)
        (s9x2 :overlap s10x)
        (s10x :after s10x5)
        (s10x5 :overlap s10x6)
        (s11d :overlap s11x)
        (s11x :overlap s11x2)
        (s11x :overlap s11e)
        (s11e :overlap s12x)
        (s12x5 :overlap s12x6)
        (s12x6 :overlap s12x10)
        (s12x10 :overlap s12x11)
        (s12x6 :before s12e)
        (s12e :before s12x4)
        (s12e :overlap s12x)
        (document-creation-time :before s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x2)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s14x2 :after s14x3)
        (document-creation-time :before s15x)
        (s15x :after s15x5)
        (document-creation-time :before s16x)
        (s16x :overlap s16x3)
        (s16x :before s16x6)
        (s17x3 :overlap s17x)
        (s17h2 :overlap s17x6)
        (s17x6 :overlap s17x7)
        (s17h2 :overlap s17x)
        (s17h2 :overlap s17x18)
        (s17x18 :overlap s17x20)
        (s17x18 :overlap s17x16)
        (s17x16 :overlap s17x10)
        (document-creation-time :before s18h)
        (s18h :overlap s18x2)
        (s18x2 :overlap s18x6)
        (document-creation-time :before s19x)
        (s19x :after s19x2)
        (s19x2 :overlap s19x4)
        (s20b :overlap s20x)
        (s20d :overlap s20x9)
        (s20x4 :overlap s20x14)
        (s20x14 :overlap s20x15)
        (s21d :overlap s21x)
        (s21x :overlap s21x2)
        (s22x2 :overlap s22x)
        (s21d :after s22x2)
        (s23x26 :overlap s23x20)
        (s23x20 :overlap s23x23)
        (s23x20 :overlap s23x24)
        (s23x20 :overlap s23x)
        (s23x :overlap s23x3)
        (s23x :overlap s23x8)
        (s23x8 :overlap s23x10)
        (s23x10 :overlap s23x11)
        (document-creation-time :before s24x)
        (s24x :overlap s24x2)
        (s24x2 :overlap s24x3)
        (s24x3 :overlap s24x15)
        (s24d :overlap s24x4)
        (document-creation-time :before s25i2)
        (s25i2 :overlap s25x)
        (s25x :overlap s25x2)
        (s26d :overlap s26x)
        (s26d2 :overlap s26x10)
        (s26x :after s26x6)
        (s26d :after s26d2)
        (s27d :overlap s27x8)
        (s27x8 :after s27x)
        (s27x :overlap s27x2)
        (s27x2 :overlap s27x3)
        (document-creation-time :before s28x)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x4)
        (s28x2 :overlap s28x7)
        (s28x2 :overlap s28x12)
        (s28x12 :overlap s28x14)
        (s28x2 :overlap s28x13)
        (s28x2 :overlap s28x16)
        (document-creation-time :before s29x)
        (s29x :overlap s29x9)
        (document-creation-time :before s30x)
        (s30x :overlap s30h)
        (s31d :overlap s31x)
        (s31d :overlap s31x18)
        (s31x :before s31x2)
        (s31x2 :overlap s31e)
        (s31x2 :before s31x8)
        (s31x8 :overlap s31x9)
        (s31d :overlap s31x22)
        (s31x18 :overlap s31h2)
        (s31x22 :overlap s31x3)
        (document-creation-time :before s32x)
        (s32x :overlap s32x4)
        (s32x :overlap s32x2)
        (document-creation-time :before s33x)
        (s33x :overlap s33x11)
        (s33x11 :overlap s33x12)
        (s33x12 :overlap s33x13)
        (s33x :overlap s33i3)
        (s33x :overlap s33i4)
        (s33x :overlap s33x8)
        (s33x8 :overlap s33x9)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (s34x2 :before s34x3)
        (s34x :overlap s34x11)
        (s35d :overlap s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s36x)
        (s36x :overlap s36e)
        (s36x :overlap s36e2)
        (s36x :overlap s36x11)
        (s36x :before s36x4)
        (s36x4 :before s36x5)
        (document-creation-time :before s37x)
        (s37x :overlap s37x2)
        (s37x2 :overlap s37x3)
        (s38d2 :overlap s38x5)
        (s38x5 :after s38x3)
        (s39d :overlap s39x)
        (s40d :overlap s40x4)
        (s40x :overlap s40x4)
        (s40x :overlap s40x14)
        (s40x :overlap s40x2)
        (s40x26 :overlap s40x29)
        (s40x2 :overlap s40x3)
        (s40x3 :overlap s40x9)
        (s40x2 :overlap s40x34)
        (s40x34 :overlap s40x20)
        (s40x2 :overlap s40x35)
        (s40x2 :overlap s40x22)
        (s40x2 :overlap s40x36)
        (s40x2 :overlap s40e)
        (s40x2 :overlap s40e2))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1i6)
        (author :full-affirmative s1i7)
        (author :full-affirmative s1i8)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x10)
        (root :modal author)
        (author :full-affirmative s3h2)
        (author :full-affirmative s3h3)
        (author :full-affirmative s3h5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x9)
        (root :modal author)
        (author :full-affirmative s5x9)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x15)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x3)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x13)
        (author :neutral-affirmative s7x13)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9i2)
        (s9i2 :full-affirmative s9x2)
        (s9x2 :unspecified s9x3)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-negative s10x5)
        (author :full-negative s10x6)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11e)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x4)
        (author :full-negative s12x)
        (author :full-affirmative s12h)
        (author :full-affirmative s12e)
        (root :modal author)
        (author :full-negative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-negative s15x)
        (author :full-affirmative s15x5)
        (root :modal author)
        (author :full-affirmative s16x3)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x7)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17h2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x20)
        (author :full-affirmative s17x18)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x10)
        (root :modal author)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18h)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x9)
        (author :full-affirmative s20x15)
        (author :full-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x23)
        (author :full-affirmative s23x24)
        (author :full-affirmative s23x20)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x11)
        (root :modal author)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (author :full-affirmative s24x3)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x4)
        (root :modal author)
        (author :full-affirmative s25i2)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x6)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x10)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x8)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x7)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x2)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x5)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-negative s30h)
        (root :modal author)
        (author :full-affirmative s31x16)
        (author :full-affirmative s31x15)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x22)
        (author :full-affirmative s31x)
        (author :full-negative s31x21)
        (author :full-affirmative s31x18)
        (author :full-affirmative s31x9)
        (author :full-affirmative s31x8)
        (author :full-negative s31h2)
        (root :modal author)
        (author :full-affirmative s32x4)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33i4)
        (author :full-affirmative s33x9)
        (author :strong-partial-affirmative s33x8)
        (author :full-affirmative s33h)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34x3)
        (author :full-affirmative s34x11)
        (author :full-affirmative s34x2)
        (author :neutral-affirmative s34x)
        (root :modal author)
        (author :full-affirmative s35x2)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36e)
        (author :full-affirmative s36e2)
        (author :full-affirmative s36x12)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36i3)
        (author :full-affirmative s36x5)
        (author :full-affirmative s36x4)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x2)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x2)
        (author :full-affirmative s38x3)
        (author :full-affirmative s38x5)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (author :full-affirmative s40x4)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x14)
        (author :full-affirmative s40x26)
        (author :full-affirmative s40x9))
    :coref ((s1i3 :same-entity s2i2)
        (s2i2 :same-entity s3i3)
        (s3i3 :same-entity s4i3)
        (s4i3 :same-entity s5i2)
        (s5i2 :same-entity s6i2)
        (s1c2 :same-entity s6c)
        (s6i2 :same-entity s7i2)
        (s7i2 :same-entity s8i2)
        (s8i2 :same-entity s9i2)
        (s9i2 :same-entity s10i2)
        (s10i2 :same-entity s12i3)
        (s12i3 :same-entity s13i2)
        (s13i2 :same-entity s14i2)
        (s14i2 :same-entity s15i3)
        (s15i3 :same-entity s16i3)
        (s18i2 :same-entity s19i2)
        (s19i2 :same-entity s20i2)
        (s20i2 :same-entity s21i2)
        (s21i2 :same-entity s22i2)
        (s22i2 :same-entity s23i2)
        (s23i2 :same-entity s24i2)
        (s24i2 :same-entity s25i3)
        (s25i3 :same-entity s26i2)
        (s26i2 :same-entity s27i2)
        (s27i2 :same-entity s28i2)
        (s28i2 :same-entity s31i2)
        (s31i2 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s32x4 :same-event s33t)
        (s33i2 :same-entity s34i2)
        (s34i2 :same-entity s36i2)
        (s35x2 :same-event s36x5)
        (s36x5 :same-event s36t)
        (s36i2 :same-entity s37i2)
        (s35x4 :same-entity s37x8)
        (s37i2 :same-entity s38i3)
        (s37i2 :same-entity s39i2)
        (s39i2 :same-entity s40i2)))

### Differences between run 1 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; implicit-predicate :aspect state; and :op1 university; university; university :name name ... (3 more)
  you have, the gold does not: 指挥家 :mod 军旅; 军旅 :mod country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; and :op1 school; school; school :name name; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; consecutive :op3 队长; 乐队; consecutive :op4 团长; 副; consecutive :op5 团长; 音乐; have-org-role-91; have-org-role-91 :ARG2 armed-organization
  you have, the gold does not: 任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG2 and; and; and :op1 委员; political-organization :ord and; and; and :op1 ordinal-entity; 届; and :op2 ordinal-entity; 届; and :op2 委员; and :op3 主席; have-org-role-91 :ARG2 organization ... (9 more)
  you have, the gold does not: s3and; s3and :op1 identity-91; identity-91 :ARG2 s3and; s3and; s3and :op1 委员; 委员 :ord None; None; None :op1 ordinal-entity; None :op2 ordinal-entity; have-org-role-91 :aspect state; s3and :op2 委员; have-org-role-91 :ARG2 association; association; association :name name ... (11 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 演奏-01; 演奏-01 :ARG1 国歌; 国歌; 演奏-01 :aspect performance; 指挥 :place 活动; 活动 :topic 庆典; 庆典; 庆典 :mod 重大; 重大; 庆典 :mod 国家 ... (6 more)
  you have, the gold does not: 知名-01 :reason 担任-01; 指挥 :mod 活动; 活动 :mod None; None; None :mod 重大; None :mod 国家; 活动 :mod None; None; 担任-01 :mod None; None; 担任-01 :frequency None; None; 担任-01 :aspect habitual
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive :op1 提出-01; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; 提出-01 :temporal 后; 后; 后 :op1 当选-01; have-org-role-91 :ARG2 government-organization; government-organization ... (20 more)
  you have, the gold does not: consecutive :op1 当选-01; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; 当选-01 :temporal None; None; None :op1 date-entity; consecutive :op2 提出-01; 提出-01 :ARG1 提案; 提案; 立法-01 :ARG1 提案; 会议 :mod 政协; 政协; 政协 :mod 全国 ... (9 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 出生-01 :place city; 成长-01 :ARG0 出生-01; 成长-01 :aspect performance
  you have, the gold does not: 出生-01 :location-place city; 成长-01 :ARG0 individual-person; 成长-01 :aspect process
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 宣传队 :possessor 学校; 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学 ... (22 more)
  you have, the gold does not: 宣传队 :mod 学校; 参加-01 :temporal 年级; 年级 :mod 小学; 年级 :ord 3; 参加-01 :aspect performance; 自学-01 :ARG1 and; 二胡 :mod None; None; None :mod 乐器; and :example 等; 自学-01 :aspect process; and :op3 能-00; 能-00; 能-00 :ARG0 individual-person ... (10 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive :op1 为主-01; 为主-01; 为主-01 :ARG0 and; and; and :op1 学习-01; individual-person :mod 幼年; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 为主-01 :ARG1 摸索-02 ... (6 more)
  you have, the gold does not: consecutive :op1 摸索-01; 摸索-01; 摸索-01 :ARG0 individual-person; 摸索-01 :ARG1 学习-01; 学习-01 :temporal 幼年; 摸索-01 :mod None; None; 摸索-01 :aspect process; 尽显-00 :ARG1 天赋
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: 岁; 报名-01 :ARG0 s9i2; s9i2; 兵 :topic 工程; 工程; 参加-01 :aspect performance
  you have, the gold does not: 报名-01 :ARG0 individual-person; 兵 :topic None; None
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: but-91 :ARG1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; 通过-03 :ARG1 and; 通过-03 :mod 全部; 全部; 通过-03 :aspect performance; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 要求; 满-02 :aspect state
  you have, the gold does not: but-91 :ARG1 通过-01; 通过-01; 通过-01 :ARG1 and; 通过-01 :mod None; None; 通过-01 :aspect performance; 满-02 :ARG0 individual-person; 满-02 :ARG1 年龄; 要求-01 :ARG1 年龄; 要求-01
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: 招生-01 :aspect performance; city :mod 整个; 整个; 个; exist-91 :mod 只; 只
  you have, the gold does not: city :mod None; None; exist-91 :mod None; None
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 再次; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 数; 数; temporal-quantity :unit 天; have-reason-91 :ARG2 空缺-01; 临 ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :reason 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-00; 咳嗽-00; 导致-01 :ARG1 exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; but-91 :ARG2 空缺-01; 空缺-01 :ARG0 名额; 名额; 名额 :quant 1; 名额 :unit 个 ... (8 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; temporal-quantity; temporal-quantity :quant 15; temporal-quantity :unit 岁; 岁; 满-02 :temporal 当时; 满-02 :aspect state; 满-02 :polarity - ... (12 more)
  you have, the gold does not: and :op1 通过-01; 通过-01; 通过-01 :ARG0 individual-person; 未满 :ARG1 individual-person; 未满; 未满 :mod 15; 未满 :unit 岁; 通过-01 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 通过-01 :mod None; None; 通过-01 :temporal 当时; 通过-01 :aspect performance ... (5 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive :op2 开始-01; 开始-01; 开始-01 :ARG0 individual-person; 开始-01 :ARG1 学习-01; 开始-01 :mod 才; 才; 开始-01 :aspect activity
  you have, the gold does not: 考入-01 :ARG0 individual-person; consecutive :op2 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :mod None; None; 学习-01 :mod None; None; 学习-01 :mod None; None
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; 接触-00 :ARG1 乐器; 西洋; 接触-00 :temporal 之前; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :temporal 之前; 接触-01 :ARG0 individual-person; 接触-01 :polarity -; 接触-01 :mod None; None; 接触-01 :temporal 过; 过; 接触-01 :ARG1 乐器; 接触-01 :aspect performance
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG0 老师; 老师; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 分配-01 :temporal 后; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: and; and :op1 进入-01; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "军乐团"; 进入-01 :temporal 后; and :op2 分配-01; 分配-01 :ARG0 person; person; person :name name; name; name :op1 "老师" ... (2 more)
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; name; name :op1 "解放军"; name :op2 "军乐团"; have-91 :ARG1 时间 ... (45 more)
  you have, the gold does not: and :op1 处于-00; 处于-00; 处于-00 :ARG0 当年; 处于-00 :ARG1 文化; 文化; 文化 :mod 大革命; 文化 :mod 时期; and :op2 利用-01; 休息-01 :ARG1 时间; 休息-01 :ARG0 person; person; person :refer-number plural; 利用-01 :mod None; None ... (7 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 要领 :mod 乐器; 乐器; 乐器 :mod 西洋; 西洋; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 要领 :mod None; None; None :mod 西洋; 掌握-01 :manner 凭借-01; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 考核 :temporal 之后; 学习-01 :duration 阶段; 学习-01 :place 院校; 院校; 学习-01 :aspect process; 阶段 :mod 正规; 正规; 阶段 :mod 紧张; 紧张
  you have, the gold does not: 脱颖而出-01 :temporal 考核; 考核 :mod 之后; 之后 :mod 在; 阶段 :mod 学习-01; 学习-01 :mod None; None; None :op1 正规; None :op2 紧张; 阶段 :mod 院校; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; have-org-role-91 :ARG2 乐队; 乐队; 团长 :ARG3 have-org-role-91; 副; 任-01 :mod 先后; 先后; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity; consecutive :op2 出任-01; have-org-role-91 ... (3 more)
  you have, the gold does not: and :op1 任-01; and; 队长 :mod 乐队; 任-01 :temporal 间; 间; 间 :op1 date-entity; 间 :op2 date-entity; 任-01 :mod None; None; and :op2 出任-01; have-org-role-91 :ARG3 团长; 出任-01 :aspect performance; and :op3 不再-01; 团长 ... (2 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; association; association :name name; consecutive :op2 推举-01; 推举-01 :ARG1 implicit-argument; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-01; 自办-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 自办-01 :ARG1 organization; organization; organization :name name; and :op2 推举-01; 推举-01 :ARG0 person; person; person :refer-number plural; 推举-01 :ARG1 individual-person ... (5 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG0 implicit-argument; implicit-argument
  you have, the gold does not: 举办-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 精力 :quant 精力; 精力; 放到-01 :ARG2 and; and; and :op1 推广-01; 推广-01 :aspect performance; and :op2 普及-01; 普及-01; 普及-01 :ARG0 individual-person; 普及-01 :ARG1 管乐; 普及-01 :aspect performance; 普及-01 :cause 讲座; 普及-01; 普及-01 :ARG0 individual-person ... (37 more)
  you have, the gold does not: 精力 :mod 更多; 放到-01 :ARG2 推广-01; 放到-01 :temporal date-entity; 讲座 :mod None; None; None :mod 普及; 举办-01 :location 高校; 举办-01 :mod None; None; 带队-01 :ARG0 演出-01; 演出-01 :place 地方; 地方; 地方 :mod 全国; 带队-01 :mod None ... (8 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG1 and; and; and :op1 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; and :op2 主任; 主任 ... (26 more)
  you have, the gold does not: 担任-01 :ARG1 执委; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op4 "资格"; name :op5 "评审"; 执委 :mod None; None; None :mod 主任; 担任-01 :aspect state; have-org-role-91 :ARG2 competition; competition; competition :mod 全国性; competition :mod 音乐 ... (17 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授; 教授 :mod 兼职; 教授 :place 大学; 大学; 大学 :unit 所; 所; 大学 :example and; and :op1 school; school; school :name name ... (33 more)
  you have, the gold does not: and :op1 兼职; 兼职 :mod None; None; 兼职 :ARG1 individual-person; 兼职 :place university; university; university :name name; and :op3 夏令营; 夏令营; 夏令营 :mod 青少年; 青少年; 青少年 :mod 管乐; 担任-01 :mod None; None
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11; 政协 :mod 全国; 全国; consecutive :op2 进入-01; 进入-01 :temporal 从此; 从此 ... (3 more)
  you have, the gold does not: and; and :op1 当选-01; 委员 :ord None; None; None :value 11; None :unit 届; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; and :op2 进入-01; 进入-01 :mod None ... (3 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 提案-01 :aspect performance; 提出-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 10; temporal-quantity :unit 年; 年; 提出-01 :mod 连续; 连续; 提出-01 :temporal 后; 后 ... (7 more)
  you have, the gold does not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 当选-01 :temporal None; None; None :op1 date-entity; consecutive :op2 提出-01; 提出-01 :ARG1 提案; 提案 ... (11 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 出现-01 :ARG0 使用-01; 使用-01; 使用-01 :ARG1 国歌; 使用-01 :aspect performance; 出现-01 :ARG1 乱象; 乱象 :quant 一些; 一些; 乱象 :example and; and; and :op1 改变-01; 改变-01; 改变-01 :ARG1 and; and; and :op1 速度 ... (38 more)
  you have, the gold does not: 出现-01 :ARG1 使用; 使用; 使用 :poss 国歌; 使用 :mod None; None; 出现-01 :ARG2 乱象; 乱象 :mod 一些; 表示-01 :place 会上; 会上
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01 :ARG0 人; 人; 人 :quant 一些; 一些; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至 ... (18 more)
  you have, the gold does not: and :op1 作出-01; 作出-01 :ARG0 person; person; person :quant 一些; person :refer-number plural; 行为 :mod None; None; None :mod 亵渎; None :mod 侮辱; 作出-01 :mod None; None; and :op2 篡改-01; 篡改-01 :ARG0 person; person ... (13 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; 乐谱; have-mod-91 :ARG1 统一; 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; 方面 :example and ... (12 more)
  you have, the gold does not: 变动 :quant 几次; 经历-01 :temporal 历史; and :op2 exist-91; exist-91 :ARG1 版本; 统一-01 :ARG1 版本; 统一-01; 统一-01 :polarity -; exist-91 :mod None; None; exist-91; 方面 :mod None; None; None :mod 速度; None :mod 力度 ... (2 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; 看到-01; 看到-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "于海"; 看到-01 :ARG1 新闻; 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 发现-01 ... (75 more)
  you have, the gold does not: empty
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 存在-01 :ARG0 意识; 教育; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 表示-01 :temporal 发表-01; 发表-01 :place newspaper; newspaper; newspaper :name name; 表示-01 :aspect state
  you have, the gold does not: and; and :op1 发表-01; 发表-01 :location publication; publication; publication :name name; and :op2 表示-01; 存在-01 :ARG1 意识; 意识 :poss 国歌; 存在-01 :ARG2 问题; 存在-01 :mod None; None; 表示-01 :temporal 当时; 表示-01 :aspect performance
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 保护-01 ... (27 more)
  you have, the gold does not: consecutive; consecutive :op1 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 identity-91; identity-91 :ARG2 and; and :op1 第一; 第一; 第一 :mod 国家; and :op2 标志; 认为-01 :aspect performance; consecutive :op2 保护-01; 保护-01 :aspect performance; consecutive :op3 必须-01 ... (4 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; and :op1 精神; 精神 :mod 民族; 民族; and :op2 情结; 情结; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; and :op3 故事; 故事 ... (14 more)
  you have, the gold does not: and :op1 希望-01; 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG0 法律; 法律; 反映-01 :ARG1 精神; 精神 :mod None; None; 精神 :mod 爱国; 精神 :mod 故事; 反映-01 :purpose 通过-01; 通过-01; 通过-01 :ARG0 individual-person; 通过-01 :ARG1 立法-01 ... (1 more)
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "人民"; name :op3 "代表"; name :op4 "大会"; name :op5 "常务" ... (23 more)
  you have, the gold does not: 会议 :mod None; None; None :mod 委员会; None :mod 人民; None :mod 大会; None :mod 第十二届; None :mod 全国; 通过-01 :ARG1 国歌法; 国歌法; 国歌法 :mod 中华; 国歌法 :mod 人民; 国歌法 :mod 共和国; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; 中; 中 :op1 国歌; 国歌; exist-91 :ARG2 故事; 故事; 故事 :topic country; country; country :name name; name; name :op1 "中国" ... (31 more)
  you have, the gold does not: and :op1 宣布-01; 通过-01 :ARG1 s35d; 宣布-01 :temporal 后; and :op2 写下-01; identity-91 :ARG2 喝彩; 喝彩; 喝彩 :mod 国歌; 喝彩 :mod 立法; 写下-01 :mod None; None; 写下-01 :mod None; None
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 孩子 :quant 更多; 更多; 管乐; 喜欢-01 :aspect state; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 呼吁-01 :aspect performance
  you have, the gold does not: and; and :op1 呼吁-01; 孩子 :quant None; None; and :place 会上; and :aspect performance
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 4; 评为-01 :aspect performance; 评为-01 :temporal date-entity; 评选-01 :ARG0 magazine; magazine; magazine :name name ... (13 more)
  you have, the gold does not: and :op1 获评-01; 获评-01; 获评-01 :ARG0 individual-person; 获评-01 :ARG1 award; award :ord None; None; None :value 4; None :unit 届; 获评-01 :temporal date-entity; 获评-01 :aspect performance; 评选-01 :ARG0 newspaper; newspaper; newspaper :name name; 评选-01 :ARG1 individual-person ... (5 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; 授予-01 :ARG1 and; and; and :op1 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家; 名家; 名家 :mod 德艺双馨; 授予-01 :ARG2 implicit-argument ... (1 more)
  you have, the gold does not: 授予-01 :ARG0 armed-organization; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 名师; 名师 :mod None; None; None :mod 德艺双馨; 授予-01 :ARG2 individual-person; individual-person; individual-person :name name; name; name :op1 "于海"
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 出版-01 :ARG1 newspaper; 评价-02 :ARG1 individual-person; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 指挥 :ord ordinal-entity; ordinal-entity ... (83 more)
  you have, the gold does not: and :op1 出版-01; 出版-01 :ARG0 newspaper; and :op2 评价-02; 评价-02 :ARG1 军中; 军中 :mod 第一; 军中 :mod 青年; 评价-02 :ARG2 individual-person; and :op3 称-02; 称-02; 称-02 :ARG0 newspaper; 称-02 :ARG1 动作; 动作 :mod 指挥; 动作 :mod 朴实; 动作 :mod 大方 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (author :full-affirmative 立法-01(s5)); (author :full-affirmative 提案-01(s5)); (author :full-affirmative 立法-01(s5)); (author :full-affirmative 建议-01(s5)) ... (265 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before 毕业-01(s1)); (date-entity(s1) :contained root); (毕业-01(s1) :overlap date-entity(s1)); (考入-01(s1) :overlap date-entity(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 任-01(s2)); (document-creation-time :overlap 现任-01(s2)); (date-entity(s2) :overlap 任-01(s2)); (date-entity(s2) :overlap 任-01(s2)); (document-creation-time :before s3and(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before 知名-01(s4)); (document-creation-time :before 当选-01(s5)); (date-entity(s5) :overlap 当选-01(s5)); (document-creation-time :before 出生-01(s6)); (年级(s7) :overlap 参加-01(s7)); (document-creation-time :before 摸索-01(s8)); (幼年(s8) :overlap 摸索-01(s8)); (author :full-affirmative 摸索-01(s8)); (document-creation-time :before 虚报-01(s9)); (date-entity(s9) :overlap 虚报-01(s9)); (document-creation-time :before but-91(s10)); (author :full-affirmative but-91(s10)); (author :full-affirmative 录取-01(s10)); (document-creation-time :before 到-01(s11)); (armed-organization(s1) :same-entity armed-organization(s11)) ... (55 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; 少将 :mod 陆军; implicit-predicate :aspect state; 考入-01 :ARG1 organization; organization ... (1 more)
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; 军衔 :mod 陆军; identity-91 :aspect state; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; consecutive :op3 队长; consecutive :op4 团长; consecutive :op5 团长; 任-01 :aspect state; have-org-role-91; have-org-role-91 :ARG2 armed-organization
  you have, the gold does not: 任-01 :ARG1 and; and; and :op1 演奏员; have-org-role-91 :ARG1 implicit-argument; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; 任-01 :aspect performance
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG2 and; and; and :op1 委员; political-organization :ord and; and; and :op1 ordinal-entity; 届; and :op2 ordinal-entity; 届; and :op2 委员; and :op3 主席; have-org-role-91 :ARG2 organization ... (7 more)
  you have, the gold does not: s3and; s3and :op1 identity-91; identity-91 :ARG2 s3and; s3and; s3and :op1 委员; 委员 :ord None; None; None :op1 ordinal-entity; None :op2 ordinal-entity; have-org-role-91 :ARG1 individual-person; s3and :op2 委员; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 association; association ... (13 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 演奏-01; 演奏-01 :ARG1 国歌; 演奏-01 :aspect performance; 指挥 :place 活动; 活动 :topic 庆典
  you have, the gold does not: 知名-01 :reason 担任-01; 指挥 :mod 演奏; 演奏; 演奏 :mod 国歌; 指挥 :topic 活动; 活动 :mod 庆典
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :aspect process; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name ... (11 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :aspect performance; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; 提出-01 :mod 连续; 提出-01 :mod 都; 都; 会议 :mod political-organization ... (1 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 成长-01 :ARG0 出生-01; 成长-01 :aspect performance
  you have, the gold does not: 成长-01 :ARG0 individual-person; 成长-01 :aspect process
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and; and :op1 参加-01; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; 年级 :temporal 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor; and :op2 开始-01 ... (19 more)
  you have, the gold does not: s7and; s7and :op1 参加-01; 宣传队 :mod 学校; 参加-01 :temporal 时; 时; 时 :op1 年级; 年级 :mod 小学; 年级 :ord None; None; None :op1 ordinal-entity; None :op2 ordinal-entity; ordinal-entity; ordinal-entity :value 4; None :op1 竹笛 ... (19 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; 为主-01; 为主-01 :ARG0 and; individual-person :mod 幼年; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 为主-01 :ARG1 摸索-02; 摸索-02 ... (6 more)
  you have, the gold does not: and :op1 为主-00; 为主-00; 为主-00 :ARG1 and; and; 学习-01 :aspect process; and :op2 了解-01; 了解-01; 了解-01 :ARG0 individual-person; 了解-01 :ARG1 音乐; 了解-01 :aspect state; 为主-00 :ARG2 摸索-01; 摸索-01; 摸索-01 :ARG0 individual-person; 摸索-01 :aspect process ... (7 more)
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: 岁; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :aspect performance
  you have, the gold does not: 报名-01 :ARG0 individual-person
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: and :op1 体检; 体检; and :op2 政审; 政审; 满-02 :ARG0 年龄
  you have, the gold does not: and :op1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 体检-01 :aspect performance; and :op2 政审-00; 政审-00; 政审-00 :ARG0 individual-person; 政审-00 :aspect performance; 满-02 :ARG0 individual-person; 要求 :mod 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: 个
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 体检-01 :ARG1 individual-person; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 数; 数; temporal-quantity :unit 天; 天; have-reason-91 :ARG2 空缺-01; 空缺-01 :place 县; 县 ... (14 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :reason 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-00; 咳嗽-00; 导致-01 :ARG1 exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; 导致-01 :aspect performance; but-91 :ARG2 接到-01; 体检-01 :ARG0 individual-person; 后 :mod 数天; 数天 ... (10 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: 岁; 满-02 :temporal 当时; 通过-03 :ARG1 体检; 体检; 通过-03 :manner 顺利; 凭借-01 :aspect state
  you have, the gold does not: and :op1 consecutive; 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 体检-01 :aspect performance; 通过-03 :mod 顺利; 通过-03 :temporal 当时; and; and :op2 满-02; and :temporal 后来; 后来
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :mod 正式; 正式; 开始-01 :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  you have, the gold does not: 接触-00 :mod 完全; 完全
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 吹奏-00 :aspect habitual
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; 小时 ... (21 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 have-91; have-91 :ARG1 学员; armed-organization :part 学员; have-91 :ARG2 时间; 时间 :mod 专业; 时间 :duration temporal-quantity; temporal-quantity :mod 不到; 不到; have-91 :mod 只; 只; have-91 :frequency 天; 天; 天 :mod 每 ... (22 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :reason 凭借-01; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 考核; 考核 :temporal 之后; 学习-01 :duration 阶段; 学习-01 :place 院校; 学习-01 :aspect process
  you have, the gold does not: 脱颖而出-01 :temporal 中; 中; 中 :op1 考核-00; 考核-00; 考核-00 :mod 之后; 阶段 :mod 院校; 学习-01 :ARG1 阶段; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity; 任-01 :aspect state; consecutive :op2 出任-01; have-org-role-91; 出任-01 :aspect state; consecutive :op3 不再-01; 担任-01 :aspect state
  you have, the gold does not: and :op1 任-01; and; have-org-role-91 :ARG1 individual-person; 队长 :mod 乐队; 任-01 :duration 间; 间; 间 :op1 date-entity; 间 :op2 date-entity; 任-01 :aspect performance; and :op2 出任-01; have-org-role-91 :ARG3 团长; have-org-role-91 :ARG1 individual-person; 出任-01 :aspect performance; and :op3 不再-01 ... (3 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: 自办-01 :ARG1 association; association; association :name name; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: 自办-01 :ARG1 organization; organization; organization :name name; 主席 :ord None; None; None :value 1; have-org-role-91 :ARG3 主席; have-org-role-91; have-org-role-91 :ARG1 implicit-argument; have-org-role-91 :ARG2 organization; 推举-01 :mod 并; 并
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and; and :op1 放到-01; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; and; and :op1 推广-01; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; and :op2 普及-01; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; and :op2 举办-01; 普及-01 :cause 讲座 ... (25 more)
  you have, the gold does not: s23and; s23and :op1 放到-01; 精力 :quant 更多; 更多; 放到-01 :ARG2 s23and; s23and; s23and :op1 推广-01; s23and :op2 普及-01; 放到-01 :temporal 后; s23and :op2 举办-01; 讲座 :mod 音乐; 讲座 :mod 普及; 普及; 举办-01 :mod 先后 ... (17 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: have-org-role-91 :ARG2 association; association; association :name name; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; 评委 :place 比赛; 比赛 :topic 音乐; 比赛 :quant 许多; have-org-role-91 :ARG3 评委; have-org-role-91 :ARG2 大赛 ... (2 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 organization; organization; organization :name name; 担任-01 :mod 还; 还; 评委 :quant 许多; 评委 :topic 比赛; 比赛 :mod 音乐; 评委 :topic 大赛; 大赛 :mod 管乐; have-org-role-91 :ARG1 individual-person
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and; and :op1 identity-91; 大学 :example and; and; and :op1 school; school; school :name name; and :op2 school; school; school :name name; and :op3 school; school; school :name name; and :op4 等 ... (18 more)
  you have, the gold does not: s25and; s25and :op1 identity-91; 大学 :example None; None; None :op1 university; university; university :name name; None :op2 university; university; university :name name; None :op3 university; university; university :name name; None :op4 等 ... (21 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11; 政协 :mod 全国; 全国; 参政-01 :aspect activity; 连任-01 :aspect state
  you have, the gold does not: 委员 :ord None; None; None :value 11; None :unit 届; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 参政-01 :aspect performance; 连任-01 :ARG1 委员; 委员 ... (7 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :aspect process; 提案-01 :aspect performance; 年; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 提出-01 :aspect performance
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :aspect performance; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :mod 都 ... (5 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 出现-01 :ARG0 使用-01; 使用-01; 使用-01 :ARG1 国歌; 使用-01 :aspect performance; 乱象 :example and; and; and :op1 改变-01; 改变-01 :ARG1 and; and; and :op1 速度; 速度 :mod 国歌; and :op2 情绪; 情绪; 情绪 :mod 国歌 ... (19 more)
  you have, the gold does not: 乱象 :example None; None; None :op1 改变-01; 改变-01 :ARG1 速度; 速度 :possessor 国歌; None :op2 嬉笑-00; 嬉笑-00 :temporal 时; 时; 时 :op1 演唱-00; 演唱-00; 演唱-00 :ARG1 国歌; 演唱-00 :aspect performance; None :op3 打闹-00; None :op4 播放-01 ... (6 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至; 行为 :example 篡改-01; 篡改-01 :end-state have-example-91; have-example-91 :ARG2 and; and ... (6 more)
  you have, the gold does not: have-example-91 :ARG1 作出-01; 行为 :topic 国歌; 行为 :mod s29and; s29and; s29and :op1 不尊重-00; 不尊重-00; 不尊重-00 :ARG1 国歌; s29and :op2 亵渎-01; 亵渎-01; 亵渎-01 :ARG1 国歌; s29and :op3 侮辱-01; 侮辱-01; 侮辱-01 :ARG1 国歌; 侮辱-01 :mod 甚至 ... (8 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: and; and :op1 经历-01; 变动 :quant 几; 几; 变动 :unit 次; 次; and :op2 have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 统一; have-mod-91 :polarity -; and :op3 exist-91; exist-91; exist-91 :ARG1 方面 ... (12 more)
  you have, the gold does not: s30and; s30and :op1 经历-01; 变动 :quant 几次; 几次; s30and :op2 have-mod-91; have-mod-91 :ARG1 版本; have-mod-91 :ARG2 统一-00; 统一-00; 统一-00 :polarity -; s30and :op3 have-91; have-91; have-91 :polarity -; have-91 :ARG1 国歌; have-91 :ARG2 标准 ... (8 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: 看到-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :unit 位; 位; 音乐家 :quant 1; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本; 引用-01 :ARG1 版本; 引用-01; 引用-01 :ARG0 报道-01; 报道-01 ... (39 more)
  you have, the gold does not: 看到-01 :ARG1 音乐家; 音乐家 :quant 一位; 一位; 发现-01 :ARG1 新闻; 新闻 :topic 错误; 版本 :part 错误; 版本 :mod 国歌; 发现-01 :aspect performance; 看到-01 :temporal 时; 时; 时 :op1 初审-01; 初审-01; 初审-01 :ARG1 草案; 草案 :mod 国歌法 ... (17 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 存在-01 :ARG0 意识; 教育 :mod 国歌; 表示-01 :temporal 发表-01; 表示-01 :aspect state
  you have, the gold does not: 存在-01 :topic 意识; 意识 :possessor 国歌; 表示-01 :temporal 时; 时; 时 :op1 发表-01; 表示-01 :mod 还; 还; 表示-01 :aspect performance
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 保护-01 :aspect process; 受到-01 :aspect performance ... (11 more)
  you have, the gold does not: consecutive; consecutive :op1 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 and; 声音 :ord None; None; None :value 1; and :op3 保护-01; 保护-01 :mod 理应; 理应; 保护-01 :aspect performance; 认为-01 :mod 为此; 为此 ... (5 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 主义 :topic 爱国; 故事 :topic country; country; country :name name; name; name :op1 "中国"; 渗透-01 :ARG0 and; 渗透-01; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01 ... (2 more)
  you have, the gold does not: 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG0 国歌; 反映-01 :ARG1 and; 情结 :mod 爱国; 故事 :mod 中国; 中国; 反映-01 :manner 立法-01; 立法-01 :ARG0 individual-person; 立法-01 :aspect performance; 反映-01 :aspect performance
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; ordinal-entity; ordinal-entity :value 12; ordinal-entity :unit 届; 届; 表决-01 :mod 全体 ... (5 more)
  you have, the gold does not: 会议 :mod 全体; 会议 :ord None; None; None :value 3; None :unit 次; None :value 29; None :unit 次; 会议 :part 会议; 会议; 会议 :ord None; government-organization :part 会议; government-organization; government-organization :name name
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; 中; 中 :op1 国歌; exist-91 :ARG2 故事; 故事 :topic country; country; country :name name; name :op1 "中国"; exist-91 :aspect state ... (11 more)
  you have, the gold does not: None :ARG1 感慨; None; None :ARG2 and; and :op1 None; None; None :ARG1 国歌; None :ARG2 故事; 故事 :mod 中国; 中国; None :ARG1 国歌; None :ARG2 精神; and :op2 None; 喝彩-01 :ARG0 individual-person; 立法-01 :mod 终于 ... (11 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 让-02 :aspect endeavor
  you have, the gold does not: 让-02 :aspect performance; 呼吁-01 :mod 也; 也; 呼吁-01 :mod 曾; 曾
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 4; 人物 :temporal date-entity; 人物 :topic 音乐; 人物 :place country; country; country :name name; name; name :op1 "中国"
  you have, the gold does not: award :ord None; None; None :value 4; None :unit 届; 人物 :mod 音乐; 人物 :mod 中国; 中国; 评选-01 :temporal date-entity
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家; 名家; 名家 :mod 德艺双馨
  you have, the gold does not: 授予-01 :ARG1 award; award; award :name name; name; name :op1 "德艺双馨"; name :op2 "的"; name :op3 "名师"; name :op4 "名家"
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and; and :op1 评价-02; 评价-02 :ARG1 individual-person; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 军中; 指挥 :ord ordinal-entity; ordinal-entity ... (77 more)
  you have, the gold does not: s40and; s40and :op1 评价-02; 评价-02 :ARG1 publication; publication; publication :name name; name :op1 "军中"; name :op2 "第一"; name :op3 "青年"; name :op4 "指挥"; 评价-02 :ARG2 individual-person; name; s40and :op2 称-02; 称-02; 称-02 :ARG0 newspaper ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :after 成为-01(s5)); (author :full-affirmative 提案-01(s5)); (author :full-affirmative 立法-01(s5)); (出生-01(s6) :after 成长-01(s6)); (成长-01(s6) :overlap 喜欢-01(s6)); (city(s1) :same-entity city(s6)); (参加-01(s7) :overlap 开始-01(s7)); (author :neutral-affirmative 演奏-01(s7)); (document-creation-time :before 为主-01(s8)); (为主-01(s8) :overlap 学习-01(s8)) ... (171 more)
  you have, the gold does not: (document-creation-time :before 考入-01(s1)); (考入-01(s1) :before 毕业-01(s1)); (root :contained date-entity(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 任-01(s2)); (document-creation-time :overlap 现任-01(s2)); (root :contained date-entity(s2)); (root :contained date-entity(s2)); (date-entity(s2) :overlap 任-01(s2)); (date-entity(s2) :overlap 任-01(s2)); (author :full-affirmative have-org-role-91(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :overlap 享受-01(s3)); (享受-01(s3) :before 颁发-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before 担任-01(s4)); (document-creation-time :before 提出-01(s5)); (root :contained date-entity(s5)); (date-entity(s5) :overlap 当选-01(s5)); (提出-01(s5) :overlap 立法-01(s5)); (提出-01(s5) :overlap 成为-01(s5)); (document-creation-time :before 出生-01(s6)); (出生-01(s6) :overlap 喜欢-01(s6)); (成长-01(s6) :before 出生-01(s6)); (root :contained date-entity(s6)); (开始-01(s7) :before 参加-01(s7)); (document-creation-time :before 为主-00(s8)) ... (117 more)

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
