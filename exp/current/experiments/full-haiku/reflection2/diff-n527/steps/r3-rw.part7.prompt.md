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
  - NEVER write any line that is not part of a graph between or after the graphs. This means no `Note:`, no "fix before submitting", no review comments. In one run such lines zeroed almost every sentence from sentence 3 on. You cannot revise later, so fix a problem as you write. If you cannot fix it, drop that part.
  - NEVER write `...` anywhere, not even at the end of a node. In the latest run, `...` zeroed 5 sentences (s21, s28, s29, s33, s34). If a list is long, write every item, or stop the list and close the brackets.
  - A concept is ONE token with NO SPACE. Spaces inside a concept zeroed 6 sentences in one run. Seen: `(s12ns / 新 时代 电视)`, `(s19n / 全国性 收费 电视)`, `(s26tz / 不同 时区)`, `(s31kr / 韩语 节目)`, `(s17cn / 中国 大陆 和 台湾)`, `(s6cr / 视讯 委员会 :name …)`, `(s2hp / 和平 村`.
    - Turn a phrase into nested nodes: 不同 时区 → (时区 :mod (不同)).
    - A name is (company :name (name :op1 "新" :op2 "时代" :op3 "电视")).
  - Other malformed nodes seen, each of which zeroed a sentence:
    - a role with `?` (`:location?`, `:ARG1-of? `, `:concession-of?`, `:op2? `);
    - `:polarity- (…)`;
    - `(s31e / time-entity 10:00)` and `(s28f / 7:30)`;
    - `(s13m / 有 ...)`;
    - a number used as a concept: `(s9g / 1968 :op1 …)`;
    - a whole graph on one line;
    - a node with no variable: `(identity-91 :ARG2 …`, `(and :op1 …`, `(ordinal-entity :value 1)`.
  - EVERY `(` must be followed by `sNx / concept`. This includes `and`, `or`, `have-…-91`, `identity-91`, `ordinal-entity`, entity types and name nodes.
  - A bare word as a role value is lost. Seen: `:mod 有线`, `:mod 音乐`, `:quant 十余`, `:ARG2 大`, `:season 秋季`, `:dayperiod 晚`, `:unit 米`. Write `:mod (s3y / 有线)`. Only numbers, `-`, `+` and attribute values may stand without parentheses.
  - Never invent concepts. Seen and wrong: `alliance`, `evening`, `time-entity`, `media`, `child`, `世界电视-00`, `城市电视-00`, `名义-00`, `收入-01` for the noun 收入.
    - Named-entity types are used only with `:name`. An unnamed 港口, 医院, 国外 or 国内 is the Chinese word itself, never `(country :name "国外")`.
    - Never use a type as a variable's concept with a Chinese name pasted in, such as `(s11p / 新 时代 集团 :name …)`.
  - Write one node per line, indented. Check every `(` and `)` before going on to the next sentence.
- Variables:
  - A variable used in a sentence must be DEFINED in that same sentence. One run used `s5w`, `s7w`, `s13c`, `s19c`, `s35d`, … from other sentences or never defined them.
  - Every sentence writes its own node for the main entity even when it was just mentioned. The link to earlier mentions goes in :coref.
  - Document-level triples use only variables defined in the graphs.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Never leave a graph empty or unfinished. Never write a sentence twice. Annotate EVERY clause of a long sentence, including lists of 8 program names and long appositions.
  - Your answer starts directly with `# ::snt 1`.
  - Never write `:modal-strength` inside a graph.
  - Never write English concepts for Chinese words. English is allowed only for abstract concepts and for named-entity types used with `:name`.
- Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:time` outside date-entity, `:cost`, `:scope`, `:domain`, `:destination`, `:only`, `:nationality`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:time-after`, `:quote-of`, `:condition-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place, :goal and :possessor. The latest run still wrote `:location` and `:poss` 10 times.
  - Used in the gold: `:end-state`, `:source`, `:material`, `:era`, `:medium`, `:range`, `:affectee`, `:example`.
  - Never hang coordinated clauses on a verb with extra numbered roles. Put the clauses under `and`.
  - `:quote` never points to its own node or to its own parent. When the content is already :ARG1 of 表示 / 称, write no :quote.
- People (newest gold):
  - A named person is `individual-person`: (individual-person :name (name :op1 "于海")).
  - 他 / 她 → (individual-person :refer-person 3rd :refer-number singular). Plain 人 / 别人 stay Chinese words: (人 :quant (一些)), (别人).
  - A dropped subject (a clause with no subject in the text, as in "2004 年 自办 X", "翌年 举办 X", or "被 X 授予 Y" with the recipient unstated) → write (sNi / implicit-argument) as the argument, and put it in the coref chain.
  - Age: 13 岁 的 X → (X :age (temporal-quantity :quant 13 :unit (岁))). 70 多岁 → :age (多 :op1 70).
- Positions and memberships (in this gold):
  - "role of org" → (role :ARG3-of (have-org-role-91 :ARG2 org)). Example: 全国 政协 委员 → (委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name "全国" "政协"))).
  - Several roles in one org re-use the same have-org-role node: (consecutive :op1 (演奏员 :ARG3-of sNh) :op2 (指挥 :ARG3-of sNh) …).
  - X 是 A ，B ，C (a list of roles) → (identity-91 :ARG1 X :ARG2 (and A B C)).
  - An opening apposition string "于海 ， 山东 日照 人 ， … 指挥家 ， 国家 一级 指挥 ， …" → one identity-91 per appositive, all under `and` together with the later clauses. Example: (identity-91 :ARG1 person :ARG2 (人 :place (city 日照 :place (province 山东)))).
  - 任 / 现任 / 出任 / 担任 + post → state. 不再 担任 → (不再-01 :ARG0 (担任-01 …)).
  - 1990 年 至 2011 年 7 月 间 任 X → :duration (间 :op1 (date-entity 1990) :op2 (date-entity 2011 7)). 在 A 至 B 间 → :duration (between :op1 A :op2 B). Never use date-interval for these.
  - 第十一届 → :ord (ordinal-entity :value 11 :unit (届)). 第二十九次 会议 → (会议 :ord (ordinal-entity :value 29 :unit (次))). 首任 主席 → (主席 :mod (首任)). 第一 声音 → (声音 :ord (ordinal-entity :value 1)).
- Means, language and medium:
  - 以 X (语言, 讯号, 有线 电视, 系统) → :medium X. 通过 立法 (by means of) → :medium (立法-01). Only a real tool (技术, 乐器) is :instrument.
  - 凭借 X → :reason (凭借-01 :ARG0 agent :ARG1 X). Never :manner or :instrument.
  - Languages are named entities: 普通话, 粤语, 国语, 韩语, 越南语, 中文 → (language :name (name :op1 "普通话")).
  - 韩语 节目 / 中文 电视台 / 普通话 节目 → (节目 :medium (language …)).
- Places and names, as the gold writes them:
  - 加东 / 加西 / 台湾 / 香港 / 中国 大陆 → country-region. 中国 → country. 卑诗省 → (province "卑诗省"): one op, the token unsplit. 山东 → province; 日照, 高密 → city.
  - Streets (甘比街, 百老汇 西街) → road. Malls and buildings (时代坊) → building.
  - Nest places with :part-of or :place: 卑诗省 大 温哥华 地区 的 列治文 → (city 列治文 :part-of (local-region "大" "温哥华" "地区" :part-of (province 卑诗省))). 山东 日照 → (city 日照 :place (province 山东)).
  - Types seen:
    - 解放军 军乐团 and 解放军 → armed-organization.
    - 全国 政协 and 全国 人大 常委会 → political-organization or government-organization. 国务院 → government-organization.
    - 中国 音乐家 协会 and 全国 文联 → organization. X 学会 → association.
    - 中央 音乐 学院 and 北京 大学 → university (school also seen).
    - X 节 and X 夏令营 → festival. A named 展演 → show. 国歌法 → law.
    - 音乐 周报 → magazine. 解放军报 and 中国 艺术 报 → newspaper.
    - "北京 十大 杰出 青年" → award, with 第四届 as :ord. Never `称号 :name`.
    - X 公司 with a name → company. CRTC → government-organization.
  - Brackets: in this gold, newspaper, law, award and show names DROP 《 》 and “ ” (name :op1 "解放军报"). An earlier gold kept 《 》 as ops for TV program titles (broadcast-program :name (name :op1 "《" :op2 "在" … :op6 "》")). Use the first form for publications, laws, awards and events, and the second only for broadcast programs.
  - An ordinal or place before an organization name is not part of the name: 第十二届 全国 人民 代表 大会 常务 委员会 → (political-organization "全国" … "委员会" :ord (ordinal-entity :value 12 :unit (届))). 解放军 总 政治部 → (政治部 :mod (总) :part (armed-organization "解放军")).
  - Full name + abbreviation: (government-organization "加拿大" "视讯" "委员会" :ARG1-of (identity-91 :ARG2 (organization "CRTC"))).
- Possession and part-whole:
  - "X 的 Y" (牌照, 节目, 资产, 历史, 天赋, 努力) → (Y :possessor X). 学校 宣传队 → (宣传队 :possessor (学校)). An earlier gold also wrote (Y :possessor-of X).
  - Member of a group and a region inside a place → (smaller :part larger) or :part-of. Examples: (频道 :part-of company); 军乐团 的 学员 → (学员 :part (armed-organization …)).
  - 1968 年 底 → (底 :part-of (date-entity :year 1968)).
  - 该台 的 最大 股东 → (股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod 该)) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最))).
  - X 集团 子公司 Y → (Y :ARG1-of (identity-91 :ARG2 (公司 :mod (子) :part (company X)))).
  - 原 属 X 的 Y → (Y :ARG0-of (属-02 :ARG1 X :mod (原))). 同属 X 的 Y → (Y :ARG1-of (属-02 :ARG0 X :mod (同))).
- 该台 / 该 X / 此 X:
  - Write (台 :mod 该) or the token 该台 itself. Never replace it with the company name.
  - 之 / 其 referring to a company → (thing :refer-person 3rd :refer-number singular).
  - 为此 (because of this) → :reason (thing :refer-person 3rd :refer-number singular), coref'd :same-event with the earlier event.
- Join the clauses under one root:
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-condition-91`, `have-cause-91`/`have-reason-91`, `subtract-91`, or a role such as :cause, :purpose or :temporal.
  - When one line holds two sentences (two `。`), write (sNm / and :snt1 … :snt2 …).
  - A sequence of steps → `consecutive`. This includes a career or life story told in order (当选 … 从此 进入 … 并 连任; 通过 体检 ，并 … 考入; 脱颖而出 ，之后 进入; 自办 … 并 被 推举). Simultaneous facts → and.
  - "X 之后 / X 后 ，Y" where both are main narrative steps → `consecutive` :op1 X :op2 Y is also seen (考入 … 之后 ，开始 学习).
- Clause relations:
  - X ，但 Y → but-91 is the ROOT, with :ARG1 X :ARG2 Y. Never put but-91 as an extra :opN of an `and`.
  - 虽然 X ，但 Y → but-91 :ARG1 X :ARG2 Y. 即使 X ，还是 Z → but-91.
  - 而 / 则 between two parallel statements → contrast-91 or and.
  - 不 是 A ，而是 B → and-but.
  - Cause: 由于 / 因为 / 有见于 / 见 X ，(因此) Y and "Y ，因此 Z" → (have-reason-91 :ARG1 result :ARG2 cause) as the node, not a :reason role. Seen: "…，计划 因此 告吹"; 于海 因 X 而 知名 → (have-reason-91 :ARG1 知名-01 :ARG2 担任-01). Nested reasons nest: (have-reason-91 :ARG1 必须 :ARG2 (have-reason-91 :ARG1 理应 :ARG2 …)).
  - 除了 X 外 ，亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 以 V / 为 V / 到 P V / 赴 P V / 报名 V / 带队 V (purpose) → :purpose V. 到 山东 招生 → (到-01 :ARG1 山东 :purpose (招生-01)).
  - 受 X 影响 → (Y :cause (影响-01 :ARG0 X)).
  - 如 / 例如 / A、B、C 等 Y → (Y :example (and :op1 A :op2 B :op3 C :op4 (等))). An earlier gold wrote X 等 语言 → (语言 :ARG2-of (include-91 :ARG1 (and X Y Z (等)))).
- Background clauses:
  - X 时 → (时 :op1 X). X 后 → :temporal (后 :op1 X). 改组 后 → (后 :op1 (改组-01)). X 前 / 之前 / 期间 → same pattern.
  - 自 2008 年 当选 X 后 → :temporal (后 :op1 (当选-01 … :temporal (date-entity 2008))). The event goes under 后, not the date alone.
  - 两年 内 → (内 :op1 (temporal-quantity :quant 2 :unit (年))).
  - 随着 X → (随着 :op1 X). 截至 / 至 + date → (至 :op1 date). 面对 X → :condition (面对-01 :ARG1 X).
  - 在 会上 → :place (上 :op1 (会)) or :place (会上). 在 历史 上 → :place (历史).
  - Historical periods → :era. A named period such as 文化 大革命 → (event :name (name :op1 "文化" :op2 "大革命")). Non-Gregorian dates are kept as written (民国 :year (十三)).
- Change of state:
  - 转型 / 改组 / 改为 / 篡改 为 X → :end-state X. 从 A → :source A.
  - 将 之 从 有线 电视台 转型 为 地面 广播 频道 → (转型-01 :ARG0 (thing …) :source (电视台 :mod 有线) :end-state (频道 :mod (广播 :mod 地面))).
  - 联同 X → :companion X.
- Times and frequency:
  - Clock times: (date-entity :time (sNh / h19m30)). Examples: 11 : 30 pm → h23m30, 10 : 00 → h10m00.
  - 每晚 7 : 30 → :frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30))).
  - 每天 两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))). 每天 alone → :frequency (每天). 多次 / 再次 / 连续 → :frequency.
  - 介乎 A 和 B → 介乎-01 :ARG0 X :ARG1 (range :op1 A :op2 B).
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)). 长度 为 一 小时 → identity-91 :ARG1 (长度) :ARG2 (temporal-quantity …).
  - Several dates → :temporal (and :op1 (date-entity …) :op2 (date-entity …)).
  - 同年 秋季 → (date-entity :year 2001 :season (秋季)). 同年 alone → re-use the date node.
  - Dates: (date-entity :year 2024 :month 4 :day 1 :dayperiod (sNx / 晚)). 2009 (年度) 人物 → (人物 :temporal (date-entity :year 2009)).
  - 当晚 / 今日 / 当时 / 现时 / 当年 / 随后 / 翌年 / 从小 / 近年来 / 从此 → :temporal (word).
- Senses seen in the gold (look up EVERY predicate):
  - 获批 → 批-01 (no node for 获). 批予 → (批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient)).
  - 获评 / 评为 → 评为-01 (:ARG1 person, :ARG2 title).
  - 启播 → (启-01 :ARG1 (播-01)).
  - 售予 → 售-01 :ARG2 buyer.
  - 追溯 至 → 追溯-02 :ARG0 thing :ARG1 origin.
  - 限于 → 限于-01 (ARG0 theme, ARG1 range) or 限于-02.
  - 通过 an exam / 体检 / 政审 → 通过-03 (ARG0 passer, ARG1 test). 通过 a law → 通过-01.
  - 未满 15 岁 / 未满 年龄 要求 → (满-02 :ARG0 entity :ARG1 point :polarity -).
  - 认为: 认为 X 是 Y (regard X as Y) → 认为-02. The latest gold also used 认为-02 over a whole reasoning clause. A plain clause in an earlier gold → 认为-01.
  - Used in this gold: 虚报-01, 脱颖而出-01, 自办-01, 放到-01, 带队-01, 赴-01, 现任-01, 参政-01, 摸索-02, 了解-02, 受到-02 (欢迎), 具-01, 让-02 (:ARG1 person :ARG2 act), 必须-01 (:ARG0 the obligated act), 凭借-01.
  - -00 in this gold: 接触-00, 吹奏-00, 尽显-00, 理应-00, 闪烁-00, 初审-00, 嬉笑-00, 打闹-00.
  - Other senses seen: 告吹-00, 回放-00, 发展-05, 自制-01 (有 自制 节目 → 自制-01, no 有), 购自-01 :ARG2 source, 调往-01, 来自-01, 无意-01, 属-02, 讲-01, 操-01.
  - 设 / 设于 (总部 设于 X) → 设-01 :ARG1 thing :ARG3 place.
  - 不同 → 不同-01 :ARG0 (and A B); 同-01 :polarity - is also seen. 和 X 相同 → 相同-01. 和 X 一样 → 一样-02.
  - 要求 person V → 要求-02. 要求 V → 要求-01. NEVER 要求-03.
  - Other senses seen: 予以-01, 长达-01, 离-02, 用于-01, 位于-01, 视-01, 允许-01 (:ARG1 the one permitted, :ARG2 the act), 确认-02, 继续-01, 开始-01.
  - -00 in other golds: 走散, 掀翻, 穿透, 走失, 认领, 失忆, 染疫, 遇袭, 葬, 诉, 奏请, 考查, 穿着.
  - Never write 是-01, 但-00, 有-01, 有-00, 获-00 or 可-02.
- Tokens:
  - Use the Chinese words exactly as written, one node per token. Never merge or translate them. A run merged 民族 精神 into `民族精神` and lost the points.
  - Kept whole: 此前, 婚后, 当时, 后来, 今日, 当日, 众人, 每人, 该国, 各地, 数千, 定义户, 数码制式, 另一条, 姊妹台, 一种, 工作者, 幸存者, 遇难者, 受害者, 宣传队, 会上, 国外, 国内, 别人.
  - One-token verbs that keep their sense: 刻有-01, 配有-01, 迁至-01, 来自-01, 设有-01, 称为-01, 写道-01, 改为-01, 位于-01, 简称-01, 购自-01, 用于-01.
  - Split in the gold:
    - 获批, 启播, 批予 (above);
    - 此后 → (后 :op1 此); 这时 → (时 :mod 这); 子公司 → (公司 :mod 子);
    - 反恐 → (反-01 :ARG1 恐); 最富 → have-degree-91; 水浸 → (浸-01 :ARG2 水);
    - 乐评界 → (界 :topic (乐评)); 样板戏 → (戏 :topic (样板)).
  - Adjectives used as predicates take their own -01 sense, never have-mod-91. Seen: 严重-01, 大-01, 少-01, 安全-01, 有限-01, 朴实-01, 大方-01. Exception seen: 不 统一 → (have-mod-91 :ARG1 (统一) :polarity -).
  - Event nouns used as arguments (地震, 申请 as "the application", 限制 as a noun, 通知, 体检, 欢迎, 变动) are plain nouns, with no sense and no aspect. A role noun such as 指挥 ("conductor") is a noun too.
  - Role nouns (记者, 主席, 主播, 官员, 老师, 评委) stay plain nouns.
- Definitions and apposition:
  - X 是 Y → identity-91 :ARG1 X :ARG2 Y (state).
  - 两条 频道 ，分别 是 A 和 B → (频道 :ARG1-of (identity-91 :ARG2 (and A B))).
  - 自制 新闻 节目 《晚间 新闻》 → (show :name … :ARG1-of (identity-91 :ARG2 (节目 :mod 新闻 :ARG1-of 自制-01))).
  - A quoted text after a noun (写下 感慨 ：“…”) → (感慨 :ARG1-of (identity-91 :ARG2 content)).
  - Kinship: 章建国 （即 章小蕙 之父） → (person :ARG1-of (have-rel-role-91 :ARG2 (person 章小蕙) :ARG3 (父))).
  - 组织 X / 风暴 X → (X :ARG1-of (identity-91 :ARG2 组织)).
- Reported speech:
  - The content of 表示 / 称 / 认为 / 说 is a full event under :ARG1. 表示 无意 放弃 → 表示-01 :ARG1 (无意-01 :ARG1 放弃-01).
  - 在 X 上 表示 → :place X. 发表 文章 时 表示 → 表示-01 :temporal (发表-01 …).
- Sources: 据 / 根据 X → :source X or :ARG1-of (have-source-91 :ARG2 X). Never root on it.
- Existence: "Place 有 N 个 Y" and "Place 中 有 Y" → exist-91 :ARG1 place :ARG2 theme. 存在 问题 → 存在-01 :ARG0 thing :ARG1 (问题). 没有 统一 标准 → exist-91 :polarity -.
- Units and numbers:
  - Classifiers are never dropped: 两条 频道 → :quant 2 :unit (条). 一间 电视台 → :quant 1 :unit (间). 几次 变动 → (变动 :quant (几) :unit (次)). 8 个 名额 → :quant 8 :unit (个).
  - Ordinals: 1 台 → (台 :ord (ordinal-entity :value 1)).
  - Vague numbers are word nodes (数十, 一些, 十余, 许多, 大部分 → :quant (sNx / word)). 数天 → (temporal-quantity :quant (数) :unit (天)). 约 100 → (约 :op1 100).
  - Money: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)). 斥资 X 收购 Y → (斥资-01 :ARG1 收购-01 :ARG2 money).
- Modal words:
  - 可 / 能 / 可以 + verb → no node; put (author :neutral-affirmative e) on the event.
  - 必须 X 才能 Y → (Y :condition (X :mod (必须)) :mod (才能)).
  - 不 / 未 / 并未 / 没有 → :polarity - on the event.
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 都, 均, 已, 仍, 曾, 一直, 再度, 重新, 遂, 分别, 主要, 重点, 全面, 原, 其中, 才, 成功, 先后.
  - :manner: 亲自, 一同, 纷纷, 陆续, 轮流, 逐渐, 集中, 顺利, 随意.
  - :temporal: 目前, 现时, 同时, 后来, 当时, 随后, 不久, 终于.
  - 很 / 非常 / 太 → `:degree intensifier`.
- 有: possession → have-91. "Place 有 N 个 Y" → exist-91. "Some X" with 有 → no node.
- Aspect:
  - Regular broadcasting, serving and producing (播放, 广播, 服务, 担任 a post) → habitual or state.
  - Single past events → performance.
  - Ongoing activities → activity. Unrealized goals and purposes → process.
  - 计划 → endeavor (this gold).
  - Always state: identity-91, have-91, exist-91, include-91, role rolesets, adjectives, 认为, 位于, 限于, 来自, 属, 知名, 喜欢, 享受.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for EVERY event node, including identity-91, exist-91 and events nested under 后 or :purpose. Write each one once and never write both values for one event. One run listed only one event per sentence and lost most modal points.
  - With :polarity - write (author :full-negative e) only.
  - e must be a defined event variable.
- Temporal triples:
  - Past events → (document-creation-time :before e). Ongoing states and current facts → (document-creation-time :overlap e).
  - With a date → (date-entity :overlap event). With 后 X → (后-node :overlap main event).
  - Inside a sentence, link each sub-event to the main event of that sentence with :overlap, :before or :after.
  - NEVER chain events across sentences (s1 :after s2 :after s3 …). Every sentence's main event attaches to document-creation-time or to its own date-entity. Remember: (A :after B) means B is after A.
- Coreference:
  - It varies by document. Short news stories: sparse, the main event and entity only.
  - A document about one organization: the gold links EVERY mention of the main company (城市 电视, 该台, 其), each to the previous mention. It also links other repeated organizations (CRTC, 新 时代 集团, 世界 电视), places, and a repeated event (申请 → later 申请).
  - A biography: link EVERY mention of the person (name, 他, implicit-argument), each to the previous mention. Also link a repeated place (日照 in s1 and s6) and a repeated event (通过 of the law → later 通过; 此 → the event it refers to).
  - Both ends must be defined variables of entity or event nodes, never name nodes and never the same node twice.

The practice material is given to you in 11 parts; this is part 7. The current notes already hold what you wrote from the earlier parts.

## Practice document 14 (zh-t0006)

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

I looked up the predicates and checked the guidelines on coreference and modal scope. The guidelines didn't settle every construction in this document, so some graphs below are best-effort approximations where the spec gave no direct form. Every node has a variable, and each role has a child. The document-level section keeps to variables that are defined in the sentence graphs.

# ::snt 1
# sentence level graph:
(s1p / 首播-01
    :ARG0 (s1c / country :name (s1n / name :op1 "美国"))
    :ARG1 (s1sh / show
        :name (s1sn / name :op1 "天桥" :op2 "骄子" :op3 "第十一季")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 节目
                :mod (s1k / 竞赛
                    :mod (s1r / 实境))
                :topic (s1d / 设计-01
                    :ARG1 (s1f / 时装)
                    :aspect state))
            :aspect state))
    :temporal (s1d2 / date-entity :year 2013 :month 1 :day 24)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2d / 不同-01
        :ARG1 (s2c / 本季)
        :ARG2 (s2y / 季
            :mod (s2g / 以往)
            :mod (s2gg / 各))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2c
        :ARG2 (s2t / 赛季
            :mod (s2tm / 团体))
        :aspect state)
    :op3 (s2p / 进行-01
        :ARG1 (s2ch / 挑战赛
            :quant (s2al / 所有)
            :mod (s2do / 都))
        :manner (s2f / 形式
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2m / 队制)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人
            :mod (s3c / 本季))
        :ARG2 (s3p / person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3id / identity-91
                :ARG2 (s3mm / 名模
                    :mod (s3sp / 超级))))
        :mod (s3tt / 同样)
        :aspect state)
    :op2 (s3j / 担任-01
        :ARG0 (s3and / and
            :op1 s3p
            :op2 (s3d / 总监
                :possessor (s3mag / magazine :name (s3mn / name :op1 "美丽佳人"))
                :mod (s3zl / 专栏
                    :mod (s3sz / 时尚))))
        :ARG1 (s3k / 评审
            :mod (s3cc / 常座))
        :aspect process)
    :op3 (s3x / 取代-01
        :ARG1 (s3pos / 位置
            :possessor (s3m / person :name (s3mn2 / name :op1 "迈可·寇斯")))
        :ARG2 (s3dd / 设计师
            :temporal (s3q / 起
                :op1 (s3c2 / 本季)))
        :aspect state)
    :op4 (s3i2 / identity-91
        :ARG1 (s3tg / person :name (s3tn / name :op1 "提姆·冈恩"))
        :ARG2 (s3gw / 顾问
            :ARG0-of (s3zd / 指导-02
                :ARG1 s3dd))
        :mod (s3qe / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-91
    :ARG1 (s4c / 本季)
    :ARG2 (s4d / 设计师
        :quant 16
        :unit (s4u / 位)
        :ARG0-of (s4z / 争取-01
            :ARG1 (s4t / 头衔
                :mod (s4ch / 冠军))
            :aspect process))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / 得到-01
    :ARG0 (s5d / 设计师
        :mod (s5ch / 冠军))
    :ARG1 (s5and / and
        :op1 (s5x / 专访
            :mod (s5tt / 特别)
            :medium (s5mg / magazine :name (s5mn / name :op1 "美丽佳人")))
        :op2 (s5car / car-make
            :name (s5cn / name :op1 "Lexus" :op2 "GS")
            :quant 1
            :unit (s5u / 辆))
        :op3 (s5sci / 科技
            :ARG1-of (s5sup / 提供-01
                :ARG0 (s5hp / company :name (s5hpn / name :op1 "惠普公司"))))
        :op4 (s5cash / 创业金
            :ARG1-of (s5sup2 / 提供-01
                :ARG0 (s5oe / company :name (s5oen / name :op1 "欧莱雅")))
            :quant (s5mq2 / monetary-quantity :quant 100000 :unit 美元))
        :op5 (s5ch3 / 机会
            :topic (s5sell / 销售-01
                :ARG0 (s5rt / company :name (s5rtn / name :op1 "罗德与泰勒"))
                :ARG1 (s5cl / 成衣
                    :ARG1-of (s5dd / 设计-01
                        :ARG0 s5d)))))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :ARG1 (s6cd / 设计师
                :mod (s6cc / 冠军))))
    :ARG1 (s6and / and
        :op1 (s6ch / 机会
            :topic (s6pub / 刊登-01
                :ARG1 (s6mg / magazine :name (s6mn / name :op1 "美丽佳人"))
                :ARG2 s6m))
        :op2 (s6amt / monetary-quantity
            :quant 25000
            :unit 美元
            :ARG1-of (s6pr / 提供-01
                :ARG0 (s6oe / company :name (s6oen / name :op1 "欧莱雅")))))
    :mod (s6b / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 来到-01
        :ARG0 (s7d / 设计师
            :quant 16)
        :ARG1 (s7n / city :name (s7nn / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7t / 告知-01
        :ARG1 (s7i / identity-91
            :ARG1 (s7bs / 本季)
            :ARG2 (s7ss / 赛季
                :mod (s7tm / 团体)))
        :ARG2 s7d
        :aspect performance)
    :op3 (s7fp / 分为-01
        :ARG0 (s7jm / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队
            :quant 2)
        :temporal (s7sh / 事先)
        :mod (s7b / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 设计-01
    :ARG0 (s8d / 设计师
        :ARG1-of (s8rq / 须-01
            :ARG2 (s8ap / 灵感-00)))
    :ARG1 (s8dress / 时装
        :quant 1
        :unit (s8u / 款)
        :mod (s8ab / 能够-01
            :ARG0 (s8c / 设计师)
            :ARG1 (s8rep / 代表-01
                :ARG0 (s8dd / 时装)
                :ARG1 (s8sty / 风格
                    :mod (s8self / 自己)))
            :aspect state))
    :aspect process
    :mod (s8sp / 每位))
# (note: this graph uses a placeholder; see revision below)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9q / 设计师
            :mod (s9d / 每队))
        :ARG2 (s9b / 预算
            :quant (s9m / monetary-quantity :quant 1000 :unit 美元))
        :aspect state)
    :op2 (s9t / 完成-01
        :ARG0 (s9e / 设计师
            :mod (s9d2 / 每队))
        :ARG1 (s9w / 作品)
        :temporal (s9dy / date-entity :day 1)
        :aspect performance)
    :op3 (s9g / 获得-01
        :ARG0 (s9wn / 优胜者)
        :ARG1 (s9ex / 淘汰豁免权
            :mod (s9nx / 下一场)
            :topic (s9ch / 挑战))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10d / 设计-01
        :ARG0 (s10p / 设计师
            :mod (s10dq / 每队))
        :ARG1 (s10u / 制服
            :quant 5
            :unit (s10uu / 款)
            :mod (s10w / 工作)
            :purpose (s10j / 工作-01
                :ARG1 (s10hf / 乒乓))
            :ARG1-of (s10c / 创办-01
                :ARG0 (s10ac / actor :name (s10an / name :op1 "苏珊·莎朗顿")))
            :aspect state)
        :aspect process)
    :op2 (s10k / 包含-01
        :ARG0 (s10v / 制服
            :mod (s10v2 / 当中))
        :ARG1 (s10and / and
            :op1 (s10m / 侍应服 :mod (s10man / 男))
            :op2 (s10f / 侍应服 :mod (s10fw / 女))
            :op3 (s10bo / 球童服))
        :aspect state)
    :op3 (s10ch / 采用-01
        :ARG0 (s10cc / 挑战)
        :ARG1 (s10mods / and
            :op1 (s10f2 / 女模特儿 :quant 3)
            :op2 (s10m2 / 男模特儿 :quant 2))
        :mod (s10bb / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11q / 设计师
            :mod (s11d / 每队))
        :ARG2 (s11b / 预算
            :quant (s11m / monetary-quantity :quant 500 :unit 美元))
        :aspect state)
    :op2 (s11t / 完成-01
        :ARG0 (s11e / 设计师
            :mod (s11d2 / 每队))
        :ARG1 (s11w / 作品)
        :temporal (s11dy / date-entity :day 1)
        :aspect performance)
    :op3 (s11g / 获得-01
        :ARG0 (s11wn / 优胜者)
        :ARG1 (s11ex / 淘汰豁免权
            :topic (s11ch / 挑战
                :mod (s11nx / 下一场)))
        :mod (s11bu / 不仅)
        :aspect performance)
    :op4 (s11ws / 作为-01
        :ARG1 (s11dg / 设计
            :poss (s11ow / 优胜))
        :ARG2 (s11u / 工作制服
            :mod (s11sp / SPiN))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 设计-01
        :ARG0 (s12p / 设计师
            :mod (s12ts / 两队))
        :ARG1 (s12dr / 礼服
            :quant 2
            :unit (s12u / 款)
            :mod (s12ad / 宣传
                :ARG1 (s12pf / 香水品牌
                    :ARG1-of (s12pr / 用作-00)))
            :mod (s12ch / Surprise))
        :aspect process)
    :op2 (s12dd / 设计-01
        :ARG0 (s12pp / 设计师
            :mod (s12ds / 每队))
        :ARG1 (s12dx / 礼服
            :quant 4
            :unit (s12ux / 款))
        :aspect process)
    :op3 (s12ui / 出席-01
        :ARG0 (s12ee / 人)
        :ARG1 (s12fa / 发布会
            :mod (s12x / 香水))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13q / 设计师
            :mod (s13d / 每队))
        :ARG2 (s13b / 预算
            :quant (s13m / monetary-quantity :quant 1200 :unit 美元))
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13wn / 设计师
            :mod (s13wy / 优胜))
        :ARG1 (s13ex / 淘汰豁免权
            :topic (s13ch / 挑战
                :mod (s13nx / 下一场)))
        :mod (s13bu / 不仅)
        :aspect performance)
    :op3 (s13ss / 穿着-01
        :ARG0 (s13h2 / person :name (s13hn / name :op1 "海迪"))
        :ARG1 (s13dd / 设计
            :quant 2
            :unit (s13u / 款)
            :ARG1-of (s13wv / 优胜-01))
        :mod (s13bi / 并)
        :purpose (s13ac / 拍摄-01
            :ARG1 (s13ad / 电视广告))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14d / 设计-01
        :ARG0 (s14p / 设计师
            :mod (s14dd / 每队))
        :ARG1 (s14x / 系列
            :quant 1
            :unit (s14u / 个)
            :ARG1-of (s14c / 包含-01
                :ARG1 (s14q / 设计
                    :quant 6
                    :unit (s14uu / 款)))))
    :op2 (s14m / 作为-01
        :ARG1 (s14mat / 材料
            :mod (s14e / 花)
            :mod (s14f / 五金)
            :mod (s14ch / 素材))
        :ARG2 (s14ch2 / 挑战
            :mod (s14bc / 本次))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15q / 设计师
            :mod (s15d / 每队))
        :ARG2 (s15b / 预算
            :quant (s15m / monetary-quantity :quant 2500 :unit 美元))
        :aspect state)
    :op2 (s15t / 完成-01
        :ARG0 (s15e / 设计师
            :mod (s15d2 / 每队))
        :ARG1 (s15w / 作品)
        :temporal (s15dy / date-entity :day 2)
        :aspect performance)
    :op3 (s15g / 获得-01
        :ARG0 (s15wn / 优胜者)
        :ARG1 (s15ex / 淘汰豁免权
            :topic (s15ch / 挑战
                :mod (s15nx / 下一场)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / 选择-01
    :ARG0 (s16d / 设计师
        :mod (s16t / 梦之队))
    :ARG1 (s16ch / 队员
        :quant 2
        :mod (s16p / 保持真我队))
    :ARG2 (s16j / 加入-01
        :ARG1 (s16tm / 梦之队))
    :ARG1-of (s16r / 鉴于-00
        :ARG2 (s16n / 关系
            :mod (s16ds / 人数
                :mod (s16ub / 不均
                    :ARG1 (s16two / 两队)))))
    :aspect process)

# ::snt 17
# sentence level graph:
(s17a / 选择-01
    :ARG0 (s17p / 设计师
        :mod (s17ps / 保持真我队))
    :ARG1 (s17q / 队员
        :quant 1
        :mod (s17d / 梦之队))
    :ARG2 (s17j / 加入-01
        :ARG1 (s17t / 保持真我队))
    :mod (s17b / 并)
    :aspect process)

# ::snt 18
# sentence level graph:
(s18a / 设计-01
    :ARG0 (s18p / 设计师
        :mod (s18t / 十强))
    :ARG1 (s18d / 礼裙
        :quant 1
        :unit (s18u / 款)
        :mod (s18g / 毕业 晚会))
    :ARG2 (s18m / 材料
        :mod (s18f / 胶带))
    :temporal (s18r / 选择-01
        :ARG0 s18p
        :ARG1 (s18ta / 拍档
            :poss s18p))
    :aspect process)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19p / 设计师)
        :ARG2 (s19t / 时间
            :mod (s19u / 不足
                :quant (s19d / 一天)))
        :aspect state)
    :op2 (s19s / 展示-01
        :ARG0 (s19pe / 设计师)
        :ARG1 (s19dd / 设计)
        :temporal (s19ev / 晚上)
        :goal (s19sc / 毕业 晚会
            :poss (s19sch / 学校))
        :mod (s19more / 更)
        :aspect performance)
    :op3 (s19v / 投选-01
        :ARG0 (s19hs / 高中生)
        :ARG1 (s19fav / 设计
            :poss (s19sfa / 心爱))
        :manner (s19vot / 投票)
        :mod (s19bi / 并)
        :aspect process))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20w / 优胜者
        :poss (s20cc / 挑战
            :mod (s20b / 本次)))
    :ARG1 (s20ex / 淘汰豁免权
        :topic (s20ch / 挑战
            :mod (s20ls / 最后)
            :ord (s20ord / ordinal-entity :value 1)
            :mod (s20nx / 下一场)))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 设计-01
        :ARG0 (s21p / 设计师
            :quant 2
            :unit (s21u / 人))
        :ARG1 (s21pt / 花纹布料)
        :manner (s21d / 软件)
        :aspect process)
    :op2 (s21c / 设计-01
        :ARG0 (s21pp / 设计师
            :mod (s21d2 / 每队))
        :ARG1 (s21ch / 时装
            :mod (s21ad / 前卫派))
        :ARG2 (s21g / 成衣)
        :aspect process))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22h / have-91
        :ARG1 (s22q / 设计师
            :mod (s22d / 每队))
        :ARG2 (s22b / 预算
            :quant (s22m / monetary-quantity :quant 200 :unit 美元))
        :aspect state)
    :op2 (s22t / 完成-01
        :ARG0 (s22e / 设计师
            :mod (s22d2 / 每队))
        :ARG1 (s22w / 作品)
        :temporal (s22dy / date-entity :day 2)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23w / 优胜者)
    :ARG1 (s23and / and
        :op1 (s23nb / 笔记本计算机
            :quant 1
            :unit (s23u / 部))
        :op2 (s23m / monetary-quantity :quant 10000 :unit 美元
            :ARG1-of (s23sup / 提供-01
                :ARG0 (s23hp / company :name (s23hn / name :op1 "惠普公司")))))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24t / 告知-01
        :ARG1 (s24n / 挑战
            :mod (s24ch / 本次)
            :temporal (s24q / 起))
        :ARG2 (s24s / 设计师
            :quant 5
            :mod (s24sr / 剩下))
        :polarity -
        :aspect performance)
    :op2 (s24sew / 协助-02
        :ARG0 (s24as / 缝纫 助手)
        :ARG1 s24s
        :ARG2 (s24c / 完成-01
            :ARG1 (s24w / 作品))
        :temporal (s24tt / 其后)
        :aspect process)
    :op3 (s24x / 淘汰-01
        :ARG1 (s24zs / 设计师)
        :temporal (s24ea / 早前)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25d / 设计-01
        :ARG0 (s25p / 设计师
            :quant (s25q / 每位))
        :ARG1 (s25c / 时装
            :quant 1
            :unit (s25u / 套)
            :mod (s25f / 封面 杂志))
        :aspect process)
    :op2 (s25h / have-91
        :ARG1 (s25pp / 设计师
            :mod (s25m / 每位))
        :ARG2 (s25b / 预算
            :quant (s25bm / monetary-quantity :quant 250 :unit 美元))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26w / 穿着-01
        :ARG0 (s26m / person :name (s26mn / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26d / 设计
            :ARG1-of (s26wv / 优胜-01))
        :aspect performance)
    :op2 (s26p / 刊载-01
        :ARG1 (s26cv / 封面)
        :ARG2 (s26mag / magazine :name (s26mn2 / name :op1 "美丽佳人" :op2 "美国版"))
        :temporal (s26dd / date-entity :year 2013 :month 5)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 设计-01
    :ARG0 (s27d / 设计师
        :quant (s27q / 所有)
        :ARG1-of (s27co / 联同
            :ARG2 (s27as / 缝纫 助手)))
    :ARG1 (s27c / 时装
        :quant 1
        :unit (s27u / 款)
        :mod (s27h / 高级 定制))
    :purpose (s27ll / 汲取-01
        :ARG0 s27d
        :ARG1 (s27in / 灵感
            :topic (s27cn / city
                :name (s27cnn / name :op1 "伦敦" :op2 "巴黎" :op3 "柏林" :op4 "巴塞罗那")))
        :aspect process)
    :aspect process)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 运用-01
        :ARG0 (s28p / person :name (s28n / name :op1 "Michelle"))
        :ARG1 (s28g / 生死战
            :ARG1-of (s28x / 给予-01
                :ARG0 (s28r / 评审
                    :quant 2)
                :ARG2 s28p
                :ARG3 (s28m / 机会
                    :ord (s28o / ordinal-entity :value 2))))
        :mod (s28z / 同样)
        :aspect performance)
    :op2 (s28u / 找寻-01
        :ARG0 s28p
        :ARG1 (s28i / 灵感)
        :place (s28k / city :name (s28kk / name :op1 "纽约市"))
        :mod (s28l / 须)
        :aspect process))

# ::snt 29
# sentence level graph:
(s29a / have-91
    :ARG1 (s29d / 设计师
        :mod (s29m / 每位))
    :ARG2 (s29b / 预算
        :quant (s29q / monetary-quantity :quant 1000 :unit 美元)
        :temporal (s29e / date-entity :day 2))
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 选出-01
        :ARG0 (s30r / 评审)
        :ARG1 (s30d / 设计师
            :ARG1-of (s30c / 能够-01
                :ARG2 (s30e / 晋身-00 :ARG1 s30d)))
        :temporal (s30f / 挑战
            :mod (s30g / 本次))
        :mod (s30h / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 设计-01
        :ARG0 (s31p / 设计师
            :quant 4
            :unit (s31u / 人))
        :ARG1 (s31sys / 系列
            :quant 1
            :unit (s31us / 个)
            :ARG1-of (s31i / 包含-01
                :ARG1 (s31q / 设计
                    :quant 12
                    :unit (s31uu / 款))))
        :temporal (s31t / 个月
            :quant 4)
        :aspect process)
    :op2 (s31c / 指导-02
        :ARG0 (s31t2 / person :name (s31tn / name :op1 "提姆·冈恩"))
        :ARG1 s31p
        :mod (s31v / 亲自)
        :aspect process)
    :op3 (s31r / 协助-02
        :ARG0 (s31h / 缝纫 助手)
        :ARG1 s31p
        :ARG2 (s31ff / 设计
            :ARG1-of (s31w / 完成-01))
        :aspect process))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 展示-01
        :ARG0 s31p
        :ARG1 (s32s / 设计
            :quant 3
            :unit (s32u / 款))
        :ARG2 (s32rv / 评审)
        :temporal (s32t / 回到-00
            :ARG0 s31p
            :goal (s32c / city :name (s32cn / name :op1 "纽约")))
        :aspect performance)
    :op2 (s32d / 选出-01
        :ARG0 s32rv
        :ARG1 (s32e / 设计师
            :ARG1-of (s32f / 晋身-00))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33b / 运用-01
        :ARG0 (s33c / 设计师
            :quant 3)
        :ARG1 (s33d / 时间
            :ARG1-of (s33e / 剩下-01))
        :manner (s33f / 继续-01
            :ARG1 (s33g / 准备-01
                :ARG1 (s33h / 系列
                    :mod (s33i / 时装周)))))
    :op2 (s33j / 试衣-01
        :ARG0 s33c
        :ARG1 (s33k / 模特儿))
    :op3 (s33l / 讨论-01
        :ARG0 s33c
        :ARG1 (s33m / 设计
            :mod (s33n / 发型)
            :mod (s33o / 化妆)
            :ARG2 (s33p / 造型师)))
    :op4 (s33q / 展示-01
        :ARG0 s33c
        :ARG1 (s33r / 时装 系列)
        :place (s33s / 时装周)
        :temporal (s33t / 最后)
        :aspect performance))

# ::snt 34
# sentence level graph:
(s34a / 选出-01
    :ARG0 (s34b / 评审)
    :ARG1 (s34c / 冠军
        :poss (s34d / 本季))
    :manner (s34e / 透过-00
        :ARG1 (s34f / 点出-00
            :ARG1 (s34g / 优缺点
                :poss (s34h / 系列
                    :poss s34b))))
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / 回顾-01
    :ARG0 (s35b / 设计师
        :mod (s35c / 第十一季)
        :ARG1-of (s35d / 联同-00
            :ARG2 (s35e / 编辑
                :mod (s35f / 高级 时尚)
                :possessor (s35g / magazine :name (s35h / name :op1 "美丽佳人")))))
    :ARG1 (s35i / 往事
        :mod (s35j / 本季))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d2)
               (s1d2 :overlap s1p)
               (s1p :before s2a)
               (s2a :overlap s3a)
               (s3a :overlap s4h)
               (s4h :overlap s5a)
               (s5a :overlap s6a)
               (s6a :overlap s7a)
               (s7a :before s8a)
               (s8a :before s9a)
               (s9a :before s10a)
               (s10a :before s11a)
               (s11a :before s12a)
               (s12a :before s13a)
               (s13a :before s14a)
               (s14a :before s15a)
               (s15a :before s16a)
               (s16a :before s17a)
               (s17a :before s18a)
               (s18a :before s19a)
               (s19a :before s20a)
               (s20a :before s21a)
               (s21a :before s22a)
               (s22a :before s23a)
               (s23a :before s24a)
               (s24a :before s25a)
               (s25a :before s26a)
               (s26a :before s27a)
               (s27a :before s28a)
               (s28a :before s29a)
               (s29a :before s30a)
               (s30a :before s31a)
               (s31a :before s32a)
               (s32a :before s33a)
               (s33a :before s34a)
               (s34a :before s35a))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2p)
            (author :full-affirmative s3i)
            (author :full-affirmative s3j)
            (author :full-affirmative s3x)
            (author :full-affirmative s3i2)
            (author :full-affirmative s4h)
            (author :full-affirmative s4z)
            (author :full-affirmative s5a)
            (author :full-affirmative s6a)
            (author :full-affirmative s6w)
            (author :full-affirmative s7l)
            (author :full-affirmative s7t)
            (author :full-affirmative s7fp)
            (author :full-affirmative s8a)
            (author :full-affirmative s9a)
            (author :full-affirmative s10a)
            (author :full-affirmative s11a)
            (author :full-affirmative s12a)
            (author :full-affirmative s13a)
            (author :full-affirmative s14a)
            (author :full-affirmative s15a)
            (author :full-affirmative s16a)
            (author :full-affirmative s17a)
            (author :full-affirmative s18a)
            (author :full-affirmative s19a)
            (author :full-affirmative s20a)
            (author :full-affirmative s21a)
            (author :full-affirmative s22a)
            (author :full-affirmative s23a)
            (author :full-affirmative s24a)
            (author :full-affirmative s25a)
            (author :full-affirmative s26a)
            (author :full-affirmative s27a)
            (author :full-affirmative s28a)
            (author :full-affirmative s29a)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (author :full-affirmative s32a)
            (author :full-affirmative s33a)
            (author :full-affirmative s34a)
            (author :full-affirmative s35a))
    :coref ((s3p :same-entity s12p)
            (s12p :same-entity s13h2)
            (s28p :same-entity s17p)
            (s32rv :same-entity s34b)
            (s32cn :same-entity s7n))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1s / show
            :name (s1n / name :op1 "天桥" :op2 "骄子" :op3 "第十一季"))
        :ARG2 (s1j / 节目
            :mod (s1g / 竞赛
                :mod (s1sr / 实境))
            :topic (s1sj / 设计-01
                :ARG1 (s1sf / 时装)
                :aspect state))
        :aspect state)
    :op2 (s1b / 首播-01
        :ARG0 (s1c / country
            :name (s1cn / name :op1 "美国"))
        :ARG1 s1s
        :temporal (s1d / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2d / 有别于-00
        :ARG1 (s2b / 本季)
        :ARG2 (s2p / 季
            :quant (s2g / 各)
            :mod (s2y / 以往))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2b
        :ARG2 (s2r / 赛季
            :mod (s2t / 团体))
        :aspect state)
    :op3 (s2e / 进行-04
        :ARG1 (s2c / 挑战赛
            :quant (s2q / 所有))
        :manner (s2f / 形式
            :ARG1-of (s2id / identity-91
                :ARG2 (s2k / 队制)
                :aspect state))
        :mod (s2m / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :mod (s3sa / 同样)
        :ARG1 (s3p / 主持人
            :mod (s3s / 本季))
        :ARG2 (s3hd / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3id / identity-91
                :ARG2 (s3mo / 名模
                    :mod (s3ch / 超级))
                :aspect state))
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 (s3and / and
            :op1 s3hd
            :op2 (s3dr / 总监
                :mod (s3zl / 专栏
                    :mod (s3sh / 时尚))
                :possessor (s3mag / magazine
                    :name (s3mn / name :op1 "美丽" :op2 "佳人"))))
        :ARG1 (s3rv / 评审
            :mod (s3cs / 常座))
        :aspect state)
    :op3 (s3c / 取代-01
        :ARG1 (s3mic / individual-person
            :name (s3mn2 / name :op1 "迈可·寇斯"))
        :ARG2 (s3des / 设计师)
        :place (s3pl / 位置
            :mod s3rv)
        :temporal (s3tf / 起
            :op1 s3s)
        :aspect process)
    :op4 (s3ti / identity-91
        :mod (s3que / 却)
        :ARG1 (s3tim / individual-person
            :name (s3tn / name :op1 "提姆·冈恩"))
        :ARG2 (s3gu / 顾问
            :ARG0-of (s3g / 指导-02
                :ARG1 s3des
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4e / exist-91
    :ARG1 (s4b / 本季)
    :ARG2 (s4d / 设计师
        :quant 16
        :unit 位
        :ARG0-of (s4z / 争取-01
            :ARG1 (s4t / 头衔
                :mod (s4c / 冠军))
            :aspect endeavor))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5g / 得到-01
    :ARG0 (s5w / 设计师
        :mod (s5cj / 冠军))
    :ARG1 (s5a / and
        :op1 (s5i / 专访
            :mod (s5sp / 特别)
            :topic (s5mg / magazine
                :name (s5mn / name :op1 "美丽佳人")))
        :op2 (s5car / vehicle
            :quant 1
            :unit 辆
            :name (s5cn / name :op1 "Lexus" :op2 "GS")
            :mod (s5yr / 型
                :mod (s5yn / date-entity :year 2013)))
        :op3 (s5tv / 提供-01
            :ARG0 (s5hp / company
                :name (s5hn / name :op1 "惠普公司"))
            :ARG1 (s5tm / and
                :op1 (s5tk / 科技)
                :op2 (s5sb / 设备)
                :mod (s5mq / monetary-quantity :quant 50000 :unit 美元))
            :aspect performance)
        :op4 (s5ol / 提供-01
            :ARG0 (s5oc / company
                :name (s5on / name :op1 "欧莱雅"))
            :ARG1 (s5ss / 创业金
                :mod (s5mq2 / monetary-quantity :quant 100000 :unit 美元))
            :aspect performance)
        :op5 (s5gt / 获得-01
            :ARG0 s5w
            :ARG1 (s5chance / 机会
                :topic (s5sl / 销售-01
                    :ARG0 (s5rt / company
                        :name (s5rtn / name :op1 "罗德与泰勒"))
                    :ARG1 (s5cl / 成衣
                        :ARG1-of (s5dz / 设计-01
                            :ARG0 s5w
                            :aspect state))
                    :aspect process))
            :aspect process))
    :aspect process)

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (s6d / 设计师
                :mod (s6cj / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6ch / 机会
            :topic (s6pb / 刊载-01
                :ARG0 (s6mag / magazine
                    :name (s6mn / name :op1 "美丽佳人"))
                :ARG1 s6m
                :aspect process))
        :op2 (s6pv / 提供-01
            :ARG0 (s6oc / company
                :name (s6on / name :op1 "欧莱雅"))
            :ARG1 (s6mq / monetary-quantity :quant 25000 :unit 美元)
            :aspect performance))
    :mod (s6bing / 并)
    :aspect process)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 来到-01
        :ARG1 (s7d / 设计师
            :quant 16
            :unit 位)
        :goal (s7ny / city
            :name (s7nn / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7t / 告知-01
        :ARG1 (s7id / identity-91
            :ARG1 (s7b / 本季)
            :ARG2 (s7gs / 赛季
                :mod (s7tu / 团体))
            :aspect state)
        :ARG2 s7d
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (s7pg / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队
            :quant 2)
        :temporal (s7sx / 事先)
        :mod (s7bing / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8m / 必须-01
    :ARG1 (s8a / and
        :op1 (s8w / 为-02
            :ARG0 (s8ny / city
                :name (s8nn / name :op1 "纽约"))
            :ARG1 (s8ins / 灵感)
            :aspect process)
        :op2 (s8d / 设计-01
            :ARG0 (s8p / 设计师
                :quant (s8mei / 每位))
            :ARG1 (s8cl / 时装
                :quant 1
                :unit 款
                :ARG0-of (s8dai / 代表-01
                    :ARG1 (s8sty / 风格
                        :possessor s8p)
                    :aspect state))
            :aspect process))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9ds / 设计师
            :mod (s9ms / 每队))
        :ARG2 (s9bud / and
            :op1 (s9bg / 预算
                :mod (s9mq / monetary-quantity :quant 1000 :unit 美元))
            :op2 (s9tm / 时间
                :mod (s9tq / temporal-quantity :quant 1 :unit 天)
                :purpose (s9wc / 完成-01
                    :ARG0 s9ds
                    :ARG1 (s9wk / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9ws / 优胜者)
        :ARG1 (s9ex / 豁免权
            :mod (s9ch / 挑战
                :mod (s9nx / 下一场)))
        :aspect process))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10m / 必须-01
        :ARG1 (s10d / 设计-01
            :ARG0 (s10ds / 设计师
                :mod (s10ms / 每队))
            :ARG1 (s10u / 制服
                :quant 5
                :unit 款
                :mod (s10gw / 工作))
            :affectee (s10cl / 俱乐部
                :mod (s10pp / 乒乓)
                :mod (s10sj / 社交)
                :ARG1-of (s10cr / 创办-01
                    :ARG0 (s10p / individual-person
                        :name (s10n / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10id / identity-91
                            :ARG2 (s10yy / 演员
                                :mod (s10zm / 知名))
                            :aspect state))
                    :aspect performance))
            :aspect process)
        :aspect state)
    :op2 (s10bh / 包含-01
        :ARG0 s10u
        :ARG1 (s10and / and
            :op1 (s10f1 / 服
                :mod (s10m1 / 男)
                :mod (s10sy / 侍应))
            :op2 (s10f2 / 服
                :mod (s10f / 女)
                :mod s10sy)
            :op3 (s10f3 / 服
                :mod (s10qt / 球童)))
        :aspect state)
    :op3 (s10ad / 采用-01
        :ARG0 (s10bench / 挑战
            :mod (s10bn / 本次))
        :ARG1 (s10and2 / and
            :op1 (s10w1 / 模特儿
                :quant 3
                :unit 名
                :mod (s10f4 / 女))
            :op2 (s10w2 / 模特儿
                :quant 2
                :unit 名
                :mod (s10m2 / 男)))
        :mod (s10bing / 并)
        :aspect process))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11ds / 设计师
            :mod (s11ms / 每队))
        :ARG2 (s11bud / and
            :op1 (s11bg / 预算
                :mod (s11mq / monetary-quantity :quant 500 :unit 美元))
            :op2 (s11tm / 时间
                :mod (s11tq / temporal-quantity :quant 1 :unit 天)
                :purpose (s11wc / 完成-01
                    :ARG0 s11ds
                    :ARG1 (s11wk / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11ws / 优胜者)
        :mod (s11bj / 不仅)
        :ARG1 (s11ex / 豁免权
            :mod (s11ch / 挑战
                :mod (s11nx / 下一场)))
        :aspect process)
    :op3 (s11zz / 作为-01
        :ARG1 (s11yo / 设计
            :mod (s11yb / 优胜)
            :possessor s11ws)
        :ARG2 (s11u / 制服
            :mod (s11gw / 工作)
            :possessor (s11spin / company
                :name (s11sn / name :op1 "SPiN")))
        :mod (s11bing / 并)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12m / 必须-01
        :ARG1 (s12d / 设计-01
            :ARG0 (s12ds / 设计师
                :quant 2
                :unit 队)
            :affectee (s12h / individual-person
                :name (s12hn / name :op1 "海蒂·克隆"))
            :ARG1 (s12dr / 礼服
                :quant 2
                :unit 款
                :purpose (s12xc / 宣传-01
                    :ARG1 (s12pr / product
                        :name (s12pn / name :op1 "「" :op2 "Surprise" :op3 "」")
                        :possessor s12h)))
            :aspect process)
        :aspect state)
    :op2 (s12d2 / 设计-01
        :ARG0 (s12ds2 / 设计师
            :mod (s12mw / 每队))
        :ARG1 (s12ad / 礼服
            :quant 4
            :unit 款
            :purpose (s12pz / 拍摄-01
                :ARG1 (s12ad2 / 广告
                    :mod (s12tv / 电视))))
        :aspect process)
    :op3 (s12d3 / 设计-01
        :ARG0 s12ds2
        :ARG1 (s12ld / 礼服
            :quant 2
            :unit 款
            :purpose (s12cm / 出席-01
                :ARG1 (s12fb / 发布会
                    :mod (s12xv / 香水))))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13ds / 设计师
            :mod (s13ms / 每队))
        :ARG2 (s13bud / and
            :op1 (s13bg / 预算
                :mod (s13mq / monetary-quantity :quant 1200 :unit 美元))
            :op2 (s13tm / 时间
                :mod (s13tq / temporal-quantity :quant 1 :unit 天)
                :purpose (s13wc / 完成-01
                    :ARG0 s13ds
                    :ARG1 (s13wk / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13ws / 设计师
            :quant 2
            :unit 位
            :mod (s13yo / 优胜))
        :mod (s13bj / 不仅)
        :ARG1 (s13ex / 豁免权
            :mod (s13ch / 挑战
                :mod (s13nx / 下一场)))
        :aspect process)
    :op3 (s13cz / 穿-01
        :ARG0 (s13hd / individual-person
            :name (s13hn / name :op1 "海迪"))
        :ARG1 (s13dd / 设计
            :quant 2
            :unit 款
            :mod (s13yo2 / 优胜))
        :purpose (s13and / and
            :op1 (s13sh / 拍摄-01
                :ARG1 (s13ad / 广告
                    :mod (s13tv / 电视)))
            :op2 (s13cm / 出席-01
                :ARG1 (s13fb / 发布会
                    :mod (s13xv / 香水))))
        :mod (s13fb2 / 分别)
        :mod (s13bing / 并)
        :aspect process))

# ::snt 14
# sentence level graph:
(s14m / 必须-01
    :ARG1 (s14a / and
        :op1 (s14zy / 作为-01
            :ARG1 (s14and / and
                :op1 (s14hua / 花)
                :op2 (s14su / 素材))
            :ARG2 (s14cl / 材料
                :mod (s14tz / 挑战
                    :mod (s14bc / 本次)))
            :aspect state)
        :op2 (s14d / 设计-01
            :ARG0 (s14ds / 设计师
                :mod (s14ms / 每队))
            :ARG1 (s14xl / 系列
                :quant 1
                :unit 个
                :ARG0-of (s14bh / 包含-01
                    :ARG1 (s14sh / 设计
                        :quant 6
                        :unit 款)
                    :aspect state))
            :aspect process))
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15ds / 设计师
            :mod (s15ms / 每队))
        :ARG2 (s15bud / and
            :op1 (s15bg / 预算
                :mod (s15mq / monetary-quantity :quant 2500 :unit 美元))
            :op2 (s15tm / 时间
                :mod (s15tq / temporal-quantity :quant 2 :unit 天)
                :purpose (s15wc / 完成-01
                    :ARG0 s15ds
                    :ARG1 (s15wk / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15ws / 优胜者)
        :ARG1 (s15ex / 豁免权
            :mod (s15ch / 挑战
                :mod (s15nx / 下一场)))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / have-reason-91
        :ARG1 (s16sel / 选择-01
            :ARG0 (s16dz / 设计师
                :mod (s16tm / team
                    :name (s16tmn / name :op1 "梦之队")))
            :ARG1 (s16jr / 加入-01
                :ARG0 (s16dd / 队员
                    :quant 2
                    :source (s16bc / team
                        :name (s16bcn / name :op1 "保持真我队")))
                :ARG1 s16tm
                :aspect process)
            :aspect process)
        :ARG2 (s16rs / 关系
            :topic (s16pn / 人数
                :ARG1-of (s16jn / 均-00
                    :polarity -
                    :aspect state)))
        :aspect state)
    :op2 (s16ch / 选择-01
        :ARG0 s16tm
        :ARG1 (s16and / and
            :op1 (s16lay / individual-person
                :name (s16ln / name :op1 "Layana"))
            :op2 (s16sta / individual-person
                :name (s16sn / name :op1 "Stanley")))
        :mod (s16jg / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17ch / 选择-01
        :ARG0 (s17tm / team
            :name (s17tn / name :op1 "保持真我队"))
        :ARG1 (s17jr / 加入-01
            :ARG0 (s17dd / 队员
                :quant 1
                :unit 名
                :source (s17mt / team
                    :name (s17mtn / name :op1 "梦之队")))
            :ARG1 s17tm
            :aspect process)
        :mod (s17tb / 同样)
        :mod (s17ky / 并)
        :aspect process)
    :op2 (s17ch2 / 选择-01
        :ARG0 s17tm
        :ARG1 (s17mi / individual-person
            :name (s17min / name :op1 "Michelle"))
        :mod (s17jg / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18r / 剩下-00
        :ARG1 (s18ds / 设计师
            :mod (s18ten / 十强))
        :temporal (s18h / 后
            :op1 (s18x / 选择-01
                :ARG0 s18ds
                :ARG1 (s18p / 拍档
                    :possessor s18ds)
                :mod (s18cx / 重新)
                :aspect performance))
        :aspect state)
    :op2 (s18m / 必须-01
        :ARG1 (s18d / 设计-01
            :ARG0 s18ds
            :ARG1 (s18l / 礼裙
                :quant 1
                :unit 款
                :mod (s18gh / 晚会
                    :mod (s18bi / 毕业)))
            :material (s18jd / 胶带)
            :aspect process)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19ds / 设计师)
        :ARG2 (s19tm / 时间
            :mod (s19lt / less-than
                :op1 (s19tq / temporal-quantity :quant 1 :unit 天)))
        :purpose (s19wc / 完成-01
            :ARG0 s19ds
            :ARG1 (s19wk / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s19g / 前往-01
        :ARG0 s19ds
        :ARG1 (s19bh / 晚会
            :mod (s19bi / 毕业)
            :place (s19sc / 学校
                :mod (s19mou / 某)))
        :temporal (s19ws / 晚上)
        :mod (s19gn / 更)
        :aspect process)
    :op3 (s19zs / 展示-01
        :ARG0 s19ds
        :ARG1 (s19dz / 设计
            :possessor s19ds)
        :recipient (s19gs / 高中生)
        :aspect performance)
    :op4 (s19tj / 投选-00
        :ARG0 s19gs
        :ARG1 (s19xs / 设计
            :mod (s19xh / 心爱)
            :possessor s19ds)
        :manner (s19fs / 方式
            :ARG1-of (s19tp / identity-91
                :ARG2 (s19vv / 投票-01
                    :ARG0 s19gs
                    :aspect performance)
                :aspect state))
        :mod (s19bing / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20w / 优胜者
        :mod (s20c / 挑战
            :mod (s20bc / 本次)))
    :ARG1 (s20ex / 豁免权
        :mod (s20ch / 挑战
            :mod (s20nx / 下一场)
            :mod (s20la / 最后)))
    :aspect process)

# ::snt 21
# sentence level graph:
(s21m / 必须-01
    :ARG1 (s21a / and
        :op1 (s21w / 为-02
            :ARG0 (s21mu / 美术馆
                :name (s21mn / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21ins / 灵感)
            :aspect process)
        :op2 (s21yy / 运用-01
            :ARG0 (s21ds / 设计师
                :mod (s21ms / 每队))
            :ARG1 (s21sf / 软件
                :mod (s21bl / 布料)
                :ARG1-of (s21tg / 提供-01
                    :ARG0 (s21hp / company
                        :name (s21hn / name :op1 "惠普公司"))
                    :aspect performance))
            :aspect process)
        :op3 (s21d / 设计-01
            :ARG0 s21ds
            :ARG1 (s21cl / 布料
                :mod (s21hw / 花纹))
            :aspect process)
        :op4 (s21yy2 / 运用-01
            :ARG0 s21ds
            :ARG1 s21cl
            :aspect process)
        :op5 (s21d2 / 设计-01
            :ARG0 s21ds
            :ARG1 (s21and / and
                :op1 (s21sx / 时装
                    :mod (s21qp / 前卫派))
                :op2 (s21cw / 成衣))
            :aspect process))
    :aspect state)

# ::snt 22
# sentence level graph:
(s22h / have-91
    :ARG1 (s22ds / 设计师
        :mod (s22ms / 每队))
    :ARG2 (s22bud / and
        :op1 (s22bg / 预算
            :mod (s22mq / monetary-quantity :quant 200 :unit 美元)
            :purpose (s22gm / 购买-01
                :ARG0 s22ds
                :ARG1 (s22ob / 布料
                    :mod (s22qt / 其他))
                :aspect performance))
        :op2 (s22tm / 时间
            :mod (s22tq / temporal-quantity :quant 2 :unit 天)
            :purpose (s22wc / 完成-01
                :ARG0 s22ds
                :ARG1 (s22wk / 作品)
                :aspect performance)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23ws / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23nb / 计算机
            :quant 1
            :unit 部
            :mod (s23bj / 笔记本))
        :op2 (s23mq / monetary-quantity
            :quant 10000
            :unit 美元
            :ARG1-of (s23tg / 提供-01
                :ARG0 (s23hp / company
                    :name (s23hn / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect process)

# ::snt 24
# sentence level graph:
(s24r / and
    :op1 (s24a / but-91
        :ARG1 (s24g / 告知-01
            :ARG2 (s24ds / 设计师
                :mod (s24wq / 五强)
                :ARG1-of (s24rm / 剩下-00
                    :aspect state))
            :ARG1 (s24pq / 进行-04
                :polarity -
                :ARG1 (s24cz / 挑战
                    :quant (s24sy / 所有)
                    :temporal (s24qq / 起
                        :op1 (s24bt / 挑战
                            :mod (s24bc / 本次))))
                :manner (s24xf / 形式
                    :ARG1-of (s24id / identity-91
                        :ARG2 (s24dz / 队制)
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :ARG2 (s24id2 / identity-91
            :ARG1 (s24bj / 本季)
            :ARG2 (s24ts / 赛季
                :mod (s24tu / 团体))
            :aspect state))
    :op2 (s24xh / 协助-02
        :ARG0 (s24sx / 助手
            :mod (s24zf / 缝纫))
        :ARG1 (s24ds2 / 设计师)
        :ARG2 (s24cm2 / 完成-01
            :ARG0 s24ds2
            :ARG1 (s24wk / 作品)
            :aspect performance)
        :temporal (s24hh / 后
            :op1 (s24tl / 挑战))
        :aspect process)
    :op3 (s24ii / identity-91
        :ARG1 s24sx
        :ARG2 (s24ds3 / 设计师
            :ARG1-of (s24tt / 淘汰-01
                :temporal (s24ea / 早前)
                :aspect performance))
        :mod (s24wh / 却)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25m / 必须-01
        :ARG1 (s25d / 设计-01
            :ARG0 (s25ds / 设计师
                :mod (s25tz / 挑战
                    :mod (s25bc / 本次)))
            :affectee (s25mag / magazine
                :name (s25mn / name :op1 "美丽佳人"))
            :ARG1 (s25sh / 时装
                :quant 1
                :unit 套
                :mod (s25fm / 封面
                    :mod (s25zz / 杂志)))
            :aspect process)
        :aspect state)
    :op2 (s25h / have-91
        :ARG1 (s25dd / 设计师
            :quant (s25mw / 每位))
        :ARG2 (s25bud / and
            :op1 (s25bg / 预算
                :mod (s25mq / monetary-quantity :quant 250 :unit 美元))
            :op2 (s25tm / 时间
                :mod (s25tq / temporal-quantity :quant 1 :unit 天)
                :purpose (s25wc / 完成-01
                    :ARG0 s25dd
                    :ARG1 (s25wk / 作品)
                    :aspect performance)))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26g / 穿-01
        :ARG0 (s26p / individual-person
            :name (s26pn / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26dz / 设计
            :mod (s26yy / 优胜))
        :aspect process)
    :op2 (s26k / 刊载-01
        :ARG0 (s26mg / magazine
            :name (s26mn / name :op1 "美丽佳人" :op2 "美国版"))
        :ARG1 s26dz
        :temporal (s26t / date-entity :year 2013 :month 5)
        :place (s26cv / 封面)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27m / 必须-01
        :ARG1 (s27g / 前往-01
            :ARG0 (s27and / and
                :op1 (s27ds / 设计师)
                :op2 (s27as / 助手
                    :mod (s27zf / 缝纫)))
            :goal (s27and2 / and
                :op1 (s27ld / city
                    :name (s27ldn / name :op1 "伦敦"))
                :op2 (s27bl / city
                    :name (s27bln / name :op1 "巴黎"))
                :op3 (s27bz / city
                    :name (s27bzn / name :op1 "柏林"))
                :op4 (s27bs / city
                    :name (s27bsn / name :op1 "巴塞罗那")))
            :mod (s27fb / 分别)
            :aspect process)
        :aspect state)
    :op2 (s27j / 汲取-01
        :ARG0 s27ds
        :ARG1 (s27lj / 灵感)
        :aspect process)
    :op3 (s27dz / 设计-01
        :ARG0 s27ds
        :ARG1 (s27gz / 时装
            :quant 1
            :unit 款
            :mod (s27gd / 高级)
            :mod (s27dx / 定制))
        :aspect process))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28id / identity-91
        :ARG1 (s28tz / 挑战
            :mod (s28bc / 本次))
        :ARG2 (s28sd / 生死战)
        :mod (s28tg / 同样)
        :aspect state)
    :op2 (s28ts / 淘汰-01
        :ARG1 (s28mi / individual-person
            :name (s28min / name :op1 "Michelle"))
        :temporal (s28sc / 挑战
            :mod (s28sh2 / 上场))
        :aspect performance)
    :op3 (s28yy / 运用-01
        :ARG0 s28mi
        :ARG1 (s28jh / 机会
            :ord (s28od / ordinal-entity :value 2)
            :ARG1-of (s28gy / 给予-01
                :ARG0 (s28rv / 评审
                    :refer-number plural)
                :ARG2 s28mi
                :aspect performance))
        :aspect performance)
    :op4 (s28m / 必须-01
        :ARG1 (s28and / and
            :op1 (s28l / 留-01
                :ARG0 s28mi
                :ARG1 (s28ny / city
                    :name (s28nn / name :op1 "纽约市"))
                :aspect process)
            :op2 (s28zh / 找寻-01
                :ARG0 s28mi
                :ARG1 (s28ins / 灵感)
                :aspect process))
        :mod (s28qe / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG1 (s29ds / 设计师
        :quant (s29mw / 每位))
    :ARG2 (s29bud / and
        :op1 (s29bg / 预算
            :mod (s29mq / monetary-quantity :quant 1000 :unit 美元))
        :op2 (s29tm / 时间
            :mod (s29tq / temporal-quantity :quant 2 :unit 天)
            :purpose (s29wc / 完成-01
                :ARG0 s29ds
                :ARG1 (s29wk / 作品)
                :aspect performance)))
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30id / identity-91
        :ARG1 (s30ch / 挑战
            :mod (s30bc / 本次))
        :ARG2 (s30ls / 挑战
            :mod (s30jl / 最后)
            :mod (s30bj / 本季))
        :mod (s30tq / 同样)
        :aspect state)
    :op2 (s30xv / 选出-01
        :ARG0 (s30pj / 评审
            :refer-number plural)
        :ARG1 (s30dz / 设计师)
        :temporal s30ch
        :mod (s30bx / 并)
        :purpose (s30jj / 晋身-00
            :ARG1 s30dz
            :goal (s30sw / 时装周)
            :aspect process)
        :aspect process))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31m / 必须-01
        :ARG1 (s31d / 设计-01
            :ARG0 (s31ds / 设计师
                :mod (s31sq / 四强))
            :ARG1 (s31xl / 系列
                :quant 1
                :unit 个
                :mod (s31qz / 秋装)
                :ARG0-of (s31bh / 包含-01
                    :ARG1 (s31g / 设计
                        :quant 12
                        :unit 款)
                    :aspect state))
            :temporal (s31ti / 内
                :op1 (s31tq / temporal-quantity :quant 4 :unit 月))
            :aspect process)
        :aspect state)
    :op2 (s31yy / 运用-01
        :ARG0 s31ds
        :ARG1 (s31by / 预算
            :mod (s31mq / monetary-quantity :quant 10000 :unit 美元))
        :aspect process)
    :op3 (s31ca / 拜访-01
        :ARG0 (s31tg / individual-person
            :name (s31tn / name :op1 "提姆·冈恩"))
        :ARG1 s31ds
        :manner (s31qin / 亲自)
        :aspect process)
    :op4 (s31zd / 指导-02
        :ARG0 s31tg
        :ARG1 s31ds
        :aspect process)
    :op5 (s31hz / 协助-02
        :ARG0 (s31sx / 助手
            :mod (s31zf / 缝纫))
        :ARG1 s31ds
        :ARG2 (s31wc / 完成-01
            :ARG0 s31ds
            :ARG1 (s31sj / 设计)
            :aspect performance)
        :temporal (s31hh / 后
            :op1 (s31hz2 / 回到-00
                :ARG1 s31ds
                :goal (s31ny / city
                    :name (s31nn / name :op1 "纽约"))))
        :aspect process))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / but-91
        :ARG1 (s32m / 必须-01
            :ARG1 (s32s / 展示-01
                :ARG0 (s32ds / 设计师
                    :mod (s32sq / 四强))
                :ARG1 (s32xl / 款
                    :quant 3
                    :unit 款)
                :ARG2 (s32ps / 评审
                    :refer-number plural)
                :temporal (s32hh / 后
                    :op1 (s32hz / 回到-00
                        :ARG1 s32ds
                        :goal (s32ny / city
                            :name (s32nn / name :op1 "纽约"))))
                :aspect performance)
            :aspect state)
        :ARG2 (s32ip / 晋身-00
            :ARG1 (s32r / 人
                :quant 3)
            :goal (s32tw / 时装周)
            :mod (s32zh / 只有)
            :aspect process))
    :op2 (s32xx / 选出-01
        :ARG0 s32ps
        :ARG1 (s32dz / 设计师)
        :purpose (s32jj / 晋身-00
            :ARG1 s32dz
            :goal s32tw
            :aspect process)
        :aspect process))

# ::snt 33
# sentence level graph:
(s33m / 必须-01
    :ARG1 (s33a / and
        :op1 (s33yy / 运用-01
            :ARG0 (s33ds / 设计师
                :mod (s33sq / 三强))
            :ARG1 (s33sj / 时间
                :ARG1-of (s33sy / 剩下-00
                    :aspect state))
            :aspect process)
        :op2 (s33jx / 继续-01
            :ARG1 (s33zb / 准备-01
                :ARG0 s33ds
                :ARG1 (s33sr / 系列
                    :mod (s33zh / 时装周)
                    :mod (s33zj / 最后))
                :aspect process)
            :aspect process)
        :op3 (s33sh / 试衣-01
            :ARG0 s33ds
            :affectee (s33mo / 模特儿)
            :aspect process)
        :op4 (s33dh / 讨论-01
            :ARG0 s33ds
            :ARG1 (s33and / and
                :op1 (s33fx / 发型)
                :op2 (s33hs / 化妆))
            :companion (s33zx / 造型师)
            :aspect process)
        :op5 (s33zs / 展示-01
            :ARG0 s33ds
            :ARG1 (s33sx / 系列
                :mod (s33zh2 / 时装))
            :temporal (s33zz / 最后)
            :place (s33zh3 / 时装周)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34ps / 评审
        :refer-number plural)
    :ARG1 (s34cw / 冠军
        :mod (s34ji / 本季))
    :manner (s34d / 点出-01
        :ARG0 s34ps
        :ARG1 (s34yq / 优缺点
            :possessor (s34xl / 系列))
        :aspect performance)
    :mod (s34zh / 最后)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91
        :ARG1 (s35j / 集
            :mod (s35b / 本))
        :ARG2 (s35r / 回顾
            :topic (s35s / 季
                :ord (s35o / ordinal-entity :value 11)))
        :aspect state)
    :op2 (s35hw / 回顾-01
        :ARG0 (s35and / and
            :op1 (s35ds / 设计师
                :quant (s35sy / 所有)
                :mod (s35ss / 季
                    :ord (s35so / ordinal-entity :value 11)))
            :op2 (s35ed / 编辑
                :mod (s35gj / 高级)
                :mod (s35st / 时尚)
                :possessor (s35mg / magazine
                    :name (s35mn / name :op1 "美丽佳人"))))
        :ARG1 (s35w / 往事
            :mod (s35bj / 本季))
        :mod (s35yt / 一同)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
            (s1d :overlap s1b)
            (s1b :after s7c)
            (document-creation-time :overlap s2e)
            (document-creation-time :overlap s3i)
            (document-creation-time :overlap s3d)
            (document-creation-time :overlap s3c)
            (document-creation-time :overlap s4e)
            (document-creation-time :overlap s5g)
            (document-creation-time :overlap s6g)
            (document-creation-time :before s7c)
            (document-creation-time :before s7t)
            (document-creation-time :before s7f)
            (document-creation-time :overlap s8m)
            (document-creation-time :overlap s9h)
            (document-creation-time :overlap s10m)
            (document-creation-time :overlap s11h)
            (document-creation-time :overlap s12m)
            (document-creation-time :overlap s13h)
            (document-creation-time :overlap s14m)
            (document-creation-time :overlap s15h)
            (document-creation-time :overlap s16h)
            (document-creation-time :overlap s17ch)
            (document-creation-time :overlap s18m)
            (document-creation-time :overlap s19h)
            (document-creation-time :overlap s20g)
            (document-creation-time :overlap s21m)
            (document-creation-time :overlap s22h)
            (document-creation-time :overlap s23g)
            (document-creation-time :overlap s24a)
            (document-creation-time :overlap s25m)
            (document-creation-time :overlap s26g)
            (document-creation-time :overlap s27m)
            (document-creation-time :overlap s28m)
            (document-creation-time :overlap s29h)
            (document-creation-time :overlap s30xv)
            (document-creation-time :overlap s31m)
            (document-creation-time :overlap s32m)
            (document-creation-time :overlap s33m)
            (document-creation-time :overlap s34x)
            (document-creation-time :overlap s35a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1sj)
            (author :full-affirmative s1b)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2id)
            (author :full-affirmative s3i)
            (author :full-affirmative s3d)
            (author :full-affirmative s3c)
            (author :full-affirmative s3ti)
            (author :full-affirmative s3g)
            (author :full-affirmative s3id)
            (author :full-affirmative s4e)
            (author :full-affirmative s4z)
            (author :full-affirmative s5g)
            (author :full-affirmative s5tv)
            (author :full-affirmative s5ol)
            (author :full-affirmative s5gt)
            (author :full-affirmative s5sl)
            (author :full-affirmative s5dz)
            (author :full-affirmative s6g)
            (author :full-affirmative s6w)
            (author :full-affirmative s6pb)
            (author :full-affirmative s6pv)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7id)
            (author :full-affirmative s7f)
            (author :full-affirmative s8m)
            (author :full-affirmative s8w)
            (author :full-affirmative s8d)
            (author :full-affirmative s8dai)
            (author :full-affirmative s9h)
            (author :full-affirmative s9g)
            (author :full-affirmative s9wc)
            (author :full-affirmative s10m)
            (author :full-affirmative s10d)
            (author :full-affirmative s10cr)
            (author :full-affirmative s10id)
            (author :full-affirmative s10bh)
            (author :full-affirmative s10ad)
            (author :full-affirmative s11h)
            (author :full-affirmative s11g)
            (author :full-affirmative s11wc)
            (author :full-affirmative s11zz)
            (author :full-affirmative s12m)
            (author :full-affirmative s12d)
            (author :full-affirmative s12xc)
            (author :full-affirmative s12pz)
            (author :full-affirmative s12d2)
            (author :full-affirmative s12d3)
            (author :full-affirmative s12cm)
            (author :full-affirmative s13h)
            (author :full-affirmative s13wc)
            (author :full-affirmative s13g)
            (author :full-affirmative s13cz)
            (author :full-affirmative s13sh)
            (author :full-affirmative s13cm)
            (author :full-affirmative s14m)
            (author :full-affirmative s14zy)
            (author :full-affirmative s14d)
            (author :full-affirmative s15h)
            (author :full-affirmative s15wc)
            (author :full-affirmative s15g)
            (author :neutral-affirmative s16sel)
            (author :neutral-affirmative s16jr)
            (author :full-affirmative s16h)
            (author :full-affirmative s16ch)
            (author :full-affirmative s17ch)
            (author :full-affirmative s17jr)
            (author :full-affirmative s17ch2)
            (author :full-affirmative s18r)
            (author :full-affirmative s18x)
            (author :full-affirmative s18m)
            (author :full-affirmative s18d)
            (author :full-affirmative s19h)
            (author :full-affirmative s19wc)
            (author :full-affirmative s19g)
            (author :full-affirmative s19zs)
            (author :full-affirmative s19tj)
            (author :full-affirmative s19tp)
            (author :full-affirmative s19vv)
            (author :full-affirmative s20g)
            (author :full-affirmative s21m)
            (author :full-affirmative s21w)
            (author :full-affirmative s21yy)
            (author :full-affirmative s21tg)
            (author :full-affirmative s21d)
            (author :full-affirmative s21yy2)
            (author :full-affirmative s21d2)
            (author :full-affirmative s22h)
            (author :full-affirmative s22gm)
            (author :full-affirmative s22wc)
            (author :full-affirmative s23g)
            (author :full-affirmative s23tg)
            (author :full-affirmative s24g)
            (author :full-negative s24pq)
            (author :full-affirmative s24id)
            (author :full-affirmative s24id2)
            (author :full-affirmative s24xh)
            (author :full-affirmative s24cm2)
            (author :full-affirmative s24ii)
            (author :full-affirmative s24tt)
            (author :full-affirmative s25m)
            (author :full-affirmative s25d)
            (author :full-affirmative s25h)
            (author :full-affirmative s25wc)
            (author :full-affirmative s26g)
            (author :full-affirmative s26k)
            (author :full-affirmative s27m)
            (author :full-affirmative s27g)
            (author :full-affirmative s27j)
            (author :full-affirmative s27dz)
            (author :full-affirmative s28id)
            (author :full-affirmative s28ts)
            (author :full-affirmative s28yy)
            (author :full-affirmative s28gy)
            (author :full-affirmative s28m)
            (author :full-affirmative s28l)
            (author :full-affirmative s28zh)
            (author :full-affirmative s29h)
            (author :full-affirmative s29wc)
            (author :full-affirmative s30id)
            (author :full-affirmative s30xv)
            (author :neutral-affirmative s30jj)
            (author :full-affirmative s31m)
            (author :full-affirmative s31d)
            (author :full-affirmative s31yy)
            (author :full-affirmative s31ca)
            (author :full-affirmative s31zd)
            (author :full-affirmative s31hz)
            (author :full-affirmative s31wc)
            (author :full-affirmative s31hz2)
            (author :full-affirmative s32m)
            (author :full-affirmative s32s)
            (author :full-affirmative s32ip)
            (author :full-affirmative s32xx)
            (author :full-affirmative s32jj)
            (author :full-affirmative s33m)
            (author :full-affirmative s33yy)
            (author :full-affirmative s33jx)
            (author :full-affirmative s33zb)
            (author :full-affirmative s33sh)
            (author :full-affirmative s33dh)
            (author :full-affirmative s33zs)
            (author :full-affirmative s34x)
            (author :full-affirmative s34d)
            (author :full-affirmative s35i)
            (author :full-affirmative s35hw))
    :coref ((s1s :same-entity s2b)
            (s2b :same-entity s3s)
            (s3s :same-entity s4b)
            (s4b :same-entity s7b)
            (s4d :same-entity s7d)
            (s8p :subset-of s7d)
            (s9ds :subset-of s7d)
            (s3hd :same-entity s12h)
            (s12h :same-entity s13hd)
            (s3tim :same-entity s31tg)
            (s3mag :same-entity s5mg)
            (s5mg :same-entity s6mag)
            (s6mag :same-entity s25mag)
            (s25mag :same-entity s26mg)
            (s26mg :same-entity s35mg)
            (s7ny :same-entity s8ny)
            (s8ny :same-entity s28ny)
            (s28ny :same-entity s31ny)
            (s31ny :same-entity s32ny)
            (s17mi :same-entity s28mi)
            (s28rv :same-entity s30pj)
            (s30pj :same-entity s32ps)
            (s32ps :same-entity s34ps))
    )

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
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 节目 :quant 1; 节目 :unit 个; 个 ... (5 more)
  you have, the gold does not: 首播-01 :ARG0 country; 首播-01 :ARG1 show; name :op3 "第十一季"; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 节目 :topic 设计-01; 设计-01 :aspect state
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 有别-01 :aspect state; and :op3 进行-04; 进行-04; 进行-04 :ARG0 挑战赛; 进行-04 :manner 形式; 形式 :mod 队制; 进行-04 :mod 都; 进行-04 :aspect performance
  you have, the gold does not: and :op1 不同-01; 不同-01; 不同-01 :ARG1 本季; 不同-01 :ARG2 季; 季; 季 :mod 以往; 季 :mod 各; 各; 不同-01 :aspect state; identity-91 :aspect state; and :op3 进行-01; 进行-01; 进行-01 :ARG1 挑战赛; 挑战赛 :mod 都 ... (5 more)
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: identity-91 :ARG2 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; 担任-01 :ARG0 individual-person; 担任-01 :companion 总监; have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志"; 担任-01 :aspect performance; 取代-01 :ARG0 设计师 ... (15 more)
  you have, the gold does not: identity-91 :ARG2 person; identity-91 :ARG1 person; 担任-01 :ARG0 and; and; and :op1 person; and :op2 总监; 总监 :possessor magazine; name :op1 "美丽佳人"; 担任-01 :aspect process; 取代-01 :ARG1 位置; 位置 :possessor person; person; person :name name; 取代-01 :ARG2 设计师 ... (8 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔; 争取-01 :aspect performance; 争取-01 :temporal 本季
  you have, the gold does not: have-91; have-91 :ARG1 本季; have-91 :ARG2 设计师; 争取-01 :ARG1 头衔; 争取-01 :aspect process; have-91 :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 得到-01; and; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别; 专访-01 :aspect performance; and :op2 vehicle; vehicle ... (44 more)
  you have, the gold does not: and :op1 专访; 专访; 专访 :mod 特别; 专访 :medium magazine; and :op2 car-make; car-make; car-make :name name; car-make :quant 1; car-make :unit 辆; and :op3 科技; 提供-01 :ARG1 科技; 创业金 :quant monetary-quantity; and :op5 机会; 机会 :topic 销售-01 ... (1 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 胜出-01 :companion 设计师; 胜出-01 :aspect performance; identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01 :ARG0 magazine; 刊登-01 :aspect performance; 25000; 美元; 提供-01 :aspect performance
  you have, the gold does not: 胜出-01 :ARG1 设计师; 机会 :topic 刊登-01; 刊登-01 :ARG1 magazine; 刊登-01 :ARG2 模特儿; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 设计师 :unit 位; 位; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: 告知-01 :ARG1 identity-91; 赛季 :mod 团体; 告知-01 :ARG2 设计师; and :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先; 分为-01 :mod 并; 分为-01 :aspect performance
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01 :ARG0 设计师; 设计师 :mod 每位; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 city; city; city :name name; name; name :op1 "纽约"; 为-02 :ARG1 灵感; 灵感; 为-02 :aspect state; 为-02 :purpose 设计-01; 设计-01 :manner 风格 ... (6 more)
  you have, the gold does not: 须-01 :ARG1 设计师; 须-01 :ARG2 灵感-00; 灵感-00; 时装 :mod 能够-01; 能够-01; 能够-01 :ARG0 设计师; 设计师; 能够-01 :ARG1 代表-01; 时装; 风格 :mod 自己; 自己; 能够-01 :aspect state; 设计-01 :aspect process; 设计-01 :mod 每位
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; and :op2 时间; 时间; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity ... (18 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 预算; 预算 :quant monetary-quantity; and :op2 完成-01; 设计师; 设计师 :mod 每队; 每队; 完成-01 :temporal date-entity; date-entity; date-entity :day 1; and :op3 获得-01; 获得-01 :ARG1 淘汰豁免权; 淘汰豁免权; 淘汰豁免权 :mod 下一场 ... (1 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :mod 每; 每; 须-01 :ARG1 设计-01; 设计-01 :affectee 俱乐部; 俱乐部; 创办-01 :ARG1 俱乐部; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name ... (29 more)
  you have, the gold does not: and :op1 设计-01; 设计师 :mod 每队; 每队; 制服 :purpose 工作-01; 工作-01; 工作-01 :ARG1 乒乓; 创办-01 :ARG1 制服; 创办-01 :ARG0 actor; actor; actor :name name; 制服 :aspect state; 设计-01 :aspect process; and :op2 包含-01; 制服 ... (9 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; and :op2 时间; 时间; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity ... (36 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 预算; 预算 :quant monetary-quantity; and :op2 完成-01; 设计师; 设计师 :mod 每队; 每队; 完成-01 :temporal date-entity; date-entity; date-entity :day 1; and :op3 获得-01; 获得-01 :ARG1 淘汰豁免权; 淘汰豁免权; 淘汰豁免权 :topic 挑战 ... (12 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :quant 2; 须-01 :ARG1 设计-01; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01; 宣传-01 :ARG1 company; company; company :name name ... (50 more)
  you have, the gold does not: and :op1 设计-01; 设计师 :mod 两队; 两队; 礼服 :mod 宣传; 宣传; 宣传 :ARG1 香水品牌; 香水品牌; 用作-00 :ARG1 香水品牌; 用作-00; 礼服 :mod Surprise; Surprise; and :op2 设计-01; 设计-01 :ARG1 礼服; 设计-01 :aspect process ... (4 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; and :op2 时间; 时间; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity ... (58 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 预算; 预算 :quant monetary-quantity; 获得-01 :ARG0 设计师; 设计师; 设计师 :mod 优胜; 获得-01 :ARG1 淘汰豁免权; 淘汰豁免权; 淘汰豁免权 :topic 挑战; and :op3 穿着-01; 穿着-01; 穿着-01 :ARG0 person; person; person :name name ... (13 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 须-01 :ARG1 作为-01; 作为-01 :ARG1 and; and :op1 花; and :op2 素材; 素材 :material 五金; 作为-01 :ARG2 材料; 材料 :place 挑战; 作为-01 :purpose 设计-01; 包含-01 :ARG0 系列; 包含-01 :aspect state; 设计-01 :aspect performance
  you have, the gold does not: and :op1 设计-01; 设计师 :mod 每队; 包含-01 :ARG1 系列; and :op2 作为-01; 作为-01 :ARG1 材料; 材料 :mod 花; 材料 :mod 五金; 材料 :mod 素材; 作为-01 :ARG2 挑战
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; and :op2 时间; 时间; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity ... (17 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 预算; 预算 :quant monetary-quantity; and :op2 完成-01; 设计师; 设计师 :mod 每队; 每队; 完成-01 :temporal date-entity; date-entity; date-entity :day 2; and :op3 获得-01; 获得-01 :ARG1 淘汰豁免权; 淘汰豁免权; 淘汰豁免权 :topic 挑战
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; organization; organization :name name; name; name :op1 "梦之队"; 队员 :unit 名; 名; organization :part 队员; organization; organization :name name; name; name :op1 "保持真我队" ... (33 more)
  you have, the gold does not: 设计师 :mod 梦之队; 梦之队; 队员 :mod 保持真我队; 保持真我队; 选择-01 :ARG2 加入-01; 加入-01 :ARG1 梦之队; 梦之队; 鉴于-00 :ARG1 选择-01; 鉴于-00; 鉴于-00 :ARG2 关系; 关系; 关系 :mod 人数; 人数 :mod 不均; 不均 :ARG1 两队 ... (2 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; name; name :op1 "保持真我队"; 队员 :unit 名; 名; 队员 :part organization; organization; organization :name name; name; name :op1 "梦之队" ... (16 more)
  you have, the gold does not: 选择-01 :ARG0 设计师; 设计师; 设计师 :mod 保持真我队; 保持真我队; 队员 :mod 梦之队; 梦之队; 选择-01 :ARG2 加入-01; 加入-01 :ARG1 保持真我队; 保持真我队; 选择-01 :mod 并; 并; 选择-01 :aspect process
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG1 胶带; 胶带; 作为-01 :ARG2 材料; 材料; 材料 :place 挑战; 挑战; 挑战 :mod 本次 ... (31 more)
  you have, the gold does not: empty
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; have-91 :ARG2 时间; 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1 ... (44 more)
  you have, the gold does not: empty
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; ordinal-entity :quant 1; ordinal-entity :unit 个; 个 ... (6 more)
  you have, the gold does not: 优胜者 :poss 挑战; 获得-01 :ARG1 淘汰豁免权; 淘汰豁免权; 淘汰豁免权 :topic 挑战; 挑战 :mod 最后; ordinal-entity :value 1; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人 :quant 2; implicit-predicate :ARG2 队; 队; 队 :quant 1; implicit-predicate :aspect state; 须-01 :aspect state; and :op2 须-01; 须-01 ... (57 more)
  you have, the gold does not: and :op1 设计-01; 设计师 :quant 2; 设计师 :unit 人; 设计-01 :ARG1 花纹布料; 花纹布料; 设计-01 :manner 软件; and :op2 设计-01; 设计师; 设计师 :mod 每队; 每队; 设计-01 :ARG1 时装; 设计-01 :ARG2 成衣; 设计-01 :aspect process
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: 设计师 :part 每队; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; have-91 :purpose 购买-01; 购买-01; 购买-01 :ARG0 设计师; 购买-01 :ARG1 布料; 布料; 布料 :mod 其他; 其他; 购买-01 :aspect performance ... (15 more)
  you have, the gold does not: 设计师 :mod 每队; 预算 :quant monetary-quantity; and :op2 完成-01; 设计师; 设计师 :mod 每队; 每队; 完成-01 :temporal date-entity; date-entity; date-entity :day 2
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: and :op1 计算机; 计算机; 计算机 :mod 笔记本; 笔记本; 计算机 :quant 1; 计算机 :unit 部; monetary-quantity :value 10000; 美元; 提供-01 :aspect performance
  you have, the gold does not: and :op1 笔记本计算机; 笔记本计算机; 笔记本计算机 :quant 1; 笔记本计算机 :unit 部; monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01; 告知-01 :ARG1 and; and; and :op1 进行-04; 进行-04; 进行-04 :ARG0 挑战; 挑战; 挑战 :quant 所有; 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; 队制; have-manner-91 :polarity - ... (58 more)
  you have, the gold does not: empty
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计师; 设计-01 :ARG1 时装; 时装; 时装 :unit 套; 套; 时装 :quant 1; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志 ... (39 more)
  you have, the gold does not: empty
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; 穿-01 :ARG1 设计; 设计 :mod 优胜; 优胜; 穿-01 :aspect performance; 刊载-01 :ARG0 封面; 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: and :op1 穿着-01; 穿着-01; 穿着-01 :ARG0 person; person; person :name name; 穿着-01 :ARG1 设计; 优胜-01 :ARG1 设计; 优胜-01; 穿着-01 :aspect performance; 刊载-01 :ARG1 封面; 刊载-01 :ARG2 magazine; 刊载-01 :temporal date-entity
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 须-01 :ARG1 前往-01; 前往-01; 前往-01 :ARG0 设计师; 前往-01 :ARG1 时尚之都; 时尚之都; 时尚之都 :place continent; continent; continent :name name; name; name :op1 "欧洲"; include-91 :ARG1 时尚之都 ... (52 more)
  you have, the gold does not: empty
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; 挑战; 挑战 :mod 本次; 本次; identity-91 :ARG2 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; 运用-01 :ARG0 individual-person; individual-person; individual-person :name name; 淘汰-01 :ARG1 individual-person; 淘汰-01 ... (25 more)
  you have, the gold does not: 运用-01 :ARG0 person; person; person :name name; 运用-01 :ARG1 生死战; 给予-01 :ARG1 生死战; 评审 :quant 2; 给予-01 :ARG2 person; 给予-01 :ARG3 机会; 运用-01 :mod 同样; and :op2 找寻-01; 找寻-01 :ARG0 person; 找寻-01 :place city; 找寻-01 :mod 须; 须 ... (1 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; and :op2 时间; 时间; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity ... (11 more)
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 预算; 预算 :quant monetary-quantity; 预算 :temporal date-entity; date-entity; date-entity :day 2
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 挑战; identity-91 :ARG2 挑战; 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; 最后; ordinal-entity :unit 场; 场 ... (13 more)
  you have, the gold does not: and :op1 选出-01; 能够-01 :ARG1 设计师; 能够-01; 能够-01 :ARG2 晋身-00; 晋身-00 :ARG1 设计师; 选出-01 :temporal 挑战; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 四强; 四强; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算 ... (83 more)
  you have, the gold does not: empty
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :mod 四强; 四强; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01 ... (35 more)
  you have, the gold does not: and :op1 展示-01; 展示-01; 展示-01 :ARG0 s31p; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 展示-01 :ARG2 评审; 展示-01 :temporal 回到-00; 回到-00; 回到-00 :ARG0 s31p; 回到-00 :goal city; 展示-01 :aspect performance; 晋身-00 :ARG1 设计师
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 三强; 三强; 须-01 :ARG1 and; and; and :op1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 时间; 时间; 时间 :mod 剩下; 剩下 ... (59 more)
  you have, the gold does not: empty
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 评审 :refer-number plural; 冠军 :mod 本季; 点出-01 :purpose 选出-01; 点出-01; 点出-01 :ARG0 评审; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其 ... (3 more)
  you have, the gold does not: 冠军 :poss 本季; 选出-01 :manner 透过-00; 透过-00; 透过-00 :ARG1 点出-00; 点出-00; 点出-00 :ARG1 优缺点; 优缺点; 优缺点 :poss 系列; 系列 :poss 评审
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 本集; 本集; identity-91 :ARG2 回顾-01; 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季 ... (29 more)
  you have, the gold does not: empty
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (author :full-affirmative 进行-04(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (document-creation-time :before 争取-01(s4)); (本季(s3) :same-entity 本季(s4)); (document-creation-time :before 得到-01(s5)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)) ... (391 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (首播-01(s1) :before and(s2)); (author :full-affirmative 不同-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 进行-01(s2)); (and(s2) :overlap and(s3)); (and(s3) :overlap have-91(s4)); (author :full-affirmative have-91(s4)); (have-91(s4) :overlap 得到-01(s5)); (author :full-affirmative 得到-01(s5)); (得到-01(s5) :overlap 得到-01(s6)); (得到-01(s6) :overlap and(s7)); (author :full-affirmative 分为-01(s7)); (and(s7) :before 设计-01(s8)); (设计-01(s8) :before and(s9)); (author :full-affirmative and(s9)); (and(s9) :before and(s10)); (author :full-affirmative and(s10)); (and(s10) :before and(s11)); (author :full-affirmative and(s11)); (and(s11) :before and(s12)); (author :full-affirmative and(s12)); (person(s3) :same-entity 设计师(s12)); (and(s12) :before and(s13)); (author :full-affirmative and(s13)); (设计师(s12) :same-entity person(s13)); (and(s13) :before and(s14)); (author :full-affirmative and(s14)) ... (18 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 节目 :quant 1; 节目 :unit 个; 个 ... (5 more)
  you have, the gold does not: and; and :op1 identity-91; name :op3 "第十一季"; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 节目 :topic 设计-01; 设计-01 :aspect state; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 有别-01 :aspect state; 进行-04 :ARG0 挑战赛; 形式 :mod 队制
  you have, the gold does not: and :op1 有别于-00; 有别于-00; 有别于-00 :ARG1 本季; 有别于-00 :ARG2 季; 季; 季 :quant 各; 各; 季 :mod 以往; 有别于-00 :aspect state; identity-91 :aspect state; 进行-04 :ARG1 挑战赛; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 队制 ... (1 more)
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 担任-01 :ARG0 individual-person; 担任-01 :companion 总监; have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; name :op3 "杂志"; 担任-01 :aspect performance; 取代-01 :ARG0 设计师; 取代-01 :ARG1 person; person; person :name name; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审 ... (7 more)
  you have, the gold does not: 担任-01 :ARG0 and; and; and :op1 individual-person; and :op2 总监; 总监 :possessor magazine; 担任-01 :aspect state; 取代-01 :ARG1 individual-person; 取代-01 :ARG2 设计师; 取代-01 :place 位置; 位置 :mod 评审; 取代-01 :temporal 起; 起; 起 :op1 本季; 取代-01 :aspect process ... (3 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 位; 争取-01 :ARG2 头衔; 争取-01 :aspect performance; 争取-01 :temporal 本季
  you have, the gold does not: exist-91; exist-91 :ARG1 本季; exist-91 :ARG2 设计师; 争取-01 :ARG1 头衔; 争取-01 :aspect endeavor; exist-91 :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 得到-01; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别; 专访-01 :aspect performance; name :op3 "汽车"; 型 :temporal date-entity; 辆 ... (25 more)
  you have, the gold does not: and :op1 专访; 专访; 专访 :mod 特别; 专访 :topic magazine; 型 :mod date-entity; and :op3 提供-01; and :mod monetary-quantity; and :op4 提供-01; 创业金 :mod monetary-quantity; and :op5 获得-01; 机会 :topic 销售-01; 销售-01 :ARG0 company; 设计-01 :aspect state; 销售-01 :aspect process ... (2 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01; 刊登-01 :ARG0 magazine; 刊登-01 :aspect performance; and :op2 monetary-quantity; 25000; 美元; 得到-01 :aspect performance
  you have, the gold does not: 机会 :topic 刊载-01; 刊载-01; 刊载-01 :ARG0 magazine; 刊载-01 :ARG1 模特儿; 刊载-01 :aspect process; and :op2 提供-01; 得到-01 :mod 并; 并; 得到-01 :aspect process
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 来到-01 :ARG0 设计师; 位; 来到-01 :ARG1 city; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: 来到-01 :ARG1 设计师; 来到-01 :goal city; 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state; 告知-01 :ARG2 设计师; and :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先; 分为-01 :mod 并; 分为-01 :aspect performance
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :mod 每位; 须-01 :ARG1 为-02; 为-02 :aspect state; 为-02 :purpose 设计-01; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance; 款; 设计-01 :aspect performance; 须-01 :aspect state
  you have, the gold does not: 必须-01; 必须-01 :ARG1 and; and; and :op1 为-02; 为-02 :aspect process; and :op2 设计-01; 设计师 :quant 每位; 风格 :possessor 设计师; 设计-01 :aspect process; 必须-01 :aspect state
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; 天; identity-91 :aspect state; have-91 :purpose 完成-01; 获得-01 :ARG1 权 ... (10 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; 时间 :purpose 完成-01; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod 挑战; 获得-01 :aspect process
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :mod 每; 每; 须-01 :ARG1 设计-01; and :op1 侍应服; 侍应服; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女 ... (11 more)
  you have, the gold does not: and :op1 必须-01; 必须-01; 必须-01 :ARG1 设计-01; 设计师 :mod 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; identity-91 :aspect state; 设计-01 :aspect process; 必须-01 :aspect state; and :op2 包含-01; and :op1 服; 服; 服 :mod 男 ... (12 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; 天; identity-91 :aspect state; have-91 :purpose 完成-01; 获得-01 :ARG1 权 ... (20 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; 时间 :purpose 完成-01; 获得-01 :mod 不仅; 不仅; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod 挑战; 获得-01 :aspect process; and :op3 作为-01; 作为-01; 作为-01 :ARG1 设计 ... (6 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :quant 2; 须-01 :ARG1 设计-01; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01 :ARG1 company; company; company :name name; name :op1 "Surprise" ... (39 more)
  you have, the gold does not: and :op1 必须-01; 必须-01; 必须-01 :ARG1 设计-01; 设计师 :quant 2; 设计师 :unit 队; name :op1 "海蒂·克隆"; 礼服 :purpose 宣传-01; 宣传-01 :ARG1 product; product; product :name name; name :op1 "「"; name :op2 "Surprise"; name :op3 "」"; product :possessor individual-person ... (12 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; 天; identity-91 :aspect state; have-91 :purpose 完成-01; 获得-01 :ARG0 优胜者 ... (34 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; 时间 :purpose 完成-01; 获得-01 :ARG0 设计师; 设计师; 设计师 :quant 2; 设计师 :unit 位; 设计师 :mod 优胜; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod 挑战; 获得-01 :aspect process ... (16 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 须-01 :ARG1 作为-01; 素材 :material 五金; 五金; 材料 :place 挑战; 作为-01 :purpose 设计-01; 款; 个; 设计-01 :aspect performance
  you have, the gold does not: 必须-01; 必须-01 :ARG1 and; and :op1 作为-01; and; 材料 :mod 挑战; and :op2 设计-01; 设计师 :mod 每队; 设计-01 :aspect process; 必须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; 天; identity-91 :aspect state; have-91 :purpose 完成-01; 获得-01 :ARG1 权 ... (10 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; 时间 :purpose 完成-01; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod 挑战; 获得-01 :aspect process
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员 :unit 名; 名; organization :part 队员; organization; organization :name name; 加入-01 :ARG1 organization; 加入-01 :aspect performance; 选择-01 :place 挑战 ... (14 more)
  you have, the gold does not: and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 选择-01; 设计师 :mod team; team; team :name name; 选择-01 :ARG1 加入-01; 队员 :source team; team; team :name name; 加入-01 :ARG1 team; 加入-01 :aspect process; 选择-01 :aspect process; have-reason-91 :ARG2 关系 ... (10 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; 选择-01 :ARG1 队员; 名; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person ... (3 more)
  you have, the gold does not: and; and :op1 选择-01; 选择-01 :ARG0 team; team; team :name name; 选择-01 :ARG1 加入-01; 队员 :source team; team; team :name name; 加入-01 :ARG1 team; 加入-01 :aspect process; 选择-01 :mod 并; 并; 选择-01 :aspect process ... (5 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG1 胶带; 作为-01 :ARG2 材料; 材料; 材料 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 作为-01 :purpose 设计-01 ... (9 more)
  you have, the gold does not: and; and :op1 剩下-00; 剩下-00; 剩下-00 :ARG1 设计师; 剩下-00 :temporal 后; 拍档 :possessor 设计师; 剩下-00 :aspect state; and :op2 必须-01; 必须-01; 必须-01 :ARG1 设计-01; 礼裙 :mod 晚会; 设计-01 :material 胶带; 设计-01 :aspect process; 必须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; 天; 不足-01 :aspect state; have-91 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 晚会 :topic 毕业; 前往-01 :purpose 展示-01; 展示-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师 ... (10 more)
  you have, the gold does not: 时间 :mod less-than; less-than; less-than :op1 temporal-quantity; 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 前往-01 :temporal 晚上; 晚上; 前往-01 :mod 更; 更; 前往-01 :aspect process; and :op3 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计 ... (17 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1 ... (8 more)
  you have, the gold does not: 优胜者 :mod 挑战; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod 挑战; 挑战 :mod 最后; 获得-01 :aspect process
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队; 队 :quant 1; implicit-predicate :aspect state; 须-01 :aspect state; and :op2 须-01 ... (31 more)
  you have, the gold does not: 必须-01; 必须-01 :ARG1 and; and :op1 为-02; 为-02; 为-02 :ARG0 美术馆; 美术馆; 美术馆 :name name; 为-02 :ARG1 灵感; 为-02 :aspect process; 设计师 :mod 每队; 每队; 软件 :mod 布料; 运用-01 :aspect process; and :op3 设计-01 ... (5 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; 设计师 :part 每队; have-91 :ARG2 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; identity-91 :ARG1 时间 ... (6 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; and :op1 预算; 预算 :mod monetary-quantity; 预算 :purpose 购买-01; and :op2 时间; 时间 :mod temporal-quantity; 时间 :purpose 完成-01
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 部; monetary-quantity :value 10000; 美元; 获得-01 :aspect performance
  you have, the gold does not: monetary-quantity :quant 10000; 获得-01 :aspect process
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; 进行-04 :ARG0 挑战; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 助手 :topic 缝纫; 协助-02 :place 挑战; 挑战 :mod 其后; 其后; have-reason-91 :ARG1 协助-02 ... (9 more)
  you have, the gold does not: and :op1 but-91; but-91; but-91 :ARG1 告知-01; 剩下-00 :ARG1 设计师; 剩下-00; 剩下-00 :aspect state; 告知-01 :ARG1 进行-04; 进行-04 :polarity -; 进行-04 :ARG1 挑战; 挑战 :temporal 起; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式; identity-91 :ARG2 队制 ... (12 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and :op1 设计-01; 套; 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; 设计-01 :aspect performance; 设计师 :mod 每位; 美元; 天; have-91 :purpose 完成-01
  you have, the gold does not: and :op1 必须-01; 必须-01; 必须-01 :ARG1 设计-01; 设计师 :mod 挑战; 设计-01 :affectee magazine; magazine; magazine :name name; 封面 :mod 杂志; 设计-01 :aspect process; 必须-01 :aspect state; 设计师 :quant 每位; 时间 :purpose 完成-01
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 穿-01 :aspect performance; 刊载-01 :ARG0 封面; 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: 穿-01 :aspect process; 刊载-01 :ARG0 magazine; 刊载-01 :ARG1 设计; 刊载-01 :temporal date-entity; 刊载-01 :place 封面
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 前往-01; 前往-01 :ARG0 设计师; 前往-01 :ARG1 时尚之都; 时尚之都; 时尚之都 :place continent; continent; continent :name name; name :op1 "欧洲"; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; name ... (13 more)
  you have, the gold does not: and :op1 必须-01; 必须-01; 必须-01 :ARG1 前往-01; 前往-01 :ARG0 and; and :op1 设计师; and :op2 助手; 助手 :mod 缝纫; 前往-01 :goal and; and; 前往-01 :mod 分别; 分别; 前往-01 :aspect process; 必须-01 :aspect state; and :op2 汲取-01 ... (4 more)
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 淘汰-01 :mod 险; 险; ordinal-entity :unit 次; 次; and :op2 须-01; 须-01; 须-01 :ARG0 individual-person; 须-01 :ARG1 留-01; 留-01 :mod 却; 留-01 :purpose 找寻-01 ... (3 more)
  you have, the gold does not: and :op1 identity-91; and :op2 淘汰-01; 淘汰-01 :temporal 挑战; 挑战; 挑战 :mod 上场; 上场; and :op3 运用-01; 给予-01 :aspect performance; and :op4 必须-01; 必须-01; 必须-01 :ARG1 and; and; and :op1 留-01; 留-01 :aspect process ... (4 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; 设计师 :mod 每位; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; 天; identity-91 :aspect state; have-91 :purpose 完成-01
  you have, the gold does not: have-91 :ARG1 设计师; 设计师 :quant 每位; have-91 :ARG2 and; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; 时间 :purpose 完成-01
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; ordinal-entity :unit 场; 场; 设计师 :ARG1 晋身-00; 晋身-00 :ARG1 时装周; 晋身-00 :aspect performance; 选出-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次 ... (1 more)
  you have, the gold does not: 挑战 :mod 最后; 挑战 :mod 本季; 选出-01 :temporal 挑战; 选出-01 :mod 并; 并; 选出-01 :purpose 晋身-00; 晋身-00 :ARG1 设计师; 晋身-00 :goal 时装周; 晋身-00 :aspect process; 选出-01 :aspect process
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; 美元; identity-91 :aspect state; 运用-01 :purpose 设计-01; 款 ... (28 more)
  you have, the gold does not: and :op1 必须-01; 必须-01; 必须-01 :ARG1 设计-01; 系列 :mod 秋装; 设计-01 :temporal 内; 设计-01 :aspect process; 必须-01 :aspect state; and :op2 运用-01; 预算 :mod monetary-quantity; 运用-01 :aspect process; and :op3 拜访-01; 拜访-01 :aspect process; and :op4 指导-02; 指导-02 ... (11 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列 ... (26 more)
  you have, the gold does not: and :op1 but-91; but-91; but-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 款; 款 :quant 3; 款 :unit 款; 展示-01 :ARG2 评审; 展示-01 :temporal 后; 后 :op1 回到-00; 回到-00 ... (14 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 and; 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; 完成-01; 完成-01 :ARG0 设计师; 完成-01 :ARG1 工作; 工作; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and :op1 试-01 ... (26 more)
  you have, the gold does not: 必须-01; 必须-01 :ARG1 and; 剩下-00 :ARG1 时间; 剩下-00; 剩下-00 :aspect state; 运用-01 :aspect process; and :op2 继续-01; 继续-01; 继续-01 :ARG1 准备-01; 系列 :mod 时装周; 系列 :mod 最后; 准备-01 :aspect process; 继续-01 :aspect process; and :op3 试衣-01 ... (12 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 选出-01 :temporal 最后
  you have, the gold does not: 选出-01 :manner 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :possessor 系列; 选出-01 :mod 最后
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: identity-91 :ARG1 本集; 本集; identity-91 :ARG2 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity :unit 季; 回顾-01; 回顾-01 :ARG0 设计师; 设计师 :part implicit-argument; 回顾-01 :manner 一同; 回顾-01 :companion 编辑; 编辑 :topic 时尚; have-org-role-91 :ARG3 编辑 ... (3 more)
  you have, the gold does not: identity-91 :ARG1 集; 集; 集 :mod 本; 本; identity-91 :ARG2 回顾; 回顾; 回顾 :topic 季; 季 :ord ordinal-entity; 回顾-01 :ARG0 and; and; and :op1 设计师; 设计师 :mod 季; 季; 季 :ord ordinal-entity ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (document-creation-time :before 争取-01(s4)); (document-creation-time :before 得到-01(s5)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 得到-01(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 获得-01(s5)); (document-creation-time :before 得到-01(s6)); (得到-01(s6) :overlap 刊登-01(s6)) ... (325 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :overlap 进行-04(s2)); (author :full-affirmative 有别于-00(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 担任-01(s3)); (document-creation-time :overlap 取代-01(s3)); (document-creation-time :overlap exist-91(s4)); (author :full-affirmative exist-91(s4)); (document-creation-time :overlap 得到-01(s5)); (author :full-affirmative 得到-01(s5)); (author :full-affirmative 获得-01(s5)); (magazine(s3) :same-entity magazine(s5)); (document-creation-time :overlap 得到-01(s6)); (author :full-affirmative 刊载-01(s6)); (首播-01(s1) :after 来到-01(s7)); (document-creation-time :before 告知-01(s7)); (document-creation-time :before 分为-01(s7)); (author :full-affirmative identity-91(s7)); (author :full-affirmative 分为-01(s7)); (document-creation-time :overlap 必须-01(s8)); (author :full-affirmative 必须-01(s8)); (设计师(s8) :subset-of 设计师(s7)); (document-creation-time :overlap have-91(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative 获得-01(s9)); (author :full-affirmative 完成-01(s9)) ... (110 more)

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
