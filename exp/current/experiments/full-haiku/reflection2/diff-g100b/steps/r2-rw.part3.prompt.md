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
- Every node, without exception, is `(variable / concept)`. This covers `and`, `consecutive`, `identity-91`, `have-91`, quantities, the `name` nodes and every bare word: `:op1 (s14x1 / 花)`, `:ARG2 (s8x7 / 灵感)`, `:ARG1 (s9x19 / 作品)`, `:mod (s1x4 / 实境)`, `:op2 (s5x12 / 高铁)`. A node written without a variable (`(and :op1 …)`, `(预算 :ARG1-of …)`, `:op1 花`) counts as wrong in every one of its relations. This was the biggest error in both runs.
  - A node used again in the same sentence is its variable alone, and that variable must be defined in that sentence.
  - Document-level triples may only use variables defined in the graphs. Never use a sentence number like `s21` or a concept name.
- Each sentence gets exactly ONE rooted graph, with no second top-level graph and no empty graph. Never stop early: the last sentences count as much as the first. Close every `(`.
- Put `:aspect` on every event in the graph. Never put `:modal-strength` in the graph. Give modality at document level instead:
  - `(author :full-affirmative X)` for EVERY event, including events in relative clauses, purposes and `identity-91`/`have-91` nodes, not just the main one.
  - `:full-negative` for an event with `:polarity -`.
  - 可 (may/can) → `(author :neutral-affirmative event)` on the 得到/获得/选择 event.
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
- Concepts are the Chinese tokens as written: 后, 之前, 从小, 多次, 孩子, 美元, 天, 妻子, 年, 地震.
  - Never translate them. No dollar, `committee`, `we`, `earthquake` for 地震, or `奖`→award as a concept.
  - English type words are only named-entity types: a named quake "恒春 地震" → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
  - Do not merge space-separated tokens into one concept: 团长 :mod 副, 总监 :mod 音乐, 教授 :mod 兼职, 人 :ARG0-of 建议-01 (not 建议人), 音乐家 :mod 老 (not 老音乐家).
  - Do not split one token either. Exception (gold, every time): 淘汰 豁免权 / 下一场 挑战 的 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod 下一场)) :aspect process))`.
  - A name keeps the tokens as they are: "海蒂·克隆" is one `:op1`; "解放军报" is one `:op1`.
- Heading lines such as "争议 ：" → the bare noun `(s8a / 争议)`, with no -00 sense and no aspect.
- People:
  - An overt 他 is ALWAYS `(individual-person :refer-person 3rd :refer-number singular)`, never implicit-argument.
  - Only a dropped subject is `(sX / implicit-argument)`; no refer attributes are needed on it.
  - A named person is `individual-person`. 我们 is `(person :refer-person 1st :refer-number plural)`; 咱 is `incl`. 评审们 → `(评审 :refer-number plural)`.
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
  - A chain of place tokens written together is one named entity with all tokens, suffixes included:
    - 台湾 花莲 县 → `(county :name "台湾" "花莲" "县")`.
    - 花莲 县 秀林 乡 和平 村 → one county name with all six tokens.
    - 全 台 → `(region :name "全" "台")`.
    - (Earlier gold also had 山东 日照 → `city 日照 :place province 山东`.)
  - A bare common noun stays a plain concept: 军乐团 alone, 教育部, 工程兵 → `(兵 :topic 工程)`, 会上.
  - A sub-unit is a plain noun that is `:part` of the named body: 解放军 总 政治部 → `(政治部 :mod 总 :part (armed-organization :name "解放军"))`.
  - Types:
    - magazine (美丽佳人, 音乐周报)
    - newspaper (报)
    - region (台湾)
    - road
    - company (惠普公司, 欧莱雅, SPiN)
    - organization (teams such as 梦之队, 保持真我队)
    - armed-organization (解放军, 解放军 军乐团)
    - country (中国, 中华 人民 共和国)
    - university/school (学院/大学)
    - museum (美术馆)
    - show (programmes; 天桥 骄子 第十一季 → `show "天桥" "骄子" :ord (ordinal-entity :value 11 :unit 季)`)
    - festival
    - award (honours: "北京 十大 杰出 青年" with `:ord (ordinal-entity :value 4 :unit 届)`, not "第四届" in the name)
    - law (国歌法)
- Office and role nouns: every post held in an organization is the role noun with `:ARG3-of (have-org-role-91 :ARG2 org)`. The gold writes `-91` here, not `-92`.
  - This covers 委员, 演奏员, 指挥, 团长, 总监 (美丽佳人 杂志 总监), 编辑, 理事, 主席, 常委, 执委, 评委 and 指挥家 (`:ARG2 军旅`).
  - Several posts in the same organization share one have-org-role-91 node, re-entered: `(s2x3 / 指挥 :ARG3-of s2h)`.
  - Never just `:mod 政协`, `:possessor org` or `:part-of org`.
  - For a spouse: `(徐榛蔚 :ARG1-of (have-rel-role-91 :ARG2 husband :ARG4 妻子))`.
- Biography openings ("X，A人，B，C，毕业于…，考入…"): each apposed descriptor is its own `identity-91 :ARG1 X :ARG2 descriptor` (aspect state), as an `:opN` of the root `and`, followed by the verbs.
  - X 人 → `(人 :place (city 日照 :place (province 山东)))`.
- Copulas 是/为 → `identity-91 :ARG1 subject :ARG2 predicate`, with `:aspect state`. Never `have-role-91`, 是-01 or 教授-00.
  - "X 是 N所大学的兼职教授" → `(identity-91 :ARG2 (教授 :mod 兼职 :place (大学 …)))`.
  - A noun apposed to a name (超级名模 海蒂·克隆) → `(individual-person :ARG1-of (identity-91 :ARG2 名模))`.
- Holding posts:
  - 任/担任 → 任-01/担任-01 `:ARG1` post (performance).
  - 现任 = 现任-01, not 任 :mod 现.
  - 先后 任 A、B、C (a series of posts) → `:ARG1 (consecutive :op1 A :op2 B …)`.
  - The span during which a post was held is `:duration (间 :op1 date :op2 date)` or `(between …)`, not `:temporal`.
  - 至 X 不再 担任 → `(不再-01 :ARG0 (担任-01 :ARG1 post) :temporal (至 :op1 date))`.
- Predicate senses: look the lemma up before writing -00. Senses checked so far:
  - 进行: 以 X 形式 进行 / 比赛 进行 → `进行-04 :ARG0 thing :manner (形式 :mod 队制)`, aspect performance. 进行 + an activity noun (进行 对比) → 进行-01 :ARG1 activity.
  - 来到-01 (ARG0 comer, ARG1 place); 前往-01 and 赴-01 (ARG0, ARG1 goal).
  - 回到-01, 胜出-01, 包含-01 (ARG0 whole, ARG1 part; aspect state), 用作-01 (ARG1 thing, ARG2 use; aspect state), 作为-01, 协助-02 (ARG0 helper, ARG1 person helped, ARG2 task).
  - 有别于 Y → `有别-01 :ARG0 X :ARG1 Y`. 分为 两队 → `分-01 :ARG0 divider :ARG1 thing :ARG2 parts`.
  - 争取 X → `争取-01 :ARG0 :ARG2 X` (gold).
  - 取代 Y 在 Z 的 位置 → `取代-01 :ARG0 replacer :ARG1 Y :ARG2 位置`.
  - 称 "…" (says, claims) → `称-02 :ARG0 speaker :ARG1 content`. 称 X 为 "…" (names) → 称-01 (ARG0 namer, ARG1 X, ARG2 name).
  - 认为: the gold has used both -01 and -02 for a content clause. Default 认为-01 with ARG1 the clause.
  - 通过 a test = 通过-03, 通过 a law = 通过-01. 表决 通过 a law → `(表决-01 :ARG0 会议 :ARG1 (通过-01 :ARG1 law))`.
  - 获评/评为 → 评为-01 (ARG1 person, ARG2 title). 评价 → 评价-02.
  - 满-02 (ARG0 entity, ARG1 point reached): 未满 15 岁 / 未满 年龄 要求 → `满-02 :polarity -`.
  - 立法-01: 为 国歌 立法 → `立法-01 :affectee 国歌`.
  - 专访 → `专访-01 :ARG0 magazine :ARG1 person`. 价值 X → `价值-01 :ARG1 monetary-quantity` (state). 给予-01 (ARG0 giver, ARG2 recipient).
  - 离谱 → `离谱-01 :ARG0 thing :degree intensifier` (not have-mod-91).
  - 不足 一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit 天)))`.
  - 现任-01, 自办-01, 连任-01, 带队-01, 放到-01, 写下-01, 脱颖而出-01, 经历-01, 存在-01, 喝彩-01, 罹难-01, 受伤-01, 倒塌-01.
  - 接触-00, 吹奏-00, 投选-00, 晋身-00 (ARG1 时装周). 成长-01 (performance). 提案-01 (ARG0 proposer).
- Modal verbs that are words of the sentence become concepts. Use the word as written:
  - 必须 → `(必须-01 :ARG0 event)` (ARG0 = what is necessary).
  - 须 → `(须-01 :ARG0 subject :ARG1 event)`. Give it `:aspect state`, `(author :full-affirmative 须)` and `(须 :unspecified event)` for each event under it.
  - 要 inside 呼吁 (呼吁 要 让 …) is not a concept: `(呼吁-01 :ARG2 让-02)`.
  - 可/可以/能 (may/can) is not a concept.
  - 会 (future or habitual) adds nothing.
  - 不应/不可/不能 → `:polarity -` on the event.
- Quantities:
  - A classifier becomes `:unit` on its noun: `(设计师 :quant 16 :unit 位)`, also 款, 名, 个, 辆, 部, 套, 则, 次, 所, 处, 份.
  - 一位/一个/一辆 → `:quant 1 :unit 位/个/辆`.
  - An ordinal with a measure word: `(ordinal-entity :value 11 :unit 届/季/次)`. 第十一届、十二届 → `:ord (and :op1 ordinal :op2 ordinal)`.
  - Money written as a digit plus a unit token stays as written: 5.6 万元 → `:quant 5.6 :unit 万元`; 1000 美元 → `:quant 1000 :unit 美元`.
  - Money written in Chinese numerals inside one token is converted: 五万美元 → `:quant 50000 :unit 美元`, 二万五千美元 → 25000, 一 万美元 → 10000.
  - 一些/许多/所有/几/几十/十余/数 go in `:quant`; 每/每位 go in `:mod`.
  - 每队 设计师 → `(设计师 :part (每队))` (gold, consistently).
  - Years and days: `temporal-quantity :unit 年/天`. Age: `:age (temporal-quantity :quant 13 :unit 岁)`. 70 多岁 → `:age (多 :op1 70)`.
- "X 有 N 美元 的 预算 和 M 天 的 时间 完成 作品" → `(have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 monetary-quantity)) :op2 (时间 :ARG1-of (identity-91 :ARG2 temporal-quantity))) :purpose (完成-01 :ARG0 X :ARG1 作品))`. Every one of these nodes needs a variable.
- Existence and properties:
  - 有 meaning "there is Y at/in X" → `exist-91 :ARG1 location :ARG2 theme` (never 有-01). 只 goes in `:mod`; 没有 gets `:polarity -`.
    - 国歌 中 有 Y → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 Y)`.
    - 整个 高密 只有 8 个 名额 → `(exist-91 :ARG1 (city 高密 :mod 整个) :ARG2 名额 :mod 只)`.
  - A presentational 有 followed by a verb ("本季 有 16 位 设计师 争取 冠军 头衔") is not a node. The verb is the root, and the time or place is `:temporal`/`:place`: `(争取-01 :ARG0 (设计师 :quant 16 :unit 位) :ARG2 头衔 :temporal 本季)`.
  - 婚姻 是 一男一女 之间 → `(exist-91 :ARG1 (之间 :op1 (and :op1 男 :op2 女)) :ARG2 婚姻)`.
  - An adjective predicate with no PropBank entry (人数不均, 版本 不 统一, 灾情 严重) → `have-mod-91`. 知名 → 知名-01.
  - Possession (学员 只有 时间) → `have-91`.
- Subsets: X 当中 的 Y, and "N：A、B、C" naming members → `Y :ARG1-of (include-91 :ARG2 X)`.
  - 时尚之都：伦敦、巴黎… → `(时尚之都 :place (continent 欧洲) :ARG1-of (include-91 :ARG2 (and city …)))`.
- Relative clauses: the modified noun stays the node in its slot, and the verb hangs from it with `:ARGn-of`.
  - 由惠普公司提供的软件 → `(软件 :ARG1-of (提供-01 :ARG0 company))`.
  - Never put the verb in a list where the noun should be.
  - 机会 to do V → `(机会 :ARG1-of (identity-91 :ARG2 V))`.
  - In "X 的 Y", X is `:possessor` (a person or organization) or `:mod`/`:topic` (a thing).
  - Quoted content introduced by a noun (写下 感慨：“…”) → `(感慨 :ARG1-of (identity-91 :ARG2 content))`.
- Clause links:
  - 因…而 / 由于 / 因为 / 鉴于 → `have-reason-91 :ARG1 result :ARG2 reason`, or `:reason`. A physical cause may be `:cause` (受 地震 影响 而 封闭 → `封闭-01 :cause (影响-01 :ARG0 地震)`).
  - "A，他 只好 B" → A is the `:reason` of B.
  - 凭借 X → `:reason (凭借-01 :ARG0 person :ARG1 X)`, not `:manner`.
  - 虽然…但 / 但 / 不过 / 却 → `but-91 :ARG1 first clause :ARG2 the 但 clause`, or `contrast-91`. A 却 inside an `and` list can stay `:mod 却`. Never `and-contrast`, never `have-concession-91`.
  - Narrative sequences (并, 之后, 后来, 从此, 随后, 结果, A 之后 才 B) → `consecutive`. Use `and` only for parallel facts.
  - 进入 政界 参政 → `进入-01 :purpose 参政-01`.
  - Sentence-initial 例如 → `(have-example-91 :ARG2 main event)`.
- Temporal clauses take their event as `:op1` of the Chinese word, attached with `:temporal`: `(后 :op1 当选-01)`, `(之前 :op1 离开-01)`, `(时 :op1 发生-01)`, `(截至 :op1 date-entity)`, `(期间 :op1 地震)`.
  - 自 2008 年 当选 … 后 → `(后 :op1 (当选-01 :temporal date-entity))`; there is no 自 node.
  - 四个月内 → `(内 :op1 temporal-quantity)`.
  - 1968 年 底 → `(底 :part-of date-entity)`.
  - 翌年, 事先, 早前, 当时, 当年, 近年来, 最后 → their own concepts, under `:temporal`.
  - 在 会上 / 在 本次 挑战 中 → `:place 会上` / `:place (挑战 :mod 本次)`.
- Adverbs: 先后, 曾, 才, 也, 还, 甚至, 连续, 同样, 并, 都, 却, 仍然, 分别, 只好, 不仅, 均, 结果, 成功 → `:mod` on the event. 再次, 多次, 经常 → `:frequency`. 亲自, 一同 → `:manner`. 一直 → `:temporal` or `:mod`.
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
  - 被 X 分配 吹奏 Y → `(分配-01 :ARG0 X :ARG1 吹奏-00 :ARG2 person)`.
  - For a design made for someone (为 X 设计), attach X as `:affectee`.
- Aspect:
  - A single act is `performance`, even a contest entry, a scheduled event or a rule like "所有 挑战赛 以 队制 形式 进行".
  - Repeated acts over years (连续十年提出, regular playing of an instrument) are `habitual`.
  - Holding a post, possession, identity, 包含, 用作, 享受, 知名 and 喜欢 are `state`.
  - A learning process is `process`.
  - Don't call a single event `activity`.
- Reported speech (表示, 称, 认为, 宣布, 指出): the content clause is ARG1. Do not write `:quote`. "在 Y 时 表示 Z" → `(表示-01 :ARG1 Z :temporal Y-event)`.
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
(s1a / 批准-01
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "方济各")
        :ARG1-of (s1h / have-org-role-91
            :ARG2 (s1o / religious-organization
                :name (s1on / name :op1 "天主教"))
            :ARG3 教宗))
    :ARG1 (s1b / 祝福-01
        :ARG0 (s1pr / 神父)
        :ARG1 (s1c / 伴侣
            :mod 同性
            :ARG1-of (s1j / 结合-02
                :aspect performance))
        :aspect performance)
    :reason (s1r / 认为-01
        :ARG0 (s1i / implicit-argument)
        :ARG1 (s1ss / 受到-01
            :ARG0 s1c
            :ARG1 (考究 :mod 道德)
            :temporal (s1sh / 时
                :op1 (s1g / 获得-01
                    :ARG0 s1c
                    :ARG1 (and
                        :op1 (恩典 :possessor (s1gd / 上帝))
                        :op2 慈爱)
                    :aspect performance))
            :polarity -
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2r / 重申-01
    :ARG0 (s2p / individual-person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2a / and
        :op1 (s2e / exist-91
            :ARG1 (s2z / 之间
                :op1 (and :op1 男 :op2 女))
            :ARG2 婚姻
            :mod 只
            :aspect state)
        :op2 (s2j / 进行-01
            :ARG1 (s2w / 仪式 :mod 祝福)
            :companion (s2jh / 结合-02
                :mod 民事
                :aspect performance)
            :mod 同时
            :polarity -
            :aspect performance)
        :op3 (s2o / 出现-01
            :ARG1 (and
                :op1 (服饰 :mod 婚礼)
                :op2 手势)
            :mod 亦
            :polarity -
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 宣布-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3r / have-org-role-91
            :ARG2 (s3o / religious-organization
                :name (s3on / name :op1 "天主教"))
            :ARG3 教宗))
    :ARG1 (and
        :op1 (s3al / 允许-01
            :ARG1 (s3q / 神父)
            :ARG2 (s3b / 祝福-01
                :ARG0 s3q
                :ARG1 (s3pa / 伴侣 :mod 同性)
                :mod (情况 :mod 某些)
                :aspect performance)
            :aspect state)
        :op2 (s3h / 具有-01
            :ARG0 s3al
            :ARG1 (意义 :mod 重要)
            :topic (s3c / 社区
                :mod 同性恋
                :part-of (s3ch / religious-organization
                    :name (s3chn / name :op1 "罗马" :op2 "天主教会")))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 表示-01
    :ARG0 (s4g / country
        :name (s4gn / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4al / 允许-01
            :ARG1 (s4pr / 神父)
            :ARG2 (s4bl / 祝福-01
                :ARG0 s4pr
                :ARG1 (and
                    :op1 (s4pa / 伴侣 :mod 同性)
                    :op2 (伴侣 :mod (传统 :polarity -)))
                :mod (情况 :mod 某些)
                :aspect performance)
            :aspect state)
        :ARG2 (s4c / and
            :op1 (s4cy / 成为-01
                :ARG0 s4bl
                :ARG1 (一部分 :part-of (仪式 :mod 教堂 :mod 正式))
                :polarity -
                :aspect state)
            :op2 (s4lk / 联系-01
                :ARG0 s4bl
                :ARG1 (or
                    :op1 (结合-02 :mod 民事)
                    :op2 婚礼)
                :mod 也
                :polarity -
                :aspect performance)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5ad / and
    :op1 (s5a / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5r / have-org-role-91
                :ARG2 (s5o / religious-organization
                    :name (s5on / name :op1 "天主教"))
                :ARG3 教宗))
        :ARG1 (s5w / 文件
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5g / country
                    :name (s5gn / name :op1 "梵蒂冈"))))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5b / 宣布-01
        :ARG0 s5p
        :ARG1 (and
            :op1 (s5y / 变化 :mod 这 :quant 1)
            :op2 (s5x / or
                :op1 (s5bz / 阻止-01
                    :ARG0 (s5pl / person :refer-number plural)
                    :ARG1 (s5jc / 接触-01
                        :ARG0 s5o
                        :theme (s5pe / person
                            :ARG0-of (s5sk / 寻求-01
                                :ARG1 (帮助 :ARG0 (s5gd / 上帝))
                                :manner (s5tg / 通过-05
                                    :ARG0 s5pe
                                    :ARG1 (祝福-01 :mod 简单)
                                    :aspect performance)
                                :mod (情况 :mod 各种)
                                :aspect performance)))
                    :polarity -
                    :aspect performance)
                :op2 (s5lj / 禁止-01
                    :ARG0 s5pl
                    :ARG1 s5jc
                    :polarity -
                    :aspect performance)))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6s / 表示-01
    :ARG0 (s6g / country
        :name (s6gn / name :op1 "梵蒂冈"))
    :ARG1 (s6b / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6t / thing :mod 这)
            :ARG1 (s6m / 标志
                :topic (and
                    :op1 (s6hu / 欢迎-01
                        :ARG0 (s6gd / 上帝)
                        :ARG1 (人 :quant 所有)
                        :aspect performance)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 (人 :quant 所有)
                        :aspect performance)))
            :aspect state)
        :ARG2 (s6z / 指出-01
            :ARG0 (s6w / 文件 :mod 该)
            :ARG1 (s6x / 须-01
                :ARG0 (s6sh / 神父)
                :ARG1 (s6d / 决定-01
                    :ARG0 s6sh
                    :mod (基础 :mod 逐案)
                    :aspect performance)
                :aspect state)
            :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7s / 表示-01
    :ARG0 (s7g / country
        :name (s7gn / name :op1 "梵蒂冈"))
    :ARG1 (s7v / 视-02
        :ARG0 s7g
        :ARG1 婚姻
        :ARG2 (s7z / 之间
            :op1 (and :op1 男 :op2 女))
        :mod 仍然
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8s / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8r / have-org-role-91
            :ARG2 (s8o / government-organization
                :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 部长)
        :ARG1-of (identity-91 :ARG2 (主教 :mod 总)))
    :ARG1 (s8h / have-mod-91
        :ARG1 (s8dc / 声明 :mod 新)
        :ARG2 坚定
        :topic (教义
            :possessor (s8ch / religious-organization)
            :mod 传统
            :topic 婚姻)
        :mod 仍然
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 要求-02
    :ARG1 (s9p / person
        :refer-number plural
        :ARG0-of (s9j / 接受-01
            :ARG1 (s9b / 祝福-01
                :aspect performance)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (and
            :op1 (完美 :mod 道德)
            :op2 (分析 :mod 道德 :mod 彻底))
        :temporal 事先
        :aspect performance)
    :source (s9dc / 声明 :mod 这份)
    :polarity -
    :aspect state)

# ::snt 10
# sentence level graph:
(s10t / 表示-01
    :ARG0 (s10g / country
        :name (s10gn / name :op1 "梵蒂冈"))
    :temporal (s10y / date-entity :year 2021)
    :ARG1 (s10r / have-reason-91
        :ARG1 (s10a / 祝福-01
            :ARG0 (s10pr / 神父)
            :ARG1 (婚姻 :mod 同性)
            :polarity -
            :aspect performance)
        :ARG2 (s10b / 祝福-01
            :ARG0 (s10gd / 上帝)
            :ARG1 罪恶
            :polarity -
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 祝福
        :ARG2 (仪式
            :mod 礼拜
            :topic (or :op1 祈祷 :op2 祈求))
        :aspect state)
    :op2 (s11e / 执行-01
        :ARG0 (s11pr / 神父)
        :ARG1 祝福
        :aspect habitual)
    :op3 (s11q / 请求-01
        :ARG0 s11pr
        :ARG1 (s11gd / 上帝)
        :ARG2 (s11bd / 表示-01
            :ARG0 s11gd
            :ARG1 仁慈
            :ARG2 (or
                :op1 (人 :ARG1-of (s11bl / 祝福-01))
                :op2 人民)
            :aspect performance)
        :aspect performance)
    :op4 (but-91
        :ARG1 (s11g / 改变-01
            :ARG0 (s11c / 天主教堂)
            :ARG1 (立场 :mod 基本 :possessor s11c)
            :polarity -
            :aspect performance)
        :ARG2 (s11bm / 表明-01
            :ARG2 s11g
            :ARG1 (s11hu / 缓和-01
                :ARG1 (立场
                    :possessor s11c
                    :topic (问题 :mod 这个))
                :mod 一定
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12e / and
    :op1 (s12c / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 教宗
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12p
        :ARG1 (s12x / 吸引-02
            :ARG0 s12p
            :ARG1 (s12g / 群体 :mod 性 :mod 少数)
            :ARG2 (s12j / 进入-01
                :ARG0 s12g
                :ARG1 (s12ch / religious-organization)
                :aspect performance)
            :manner (s12tg / 通过-05
                :ARG0 s12p
                :ARG1 (s12gg / 改变-01
                    :ARG0 s12p
                    :ARG1 (教义 :mod 道德 :quant 某些)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :mod 一直
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13e / have-example-91
    :ARG2 (s13b / but-91
        :ARG1 (s13t / 教导-01
            :ARG0 (s13c / religious-organization)
            :ARG1 (者 :mod 同性恋)
            :ARG2 (s13i / identity-91
                :ARG1 (吸引 :mod 同性)
                :ARG2 罪
                :polarity -
                :aspect state)
            :aspect state)
        :ARG2 (s13j / identity-91
            :ARG1 (性行为 :mod 同性)
            :ARG2 罪
            :mod 却
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (document-creation-time :before s2r)
               (document-creation-time :before s3a)
               (document-creation-time :before s4t)
               (document-creation-time :before s5a)
               (document-creation-time :before s6s)
               (document-creation-time :before s7s)
               (document-creation-time :before s8s)
               (document-creation-time :before s9r)
               (document-creation-time :before s10t)
               (document-creation-time :before s11i)
               (document-creation-time :before s12c)
               (document-creation-time :before s13t)
               (s1a :overlap s1b)
               (s1a :overlap s1j)
               (s1a :overlap s1r)
               (s1r :overlap s1ss)
               (s1ss :before s1g)
               (s2r :overlap s2e)
               (s2r :overlap s2j)
               (s2r :overlap s2o)
               (s2j :overlap s2jh)
               (s3a :overlap s3al)
               (s3a :overlap s3h)
               (s3al :overlap s3b)
               (s4t :overlap s4al)
               (s4al :overlap s4bl)
               (s4t :overlap s4cy)
               (s4t :overlap s4lk)
               (s5a :before s5f)
               (s5a :overlap s5b)
               (s5b :overlap s5bz)
               (s5bz :overlap s5jc)
               (s5b :overlap s5lj)
               (s5b :overlap s5sk)
               (s5sk :overlap s5tg)
               (root :contained s5d)
               (s5d :overlap s5a)
               (s6s :overlap s6c)
               (s6s :overlap s6z)
               (s6z :overlap s6x)
               (s6x :overlap s6d)
               (s6c :overlap s6hu)
               (s6c :overlap s6jn)
               (s7s :overlap s7v)
               (s8s :overlap s8h)
               (s9r :overlap s9d)
               (s9r :overlap s9j)
               (s9j :overlap s9b)
               (s10t :overlap s10a)
               (s10t :overlap s10b)
               (root :contained s10y)
               (s10y :overlap s10t)
               (s11i :overlap s11e)
               (s11i :overlap s11q)
               (s11q :overlap s11bd)
               (s11i :overlap s11g)
               (s11g :overlap s11bm)
               (s11bm :overlap s11hu)
               (s12c :overlap s12t)
               (s12t :overlap s12x)
               (s12x :overlap s12j)
               (s12x :overlap s12tg)
               (s12tg :overlap s12gg)
               (root :contained s12d)
               (s12d :overlap s12c)
               (s13t :overlap s13i)
               (s13t :overlap s13j))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :neutral-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-affirmative s1r)
            (author :full-negative s1ss)
            (author :full-affirmative s1g)
            (author :full-affirmative s2r)
            (author :full-affirmative s2e)
            (author :full-negative s2j)
            (author :full-negative s2o)
            (author :full-affirmative s2jh)
            (author :full-affirmative s3a)
            (author :full-affirmative s3al)
            (author :full-affirmative s3b)
            (author :full-affirmative s3h)
            (author :full-affirmative s4t)
            (author :full-affirmative s4al)
            (author :neutral-affirmative s4bl)
            (author :full-negative s4cy)
            (author :full-negative s4lk)
            (author :full-affirmative s5a)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-negative s5bz)
            (author :full-negative s5lj)
            (author :neutral-affirmative s5jc)
            (author :neutral-affirmative s5sk)
            (author :neutral-affirmative s5tg)
            (author :full-affirmative s6s)
            (author :partial-affirmative s6c)
            (author :full-affirmative s6hu)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6z)
            (author :full-affirmative s6x)
            (s6x :unspecified s6d)
            (author :full-affirmative s7s)
            (author :full-affirmative s7v)
            (author :full-affirmative s8s)
            (author :full-affirmative s8h)
            (author :full-negative s9r)
            (s9r :unspecified s9d)
            (author :full-affirmative s9j)
            (s9j :full-affirmative s9b)
            (author :full-affirmative s10t)
            (author :full-negative s10a)
            (author :full-negative s10b)
            (author :full-affirmative s11i)
            (author :full-affirmative s11e)
            (author :full-affirmative s11q)
            (author :full-affirmative s11bd)
            (author :full-negative s11g)
            (author :full-affirmative s11bm)
            (author :full-affirmative s11hu)
            (author :full-affirmative s12c)
            (author :full-affirmative s12t)
            (author :full-affirmative s12x)
            (author :full-affirmative s12j)
            (author :full-affirmative s12tg)
            (author :full-affirmative s12gg)
            (author :full-affirmative s13t)
            (author :full-negative s13i)
            (author :full-affirmative s13j))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s1gd :same-entity s5gd)
            (s5gd :same-entity s6gd)
            (s6gd :same-entity s10gd)
            (s10gd :same-entity s11gd)
            (s1c :same-entity s3pa)
            (s3pa :same-entity s4pa)
            (s1pr :same-entity s3q)
            (s3q :same-entity s4pr)
            (s4pr :same-entity s6sh)
            (s6sh :same-entity s10pr)
            (s10pr :same-entity s11pr)
            (s4g :same-entity s5g)
            (s5g :same-entity s6g)
            (s6g :same-entity s7g)
            (s7g :same-entity s10g)
            (s5w :same-entity s6w)
            (s3ch :same-entity s5o)
            (s5o :same-entity s8ch)
            (s8ch :same-entity s12ch)
            (s12ch :same-entity s13c)
            (s8dc :same-entity s9dc)
            (s1b :same-event s3b)
            (s3b :same-event s4bl)
            (s1j :same-event s2jh))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1o / religious-organization
                    :name (s1on / name :op1 "天主教"))
                :ARG3 教宗))
        :ARG1 (s1g / 祝福-01
            :ARG0 (s1pr / 神父)
            :ARG1 (s1c / 伴侣
                :mod 同性
                :ARG1-of (s1j / 结合-02 :aspect performance))
            :aspect performance)
        :aspect performance)
    :op2 (s1d / 受到-01
        :ARG0 s1c
        :ARG1 (s1k / 考究-00
            :mod 道德
            :aspect performance)
        :polarity -
        :temporal (时 :op1 (s1r / 认为-01
            :ARG0 s1c
            :ARG1 (s1q / 获得-01
                :ARG0 s1c
                :ARG1 (and
                    :op1 (s1en / 恩典
                        :possessor (s1god / person :name (s1gn / name :op1 "上帝")))
                    :op2 (s1ci / 慈爱 :possessor s1god))
                :aspect performance)
            :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2r / 重申-01
    :ARG0 (s2p / individual-person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (and
        :op1 (s2c / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2z / 之间
                    :op1 (and :op1 男 :op2 女))
                :ARG2 (s2m / 婚姻)
                :mod 只
                :aspect state)
            :ARG2 (s2g / 进行-01
                :ARG1 (s2j / 仪式 :mod 祝福)
                :companion (s2k / 结合-00
                    :mod 民事
                    :aspect performance)
                :mod 同时
                :polarity -
                :aspect performance))
        :op2 (s2o / 出现-01
            :ARG1 (and
                :op1 (s2f / 服饰 :mod (s2w / 婚礼))
                :op2 (s2h / 手势 :mod s2w))
            :mod 亦
            :polarity -
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3s / 宣布-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG2 (s3o / religious-organization
                :name (s3on / name :op1 "天主教"))
            :ARG3 教宗))
    :ARG1 (and
        :op1 (s3a / 允许-01
            :ARG1 (s3pr / 神父)
            :ARG2 (s3b / 祝福-01
                :ARG0 s3pr
                :ARG1 (s3c / 伴侣 :mod 同性)
                :mod (s3q / 情况 :quant 某些)
                :aspect performance)
            :aspect state)
        :op2 (s3y / 具有-01
            :ARG0 s3a
            :ARG1 (s3i / 意义
                :mod 重要
                :topic (s3k / 社区
                    :mod 同性恋
                    :part-of (s3m / religious-organization
                        :name (s3mn / name :op1 "罗马" :op2 "天主教会"))))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / 表示-01
    :ARG0 (s4w / country :name (s4wn / name :op1 "梵蒂冈"))
    :ARG1 (and
        :op1 (s4bt / but-91
            :ARG1 (s4a / 允许-01
                :ARG1 (s4pr / 神父)
                :ARG2 (s4b / 祝福-01
                    :ARG0 s4pr
                    :ARG1 (and
                        :op1 (s4c1 / 伴侣 :mod 同性)
                        :op2 (s4c2 / 伴侣 :mod (s4t / 传统 :polarity -)))
                    :aspect performance)
                :mod (s4q / 情况 :quant 某些)
                :aspect state)
            :ARG2 (s4m / 成为-01
                :ARG0 s4b
                :ARG1 (s4y / 一部分
                    :part-of (s4bj / 仪式 :mod 正式 :mod 教堂))
                :polarity -
                :aspect performance))
        :op2 (s4l / 联系-02
            :ARG0 s4pr
            :ARG1 (or
                :op1 (s4jh / 结合-00 :mod 民事 :aspect performance)
                :op2 婚礼)
            :mod 也
            :polarity -
            :aspect performance))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5ro / have-org-role-91 :ARG3 教宗))
        :ARG1 (s5doc / 文件
            :quant 1
            :unit 份
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5v / country :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5date / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5d / 宣布-01
        :ARG0 s5p
        :ARG1 (and
            :op1 (s5chg / 变化 :mod 这)
            :op2 (s5or / or
                :op1 (s5zu / 阻止-01
                    :ARG0 (s5pe / 人们)
                    :ARG1 (s5jc / 接触-00
                        :ARG0 (s5ch / 教会)
                        :ARG1 (s5ren / 人
                            :ARG0-of (s5seek / 寻求-01
                                :ARG1 (s5hp / 帮助-01
                                    :ARG0 (s5god / person :name (s5gn / name :op1 "上帝"))
                                    :ARG1 s5ren
                                    :aspect performance)
                                :manner (s5via / 通过-05
                                    :ARG0 s5ren
                                    :ARG1 (s5bl / 祝福-01
                                        :mod 简单
                                        :aspect performance)
                                    :aspect performance)
                                :mod (s5cir / 情况 :quant 各种)
                                :aspect performance))
                        :aspect performance)
                    :polarity -
                    :aspect performance)
                :op2 (s5x / 禁止-01
                    :ARG0 s5pe
                    :ARG1 s5jc
                    :polarity -
                    :aspect performance)))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6v / country :name (s6vn / name :op1 "梵蒂冈"))
    :ARG1 (s6bt / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6d / thing :mod 这)
            :ARG1 (s6t / 标志
                :topic (and
                    :op1 (s6w / 欢迎-01
                        :ARG0 (s6g / person :name (s6gn / name :op1 "上帝"))
                        :ARG1 (s6ppl / 人 :quant 所有)
                        :aspect performance)
                    :op2 (s6j / 接纳-01
                        :ARG0 (s6tt / person :name (s6tn / name :op1 "天主"))
                        :ARG1 (s6pp2 / 人 :quant 所有)
                        :aspect performance)))
            :aspect performance)
        :ARG2 (s6p / 指出-01
            :ARG0 (s6doc / 文件 :mod 该)
            :ARG1 (s6x / 须-01
                :ARG0 (s6pr / 神父)
                :ARG1 (s6m / 做出-01
                    :ARG0 s6pr
                    :ARG1 (s6dec / 决定)
                    :mod (s6base / 基础 :mod 逐案)
                    :aspect performance)
                :aspect state)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / 表示-01
    :ARG0 (s7g / country :name (s7gn / name :op1 "梵蒂冈"))
    :ARG1 (s7v / 视-02
        :ARG0 s7g
        :ARG1 (s7m / 婚姻)
        :ARG2 (之间 :op1 (and :op1 男 :op2 女))
        :mod 仍然
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8s / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8r1 / have-org-role-91
            :ARG2 (s8o / organization :name (s8on / name :op1 "教义部"))
            :ARG3 部长)
        :ARG1-of (s8r2 / have-org-role-91 :ARG3 总主教))
    :ARG1 (s8h / have-mod-91
        :ARG1 (s8dec / 声明 :mod 新)
        :ARG2 坚定
        :mod 仍然
        :topic (方面 :mod (教义
            :mod 传统
            :topic (s8m / 婚姻)
            :possessor (s8c / 教会)))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9q / 要求-02
    :ARG0 (s9i / implicit-argument)
    :ARG1 (s9r / 人
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9bl / 祝福-01 :aspect performance)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9r
        :ARG1 (and
            :op1 (s9pf / 完美 :mod 道德)
            :op2 (s9an / 分析-01
                :mod 彻底
                :mod 道德
                :aspect performance))
        :temporal (事先)
        :aspect performance)
    :source (s9dec / 声明 :mod 这 :unit 份)
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 表示-01
    :ARG0 (s10v / country :name (s10vn / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10h / have-reason-91
        :ARG1 (s10b / 祝福-01
            :ARG0 (s10p / 神父)
            :ARG1 (s10mar / 婚姻 :mod 同性)
            :polarity -
            :aspect performance)
        :ARG2 (s10g / 祝福-01
            :ARG0 (s10god / person :name (s10gn / name :op1 "上帝"))
            :ARG1 (s10sin / 罪恶)
            :polarity -
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (and
        :op1 (s11i / identity-91
            :ARG1 (s11b / 祝福-01 :aspect performance)
            :ARG2 (s11rt / 仪式
                :mod 礼拜
                :mod (s11or / or
                    :op1 (s11p1 / 祈祷-00 :aspect performance)
                    :op2 (s11p2 / 祈求-00 :aspect performance)))
            :place (s11cath / 天主教堂)
            :aspect state)
        :op2 (s11e / 执行-01
            :ARG0 (s11pr / 神父)
            :ARG1 s11b
            :mod 通常
            :aspect habitual)
        :op3 (s11rq / 请求-01
            :ARG0 s11pr
            :ARG1 (s11g / person :name (s11gn / name :op1 "上帝"))
            :ARG2 (s11t / 表示-01
                :ARG0 s11g
                :ARG1 (s11k / 仁慈)
                :ARG2 (or
                    :op1 (人 :ARG1-of (s11bl / 祝福-01 :aspect performance))
                    :op2 人民)
                :aspect performance)
            :aspect performance))
    :snt2 (s11bt / but-91
        :ARG1 (s11c / 改变-01
            :ARG0 s11cath
            :ARG1 (s11st / 立场
                :mod 基本
                :possessor s11cath)
            :polarity -
            :aspect performance)
        :ARG2 (s11m2 / 表明-01
            :ARG0 s11c
            :ARG1 (s11h / 缓和-01
                :ARG1 (s11st2 / 立场
                    :topic (问题 :mod 这个)
                    :possessor s11cath)
                :mod 一定
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a0 / and
    :op1 (s12x / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 教宗
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12p
        :ARG1 (s12tg / 通过-05
            :ARG0 s12p
            :ARG1 (s12g / 改变-01
                :ARG0 s12p
                :ARG1 (教义 :mod 道德 :quant 某些)
                :aspect performance)
            :purpose (s12a / 吸引-02
                :ARG0 s12p
                :ARG1 (s12grp / 群体 :mod 性 :mod 少数)
                :ARG2 (s12j / 进入-01
                    :ARG0 s12grp
                    :goal (s12c / 教会)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :mod 一直
        :aspect endeavor))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG2 (s13t / 教导-01
        :ARG0 (s13c / 教会)
        :ARG1 (s13l / 同性恋者)
        :ARG2 (s13bt / but-91
            :ARG1 (s13i1 / identity-91
                :ARG1 (s13a / 吸引-01
                    :ARG1 s13l
                    :mod 同性
                    :aspect state)
                :ARG2 罪
                :polarity -
                :aspect state)
            :ARG2 (s13i2 / identity-91
                :ARG1 (s13x / 性行为 :mod 同性)
                :ARG2 罪
                :mod 却
                :aspect state))
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1g)
               (s1b :overlap s1d)
               (s1d :overlap s1r)
               (s1r :overlap s1q)
               (s1b :overlap s1j)
               (s1d :overlap s1k)
               (document-creation-time :before s2r)
               (s2r :overlap s2e)
               (s2r :overlap s2g)
               (s2g :overlap s2k)
               (s2r :overlap s2o)
               (document-creation-time :before s3s)
               (s3s :overlap s3a)
               (s3a :overlap s3b)
               (s3s :overlap s3y)
               (document-creation-time :before s4r)
               (s4r :overlap s4a)
               (s4a :overlap s4b)
               (s4r :overlap s4m)
               (s4r :overlap s4l)
               (s4l :overlap s4jh)
               (document-creation-time :before s5b)
               (s5date :overlap s5b)
               (root :contained s5date)
               (s5b :overlap s5f)
               (s5b :overlap s5d)
               (s5d :overlap s5zu)
               (s5d :overlap s5x)
               (s5zu :overlap s5jc)
               (s5jc :overlap s5seek)
               (s5seek :overlap s5hp)
               (s5seek :overlap s5via)
               (s5via :overlap s5bl)
               (document-creation-time :before s6a)
               (s6a :overlap s6c)
               (s6c :overlap s6w)
               (s6c :overlap s6j)
               (s6a :overlap s6p)
               (s6p :overlap s6x)
               (s6x :overlap s6m)
               (document-creation-time :before s7r)
               (s7r :overlap s7v)
               (document-creation-time :before s8s)
               (s8s :overlap s8h)
               (document-creation-time :before s9q)
               (s9q :overlap s9d)
               (s9q :overlap s9a)
               (s9a :overlap s9bl)
               (s9d :overlap s9an)
               (document-creation-time :before s10r)
               (s10d :overlap s10r)
               (root :contained s10d)
               (s10r :overlap s10b)
               (s10r :overlap s10g)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11b)
               (s11b :overlap s11e)
               (s11b :overlap s11rq)
               (s11rq :overlap s11t)
               (s11t :overlap s11bl)
               (s11i :overlap s11p1)
               (s11i :overlap s11p2)
               (document-creation-time :before s11c)
               (s11c :overlap s11m2)
               (s11m2 :overlap s11h)
               (document-creation-time :before s12x)
               (s12d :overlap s12x)
               (root :contained s12d)
               (s12x :overlap s12t)
               (s12t :overlap s12tg)
               (s12tg :overlap s12g)
               (s12tg :overlap s12a)
               (s12a :overlap s12j)
               (document-creation-time :overlap s13t)
               (s13t :overlap s13i1)
               (s13t :overlap s13i2)
               (s13i1 :overlap s13a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :neutral-affirmative s1g)
            (author :full-affirmative s1j)
            (author :full-negative s1d)
            (s1d :full-affirmative s1k)
            (author :full-affirmative s1r)
            (s1r :full-affirmative s1q)
            (author :full-affirmative s2r)
            (author :neutral-affirmative s2e)
            (author :full-negative s2g)
            (s2g :full-affirmative s2k)
            (author :full-negative s2o)
            (author :full-affirmative s3s)
            (author :full-affirmative s3a)
            (s3a :neutral-affirmative s3b)
            (author :full-affirmative s3y)
            (author :full-affirmative s4r)
            (author :neutral-affirmative s4a)
            (s4a :neutral-affirmative s4b)
            (author :full-negative s4m)
            (author :full-negative s4l)
            (s4l :full-affirmative s4jh)
            (author :full-affirmative s5b)
            (author :full-affirmative s5d)
            (author :full-affirmative s5f)
            (author :full-negative s5zu)
            (author :full-negative s5x)
            (s5zu :full-negative s5jc)
            (author :neutral-affirmative s5seek)
            (s5seek :full-affirmative s5hp)
            (s5seek :full-affirmative s5via)
            (s5via :full-affirmative s5bl)
            (author :full-affirmative s6a)
            (author :partial-affirmative s6c)
            (s6c :full-affirmative s6w)
            (s6c :full-affirmative s6j)
            (author :full-affirmative s6p)
            (author :full-affirmative s6x)
            (s6x :unspecified s6m)
            (author :full-affirmative s7r)
            (s7r :full-affirmative s7v)
            (author :full-affirmative s8s)
            (s8s :full-affirmative s8h)
            (author :full-negative s9q)
            (s9q :partial-affirmative s9d)
            (author :full-affirmative s9a)
            (s9a :full-affirmative s9bl)
            (s9d :full-affirmative s9an)
            (author :full-affirmative s10r)
            (author :full-negative s10b)
            (author :full-negative s10g)
            (author :full-affirmative s11i)
            (s11i :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11rq)
            (s11rq :full-affirmative s11t)
            (s11t :full-affirmative s11bl)
            (s11i :full-affirmative s11p1)
            (s11i :full-affirmative s11p2)
            (author :full-negative s11c)
            (author :full-affirmative s11m2)
            (s11m2 :full-affirmative s11h)
            (author :full-affirmative s12x)
            (author :full-affirmative s12t)
            (s12t :full-affirmative s12tg)
            (s12tg :full-affirmative s12g)
            (s12tg :full-affirmative s12a)
            (s12a :full-affirmative s12j)
            (author :full-affirmative s13t)
            (author :full-negative s13i1)
            (author :full-affirmative s13i2)
            (s13i1 :full-affirmative s13a))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s1pr :same-entity s3pr)
            (s3pr :same-entity s4pr)
            (s4pr :same-entity s6pr)
            (s6pr :same-entity s10p)
            (s10p :same-entity s11pr)
            (s1c :same-entity s3c)
            (s3c :same-entity s4c1)
            (s4w :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7g)
            (s7g :same-entity s10v)
            (s1god :same-entity s5god)
            (s5god :same-entity s6g)
            (s6g :same-entity s10god)
            (s10god :same-entity s11g)
            (s1o :same-entity s3o)
            (s3o :same-entity s5ch)
            (s5ch :same-entity s8c)
            (s8c :same-entity s11cath)
            (s11cath :same-entity s12c)
            (s12c :same-entity s13c)
            (s5doc :same-entity s6doc)
            (s2m :same-entity s7m)
            (s7m :same-entity s8m)
            (s8dec :same-entity s9dec)
            (s10mar :subset-of s2m)
            (s3a :same-event s4a)
            (s1g :same-event s3b)
            (s3b :same-event s4b)
            (s4b :same-event s5bl)
            (s5bl :same-event s9bl)
            (s9bl :same-event s10b)
            (s10b :same-event s11b)))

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
  the gold has, you do not: and; and :op1 批准-01; 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 同性; and :op2 认为-01 ... (15 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 伴侣; 结合-02 :ARG1 伴侣; 结合-02; 结合-02 :aspect performance; 批准-01 :reason 认为-01; 认为-01 :ARG0 implicit-argument; implicit-argument; 受到-01 :ARG0 伴侣; 受到-01 :ARG1 None ... (12 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; 之间 :op1 and; and; and :op1 男; 男; 男 :quant 一; 一 ... (31 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 s2and; s2and; s2and :op1 exist-91; 之间 :op1 None; None; None :op1 男; None :op2 女; None :op1 None; None; None :mod 婚礼; None :op2 手势 ... (13 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 教宗; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 同性; 祝福-01 :condition 情况; 情况; 情况 :mod 某些; 某些; 具有-01 :ARG1 意义; 意义 ... (8 more)
  you have, the gold does not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教"; 宣布-01 :ARG1 None; None; None :op1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01 ... (14 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :ARG1 and; and; and :op1 伴侣; 伴侣; 伴侣 :mod 同性; 同性; and :op2 伴侣; 伴侣 ... (34 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :ARG1 None; None; None :op1 s4x伴侣; s4x伴侣; s4x伴侣 :mod 同性; None :op2 None; None; None :mod None; None ... (31 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and; and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; 教宗; 批准-02 :ARG1 文件; 文件 :unit 份; 份; 文件 :quant 1; 批准-02 :aspect performance; 批准-02 :temporal date-entity; and :op2 宣布-01 ... (48 more)
  you have, the gold does not: s5and; s5and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name :op1 "天主教"; 批准-01 :ARG1 文件; name; 批准-01 :temporal date-entity ... (35 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 标志 :mod and; and; and :op1 欢迎-01; 欢迎-01 :ARG1 人; 人; 人 :quant 所有; 所有; and :op2 接纳-01 ... (10 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG0 thing; thing; thing :mod 这; 标志 :topic None; None; None :op1 欢迎-01; 欢迎-01 :ARG1 None; None; None :quant 所有; None :quant 所有; 欢迎-01 :aspect performance ... (12 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男 ... (10 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 之间 :op1 None; None; None :op1 男; None :op2 女; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; 部长; and :op2 总-主教 ... (28 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; None :ARG1 individual-person; None; None :ARG2 None; None ... (14 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02 :ARG1 人; 人; 接受-01 :ARG0 人; 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and; and :op1 达到-01; 达到-01 :ARG0 人; 达到-01 :ARG1 完美; 完美; 完美 :place 道德 ... (14 more)
  you have, the gold does not: 要求-02 :ARG1 person; person; person :refer-number plural; 接受-01 :ARG0 person; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :ARG0 person; 达到-01 :ARG1 None; None; None :op1 None; None; None :mod 道德 ... (6 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :ARG1 婚姻; 婚姻; 婚姻 :mod 同性; 同性; 祝福-01 :cause 祝福-01; 罪恶; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :ARG1 None; None; None :mod 同性; have-reason-91 :ARG2 祝福-01; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; identity-91 :ARG2 仪式; 仪式; 仪式 :mod 礼拜; 礼拜; 仪式 :mod or; or; or :op1 祈祷 ... (48 more)
  you have, the gold does not: identity-91 :ARG2 None; None; None :mod 礼拜; None :topic None; None; None :op1 祈祷; None :op2 祈求; None :op1 None; None; 祝福-01 :ARG1 None; None :op2 人民; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 表示-01 :ARG2 None ... (24 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 教宗; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性; 性 :mod 少数; 少数; 进入-01 :ARG1 教会; 教会 ... (11 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 进入-01 :ARG1 religious-organization; religious-organization; 吸引-02 :manner 通过-05 ... (12 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG0 教会; 教会; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; 吸引 ... (9 more)
  you have, the gold does not: have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG0 religious-organization; religious-organization; 教导-01 :ARG1 None; None; None :mod 同性恋; 教导-01 :ARG2 identity-91; identity-91 :ARG1 None; None; None :mod 同性; but-91 :ARG2 identity-91; identity-91 :ARG1 None ... (3 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 结合-02(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :before 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-02(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (进行-01(s2) :overlap 结合-02(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (author :full-affirmative 结合-02(s2)); (individual-person(s1) :same-entity individual-person(s2)); (结合-02(s1) :same-event 结合-02(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)) ... (138 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: and; and :op1 批准-01; 批准-01 :ARG0 person; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 同性; and :op2 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 受到-01 ... (14 more)
  you have, the gold does not: s1and; s1and :op1 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 伴侣; 结合-02 :ARG1 伴侣; 结合-02; 结合-02 :aspect performance; s1and :op2 受到-01; 受到-01 :ARG0 伴侣; 受到-01 :ARG1 考究-00 ... (18 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; 之间 :op1 and; and; and :op1 男; 男; 男 :quant 一; 一; and :op2 女; 女 ... (23 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 None; None; None :op1 contrast-91; 之间 :op1 None; exist-91 :mod 只; contrast-91 :ARG2 进行-01; 进行-01 :ARG1 仪式; 进行-01 :companion 结合-00; 结合-00; 结合-00 :mod 民事; 结合-00 :aspect performance ... (10 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 教宗; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 同性; 祝福-01 :condition 情况; 情况 :mod 某些; 某些; 重要; 具有-01 :affectee 社区; 社区 :part 天主教会 ... (4 more)
  you have, the gold does not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教"; 宣布-01 :ARG1 None; None; None :op1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01 ... (10 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :ARG1 and; and; and :op1 伴侣; 同性; and :op2 伴侣; 伴侣 :mod 非; 非; 非 :mod 传统 ... (29 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 None; None; None :op1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :ARG1 None; 祝福-01 :aspect performance; 允许-01 :mod 情况; 情况 :quant 某些; 允许-01 :aspect state; but-91 :ARG2 成为-01; 成为-01 :ARG0 祝福-01 ... (26 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and; and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; have-org-role-91 :ARG1 person; 教宗; 批准-02 :ARG1 文件; 份; 批准-02 :aspect performance; 批准-02 :temporal date-entity; and :op2 宣布-01; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and ... (41 more)
  you have, the gold does not: s5and; s5and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; s5and :op2 宣布-01; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 None ... (32 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 标志 :mod and; and; and :op1 欢迎-01; 欢迎-01 :ARG0 上帝; 上帝; 所有; and :op2 接纳-01; 接纳-01 :ARG0 天主 ... (12 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG0 thing; thing; thing :mod 这; 标志 :topic None; None; None :op1 欢迎-01; 欢迎-01 :ARG0 person; person; person :name name; name; name :op1 "上帝" ... (24 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; and; and :op1 男; 男 ... (10 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 None; None; None :op1 None; None; None :op1 男; None :op2 女; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; 部长; and :op2 总-主教; 总-主教; identity-91 :ARG1 person; identity-91 ... (23 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "教义部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 总主教; 表示-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 声明; have-mod-91 :ARG2 坚定; have-mod-91 :mod 仍然 ... (9 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 道德; 达到-01 :temporal 事先; 事先; and :op2 implicit-predicate; implicit-predicate ... (10 more)
  you have, the gold does not: 要求-02 :ARG0 implicit-argument; implicit-argument; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 None; None; None :op1 完美; 完美 :mod 道德; None :op2 分析-01; 分析-01; 分析-01 :mod 彻底; 分析-01 :mod 道德 ... (6 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 同性; 祝福-01 :cause 祝福-01; 祝福-01 :ARG0 上帝; 上帝; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; have-reason-91 :ARG2 祝福-01; 祝福-01 :ARG0 person; person; person :name name; name; name :op1 "上帝"; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and; and :snt1 and; and; and :op1 identity-91; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 礼拜; 仪式 :mod or; or; or :op1 祈祷 ... (45 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 None; None; None :op1 identity-91; identity-91 :ARG1 祝福-01; 祝福-01 :aspect performance; 仪式 :mod s11orx; s11orx; s11orx :op1 祈祷-00; 祈祷-00; 祈祷-00 :aspect performance; s11orx :op2 祈求-00; 祈求-00; 祈求-00 :aspect performance ... (38 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 教宗; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性; 性 :mod 少数; 少数; 进入-01 :ARG1 教会; 吸引-01 :manner 改变-01 ... (10 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 通过-05; 通过-05; 通过-05 :ARG0 individual-person; 通过-05 :ARG1 改变-01; 改变-01 :ARG0 individual-person; 改变-01 :ARG1 None; None; None :mod 道德; None :quant 某些 ... (11 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; 吸引; 吸引 :mod 同性; 同性; 罪 ... (4 more)
  you have, the gold does not: 教导-01 :ARG1 同性恋者; 同性恋者; 教导-01 :ARG2 but-91; but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 同性恋者; 吸引-01 :mod 同性; 吸引-01 :aspect state; but-91 :ARG2 identity-91; identity-91 :mod 却; 教导-01 :aspect habitual
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-affirmative 获得-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 获得-01(s1)); (批准-01(s1) :overlap 结合-02(s1)); (受到-01(s1) :overlap 考究-00(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-02(s1)); (受到-01(s1) :full-affirmative 考究-00(s1)); (认为-01(s1) :full-affirmative 获得-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (进行-01(s2) :overlap 结合-00(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :neutral-affirmative exist-91(s2)); (author :full-negative 进行-01(s2)); (进行-01(s2) :full-affirmative 结合-00(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author) ... (168 more)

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
