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

- READ FIRST. Most lost points come from graphs the scorer cannot read, not from wrong labels. ONE malformed node makes the WHOLE sentence unreadable, so the sentence scores zero. If you are unsure of a part, leave it out and close the brackets.
  - Your answer starts directly with `# ::snt 1`. Write NO text before it: no "I looked up…", no summary. Write NO line between or after the graphs that is not part of a graph. This means no `Note:`, no `# (note: …)`, no "see revision below" and no review comments. In one run such lines zeroed almost every sentence from sentence 3 on. You cannot revise later, so fix a problem as you write. If you cannot fix it, drop that part.
  - NEVER write `...` anywhere, not even at the end of a node.
  - A concept is ONE token with NO SPACE. This is still the biggest loss. In the latest run, spaces zeroed 8 of 35 sentences: `(毕业 晚会)`, `(缝纫 助手)`, `(封面 杂志)`, `(高级 定制)`, `(时装 系列)`, `(高级 时尚)`. Earlier runs: `(新 时代 电视)`, `(不同 时区)`, `(视讯 委员会 :name …)`.
    - Before you close each node, look at its concept. If it has a space, split it: modifier word → :mod, head word → the concept. Examples: 毕业 晚会 → (晚会 :mod (毕业)); 缝纫 助手 → (助手 :topic (缝纫)); 时装 系列 → (系列 :topic (时装)); 高级 时尚 编辑 → (编辑 :mod (高级) :topic (时尚)).
    - A name is (company :name (name :op1 "新" :op2 "时代" :op3 "电视")).
  - Other malformed nodes seen, each of which zeroed a sentence:
    - a role with `?` (`:location?`);
    - `:polarity- (…)`;
    - `(s31e / time-entity 10:00)`;
    - a number used as a concept;
    - a whole graph on one line;
    - a node with no variable: `(identity-91 :ARG2 …`, `(and :op1 …`.
  - EVERY `(` must be followed by `sNx / concept`.
  - A bare word as a role value is lost. Seen: `:unit 美元`, `:unit 款`, `:unit 辆`, `:mod 有线`, `:quant 十余`. Write `:unit (s5u / 美元)`. Only numbers, `-`, `+` and attribute values may stand without parentheses.
  - Never invent concepts. Seen and wrong: `alliance`, `evening`, `time-entity`, `media`, `actor` (as a named-entity type), `灵感-00`, `名义-00`, `收入-01` for the noun 收入.
    - Named-entity types are used only with `:name`. An unnamed 港口 or 国外 is the Chinese word itself.
  - Write one node per line, indented. Check every `(` and `)` before going on to the next sentence.
- Variables:
  - A variable used in a sentence must be DEFINED in that same sentence. One run used `s31p` inside s32.
  - Every sentence writes its own node for the main entity even when it was just mentioned. The link to earlier mentions goes in :coref.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Annotate EVERY clause of a long sentence.
  - Never write `:modal-strength` inside a graph.
  - Never write English concepts for Chinese words. English is allowed only for abstract concepts and for named-entity types used with `:name`.
- Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:time` outside date-entity, `:cost`, `:scope`, `:domain`, `:destination`, `:only`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:quote-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place, :goal and :possessor. The latest run still wrote `:poss` 6 times.
  - Used in the gold: `:end-state`, `:source`, `:material`, `:era`, `:medium`, `:range`, `:affectee`, `:example`, `:companion`.
  - Never hang coordinated clauses on a verb with extra numbered roles. Put the clauses under `and`.
  - `:quote` never points to its own node or to its own parent. When the content is already :ARG1 of 表示 / 称, write no :quote.
- People:
  - A named person is `individual-person`: (individual-person :name (name :op1 "于海")). A name written as one token with `·` (海蒂·克隆) is one op. Separate tokens (海蒂 · 克隆) are separate ops, with the `·` dropped.
  - 他 / 她 → (individual-person :refer-person 3rd :refer-number singular). Plain 人 / 别人 stay Chinese words.
  - X们 (评审们) → (评审 :refer-number plural).
  - A dropped subject → (sNi / implicit-argument), and put it in the coref chain.
  - Age: 13 岁 的 X → (X :age (temporal-quantity :quant 13 :unit (岁))).
- Positions and memberships:
  - "role of org" → (role :ARG3-of (have-org-role-91 :ARG2 org)). Example: 美丽佳人 杂志 时尚 专栏 总监 → (总监 :mod (专栏 :mod (时尚)) :ARG3-of (have-org-role-91 :ARG2 (magazine :name …))). Example: 全国 政协 委员 → (委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name "全国" "政协"))).
  - Several roles in one org re-use the same have-org-role node.
  - X 是 A ，B ，C → (identity-91 :ARG1 X :ARG2 (and A B C)).
  - An opening apposition string → one identity-91 per appositive, all under `and` together with the later clauses.
  - 任 / 担任 + post → state, except a one-off act in a story (担任 评审 in a season → performance).
  - 1990 年 至 2011 年 7 月 间 → :duration (间 :op1 (date-entity 1990) :op2 (date-entity 2011 7)).
  - 第十一届 → :ord (ordinal-entity :value 11 :unit (届)). 首任 主席 → (主席 :mod (首任)).
  - A season or edition number is :ord, not part of the name: 天桥 骄子 第十一季 → (show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季))).
  - 第 2 次 机会 → (机会 :ord (ordinal-entity :value 2 :unit (次))).
  - 本季 最后 一场 挑战 → (挑战 :ord (ordinal-entity :value 1 :unit (场) :range (本季) :mod (最后))).
- Means, language and medium:
  - 以 X (语言, 讯号, 系统) → :medium X. Only a real tool (技术, 乐器) is :instrument.
  - 凭借 X → :reason (凭借-01 :ARG0 agent :ARG1 X).
  - 以 X 为 灵感 → (为-02 :ARG0 X :ARG1 (灵感) :purpose (the design event)).
  - 以 X 作为 Y (材料), 设计 Z → (作为-01 :ARG1 X :ARG2 (材料 :place (挑战 :mod 本次)) :purpose (设计-01 …)).
  - 以 队制 形式 进行 → (进行-04 :ARG0 挑战 :manner (形式 :mod (队制))).
  - 用作 V → (thing :ARG1-of (用作-01 :ARG2 V)).
  - 运用 X 设计 Y → (运用-01 :ARG1 X :purpose (设计-01 …)).
  - Languages are named entities: (language :name (name :op1 "普通话")). 韩语 节目 → (节目 :medium (language …)).
- Places and names, as the gold writes them:
  - 加东 / 台湾 / 香港 / 中国 大陆 → country-region. 中国 / 美国 → country. 欧洲 → continent. 纽约 / 伦敦 → city. 卑诗省 → (province "卑诗省"). 山东 → province; 日照 → city.
  - 由 美国 首播 → 首播-01 :place (country 美国).
  - Streets → road. Malls and buildings → building. A named 美术馆 → museum.
  - Magazines (美丽佳人) → magazine. Companies (惠普公司, 欧莱雅, 罗德与泰勒, SPiN) → company. Named teams in a contest (梦之队, 保持真我队) → organization. A car model (Lexus GS) → vehicle.
  - Nest places with :part-of or :place: (city 列治文 :part-of (local-region … :part-of (province 卑诗省))).
  - A list after a colon: 欧洲 的 时尚之都 ：伦敦、巴黎… → (时尚之都 :place (continent 欧洲) :ARG1-of (include-91 :ARG2 (and city city …))).
  - Types seen in other golds:
    - 解放军 → armed-organization. 全国 政协 / 人大 常委会 → political-organization. 国务院 → government-organization.
    - X 协会 / 文联 → organization. X 学会 → association. 中央 音乐 学院 → university.
    - X 节 → festival. A named 展演 → show. 国歌法 → law. 解放军报 → newspaper.
    - A named prize → award. CRTC → government-organization.
  - Brackets: newspaper, law, award and show names DROP 《 》 and “ ” and 「 」. An earlier gold kept 《 》 as ops only for TV program titles.
  - An ordinal or place before an organization name is not part of the name.
  - Full name + abbreviation: (org … :ARG1-of (identity-91 :ARG2 (organization "CRTC"))).
- Possession and part-whole:
  - "X 的 Y" → (Y :possessor X).
  - Member of a group and a region inside a place → :part or :part-of. Example: 每队 设计师 → (设计师 :part (每队)). 每位 设计师 → (设计师 :mod (每位)). 梦之队 的 设计师 → (设计师 :part (organization 梦之队)).
  - 1968 年 底 → (底 :part-of (date-entity :year 1968)).
  - 原 属 X 的 Y → (Y :ARG0-of (属-02 :ARG1 X :mod (原))).
- 该台 / 该 X / 本季 / 本次 / 本集:
  - Write (台 :mod 该), (挑战 :mod (本次)), or the token itself (本季, 本集). Never replace it with the name.
  - 本次 挑战 at the start of a sentence → :place (挑战 :mod (本次)) on the main event.
  - 本季 in "本季 有 16 位 设计师 争取 …" → 争取-01 :temporal (本季), with no have-91 or exist-91.
  - 之 / 其 referring to a company → (thing :refer-person 3rd :refer-number singular). 其 before a noun → (noun :mod (其)) or :possessor.
- Join the clauses under one root:
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-condition-91`, `have-reason-91`, `subtract-91`, or a role.
  - When one line holds two sentences (two `。`), write (sNm / and :snt1 … :snt2 …).
  - A sequence of steps → `consecutive`. This includes a career story told in order, and "X ，结果 Y" (Y :mod (结果)). Simultaneous facts → and.
- Clause relations:
  - X ，但 Y → but-91 as ROOT :ARG1 X :ARG2 Y. 虽然 X ，但 Y → but-91.
  - 而 / 则 between parallel statements → and (or contrast-91). 而 / 却 is also kept as :mod (却).
  - 不 是 A ，而是 B → and-but.
  - Cause: 由于 / 因为 / 鉴于 X ，Y → (Y :ARG1-of (have-reason-91 :ARG2 X)) or (have-reason-91 :ARG1 Y :ARG2 X). Also seen: Y :reason X. Drop 的 关系 after 鉴于 X.
  - 两队 人数 不均 → (have-mod-91 :ARG0 (人数 :part (队 :quant 2)) :ARG2 (不均)).
  - 除了 X 外 ，亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - Purpose (以 V / 为 V / 到 P V / 前往 P V) → :purpose V. 前往 X 展示 Y → (前往-01 :ARG1 X :purpose (展示-01 …)).
  - 透过 X ，并 Y → (X :purpose Y). There is no 透过 node.
  - 联同 X → :companion X on the verb, not `and` in the subject: 她 会 联同 总监 担任 评审 → (担任-01 :ARG0 she :companion 总监). 与 X 讨论 → :companion X.
  - 受 X 影响 → (Y :cause (影响-01 :ARG0 X)).
  - 如 / 例如 / A、B、C 等 Y → (Y :example (and …)). 当中 包含 A、B → (Y :ARG0-of (包含-01 :ARG1 (and A B))).
- Background clauses:
  - X 时 → (时 :op1 X). X 后 → :temporal (后 :op1 X). X 期间 → :temporal (期间 :op1 X).
  - 由 X 起 → :range (起 :op1 X).
  - 四个月内 / 两年 内 → :range (内 :op1 (temporal-quantity :quant 4 :unit (月))).
  - 随着 X → (随着 :op1 X). 截至 + date → (至 :op1 date). 面对 X → :condition (面对-01 :ARG1 X).
  - Historical periods → :era.
- Change of state:
  - 转型 / 改组 / 改为 为 X → :end-state X. 从 A → :source A.
- Times and frequency:
  - Clock times: (date-entity :time (sNh / h19m30)).
  - 每晚 7 : 30 → :frequency (rate-entity-91 :ARG2 (date-entity :time …)).
  - 每天 两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)).
  - A duration such as 一天 is a temporal-quantity, never (date-entity :day 1).
  - 不足 一天 → (时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit (天)))).
  - Dates: (date-entity :year 2024 :month 4 :day 1). 2013年 型 → (型 :temporal (date-entity :year 2013)).
  - 当晚 / 当时 / 随后 / 事先 / 早前 / 最后 → :temporal (word).
- Resources and prizes (contest descriptions):
  - X 有 N 美元 的 预算 和 一天 的 时间 完成 作品 → (have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant N :unit (美元)))) :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))) :purpose (完成-01 :ARG0 X :ARG1 (作品))).
  - 淘汰 豁免权 → (权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场))))).
  - 价值 五万美元 的 X → (X :ARG0-of (价值-01 :ARG1 (monetary-quantity …))).
  - 由 X 提供 的 十万美元 创业金 → (创业金 :ARG1-of (提供-01 :ARG0 X) :ARG1-of (identity-91 :ARG2 money)).
  - 获得 … 的 机会 → (机会 :ARG1-of (identity-91 :ARG2 event)).
  - 优缺点 → (and :op1 (优点) :op2 (缺点)).
- Senses seen in the gold (look up EVERY predicate):
  - 须 + verb → (须-01 :ARG0 person :ARG1 event), aspect state. Never 必须-01 for 须. 必须 → 必须-01.
  - 告知: :ARG1 the person told and :ARG2 the content (gold), even though PropBank lists them the other way round. (被) 告知 X 是 Y → (告知-01 :ARG1 person :ARG2 (identity-91 …)).
  - 有关 X 的 Y → (Y :ARG0-of (有关-01 :ARG2 X)). 有别于 → 有别-01 :ARG0 A :ARG1 B.
  - 分为 两队 → 分-01. 穿着 → 穿-01. 回到 → 回到-01 :ARG0 :ARG1 place. 来到 X → :ARG1 X.
  - 专访 → 专访-01 :ARG0 interviewer :ARG1 interviewee. 剩下 的 X → (X :ARG0-of (剩下-01)) or :mod (剩下). 作为 (serve as) → 作为-02.
  - 展示 X 向 Y → 展示-01 :ARG1 X :ARG2 Y. 投选 → 投选-00, with :manner (投票-01). 竞赛 (modifier) → 竞赛-01.
  - 获批 → 批-01. 批予 → (批-01 :ARG1 (予-01 …)). 启播 → (启-01 :ARG1 (播-01)). 售予 → 售-01 :ARG2 buyer.
  - 追溯 至 → 追溯-02. 限于 → 限于-01. 通过 an exam → 通过-03. 通过 a law → 通过-01. 未满 → (满-02 :polarity -).
  - 认为 X 是 Y → 认为-02.
  - Other senses seen: 虚报-01, 脱颖而出-01, 自办-01, 带队-01, 赴-01, 现任-01, 了解-02, 受到-02, 具-01, 让-02, 凭借-01, 告吹-00, 发展-05, 自制-01, 购自-01, 来自-01, 无意-01, 属-02, 设-01 (:ARG3 place), 相同-01, 一样-02, 要求-01/-02 (never -03), 予以-01, 长达-01, 用于-01, 位于-01, 允许-01, 确认-02, 继续-01, 开始-01.
  - -00 in the gold: 接触, 吹奏, 尽显, 理应, 闪烁, 初审, 嬉笑, 打闹, 走散, 掀翻, 走失, 认领, 葬, 奏请, 晋身, 拍摄 (拍摄-00 :ARG2 广告).
  - Never write 是-01, 但-00, 有-01, 有-00, 获-00 or 可-02.
- Tokens:
  - Use the Chinese words exactly as written, one node per token. Never merge two tokens (笔记本 计算机 → (计算机 :mod (笔记本))).
  - Kept whole: 此前, 当时, 今日, 众人, 各地, 工作者, 宣传队, 会上, 国外, 别人, 本季, 本集, 各季, 时尚之都, 生死战, 创业金.
  - Split in the gold: 此后 → (后 :op1 此); 子公司 → (公司 :mod 子); 反恐 → (反-01 :ARG1 恐); 豁免权 → (权 :mod (豁免-01)); 优缺点 → (and 优点 缺点); 试衣 → (试-01 :ARG1 (衣)).
  - Adjectives used as predicates take their own -01 sense (严重-01, 大-01), never have-mod-91.
  - Event nouns used as arguments (地震, 申请, 通知) are plain nouns. Role nouns (记者, 主席, 评审, 顾问) stay plain nouns.
- Definitions and apposition:
  - X 是 / 为 Y → identity-91 :ARG1 X :ARG2 Y (state).
  - 名模 海蒂·克隆 → (individual-person :ARG1-of (identity-91 :ARG2 (名模))). 知名 演员 X → same pattern.
  - 本次 挑战 是 生死战，A 运用 … → (identity-91 :ARG1 挑战 :ARG2 (生死战 :ARG1-of (identity-91 :ARG2 (and A …)))).
  - Kinship → (have-rel-role-92 …).
- Reported speech: the content of 表示 / 称 / 说 is a full event under :ARG1.
- Sources: 据 X → :source X. Never root on it.
- Existence: "Place 有 N 个 Y" → exist-91 :ARG1 place :ARG2 theme, but a time word (本季) with 有 is not a place (see 本季 above). 没有 统一 标准 → exist-91 :polarity -.
- Units and numbers:
  - Classifiers are never dropped, and always as a node: 一个 节目 → :quant 1 :unit (个). 16 位 设计师 → :quant 16 :unit (位). 5款 → :quant 5 :unit (款). 3名 → :quant 3 :unit (名).
  - Vague numbers are word nodes (所有, 一些, 十余 → :quant (sNx / word)). 约 100 → (约 :op1 100).
  - Money: (monetary-quantity :quant 100000 :unit (美元)). 五万美元 → 50000.
- Modal words:
  - 可 / 能 / 能够 / 可以 + verb → no node; put (author :neutral-affirmative e) on the event.
  - 会 (future or schedule) → no node.
  - 须 → a 须-01 node. Write (author :full-affirmative 须-node) and (须-node :unspecified e) for each event under it.
  - 不 / 未 / 没有 → :polarity - on the event.
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 都, 均, 已, 仍, 曾, 一直, 并, 同样, 却, 不仅, 分别, 更, 险, 只有, 主要, 原, 其中, 才, 先后.
  - :manner: 亲自, 一同, 纷纷, 陆续, 轮流, 逐渐, 顺利.
  - :temporal: 目前, 同时, 后来, 当时, 随后, 不久, 事先, 早前, 最后.
  - 很 / 非常 / 太 → `:degree intensifier`.
- 有: possession → have-91. "Place 有 N 个 Y" → exist-91. "Some X" with 有 → no node.
- Aspect:
  - Regular broadcasting and serving in a post → habitual or state.
  - Single events, including each task, design, win or prize in a contest description, even under 须 or 会 → performance. 获得 → performance.
  - Ongoing activities → activity. 计划 → endeavor. process only for a nested purpose (用作 宣传, 淘汰 under 豁免).
  - Always state: identity-91, have-91, exist-91, include-91, have-reason-91, role rolesets, 须-01, adjectives, 包含, 价值, 认为, 位于, 属, 知名.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for EVERY event node, including identity-91, have-91 and events nested under 后 or :purpose. Write each one once. Use (author :full-negative e) for :polarity -. e must be a defined event variable.
- Temporal triples:
  - A recap of a past season, show or story → (document-creation-time :before main event) for each sentence, even when the sentence uses 会 / 须. Ongoing current facts → :overlap.
  - With a date → (date-entity :overlap event).
  - Inside a sentence, link each sub-event to the main event of that sentence (:overlap, :before or :after).
  - NEVER chain events across sentences (s7 :before s8 :before s9 …). The latest run did it again. Every sentence's main event attaches to document-creation-time or its own date-entity.
- Coreference:
  - Short news stories: sparse.
  - A document about one organization, person or show: link EVERY mention of the main entity, each to the previous mention. For a show season: show (s1) → 本季 in each later sentence. Also link repeated groups (the designers, 每队 设计师, 评审们), places (纽约), companies, magazines and teams, each to its previous mention.
  - Both ends must be defined variables of entity or event nodes, never name nodes.

The practice material is given to you in 11 parts; this is part 8. The current notes already hold what you wrote from the earlier parts.

## Practice document 15 (zh-t0001)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。
2	该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。
3	该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。
4	目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。
5	由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。
6	《 世界 新闻 周报 》 创刊 于 1979 年 。
7	创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 印刷机 ， 于是 创立 了 黑白 版面 的 《 世界 新闻 周报 》 ， 容纳 那些 不 符合 《 国家 询问 报 》 标准 的 文章 。
8	黑白 印刷 也 成 了 该刊 的 特色 。
9	在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。
10	不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。
11	2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。
12	虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大部分 的 报导 都 以 博君一笑 为 目的 。
13	他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复 出现 的 虚拟 人物 如 蝙蝠 男孩 、 外星人 P ' Lod 等 。
14	其中 最大宗 可 算是 外星人 地球 活动 。
15	美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。
16	2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 年 也 靠 外星人 背书 当选 。
17	不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。
18	如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。
19	为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。
20	该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。
21	某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。
22	在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽略 」 的 怪异 「 新闻 事件 」 。
23	据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。
24	不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 新闻 常见 用语 。
25	该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 另一半 纯粹 把 这些 新闻 当 笑话 看 的 读者 。
26	一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把 侏儒 看成 了 鸡 」 ， 虽然 完全 是 虚构 的 ， 可是 必须 写成 似乎 有 那么回事 。
27	在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。
28	不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。
29	由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 ， 特别 是 关于 外星人 飞碟 的 假 报导 。
30	其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。
31	该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。
32	此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 之一 。
33	该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。
34	《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。
35	据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 的 兴趣 ， 已故 教宗 若望 · 保禄 二世 还 曾 请求 看 照片 。
36	《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 时 ， 竟 意外 地 看到 有 4 架 「 二战 」 时期 失踪 的 美国 轰炸机 在 火星 空域 编队 飞行 。
37	《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。
38	该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。
39	该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。
40	《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ， 龇牙裂嘴 的 表情 更 吓坏 许多 人 ， 虽然 NASA 坚称 一切 纯属 巧合 ， 但 许多 专家 和 独立 观测员 一致 认为 ， 这是 世界 末日 即将 来临 的 强大 预兆 ！
41	尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的 宗教 人物 。
42	《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术 现代人 还 达 不到 ， 只有 外星人 可以 制造 出来 。 于是 引起 轩然大波 。
43	俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结果 竟 在 拿破仑 头骨 中 发现 了 一枚 无法 解释 的 神秘 芯片 。
44	《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 ， 停放 着 一架 美国 二战 时期 的 重型 轰炸机 。
45	这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。
46	据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 。
47	然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。
48	环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 的 犹太人 派发 签证 ， 因而 遭到 犹太人 的 诅咒 。
49	《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 ， 专门 在 夜总会 和 酒吧 勾引 美国 大兵 ， 以 传播 世纪 绝症 给 他们 ， 以 削弱 美军 战力 。
50	《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 ， 许多 网络 媒体 也 跟进 报导 。
51	新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 进入 白宫 引诱 布什总统 ， 而 幕后 的 操作者 可能 是 美国 民主党 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91 :aspect state
        :ARG1 (s1p / newspaper
            :name (s1n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
            :ARG1-of (s1st / 停止-01 :aspect performance
                :ARG1 (s1fa / 发行-01 :aspect habitual :ARG1 s1p)))
        :ARG2 (s1x / 小报 :place (s1c / country :name (s1cn / name :op1 "美国")) :mod (s1m / 超市)))
    :op2 (s1w / 闻名-01 :aspect state
        :ARG0 s1p
        :reason (s1r / 报导-01 :aspect habitual :ARG0 s1p
            :ARG1 (s1o / and
                :op1 (s1q1 / 奇闻 )
                :op2 (s1q2 / 轶事)
                :op3 (s1q3 / 传奇 :mod (s1q4 / 都会))
                :op4 (s1q5 / 新闻 :mod (s1q6 / 恶搞))))))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / 综合-01 :aspect performance
        :ARG0 (s2b / newspaper :mod (s2g / 该))
        :ARG1 (s2n / and
            :op1 (s2x / 新闻 :mod (s2q / 奇怪) :quant (s2q2 / 各式各样))
            :op2 (s2y / 专栏)))
    :op2 (s2v / 查证-01 :aspect performance :polarity -
        :ARG1 (s2k / 内容 :quant (s2m / 许多) :mod (s2z / 其中) :mod (s2d / 都))
        :mod (s2pr / 程序 :mod (s2nw / 新闻 :mod (s2yb / 一般)))))

# ::snt 3
# sentence level graph:
(s3h / 拥有-01 :aspect performance
    :ARG0 (s3b / newspaper :mod (s3g / 该))
    :ARG1 (s3p / 节目 :quant 1 :unit (s3u / 个) :mod (s3t / 电视)
        :ARG1-of (s3bl / belong-91 :ARG2 s3b))
    :mod (s3c / 曾经)
    :duration (s3d / 短暂))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4s / 停刊-01 :aspect performance
        :ARG0 (s4z / 纸本 :possessor (s4p / newspaper
            :name (s4n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s4m / 目前)
        :mod (s4y / 已经))
    :ARG2 (s4c / 继续-01 :aspect performance
        :mod (s4r / 仍)
        :ARG1 (s4f / 发行-01 :aspect habitual
            :ARG1 (s4w / 网络版))))

# ::snt 5
# sentence level graph:
(s5c / 称为-01 :aspect performance
    :ARG1 (s5w / newspaper :mod (s5g / 该))
    :ARG2 (s5n / newspaper
        :place (s5pl / country :name (s5pn / name :op1 "美国"))
        :ARG1-of (s5dg / have-degree-91
            :ARG2 (s5f / 富-01 :ARG1 (s5ch / 创意))
            :ARG3 (s5z / 最)))
    :reason (s5ct / 内容 :possessor s5w :mod (s5hd / 荒诞不经)))

# ::snt 6
# sentence level graph:
(s6c / 创刊-01 :aspect performance
    :ARG0 (s6p / newspaper
        :name (s6n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6d / date-entity :year 1979))

# ::snt 7
# sentence level graph:
(s7h / have-reason-91 :aspect state
    :ARG1 (s7c / 创立-01 :aspect performance
        :ARG0 (s7p / 人 :ARG0-of (s7pb / 创始-00))
        :ARG1 (s7w / newspaper
            :name (s7wn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
            :mod (s7bw / 版面 :mod (s7bk / 黑白)))
        :purpose (s7nr / 容纳-01 :aspect process
            :ARG0 s7w
            :ARG1 (s7a / 文章 :mod (s7t / 那些)
                :ARG0-of (s7n / 符合-01 :polarity -
                    :ARG1 (s7std / 标准 :possessor (s7k / newspaper
                        :name (s7kn / name :op1 "《" :op2 "国家" :op3 "询问" :op4 "报" :op5 "》")))))))
    :ARG2 (s7x / 改为-01 :aspect performance
        :ARG1 (s7b / 版面 :possessor s7k :mod (s7bl / 黑白))
        :ARG2 (s7cv / 版面 :possessor s7k :mod (s7cl / 彩色)))
    :purpose (s7r / 运用-01 :aspect process
        :ARG0 s7p
        :ARG1 (s7j / 印刷机 :mod (s7jb / 黑白))
        :mod (s7fc / 充分)))

# ::snt 8
# sentence level graph:
(s8i / identity-91 :aspect state
    :ARG1 (s8p / 印刷-01 :aspect performance :mod (s8bw / 黑白) :mod (s8al / 也))
    :ARG2 (s8t / 特色 :possessor (s8k / newspaper :mod (s8g / 该))))

# ::snt 9
# sentence level graph:
(s9a / 达到-01 :aspect performance
    :ARG0 (s9l / 量 :quant-of (s9f / 发行-01 :aspect habitual
        :ARG1 (s9p / newspaper
            :name (s9n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))))
    :ARG1 (s9q / numerical-quantity :quant 1200000 :unit (s9u / 份))
    :temporal (s9d / date-entity :era 1980))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10c / 跌至-00 :aspect performance
        :ARG1 (s10l / 量 :quant-of (s10f / 发行-01 :aspect habitual
            :ARG1 (s10p / newspaper :mod (s10g / 该))))
        :ARG2 (s10q / numerical-quantity :quant 83000 :unit (s10u / 份))
        :temporal (s10d / date-entity :year 2007)
        :mod (s10y / 已经)))

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11s / 停止-01 :aspect performance
        :ARG0 (s11c / company :mod (s11m / 母公司)
            :name (s11cn / name :op1 "美国" :op2 "媒体" :op3 "公司"))
        :ARG1 (s11f / 发行-01 :aspect habitual
            :ARG1 (s11p / newspaper
                :name (s11pn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s11d / date-entity :year 2007 :month 7))
    :ARG2 (s11g / 继续-01 :aspect performance
        :mod (s11r / 仍)
        :ARG1 (s11sh / 生存-01 :aspect performance
            :ARG0 (s11w / 网络版 :possessor s11p))))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12e / 报导-01 :aspect habitual
        :ARG0 s12p
        :quant (s12f / 大部分)
        :purpose (s12g / 博君一笑-00 :aspect process))
    :ARG2 (s12y / 宣称-01 :aspect performance
        :ARG0 s12p
        :ARG1 (s12h / have-mod-91 :aspect state
            :ARG1 (s12r / 报导-01 :aspect habitual :ARG0 s12p)
            :ARG2 (s12z / 真实)))
    :topic (s12t / 标语 :possessor s12p))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / 有-07 :aspect state
        :ARG0 (s13tp / 题材 :ARG1-of (s13r / 报导-01 :aspect habitual
            :ARG0 (s13p / person :refer-person 3rd :refer-number plural)
            :frequency (s13f / 经常)))
        :ARG1 (and
            :op1 (s13e1 / 外星人)
            :op2 (s13e2 / 航天员 :mod (s13e3 / 古代))
            :op3 (s13e4 / 旅行 :mod (s13e5 / 时间))
            :op4 (s13e6 / 大脚)
            :op5 (s13e7 / 欧帕兹)))
    :op2 (s13c / 创造-01 :aspect performance
        :ARG0 s13p
        :mod (s13ds / 甚至)
        :ARG1 (s13v / 人物 :quant (s13q / 一些) :mod (s13vr / 虚拟)
            :ARG1-of (s13cc / 出现-01 :aspect habitual
                :place (s13nw / 新闻 :possessor s13p)
                :mod (s13cf / 重复))
            :example (and
                :op1 (s13b / individual-person :name (s13bn / name :op1 "蝙蝠" :op2 "男孩"))
                :op2 (s13al / individual-person :mod (s13al2 / 外星人)
                    :name (s13aln / name :op1 "P" :op2 "'" :op3 "Lod"))))))

# ::snt 14
# sentence level graph:
(s14k / 可-02 :aspect state
    :ARG1 (s14i / identity-91 :aspect state
        :ARG1 (s14y / 宗 :ARG1-of (have-degree-91 :ARG2 (s14bg / 大) :ARG3 (s14zz / 最)) :mod (s14f / 其中))
        :ARG2 (s14a / 活动 :ARG0 (s14e / 外星人) :place (s14pl / planet :name (s14pn / name :op1 "地球")))))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15z / 指-02 :aspect performance
        :ARG1 (s15h1 / 有-03 :aspect state
            :ARG0 (s15h / person
                :refer-person 3rd
                :refer-number singular
                :ARG1-of (have-org-role-92 :ARG2 (s15c / country :name (s15cn / name :op1 "美国"))
                    :ARG3 (s15r1 / 第一夫人 :mod (s15q / 前)))
                :name (s15hn / name :op1 "希拉里" :op2 "·" :op3 "克林顿"))
            :ARG1 (s15r / 关系 :mod (s15am / 暧昧)
                :companion (s15p / individual-person
                    :mod (s15ea / 外星人)
                    :name (s15pn / name :op1 "P" :op2 "'" :op3 "Lod")))))
    :op2 (s15l / 领养-01 :aspect performance
        :ARG0 s15h
        :ARG1 (s15bb / 宝宝 :mod (s15ea2 / 外星))
        :temporal (s15lh / 后来)
        :mod (s15hu / 还)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16r / 报导-01 :aspect performance
        :ARG0 (s16p / newspaper :mod (s16g / 该))
        :temporal (s16e / 大选 :mod (s16t / 总统) :temporal (s16dt / date-entity :year 2000))
        :ARG1 (s16s / 支持-01 :aspect state
            :ARG0 (s16ea / 外星人)
            :ARG1 (s16b / person :name (s16bn / name :op1 "布什"))))
    :op2 (s16n / 注销-01 :aspect performance
        :ARG0 s16p
        :ARG1 (s16zp / 照片 :mod (s16hz / 合成) :topic (s16sw / 握手 :possessor (s16sh / 双方))))
    :op3 (s16x / 指-02 :aspect performance
        :ARG0 s16p
        :mod (s16ds / 甚至)
        :ARG1 (s16ck / 当选-01 :aspect performance
            :ARG0 (s16kl / person :name (s16kln / name :op1 "柯林顿"))
            :temporal (s16yr / date-entity :year 1992)
            :mod (s16ye / 也)
            :instrument (s16bt / 背书-01 :aspect performance :ARG0 (s16ea2 / 外星人)))))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / 有-06 :aspect state
        :ARG0 (s17e / 编辑 :possessor (s17p / newspaper) :mod (s17ya / 也))
        :ARG1 (s17n / 能力 :purpose (s17d / 点出-00 :aspect performance
            :ARG0 s17e
            :ARG1 (and
                :op1 (s17q / 荒谬 :possessor (s17r / 新闻 :mod (s17t / 真实)))
                :op2 (s17j / 可笑))
            :place (s17bt / 标题))))
    :ARG2 (s17o / 荒唐-01 :aspect state
        :ARG0 (s17c / 内容 :possessor s17p :mod (s17cz / 周报))))

# ::snt 18
# sentence level graph:
(s18a / 刊登-01 :aspect performance
    :ARG0 (s18p / newspaper)
    :ARG1 (s18l / 位置 :mod (s18sx / 显著))
    :ARG2 (s18r / 复制-01 :aspect performance
        :ARG0 (s18su / 苏联 :place (s18sc / country :name (s18sn / name :op1 "苏联")))
        :ARG1 (s18h / person :name (s18hn / name :op1 "希特勒") :quant 10000 :unit (s18g / 个)))
    :temporal (s18t / 争论-01 :aspect activity
        :ARG0 (s18w / 全世界)
        :ARG1 (s18q / 问题 :mod (s18dl / 道德) :topic (s18cl / 复制人))))

# ::snt 19
# sentence level graph:
(s19a / 报导-01 :aspect performance
    :ARG0 (s19t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s19b / 买通-01 :aspect performance
        :ARG0 (s19us / country :name (s19usn / name :op1 "美国"))
        :ARG1 (s19ea / 外星人)
        :purpose (s19zj / 追杀-01 :aspect performance
            :ARG0 s19ea
            :ARG1 (s19bl / person :name (s19bln / name :op1 "宾拉登"))))
    :purpose (s19ct / 讽刺-01 :aspect performance
        :ARG0 s19t
        :ARG1 (s19pl / 政策 :possessor s19us :mod (s19wj / 外交)))
    :mod (s19al / 也))

# ::snt 20
# sentence level graph:
(s20a / 贴到-01 :aspect performance
    :ARG0 (s20g / 者 :ARG0-of (s20h / 好事-00))
    :ARG1 (s20w / 墙上 :possessor (s20j / 记者团 :mod (s20sn / 参议院 :place (s20cn / country :name (s20cnn / name :op1 "美国")))))
    :ARG2 (s20n / 新闻 :possessor (s20k / newspaper)
        :topic (s20i / identity-91 :aspect state
            :ARG1 (s20pp / 参议员 :quant 12 :place (s20c / country :name (s20cc / name :op1 "美国")))
            :ARG2 (s20ff / 外星人)))
    :mod (s20ds / 甚至))

# ::snt 21
# sentence level graph:
(s21a / 批评-01 :aspect performance
    :ARG0 (s21j / 记者 :quant (s21q / 某些))
    :ARG1 (s21b / 少算-00 :aspect performance
        :ARG0 (s21n / 新闻 :mod (s21g / 该))
        :mod (s21l / 至少)
        :ARG1 (s21w / 外星人 :quant (or :op1 3 :op2 4) :place (s21p / 参议院))))

# ::snt 22
# sentence level graph:
(s22a / 坚持-01 :aspect performance
    :ARG0 (s22p / newspaper :name (s22n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s22b / 报导-01 :aspect habitual
        :ARG0 s22p
        :mod (s22zh / 这些)
        :ARG1 (s22ev / 事件 :mod (s22ng / 怪异) :mod (s22nw / 新闻)
            :ARG1-of (s22ig / 忽略-01 :aspect state
                :ARG0 (s22m / 媒体 :mod (s22zl / 主流))))
        :ARG2 (s22cz / 为 :op1 s22m))
    :temporal (s22t / 转向-01 :aspect performance
        :ARG0 (s22ot / 小报 :mod (s22ba / 八卦) :mod (s22qt / 其他))
        :manner (s22fg / 纷纷)
        :ARG2 (s22rp / 报导-01 :aspect habitual
            :ARG1 (s22ms / and
                :op1 (s22mi / 隐私 :possessor (s22rn / person :mod (s22ms2 / 名人)))
                :op2 (s22bb / 八卦))))
    :mod (s22zz / 仍)
    :mod (s22o / 只有))

# ::snt 23
# sentence level graph:
(s23a / 言-02 :aspect performance
    :ARG0 (s23m / person :name (s23mn / name :op1 "马克" :op2 "·" :op3 "米勒"))
    :ARG1 (s23b / 虚构-01 :aspect state
        :ARG1 (s23n / 新闻 :quant (s23q / 数 :op1 100) :possessor (s23k / newspaper) :quant (s23pc / percentage-entity :value 100))))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / but-91
        :ARG1 (s24c / 遵循-01 :aspect state
            :ARG0 (s24n / 新闻 :mod (s24nc / 内容) :possessor (s24wz / newspaper))
            :ARG1 (s24f / 格式 :mod (s24nr / 新闻 :mod (s24bd / 报导)))
            :mod (s24rr / 仍然) :mod (s24yw / 严格))
        :ARG2 (s24h / have-mod-91 :aspect state
            :ARG1 (s24hn / 内容)
            :ARG2 (s24hd / 荒诞不经)))
    :op2 (s24y / 有-07 :aspect state
        :ARG0 (s24nn / 格式)
        :ARG1 (and
            :op1 (s24d / 日期 :mod (s24bd2 / 报导))
            :op2 (s24sx / 来源 :mod (s24nx / 新闻))
            :op3 (s24sy / 说法 :mod (s24ex / 专家))
            :op4 (s24yy / 用语 :mod (s24nz / 新闻) :mod (s24cc / 常见)))))

# ::snt 25
# sentence level graph:
(s25a / have-reason-91 :aspect state
    :ARG1 (s25b / 告诉-01 :aspect performance
        :ARG0 (s25e / 编辑 :possessor (s25np / newspaper))
        :ARG2 (s25m / person :name (s25mn / name :op1 "米勒"))
        :ARG1 (s25k / 必须-01 :aspect state
            :ARG1 (s25v / 看-05 :aspect state
                :ARG1 (s25w / 新闻 :possessor (s25wr / person :refer-person 3rd :refer-number singular))
                :ARG2 (s25yr / 有-04 :aspect state :ARG1 (s25tt / thing :refer-number singular :mod (s25zh / 这么)))))))
    :ARG2 (s25ms / 必须-01 :aspect state
        :ARG1 (s25mt / 满足-01 :aspect performance
            :ARG0 (s25tp / person :refer-person 3rd :refer-number plural :mod (s25tm / 同时))
            :ARG2 (and
                :op1 (s25r1 / 读者 :mod (s25rr1 / 认真) :quant (s25q1 / 一半))
                :op2 (s25r2 / 读者 :mod (s25ct / 纯粹) :quant (s25q2 / 另一半))))))

# ::snt 26
# sentence level graph:
(s26a / 回忆-01 :aspect performance
    :ARG0 (s26e / 编辑 :quant (s26q / 一位))
    :temporal (s26t / 受访-01 :aspect performance :ARG0 s26e)
    :ARG1 (s26w / 写-01 :aspect performance
        :ARG0 s26p
        :ARG1 (s26n / 新闻 :quant 1 :unit (s26u / 个) :quote s26a)
        :mod (s26ep / 曾)
        :ARG1-of (s26p2 / person :refer-person 3rd :refer-number singular))
    :mod (s26sn / 虽然))
# (Note: the detailed content of the quoted news and the concessive clause are left as summarised structure above.)

# ::snt 27
# sentence level graph:
(s27a / 怀疑-01 :aspect state :polarity -
    :ARG0 (s27n / newspaper :name (s27nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s27r / 真实性 :possessor (s27b / 报导-01 :aspect habitual :ARG0 s27n))
    :manner (s27p / 公开)
    :temporal (s27d / 以前 :op1 (s27y / date-entity :year 2004)))

# ::snt 28
# sentence level graph:
(s28a / but-91
    :ARG1 (s28b / 开始-01 :aspect performance
        :ARG1 (s28c / 加注-00 :aspect performance
            :ARG0 (s28k / newspaper :mod (s28g / 该))
            :ARG1 (s28w / 警语)
            :temporal (s28y / date-entity :year 2004))))
    # (see detailed purpose clause below)
(s28p / 抛开-01 :aspect process :mode imperative
    :ARG0 (s28r / person :refer-person 3rd :refer-number plural :ARG1-of (s28rd / 读者))
    :ARG1 (s28bt / 不信任 :possessor s28r)
    :temporal (s28tp / 暂时)
    :purpose (s28en / 娱乐-01 :aspect process))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 导致-01 :aspect performance
        :ARG0 (s29r / 看-05 :aspect state
            :ARG1 (s29n / 有-04 :aspect state :ARG1 (s29tt / thing :mod (s29zj / 这么))))
        :ARG1 (s29yy / 引用-01 :aspect performance
            :ARG0 (s29mm / 媒体 :mod (s29zh / 中文) :mod (s29bm / 不明就里))
            :ARG1 (s29bd / 报导-01 :aspect performance :ARG0 s29mm)
            :frequency (s29yz / 有时)))
    :op2 (s29ch / 成为-01 :aspect performance
        :ARG1 (s29ry / 谣言 :mod (s29wn / 网络)))
    :op3 (s29ss / 特别 :mod (s29gs / 关于))
    :ARG1-of (s29nz / 假-00 ))

# ::snt 30
# sentence level graph:
(s30i / identity-91 :aspect state
    :ARG1 (s30n / 新闻 :ARG1-of (have-degree-91 :ARG2 (s30m / 著名) :ARG3 (s30x / 最)) :mod (s30f / 其中))
    :ARG2 (s30mm / 怀孕-01 :aspect performance :ARG0 (s30ma / 木乃伊)))

# ::snt 31
# sentence level graph:
(s31b / 表示-01 :aspect performance
    :ARG0 (s31n / 新闻 :mod (s31g / 该))
    :ARG1 (s31r / 响应-01 :aspect performance
        :ARG0 (s31mm / 木乃伊 :ARG1-of (出土-00 :aspect performance))
        :ARG1 (s31hh / 呼唤 :possessor (s31zc / 爱))
        :quote s31b
        :mod (s31ch / 甚至)
        :ARG2 (s31cc / 怀孕-01 :aspect performance :ARG0 s31mm :ARG1 (s31hh2 / 孩子 :possessor (s31sr / person :mod (s31kk / 看守人))) :quote s31b))))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 历经-00 :aspect performance
        :ARG0 (s32n / 新闻 :mod (s32g / 此))
        :ARG1 (s32rp / 报导-01 :aspect performance
            :ARG0 (s32wy / newspaper :name (s32wn / name :op1 "《" :op2 "文汇报" :op3 "》"))))
    :op2 (s32l / 流传-01 :aspect performance
        :ARG1 (s32ng / 新闻 :mod (s32g2 / 此))
        :degree (s32dg / intensifier)
        :mod (s32gc / 甚广))
    :op3 (s32p / 评为-00 :aspect performance
        :ARG1 (s32n2 / 新闻 :mod (s32g3 / 此))
        :ARG2 (s32hh / 新闻 :mod (s32yr / 假) :quant (s32gg / 十大) :temporal (s32yy / date-entity :year 2002))))

# ::snt 33
# sentence level graph:
(s33a / 引用-01 :aspect performance
    :ARG0 (s33b / company :name (s33bn / name :op1 "凤凰网"))
    :ARG1 (s33n / 新闻 :mod (s33g / 该))
    :temporal (s33d / 直到 :op1 (s33y / date-entity :year 2012))
    :mod (s33r / 仍))

# ::snt 34
# sentence level graph:
(s34a / 引用-01 :aspect performance
    :ARG0 (s34n / newspaper
        :name (s34nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s34b / 拍到-01 :aspect performance
        :ARG0 (s34g / government-organization :name (s34gn / name :op1 "NASA"))
        :ARG1 (s34p / 照片 :topic (s34tg / 天国 :mod (s34ys / 宇宙)))
        :temporal (s34y / date-entity :year 1993)
        :mod (s34z / 早)))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91 :aspect state
        :ARG1 (s35ph / 照 :mod (s35ct / 城市 :mod (s35tg / 天国)))
        :ARG2 (s35sh / 摄得-00 :aspect performance
            :ARG0 (s35ng / government-organization :name (s35nn / name :op1 "NASA"))
            :instrument (s35hb / 望远镜 :mod (s35hs / 哈伯))
            :temporal (s35f / 前 :op1 (s35tq / temporal-quantity :quant 16 :unit (s35u / 年)))))
    :op2 (s35y / 引起-01 :aspect performance
        :ARG0 s35sh
        :ARG1 (s35in / 兴趣 :possessor (s35lk / person :name (s35lkn / name :op1 "柯林顿")))
        :mod (s35bd / 不但))
    :op3 (s35z / 请求-01 :aspect performance
        :ARG0 (s35jw / person :name (s35jwn / name :op1 "若望" :op2 "·" :op3 "保禄" :op4 "二世"))
        :ARG2 (s35kn / 看-01 :aspect performance :ARG1 s35ph)
        :mod (s35hu / 还) :mod (s35zc / 曾)))

# ::snt 36
# sentence level graph:
(s36a / 引用-01 :aspect performance
    :ARG0 (s36n / newspaper :name (s36nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s36b / 声称-01 :aspect performance
        :ARG0 (s36p / person :name (s36pn / name :op1 "克芬德" :op2 "·" :op3 "路丁"))
        :ARG1 (s36c / 看到-01 :aspect performance
            :ARG0 s36p
            :ARG1 (s36f / 轰炸机 :quant 4 :unit (s36u / 架) :mod (s36w / 美国) :mod (s36wr / 失踪))
            :location (s36m / 火星)
            :temporal (s36t / 观察-01 :aspect performance :ARG0 s36p :ARG1 (s36h / 火星)))
        :ARG2 (s36h2 / 编队-00 :aspect performance :ARG0 s36f :location (s36air / 火星 空域)))
    :temporal (s36y / date-entity :year 1995)
    :mod (s36z / 竟))

# ::snt 37
# sentence level graph:
(s37a / 引用-01 :aspect performance
    :ARG0 (s37n / newspaper :name (s37nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s37b / 刊载-01 :aspect performance
        :ARG0 s37n
        :ARG1 (s37p / 照片 :quant 1 :unit (s37u / 张) :place (s37bg / 巴格达 :mod (s37sh / 上空)))
        :manner (s37dz / 大篇幅)
        :ARG2 (s37y / 照片 :ARG1-of (s37ks / 酷似-00 :aspect state)
            :ARG2 (s37f / 脸庞 :possessor (s37sd / 撒旦魔 :mod (s37ss / 狰狞))))))

# ::snt 38
# sentence level graph:
(s38a / identity-91 :aspect state
    :ARG1 (s38t / 文 :mod (s38da / 大 :mod (s38bt / 标题) :possessor (s38w / 该文)))
    :ARG2 (s38c / 出现-01 :aspect performance
        :ARG1 (s38f / 脸庞 :topic (s38sd / 撒旦魔))
        :place (s38ir / 伊拉克)))

# ::snt 39
# sentence level graph:
(s39a / 刊登-01 :aspect performance
    :ARG0 (s39n / newspaper :mod (s39g / 该文))
    :ARG1 (s39r / 照片 :possessor (s39p / person :name (s39pn / name :op1 "萨达姆"))
        :ARG1-of (s39ct / 前-00))
    :mod (s39z / 特意)
    :mod (s39b / 同时)
    :location (s39rg / 右下角))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 引用-01 :aspect performance
        :ARG0 (s40n / newspaper :name (s40nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (s40c / 拍到-01 :aspect performance
            :ARG0 (s40g / government-organization :name (s40gn / name :op1 "NASA"))
            :ARG1 (s40p / 云图 :quant 1 :unit (s40u / 张) :mod (s40w / 卫星) :mod (s40e / 地球))
            :ARG2 (s40f / 脸孔 :mod (s40sa / 撒旦) :ARG1-of (s40ev / 惊现-01 :aspect performance :ARG1 s40p))))
    :op2 (s40d / 坚称-01 :aspect performance
        :ARG0 (s40ns / government-organization :name (s40nsn / name :op1 "NASA"))
        :ARG1 (s40ch / 巧合 :mod (s40ps / 纯属))
        :ARG2 (s40xx / 认为-01 :aspect performance
            :ARG0 (s40ex / person :quant (s40exq / 许多) :mod (s40ex2 / 专家))
            :ARG1 (s40fu / 预兆 :mod (s40ms / 末日) :mod (s40qh / 强大) :ARG1-of (s40mg / 来临-00 :aspect performance :temporal (s40jj / 即将))))))

# ::snt 41
# sentence level graph:
(s41a / 认为-01 :aspect performance :polarity -
    :ARG0 (s41p / government :mod (s41dg / 当局))
    :ARG1 (s41b / 照片 :mod (s41wy / 意义) :polarity -))

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42b / 引用-01 :aspect performance
        :ARG0 (s42n / and
            :op1 (s42p / newspaper :name (s42pn / name :op1 "《" :op2 "人民报" :op3 "》"))
            :op2 (s42q / newspaper :name (s42qn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
            :op3 (s42r / television :name (s42rn / name :op1 "新唐人" :op2 "电视")))
        :ARG1 (s42c / 发现-01 :aspect performance
            :ARG0 (s42cc / person)
            :ARG1 (s42ch / 芯片 :ARG1-of (s42ex / 植入-01 :aspect performance :ARG0 (s42ea / 外星人)))
            :location (s42sk / 头骨 :mod (s42nl / 拿破仑))))
    :op2 (s42d / 达-01 :aspect state :polarity -
        :ARG0 (s42zz / 技术 :possessor (s42mod / 人 :mod (s42ry / 现代)) :mod (s42zz2 / 该芯片))
        :ARG1 (s42wq / 制造-01 :aspect activity :ARG0 (s42eg / 外星人)))
    :op3 (s42cy / 引起-01 :aspect performance
        :ARG1 (s42xw / 波澜 :mod (s42yy / 轩然大波))))

# ::snt 43
# sentence level graph:
(s43a / 称-02 :aspect performance
    :ARG0 (s43p / person :name (s43pn / name :op1 "弗拉季米尔" :op2 "·" :op3 "阿扎扎"))
    :ARG1 (s43b / 进行-04 :aspect performance
        :ARG0 (s43n / person :mod (s43nn / 法国) :ARG0-of (s43sc / 科学家 :mod (s43sx / 曾)))
        :ARG1 (s43k / 检查-00 :aspect performance :mod (s43mm / 秘密) :ARG1 (s43rr / 遗骸 :possessor (s43nap / person :name (s43napn / name :op1 "拿破仑")))))
    :ARG2 (s43z / 发现-01 :aspect performance
        :ARG0 s43n
        :ARG1 (s43x / 芯片 :mod (s43nw / 神秘) :ARG1-of (s43xs / 解释-01 :polarity - :aspect state))
        :location (s43sk2 / 头骨 :possessor s43nap)))

# ::snt 44
# sentence level graph:
(s44a / 引用-01 :aspect performance
    :ARG0 (s44n / newspaper :name (s44nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s44b / 公布-01 :aspect performance
        :ARG0 (s44p / person :mod (s44ss / 前苏联) :ARG0-of (s44sc / 科学家))
        :ARG1 (s44m / 消息 :quant 1 :unit (s44u / 条) :mod (s44j / 惊人) :mod (s44sp / 十分))
        :temporal (s44y / date-entity :year 1987)
        :ARG2 (s44c / 停放-01 :aspect state
            :ARG1 (s44t / 轰炸机 :quant 1 :unit (s44zb / 架) :mod (s44ms / 重型) :mod (s44ss2 / 二战) :possessor (s44uu / 美国))
            :ARG2 (s44ff / 火山口 :part-of (s44mm / 月球) :location (s44bk / 背向 :mod (s44ss3 / 地球)))))
)

# ::snt 45
# sentence level graph:
(s45a / 得知-01 :aspect performance
    :ARG0 (s45p / person :mod (s45ss / 前苏联) :ARG0-of (s45sc / 科学家))
    :ARG1 (s45m / 消息 :ARG1-of (s45ds / 发回-00 :aspect performance :ARG0 (s45cq / 卫星 :mod (s45zz / 人造)) :ARG1 (s45ps / 照片 :quant 1 :unit (s45zj / 组))))
    :source s45p)

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 显示-00 :aspect performance
        :ARG0 (s46p / 照片)
        :ARG1 (s46j / 有-03 :aspect state
            :ARG0 (s46f / 飞机 :quant 1 :unit (s46u / 架) :mod (s46d / 这))
            :ARG1 (s46sg / 标志 :mod (s46kx / 美国 空军) :mod (s46mn / 明显))))
    :op2 (s46c / 破坏-01 :aspect performance
        :ARG0 (s46bm / 陨石)
        :ARG1 (s46fe / 地方 :possessor (s46f2 / 飞机) :mod (s46yo / 有些) :mod (s46yi / 已)))
    :op3 (s46yj / 完好-00 :aspect state
        :ARG1 (s46jt / 机体 :possessor (s46f3 / 飞机) :mod (s46dx / 依然))))

# ::snt 47
# sentence level graph:
(s47a / 消失-01 :aspect performance
    :ARG0 (s47f / 飞机 :quant 1 :unit (s47u / 架) :mod (s47d / 这))
    :temporal (s47t / date-entity :year 1988 :month 7)
    :mod (s47z / 竟然)
    :manner (s47sh / 神秘)
    :source (s47yj / 月球山)
    :ARG1-of (s47gr / 令-01 :aspect state :ARG0 (s47xx / 科学家 :refer-number plural) :ARG1 (s47ss / 大惑不解 :mod (s47zw / 大))))

# ::snt 48
# sentence level graph:
(s48a / 引用-01 :aspect performance
    :ARG0 (s48n / company :name (s48nn / name :op1 "环球网"))
    :ARG1 (s48b / 拒绝-01 :aspect performance
        :ARG0 (s48p / person :name (s48pn / name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪"))
        :ARG1 (s48v / 签证 :quant (s48q / 500) :unit (s48u / 名) :mod (s48j / 犹太人)
            :ARG1-of (s48ss / 送-01 :aspect performance :ARG2 (s48dc / 集中营 :mod (s48nc / 纳粹) :mod (s48dt / 死亡))))
        :temporal (s48ty / 曾任 :op1 (s48rr / date-entity :era 1930) :location (s48pl / 英国)))
    :ARG2 (s48zh / 诅咒-01 :aspect performance :ARG0 (s48jz / 犹太人)))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49n / newspaper :name (s49nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :op2 (s49b / 引用-01 :aspect performance
        :ARG0 s49n
        :ARG1 (s49c / 报导-01 :aspect performance
            :ARG0 (s49d / newspaper :name (s49dn / name :op1 "美国" :op2 "世界" :op3 "新闻" :op4 "周报"))
            :ARG1 (s49e / 传-01 :aspect performance
                :ARG0 (s49f / terrorist :mod (s49g / 恐怖))
                :ARG1 (s49h / 下令-01 :aspect performance
                    :ARG0 s49f
                    :ARG1 (s49i / 勾引-01 :aspect performance
                        :ARG0 (s49j / 美女 :quant 8000 :mod (s49k / 艾滋) :mod (s49l / 身染))
                        :ARG1 (s49m / 大兵 :mod (s49o / 美国)))
                    :purpose (s49p / 削弱-01 :aspect performance :ARG1 (s49q / 战力 :possessor (s49r / 美军))))))))

# ::snt 50
# sentence level graph:
(s50a / 引用-01 :aspect performance
    :ARG0 (s50n / newspaper :name (s50nn / name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
    :ARG1 (s50b / 报导-01 :aspect performance
        :ARG0 s50n
        :ARG1 (s50c / 卖-04 :aspect performance
            :ARG0 (s50p / person :name (s50pn / name :op1 "布什"))
            :ARG1 (s50d / 夏威夷 :ARG1-of (s50e / 地名)) 
            :ARG2 (s50f / 日本 :place (s50jp / country :name (s50jpn / name :op1 "日本")))
            :purpose (s50g / 还债-00 :aspect performance)
            :reason (s50h / 债务 :quant (s50hq / 数字) :mod (s50hm / 庞大))))
    :ARG2 (s50i / 头版 :mod (s50ii / 置于)) )

# ::snt 51
# sentence level graph:
(s51a / 引用-01 :aspect performance
    :ARG0 (s51n / and
        :op1 (s51p / company :name (s51pn / name :op1 "新华网"))
        :op2 (s51q / newspaper :name (s51qn / name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》"))
        :op3 (s51r / organization :name (s51rn / name :op1 "中央" :op2 "电视台" :op3 "网站")))
    :ARG1 (s51b / 形容-01 :aspect performance
        :ARG0 s51n
        :ARG1 (s51c / 开除-01 :aspect performance
            :ARG0 (s51d / person :mod (s51e / 白宫) :mod (s51f / 安全) :ARG0-of (s51g / 官员))
            :ARG1 (s51h / 女 :mod (s51i / 年轻) :ARG0-of (s51j / 实习生))
            :reason (s51k / 引诱-01 :aspect performance
                :ARG0 (s51l / 女 :ARG0-of (s51m / 进入-01 :aspect performance :location (s51n2 / 白宫)))
                :ARG1 (s51o / person :name (s51on / name :op1 "布什" :op2 "总统"))))
        :ARG2 (s51p2 / 操作者 :mod (s51q2 / 幕后) :ARG1-of (s51r2 / identity-91 :aspect state :ARG2 (s51s2 / party :name (s51t2 / name :op1 "美国" :op2 "民主党"))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s6c)
               (document-creation-time :before s6d)
               (s6d :overlap s6c)
               (s6c :before s9a)
               (s9a :before s10c)
               (s10c :before s11s)
               (s11s :before s11g)
               (s6c :before s7c)
               (s7c :before s7x)
               (s4s :after s11s))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1w)
            (author :full-affirmative s2c)
            (author :full-negative s2v)
            (author :full-affirmative s3h)
            (author :full-affirmative s4s)
            (author :full-affirmative s4c)
            (author :full-affirmative s5c)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s9a)
            (author :full-affirmative s10c)
            (author :full-affirmative s11s)
            (author :full-affirmative s11g)
            (author :full-affirmative s12y)
            (author :full-affirmative s13c)
            (author :full-affirmative s14k)
            (author :full-affirmative s27a)
            (author :full-negative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s30i)
            (author :full-affirmative s31b)
            (author :full-affirmative s33a)
            (author :full-affirmative s34a)
            (author :full-affirmative s36a)
            (author :full-affirmative s37a)
            (author :full-affirmative s40a)
            (author :full-affirmative s43a)
            (author :full-affirmative s44a)
            (author :full-affirmative s45a)
            (author :full-affirmative s48a)
            (author :full-affirmative s49a)
            (author :full-affirmative s50a)
            (author :full-affirmative s51a))
    :coref ((s1p :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s4p)
            (s4p :same-entity s5w)
            (s5w :same-entity s6p)
            (s6p :same-entity s7w)
            (s7w :same-entity s8k)
            (s8k :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s11p)
            (s11p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s19t)
            (s19t :same-entity s22p)
            (s22p :same-entity s27n)
            (s27n :same-entity s28k)
            (s36n :same-entity s37n)
            (s37n :same-entity s40n)
            (s40n :same-entity s48n)
            (s48n :same-entity s49n)
            (s49n :same-entity s50n)
            (s34nn :same-entity s36nn)
            (s25np :same-entity s28k))

### The annotator's annotation, run 2

# ::snt 1
(s1a / and
    :op1 (s1i / identity-91
        :aspect state
        :ARG1 (s1w / newspaper
            :name (s1wn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG2 (s1x / 小报
            :place (s1c / country
                :name (s1cn / name :op1 "美国"))
            :mod (s1cs / 超市)
            :ARG1-of (s1t / 停止-01
                :aspect performance
                :ARG1 (s1h / 发行-01
                    :aspect performance
                    :ARG0 s1w)
                :mod (s1j / 已经)))))
    :op2 (s1f / 闻名-01
        :aspect state
        :ARG0 s1w
        :reason (s1b / 报导-01
            :aspect habitual
            :ARG0 s1w
            :ARG1 (s1e / and
                :op1 (s1q / 奇闻轶事)
                :op2 (s1q2 / 传奇
                    :mod (s1q3 / 都会))
                :op3 (s1q4 / 新闻
                    :mod (s1q5 / 恶搞)))))

# ::snt 2
(s2a / and
    :op1 (s2z / 综合-01
        :aspect performance
        :ARG0 (s2p / 周报
            :mod (s2g / 该))
        :ARG1 (s2n / and
            :op1 (s2nw / 新闻
                :mod (s2qq / 各式各样)
                :mod (s2qi / 奇怪))
            :op2 (s2zl / 专栏)))
    :op2 (s2c / 查证-01
        :aspect performance
        :polarity -
        :ARG1 (s2k / 内容
            :quant (s2m / 许多)
            :mod (s2t / 其中))
        :manner (s2pr / 程序
            :mod (s2yb / 一般)
            :mod (s2nw2 / 新闻))))

# ::snt 3
(s3h / 拥有-01
    :aspect state
    :ARG0 (s3p / 周报
        :mod (s3g / 该))
    :ARG1 (s3tv / 节目
        :quant 1
        :unit (s3u / 个)
        :mod (s3el / 电视)
        :ARG1-of (s3bl / belong-91
            :aspect state
            :ARG2 s3p))
    :duration (s3dd / 短暂)
    :mod (s3zz / 曾经)
    :mod (s3a / 也))

# ::snt 4
(s4b / but-91
    :ARG1 (s4s / 停刊-01
        :aspect performance
        :ARG0 (s4p / 纸本
            :possessor (s4w / newspaper
                :name (s4wn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s4t / 目前)
        :mod (s4j / 已经))
    :ARG2 (s4c / 继续-01
        :aspect activity
        :ARG1 (s4f / 发行-01
            :aspect habitual
            :ARG0 s4w
            :ARG1 (s4n / 版
                :mod (s4nw / 网络)))
        :mod (s4r / 仍)))

# ::snt 5
(s5c / 称为-01
    :aspect state
    :ARG1 (s5p / 周报
        :mod (s5g / 该))
    :ARG2 (s5r / 报纸
        :place (s5ct / country
            :name (s5cn / name :op1 "美国"))
        :ARG1-of (s5dg / have-degree-91
            :aspect state
            :ARG2 (s5rc / 富-01
                :ARG1 (s5cy / 创意))
            :ARG3 (s5mu / 最)))
    :reason (s5rs / 内容
        :possessor s5p
        :mod (s5hh / 荒诞不经)))

# ::snt 6
(s6c / 创刊-01
    :aspect performance
    :ARG0 (s6n / newspaper
        :name (s6nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6d / date-entity
        :year 1979))

# ::snt 7
(s7r / have-reason-91
    :aspect state
    :ARG1 (s7c / 创立-01
        :aspect performance
        :ARG0 (s7p / person
            :ARG0-of (s7cs / 创始-00)
            :name (s7pn / name :op1 "格内洛索" :op2 "·" :op3 "波普"))
        :ARG1 (s7nw / newspaper
            :name (s7wn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
            :mod (s7bv / 版面
                :mod (s7hb / 黑白)))
        :purpose (s7y / 运用-01
            :aspect process
            :ARG0 s7p
            :ARG1 (s7pr / 印刷机
                :mod (s7hb2 / 黑白)
                :ARG1-of (s7ly / 遗留-01
                    :aspect state)))
        :purpose (s7rr / 容纳-01
            :aspect process
            :ARG0 s7nw
            :ARG1 (s7wz / 文章
                :ARG0-of (s7fh / 符合-01
                    :aspect state
                    :polarity -
                    :ARG1 (s7bz / 标准
                        :possessor (s7gw / newspaper
                            :name (s7gwn / name :op1 "《" :op2 "国家" :op3 "询问" :op4 "报" :op5 "》")))))))
    :ARG2 (s7g / 改为-01
        :aspect performance
        :ARG0 s7gw
        :ARG1 (s7bb / 版面
            :mod (s7hb3 / 黑白))
        :ARG2 (s7cb / 版面
            :mod (s7cc / 彩色))))

# ::snt 8
(s8c / 成为-01
    :aspect performance
    :ARG0 (s8p / 印刷-01
        :aspect state
        :mod (s8h / 黑白))
    :ARG1 (s8t / 特色
        :possessor (s8k / 刊物
            :mod (s8g / 该)))
    :mod (s8a / 也))

# ::snt 9
(s9d / 达到-01
    :aspect performance
    :ARG0 (s9l / 量
        :quant-of (s9f / 发行-01
            :aspect habitual
            :ARG0 (s9n / newspaper
                :name (s9nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))))
    :ARG1 (s9x / 份
        :quant 1200000)
    :temporal (s9p / date-entity
        :era 1980))

# ::snt 10
(s10j / 跌-01
    :aspect performance
    :ARG0 (s10l / 量
        :quant-of (s10f / 发行-01
            :aspect habitual
            :ARG0 (s10n / 刊物
                :mod (s10g / 该))))
    :ARG3 (s10x / 份
        :quant 83000)
    :temporal (s10d / date-entity
        :year 2007)
    :mod (s10y / 已经))

# ::snt 11
(s11b / but-91
    :ARG1 (s11t / 停止-01
        :aspect performance
        :ARG0 (s11co / company
            :name (s11cn / name :op1 "美国" :op2 "媒体" :op3 "公司")
            :mod (s11m / 母))
        :ARG1 (s11fa / 发行-01
            :aspect performance
            :ARG1 (s11np / newspaper
                :name (s11nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s11d / date-entity
            :year 2007
            :month 7))
    :ARG2 (s11c / 继续-01
        :aspect activity
        :ARG1 (s11sc / 生存-01
            :aspect activity
            :ARG0 (s11wv / 版
                :mod (s11nw / 网络)
                :possessor s11np))
        :mod (s11zs / 仍)))

# ::snt 12
(s12b / but-91
    :ARG1 (s12y / 报导-01
        :aspect habitual
        :ARG1 (s12r / 报导
            :quant (s12dp / 大部分))
        :purpose (s12ju / 博君一笑-00
            :aspect process))
    :ARG2 (s12x / 宣称-01
        :aspect performance
        :ARG0 (s12nw / newspaper
            :name (s12nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG1 (s12m / have-mod-91
            :aspect state
            :ARG1 (s12rp / 报导
                :possessor s12nw)
            :ARG2 (s12tr / 真实))))

# ::snt 13
(s13a / and
    :op1 (s13h / have-91
        :aspect state
        :ARG1 (s13pp / person
            :refer-person 3rd
            :refer-number plural)
        :ARG2 (s13tp / 题材
            :ARG1-of (s13b / 报导-01
                :aspect habitual
                :ARG0 s13pp
                :frequency (s13jj / 经常))
            :example (s13ex / and
                :op1 (s13ea / 外星人)
                :op2 (s13as / 航天员
                    :mod (s13gu / 古代))
                :op3 (s13tt / 旅行
                    :mod (s13sj / 时间))
                :op4 (s13dfoot / 大脚)
                :op5 (s13op / 欧帕兹))))
    :op2 (s13cr / 创造-01
        :aspect performance
        :ARG0 s13pp
        :ARG1 (s13vp / 人物
            :quant (s13yx / 一些)
            :mod (s13vv / 虚拟)
            :example (s13ev / and
                :op1 (s13bb / individual-person
                    :name (s13bbn / name :op1 "蝙蝠" :op2 "男孩"))
                :op2 (s13pl / individual-person
                    :name (s13pln / name :op1 "P" :op2 "'" :op3 "Lod")))
            :ARG1-of (s13cc / 出现-01
                :aspect performance
                :place (s13xw / 新闻
                    :possessor s13pp)
                :mod (s13cf / 重复)))
        :mod (s13ant / 甚至)))

# ::snt 14
(s14k / 可-02
    :aspect state
    :ARG1 (s14s / 算-01
        :aspect state
        :ARG0 (s14m / 宗
            :ARG1-of (s14dg / have-degree-91
                :aspect state
                :ARG2 (s14bg / 大)
                :ARG3 (s14mx / 最)))
        :ARG1 (s14ac / 活动
            :ARG0 (s14e / 外星人)
            :mod (s14d / 地球))))

# ::snt 15
(s15a / and
    :op1 (s15z / 指-02
        :aspect performance
        :mod (s15jj / 就)
        :ARG1 (s15h / 有-03
            :aspect state
            :ARG1 (s15cl / person
                :name (s15cn / name :op1 "希拉里" :op2 "·" :op3 "克林顿")
                :ARG1-of (s15rl / have-org-role-91
                    :ARG3 (s15fi / 第一夫人
                        :mod (s15bf / 前))))
            :ARG2 (s15pl / individual-person
                :name (s15pln / name :op1 "P" :op2 "'" :op3 "Lod"))
            :mod (s15am / 暧昧)))
    :op2 (s15lx / 领养-01
        :aspect performance
        :ARG0 s15cl
        :ARG1 (s15bb / 宝宝
            :mod (s15wx / 外星))
        :temporal (s15hl / 后来)
        :mod (s15hy / 还)))

# ::snt 16
(s16a / and
    :op1 (s16b / 报导-01
        :aspect performance
        :ARG0 (s16p / 刊物
            :mod (s16g / 该))
        :ARG1 (s16sp / 支持-01
            :aspect performance
            :ARG0 (s16al / 外星人)
            :ARG1 (s16bs / 当上-01
                :aspect performance
                :ARG1 (s16bu / person
                    :name (s16bn / name :op1 "布什"))
                :ARG2 (s16zt / 总统))
            :quote s16b)
        :temporal (s16dx / 大选
            :mod (s16zg / 总统)
            :temporal (s16d / date-entity
                :year 2000)))
    :op2 (s16cc / 注销-01
        :aspect performance
        :ARG0 s16p
        :ARG1 (s16ph / 照片
            :mod (s16cm / 合成))
        :mod (s16hi / 还))
    :op3 (s16zy / 指-02
        :aspect performance
        :ARG0 s16p
        :ARG1 (s16zy2 / 当选-01
            :aspect performance
            :ARG0 (s16cl / person
                :name (s16cln / name :op1 "柯林顿"))
            :temporal (s16y92 / date-entity
                :year 1992)
            :mod (s16ye / 也)
            :cause (s16bk / 背书-01
                :aspect performance
                :ARG0 s16al
                :ARG1 s16cl))
        :quote s16b))

# ::snt 17
(s17b / but-91
    :ARG1 (s17y / 有-06
        :aspect state
        :ARG0 (s17ed / 编辑
            :possessor (s17zw / 周报))
        :ARG1 (s17zz / 点出-01
            :aspect performance
            :ARG0 s17ed
            :ARG1 (s17ro / and
                :op1 (s17fa / 荒谬)
                :op2 (s17kx / 可笑))
            :place (s17bt / 标题)
            :mod (s17ye / 也)))
    :ARG2 (s17hu / have-mod-91
        :aspect state
        :ARG1 (s17nr / 内容
            :possessor s17zw)
        :ARG2 (s17hn / 荒唐)))

# ::snt 18
(s18a / 刊登-01
    :aspect performance
    :ARG0 (s18p / 周报)
    :ARG1 (s18pl / 位置
        :mod (s18xt / 显著))
    :ARG2 (s18ar / 文章
        :quant 1
        :unit (s18ge / 篇)
        :topic (s18fu / 复制-01
            :aspect performance
            :ARG0 (s18su / 苏联)
            :ARG1 (s18hi / person
                :name (s18hn / name :op1 "希特勒")
                :quant 10000
                :unit (s18gg / 个))))
    :temporal (s18rr / 争论-01
        :aspect performance
        :ARG0 (s18qw / 全世界)
        :ARG1 (s18qb / 问题
            :mod (s18db / 道德)
            :topic (s18rep / 人
                :ARG1-of (s18cp / 复制-01
                    :aspect performance)))))

# ::snt 19
(s19b / 报导-01
    :aspect performance
    :ARG0 (s19t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s19xb / 买通-01
        :aspect performance
        :ARG0 (s19mg / country
            :name (s19mgn / name :op1 "美国"))
        :ARG1 (s19ek / 外星人)
        :ARG2 (s19zj / 追杀-01
            :aspect performance
            :ARG0 s19ek
            :ARG1 (s19bl / person
                :name (s19bln / name :op1 "宾拉登")))
        :quote s19b)
    :purpose (s19sa / 讽刺-01
        :aspect performance
        :ARG0 s19t
        :ARG1 (s19zc / 政策
            :mod (s19wa / 外交)
            :possessor s19mg))
    :mod (s19yy / 也))

# ::snt 20
(s20a / 贴到-01
    :aspect performance
    :ARG0 (s20zh / 者
        :ARG0-of (s20hs / 好事-00
            :aspect performance))
    :ARG1 (s20x / 新闻
        :possessor (s20p / 刊物
            :mod (s20g / 该))
        :topic (s20id / identity-91
            :aspect state
            :ARG1 (s20pr / 参议员
                :quant 12
                :unit (s20tu / 位)
                :place (s20cy / country
                    :name (s20cn / name :op1 "美国")))
            :ARG2 (s20ea / 外星人)))
    :ARG2 (s20q / 墙
        :possessor (s20rg / 团
            :mod (s20sd / 记者)
            :place s20cy))
    :mod (s20aa / 甚至))

# ::snt 21
(s21a / 批评-01
    :aspect performance
    :ARG0 (s21j / 记者
        :quant (s21ms / 某些))
    :ARG1 (s21b / 少算-00
        :aspect performance
        :ARG0 (s21x / 新闻
            :mod (s21gx / 该))
        :ARG1 (s21ex / 外星人
            :quant (s21or / or
                :op1 3
                :op2 4)
            :place (s21pa / 参议院))
        :mod (s21mm / 至少)))

# ::snt 22
(s22a / 坚持-01
    :aspect performance
    :ARG0 (s22p / newspaper
        :name (s22pn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s22b / 报导-01
        :aspect habitual
        :ARG0 s22p
        :ARG1 (s22e / 事件
            :mod (s22gg / 怪异)
            :mod (s22nn / 新闻)
            :ARG1-of (s22ig / 忽略-01
                :aspect performance
                :ARG0 (s22md / 媒体
                    :mod (s22ma / 主流)))))
    :mod (s22o / 只有)
    :mod (s22r / 仍)
    :temporal (s22z / 转向-01
        :aspect performance
        :ARG0 (s22ot / 小报
            :quant (s22dq / 其他)
            :mod (s22bg / 八卦))
        :ARG2 (s22rr / 报导-01
            :aspect habitual
            :ARG1 (s22ac / and
                :op1 (s22pr / 隐私
                    :possessor (s22nm / 名人))
                :op2 (s22bg2 / 八卦)))
        :manner (s22jj / 纷纷)))

# ::snt 23
(s23a / 言-02
    :aspect performance
    :ARG0 (s23m / person
        :name (s23mn / name :op1 "马克" :op2 "·" :op3 "米勒"))
    :ARG1 (s23v / 虚构-01
        :aspect performance
        :ARG1 (s23xs / 新闻
            :mod (s23th / 这些)
            :quant (s23pc / percentage-entity
                :value 100)))
    :quote s23a)

# ::snt 24
(s24a / and
    :op1 (s24b / but-91
        :ARG1 (s24g / 遵循-01
            :aspect performance
            :ARG0 (s24nc / 内容
                :possessor (s24w / newspaper
                    :name (s24wn / name :op1 "世界" :op2 "新闻" :op3 "周报")))
            :ARG1 (s24f / 格式
                :mod (s24rr / 报导)
                :mod (s24nn / 新闻))
            :mod (s24ry / 仍然)
            :mod (s24yz / 严格))
        :ARG2 (s24hd / have-mod-91
            :aspect state
            :ARG1 s24nc
            :ARG2 (s24hr / 荒诞不经)))
    :op2 (s24hv / have-91
        :aspect state
        :ARG1 s24nc
        :ARG2 (s24and / and
            :op1 (s24rd / 日期
                :mod (s24rp / 报导))
            :op2 (s24sr / 来源
                :mod (s24nw2 / 新闻))
            :op3 (s24ex / 说法
                :mod (s24ps / 专家)))))

# ::snt 25
(s25a / have-reason-91
    :aspect state
    :ARG1 (s25t / 告诉-01
        :aspect performance
        :ARG0 (s25ed / 编辑
            :possessor (s25pub / 刊物
                :mod (s25g / 该)))
        :ARG2 (s25mi / person
            :name (s25mn / name :op1 "米勒"))
        :ARG1 (s25mm / 必须-01
            :aspect state
            :ARG1 (s25see / 看-05
                :aspect state
                :ARG0 (s25xs / 新闻
                    :possessor (s25wr / person
                        :refer-person 3rd
                        :refer-number singular))
                :ARG1 (s25ex / exist-91
                    :aspect state
                    :ARG2 (s25hi / 回事
                        :mod (s25zh / 这么)))))
        :quote s25t)
    :ARG2 (s25mt / 满足-01
        :aspect process
        :ARG0 (s25tt / person
            :refer-person 3rd
            :refer-number plural)
        :ARG2 (s25rd / and
            :op1 (s25rr / 读者
                :mod (s25rs / 认真)
                :quant (s25h1 / 一半))
            :op2 (s25ra / 读者
                :quant (s25h2 / 另一半)
                :ARG0-of (s25pu / 看-10
                    :aspect state
                    :ARG1 (s25xx / 新闻
                        :mod (s25tx / 这些))
                    :ARG2 (s25jk / 笑话))))))

# ::snt 26
(s26a / and
    :op1 (s26r / 回忆-01
        :aspect performance
        :ARG0 (s26ed / 编辑
            :quant 1
            :unit (s26u / 位))
        :ARG1 (s26wn / 写-01
            :aspect performance
            :ARG0 s26ed
            :ARG1 (s26nw / 新闻
                :quant 1
                :unit (s26u2 / 个)
                :ARG1-of (s26hf / 虚构-01
                    :aspect state)))
        :temporal (s26ac / 受访-00
            :aspect performance
            :ARG0 s26ed))
    :op2 (s26b / but-91
        :ARG1 (s26m / 必须-01
            :aspect state
            :ARG1 (s26w / 写-01
                :aspect process
                :ARG1 (s26ex / exist-91
                    :aspect state
                    :ARG2 (s26hi / 回事
                        :mod (s26na / 那么))
                    :mod (s26sm / 似乎))))
        :ARG2 (s26v / have-mod-91
            :aspect state
            :ARG1 s26nw
            :ARG2 (s26vi / 虚构))))

# ::snt 27
(s27c / 怀疑-01
    :aspect state
    :polarity -
    :ARG0 (s27w / newspaper
        :name (s27wn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s27z / 真实性
        :possessor (s27rp / 报导
            :possessor s27w))
    :manner (s27gg / 公开)
    :temporal (s27y / 以前
        :op1 (s27d / date-entity
            :year 2004)))

# ::snt 28
(s28c / 开始-01
    :aspect performance
    :ARG0 (s28pub / 刊物
        :mod (s28g / 该))
    :ARG1 (s28j / 加注-00
        :aspect performance
        :ARG0 s28pub
        :ARG1 (s28w / 警语
            :ARG1-of (s28xx / 抛开-01
                :aspect performance
                :mode imperative
                :ARG0 (s28rd / person
                    :refer-number plural
                    :ARG0-of (s28rr / 读者))
                :ARG1 (s28ec / 信任-01
                    :aspect state
                    :polarity -
                    :ARG0 s28rd)
                :purpose (s28ent / 娱乐-01
                    :aspect process))))
    :temporal (s28d / date-entity
        :year 2004))

# ::snt 29
(s29r / have-reason-91
    :aspect state
    :ARG1 (s29dc / 导致-01
        :aspect performance
        :ARG0 (s29nw / 新闻
            :possessor (s29p / newspaper
                :name (s29pn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :ARG1 (s29and / and
            :op1 (s29yn / 引用-01
                :aspect habitual
                :ARG0 (s29cm / 媒体
                    :mod (s29zh / 中文)
                    :mod (s29bm / 不明就里))
                :ARG1 (s29bj / 报导))
            :op2 (s29cn / 成为-01
                :aspect performance
                :ARG0 s29bj
                :ARG1 (s29yy / 谣言
                    :mod (s29wl / 网络)))))
    :ARG2 (s29kk / 看-05
        :aspect state
        :ARG0 s29nw
        :ARG1 (s29xs / exist-91
            :aspect state
            :ARG2 (s29gs / 回事
                :mod (s29gl / 这么)))))

# ::snt 30
(s30i / identity-91
    :aspect state
    :ARG1 (s30n / 新闻
        :ARG1-of (s30m / have-degree-91
            :aspect state
            :ARG2 (s30ff / 著名)
            :ARG3 (s30mo / 最)))
    :ARG2 (s30x / 新闻
        :topic (s30h / 怀孕-01
            :aspect performance
            :ARG0 (s30mm / 木乃伊))))

# ::snt 31
(s31b / 表示-01
    :aspect performance
    :ARG0 (s31n / 新闻
        :mod (s31g / 该))
    :ARG1 (s31a / and
        :op1 (s31r / 响应-01
            :aspect performance
            :ARG0 (s31m / 木乃伊
                :ARG1-of (s31ch / 出土-01
                    :aspect performance)
                :quant 1)
            :ARG1 (s31ca / 呼唤)
            :quote s31b)
        :op2 (s31hu / 怀孕-01
            :aspect performance
            :ARG0 s31m
            :ARG1 (s31kk / 孩子
                :possessor (s31gg / person
                    :ARG0-of (s31kz / 看守-00)))
            :quote s31b))
    :mod (s31fu / 甚至))

# ::snt 32
(s32a / and
    :op1 (s32h / 历经-00
        :aspect performance
        :ARG0 (s32n / 新闻
            :mod (s32g / 该))
        :ARG1 (s32and / and
            :op1 (s32r / 报导-01
                :aspect performance
                :ARG0 (s32w / newspaper
                    :name (s32wn / name :op1 "《" :op2 "文汇报" :op3 "》")
                    :place (s32hk / country-region
                        :name (s32hkn / name :op1 "香港")))
            :op2 (s32sn / 报导-01
                :aspect performance
                :ARG0 (s32sx / company
                    :name (s32sxn / name :op1 "新浪网")))
            :op3 (s32lx / 转寄-01
                :aspect performance
                :ARG1 (s32xj / 信件
                    :mod (s32dl / 大量))))))
    :op2 (s32lp / 流传-01
        :aspect performance
        :ARG1 s32n
        :mod (s32qg / 甚广))
    :op3 (s32pw / 评-01
        :aspect performance
        :ARG1 s32n
        :ARG2 (s32ff / 新闻
            :mod (s32fa / 假)
            :temporal (s32d / date-entity
                :year 2002))))

# ::snt 33
(s33c / 引用-01
    :aspect performance
    :ARG0 (s33w / company
        :name (s33wn / name :op1 "凤凰网"))
    :ARG1 (s33x / 新闻
        :mod (s33g / 该))
    :temporal (s33u / 直到
        :op1 (s33t / date-entity
            :year 2012))
    :mod (s33r / 仍))

# ::snt 34
(s34a / and
    :op1 (s34q / 引用-01
        :aspect performance
        :ARG0 (s34n / newspaper
            :name (s34nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (s34b / 报导-01
            :aspect performance
            :ARG1 (s34c / 拍-01
                :aspect performance
                :ARG0 (s34na / government-organization
                    :name (s34nn2 / name :op1 "NASA"))
                :ARG2 (s34ph / 照片
                    :quant 1
                    :unit (s34zh / 张)
                    :topic (s34tc / 天国
                        :mod (s34yu / 宇宙)))
                :temporal (s34y / date-entity
                    :year 1993)
                :mod (s34zao / 早)))))

# ::snt 35
(s35a / and
    :op1 (s35i / identity-91
        :aspect state
        :mod (s35r / 据传)
        :ARG1 (s35ph / 照片
            :quant 1
            :unit (s35zg / 张)
            :topic (s35c / 城市
                :mod (s35t / 天国)))
        :ARG2 (s35sh / 摄-01
            :aspect performance
            :ARG0 (s35n / government-organization
                :name (s35nn / name :op1 "NASA"))
            :ARG1 s35ph
            :instrument (s35hb / 望远镜
                :mod (s35hbn / 哈伯))
            :temporal (s35f / 前
                :op1 (s35tq / temporal-quantity
                    :quant 16
                    :unit (s35yr / 年)))))
    :op2 (s35yi / 引起-01
        :aspect performance
        :ARG0 s35sh
        :ARG1 (s35in / 兴趣
            :possessor (s35cl / person
                :name (s35cln / name :op1 "柯林顿")
                :ARG1-of (s35rs / have-org-role-91
                    :ARG3 (s35pr / 总统
                        :mod (s35bf / 前)))))
        :mod (s35bu / 不但))
    :op3 (s35rq / 请求-01
        :aspect performance
        :ARG0 (s35jp / person
            :name (s35jpn / name :op1 "若望" :op2 "·" :op3 "保禄" :op4 "二世")
            :ARG1-of (s35jr / have-org-role-91
                :ARG3 (s35jt / 教宗
                    :mod (s35yg / 已故))))
        :ARG2 (s35ka / 看-02
            :aspect performance
            :ARG0 s35jp
            :ARG1 s35ph)
        :mod (s35hy / 还)
        :mod (s35zc / 曾)))

# ::snt 36
(s36a / and
    :op1 (s36y / 引用-01
        :aspect performance
        :ARG0 (s36n / newspaper
            :name (s36nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (s36b / 报导-01
            :aspect performance
            :ARG1 (s36g / 公布-01
                :aspect performance
                :ARG0 (s36ps / person
                    :name (s36pn / name :op1 "克芬德" :op2 "·" :op3 "路丁")
                    :ARG1-of (s36ar / have-org-role-91
                        :ARG3 (s36ty / 天文学家
                            :mod (s36us / 美国))))
                :ARG1 (s36f / 发现-01
                    :aspect performance
                    :ARG0 s36ps
                    :ARG1 (s36fi / 轰炸机
                        :quant 4
                        :unit (s36gg / 架)
                        :ARG1-of (s36sy / 失踪-01
                            :aspect performance
                            :temporal (s36wr / 时期
                                :mod (s36wl / 二战)))
                        :mod (s36mu / 美国)))
                :temporal (s36d / date-entity
                    :year 1995)))))
    :op2 (s36sc / 声称-01
        :aspect performance
        :ARG0 s36ps
        :ARG1 (s36kn / 看-02
            :aspect performance
            :ARG0 s36ps
            :ARG1 s36fi
            :place (s36hs / 空域
                :mod (s36hh / 火星))
            :manner (s36ed / 编队飞行-00)
            :temporal (s36tm / 观察-01
                :aspect performance
                :ARG0 s36ps
                :ARG1 (s36mr / 火星))
            :mod (s36yi2 / 竟)
            :mod (s36y3 / 意外)))
        )

# ::snt 37
(s37a / and
    :op1 (s37y / 引用-01
        :aspect performance
        :ARG0 (s37n / newspaper
            :name (s37nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (s37b / 报导-01
            :aspect performance
            :ARG1 (s37k / 刊载-01
                :aspect performance
                :ARG1 (s37ph / 照片
                    :quant 1
                    :unit (s37zz / 张)
                    :location (s37sk / 上空
                        :op1 (s37bg / 巴格达)))
                :manner (s37ds / 大篇幅)))))
    :op2 (s37ax / 酷似-01
        :aspect state
        :ARG0 s37ph
        :ARG1 (s37fc / 脸庞
            :possessor (s37sd / 撒旦魔)
            :mod (s37zh2 / 狰狞))))

# ::snt 38
(s38a / 为-01
    :aspect state
    :ARG0 (s38t / 标题
        :mod (s38da / 大)
        :possessor (s38w / 文
            :mod (s38gw / 该)))
    :ARG1 (s38c / 出现-01
        :aspect performance
        :ARG1 (s38f / 脸庞
            :possessor (s38sd / 撒旦魔))
        :place (s38ir / country
            :name (s38irn / name :op1 "伊拉克"))))

# ::snt 39
(s39a / 刊登-01
    :aspect performance
    :ARG0 (s39w / 文
        :mod (s39gw / 该))
    :ARG1 (s39pl / 角
        :mod (s39rb / 右下))
    :ARG2 (s39ph / 照片
        :topic (s39sd / person
            :name (s39sdn / name :op1 "萨达姆")
            :ARG1-of (s39rs / have-org-role-91
                :ARG3 (s39pz / 总统
                    :mod (s39bf / 前)))))
    :manner (s39ts / 特意)
    :temporal (s39tt / 同时))

# ::snt 40
(s40a / and
    :op1 (s40y / 引用-01
        :aspect performance
        :ARG0 (s40n0 / newspaper
            :name (s40nn0 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (s40b / 报导-01
            :aspect performance
            :ARG1 (s40c / 拍-01
                :aspect performance
                :ARG0 (s40n / government-organization
                    :name (s40nn / name :op1 "NASA"))
                :ARG1 (s40ph / 云图
                    :mod (s40wx / 卫星)
                    :topic (s40ea / 地球))
                :ARG2 (s40z / 惊现-01
                    :aspect performance
                    :ARG1 (s40fk / 脸孔
                        :mod (s40ev / 邪恶)
                        :mod (s40sa / 撒旦))
                    :ARG0 s40ph)
                :ARG2 (s40yf / 覆盖-01
                    :aspect performance
                    :ARG0 s40fk
                    :ARG1 (s40hl / 地球
                        :quant (s40hq / 半颗))
                    :mod (s40zz / 整整)))))
    :op2 (s40cc / 吓坏-01
        :aspect performance
        :ARG0 (s40bq / 表情
            :mod (s40lx / 龇牙裂嘴))
        :ARG1 (s40pp / person
            :quant (s40mn / 许多)))
    :op3 (s40gg / but-91
        :ARG1 (s40rr / 认为-01
            :aspect performance
            :ARG0 (s40es / and
                :op1 (s40ex / person
                    :ARG0-of (s40pe / 专家))
                :op2 (s40ob / person
                    :ARG0-of (s40ob2 / 观测员
                        :mod (s40du / 独立))))
            :ARG1 (s40wr / 来临-01
                :aspect performance
                :ARG0 (s40ww / 末日
                    :mod (s40wd / 世界))
                :temporal (s40jk / 即将)
                :mod (s40qq / 强大)))
        :ARG2 (s40ff / 坚称-01
            :aspect performance
            :ARG0 s40n
            :ARG1 (s40pu / 纯属-01
                :aspect state
                :ARG0 (s40cd / 一切)
                :ARG1 (s40cn / 巧合)))))
)

# ::snt 41
(s41a / have-concession-91
    :aspect state
    :ARG1 (s41b / 要求-02
        :aspect performance
        :ARG0 (s41cl / person
            :name (s41cln / name :op1 "柯林顿")
            :ARG1-of (s41rs / have-org-role-91
                :ARG3 (s41pr / 总统
                    :mod (s41bf / 前))))
        :ARG1 (s41fu / 复制-01
            :aspect performance
            :ARG1 (s41ph / 照片)
            :recipient (s41rc / and
                :op1 (s41gp / person
                    :name (s41gpn / name :op1 "葛培理")
                    :ARG0-of (s41pm / 牧师))
                :op2 (s41jp / person
                    :name (s41jpn / name :op1 "若望" :op2 "保禄" :op3 "二世")
                    :ARG1-of (s41jt / have-org-role-91
                        :ARG3 (s41jt2 / 教宗))))
            :mod (s41ju / 等)))
    :ARG2 (s41w / 认为-01
        :aspect performance
        :ARG0 (s41dy / 当局)
        :ARG1 (s41hm / have-mod-91
            :aspect state
            :ARG1 (s41zp / 照片)
            :ARG2 (s41yi / 意义
                :polarity -
                :mod (s41rn / 任何)))))

# ::snt 42
(s42a / and
    :op1 (s42y / 引用-01
        :aspect performance
        :ARG0 (s42n / and
            :op1 (s42n1 / newspaper
                :name (s42nn1 / name :op1 "《" :op2 "人民报" :op3 "》"))
            :op2 (s42n2 / newspaper
                :name (s42nn2 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
            :op3 (s42n3 / 电视
                :mod (s42nn3 / 新唐人)))
        :ARG1 (s42b / 报导-01
            :aspect performance
            :ARG1 (s42d / 发现-01
                :aspect performance
                :ARG0 s42n
                :location (s42sk / 头骨
                    :mod (s42nt / 拿破仑))
                :ARG1 (s42ch / 芯片
                    :ARG1-of (s42ri / 植入-01
                        :aspect performance
                        :ARG0 (s42wj / 外星人))))))
    :op2 (s42ca / have-reason-91
        :aspect state
        :ARG1 (s42ev / 引起-01
            :aspect performance
            :ARG0 s42d
            :ARG1 (s42ts / 轩然大波))
        :ARG2 (s42pu / 达-01
            :aspect state
            :polarity -
            :ARG0 (s42zz / 技术
                :ARG1-of (s42mk / 制造-01
                    :aspect performance
                    :ARG0 (s42mm / 现代人)))
            :ARG1 (s42zd / 芯片))))
    :op3 (s42mo / 可-02
        :aspect state
        :ARG1 (s42lo / 制造-01
            :aspect performance
            :ARG0 s42wj
            :ARG1 s42ch
            :mod (s42kk / 只有))))

# ::snt 43
(s43c / 称-02
    :aspect performance
    :ARG0 (s43a / person
        :name (s43an / name :op1 "弗拉季米尔" :op2 "·" :op3 "阿扎扎")
        :ARG1-of (s43rs / have-org-role-91
            :ARG3 (s43cs / 会长
                :mod (s43ch / 学会
                    :mod (s43ap / 飞碟学)))))
    :ARG1 (s43w / consecutive
        :op1 (s43j / 检查-01
            :aspect performance
            :ARG0 (s43sc / 科学家
                :place (s43fr / country
                    :name (s43frn / name :op1 "法国")))
            :ARG1 (s43rt / 遗骸
                :possessor (s43nn / person
                    :name (s43nnn / name :op1 "拿破仑")))
            :manner (s43sm / 秘密)
            :mod (s43zc / 曾))
        :op2 (s43fx / 发现-01
            :aspect performance
            :ARG0 s43sc
            :ARG1 (s43cp / 芯片
                :mod (s43nk / 神秘)
                :ARG1-of (s43ud / 解释-01
                    :aspect performance
                    :polarity -
                    :mod (s43wf / 无法)))
            :location (s43hd / 头骨
                :possessor s43nn))))

# ::snt 44
(s44a / and
    :op1 (s44y / 引用-01
        :aspect performance
        :ARG0 (s44n / newspaper
            :name (s44nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (s44b / 报导-01
            :aspect performance
            :ARG1 (s44g / 公布-01
                :aspect performance
                :ARG0 (s44ps / person
                    :ARG1-of (s44ps2 / have-org-role-91
                        :ARG3 (s44ps3 / 科学家
                            :place (s44ps4 / country
                                :name (s44ps5 / name :op1 "前苏联")))))
                :ARG1 (s44xn / 消息
                    :mod (s44cj / 惊人)
                    :mod (s44sc / 十分))
                :temporal (s44d / date-entity
                    :year 1987)))))
    :op2 (s44st / 停放-01
        :aspect performance
        :ARG1 (s44wj / 轰炸机
            :quant 1
            :unit (s44jj / 架)
            :mod (s44hv / 重型)
            :mod (s44am / 美国)
            :temporal (s44tp / 时期
                :mod (s44wr / 二战)))
        :ARG2 (s44hk / 火山口
            :location (s44mn / 面
                :mod (s44bb / 背向)
                :part-of (s44mo / 月球)))))

# ::snt 45
(s45a / 得知-01
    :aspect performance
    :ARG0 (s45p / person
        :ARG1-of (s45ps / have-org-role-91
            :ARG3 (s45pd / 科学家
                :place (s45pc / country
                    :name (s45pcn / name :op1 "前苏联")))))
    :ARG1 (s45x / 消息
        :mod (s45tt / 这个))
    :ARG2 (s45ph / 照片
        :quant (s45qq / 一组)
        :ARG1-of (s45fb / 发回-01
            :aspect performance
            :ARG0 (s45sa / 卫星
                :mod (s45ma / 人造)))))

# ::snt 46
(s46a / 显示-01
    :aspect performance
    :ARG0 (s46ph / 照片)
    :ARG1 (s46b / and
        :op1 (s46bu / but-91
            :ARG1 (s46hv / have-91
                :aspect state
                :ARG1 (s46pl / 飞机
                    :mod (s46ar / 这架)
                    :part-of (s46ff / 机身)
                    :part-of (s46ww / 机翼)
                    :ARG1-of (s46sp / 标志
                        :mod (s46ca / 明显)))
                :ARG2 (s46zz / 标志
                    :mod (s46mm / 美国空军)))
            :ARG2 (s46hz / have-mod-91
                :aspect state
                :ARG1 (s46tc / 机体)
                :ARG2 (s46wn / 完好)
                :mod (s46yi / 依然)))
        :op2 (s46hh / 破坏-01
            :aspect performance
            :ARG0 (s46ml / 陨石)
            :ARG1 (s46dd / 地方
                :possessor s46pl
                :mod (s46kk / 有些))
            :mod (s46yy / 已))))

# ::snt 47
(s47a / 令-01
    :aspect performance
    :ARG0 (s47sa / 消失-01
        :aspect performance
        :ARG0 (s47pl / 飞机
            :mod (s47ar / 这架))
        :manner (s47ms / 神秘)
        :source (s47ym / 月球山)
        :temporal (s47dt / date-entity
            :year 1988
            :month 7)
        :mod (s47jr / 竟然))
    :ARG1 (s47kk / 科学家
        :quant (s47mm / 们))
    :ARG2 (s47bb / 大惑不解-00
        :aspect state
        :ARG0 s47kk))

# ::snt 48
(s48a / 引用-01
    :aspect performance
    :ARG0 (s48w / company
        :name (s48wn / name :op1 "环球网"))
    :ARG1 (s48b / 报导-01
        :aspect performance
        :ARG1 (s48c / have-reason-91
            :aspect state
            :ARG1 (s48d / 诅咒-01
                :aspect performance
                :ARG0 (s48dj / 犹太人)
                :ARG1 (s48jf / person
                    :name (s48jfn / name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪")))
            :ARG2 (s48e / 拒绝-01
                :aspect performance
                :ARG0 s48jf
                :ARG1 (s48f / 派发-01
                    :aspect performance
                    :ARG0 s48jf
                    :ARG1 (s48g / 签证)
                    :ARG2 (s48h / 犹太人
                        :quant 500
                        :unit (s48hh / 名)
                        :ARG1-of (s48wd / 送-01
                            :aspect performance
                            :ARG1 (s48i / 死亡集中营
                                :mod (s48nz / 纳粹)))))
                :temporal (s48j / 任-01
                    :aspect performance
                    :ARG0 s48jf
                    :ARG1 (s48k / 大使
                        :place (s48kc / country
                            :name (s48kn / name :op1 "英国")))
                    :temporal (s48t / date-entity
                        :decade 30
                        :century 20)))))))

# ::snt 49
(s49a / 引用-01
    :aspect performance
    :ARG0 (s49x / and
        :op1 (s49n / newspaper
            :name (s49nn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :op2 (s49m / newspaper
            :name (s49mn / name :op1 "《" :op2 "自由" :op3 "时报" :op4 "》")))
    :ARG1 (s49b / 报导-01
        :aspect performance
        :ARG0 (s49wn / newspaper
            :name (s49wnn / name :op1 "世界新闻周报"))
        :ARG1 (s49xb / 下令-01
            :aspect performance
            :ARG0 (s49bl / person
                :name (s49bln / name :op1 "宾拉登"))
            :ARG1 (s49mm / 美女
                :quant 8000
                :ARG1-of (s49hi / 身染
                    :mod (s49aids / 艾滋))
                :ARG1-of (s49qq / 勾引-01
                    :aspect performance
                    :ARG0 s49mm
                    :ARG1 (s49dd / 大兵
                        :mod (s49mg / 美国))
                    :place (s49pl / 夜总会)
                    :purpose (s49pp / 传播-01
                        :aspect performance
                        :ARG0 s49mm
                        :ARG1 (s49cc / 绝症
                            :mod (s49sc / 世纪))
                        :ARG2 s49dd)))
            :purpose (s49ww / 削弱-01
                :aspect performance
                :ARG0 s49mm
                :ARG1 (s49zl / 战力
                    :possessor (s49ml / 军队
                        :mod (s49ml2 / 美军)))))))

# ::snt 50
(s50a / and
    :op1 (s50y / 引用-01
        :aspect performance
        :ARG0 (s50n / newspaper
            :name (s50nn / name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
        :ARG1 (s50b / 报导-01
            :aspect performance
            :ARG1 (s50c / have-reason-91
                :aspect state
                :ARG1 (s50d / 卖-01
                    :aspect performance
                    :ARG0 (s50bu / person
                        :name (s50bun / name :op1 "布什")
                        :ARG1-of (s50tp / have-org-role-91
                            :ARG3 (s50zt / 总统
                                :mod (s50mg / 美国))))
                    :ARG1 (s50hw / 夏威夷)
                    :ARG2 (s50jp / country
                        :name (s50jpn / name :op1 "日本"))
                    :purpose (s50rd / 还债-01
                        :aspect performance
                        :ARG0 (s50cb / country
                            :name (s50cbn / name :op1 "美国"))))
                :ARG2 (s50dz / 庞大
                    :mod (s50gz / 国债
                        :mod (s50sz / 美国)))))
        )
    :op2 (s50zz / 置于-01
        :aspect performance
        :ARG1 (s50xw / 新闻)
        :ARG2 (s50tt / 头版
            :possessor (s50bb / 报
                :mod (s50ga / 该)))
        :mod (s50jj / 并))
    :op3 (s50gg / 跟进-01
        :aspect performance
        :ARG0 (s50mm / 媒体
            :mod (s50wm / 网络)
            :quant (s50xx / 许多))
        :ARG1 s50b))

# ::snt 51
(s51a / and
    :op1 (s51y / 引用-01
        :aspect performance
        :ARG0 (s51n / and
            :op1 (s51n1 / company
                :name (s51nn1 / name :op1 "新华网"))
            :op2 (s51n2 / newspaper
                :name (s51nn2 / name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》"))
            :op3 (s51n3 / company
                :name (s51nn3 / name :op1 "中央" :op2 "电视台" :op3 "网站")))
        :ARG1 (s51b / 报导-01
            :aspect performance
            :ARG1 (s51xs / 形容-01
                :aspect performance
                :ARG1 (s51dp / 开除-01
                    :aspect performance
                    :ARG0 (s51gf / 官员
                        :mod (s51an / 安全)
                        :place (s51bg / 白宫
                            :mod (s51bl / 美国)))
                    :ARG1 (s51sz / person
                        :ARG0-of (s51sx / 实习-00)
                        :mod (s51yo / 年轻)
                        :mod (s51nv / 女))
                    :reason (s51xc / have-reason-91
                        :aspect state
                        :ARG1 s51dp
                        :ARG2 (s51jr / 进入-01
                            :aspect performance
                            :ARG0 s51sz
                            :ARG1 s51bg
                            :purpose (s51ym / 引诱-01
                                :aspect performance
                                :ARG0 s51sz
                                :ARG1 (s51bu / person
                                    :name (s51bun / name :op1 "布什")
                                    :ARG1-of (s51bt / have-org-role-91
                                        :ARG3 (s51zt / 总统))))))))))
    :op2 (s51kz / 可-02
        :aspect state
        :ARG1 (s51id / identity-91
            :aspect state
            :ARG1 (s51op / 操作者
                :location (s51mu / 幕后))
            :ARG2 (s51dm / party
                :name (s51dmn / name :op1 "美国" :op2 "民主党"))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s4s)
        (document-creation-time :before s3h)
        (document-creation-time :before s6d)
        (s6d :overlap s6c)
        (document-creation-time :before s9p)
        (s9p :overlap s9d)
        (document-creation-time :before s10d)
        (s10d :overlap s10j)
        (document-creation-time :before s11d)
        (s11d :overlap s11t)
        (document-creation-time :before s27d)
        (s27d :overlap s27c)
        (document-creation-time :before s28d)
        (s28d :overlap s28c)
        (document-creation-time :before s33t)
        (s33t :overlap s33c)
        (document-creation-time :before s34y)
        (s34y :overlap s34b)
        (document-creation-time :before s35f)
        (s36f :after s34b)
        (document-creation-time :before s47dt)
        (s47dt :overlap s47sa)
        (document-creation-time :before s48j)
        (s48j :overlap s48e)
        (document-creation-time :before s44d)
        (s44d :overlap s44g)
        (s36d :overlap s36g)
        (document-creation-time :before s36d))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1f)
        (author :full-affirmative s1b)
        (author :full-affirmative s1t)
        (author :full-affirmative s1h)
        (author :full-affirmative s2z)
        (author :full-negative s2c)
        (author :full-affirmative s3h)
        (author :full-affirmative s4s)
        (author :full-affirmative s4c)
        (author :full-affirmative s4f)
        (author :full-affirmative s5c)
        (author :full-affirmative s5dg)
        (author :full-affirmative s6c)
        (author :full-affirmative s7r)
        (author :full-affirmative s7c)
        (author :full-affirmative s7y)
        (author :full-affirmative s7rr)
        (author :full-negative s7fh)
        (author :full-affirmative s7g)
        (author :full-affirmative s8c)
        (author :full-affirmative s8p)
        (author :full-affirmative s9d)
        (author :full-affirmative s9f)
        (author :full-affirmative s10j)
        (author :full-affirmative s10f)
        (author :full-affirmative s11t)
        (author :full-affirmative s11fa)
        (author :full-affirmative s11c)
        (author :full-affirmative s11sc)
        (author :full-affirmative s12y)
        (author :full-affirmative s12x)
        (author :full-affirmative s12m)
        (author :full-affirmative s13h)
        (author :full-affirmative s13b)
        (author :full-affirmative s13cr)
        (author :full-affirmative s13cc)
        (author :neutral-affirmative s14s)
        (author :full-affirmative s14dg)
        (author :full-affirmative s15z)
        (author :full-affirmative s15h)
        (author :full-affirmative s15lx)
        (author :full-affirmative s16b)
        (author :full-affirmative s16sp)
        (author :full-affirmative s16cc)
        (author :full-affirmative s16zy)
        (author :full-affirmative s16zy2)
        (author :full-affirmative s16bk)
        (author :full-affirmative s17y)
        (author :full-affirmative s17zz)
        (author :full-affirmative s17hu)
        (author :full-affirmative s18a)
        (author :full-affirmative s18fu)
        (author :full-affirmative s18rr)
        (author :full-affirmative s19b)
        (author :full-affirmative s19xb)
        (author :full-affirmative s19sa)
        (author :full-affirmative s20a)
        (author :full-affirmative s20id)
        (author :full-affirmative s21a)
        (author :full-affirmative s21b)
        (author :full-affirmative s22a)
        (author :full-affirmative s22b)
        (author :full-affirmative s22z)
        (author :full-affirmative s23a)
        (author :full-affirmative s23v)
        (author :full-affirmative s25t)
        (author :full-affirmative s25mm)
        (author :full-affirmative s26r)
        (author :full-affirmative s26wn)
        (author :full-affirmative s26b)
        (author :full-affirmative s27c)
        (author :full-affirmative s28c)
        (author :full-affirmative s28j)
        (author :full-affirmative s29r)
        (author :full-affirmative s29dc)
        (author :full-affirmative s30i)
        (author :full-affirmative s31b)
        (author :full-affirmative s31hu)
        (author :full-affirmative s32h)
        (author :full-affirmative s32lp)
        (author :full-affirmative s32pw)
        (author :full-affirmative s33c)
        (author :full-affirmative s34q)
        (author :full-affirmative s34c)
        (author :full-affirmative s35i)
        (author :full-affirmative s35sh)
        (author :full-affirmative s35yi)
        (author :full-affirmative s35rq)
        (author :full-affirmative s36y)
        (author :full-affirmative s36sc)
        (author :full-affirmative s36g)
        (author :full-affirmative s37y)
        (author :full-affirmative s37ax)
        (author :full-affirmative s38a)
        (author :full-affirmative s39a)
        (author :full-affirmative s40y)
        (author :full-affirmative s40cc)
        (author :full-affirmative s41a)
        (author :full-affirmative s41b)
        (author :full-affirmative s41w)
        (author :full-affirmative s42y)
        (author :neutral-affirmative s42mo)
        (author :full-affirmative s43c)
        (author :full-affirmative s43j)
        (author :full-affirmative s44y)
        (author :full-affirmative s44g)
        (author :full-affirmative s45a)
        (author :full-affirmative s46a)
        (author :full-affirmative s47a)
        (author :full-affirmative s47sa)
        (author :full-affirmative s48a)
        (author :full-affirmative s49a)
        (author :full-affirmative s50y)
        (author :full-affirmative s50b)
        (author :full-affirmative s50c)
        (author :full-affirmative s51y)
        (author :full-affirmative s51xs)
        (author :neutral-affirmative s51kz))
    :coref ((s1w :same-entity s3p)
        (s3p :same-entity s4w)
        (s4w :same-entity s5p)
        (s5p :same-entity s6n)
        (s6n :same-entity s7nw)
        (s7nw :same-entity s8k)
        (s8k :same-entity s9n)
        (s9n :same-entity s10n)
        (s10n :same-entity s11np)
        (s11np :same-entity s12nw)
        (s12nw :same-entity s16p)
        (s16p :same-entity s17zw)
        (s17zw :same-entity s18p)
        (s18p :same-entity s20p)
        (s20p :same-entity s22p)
        (s15cl :same-entity s16cl)
        (s16cl :same-entity s35cl)
        (s16bu :same-entity s50bu)
        (s50bu :same-entity s51bu)
        (s19bl :same-entity s49bl)
        (s34na :same-entity s35n)
        (s35n :same-entity s40n))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1n / newspaper
        :name (s1n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG2 (s1x / 小报
        :mod (s1x2 / 超市)
        :place (s1c / country
            :name (s1n3 / name
                :op1 "美国"))
        :ARG1-of (s1x3 / 发行-01
            :ARG1-of (s1x4 / 停止-01
                :mod (s1x6 / 已经)
                :aspect state)
            :aspect habitual)
        :quant 1
        :unit (s1x5 / 份)
        :ARG1-of (s1x7 / 闻名-01
            :reason (s1x8 / 报导-01
                :ARG0 s1x
                :ARG1 (s1a / and
                    :op1 (s1a2 / and
                        :op1 (s1x9 / 奇闻)
                        :op2 (s1x10 / 轶事))
                    :op2 (s1x11 / 传奇
                        :mod (s1x13 / 都会))
                    :op3 (s1x12 / 新闻
                        :mod (s1x14 / 恶搞)))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 综合-01
        :ARG0 (s2x2 / 周报
            :mod (s2x3 / 该))
        :ARG1 (s2a2 / and
            :op1 (s2x4 / 新闻
                :mod (s2x6 / 各式各样)
                :mod (s2x7 / 奇怪))
            :op2 (s2x5 / 专栏
                :mod s2x6
                :mod s2x7))
        :aspect habitual)
    :op2 (s2x8 / 经-01
        :ARG0 (s2x9 / 内容
            :quant (s2x10 / 许多)
            :mod (s2x11 / 其中))
        :ARG1 (s2x12 / 程序
            :ARG0-of (s2i2 / identity-91
                :ARG1 (s2x13 / 查证-01
                    :ARG1 (s2x14 / 新闻)
                    :aspect process))
            :mod (s2x15 / 一般))
        :mod (s2x16 / 都)
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 拥有-01
    :ARG0 (s3x2 / 周报
        :mod (s3x3 / 该))
    :ARG1 (s3x4 / 节目
        :medium (s3x5 / 电视)
        :ARG0-of (s3x6 / 属-02
            :ARG1 s3x2
            :aspect state)
        :quant 1
        :unit (s3x7 / 个))
    :mod (s3x8 / 也)
    :temporal (s3x9 / 曾经)
    :duration (s3x10 / 短暂)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 停刊-01
        :ARG0 (s4x5 / 纸本
            :part-of (s4n / newspaper
                :name (s4n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :temporal (s4x3 / 目前)
        :mod (s4x4 / 已经)
        :aspect performance)
    :ARG2 (s4x2 / 继续-01
        :ARG1 (s4x6 / 发行-01
            :ARG1 (s4x7 / 网络版)
            :aspect habitual)
        :mod (s4x8 / 仍)
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5x / 称为-01
    :ARG1 (s5x2 / 周报
        :mod (s5x3 / 该))
    :ARG2 (s5x4 / 报纸
        :ARG1-of (s5h / have-degree-91
            :ARG2 (s5x5 / 富-01
                :ARG1 (s5x6 / 创意)
                :aspect state)
            :ARG3 (s5x7 / 最))
        :temporal (s5x8 / 上
            :op1 (s5x9 / 历史
                :place (s5c / country
                    :name (s5n / name
                        :op1 "美国")))))
    :reason (s5x10 / 内容
        :possessor s5x2
        :mod (s5x11 / 荒诞不经))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6x / 创刊-01
    :ARG0 (s6n / newspaper
        :name (s6n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :temporal (s6d / date-entity
        :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7h / have-reason-91
    :ARG1 (s7h2 / have-purpose-91
        :ARG1 (s7x13 / 创立-01
            :ARG0 (s7i3 / individual-person
                :name (s7n5 / name
                    :op1 "格内洛索"
                    :op2 "·"
                    :op3 "波普")
                :ARG1-of (s7h3 / have-org-role-91
                    :ARG3 (s7x22 / 人
                        :ARG0-of (s7x23 / 创始-00
                            :aspect performance))))
            :ARG1 (s7x14 / 版面
                :mod (s7x15 / 黑白)
                :part-of (s7n3 / newspaper
                    :name (s7n4 / name
                        :op1 "《"
                        :op2 "世界"
                        :op3 "新闻"
                        :op4 "周报"
                        :op5 "》"))
                :ARG0-of (s7x17 / 容纳-01
                    :ARG1 (s7x18 / 文章
                        :mod (s7x19 / 那些)
                        :ARG0-of (s7x20 / 符合-01
                            :ARG1 (s7x21 / 标准
                                :possessor s7n)
                            :aspect state
                            :polarity -))
                    :aspect process))
            :aspect performance)
        :ARG2 (s7x8 / 运用-01
            :ARG1 (s7x10 / 印刷机
                :mod (s7x11 / 黑白)
                :ARG1-of (s7x12 / 遗留-01
                    :aspect performance))
            :manner (s7x9 / 充分)
            :aspect activity)
        :aspect state)
    :ARG2 (s7x / 改为-01
        :ARG1 (s7x4 / 版面
            :part-of (s7n / newspaper
                :name (s7n2 / name
                    :op1 "《"
                    :op2 "国家"
                    :op3 "询问"
                    :op4 "报"
                    :op5 "》")
                :ARG1-of (s7i2 / identity-91
                    :ARG2 (s7x5 / 小报
                        :mod (s7x6 / 旗下)
                        :mod (s7x7 / 八卦))))
            :mod (s7x16 / 黑白))
        :ARG2 (s7x2 / 版面
            :mod (s7x3 / 彩色))
        :aspect performance)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 成-01
    :ARG0 (s8x2 / 印刷-01
        :manner (s8x3 / 黑白)
        :aspect habitual)
    :ARG1 (s8x4 / 特色
        :possessor (s8x5 / 刊
            :mod (s8x6 / 该)))
    :mod (s8x7 / 也)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 达到-01
    :ARG0 (s9x2 / 量
        :quant-of (s9x3 / 发行-01
            :ARG1 (s9n / newspaper
                :name (s9n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1-of (s9h / have-quant-91
            :ARG2 1200000
            :unit (s9x4 / 份)))
    :temporal (s9d / date-entity
        :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 跌-01
    :ARG0 (s10x2 / 量
        :quant-of (s10x3 / 发行-01
            :ARG1 (s10x4 / 刊
                :mod (s10x5 / 该)))
        :ARG1-of (s10h / have-quant-91
            :ARG2 83000
            :unit (s10x7 / 份)))
    :temporal (s10d / date-entity
        :year 2007)
    :mod (s10x6 / 已经)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11x / 停止-01
        :ARG0 (s11c / company
            :name (s11n / name
                :op1 "美国"
                :op2 "媒体"
                :op3 "公司")
            :ARG1-of (s11i2 / identity-91
                :ARG2 (s11x6 / 公司
                    :mod (s11x7 / 母))))
        :ARG1 (s11x8 / 发行-01
            :ARG0 s11c
            :ARG1 (s11n2 / newspaper
                :name (s11n3 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :aspect process)
        :temporal (s11d / date-entity
            :year 2007
            :month 7)
        :aspect performance)
    :ARG2 (s11x2 / 继续-01
        :ARG0 (s11x4 / 网络版
            :part-of (s11x5 / 周报))
        :ARG1 (s11x3 / 生存-01
            :ARG0 s11x4
            :aspect state)
        :temporal s11d
        :aspect activity))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12x / 宣称-01
            :ARG0 (s12n / newspaper
                :name (s12n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :ARG1 (s12h / have-mod-91
                :ARG1 (s12x4 / 报导-01
                    :aspect habitual)
                :ARG2 (s12x3 / 真实)
                :mod (s12x2 / 都)
                :aspect state
                :quote s12x)
            :aspect performance)
        :op2 (s12i3 / identity-91
            :ARG1 (s12x5 / 标语
                :possessor s12n)
            :ARG2 (s12x6 / 报导-01
                :ARG0 s12n
                :ARG1 (s12x8 / 事实)
                :mod (s12x7 / 只)
                :aspect habitual
                :quote s12i3)
            :aspect state))
    :ARG2 (s12i2 / identity-91
        :ARG1 (s12x9 / 目的
            :purpose-of (s12x10 / 报导-01
                :mod (s12x11 / 大部分)
                :aspect habitual))
        :ARG2 (s12x12 / 博君一笑)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x2 / 报导-01
        :ARG0 (s13p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s13x4 / 题材
            :example (s13a2 / and
                :op1 (s13x5 / 外星人)
                :op2 (s13x6 / 航天员
                    :mod (s13x11 / 古代))
                :op3 (s13x7 / 旅行
                    :mod (s13x12 / 时间))
                :op4 (s13x8 / 大脚)
                :op5 (s13x9 / 欧帕兹)
                :op6 (s13x10 / 等)))
        :frequency (s13x3 / 经常)
        :aspect habitual)
    :op2 (s13x / 创造-01
        :ARG0 s13p
        :ARG1 (s13x13 / 人物
            :mod (s13x14 / 虚拟)
            :quant (s13x15 / 一些)
            :ARG0-of (s13x16 / 出现-01
                :ARG1 (s13x18 / 中
                    :op1 (s13x19 / 新闻
                        :possessor s13p))
                :frequency (s13x17 / 重复)
                :aspect habitual)
            :example (s13a3 / and
                :op1 (s13i2 / individual-person
                    :name (s13n / name
                        :op1 "蝙蝠"
                        :op2 "男孩"))
                :op2 (s13i3 / individual-person
                    :name (s13n2 / name
                        :op1 "外星人"
                        :op2 "P"
                        :op3 "'"
                        :op4 "Lod"))
                :op3 (s13x20 / 等)))
        :aspect performance
        :mod (s13x21 / 甚至)))

# ::snt 14
# sentence level graph:
(s14x / 算是-01
    :ARG0 (s14i2 / implicit-argument
        :ARG1-of (s14h / have-degree-91
            :ARG1 (s14x3 / 大)
            :ARG2 (s14x4 / 最)
            :ARG5 (s14x5 / 其中))
        :unit (s14x2 / 宗))
    :ARG1 (s14x6 / 活动-01
        :ARG0 (s14x7 / 外星人)
        :place (s14p / planet
            :name (s14n / name
                :op1 "地球"))
        :aspect activity)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15x / 指-02
    :ARG1 (s15c / consecutive
        :op1 (s15x3 / 有-03
            :ARG0 (s15a / and
                :op1 (s15i2 / individual-person
                    :name (s15n / name
                        :op1 "希拉里"
                        :op2 "·"
                        :op3 "克林顿")
                    :ARG1-of (s15h / have-rel-role-91
                        :ARG3 (s15x6 / 第一夫人
                            :mod (s15x7 / 前)
                            :place (s15c2 / country
                                :name (s15n2 / name
                                    :op1 "美国")))))
                :op2 (s15x11 / 外星人
                    :name (s15n4 / name
                        :op1 "P"
                        :op2 "'"
                        :op3 "Lod")))
            :ARG1 (s15x4 / 关系
                :mod (s15x5 / 暧昧))
            :aspect state
            :quote s15x)
        :op2 (s15x2 / 领养-00
            :ARG0 s15i2
            :ARG1 (s15x9 / 宝宝
                :mod (s15x10 / 外星))
            :aspect performance
            :quote s15x))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 报导-01
        :ARG0 (s16x4 / 刊
            :mod (s16x5 / 该))
        :ARG1 (s16x6 / 支持-01
            :ARG0 (s16x7 / 外星人)
            :ARG1 (s16x8 / 当-02
                :ARG0 (s16i2 / individual-person
                    :name (s16n / name
                        :op1 "布什"))
                :ARG1 (s16x9 / 总统))
            :aspect state)
        :quote s16x
        :temporal (s16e / event
            :name (s16n3 / name
                :op1 "2000"
                :op2 "年"
                :op3 "总统大选"))
        :aspect performance)
    :op2 (s16x2 / 注销-00
        :ARG0 s16x4
        :ARG1 (s16x10 / 照片
            :ARG1-of (s16x11 / 合成-01
                :aspect performance)
            :mod (s16x12 / 握手-01
                :ARG0 (s16x13 / 双方)
                :aspect process))
        :aspect performance)
    :op3 (s16x3 / 指-02
        :ARG0 s16x4
        :ARG1 (s16x14 / 当选-01
            :ARG0 (s16i3 / individual-person
                :name (s16n2 / name
                    :op1 "柯林顿"))
            :reason (s16x15 / 背书-00
                :ARG0 (s16x16 / 外星人)
                :aspect performance
                :quote s16x3)
            :temporal (s16d / date-entity
                :year 1992)
            :aspect performance
            :quote s16x3)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17x / 荒唐-01
        :ARG0 (s17x3 / 内容
            :part-of (s17x4 / 周报))
        :aspect state)
    :ARG2 (s17x2 / 有-06
        :ARG0 (s17x5 / 编辑
            :possessor s17x4)
        :ARG1 (s17x6 / 能力
            :ARG1-of (s17i2 / identity-91
                :ARG2 (s17x7 / 点出-01
                    :ARG0 s17x5
                    :ARG1 (s17a / and
                        :op1 (s17x8 / 荒谬-01
                            :ARG0 (s17x10 / 新闻
                                :ARG0-of (s17x11 / 真实-01
                                    :aspect state))
                            :aspect state)
                        :op2 (s17x9 / 可笑-01
                            :ARG0 s17x10
                            :aspect state))
                    :place (s17x12 / 标题)
                    :aspect habitual)
                :aspect state))
        :aspect state))

# ::snt 18
# sentence level graph:
(s18h / have-example-91
    :ARG1 (s18i2 / implicit-predicate)
    :ARG2 (s18x / 刊登-01
        :ARG0 (s18t / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s18x2 / 位置
            :ARG0-of (s18x3 / 显著-01
                :aspect state))
        :ARG2 (s18p / publication
            :name (s18n / name
                :op1 "「"
                :op2 "苏联"
                :op3 "复制"
                :op4 "一万个"
                :op5 "希特勒"
                :op6 "」")
            :unit (s18x4 / 篇)
            :quant 1)
        :temporal (s18x5 / 争论-01
            :ARG0 (s18x6 / 世界
                :mod (s18x7 / 全))
            :ARG1 (s18x8 / 问题
                :mod (s18x9 / 道德)
                :topic (s18x10 / 人
                    :ARG1-of (s18x11 / 复制-01
                        :aspect process)))
            :aspect activity)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19x / 报导-01
        :ARG0 (s19p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s19p2 / publication
            :name (s19n / name
                :op1 "「"
                :op2 "美国"
                :op3 "买通"
                :op4 "外星人"
                :op5 "去"
                :op6 "追杀"
                :op7 "宾拉登"
                :op8 "」")
            :unit (s19x7 / 篇)
            :quant 1)
        :mod (s19x3 / 也
            :unit (s19x4 / 篇)
            :quant 1)
        :aspect performance)
    :ARG2 (s19x2 / 讽刺-01
        :ARG0 s19p
        :ARG1 (s19x5 / 政策
            :topic (s19x6 / 外交)
            :possessor (s19c / country
                :name (s19n2 / name
                    :op1 "美国")))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20x / 贴到-01
    :ARG0 (s20x2 / 者
        :ARG0-of (s20x3 / 好事-00
            :aspect state))
    :ARG1 (s20x4 / 墙上
        :place-of (s20x5 / 记者团
            :place (s20b / building
                :name (s20n / name
                    :op1 "美国"
                    :op2 "参议院"))))
    :ARG2 (s20x6 / 新闻
        :unit (s20x7 / 篇)
        :quant 1
        :part-of (s20x8 / 刊
            :mod (s20x9 / 该))
        :ARG1-of (s20i2 / identity-91
            :ARG2 (s20p / publication
                :name (s20n2 / name
                    :op1 "「"
                    :op2 "12"
                    :op3 "位"
                    :op4 "美国"
                    :op5 "参议员"
                    :op6 "是"
                    :op7 "外星人"
                    :op8 "！"
                    :op9 "」"))
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 批评-01
        :ARG0 (s21x3 / 记者
            :quant (s21x4 / 某些))
        :manner (s21x5 / 开玩笑-01
            :ARG0 s21x3
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 道-01
        :ARG0 s21x3
        :ARG1 (s21x6 / 算-02
            :ARG0 (s21x7 / 新闻
                :mod (s21x8 / 该))
            :ARG1 (s21x9 / 外星人
                :place (s21g / government-organization
                    :name (s21n / name
                        :op1 "参议院"))
                :ARG0-of (s21x10 / 少-01
                    :ARG2 (s21o / or
                        :op1 3
                        :op2 4)
                    :mod (s21x12 / 至少)
                    :aspect state)
                :unit (s21x11 / 个))
            :aspect performance)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22h / have-temporal-91
    :ARG1 (s22x / 坚持-01
        :ARG0 (s22n2 / newspaper
            :name (s22n / name
                :op1 "《"
                :op2 "世界"
                :op3 "新闻"
                :op4 "周报"
                :op5 "》")
            :mod (s22x3 / 只有))
        :ARG1 (s22x2 / 报导-01
            :ARG1 (s22x4 / 事件
                :ARG1-of (s22x5 / 忽略-01
                    :ARG0 (s22x6 / 媒体
                        :mod (s22x7 / 主流))
                    :aspect performance)
                :mod (s22x8 / 怪异)
                :topic (s22x9 / 新闻))
            :aspect habitual)
        :aspect state)
    :ARG2 (s22x11 / 转向-01
        :ARG0 (s22x16 / 小报
            :topic (s22x17 / 八卦)
            :mod (s22x18 / 其他)
            :manner (s22x19 / 纷纷))
        :ARG2 (s22x12 / 报导-01
            :ARG1 (s22a / and
                :op1 (s22x13 / 隐私
                    :possessor (s22x15 / 名人))
                :op2 (s22x14 / 八卦))
            :aspect habitual)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 言-02
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "马克"
            :op2 "·"
            :op3 "米勒")
        :ARG0-of (s23i3 / implicit-predicate
            :ARG1 (s23x5 / 新闻
                :part-of (s23x6 / 刊
                    :mod (s23x7 / 该))
                :quant (s23x8 / 数
                    :op1 100)
                :unit (s23x9 / 篇)
                :mod (s23x10 / 其中))))
    :ARG1 (s23x2 / 虚构-01
        :ARG1 (s23x3 / 新闻
            :mod (s23x4 / 这些)
            :refer-number plural)
        :aspect state
        :mod (s23p / percentage-entity
            :value 100))
    :aspect state)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24h / have-mod-91
        :ARG1 (s24x / 内容)
        :ARG2 (s24x2 / 荒诞不经)
        :aspect state)
    :ARG2 (s24x3 / 遵循-01
        :ARG0 (s24x4 / 内容
            :part-of (s24x5 / 新闻
                :part-of (s24n2 / newspaper
                    :name (s24n / name
                        :op1 "世界"
                        :op2 "新闻"
                        :op3 "周报"))))
        :ARG1 (s24x7 / 格式
            :manner-of (s24x8 / 报导-01
                :ARG1 (s24x9 / 新闻)
                :aspect process)
            :ARG0-of (s24x10 / 有-03
                :ARG0-of (s24x11 / 用语
                    :ARG0-of (s24x12 / 常见-01
                        :aspect state)
                    :topic (s24x13 / 新闻)
                    :example (s24a / and
                        :op1 (s24x14 / 日期
                            :temporal-of (s24x15 / 报导-01
                                :aspect process))
                        :op2 (s24x16 / 来源
                            :source-of (s24x17 / 新闻))
                        :op3 (s24x18 / 说法
                            :source (s24x19 / 专家))))
                :aspect state))
        :manner (s24x6 / 严格)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 告诉-01
    :ARG0 (s25x29 / 编辑
        :ARG3-of (s25h2 / have-org-role-91
            :ARG2 (s25x3 / 刊
                :mod (s25x4 / 该))))
    :ARG1 (s25h / have-reason-91
        :ARG1 (s25x5 / 必须-01
            :ARG0 (s25x6 / 新闻
                :ARG1-of (s25x7 / 写-01
                    :ARG0 s25i3
                    :aspect habitual))
            :ARG1 (s25x8 / 看-05
                :ARG0 (s25x18 / 有-04
                    :ARG1 (s25x19 / 事
                        :mod (s25x20 / 这么)
                        :unit (s25x28 / 回)
                        :quant 1)
                    :aspect state)
                :manner (s25x9 / 表面上)
                :aspect state)
            :aspect state)
        :ARG2 (s25x10 / 必须-01
            :ARG1 (s25x11 / 满足-01
                :ARG2 (s25a / and
                    :op1 (s25x13 / 者
                        :ARG0-of (s25x14 / 读-01
                            :manner (s25x15 / 认真)
                            :aspect habitual)
                        :mod (s25x27 / 一半))
                    :op2 (s25x16 / 者
                        :ARG0-of (s25x17 / 读-01
                            :aspect habitual)
                        :ARG0-of (s25x21 / 看-10
                            :ARG1 (s25x22 / 新闻
                                :mod (s25x25 / 这些)
                                :refer-number plural)
                            :ARG2 (s25x23 / 笑话)
                            :manner (s25x24 / 纯粹)
                            :aspect habitual)
                        :mod (s25x26 / 另一半)))
                :temporal (s25x12 / 同时)
                :aspect state)
            :aspect state)
        :aspect state)
    :ARG2 (s25i3 / individual-person
        :name (s25n / name
            :op1 "米勒"))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 回忆-01
        :ARG0 (s26x2 / 编辑
            :unit (s26x3 / 位)
            :quant 1)
        :ARG1 (s26x5 / 新闻
            :quant 1
            :unit (s26x6 / 个)
            :ARG1-of (s26i2 / identity-91
                :ARG2 (s26h / have-reason-91
                    :ARG1 (s26h2 / have-reason-91
                        :ARG1 (s26x22 / 追-01
                            :ARG0 (s26i3 / individual-person
                                :refer-person 3rd
                                :refer-number singular)
                            :ARG1 (s26x28 / 侏儒)
                            :aspect endeavor
                            :manner (s26x21 / 拿-03
                                :ARG0 s26i3
                                :ARG1 (s26x24 / 斧头)
                                :aspect performance
                                :quote s26x7)
                            :purpose (s26x23 / 跑-01
                                :ARG0 s26i3
                                :aspect endeavor
                                :quote s26x7)
                            :quote s26x7)
                        :ARG2 (s26x18 / 饿-01
                            :ARG0 s26i3
                            :ARG2-of (s26h3 / have-degree-91
                                :ARG3 (s26x19 / 太))
                            :reason (s26x20 / 节食-01
                                :ARG0 s26i3
                                :aspect state
                                :quote s26x7)
                            :aspect state
                            :quote s26x7))
                    :ARG2 (s26x8 / 看成-01
                        :ARG0 s26i3
                        :ARG1 s26x28
                        :ARG2 (s26x26 / 鸡)
                        :aspect state
                        :quote s26x7))))
        :manner (s26x4 / 曾
            :ARG1-of (s26x7 / 写-01
                :ARG0 s26x2
                :aspect performance))
        :temporal (s26x13 / 受访-01
            :ARG0 s26x2
            :aspect performance)
        :aspect performance)
    :op2 (s26b / but-91
        :ARG1 (s26x9 / 虚构-01
            :ARG1 s26x5
            :mod (s26x12 / 完全)
            :aspect performance)
        :ARG2 (s26x10 / 必须-01
            :ARG0 (s26x11 / 写成-01
                :ARG0 s26x2
                :ARG1 (s26x14 / 有-04
                    :ARG1 (s26x15 / 事
                        :mod (s26x16 / 那么)
                        :unit (s26x17 / 回))
                    :aspect state
                    :mod (s26x27 / 似乎))
                :aspect performance)
            :aspect state)))

# ::snt 27
# sentence level graph:
(s27x / 怀疑-01
    :ARG0 (s27n2 / newspaper
        :name (s27n / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG1 (s27x2 / 真实性
        :possessor (s27x3 / 报导-01
            :ARG0 s27n2
            :aspect habitual))
    :manner (s27x4 / 公开)
    :temporal (s27x5 / 以前
        :op1 (s27d / date-entity
            :year 2004))
    :temporal (s27x6 / 从)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28x / 开始-01
    :ARG0 (s28x2 / 刊
        :mod (s28x3 / 该))
    :ARG1 (s28x4 / 加注-00
        :ARG1 (s28x5 / 警语
            :ARG1-of (s28i2 / identity-91
                :ARG1-of (s28x6 / 抛开-01
                    :ARG0 (s28x7 / 者
                        :ARG0-of (s28x8 / 读-01))
                    :ARG1 (s28x9 / 信任-01
                        :ARG0 s28x7
                        :polarity -
                        :aspect process)
                    :temporal (s28x10 / 暂时)
                    :reason (s28x11 / 娱乐)
                    :aspect process
                    :mode imperative)))
        :aspect habitual)
    :temporal (s28x12 / 开始
        :op1 (s28d / date-entity
            :year 2004))
    :aspect activity)

# ::snt 29
# sentence level graph:
(s29h / have-reason-91
    :ARG1 (s29c / consecutive
        :op1 (s29x7 / 导致-01
            :ARG1 (s29a / and
                :op1 (s29x10 / 引用-01
                    :ARG0 (s29x12 / 媒体
                        :medium (s29x13 / 中文))
                    :ARG1 (s29x2 / 新闻)
                    :mod (s29x14 / 不明就里)
                    :aspect performance)
                :op2 (s29x11 / 报导-01
                    :ARG0 s29x12
                    :ARG1 s29x2
                    :mod s29x14
                    :aspect performance))
            :frequency (s29x9 / 有时)
            :aspect performance)
        :op2 (s29x8 / 成为-01
            :ARG0 (s29x17 / 报导-01
                :mod (s29x18 / 假)
                :topic (s29x19 / 飞碟
                    :possessor (s29x20 / 外星人))
                :mod (s29x21 / 特别))
            :ARG1 (s29x15 / 谣言
                :place (s29x16 / 网络))
            :aspect performance))
    :ARG2 (s29x3 / 有-04
        :ARG0 (s29x22 / 新闻
            :part (s29n / newspaper
                :name (s29n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1 (s29x4 / 事
            :unit (s29x5 / 回)
            :mod (s29x6 / 这么))
        :aspect state
        :manner (s29x / 看-05
            :ARG0 s29x22
            :aspect state)))

# ::snt 30
# sentence level graph:
(s30x / 著名-01
    :ARG0 (s30x2 / 新闻
        :ARG1-of (s30i2 / identity-91
            :ARG2 (s30x3 / 怀孕-01
                :ARG0 (s30x4 / 木乃伊)
                :aspect process)))
    :mod (s30x5 / 其中)
    :ARG2-of (s30h / have-degree-91
        :ARG3 (s30x6 / 最))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31x / 表示-01
    :ARG0 (s31x2 / 新闻
        :mod (s31x3 / 该))
    :ARG1 (s31c / consecutive
        :op1 (s31x4 / 响应-01
            :ARG0 (s31x6 / 木乃伊
                :unit (s31x7 / 个)
                :quant 1
                :ARG1-of (s31x8 / 出土-01
                    :aspect performance))
            :ARG1 (s31x9 / 呼唤-01
                :topic (s31x10 / 爱)
                :possessor (s31x11 / 人
                    :ARG0-of (s31x12 / 看守-01
                        :ARG1 (s31x13 / 博物馆)
                        :aspect habitual))
                :aspect performance
                :quote s31x)
            :aspect performance
            :quote s31x)
        :op2 (s31x5 / 怀-02
            :ARG0 s31x6
            :ARG1 (s31x15 / 孩子
                :possessor s31x11)
            :mod (s31x14 / 甚至)
            :aspect performance
            :quote s31x))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 历经-01
        :ARG0 (s32x4 / 新闻
            :mod (s32x5 / 此))
        :ARG1 (s32a2 / and
            :op1 (s32x6 / 报导-01
                :ARG0 (s32n / newspaper
                    :name (s32n2 / name
                        :op1 "《"
                        :op2 "文汇报"
                        :op3 "》")
                    :place (s32c / city
                        :name (s32n3 / name
                            :op1 "香港")))
                :aspect performance)
            :op2 (s32x7 / 报导-01
                :ARG0 (s32n6 / newspaper
                    :name (s32n4 / name
                        :op1 "新浪网")
                    :place (s32c2 / country
                        :name (s32n5 / name
                            :op1 "中国")))
                :aspect performance)
            :op3 (s32x8 / 转寄-00
                :ARG1 (s32x9 / 信件
                    :quant (s32x10 / 大量))
                :aspect performance))
        :aspect performance)
    :op2 (s32x2 / 流传-01
        :ARG0 s32x4
        :degree intensifier
        :aspect state)
    :op3 (s32x3 / 评为-01
        :ARG1 s32x4
        :ARG2 (s32t / thing
            :ARG1-of (s32i2 / include-91
                :ARG2 (s32x11 / 新闻
                    :mod (s32x12 / 假)
                    :quant 10
                    :temporal (s32d / date-entity
                        :year 2002)
                    :ARG1-of (s32h / have-degree-91
                        :ARG2 (s32x13 / 大)))))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 引用-01
    :ARG0 (s33n2 / newspaper
        :name (s33n / name
            :op1 "凤凰网"))
    :ARG1 (s33x2 / 新闻
        :mod (s33x3 / 该))
    :mod (s33x4 / 仍)
    :temporal (s33x5 / 直到
        :op1 (s33d / date-entity
            :year 2012))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 引用-01
        :ARG0 (s34n2 / newspaper
            :name (s34n3 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s34i2 / implicit-argument)
        :aspect performance)
    :op2 (s34x2 / 报导-01
        :ARG0 s34n2
        :ARG1 (s34x3 / 拍-01
            :ARG0 (s34g / government-organization
                :name (s34n / name
                    :op1 "NASA"))
            :ARG1 (s34x4 / 天国
                :place (s34x5 / 宇宙))
            :ARG2 (s34x6 / 照片
                :unit (s34x7 / 张)
                :quant 1)
            :temporal (s34d / date-entity
                :year 1993)
            :aspect performance
            :quote s34x2)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35x4 / 摄-00
        :ARG0 (s35g / government-organization
            :name (s35n2 / name
                :op1 "NASA"))
        :ARG2 (s35x7 / 照
            :unit (s35x8 / 张)
            :mod (s35x9 / 这)
            :topic (s35x10 / 城市
                :ARG0-of (s35x11 / 散发-01
                    :ARG1 (s35x13 / 光芒
                        :mod (s35x14 / 璀璨))
                    :aspect state
                    :place (s35x12 / 黑暗中))
                :mod (s35x24 / 天国)))
        :instrument (s35p / product
            :name (s35n / name
                :op1 "哈伯"
                :op2 "望远镜"))
        :temporal (s35x5 / 前
            :op1 (s35t / temporal-quantity
                :quant 16
                :unit (s35x6 / 年)))
        :aspect performance
        :mod (s35x15 / 据传))
    :op2 (s35x / 引起-01
        :ARG0 (s35x3 / 照)
        :ARG1 (s35x16 / 兴趣
            :possessor (s35i3 / individual-person
                :name (s35n3 / name
                    :op1 "柯林顿")
                :ARG1-of (s35h / have-org-role-91
                    :ARG2 (s35c / country
                        :name (s35n4 / name
                            :op1 "美国"))
                    :ARG3 (s35x17 / 总统
                        :mod (s35x18 / 前)))))
        :aspect performance)
    :op3 (s35x2 / 请求-01
        :ARG0 (s35i4 / individual-person
            :name (s35n5 / name
                :op1 "若望"
                :op2 "·"
                :op3 "保禄"
                :op4 "二世")
            :ARG1-of (s35h2 / have-org-role-91
                :ARG3 (s35x19 / 教宗))
            :ARG0-of (s35x20 / 故-01
                :aspect state))
        :ARG2 (s35x21 / 看-02
            :ARG0 s35i4
            :ARG1 s35x3
            :aspect process)
        :mod (s35x22 / 还)
        :temporal (s35x23 / 曾)
        :aspect performance))

# ::snt 36
# sentence level graph:
(s36a2 / and
    :op1 (s36x / 引用-01
        :ARG0 (s36n6 / newspaper
            :name (s36n7 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s36i4 / implicit-argument)
        :aspect performance)
    :ARG1 (s36x2 / 报导-01
        :ARG0 s36n6
        :ARG1 (s36a / and
            :op1 (s36x14 / 公布-01
                :ARG0 (s36i2 / individual-person
                    :name (s36n5 / name
                        :op1 "克芬德"
                        :op2 "·"
                        :op3 "路丁"
                        :op4 "博士")
                    :ARG1-of (s36i3 / identity-91
                        :ARG2 (s36x17 / 天文学家
                            :place (s36c2 / country
                                :name (s36n4 / name
                                    :op1 "美国"))
                            :quant 1
                            :unit (s36x18 / 位))))
                :ARG1 (s36t / thing
                    :ARG1-of (s36x15 / 发现-01
                        :ARG0 s36i2
                        :aspect performance)
                    :ARG0-of (s36x16 / 惊人-01
                        :aspect state))
                :temporal (s36d2 / date-entity
                    :year 1995)
                :aspect performance
                :quote s36x2)
            :op2 (s36x3 / 声称-01
                :ARG0 s36i2
                :ARG1 (s36x4 / 看到-01
                    :ARG0 s36i2
                    :ARG1 (s36x7 / 飞行-01
                        :ARG0 (s36x10 / 轰炸机
                            :place (s36c / country
                                :name (s36n3 / name
                                    :op1 "美国"))
                            :quant 4
                            :unit (s36x11 / 架)
                            :ARG0-of (s36x12 / 失踪-01
                                :temporal (s36d / date-entity
                                    :era (s36x13 / 二战))
                                :aspect state
                                :quote s36x2))
                        :place (s36x8 / 空域
                            :part-of (s36p2 / planet
                                :name (s36n2 / name
                                    :op1 "火星")))
                        :manner (s36x9 / 编队)
                        :aspect activity
                        :quote s36x2)
                    :manner (s36x5 / 意外)
                    :temporal (s36x6 / 观察-01
                        :ARG0 (s36s / s36i2)
                        :ARG1 (s36p / planet
                            :name (s36n / name
                                :op1 "火星")))
                    :aspect performance
                    :quote s36x2)
                :quote s36x2
                :aspect performance))
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37a2 / and
        :op1 (s37x / 引用-01
            :ARG0 (s37n2 / newspaper
                :name (s37n4 / name
                    :op1 "《"
                    :op2 "大纪元"
                    :op3 "时报"
                    :op4 "》"))
            :aspect performance)
        :op2 (s37x3 / 报导-01
            :ARG0 s37n2
            :aspect performance))
    :op2 (s37x2 / 刊载-01
        :ARG0 (s37n / newspaper)
        :ARG1 (s37x6 / 照片
            :ARG0-of (s37x7 / 酷似-01
                :ARG1 (s37x8 / 脸庞
                    :mod (s37x9 / 狰狞)
                    :part-of (s37x10 / 撒旦魔))
                :aspect state)
            :topic (s37x11 / 上空
                :part-of (s37c / city
                    :name (s37n3 / name
                        :op1 "巴格达")))
            :quant 1
            :unit (s37x12 / 张))
        :manner (s37x4 / 篇幅
            :mod (s37x5 / 大))
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38i2 / identity-91
    :ARG1 (s38x / 标题
        :mod (s38x2 / 大)
        :part-of (s38x3 / 文
            :mod (s38x4 / 该)))
    :ARG2 (s38x5 / 出现-01
        :ARG0 (s38c / country
            :name (s38n / name
                :op1 "伊拉克"))
        :ARG1 (s38x6 / 脸庞
            :part (s38x7 / 撒旦魔))
        :aspect state)
    :aspect state)

# ::snt 39
# sentence level graph:
(s39x / 刊登-01
    :ARG1 (s39x7 / 右下角
        :part (s39x8 / 文
            :mod (s39x9 / 该)))
    :ARG2 (s39x2 / 照片
        :topic (s39i2 / individual-person
            :name (s39n / name
                :op1 "萨达姆")
            :ARG1-of (s39h / have-org-role-91
                :ARG2 (s39c / country
                    :name (s39n2 / name
                        :op1 "伊拉克"))
                :ARG3 (s39x3 / 总统
                    :mod (s39x4 / 前)))))
    :manner (s39x5 / 特意)
    :temporal (s39x6 / 同时)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40x / 引用-01
    :ARG0 (s40n / newspaper
        :name (s40n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s40x2 / 报导-01
        :ARG1 (s40a / and
            :op1 (s40x37 / 拍到-01
                :ARG0 (s40g / government-organization
                    :name (s40n5 / name
                        :op1 "NASA"))
                :ARG1 (s40x38 / 卫星云图
                    :topic (s40p2 / planet
                        :name (s40n4 / name
                            :op1 "地球"))
                    :quant 1
                    :unit (s40x39 / 张))
                :aspect performance
                :quote s40x2)
            :op2 (s40x31 / 现-01
                :ARG0 (s40x36 / 上面)
                :ARG1 (s40x33 / 脸孔
                    :part (s40x34 / 撒旦)
                    :mod (s40x35 / 邪恶))
                :manner (s40x32 / 惊)
                :aspect state
                :quote s40x2)
            :op3 (s40x25 / 覆盖-01
                :ARG0 (s40x28 / 脸
                    :mod (s40x29 / 这)
                    :unit (s40x30 / 张))
                :ARG1 (s40p / planet
                    :name (s40n3 / name
                        :op1 "地球")
                    :quant 0.5
                    :unit (s40x27 / 颗))
                :mod (s40x26 / 整整)
                :aspect state
                :quote s40x2)
            :op4 (s40x20 / 吓坏-01
                :ARG0 (s40x23 / 表情
                    :mod (s40x24 / 龇牙裂嘴))
                :ARG1 (s40x21 / 人
                    :quant (s40x22 / 许多))
                :aspect state
                :quote s40x2)
            :op5 (s40b / but-91
                :ARG1 (s40x7 / 认为-02
                    :ARG0 (s40a2 / and
                        :op1 (s40x18 / 专家
                            :quant (s40x19 / 许多))
                        :op2 (s40x15 / 员
                            :ARG0-of (s40x16 / 观测-01
                                :aspect process
                                :manner (s40x17 / 独立))
                            :quant s40x27))
                    :ARG1 s40x7
                    :ARG2 (s40x9 / 预兆
                        :mod (s40x10 / 强大)
                        :topic (s40x11 / 来临-01
                            :ARG0 (s40x13 / 末日
                                :mod (s40x14 / 世界))
                            :temporal (s40x12 / 即将)
                            :aspect process
                            :quote s40x27))
                    :manner (s40x8 / 一致-01)
                    :aspect state
                    :quote s40x2)
                :ARG2 (s40x3 / 坚称-01
                    :ARG0 (s40s3 / s40g)
                    :ARG1 (s40x4 / 纯属-01
                        :ARG1 (s40x6 / 一切)
                        :ARG2 (s40x5 / 巧合)
                        :aspect state
                        :quote s40x27)
                    :aspect state
                    :quote (s40s / s40x27))))
        :aspect performance)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41b / but-91
    :ARG1 (s41x / 要求-03
        :ARG0 (s41i2 / individual-person
            :name (s41n / name
                :op1 "柯林顿")
            :ARG1-of (s41h / have-org-role-91
                :ARG2 (s41c / country
                    :name (s41n2 / name
                        :op1 "美国"))
                :ARG3 (s41x3 / 总统
                    :mod (s41x4 / 前))))
        :ARG1 (s41c2 / consecutive
            :op1 (s41x5 / 复制-01
                :ARG1 (s41x7 / 照片)
                :aspect performance
                :quote s41i6)
            :op2 (s41x6 / 给-01
                :ARG1 s41x7
                :ARG2 (s41x8 / 人物
                    :mod (s41x9 / 宗教)
                    :ARG0-of (s41x10 / 具-01
                        :ARG1 (s41x11 / 影响力)
                        :aspect state)
                    :example (s41a / and
                        :op1 (s41i3 / individual-person
                            :name (s41n3 / name
                                :op1 "葛培理"
                                :op2 "牧师"))
                        :op2 (s41i4 / individual-person
                            :name (s41n4 / name
                                :op1 "教宗"
                                :op2 "若望"
                                :op3 "保禄"
                                :op4 "二世"))
                        :op3 (s41x12 / 等)))
                :aspect performance
                :quote s41i6))
        :aspect performance
        :quote (s41i6 / implicit-predicate))
    :ARG2 (s41x2 / 认为-01
        :ARG0 (s41x13 / 当局)
        :ARG1 (s41x14 / 具-01
            :ARG0 s41x7
            :ARG1 (s41x15 / 意义
                :mod (s41x16 / 任何))
            :aspect state
            :polarity -)
        :aspect state
        :quote s41i6))

# ::snt 42
# sentence level graph:
(s42x / 引用-01
    :ARG0 (s42a / and
        :op1 (s42n / newspaper
            :name (s42n2 / name
                :op1 "人民报"))
        :op2 (s42n3 / newspaper
            :name (s42n4 / name
                :op1 "大纪元"
                :op2 "时报"))
        :op3 (s42n5 / newspaper
            :name (s42n6 / name
                :op1 "新唐人"
                :op2 "电视")))
    :ARG1 (s42x2 / 报导-01
        :ARG1 (s42h / have-reason-91
            :ARG1 (s42x3 / 引起-01
                :ARG1 (s42x4 / 轩然大波)
                :aspect performance)
            :ARG2 (s42a2 / and
                :op1 (s42x5 / 发现-01
                    :ARG1 (s42x8 / 芯片
                        :ARG1-of (s42x9 / 植入-00
                            :ARG0 (s42x10 / 外星人)
                            :aspect performance))
                    :place (s42x11 / 上
                        :op1 (s42x12 / 头骨
                            :part (s42i2 / individual-person
                                :name (s42n7 / name
                                    :op1 "拿破仑"))))
                    :aspect performance)
                :op2 (s42x6 / 达-01
                    :ARG0 (s42p / person
                        :temporal (s42x15 / 现代))
                    :ARG1 (s42x13 / 技术
                        :manner-of (s42x14 / 制造-01
                            :ARG1 s42x8
                            :aspect performance))
                    :polarity -
                    :aspect state)
                :op3 (s42x7 / 制造-01
                    :ARG0 (s42x17 / 外星人
                        :mod (s42x16 / 只有))
                    :aspect performance)))
        :aspect performance)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43x / 称-02
    :ARG0 (s43i2 / individual-person
        :name (s43n / name
            :op1 "弗拉季米尔"
            :op2 "．"
            :op3 "阿扎扎")
        :ARG1-of (s43h / have-org-role-91
            :ARG2 (s43a / academic-organization
                :name (s43n2 / name
                    :op1 "俄罗斯"
                    :op2 "应用"
                    :op3 "飞碟学"
                    :op4 "学会"))
            :ARG3 (s43x17 / 会长))
        :ARG1-of (s43h2 / have-org-role-91
            :ARG2 (s43a2 / academic-organization
                :name (s43n3 / name
                    :op1 "俄罗斯"
                    :op2 "科学院"))
            :ARG3 (s43x3 / 院士)))
    :ARG1 (s43c / consecutive
        :op1 (s43x4 / 检查-01
            :ARG0 (s43x5 / 科学家
                :place (s43c2 / country
                    :name (s43n4 / name
                        :op1 "法国")))
            :ARG1 (s43x7 / 遗骸
                :part-of (s43i3 / individual-person
                    :name (s43n5 / name
                        :op1 "拿破仑")))
            :temporal (s43x6 / 曾)
            :manner (s43x8 / 秘密)
            :aspect performance
            :quote s43x)
        :op2 (s43x9 / 发现-01
            :ARG0 s43x5
            :ARG1 (s43x10 / 芯片
                :mod (s43x11 / 神秘)
                :ARG1-of (s43x12 / 解释-01
                    :aspect process
                    :quote s43x
                    :manner (s43x16 / 无法))
                :quant 1
                :unit (s43x13 / 枚)
                :place (s43x14 / 中
                    :op1 (s43x15 / 头骨
                        :part-of (s43i4 / individual-person
                            :name (s43n6 / name
                                :op1 "拿破仑")))))
            :aspect performance
            :quote s43x))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 引用-01
    :ARG0 (s44n / newspaper
        :name (s44n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s44x2 / 报导-01
        :ARG1 (s44x3 / 公布-01
            :ARG0 (s44x17 / 科学家
                :place (s44c2 / country-region
                    :name (s44n6 / name
                        :op1 "前"
                        :op2 "苏联")))
            :ARG1 (s44x4 / 消息
                :ARG1-of (s44i3 / identity-91
                    :ARG2 (s44x5 / 停放-01
                        :ARG1 (s44x11 / 轰炸机
                            :place (s44c / country
                                :name (s44n5 / name
                                    :op1 "美国"))
                            :temporal (s44d2 / date-entity
                                :era (s44x12 / 二战时期))
                            :unit (s44x13 / 架)
                            :quant 1
                            :mod (s44x14 / 重型))
                        :ARG2 (s44x6 / 中
                            :op1 (s44x7 / 口
                                :part (s44x8 / 火山
                                    :place (s44x9 / 一面
                                        :part (s44p / planet
                                            :name (s44n4 / name
                                                :op1 "月球")
                                            :ARG0-of (s44x10 / 背-01
                                                :ARG1 (s44p2 / planet
                                                    :name (s44n3 / name
                                                        :op1 "地球"))
                                                :quote s44x2
                                                :aspect state))))))
                        :quote s44x2
                        :aspect state))
                :unit (s44x15 / 条)
                :quant 1
                :ARG0-of (s44x16 / 惊人
                    :degree intensifier))
            :quote s44x2
            :aspect performance
            :temporal (s44d / date-entity
                :year 1987))
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45x / 得知-01
    :ARG0 (s45x2 / 科学家
        :place (s45c / country-region
            :name (s45n / name
                :op1 "前"
                :op2 "苏联")))
    :ARG1 (s45x3 / 消息
        :mod (s45x4 / 这个))
    :ARG2 (s45x5 / 照片
        :quant 1
        :unit (s45x6 / 组)
        :ARG1-of (s45x7 / 发回-01
            :ARG3 (s45x8 / 卫星
                :ARG0-of (s45x9 / 人造-01
                    :aspect state))
            :aspect performance
            :quote s45i2))
    :aspect performance
    :quote (s45i2 / implicit-predicate))

# ::snt 46
# sentence level graph:
(s46x / 显示-01
    :ARG0 (s46x2 / 照片)
    :ARG1 (s46a / and
        :op1 (s46e / exist-91
            :ARG0 (s46a2 / and
                :op1 (s46x3 / 上
                    :op1 (s46x5 / 机身
                        :part-of (s46x6 / 飞机
                            :mod (s46x7 / 这)
                            :unit (s46x8 / 架))))
                :op2 (s46x4 / 上
                    :op1 (s46x9 / 机翼
                        :part-of s46x6)))
            :ARG1 (s46x17 / 标志
                :topic (s46a3 / armed-organization
                    :name (s46n / name
                        :op1 "美国"
                        :op2 "空军")))
            :aspect state
            :quote s46i2)
        :op2 (s46b / but-91
            :ARG1 (s46x14 / 完好-01
                :ARG0 (s46x15 / 机体)
                :mod (s46x16 / 依然)
                :aspect state
                :quote s46i2)
            :ARG2 (s46x10 / 破坏-01
                :ARG0 (s46x11 / 陨石)
                :ARG1 (s46x12 / 地方
                    :quant (s46x13 / 有些)
                    :part-of s46x6)
                :aspect performance
                :quote s46i2)))
    :aspect state
    :quote (s46i2 / implicit-predicate))

# ::snt 47
# sentence level graph:
(s47b / but-91
    :ARG1 (s47x / 消失-01
        :ARG0 (s47x2 / 飞机
            :mod (s47x3 / 这)
            :unit (s47x4 / 机))
        :place (s47x5 / 山
            :place (s47p / planet
                :name (s47n / name
                    :op1 "月球")))
        :manner (s47x6 / 神秘)
        :mod (s47x7 / 竟然)
        :cause-of (s47x8 / 大惑不解-01
            :ARG0 (s47x9 / 科学家
                :refer-number plural)
            :aspect state
            :quote s47i2)
        :temporal (s47d / date-entity
            :year 1988
            :month 7)
        :aspect performance
        :quote (s47i2 / implicit-predicate)))

# ::snt 48
# sentence level graph:
(s48x / 引用-01
    :ARG0 (s48n / newspaper
        :name (s48n2 / name
            :op1 "环球网"))
    :ARG1 (s48x2 / 报导-01
        :ARG1 (s48h / have-reason-91
            :ARG1 (s48x14 / 诅咒-01
                :ARG0 (s48x15 / 人
                    :mod (s48e2 / ethnic-group
                        :name (s48n7 / name
                            :op1 "犹太")))
                :ARG1 s48i3
                :quote s48x2
                :aspect performance)
            :ARG2 (s48x3 / 拒绝-01
                :ARG0 (s48i3 / individual-person
                    :name (s48n6 / name
                        :op1 "约瑟夫"
                        :op2 "·"
                        :op3 "肯尼迪"))
                :ARG1 (s48x7 / 派发-01
                    :ARG1 (s48x13 / 签证)
                    :ARG2 (s48x8 / 人
                        :unit (s48x9 / 名)
                        :quant 500
                        :ARG1-of (s48x10 / 送进-01
                            :ARG1 (s48x11 / 集中营
                                :mod (s48p / political-party
                                    :name (s48n4 / name
                                        :op1 "纳粹"))
                                :mod (s48x12 / 死亡))
                            :quote s48x2
                            :aspect performance)
                        :mod (s48e / ethnic-group
                            :name (s48n5 / name
                                :op1 "犹太")))
                    :quote s48x2
                    :aspect process)
                :quote s48x2
                :aspect performance
                :temporal (s48x4 / 任-01
                    :ARG0 (s48s / s48i3)
                    :ARG1 (s48x5 / 大使
                        :ARG0-of (s48x6 / 驻-01
                            :ARG1 (s48c / country
                                :name (s48n3 / name
                                    :op1 "英国"))))
                    :quote s48x2
                    :aspect performance
                    :temporal (s48d / date-entity
                        :decade 30
                        :century 20))))
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49x / 引用-01
    :ARG0 (s49a / and
        :op1 (s49n / newspaper
            :name (s49n2 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :op2 (s49n3 / newspaper
            :name (s49n4 / name
                :op1 "《"
                :op2 "自由"
                :op3 "时报"
                :op4 "》")))
    :ARG1 (s49x2 / 报导-01
        :ARG1 (s49a2 / and
            :op1 (s49x20 / 据-02
                :ARG1 (s49x21 / 报导-01
                    :ARG0 (s49n9 / newspaper
                        :name (s49n10 / name
                            :op1 "美国"
                            :op2 "世界"
                            :op3 "新闻"
                            :op4 "周报")))
                :aspect state)
            :op2 (s49x3 / 传-01
                :ARG1 (s49x4 / 下令-01
                    :ARG0 (s49i3 / individual-person
                        :name (s49n8 / name
                            :op1 "宾拉登")
                        :ARG1-of (s49i4 / identity-91
                            :ARG2 (s49x18 / 首脑
                                :mod (s49x19 / 恐怖-01))))
                    :ARG1 (s49x5 / 美女
                        :ARG0-of (s49x6 / 勾引-01
                            :ARG1 (s49x15 / 大兵
                                :place (s49c / country
                                    :name (s49n6 / name
                                        :op1 "美国")))
                            :quote s49x2
                            :aspect process
                            :purpose (s49x7 / 传播-01
                                :ARG1 (s49x10 / 绝症
                                    :mod (s49x11 / 世纪))
                                :ARG2 (s49s / s49x13)
                                :quote s49x2
                                :aspect process
                                :purpose (s49x8 / 削弱-01
                                    :ARG1 (s49x9 / 战力
                                        :possessor (s49a3 / armed-organization
                                            :name (s49n5 / name
                                                :op1 "美军")))
                                    :quote s49x2
                                    :aspect process))
                            :mod (s49x12 / 专门)
                            :place (s49x13 / 酒吧)
                            :place (s49x14 / 夜总会))
                        :unit (s49x16 / 名)
                        :quant 8000
                        :ARG0-of (s49x17 / 染-02
                            :ARG1 (s49d / disease
                                :name (s49n7 / name
                                    :op1 "艾滋"))
                            :quote s49x2
                            :aspect process))
                    :quote s49x2
                    :aspect performance)
                :quote s49x2
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 引用-01
        :ARG0 (s50n / newspaper
            :name (s50n2 / name
                :op1 "《"
                :op2 "时代"
                :op3 "商报"
                :op4 "》"))
        :ARG1 (s50x4 / 报导-01
            :ARG1 (s50h / have-reason-91
                :ARG1 (s50x5 / 卖-01
                    :ARG0 (s50i3 / individual-person
                        :name (s50n6 / name
                            :op1 "布什")
                        :ARG1-of (s50h2 / have-org-role-91
                            :ARG2 (s50c2 / country
                                :name (s50n5 / name
                                    :op1 "美国"))
                            :ARG3 (s50x7 / 总统)))
                    :ARG1 (s50s / state
                        :name (s50n4 / name
                            :op1 "夏威夷"))
                    :ARG2 (s50c / country
                        :name (s50n3 / name
                            :op1 "日本"))
                    :quote s50x4
                    :aspect process
                    :purpose (s50x6 / 还债-01
                        :quote s50x4
                        :aspect process))
                :ARG2 (s50x15 / 庞大-01
                    :ARG0 (s50x16 / 数字
                        :topic (s50x17 / 国债
                            :possessor (s50c3 / country
                                :name (s50n7 / name
                                    :op1 "美国"))))))
            :aspect performance)
        :aspect performance)
    :op2 (s50x2 / 置-01
        :ARG1 (s50x8 / 新闻)
        :ARG2 (s50x9 / 头版
            :part s50n)
        :aspect state)
    :op3 (s50x3 / 跟进-02
        :ARG0 (s50x12 / 媒体
            :medium (s50x13 / 网络)
            :quant (s50x14 / 许多))
        :ARG1 (s50x10 / 报导-01
            :aspect performance)
        :mod (s50x11 / 也)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 引用-01
    :ARG0 (s51a / and
        :op1 (s51n / newspaper
            :name (s51n2 / name
                :op1 "新华网"))
        :op2 (s51n3 / newspaper
            :name (s51n4 / name
                :op1 "《"
                :op2 "东森"
                :op3 "新闻"
                :op4 "报"
                :op5 "》"))
        :op3 (s51n5 / newspaper
            :name (s51n6 / name
                :op1 "中央"
                :op2 "电视台"
                :op3 "网站"))
        :op4 (s51x2 / 等))
    :ARG1 (s51x3 / 报导-01
        :ARG0-of (s51x4 / 形容-01
            :ARG1 (s51h / have-reason-91
                :ARG1 (s51x5 / 开除-01
                    :ARG0 (s51x9 / 官员
                        :mod (s51x10 / 安全)
                        :place (s51b / building
                            :name (s51n7 / name
                                :op1 "白宫")
                            :place (s51c / country
                                :name (s51n8 / name
                                    :op1 "美国"))))
                    :ARG1 (s51x6 / 实习生
                        :mod (s51x7 / 女)
                        :mod (s51x8 / 年轻)
                        :quant 1)
                    :aspect performance
                    :quote s51x3)
                :ARG2 (s51a2 / and
                    :op1 (s51x11 / 进入-01
                        :ARG0 s51x6
                        :ARG1 s51b
                        :purpose (s51x12 / 引诱-01
                            :ARG0 s51x6
                            :ARG1 (s51i3 / individual-person
                                :name (s51n9 / name
                                    :op1 "布什总统"))
                            :aspect process
                            :quote s51x3)
                        :aspect performance
                        :quote s51x3)
                    :op2 (s51i2 / identity-91
                        :ARG1 (s51x13 / 者
                            :ARG0-of (s51x14 / 操作-01
                                :place (s51x15 / 幕后)
                                :aspect performance))
                        :ARG2 (s51p / political-party
                            :name (s51n10 / name
                                :op1 "美国"
                                :op2 "民主党"))
                        :aspect state
                        :quote s51x3)))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x3)
        (s1x3 :overlap s1x4)
        (s1x7 :contained s1x3)
        (s1x3 :overlap s1x8)
        (document-creation-time :before s2x)
        (s2x :overlap s2x8)
        (s2x8 :overlap s2x13)
        (document-creation-time :before s3x)
        (s3x :overlap s3x6)
        (document-creation-time :depends-on s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x6)
        (document-creation-time :depends-on s5x)
        (s5x :overlap s5x5)
        (document-creation-time :before s6d)
        (s6d :overlap s6x)
        (document-creation-time :before s7x13)
        (s7x13 :overlap s7x23)
        (s7x13 :overlap s7x17)
        (s7x17 :overlap s7x20)
        (s7x13 :overlap s7x8)
        (s7x8 :before s7x12)
        (s7x13 :before s7x)
        (s7x13 :overlap s8x)
        (s8x :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :overlap s9x)
        (s9x :overlap s9x3)
        (document-creation-time :before s10d)
        (s10d :overlap s10x)
        (s10x :overlap s10x3)
        (document-creation-time :before s11d)
        (s11d :overlap s11x)
        (s11x :overlap s11x8)
        (s11x :overlap s11x2)
        (s11x2 :overlap s11x3)
        (document-creation-time :before s12x)
        (s12x :overlap s12x4)
        (s12x4 :overlap s12x6)
        (s12x4 :overlap s12x10)
        (document-creation-time :before s13x2)
        (s13x2 :overlap s13x)
        (s13x :overlap s13x6)
        (document-creation-time :before s14x)
        (s14x :overlap s14x6)
        (document-creation-time :before s15x)
        (s15x :overlap s15x3)
        (s15x3 :after s15x2)
        (document-creation-time :before s16x)
        (s16x :overlap s16x6)
        (s16x6 :overlap s16x8)
        (s16x :overlap s16x2)
        (s16x2 :overlap s16x11)
        (s16x11 :overlap s16x12)
        (s16x2 :overlap s16x3)
        (s16x3 :before s16x14)
        (s16x14 :overlap s16x15)
        (document-creation-time :before s17x)
        (s17x :overlap s17x2)
        (s17x2 :overlap s17x7)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x11)
        (s17x7 :overlap s17x9)
        (document-creation-time :before s18x)
        (s18x :overlap s18x3)
        (s18x :overlap s18x5)
        (document-creation-time :before s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s20x)
        (s20x :overlap s20x3)
        (s20x :after s21x)
        (s21x :overlap s21x5)
        (s21x :overlap s21x2)
        (s21x2 :before s21x6)
        (s21x6 :overlap s21x10)
        (document-creation-time :before s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x5)
        (s22x :overlap s22x11)
        (s22x11 :overlap s22x12)
        (document-creation-time :before s23x)
        (s23x :overlap s23x2)
        (document-creation-time :before s24x3)
        (s24x3 :overlap s24x10)
        (s24x10 :overlap s24x12)
        (document-creation-time :before s25x)
        (s25x :overlap s25x5)
        (s25x5 :overlap s25x7)
        (s25x5 :overlap s25x8)
        (s25x8 :overlap s25x18)
        (s25x5 :overlap s25x10)
        (s25x10 :overlap s25x11)
        (s25x11 :overlap s25x14)
        (s25x11 :overlap s25x17)
        (s25x11 :overlap s25x21)
        (document-creation-time :before s26x)
        (s26x :before s26x7)
        (s26x :overlap s26x13)
        (s26x7 :overlap s26x22)
        (s26x22 :overlap s26x21)
        (s26x21 :overlap s26x23)
        (s26x23 :overlap s26x18)
        (s26x18 :overlap s26x20)
        (s26x18 :overlap s26x8)
        (s26x7 :overlap s26x9)
        (s26x9 :overlap s26x10)
        (s26x10 :overlap s26x11)
        (s26x11 :overlap s26x14)
        (document-creation-time :before s27d)
        (s27d :before s27x)
        (s27x :overlap s27x3)
        (document-creation-time :before s28d)
        (s27d :overlap s28x)
        (s28x :overlap s28x4)
        (s27x4 :overlap s28x6)
        (s27x6 :overlap s28x9)
        (document-creation-time :before s29x)
        (s29x :overlap s29x2)
        (s29x2 :overlap s29x3)
        (s29x :overlap s29x7)
        (s29x7 :overlap s29x10)
        (s29x10 :overlap s29x11)
        (s29x10 :overlap s29x8)
        (document-creation-time :before s30x)
        (s30x :overlap s30x3)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4)
        (s31x4 :before s31x8)
        (s31x4 :overlap s31x9)
        (s31x12 :contained s31x9)
        (s31x4 :after s31x5)
        (document-creation-time :before s32x)
        (s32x :before s32x6)
        (s32x :before s32x7)
        (s32x :before s32x8)
        (s32x :overlap s32x2)
        (s32x :overlap s32x3)
        (document-creation-time :before s33d)
        (s33d :overlap s33x)
        (document-creation-time :before s34x)
        (s34x :before s34x2)
        (s34x2 :before s34x3)
        (document-creation-time :before s34d)
        (s34d :overlap s34x3)
        (s35x3 :overlap s35x9)
        (s35x9 :overlap s35x4)
        (s35x4 :after s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s35x20)
        (s35x2 :overlap s35x21)
        (document-creation-time :before s36x)
        (s36x :before s36x2)
        (s36x2 :overlap s36x3)
        (s36x3 :before s36x17)
        (s36x17 :overlap s36x18)
        (s36x3 :overlap s36x4)
        (s36x4 :before s36x7)
        (s36x7 :before s36x11)
        (s36x7 :overlap s36x16)
        (document-creation-time :before s37x)
        (s37x :before s37x3)
        (s37x3 :overlap s37x2)
        (s37x2 :overlap s37x7)
        (s37x2 :before s38x5)
        (s37x2 :overlap s39x)
        (document-creation-time :before s40x)
        (s40x :before s40x2)
        (s40x2 :before s40x37)
        (s40x37 :overlap s40x31)
        (s40x31 :overlap s40x25)
        (s40x25 :overlap s40x20)
        (s40x37 :after s40x7)
        (s40x7 :after s40x11)
        (s40x7 :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x3 :overlap s41x)
        (s41x :overlap s41x5)
        (s41x5 :after s41x6)
        (s41x6 :overlap s40x10)
        (s41x :overlap s40x2)
        (document-creation-time :before s42x)
        (s42x :before s42x2)
        (document-creation-time :before s43x)
        (s43x :before s43x4)
        (s43x4 :contained s43x9)
        (s43x9 :overlap s43x12)
        (document-creation-time :before s44x)
        (s44x :before s44x2)
        (document-creation-time :before s44d)
        (s44d :overlap s44x3)
        (s44x3 :overlap s44x5)
        (s44x5 :overlap s44x10)
        (document-creation-time :before s45x)
        (s45x :overlap s45x7)
        (document-creation-time :before s46x)
        (s46x :overlap s46e)
        (s46x :overlap s46x14)
        (s46x14 :before s46x10)
        (document-creation-time :before s47d)
        (s47d :before s47x)
        (s47x :after s47x8)
        (document-creation-time :after s48x)
        (s48x :before s48x2)
        (s48x2 :before s48x14)
        (s48x14 :before s48x3)
        (s48x3 :overlap s48x7)
        (s48x7 :before s48x10)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x6)
        (document-creation-time :after s49x)
        (s49x2 :before s49x2)
        (s49x2 :overlap s49x20)
        (s49x20 :overlap s49x21)
        (s49x21 :overlap s49x3)
        (s49x3 :before s49x4)
        (s49x4 :overlap s49x6)
        (s49x6 :after s49x7)
        (s49x7 :after s49x8)
        (s49x7 :overlap s49x17)
        (document-creation-time :before s50x)
        (s50x :before s50x4)
        (s50x4 :overlap s50x5)
        (s50x5 :overlap s50x6)
        (s50x :after s50x3)
        (s50x3 :overlap s50x10)
        (document-creation-time :before s51x)
        (s51x :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :before s51x5)
        (s51x5 :before s51x11)
        (s51x11 :overlap s51x12)
        (s51x12 :before s51x14))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :partial-affirmative s2x13)
        (author :full-negative s2x8)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x2)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x23)
        (author :full-negative s7x20)
        (author :full-affirmative s7x17)
        (author :full-affirmative s7x13)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7h2)
        (author :full-affirmative s7x)
        (author :full-affirmative s7h)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12h)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12h)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x6)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x10)
        (author :full-affirmative s12n)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x16)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :neutral-affirmative s14x)
        (root :modal author)
        (s15a :full-affirmative s15x3)
        (s15a :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15a)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x)
        (author :full-affirmative s16x11)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x2)
        (author :full-affirmative s16x15)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x14)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x3)
        (root :modal author)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x9)
        (author :neutral-affirmative s17x7)
        (author :full-affirmative s17i2)
        (author :full-affirmative s17x2)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x5)
        (author :full-affirmative s18x)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20i2)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x12)
        (author :full-affirmative s22x11)
        (root :modal author)
        (author :full-affirmative s23x2)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24x12)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x3)
        (root :modal author)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x18)
        (author :full-affirmative s25x8)
        (author :full-affirmative s25x5)
        (author :full-affirmative s25x14)
        (author :full-affirmative s25x17)
        (author :full-affirmative s25x21)
        (author :full-affirmative s25x11)
        (author :full-affirmative s25x10)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x18)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x8)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x10)
        (s25x10 :unspecified s25x11)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (root :modal author)
        (s26x2 :full-affirmative s26x21)
        (s26x2 :full-affirmative s26x22)
        (s26x2 :full-affirmative s26x23)
        (s26x2 :full-affirmative s26x20)
        (author :full-affirmative s26x18)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x13)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x9)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x2)
        (author :partial-affirmative s26x14)
        (author :partial-affirmative s26x2)
        (author :full-affirmative s26x10)
        (author :full-affirmative s26x2)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-negative s28x9)
        (author :partial-affirmative s28x6)
        (author :full-affirmative s28x4)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :partial-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x10)
        (author :full-affirmative s29x11)
        (author :full-affirmative s29x7)
        (author :full-affirmative s29x8)
        (root :modal author)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31x8)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x12)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x9)
        (author :full-affirmative s31x4)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x7)
        (author :full-affirmative s32x8)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x3)
        (root :modal author)
        (author :full-affirmative s33x)
        (root :modal author)
        (s34n :full-affirmative s34x3)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34n)
        (author :full-affirmative s34x)
        (author :full-affirmative s34n)
        (root :modal author)
        (author :full-affirmative s35x9)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x20)
        (author :partial-affirmative s35x21)
        (author :full-affirmative s35x2)
        (root :modal author)
        (s36n :partial-affirmative s36x3)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36n)
        (author :partial-affirmative s36x8)
        (author :partial-affirmative s36n)
        (author :partial-affirmative s36x7)
        (author :partial-affirmative s36n)
        (s36n :partial-affirmative s36x4)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x17)
        (author :full-affirmative s36x18)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x2)
        (root :modal author)
        (author :partial-affirmative s38x5)
        (author :full-affirmative s38i2)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (s40n :partial-affirmative s40x3)
        (s40n :partial-affirmative s40x4)
        (s40n :partial-affirmative s40x5)
        (s40n :partial-affirmative s40x6)
        (author :partial-affirmative s40x33)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x23)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x37)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x24)
        (author :partial-affirmative s40n)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40n)
        (author :full-affirmative s40x)
        (author :full-affirmative s40n)
        (s40n :partial-affirmative s40x37)
        (s40n :partial-affirmative s40x31)
        (s40n :partial-affirmative s40x25)
        (s40n :partial-affirmative s40x20)
        (author :partial-affirmative s40x11)
        (author :partial-affirmative s40x7)
        (author :partial-affirmative s40x4)
        (author :partial-affirmative s40x3)
        (root :modal author)
        (s41i2 :partial-affirmative s41x5)
        (author :partial-affirmative s41x10)
        (author :partial-affirmative s41i2)
        (s41i2 :partial-affirmative s41x6)
        (author :partial-affirmative s41x)
        (author :partial-affirmative s41i2)
        (author :full-negative s41x14)
        (author :full-negative s41i2)
        (author :partial-affirmative s41x2)
        (author :partial-affirmative s41i2)
        (root :modal author)
        (s42a :partial-affirmative s42x8)
        (author :partial-affirmative s42x3)
        (author :partial-affirmative s42a)
        (author :full-negative s42x4)
        (author :full-negative s42a)
        (author :neutral-affirmative s42x5)
        (author :neutral-affirmative s42a)
        (author :partial-affirmative s42x6)
        (author :partial-affirmative s42a)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42a)
        (author :full-affirmative s42x)
        (author :full-affirmative s42a)
        (root :modal author)
        (s43i2 :partial-affirmative s43x4)
        (author :partial-negative s43x12)
        (author :partial-negative s43i2)
        (s43i2 :partial-affirmative s43x9)
        (author :full-affirmative s43x)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44n :partial-affirmative s44x17)
        (author :partial-affirmative s44x8)
        (author :partial-affirmative s44n)
        (author :partial-affirmative s44x3)
        (author :partial-affirmative s44n)
        (author :full-affirmative s44x2)
        (author :full-affirmative s44n)
        (author :full-affirmative s44x)
        (author :full-affirmative s44n)
        (s44n :partial-affirmative s44x10)
        (author :partial-affirmative s44x5)
        (root :modal author)
        (s45x2 :partial-affirmative s45x7)
        (author :partial-affirmative s45x)
        (author :partial-affirmative s45x2)
        (root :modal author)
        (s46x2 :partial-affirmative s46e)
        (author :partial-affirmative s46x14)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x10)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x)
        (author :partial-affirmative s46x2)
        (root :modal author)
        (s47x2 :partial-affirmative s47x8)
        (author :partial-affirmative s47x)
        (author :partial-affirmative s47x2)
        (root :modal author)
        (s48n :partial-affirmative s48x14)
        (author :partial-affirmative s48x10)
        (author :partial-affirmative s48n)
        (author :partial-affirmative s48x7)
        (author :partial-affirmative s48n)
        (s48n :partial-affirmative s48x3)
        (author :partial-affirmative s48x4)
        (author :partial-affirmative s48n)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48n)
        (author :full-affirmative s48x)
        (author :full-affirmative s48n)
        (root :modal author)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49a)
        (s49a :partial-affirmative s49x10)
        (author :partial-affirmative s49x20)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x17)
        (author :partial-affirmative s49a)
        (s49a :partial-affirmative s49x12)
        (author :partial-affirmative s49x6)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x5)
        (author :partial-affirmative s49a)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x20)
        (s49a :partial-affirmative s49x6)
        (author :partial-affirmative s49x7)
        (author :partial-affirmative s49x8)
        (s49a :partial-affirmative s49x17)
        (author :partial-affirmative s49x4)
        (author :partial-affirmative s49x3)
        (root :modal author)
        (s50n :partial-affirmative s50x5)
        (author :partial-affirmative s50x6)
        (author :partial-affirmative s50n)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x2)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x10)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x3)
        (author :full-affirmative s50n)
        (root :modal author)
        (s51a :partial-affirmative s51x5)
        (author :partial-affirmative s51x12)
        (author :partial-affirmative s51a)
        (author :partial-affirmative s51x11)
        (author :partial-affirmative s51a)
        (author :neutral-affirmative s51i2)
        (author :neutral-affirmative s51a)
        (author :full-affirmative s51x4)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x)
        (author :full-affirmative s51a))
    :coref ((s1n :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4n)
        (s4n :same-entity s5x2)
        (s5x2 :same-entity s6n)
        (s6n :same-entity s7n3)
        (s7n3 :same-entity s8x5)
        (s8x5 :same-entity s9n)
        (s9n :same-entity s10x4)
        (s11n2 :same-entity s11x5)
        (s11n2 :same-entity s12n)
        (s12n :same-entity s13p)
        (s12n :same-entity s16x4)
        (s16x4 :same-entity s17x4)
        (s17x4 :same-entity s18t)
        (s17x4 :same-entity s19p)
        (s17x4 :same-entity s20x8)
        (s20x6 :same-entity s21x7)
        (s17x4 :same-entity s22n2)
        (s22n2 :same-entity s23x6)
        (s23x6 :same-entity s24n2)
        (s23i2 :same-entity s25i3)
        (s24n2 :same-entity s27n2)
        (s27n2 :same-entity s28x2)
        (s28x2 :same-entity s29n2)
        (s30x2 :subset-of s29x2)
        (s30x2 :same-entity s31x2)
        (s30x4 :same-entity s31x6)
        (s30x3 :same-event s31x5)
        (s31x2 :same-entity s32x4)
        (s32x4 :same-entity s32t)
        (s32x4 :same-entity s33x2)
        (s34x3 :same-event s35x4)
        (s34g :same-entity s35g)
        (s34x6 :same-entity s35x3)
        (s34n :same-entity s36n)
        (s36n :same-entity s37n)
        (s37x10 :same-entity s38x7)
        (s38x3 :same-entity s39x8)
        (s37n :same-entity s40n)
        (s35g :same-entity s40g)
        (s40x38 :same-entity s41x7)
        (s40x2 :same-event s41i6)
        (s40n :same-entity s42n3)
        (s40n :same-entity s44n)
        (s44x17 :same-entity s45x2)
        (s44x2 :same-event s45i2)
        (s45x5 :same-entity s46x2)
        (s44x11 :same-entity s46x6)
        (s45i2 :same-event s46i2)
        (s46x6 :same-entity s47x2)
        (s46i2 :same-event s47i2)
        (s44n :same-entity s49n)))

### Differences between run 1 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 发行-01 :ARG1 小报; 停止-01 :mod 已经; 已经; 停止-01 :aspect state; 小报 :quant 1; 小报 :unit 份; 份; 闻名-01 :ARG1 小报; 报导-01 :ARG0 小报; and :op1 and; and :op2 传奇; and :op3 新闻
  you have, the gold does not: and :op1 identity-91; 停止-01 :ARG1 newspaper; 停止-01 :aspect performance; 发行-01 :ARG1 newspaper; and :op2 闻名-01; 闻名-01 :ARG0 newspaper; 报导-01 :ARG0 newspaper; and :op3 传奇; and :op4 新闻
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: 综合-01 :ARG0 周报; 周报; 周报 :mod 该; 新闻 :mod 各式各样; 专栏 :mod 各式各样; 专栏 :mod 奇怪; 综合-01 :aspect habitual; and :op2 经-01; 经-01; 经-01 :ARG0 内容; 经-01 :ARG1 程序; identity-91 :ARG0 程序; identity-91; identity-91 :ARG1 查证-01 ... (5 more)
  you have, the gold does not: 综合-01 :aspect performance; 综合-01 :ARG0 newspaper; newspaper; newspaper :mod 该; 新闻 :quant 各式各样; and :op2 查证-01; 查证-01 :aspect performance; 查证-01 :polarity -; 查证-01 :ARG1 内容; 内容 :mod 都; 查证-01 :mod 程序; 程序 :mod 新闻; 新闻 :mod 一般
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 拥有-01 :ARG0 周报; 周报; 周报 :mod 该; 节目 :medium 电视; 属-02 :ARG0 节目; 属-02; 属-02 :ARG1 周报; 属-02 :aspect state; 拥有-01 :mod 也; 也; 拥有-01 :temporal 曾经; 拥有-01 :aspect state
  you have, the gold does not: 拥有-01 :aspect performance; 拥有-01 :ARG0 newspaper; newspaper; newspaper :mod 该; 节目 :mod 电视; belong-91 :ARG1 节目; belong-91; belong-91 :ARG2 newspaper; 拥有-01 :mod 曾经
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: newspaper :part 纸本; 继续-01 :aspect activity
  you have, the gold does not: 纸本 :possessor newspaper; 继续-01 :aspect performance
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: 称为-01 :ARG1 周报; 周报; 周报 :mod 该; 称为-01 :ARG2 报纸; 报纸; have-degree-91 :ARG1 报纸; 富-01 :aspect state; 报纸 :temporal 上; 上; 上 :op1 历史; 历史; 历史 :place country; 内容 :possessor 周报
  you have, the gold does not: 称为-01 :ARG1 newspaper; newspaper; newspaper :mod 该; 称为-01 :ARG2 newspaper; newspaper; newspaper :place country; have-degree-91 :ARG1 newspaper; 内容 :possessor newspaper
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; 创立-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "格内洛索"; name :op2 "·"; name :op3 "波普"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 人; 创始-00 :aspect performance; 创立-01 :ARG1 版面 ... (20 more)
  you have, the gold does not: have-reason-91 :ARG1 创立-01; 创立-01 :ARG0 人; 创立-01 :ARG1 newspaper; newspaper :mod 版面; 创立-01 :purpose 容纳-01; 容纳-01 :ARG0 newspaper; 版面 :possessor newspaper; 版面 :possessor newspaper; have-reason-91 :purpose 运用-01; 运用-01 :aspect process; 运用-01 :ARG0 人; 运用-01 :mod 充分
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01; 成-01 :ARG0 印刷-01; 印刷-01 :manner 黑白; 印刷-01 :aspect habitual; 成-01 :ARG1 特色; 特色 :possessor 刊; 刊; 刊 :mod 该; 成-01 :mod 也; 成-01 :aspect performance
  you have, the gold does not: identity-91; identity-91 :aspect state; identity-91 :ARG1 印刷-01; 印刷-01 :aspect performance; 印刷-01 :mod 黑白; 印刷-01 :mod 也; identity-91 :ARG2 特色; 特色 :possessor newspaper; newspaper; newspaper :mod 该
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 1200000; have-quant-91 :unit 份
  you have, the gold does not: 发行-01 :aspect habitual; 达到-01 :ARG1 numerical-quantity; numerical-quantity; numerical-quantity :quant 1200000; numerical-quantity :unit 份
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 跌-01; 跌-01 :ARG0 量; 发行-01 :ARG1 刊; 刊; 刊 :mod 该; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 83000; have-quant-91 :unit 份; 跌-01 :temporal date-entity; 跌-01 :mod 已经; 跌-01 :aspect performance
  you have, the gold does not: but-91; but-91 :ARG1 跌至-00; 跌至-00; 跌至-00 :aspect performance; 跌至-00 :ARG1 量; 发行-01 :aspect habitual; 发行-01 :ARG1 newspaper; newspaper; newspaper :mod 该; 跌至-00 :ARG2 numerical-quantity; numerical-quantity; numerical-quantity :quant 83000; numerical-quantity :unit 份; 跌至-00 :temporal date-entity ... (1 more)
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 母; 母; 发行-01 :ARG0 company; 发行-01 :aspect process; 继续-01 :ARG0 网络版; 周报 :part 网络版; 周报; 生存-01 :aspect state; 继续-01 :temporal date-entity; 继续-01 :aspect activity
  you have, the gold does not: company :mod 母公司; 母公司; 发行-01 :aspect habitual; 继续-01 :aspect performance; 继续-01 :mod 仍; 仍; 生存-01 :aspect performance; 网络版 :possessor newspaper
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: but-91 :ARG1 and; and; and :op1 宣称-01; 宣称-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "世界"; name :op3 "新闻"; name :op4 "周报"; name :op5 "》"; have-mod-91 :mod 都; 都 ... (24 more)
  you have, the gold does not: but-91 :ARG1 报导-01; 报导-01 :ARG0 s12p; 报导-01 :quant 大部分; 报导-01 :purpose 博君一笑-00; 博君一笑-00; 博君一笑-00 :aspect process; but-91 :ARG2 宣称-01; 宣称-01 :ARG0 s12p; 报导-01 :ARG0 s12p; but-91 :topic 标语; 标语 :possessor s12p
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: and; and :op1 报导-01; 题材 :example and; and; and :op1 外星人; and :op2 航天员; and :op3 旅行; and :op4 大脚; and :op5 欧帕兹; and :op6 等; 等; and :op2 创造-01; 出现-01 :ARG0 人物; 出现-01 :ARG1 中 ... (13 more)
  you have, the gold does not: s13and; s13and :op1 有-07; 有-07; 有-07 :aspect state; 有-07 :ARG0 题材; 有-07 :ARG1 None; None; None :op1 外星人; None :op2 航天员; None :op3 旅行; None :op4 大脚; None :op5 欧帕兹; None :op1 individual-person; None :op2 individual-person ... (10 more)
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01; 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91; have-degree-91 :ARG1 大; have-degree-91 :ARG2 最; have-degree-91 :ARG5 其中; implicit-argument :unit 宗; 算是-01 :ARG1 活动-01; 活动-01; 活动-01 :ARG0 外星人; 活动-01 :place planet; 活动-01 :aspect activity ... (1 more)
  you have, the gold does not: 可-02; 可-02 :aspect state; 可-02 :ARG1 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 宗; None :ARG1 宗; None; None :ARG2 大; None :ARG3 最; 宗 :mod 其中; identity-91 :ARG2 活动; 活动; 活动 :ARG0 外星人 ... (1 more)
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02 :ARG1 consecutive; consecutive; consecutive :op1 有-03; 有-03 :ARG0 and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG3 第一夫人; 第一夫人 :place country; and :op2 外星人; 外星人 :name name; 有-03 :quote 指-02; consecutive :op2 领养-00; 领养-00 ... (4 more)
  you have, the gold does not: and :op1 指-02; 指-02 :ARG1 有-03; 有-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; None :ARG1 person; None; None :ARG2 country; None :ARG3 第一夫人; person :name name; 关系 :companion individual-person; individual-person :mod 外星人; and :op2 领养-01 ... (8 more)
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: 报导-01 :ARG0 刊; 刊; 刊 :mod 该; 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person; individual-person; individual-person :name name; 当-02 :ARG1 总统; 报导-01 :quote 报导-01; 报导-01 :temporal event; event; event :name name; name :op1 "2000" ... (25 more)
  you have, the gold does not: 报导-01 :ARG0 newspaper; newspaper; newspaper :mod 该; 报导-01 :temporal 大选; 大选; 大选 :mod 总统; 大选 :temporal date-entity; date-entity :year 2000; 支持-01 :ARG1 person; person; person :name name; and :op2 注销-01; 注销-01; 注销-01 :aspect performance ... (20 more)
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: but-91 :ARG1 荒唐-01; 周报 :part 内容; but-91 :ARG2 有-06; 编辑 :possessor 周报; identity-91 :ARG1 能力; identity-91; identity-91 :ARG2 点出-01; 点出-01; 点出-01 :ARG0 编辑; 点出-01 :ARG1 and; and; and :op1 荒谬-01; 荒谬-01; 荒谬-01 :ARG0 新闻 ... (11 more)
  you have, the gold does not: but-91 :ARG1 有-06; 编辑 :possessor newspaper; newspaper; 编辑 :mod 也; 也; 能力 :purpose 点出-00; 点出-00; 点出-00 :aspect performance; 点出-00 :ARG0 编辑; 点出-00 :ARG1 None; None; None :op1 荒谬; 荒谬; 荒谬 :possessor 新闻 ... (8 more)
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 刊登-01; 刊登-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 显著-01 :ARG0 位置; 显著-01; 显著-01 :aspect state; 刊登-01 :ARG2 publication; publication; publication :name name ... (17 more)
  you have, the gold does not: 刊登-01 :ARG0 newspaper; newspaper; 位置 :mod 显著; 显著; 刊登-01 :ARG2 复制-01; 复制-01 :aspect performance; 复制-01 :ARG0 苏联; 苏联; 苏联 :place country; country; country :name name; name :op1 "苏联"; 复制-01 :ARG1 person; person ... (10 more)
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01 :ARG1 publication; publication; publication :name name; name :op1 "「"; name :op2 "美国"; name :op3 "买通"; name :op4 "外星人"; name :op5 "去"; name :op6 "追杀"; name :op7 "宾拉登"; name :op8 "」"; publication :unit 篇 ... (7 more)
  you have, the gold does not: 报导-01 :ARG1 买通-01; 买通-01; 买通-01 :aspect performance; 买通-01 :ARG0 country; 买通-01 :ARG1 外星人; 外星人; 买通-01 :purpose 追杀-01; 追杀-01; 追杀-01 :aspect performance; 追杀-01 :ARG0 外星人; 追杀-01 :ARG1 person; person; person :name name; name :op1 "宾拉登" ... (2 more)
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 好事-00 :aspect state; 记者团 :place 墙上; 记者团 :place building; building; building :name name; name :op2 "参议院"; 新闻 :unit 篇; 篇; 新闻 :quant 1; 刊 :part 新闻; 刊; 刊 :mod 该; 该; identity-91 :ARG1 新闻 ... (12 more)
  you have, the gold does not: 墙上 :possessor 记者团; 记者团 :mod 参议院; 参议院; 参议院 :place country; country; country :name name; 新闻 :possessor newspaper; newspaper; 新闻 :topic identity-91; identity-91 :ARG1 参议员; 参议员; 参议员 :quant 12; 参议员 :place country; country ... (6 more)
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 批评-01 :manner 开玩笑-01; 开玩笑-01; 开玩笑-01 :ARG0 记者; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01; 道-01 :ARG0 记者; 道-01 :ARG1 算-02; 算-02; 算-02 :ARG0 新闻; 算-02 :ARG1 外星人 ... (17 more)
  you have, the gold does not: 批评-01 :aspect performance; 批评-01 :ARG1 少算-00; 少算-00; 少算-00 :aspect performance; 少算-00 :ARG0 新闻; 少算-00 :mod 至少; 少算-00 :ARG1 外星人; 外星人 :quant None; None; None :op1 3; None :op2 4; 外星人 :place 参议院; 参议院
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; newspaper :mod 只有; 忽略-01 :aspect performance; 事件 :topic 新闻; 坚持-01 :aspect state; have-temporal-91 :ARG2 转向-01; 小报 :topic 八卦; 小报 :manner 纷纷; 隐私 :possessor 名人
  you have, the gold does not: 坚持-01 :aspect performance; 报导-01 :ARG0 newspaper; 报导-01 :mod 这些; 这些; 事件 :mod 新闻; 忽略-01 :aspect state; 报导-01 :ARG2 为; 为; 为 :op1 媒体; 坚持-01 :temporal 转向-01; 小报 :mod 八卦; 转向-01 :manner 纷纷; 隐私 :possessor person; person ... (4 more)
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: 言-02 :ARG0 individual-person; individual-person; individual-person :name name; implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 刊 :part 新闻; 刊; 刊 :mod 该; 该; 新闻 :unit 篇; 篇; 新闻 :mod 其中; 其中 ... (6 more)
  you have, the gold does not: 言-02 :aspect performance; 言-02 :ARG0 person; person; person :name name; 新闻 :possessor newspaper; newspaper; 新闻 :quant percentage-entity
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: but-91 :ARG1 have-mod-91; but-91 :ARG2 遵循-01; 遵循-01 :ARG0 内容; 新闻 :part 内容; newspaper :part 新闻; newspaper :name name; name; name :op1 "世界"; name :op2 "新闻"; name :op3 "周报"; 报导-01 :manner 格式; 报导-01; 报导-01 :ARG1 新闻; 报导-01 :aspect process ... (20 more)
  you have, the gold does not: s24and; s24and :op1 but-91; but-91 :ARG1 遵循-01; 遵循-01 :aspect state; 遵循-01 :ARG0 新闻; 新闻 :mod 内容; 新闻 :possessor newspaper; 格式 :mod 新闻; 新闻 :mod 报导; 报导; 遵循-01 :mod 仍然; 仍然; 遵循-01 :mod 严格; but-91 :ARG2 have-mod-91 ... (18 more)
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 刊; 刊; 刊 :mod 该; 该; 告诉-01 :ARG1 have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01 :ARG0 新闻; 写-01 :ARG1 新闻; 写-01; 写-01 :ARG0 individual-person; 写-01 :aspect habitual; 看-05 :ARG0 有-04 ... (50 more)
  you have, the gold does not: have-reason-91 :ARG1 告诉-01; 告诉-01 :aspect performance; 编辑 :possessor newspaper; newspaper; 告诉-01 :ARG2 person; person; person :name name; 告诉-01 :ARG1 必须-01; 看-05 :ARG1 新闻; 新闻 :possessor person; person; person :refer-person 3rd; person :refer-number singular; 看-05 :ARG2 有-04 ... (4 more)
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: and; and :op1 回忆-01; 编辑 :unit 位; 位; 编辑 :quant 1; 回忆-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 追-01; 追-01 ... (71 more)
  you have, the gold does not: 编辑 :quant 一位; 一位; 回忆-01 :ARG1 写-01; 写-01 :ARG0 s26p; 写-01 :ARG1 新闻; 新闻 :quote 回忆-01; 写-01 :mod 曾; person :ARG1 写-01; person; person :refer-person 3rd; person :refer-number singular; 回忆-01 :mod 虽然; 虽然
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 怀疑-01 :temporal 从; 从
  you have, the gold does not: 怀疑-01 :polarity -
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: 开始-01 :ARG0 刊; 刊; 刊 :mod 该; identity-91 :ARG1 警语; identity-91; 抛开-01 :ARG1 identity-91; 抛开-01; 抛开-01 :ARG0 者; 者; 读-01 :ARG0 者; 读-01; 抛开-01 :ARG1 信任-01; 信任-01; 信任-01 :ARG0 者 ... (13 more)
  you have, the gold does not: but-91; but-91 :ARG1 开始-01; 开始-01 :aspect performance; 加注-00 :aspect performance; 加注-00 :ARG0 newspaper; newspaper; newspaper :mod 该; 加注-00 :temporal date-entity
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 导致-01 :ARG1 and; and :op1 引用-01; 媒体 :medium 中文; 引用-01 :ARG1 新闻; 新闻; 引用-01 :mod 不明就里; and :op2 报导-01; 报导-01 :ARG1 新闻; 报导-01 :mod 不明就里; 导致-01 :frequency 有时 ... (30 more)
  you have, the gold does not: and :op1 导致-01; 导致-01 :ARG0 看-05; 看-05 :ARG1 有-04; 有-04 :ARG1 thing; thing; thing :mod 这么; 导致-01 :ARG1 引用-01; 媒体 :mod 中文; 媒体 :mod 不明就里; 引用-01 :ARG1 报导-01; 引用-01 :frequency 有时; and :op2 成为-01; 谣言 :mod 网络; and :op3 特别 ... (4 more)
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 著名-01; 著名-01 :ARG0 新闻; 怀孕-01 :aspect process; 著名-01 :mod 其中; have-degree-91 :ARG2 著名-01; have-degree-91; have-degree-91 :ARG3 最; 著名-01 :aspect state
  you have, the gold does not: identity-91 :aspect state; None :ARG1 新闻; None; None :ARG2 著名; 著名; None :ARG3 最; 新闻 :mod 其中; 怀孕-01 :aspect performance
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 木乃伊 :unit 个; 个; 木乃伊 :quant 1; 出土-01 :ARG1 木乃伊; 出土-01; 出土-01 :aspect performance; 响应-01 :ARG1 呼唤-01; 呼唤-01; 呼唤-01 :topic 爱; 呼唤-01 :possessor 人; 人 ... (15 more)
  you have, the gold does not: 表示-01 :ARG1 响应-01; None :ARG1 木乃伊; None; None :aspect performance; 响应-01 :ARG1 呼唤; 呼唤; 呼唤 :possessor 爱; 响应-01 :mod 甚至; 响应-01 :ARG2 怀孕-01; 怀孕-01; 怀孕-01 :aspect performance; 怀孕-01 :ARG0 木乃伊; 怀孕-01 :ARG1 孩子; 孩子 :possessor person ... (4 more)
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: and :op1 历经-01; 历经-01; 历经-01 :ARG0 新闻; 历经-01 :ARG1 and; and; and :op1 报导-01; newspaper :place city; city; city :name name; name; name :op1 "香港"; and :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper ... (34 more)
  you have, the gold does not: and :op1 历经-00; 历经-00; 历经-00 :aspect performance; 历经-00 :ARG0 新闻; 历经-00 :ARG1 报导-01; 流传-01 :aspect performance; 流传-01 :ARG1 新闻; 新闻 :mod 此; 此; intensifier; 流传-01 :mod 甚广; 甚广; and :op3 评为-00; 评为-00 ... (9 more)
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; consecutive :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 拍-01; 拍-01; 拍-01 :ARG0 government-organization; 拍-01 :ARG1 天国; 天国 :place 宇宙; 拍-01 :ARG2 照片; 照片 :unit 张 ... (6 more)
  you have, the gold does not: 引用-01 :ARG1 拍到-01; 拍到-01; 拍到-01 :aspect performance; 拍到-01 :ARG0 government-organization; 拍到-01 :ARG1 照片; 照片 :topic 天国; 天国 :mod 宇宙; 拍到-01 :temporal date-entity; 拍到-01 :mod 早; 早
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: and :op1 摄-00; 摄-00; 摄-00 :ARG0 government-organization; 摄-00 :ARG2 照; 照 :unit 张; 张; 照 :mod 这; 这; 照 :topic 城市; 散发-01 :ARG0 城市; 散发-01; 散发-01 :ARG1 光芒; 光芒; 光芒 :mod 璀璨 ... (46 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 照; 照 :mod 城市; identity-91 :ARG2 摄得-00; 摄得-00; 摄得-00 :aspect performance; 摄得-00 :ARG0 government-organization; 摄得-00 :instrument 望远镜; 望远镜; 望远镜 :mod 哈伯; 哈伯; 摄得-00 :temporal 前 ... (14 more)
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 引用-01 :ARG1 implicit-argument; implicit-argument; 引用-01 :aspect performance ... (94 more)
  you have, the gold does not: empty
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 引用-01; and :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :aspect performance; and :op2 刊载-01; newspaper; 酷似-01 :ARG0 照片; 酷似-01; 酷似-01 :ARG1 脸庞; 脸庞 :mod 狰狞 ... (12 more)
  you have, the gold does not: 引用-01 :ARG1 刊载-01; 照片 :place 巴格达; 巴格达; 巴格达 :mod 上空; 刊载-01 :manner 大篇幅; 大篇幅; 刊载-01 :ARG2 照片; 照片; 酷似-00 :ARG1 照片; 酷似-00; 酷似-00 :aspect state; 照片 :ARG2 脸庞; 脸庞 :possessor 撒旦魔; 撒旦魔 :mod 狰狞
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: identity-91 :ARG1 标题; 标题 :mod 大; 文 :part 标题; 文 :mod 该; 该; 出现-01 :ARG0 country; country; country :name name; name; name :op1 "伊拉克"; 脸庞 :part 撒旦魔; 出现-01 :aspect state
  you have, the gold does not: identity-91 :ARG1 文; 文 :mod 大; 大 :mod 标题; 大 :possessor 该文; 该文; 出现-01 :aspect performance; 脸庞 :topic 撒旦魔; 出现-01 :place 伊拉克; 伊拉克
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 刊登-01 :ARG1 右下角; 右下角 :part 文; 文; 文 :mod 该; 该; 刊登-01 :ARG2 照片; 照片 :topic individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; country; country :name name ... (8 more)
  you have, the gold does not: 刊登-01 :ARG0 newspaper; newspaper; newspaper :mod 该文; 该文; 刊登-01 :ARG1 照片; 照片 :possessor person; person; person :name name; 前-00 :ARG1 照片; 前-00; 刊登-01 :mod 特意; 刊登-01 :mod 同时; 刊登-01 :location 右下角
Sentence 40 (《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ，)
  the gold has, you do not: 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 and; and :op1 拍到-01; 拍到-01 :ARG1 卫星云图; 卫星云图; 卫星云图 :topic planet; planet; planet :name name; name :op1 "地球"; 卫星云图 :quant 1; 卫星云图 :unit 张; 拍到-01 :quote 报导-01; and :op2 现-01 ... (87 more)
  you have, the gold does not: and :op1 引用-01; 引用-01 :ARG1 拍到-01; 拍到-01 :ARG1 云图; 云图; 云图 :quant 1; 云图 :unit 张; 云图 :mod 卫星; 卫星; 云图 :mod 地球; 地球; 拍到-01 :ARG2 脸孔; 脸孔 :mod 撒旦; 惊现-01 :ARG1 脸孔; 惊现-01 ... (24 more)
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: but-91; but-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "柯林顿"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; country; country :name name; name ... (59 more)
  you have, the gold does not: 认为-01 :aspect performance; 认为-01 :polarity -; 认为-01 :ARG0 government; government; government :mod 当局; 认为-01 :ARG1 照片; 照片 :mod 意义; 照片 :polarity -
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: name :op1 "人民报"; name :op1 "大纪元"; name :op2 "时报"; and :op3 newspaper; newspaper; newspaper :name name; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 引起-01; 引起-01 :ARG1 轩然大波; have-reason-91 :ARG2 and; and :op1 发现-01 ... (24 more)
  you have, the gold does not: and :op1 引用-01; name :op1 "《"; name :op2 "人民报"; name :op3 "》"; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; and :op3 television; television; television :name name; 引用-01 :ARG1 发现-01; 发现-01 :ARG0 person; 植入-01 :ARG1 芯片 ... (18 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "．"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 academic-organization; academic-organization; academic-organization :name name; name :op1 "俄罗斯"; name :op2 "应用"; name :op3 "飞碟学"; name :op4 "学会"; have-org-role-91 :ARG3 会长 ... (48 more)
  you have, the gold does not: 称-02 :ARG0 person; person; person :name name; name :op2 "·"; 称-02 :ARG1 进行-04; 进行-04; 进行-04 :aspect performance; 进行-04 :ARG0 person; person; person :mod 法国; 法国; 科学家 :ARG0 person; 科学家 :mod 曾; 进行-04 :ARG1 检查-00 ... (13 more)
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 公布-01; 公布-01 :ARG0 科学家; 科学家 :place country-region; country-region; country-region :name name; name; name :op1 "前"; name :op2 "苏联"; identity-91 :ARG1 消息; identity-91; identity-91 :ARG2 停放-01; 轰炸机 :place country ... (35 more)
  you have, the gold does not: 引用-01 :ARG1 公布-01; 公布-01 :ARG0 person; person; person :mod 前苏联; 前苏联; 科学家 :ARG0 person; 消息 :mod 惊人; 消息 :mod 十分; 十分; 公布-01 :ARG2 停放-01; 轰炸机 :mod 二战; 二战; 轰炸机 :possessor 美国; 美国 ... (8 more)
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 得知-01 :ARG0 科学家; 科学家 :place country-region; country-region; country-region :name name; name; name :op1 "前"; name :op2 "苏联"; 消息 :mod 这个; 这个; 得知-01 :ARG2 照片; 发回-01 :ARG1 照片; 发回-01; 发回-01 :ARG3 卫星; 人造-01 :ARG0 卫星 ... (6 more)
  you have, the gold does not: 得知-01 :ARG0 person; person; person :mod 前苏联; 前苏联; 科学家 :ARG0 person; 发回-00 :ARG1 消息; 发回-00; 发回-00 :aspect performance; 发回-00 :ARG0 卫星; 卫星 :mod 人造; 人造; 发回-00 :ARG1 照片; 得知-01 :source person
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: 显示-01; 显示-01 :ARG0 照片; 照片; 显示-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :ARG0 and; and; and :op1 上; 上; 上 :op1 机身; 机身; 飞机 :part 机身 ... (44 more)
  you have, the gold does not: empty
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: but-91; but-91 :ARG1 消失-01; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name; name; name :op1 "月球"; 大惑不解-01 :cause 消失-01; 大惑不解-01; 大惑不解-01 :ARG0 科学家 ... (4 more)
  you have, the gold does not: 飞机 :quant 1; 飞机 :unit 架; 架; 消失-01 :source 月球山; 月球山; 令-01 :ARG1 消失-01; 令-01; 令-01 :aspect state; 令-01 :ARG0 科学家; 令-01 :ARG1 大惑不解; 大惑不解; 大惑不解 :mod 大; 大
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 诅咒-01; 诅咒-01 :ARG0 人; 人; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "犹太" ... (51 more)
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name; 引用-01 :ARG1 拒绝-01; 拒绝-01 :ARG0 person; person; person :name name; 拒绝-01 :ARG1 签证; 签证 :quant 500; 500; 签证 :unit 名; 签证 :mod 犹太人; 犹太人; 送-01 :ARG1 签证 ... (14 more)
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 引用-01 :ARG0 and; and :op2 newspaper; name :op1 "《"; name :op2 "自由"; name :op3 "时报"; name :op4 "》"; 报导-01 :ARG1 and; and; and :op1 据-02; 据-02; 据-02 :ARG1 报导-01; 报导-01; newspaper; newspaper :name name ... (60 more)
  you have, the gold does not: and :op2 引用-01; 引用-01 :ARG0 newspaper; 报导-01 :ARG1 传-01; 传-01 :aspect performance; 传-01 :ARG0 terrorist; terrorist; terrorist :mod 恐怖; 恐怖; 下令-01 :ARG0 terrorist; 下令-01 :ARG1 勾引-01; 勾引-01 :aspect performance; 美女 :mod 艾滋; 艾滋; 美女 :mod 身染 ... (7 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: and; and :op1 引用-01; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 卖-01; 卖-01; 卖-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; name :op1 "美国"; have-org-role-91 :ARG3 总统 ... (47 more)
  you have, the gold does not: 报导-01 :ARG0 newspaper; 报导-01 :ARG1 卖-04; 卖-04; 卖-04 :aspect performance; 卖-04 :ARG0 person; person; person :name name; 卖-04 :ARG1 夏威夷; 夏威夷; 地名 :ARG1 夏威夷; 地名; 卖-04 :ARG2 日本; 日本; 日本 :place country ... (11 more)
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: and :op1 newspaper; newspaper; newspaper :name name; and :op3 newspaper; newspaper; newspaper :name name; and :op4 等; 等; 引用-01 :ARG1 报导-01; 报导-01; 形容-01 :ARG0 报导-01; 形容-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 开除-01 ... (43 more)
  you have, the gold does not: and :op1 company; company; company :name name; and :op3 organization; organization; organization :name name; 引用-01 :ARG1 形容-01; 形容-01 :ARG0 and; 形容-01 :ARG1 开除-01; 开除-01 :ARG0 person; person; person :mod 白宫; 白宫; person :mod 安全 ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (发行-01(s1) :overlap 报导-01(s1)); (author :full-affirmative 停止-01(s1)); (author :full-affirmative 发行-01(s1)); (author :full-affirmative 报导-01(s1)); (document-creation-time :before 综合-01(s2)); (综合-01(s2) :overlap 经-01(s2)); (经-01(s2) :overlap 查证-01(s2)); (author :partial-affirmative 查证-01(s2)); (author :full-negative 经-01(s2)); (newspaper(s1) :same-entity 周报(s2)); (document-creation-time :before 拥有-01(s3)); (拥有-01(s3) :overlap 属-02(s3)); (author :full-affirmative 属-02(s3)); (周报(s2) :same-entity 周报(s3)); (document-creation-time :depends-on 停刊-01(s4)); (停刊-01(s4) :overlap 继续-01(s4)); (继续-01(s4) :overlap 发行-01(s4)); (author :full-affirmative 发行-01(s4)); (周报(s3) :same-entity newspaper(s4)); (document-creation-time :depends-on 称为-01(s5)); (称为-01(s5) :overlap 富-01(s5)); (author :full-affirmative 富-01(s5)); (newspaper(s4) :same-entity 周报(s5)); (周报(s5) :same-entity newspaper(s6)); (document-creation-time :before 创立-01(s7)) ... (602 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (author :full-negative 查证-01(s2)); (newspaper(s1) :same-entity newspaper(s2)); (newspaper(s2) :same-entity newspaper(s3)); (newspaper(s3) :same-entity newspaper(s4)); (newspaper(s4) :same-entity newspaper(s5)); (document-creation-time :before 创刊-01(s6)); (newspaper(s5) :same-entity newspaper(s6)); (创刊-01(s6) :before 创立-01(s7)); (newspaper(s7) :same-entity newspaper(s8)); (创刊-01(s6) :before 达到-01(s9)); (newspaper(s8) :same-entity newspaper(s9)); (达到-01(s9) :before 跌至-00(s10)); (author :full-affirmative 跌至-00(s10)); (newspaper(s9) :same-entity newspaper(s10)); (跌至-00(s10) :before 停止-01(s11)); (停止-01(s11) :before 继续-01(s11)); (停刊-01(s4) :after 停止-01(s11)); (newspaper(s10) :same-entity newspaper(s11)); (author :full-affirmative 可-02(s14)); (person(s13) :same-entity person(s19)); (person(s19) :same-entity newspaper(s22)); (author :full-negative 怀疑-01(s27)); (newspaper(s22) :same-entity newspaper(s27)); (newspaper(s27) :same-entity newspaper(s28)); (newspaper(s25) :same-entity newspaper(s28)); (author :full-affirmative identity-91(s30)); (author :full-affirmative and(s40)) ... (4 more)

### Differences between run 2 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 发行-01 :ARG1 小报; 停止-01 :aspect state; 发行-01 :aspect habitual; 小报 :quant 1; 小报 :unit 份; 份; 闻名-01 :ARG1 小报; 闻名-01; 闻名-01 :reason 报导-01; 报导-01; 报导-01 :ARG0 小报; 报导-01 :ARG1 and; and :op1 and; and ... (14 more)
  you have, the gold does not: and :op1 identity-91; 停止-01 :ARG1 小报; 停止-01 :aspect performance; 发行-01 :aspect performance; 发行-01 :ARG0 newspaper
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: 专栏 :mod 各式各样; 专栏 :mod 奇怪; 综合-01 :aspect habitual; and :op2 经-01; 经-01; 经-01 :ARG0 内容; 经-01 :ARG1 程序; identity-91 :ARG0 程序; identity-91; identity-91 :ARG1 查证-01; 查证-01 :ARG1 新闻; 查证-01 :aspect process; 经-01 :mod 都; 都 ... (1 more)
  you have, the gold does not: 综合-01 :aspect performance; and :op2 查证-01; 查证-01 :aspect performance; 查证-01 :polarity -; 查证-01 :ARG1 内容; 查证-01 :manner 程序; 程序 :mod 新闻
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 节目 :medium 电视; 属-02 :ARG0 节目; 属-02; 属-02 :ARG1 周报; 属-02 :aspect state; 拥有-01 :temporal 曾经
  you have, the gold does not: 节目 :mod 电视; belong-91 :ARG1 节目; belong-91; belong-91 :aspect state; belong-91 :ARG2 周报; 拥有-01 :mod 曾经
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: newspaper :part 纸本; 发行-01 :ARG1 网络版; 网络版
  you have, the gold does not: 纸本 :possessor newspaper; 发行-01 :ARG0 newspaper; 发行-01 :ARG1 版; 版; 版 :mod 网络; 网络
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: 富-01 :aspect state; 报纸 :temporal 上; 上; 上 :op1 历史; 历史; 历史 :place country; 称为-01 :aspect performance
  you have, the gold does not: 称为-01 :aspect state; 报纸 :place country; have-degree-91 :aspect state
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; 创立-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 人; 人; 创始-00 :ARG0 人; 创始-00 :aspect performance; 创立-01 :ARG1 版面; newspaper :part 版面 ... (18 more)
  you have, the gold does not: have-reason-91 :ARG1 创立-01; 创立-01 :ARG0 person; person; 创始-00 :ARG0 person; person :name name; 创立-01 :ARG1 newspaper; newspaper :mod 版面; 创立-01 :purpose 运用-01; 运用-01 :aspect process; 运用-01 :ARG0 person; 遗留-01 :aspect state; 创立-01 :purpose 容纳-01; 容纳-01 :ARG0 newspaper; 改为-01 :ARG0 newspaper
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01; 成-01 :ARG0 印刷-01; 印刷-01 :manner 黑白; 印刷-01 :aspect habitual; 成-01 :ARG1 特色; 特色 :possessor 刊; 刊; 刊 :mod 该; 成-01 :mod 也; 成-01 :aspect performance
  you have, the gold does not: 成为-01; 成为-01 :aspect performance; 成为-01 :ARG0 印刷-01; 印刷-01 :aspect state; 印刷-01 :mod 黑白; 成为-01 :ARG1 特色; 特色 :possessor 刊物; 刊物; 刊物 :mod 该; 成为-01 :mod 也
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: 发行-01 :ARG1 newspaper; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 1200000; have-quant-91 :unit 份
  you have, the gold does not: 发行-01 :aspect habitual; 发行-01 :ARG0 newspaper; 达到-01 :ARG1 份; 份 :quant 1200000
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 发行-01 :ARG1 刊; 刊; 刊 :mod 该; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 83000; have-quant-91 :unit 份
  you have, the gold does not: 发行-01 :aspect habitual; 发行-01 :ARG0 刊物; 刊物; 刊物 :mod 该; 跌-01 :ARG3 份; 份 :quant 83000
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 母; 发行-01 :ARG0 company; 发行-01 :aspect process; 继续-01 :ARG0 网络版; 网络版; 周报 :part 网络版; 周报; 生存-01 :ARG0 网络版; 生存-01 :aspect state; 继续-01 :temporal date-entity
  you have, the gold does not: company :mod 母; 发行-01 :aspect performance; 生存-01 :aspect activity; 生存-01 :ARG0 版; 版; 版 :mod 网络; 网络; 版 :possessor newspaper; 继续-01 :mod 仍; 仍
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: but-91 :ARG1 and; and; and :op1 宣称-01; have-mod-91 :ARG1 报导-01; have-mod-91 :mod 都; 都; have-mod-91 :quote 宣称-01; and :op2 identity-91; identity-91; identity-91 :ARG1 标语; 标语; 标语 :possessor newspaper; identity-91 :ARG2 报导-01; 报导-01 ... (19 more)
  you have, the gold does not: but-91 :ARG1 报导-01; 报导-01 :ARG1 报导; 报导; 报导 :quant 大部分; 报导-01 :purpose 博君一笑-00; 博君一笑-00; 博君一笑-00 :aspect process; but-91 :ARG2 宣称-01; have-mod-91 :ARG1 报导; 报导; 报导 :possessor newspaper
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: and :op1 报导-01; and :op6 等; 等; 出现-01 :ARG0 人物; 出现-01 :ARG1 中; 中; 中 :op1 新闻; 出现-01 :frequency 重复; 出现-01 :aspect habitual; name :op1 "外星人"; name :op2 "P"; name :op3 "'"; name :op4 "Lod"; and :op3 等 ... (1 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :aspect state; have-91 :ARG1 person; have-91 :ARG2 题材; name :op1 "P"; name :op2 "'"; name :op3 "Lod"; 出现-01 :ARG1 人物; 出现-01 :aspect performance; 出现-01 :place 新闻; 出现-01 :mod 重复
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01; 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91 :ARG1 大; have-degree-91 :ARG2 最; have-degree-91 :ARG5 其中; 其中; implicit-argument :unit 宗; 算是-01 :ARG1 活动-01; 活动-01; 活动-01 :ARG0 外星人; 活动-01 :place planet; planet ... (5 more)
  you have, the gold does not: 可-02; 可-02 :aspect state; 可-02 :ARG1 算-01; 算-01; 算-01 :aspect state; 算-01 :ARG0 宗; have-degree-91 :ARG1 宗; have-degree-91 :aspect state; have-degree-91 :ARG2 大; have-degree-91 :ARG3 最; 算-01 :ARG1 活动; 活动; 活动 :ARG0 外星人; 活动 :mod 地球 ... (1 more)
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02 :ARG1 consecutive; consecutive; consecutive :op1 有-03; 有-03 :ARG0 and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG3 第一夫人; 第一夫人 :place country; country; country :name name; name :op1 "美国"; and :op2 外星人; 外星人 ... (12 more)
  you have, the gold does not: and :op1 指-02; 指-02 :mod 就; 就; 指-02 :ARG1 有-03; 有-03 :ARG1 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 第一夫人; 有-03 :ARG2 individual-person; 有-03 :mod 暧昧; and :op2 领养-01; 领养-01 ... (7 more)
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: 报导-01 :ARG0 刊; 刊; 刊 :mod 该; 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person; individual-person; individual-person :name name; 当-02 :ARG1 总统; 支持-01 :aspect state; 报导-01 :quote 报导-01; 报导-01 :temporal event; event; event :name name ... (28 more)
  you have, the gold does not: 报导-01 :ARG0 刊物; 刊物; 刊物 :mod 该; 支持-01 :aspect performance; 支持-01 :ARG1 当上-01; 当上-01; 当上-01 :aspect performance; 当上-01 :ARG1 person; person; person :name name; 当上-01 :ARG2 总统; 支持-01 :quote 报导-01; 报导-01 :temporal 大选; 大选 ... (26 more)
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: but-91 :ARG1 荒唐-01; 荒唐-01; 荒唐-01 :ARG0 内容; 周报 :part 内容; 荒唐-01 :aspect state; but-91 :ARG2 有-06; 有-06 :ARG1 能力; 能力; identity-91 :ARG1 能力; identity-91; identity-91 :ARG2 点出-01; and :op1 荒谬-01; 荒谬-01; 荒谬-01 :ARG0 新闻 ... (11 more)
  you have, the gold does not: but-91 :ARG1 有-06; 有-06 :ARG1 点出-01; 点出-01 :aspect performance; and :op1 荒谬; 荒谬; and :op2 可笑; 可笑; 点出-01 :mod 也; 也; but-91 :ARG2 have-mod-91; have-mod-91; have-mod-91 :aspect state; have-mod-91 :ARG1 内容; 内容 :possessor 周报 ... (2 more)
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 刊登-01; 刊登-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 显著-01 :ARG0 位置; 显著-01; 显著-01 :aspect state; 刊登-01 :ARG2 publication; publication; publication :name name ... (14 more)
  you have, the gold does not: 刊登-01 :ARG0 周报; 周报; 位置 :mod 显著; 显著; 刊登-01 :ARG2 文章; 文章; 文章 :quant 1; 文章 :unit 篇; 文章 :topic 复制-01; 复制-01 :aspect performance; 复制-01 :ARG0 苏联; 苏联; 复制-01 :ARG1 person; person ... (10 more)
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01 :ARG1 publication; publication; publication :name name; name :op1 "「"; name :op2 "美国"; name :op3 "买通"; name :op4 "外星人"; name :op5 "去"; name :op6 "追杀"; name :op7 "宾拉登"; name :op8 "」"; publication :unit 篇 ... (7 more)
  you have, the gold does not: 报导-01 :ARG1 买通-01; 买通-01; 买通-01 :aspect performance; 买通-01 :ARG0 country; 买通-01 :ARG1 外星人; 外星人; 买通-01 :ARG2 追杀-01; 追杀-01; 追杀-01 :aspect performance; 追杀-01 :ARG0 外星人; 追杀-01 :ARG1 person; person; person :name name; name :op1 "宾拉登" ... (3 more)
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 好事-00 :aspect state; 贴到-01 :ARG1 墙上; 墙上; 记者团 :place 墙上; 记者团; 记者团 :place building; building; building :name name; name :op2 "参议院"; 贴到-01 :ARG2 新闻; 新闻 :unit 篇; 篇; 新闻 :quant 1; 刊 :part 新闻 ... (16 more)
  you have, the gold does not: 好事-00 :aspect performance; 贴到-01 :ARG1 新闻; 新闻 :possessor 刊物; 刊物; 刊物 :mod 该; 新闻 :topic identity-91; identity-91 :ARG1 参议员; 参议员; 参议员 :quant 12; 参议员 :unit 位; 位; 参议员 :place country; country; country :name name ... (11 more)
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 批评-01 :manner 开玩笑-01; 开玩笑-01; 开玩笑-01 :ARG0 记者; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01; 道-01 :ARG0 记者; 道-01 :ARG1 算-02; 算-02; 算-02 :ARG0 新闻; 算-02 :ARG1 外星人 ... (14 more)
  you have, the gold does not: 批评-01 :aspect performance; 批评-01 :ARG1 少算-00; 少算-00; 少算-00 :aspect performance; 少算-00 :ARG0 新闻; 少算-00 :ARG1 外星人; 外星人 :quant or; 外星人 :place 参议院; 参议院; 少算-00 :mod 至少
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; newspaper :mod 只有; 事件 :topic 新闻; 坚持-01 :aspect state; have-temporal-91 :ARG2 转向-01; 小报 :topic 八卦; 小报 :mod 其他; 小报 :manner 纷纷
  you have, the gold does not: 坚持-01 :aspect performance; 报导-01 :ARG0 newspaper; 事件 :mod 新闻; 坚持-01 :mod 只有; 坚持-01 :mod 仍; 仍; 坚持-01 :temporal 转向-01; 小报 :quant 其他; 小报 :mod 八卦; 转向-01 :manner 纷纷
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: 言-02 :ARG0 individual-person; individual-person; individual-person :name name; implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 刊 :part 新闻; 刊; 刊 :mod 该; 该; 新闻 :quant 数; 数; 数 :op1 100; 新闻 :unit 篇 ... (8 more)
  you have, the gold does not: 言-02 :aspect performance; 言-02 :ARG0 person; person; person :name name; 虚构-01 :aspect performance; 新闻 :quant percentage-entity; 言-02 :quote 言-02
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: but-91 :ARG1 have-mod-91; but-91 :ARG2 遵循-01; 内容; 新闻 :part 内容; newspaper :part 新闻; 报导-01 :manner 格式; 报导-01; 报导-01 :ARG1 新闻; 报导-01 :aspect process; 有-03 :ARG0 格式; 有-03; 用语 :ARG0 有-03; 用语; 常见-01 :ARG0 用语 ... (13 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 遵循-01; 内容 :possessor newspaper; 格式 :mod 报导; 报导; 格式 :mod 新闻; 遵循-01 :mod 仍然; 仍然; 遵循-01 :mod 严格; but-91 :ARG2 have-mod-91; and :op2 have-91; have-91; have-91 :aspect state; have-91 :ARG1 内容 ... (6 more)
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 刊; 刊; 刊 :mod 该; 告诉-01 :ARG1 have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01 :ARG0 新闻; 写-01 :ARG1 新闻; 写-01; 写-01 :ARG0 individual-person; 写-01 :aspect habitual; 看-05 :ARG0 有-04; 有-04 ... (38 more)
  you have, the gold does not: have-reason-91 :ARG1 告诉-01; 告诉-01 :aspect performance; 编辑 :possessor 刊物; 刊物; 刊物 :mod 该; 告诉-01 :ARG2 person; person; person :name name; 告诉-01 :ARG1 必须-01; 看-05 :ARG0 新闻; 新闻 :possessor person; person; person :refer-person 3rd; person :refer-number singular ... (22 more)
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: 回忆-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 追-01; 追-01; 追-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 追-01 :ARG1 侏儒 ... (62 more)
  you have, the gold does not: 回忆-01 :ARG1 写-01; 写-01 :ARG1 新闻; 虚构-01 :aspect state; 回忆-01 :temporal 受访-00; 受访-00; 受访-00 :aspect performance; 受访-00 :ARG0 编辑; but-91 :ARG1 必须-01; 必须-01 :ARG1 写-01; 写-01; 写-01 :aspect process; 写-01 :ARG1 exist-91; exist-91; exist-91 :aspect state ... (10 more)
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 真实性 :possessor 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :aspect habitual; 怀疑-01 :temporal 从; 从
  you have, the gold does not: 怀疑-01 :polarity -; 真实性 :possessor 报导; 报导; 报导 :possessor newspaper
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: 开始-01 :ARG0 刊; 刊; 刊 :mod 该; identity-91 :ARG1 警语; identity-91; 抛开-01 :ARG1 identity-91; 抛开-01 :ARG0 者; 者; 读-01 :ARG0 者; 读-01; 信任-01 :ARG0 者; 信任-01 :aspect process; 抛开-01 :temporal 暂时; 暂时 ... (8 more)
  you have, the gold does not: 开始-01 :aspect performance; 开始-01 :ARG0 刊物; 刊物; 刊物 :mod 该; 加注-00 :aspect performance; 加注-00 :ARG0 刊物; 抛开-01 :ARG1 警语; 抛开-01 :aspect performance; 抛开-01 :ARG0 person; person; person :refer-number plural; 读者 :ARG0 person; 读者; 信任-01 :aspect state ... (5 more)
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 媒体 :medium 中文; 引用-01 :ARG1 新闻; 引用-01 :mod 不明就里; 引用-01 :aspect performance; and :op2 报导-01; 报导-01; 报导-01 :ARG0 媒体; 报导-01 :ARG1 新闻; 报导-01 :mod 不明就里; 报导-01 :aspect performance; 导致-01 :frequency 有时 ... (25 more)
  you have, the gold does not: have-reason-91 :aspect state; have-reason-91 :ARG1 导致-01; 导致-01 :ARG0 新闻; 新闻 :possessor newspaper; 引用-01 :aspect habitual; 媒体 :mod 中文; 媒体 :mod 不明就里; 引用-01 :ARG1 报导; 报导; and :op2 成为-01; 成为-01 :ARG0 报导; 谣言 :mod 网络; have-reason-91 :ARG2 看-05; 看-05 :ARG1 exist-91 ... (5 more)
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 著名-01; 著名-01 :ARG0 新闻; identity-91 :ARG2 怀孕-01; 怀孕-01 :aspect process; 著名-01 :mod 其中; 其中; have-degree-91 :ARG2 著名-01; 著名-01 :aspect state
  you have, the gold does not: identity-91 :aspect state; have-degree-91 :ARG1 新闻; have-degree-91 :aspect state; have-degree-91 :ARG2 著名; 著名; identity-91 :ARG2 新闻; 新闻; 新闻 :topic 怀孕-01; 怀孕-01 :aspect performance
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 木乃伊 :unit 个; 个; 响应-01 :ARG1 呼唤-01; 呼唤-01; 呼唤-01 :topic 爱; 爱; 呼唤-01 :possessor 人; 人; 看守-01 :ARG0 人; 看守-01; 看守-01 :ARG1 博物馆 ... (12 more)
  you have, the gold does not: 表示-01 :ARG1 and; and; and :op1 响应-01; 响应-01 :ARG1 呼唤; 呼唤; and :op2 怀孕-01; 怀孕-01; 怀孕-01 :aspect performance; 怀孕-01 :ARG0 木乃伊; 怀孕-01 :ARG1 孩子; 孩子 :possessor person; person; 看守-00 :ARG0 person; 看守-00 ... (2 more)
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: and :op1 历经-01; 历经-01; 历经-01 :ARG0 新闻; 新闻 :mod 此; 此; 历经-01 :ARG1 and; newspaper :place city; city; city :name name; and :op2 报导-01; 报导-01 :ARG0 newspaper; newspaper; newspaper :name name; newspaper :place country ... (27 more)
  you have, the gold does not: and :op1 历经-00; 历经-00; 历经-00 :aspect performance; 历经-00 :ARG0 新闻; 新闻 :mod 该; 该; 历经-00 :ARG1 and; newspaper :place country-region; country-region; country-region :name name; 报导-01 :op2 报导-01; 报导-01 :ARG0 company; company; company :name name ... (14 more)
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; consecutive :op2 报导-01; 报导-01 :ARG0 newspaper; 拍-01 :ARG1 天国; 天国 :place 宇宙; 拍-01 :quote 报导-01
  you have, the gold does not: and; and :op1 引用-01; 引用-01 :ARG1 报导-01; 照片 :topic 天国; 天国 :mod 宇宙; 拍-01 :mod 早; 早
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: and :op1 摄-00; 摄-00; 摄-00 :ARG0 government-organization; 摄-00 :ARG2 照; 照; 照 :unit 张; 照 :mod 这; 这; 照 :topic 城市; 散发-01 :ARG0 城市; 散发-01; 散发-01 :ARG1 光芒; 光芒; 光芒 :mod 璀璨 ... (35 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :aspect state; identity-91 :mod 据传; identity-91 :ARG1 照片; 照片; 照片 :quant 1; 照片 :unit 张; 照片 :topic 城市; identity-91 :ARG2 摄-01; 摄-01; 摄-01 :aspect performance; 摄-01 :ARG0 government-organization; 摄-01 :ARG1 照片 ... (22 more)
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: 引用-01 :ARG1 implicit-argument; implicit-argument; and :ARG1 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 and; and; and :op1 公布-01; 公布-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op4 "博士"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 天文学家 ... (62 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 公布-01; 公布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 天文学家; 天文学家 :mod 美国; 美国; 公布-01 :ARG1 发现-01; 发现-01 :ARG0 person; 发现-01 :ARG1 轰炸机; 失踪-01 :ARG1 轰炸机 ... (6 more)
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and :op1 and; and; and :op2 报导-01; 报导-01 :ARG0 newspaper; and :op2 刊载-01; 刊载-01 :ARG0 newspaper; newspaper; 酷似-01 :ARG0 照片; 酷似-01; 酷似-01 :ARG1 脸庞; 脸庞; 脸庞 :mod 狰狞; 狰狞; 撒旦魔 :part 脸庞 ... (12 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 刊载-01; 照片 :location 上空; 上空 :op1 巴格达; 巴格达; 刊载-01 :manner 大篇幅; 大篇幅
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 标题; 文 :part 标题; identity-91 :ARG2 出现-01; 出现-01 :ARG0 country; 脸庞 :part 撒旦魔; 出现-01 :aspect state; identity-91 :aspect state
  you have, the gold does not: 为-01; 为-01 :aspect state; 为-01 :ARG0 标题; 标题 :possessor 文; 为-01 :ARG1 出现-01; 出现-01 :aspect performance; 脸庞 :possessor 撒旦魔; 出现-01 :place country
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 刊登-01 :ARG1 右下角; 右下角; 右下角 :part 文; 照片 :topic individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 country; country; country :name name; name; name :op1 "伊拉克"
  you have, the gold does not: 刊登-01 :ARG0 文; 刊登-01 :ARG1 角; 角; 角 :mod 右下; 右下; 照片 :topic person; person; person :name name; have-org-role-91 :ARG1 person
Sentence 40 (《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ，)
  the gold has, you do not: 报导-01 :ARG1 and; and :op1 拍到-01; 拍到-01; 拍到-01 :ARG0 government-organization; 拍到-01 :ARG1 卫星云图; 卫星云图; 卫星云图 :topic planet; planet; planet :name name; name; name :op1 "地球"; 卫星云图 :quant 1; 卫星云图 :unit 张; 张 ... (68 more)
  you have, the gold does not: and :op1 引用-01; 报导-01 :ARG1 拍-01; 拍-01; 拍-01 :aspect performance; 拍-01 :ARG0 government-organization; 拍-01 :ARG1 云图; 云图; 云图 :mod 卫星; 卫星; 云图 :topic 地球; 地球; 拍-01 :ARG2 惊现-01; 惊现-01; 惊现-01 :aspect performance ... (35 more)
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: but-91; but-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 country; country; country :name name; name :op1 "美国"; 要求-03 :ARG1 consecutive; consecutive; consecutive :op1 复制-01 ... (41 more)
  you have, the gold does not: have-concession-91; have-concession-91 :aspect state; have-concession-91 :ARG1 要求-02; 要求-02; 要求-02 :aspect performance; 要求-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 要求-02 :ARG1 复制-01; 复制-01 :recipient and; and :op1 person; person; person :name name ... (22 more)
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: name :op1 "人民报"; name :op1 "大纪元"; name :op2 "时报"; and :op3 newspaper; newspaper; newspaper :name name; name; name :op1 "新唐人"; name :op2 "电视"; 报导-01 :ARG1 have-reason-91; have-reason-91 :ARG2 and; and :op1 发现-01; 植入-00 :ARG1 芯片; 植入-00 ... (25 more)
  you have, the gold does not: and :op1 引用-01; name :op1 "《"; name :op2 "人民报"; name :op3 "》"; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; and :op3 电视; 电视; 电视 :mod 新唐人; 新唐人; 报导-01 :ARG1 发现-01; 发现-01 :ARG0 and ... (17 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "．"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 academic-organization; academic-organization; academic-organization :name name; name :op1 "俄罗斯"; name :op2 "应用"; name :op3 "飞碟学"; name :op4 "学会"; have-org-role-91 :ARG1 individual-person; have-org-role-91 ... (29 more)
  you have, the gold does not: 称-02 :ARG0 person; person; person :name name; name :op2 "·"; have-org-role-91 :ARG1 person; 会长 :mod 学会; 学会; 学会 :mod 飞碟学; 飞碟学; 遗骸 :possessor person; person; person :name name; 检查-01 :mod 曾; 解释-01 :aspect performance ... (4 more)
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 公布-01 :ARG0 科学家; 科学家 :place country-region; country-region; country-region :name name; name :op1 "前"; name :op2 "苏联"; identity-91 :ARG1 消息; identity-91; identity-91 :ARG2 停放-01; 停放-01; 停放-01 :ARG1 轰炸机; 轰炸机; 轰炸机 :place country; name ... (40 more)
  you have, the gold does not: and; and :op1 引用-01; 公布-01 :ARG0 person; person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 科学家; 科学家 :place country; name :op1 "前苏联"; 消息 :mod 惊人; 消息 :mod 十分; 十分
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 得知-01 :ARG0 科学家; 科学家 :place country-region; country-region; country-region :name name; name :op1 "前"; name :op2 "苏联"; 照片 :quant 1; 照片 :unit 组; 组; 发回-01 :ARG3 卫星; 人造-01 :ARG0 卫星; 人造-01; 人造-01 :aspect state; 发回-01 :quote implicit-predicate ... (2 more)
  you have, the gold does not: 得知-01 :ARG0 person; person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 科学家; 科学家 :place country; country; country :name name; name :op1 "前苏联"; 照片 :quant 一组; 一组; 发回-01 :ARG0 卫星; 卫星 :mod 人造; 人造
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: and :op1 exist-91; exist-91; exist-91 :ARG0 and; and; and :op1 上; 上; 上 :op1 机身; 飞机 :part 机身; 飞机 :mod 这; 这; 飞机 :unit 架; 架; and :op2 上; 上 ... (25 more)
  you have, the gold does not: 显示-01 :aspect performance; and :op1 but-91; but-91 :ARG1 have-91; have-91; have-91 :aspect state; have-91 :ARG1 飞机; 飞机 :mod 这架; 这架; 机身 :part 飞机; 机翼 :part 飞机; 标志 :ARG1 飞机; 标志 :mod 明显; 明显; have-91 :ARG2 标志 ... (15 more)
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: but-91; but-91 :ARG1 消失-01; 飞机 :mod 这; 这; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name; name; name :op1 "月球"; 大惑不解-01 :cause 消失-01 ... (7 more)
  you have, the gold does not: 令-01; 令-01 :aspect performance; 令-01 :ARG0 消失-01; 飞机 :mod 这架; 这架; 消失-01 :source 月球山; 月球山; 令-01 :ARG1 科学家; 科学家 :quant 们; 们; 令-01 :ARG2 大惑不解-00; 大惑不解-00; 大惑不解-00 :aspect state; 大惑不解-00 :ARG0 科学家
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; 诅咒-01 :ARG0 人; 人; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "犹太"; 诅咒-01 :ARG1 individual-person; 诅咒-01 :quote 报导-01; 拒绝-01 :ARG0 individual-person; individual-person; individual-person :name name ... (32 more)
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name; have-reason-91 :aspect state; 诅咒-01 :ARG0 犹太人; 犹太人; 诅咒-01 :ARG1 person; person; person :name name; 拒绝-01 :ARG0 person; 派发-01 :aspect performance; 派发-01 :ARG0 person; 派发-01 :ARG2 犹太人; 犹太人 ... (11 more)
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 报导-01 :ARG1 and; and; and :op1 据-02; 据-02; 据-02 :ARG1 报导-01; 报导-01; name :op1 "美国"; name :op2 "世界"; name :op3 "新闻"; name :op4 "周报"; 据-02 :aspect state; and :op2 传-01; 传-01; 传-01 :ARG1 下令-01 ... (46 more)
  you have, the gold does not: name :op1 "世界新闻周报"; 报导-01 :ARG1 下令-01; 下令-01 :ARG0 person; person; person :name name; 身染 :ARG1 美女; 身染; 身染 :mod 艾滋; 艾滋; 勾引-01 :ARG1 美女; 勾引-01 :aspect performance; 大兵 :mod 美国; 美国; 传播-01 :aspect performance ... (9 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: 卖-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 country; 卖-01 :ARG1 state; state; state :name name; name :op1 "夏威夷"; name; 卖-01 :quote 报导-01; 卖-01 :aspect process; 还债-01 :quote 报导-01; 还债-01 :aspect process ... (26 more)
  you have, the gold does not: have-reason-91 :aspect state; 卖-01 :aspect performance; 卖-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 总统 :mod 美国; 美国; 卖-01 :ARG1 夏威夷; 夏威夷; 还债-01 :aspect performance; 还债-01 :ARG0 country; have-reason-91 :ARG2 庞大; 庞大 ... (20 more)
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: and :op1 newspaper; newspaper; newspaper :name name; and :op3 newspaper; newspaper; newspaper :name name; and :op4 等; 等; 形容-01 :ARG0 报导-01; 形容-01 :ARG1 have-reason-91; 官员 :place building; building; building :name name; name :op1 "白宫" ... (35 more)
  you have, the gold does not: and :op1 引用-01; and :op1 company; company; company :name name; and :op3 company; company; company :name name; 报导-01 :ARG1 形容-01; 形容-01 :ARG1 开除-01; 官员 :place 白宫; 白宫; 白宫 :mod 美国; 美国; 开除-01 :ARG1 person ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (发行-01(s1) :overlap 报导-01(s1)); (author :full-affirmative 报导-01(s1)); (author :full-affirmative 闻名-01(s1)); (document-creation-time :before 综合-01(s2)); (综合-01(s2) :overlap 经-01(s2)); (经-01(s2) :overlap 查证-01(s2)); (author :partial-affirmative 查证-01(s2)); (author :full-negative 经-01(s2)); (newspaper(s1) :same-entity 周报(s2)); (拥有-01(s3) :overlap 属-02(s3)); (author :full-affirmative 属-02(s3)); (周报(s2) :same-entity 周报(s3)); (document-creation-time :depends-on 停刊-01(s4)); (停刊-01(s4) :overlap 继续-01(s4)); (继续-01(s4) :overlap 发行-01(s4)); (document-creation-time :depends-on 称为-01(s5)); (称为-01(s5) :overlap 富-01(s5)); (author :full-affirmative 富-01(s5)); (document-creation-time :before 创立-01(s7)); (创立-01(s7) :overlap 创始-00(s7)); (创立-01(s7) :overlap 容纳-01(s7)); (容纳-01(s7) :overlap 符合-01(s7)); (创立-01(s7) :overlap 运用-01(s7)); (运用-01(s7) :before 遗留-01(s7)); (创立-01(s7) :before 改为-01(s7)) ... (514 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (author :full-negative 查证-01(s2)); (newspaper(s1) :same-entity 周报(s3)); (document-creation-time :overlap 停刊-01(s4)); (author :full-affirmative have-degree-91(s5)); (author :full-affirmative 成为-01(s8)); (newspaper(s7) :same-entity 刊物(s8)); (author :full-affirmative 发行-01(s9)); (刊物(s8) :same-entity newspaper(s9)); (author :full-affirmative 发行-01(s10)); (newspaper(s9) :same-entity 刊物(s10)); (刊物(s10) :same-entity newspaper(s11)); (author :full-affirmative have-91(s13)); (author :neutral-affirmative 算-01(s14)); (author :full-affirmative have-degree-91(s14)); (author :full-affirmative 有-03(s15)); (author :full-affirmative 领养-01(s15)); (author :full-affirmative 报导-01(s16)); (author :full-affirmative 注销-01(s16)); (author :full-affirmative 指-02(s16)); (author :full-affirmative 背书-01(s16)); (newspaper(s12) :same-entity 刊物(s16)); (person(s15) :same-entity person(s16)); (author :full-affirmative 点出-01(s17)); (author :full-affirmative have-mod-91(s17)); (刊物(s16) :same-entity 周报(s17)); (周报(s17) :same-entity 周报(s18)); (author :full-affirmative 买通-01(s19)) ... (40 more)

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
