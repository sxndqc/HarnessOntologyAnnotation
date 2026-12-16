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

- READ FIRST. Most lost points come from graphs the scorer cannot read, and from documents left unfinished, not from wrong labels.
  - ANNOTATE EVERY SENTENCE OF THE DOCUMENT, then the document-level block. In one practice run the annotator stopped after sentence 13 of 59 with "I have not finished…" and scored zero on 46 sentences. A long document (50+ sentences) is normal. If time or space is short, write SHORTER graphs: root event, its main arguments, names. Never stop, and never apologise.
  - Your answer starts directly with `# ::snt 1`. Write NO text before it, between the graphs or after them: no "Wait:", no "Here is the corrected…", no notes. You cannot revise later. Each sentence gets ONE graph, written once.
  - ONE malformed node makes the WHOLE sentence unreadable, so it scores zero. If you are unsure of a part, leave it out and close the brackets.
  - EVERY VARIABLE IS DEFINED ONCE. The latest run 2 lost all of sentence 20 because it wrote `(s20r / and …)` as the root and later `(s20r / 人士 …)` inside it. Before you define a variable, make sure that name is not already used in the sentence. A safe habit: s20a, s20b, s20c … in order, never re-used.
  - Every variable you USE must be DEFINED in the same sentence. Runs have used undefined variables (s27dl, s50o …). To re-use a node, write the exact variable you defined earlier in that sentence.
  - Never write placeholders. The latest run wrote `:op1 (temporal-quantity-node-placeholder)`, which has no variable. If you cannot fill a node, leave it out.
  - NEVER put `?` in a role (`:mod?`, `:ARG0?`, `(author :negative? e)`). Each one zeroed its sentence. If you don't know the role, use :mod, or drop the part.
  - NEVER write `...` anywhere.
  - A concept is ONE token with NO SPACE. Runs have written `(过 凡)`, `(大 萧条)` and `(自由 神像)`. Before you close each node, look at its concept. If it has a space, split it: modifier word → :mod, head word → the concept. A name goes in name ops.
  - EVERY `(` must be followed by `sNx / concept`.
  - Other malformed nodes seen: `:polarity- (…)`; `(s31e / time-entity 10:00)`; a number used as a concept (write (date-entity :year 1930)); a whole graph on one line.
  - A bare word as a role value is lost (`:unit 美元`, `:mod 这`, `:mod 情报`, `:mod 都`). Write `:mod (s3z / 这)`. Only numbers, `-`, `+` and attribute values may stand without parentheses. The latest run 1 wrote bare words dozens of times (`:mod 金属`, `:mod 绝密`, `:mod 安全` …), and each one lost the node.
  - Never invent concepts. Seen and wrong: `alliance`, `evening`, `time-entity`, `media`, `terrorist`, `television`, `statue`, `DNA` (gold: `dna`), `actor` as a named-entity type.
  - Named-entity types go ONLY on nodes with :name. 当局, 政府, 情报 机关, 美方, 唱片 公司, 黑帮, 清真寺 (generic) stay Chinese words. The latest run 2 wrote government-organization, company and criminal-organization for them, and `(religious-organization :name "清真寺")` for a generic mosque. All of these were wrong.
  - Write one node per line, indented. Check every `(` and `)` before you go on to the next sentence.
- Form:
  - Every sentence writes its own node for each entity, even one just mentioned. The link to earlier mentions goes in :coref.
  - Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
  - Never write `:modal-strength` inside a graph. Never write English concepts for Chinese words: English only for abstract concepts and for named-entity types with `:name`.
  - Lists longer than 10 items: ONE `and` with :op1 … :op25 (the gold did this for 25 countries). Never nest `and` inside `and` to stay under op10.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:time` outside date-entity, `:cost`, `:scope`, `:domain`, `:destination`, `:only`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:quote-of`, `:beneficiary`, `:and`, `:possessum`, `:experiencer` on a noun.
  - Use :place, :goal and :possessor.
  - Used in the gold: `:end-state`, `:source`, `:material` (金属 容器 → 容器 :material (金属)), `:era`, `:medium`, `:range`, `:affectee` (表达 同情 向 X → 表达-01 :affectee X), `:example`, `:companion`, `:causer`, `:substitute`, `:subtraction`, `:timezone`, `:quant-of`, `:purpose-of`, `:manner-of`, `:cause-of`, `:place-of`, `:temporal-of`, `:reason-of`, `:topic-of`.
  - `:result` was used for 合成 为 Y / 击 致 昏倒.
  - Never hang coordinated clauses on a verb with extra numbered roles. Put the clauses under `and` / `consecutive`.
- People:
  - A named person is ALWAYS `individual-person`, never `person`. The latest run 2 again wrote `person` for EVERY named person (格兰德, 阿比迪, 萨尔曼, 亚莉安娜 …) and lost every one of them. Check every :name node: a person name → individual-person.
    - A name written as one token with `·` is one op. A name with `·` as separate tokens (马克 · 米勒) keeps it as its own op: :op1 "马克" :op2 "·" :op3 "米勒".
    - A title written inside the name (葛培理 牧师) was kept as an op of the name.
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). 他们 → (person :refer-person 3rd :refer-number plural). 它 / 此 (as an argument) → (thing :refer-person 3rd :refer-number singular).
  - Plain 人 / 别人 / 人们 / 众人 stay Chinese words. N 人 → (人 :quant N), never (person :quant N): run 2 lost 23 人, 119 人, 59 人 and 12 人 this way.
  - X们 (评审们, 父母们) → (X :refer-number plural).
  - A dropped subject → (sNi / implicit-argument), and put it in the coref chain. 事发 → (事发-01 :ARG0 (implicit-argument)).
  - Age: 13 岁 的 X → (X :age (temporal-quantity :quant 13 :unit (岁))). In the latest gold, 22 岁 的 移民 → (移民 :age 22).
  - Agent nouns ending in 者 / 人: 读者 → (者 :ARG0-of (读-01)). 袭击者 → (者 :ARG0-of (袭击-01)). 伤者 → (者 :ARG0-of (伤-01)). 受害者 → (者 :ARG1-of (受害-01)). 负责人 → (人 :ARG0-of (负责-01)). 影评人 was kept whole.
  - A fictional race or species → (ethnic-group :name …).
  - Nationality or ethnicity:
    - 犹太人 → (人 :mod (ethnic-group :name (name :op1 "犹太"))).
    - 法国 科学家 → (科学家 :place (country 法国)). 美国 演员 → (演员 :mod (country 美国)).
    - 英国 籍 中东 裔 移民 → (移民 :mod (裔 :mod (world-region 中东))), with 籍 → (籍 :mod (country 英国)). 中东 → world-region.
- Positions, kinship and memberships:
  - "role of org" → (person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 role)). ALWAYS give the org when it is in the text. 美国 前 总统 柯林顿 → (individual-person 柯林顿 :ARG1-of (have-org-role-92 :ARG2 (country 美国) :ARG3 (总统 :mod (前)))). 内政 大臣 → :ARG3 (大臣 :mod (内政)). 情报 机构 的 官员 → (官员 :ARG1-of (have-org-role-92 :ARG2 (机构 :mod (情报)))). (The latest gold spelled it have-org-role-91 with the same argument numbers.)
  - Two posts in two orgs → two have-org-role nodes on the person. Several roles in ONE org re-use the same have-org-role node.
  - Kinship: the kin noun is the node, with :ARG3-of. 袭击者 的 父亲 → (父亲 :ARG3-of (have-rel-role-92 :ARG2 (者 :ARG0-of (袭击-01)))). 他 的 弟弟 likewise. A kin noun next to a name: 阿贝迪 23 岁 的 哥哥 伊斯梅尔 → (individual-person 伊斯梅尔 :ARG1-of (identity-91 :ARG2 (哥哥 :age 23 :ARG4-of (have-rel-role-92 :ARG1 (individual-person 阿贝迪))))). 妻儿 → (person :ARG1-of (have-rel-role-92 :ARG2 X :ARG3 (妻儿))).
  - An apposition that is not a post → identity-91: 神秘 女子 克拉拉 → (克拉拉 :ARG1-of (identity-91 :ARG2 (女子 :mod (神秘)))). 歌手 格兰德 → (individual-person :ARG1-of (identity-91 :ARG2 (歌手))). 另 一 决赛 队伍 阿森纳 足球 俱乐部 → (sports-organization … :ARG1-of (identity-91 :ARG2 (队伍 …))). 主场 酋长 球场 → (sports-facility … :ARG1-of (identity-91 :ARG2 (主场))).
  - X 是 A ，B ，C → (identity-91 :ARG1 X :ARG2 (and A B C)).
  - 任 / 担任 + post → state, except a one-off act in a story → performance.
  - Ordinals: 第十一届 → :ord (ordinal-entity :value 11 :unit (届)). 第 5 集 → :ord (ordinal-entity :value 5), never :quant. 首次 / 首个 / 首部 → :ord (ordinal-entity :value 1 :unit (次 / 个 / 部)).
- Means, language and medium:
  - 以 X (语言, 讯号, 系统) / 通过 / 透过 X → :medium X. Only a real tool (技术, 乐器, a named 望远镜) is :instrument.
  - 利用 / 用 X + verb → the verb with :instrument X, and no 利用 node. 利用 遥控 炸药 破门 进入 房屋 → (consecutive :op1 (破-02 :ARG1 (门) :instrument (炸药 :mod (遥控-01))) :op2 (进入-01 :ARG1 (房屋))).
  - 电视 节目 → (节目 :medium (电视)). 科幻 电视剧 → (电视剧 :topic (科幻)).
  - 以 X 为 灵感 / 背景 → (为-02 :ARG0 agent :ARG1 (灵感 / 背景) :ARG2 X). 以 X 为主 → (为主-01 :ARG0 thing :ARG1 X).
  - 凭借 X → :reason (凭借-01 :ARG0 agent :ARG1 X).
  - 在 X 的 合作 / 帮助 下 → :reason (合作-01 …). 在 X 的 指令 下 → :cause (指令 :possessor X).
  - Languages are named entities: (language :name (name :op1 "普通话")).
- Places and names, as the gold writes them:
  - 中国 / 美国 / 英国 / 日本 / 巴勒斯坦 → country. 加东 / 台湾 → country-region. 欧洲 / 亚洲 → continent. 纽约 / 伦敦 / 曼彻斯特 → city. 大 曼彻斯特 → local-region. 华里区 / 法尔洛菲德 → city-district. 夏威夷 / 佛罗里达 州 → state. 山东 → province.
  - 地球 / 火星 / 月球 → planet.
  - A part of a place: 曼彻斯特 南部 → (南部 :part-of (city 曼彻斯特)). Never :mod. Neither run wrote this.
  - Named facilities:
    - streets → road;
    - buildings → building;
    - a named 美术馆 → museum;
    - 中央公园 / 阿尔伯特 广场 / 座堂 花园 → park (座堂 is one name op: :op1 "座堂" :op2 "花园");
    - named 球场 / 竞技场 → sports-facility. The gold kept the country in the name: 英国 曼彻斯特 竞技场 → (sports-facility :name (name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"));
    - a named station → station.
  - Media and works:
    - magazines → magazine;
    - newspapers → newspaper, with 《 》 kept as ops;
    - companies and broadcasters (BBC) → company;
    - TV series and named tours or shows → show;
    - a film → work-of-art;
    - a book → book;
    - Twitter / 推特 as a medium → (cultural-artifact :name …). A single tweet (这条 推特) → the plain word (推特).
  - Events and sports:
    - a named attack (伦敦 七七 爆炸案) → event;
    - named matches and competitions (欧霸杯 决赛, 英格兰 超级 联赛, 英格兰 足总杯 总决赛) → game;
    - clubs (曼联, 切尔西 足球 俱乐部) and 欧洲 足球 协会 → sports-organization;
    - bands and groups (酷玩 乐团, 黑眼 豆豆) → social-group;
    - a named university (索尔福德 大学) → school.
  - Other types:
    - 美军 / 解放军 / 爱尔兰 共和军 → armed-organization. 纳粹 / 民主党 → political-party.
    - 国务院 / NASA / 白厅 / 法国 内政 部 → government-organization.
    - X 协会 → organization. X 学会 / 科学院 → academic-organization.
    - 艾滋 → disease. X 节 → festival. A named prize → award. 国歌法 → law.
  - Nest places with :part-of or :place. 位于 卡迪夫 的 布特 公园 → (park :ARG0-of (位于-01 :ARG1 (city 卡迪夫))).
- Possession and part-whole:
  - "X 的 Y" → (Y :possessor X). 格兰德 的 演唱会 (the singer's show) → (演唱会 :ARG1-of (implicit-predicate :ARG0 格兰德)).
  - Parts of a thing, publication or episode, and body parts → :part-of: (剧本 :part-of (集 :mod (这))); (眼睛 :part-of person); (炸药 :part-of (炸弹)); (身躯 :part (者 …)).
  - Member of a group → :part / :part-of. 两队 球员 → (球员 :part-of (队 :quant 2)).
  - 1968 年 底 → (底 :part-of (date-entity :year 1968)).
  - 属 自己 的 X → (X :ARG0-of (属-02 :ARG1 owner)). Never belong-91 for 属.
  - 具 智慧 的 人 → (人 :ARG0-of (具-01 :ARG1 (智慧))).
- Demonstratives:
  - Keep the noun with :mod for the demonstrative: 这集 → (集 :mod (这)). 该 周报 → (周报 :mod (该)). 此一 事件 → (事件 :mod (此)). 这起 事件 → (事件 :mod (这起)). Never write (这集) as one concept.
  - 这时 / 此时 → :temporal (时 :mod (这)) or (此时).
  - 其 before a noun → :possessor or :part-of.
- Join the clauses under one root:
  - Events told in order (a plot, or the steps of a news event: 发现 …，出动; 称 …，并 在 第二天 主持; 暂停 服务 ，乘客 被 疏散 ，车站 继续 关闭; 加入 黑帮 ，近年 变成) → `consecutive`. Simultaneous or unordered facts → and.
  - When one line holds two sentences (two `。`), write (sNm / and :op1 … :op2 …).
  - Sentence-initial connectives:
    - 此外 / 另外 → (and :op1 (implicit-predicate) :op2 main event).
    - 比如 / 例如 → (implicit-argument :example main event).
    - 原来 → (have-reason-91 :ARG1 (implicit-predicate) :ARG2 explanation).
    - 在此 之前 → :temporal (之前 :op1 (thing :refer-person 3rd :refer-number singular)).
  - "X 是 一份 … 的 小报 ，以 … 而 闻名" → identity-91 root, with 闻名 as :ARG1-of (闻名-01) on the predicate noun.
- Clause relations:
  - X ，但 / 不过 / 可是 / 然而 Y → but-91 :ARG1 main clause :ARG2 the other. Sentence-initial 但 / 然而 with nothing before it → (but-91 :ARG2 event) with no :ARG1.
  - 虽然 / 尽管 X ，但 Y → but-91 :ARG1 Y :ARG2 X.
  - 另一边 厢 → (contrast-91 :ARG2 event).
  - 不但 没有 A ，反 B → (B :substitute (A :polarity -)).
  - 而 / 则 between parallel statements → and (or contrast-91). 不 是 A ，而是 B → and-but.
  - Cause: 由于 / 因为 X ，Y and X ，故 / 于是 Y → (have-reason-91 :ARG1 Y :ARG2 X). 因为 此一 事件 / 基于 安全 因素 → :reason (事件 …) / :reason (因素 :topic (安全)).
  - X 令 / 使 / 致使 Y → (X :cause-of Y). No 令 / 使 node, except a real order.
  - 为了 X / 为 V → :purpose V. 为此 → :purpose (此). V1 X 赶往 / 派遣 X 去 V2 → V2 as :ARG2 of 派遣-01.
  - 在 X 的 同时 ，Y → (have-temporal-91 :ARG1 Y :ARG2 X).
  - 如 / A、B 等 Y → (Y :example (and A B (等))). 琼斯 等 人 → (人 :example (and (琼斯) (等))).
  - 除了 X 外 ，亦 Y → subtract-91 or :subtraction. 其他 X → (X :subtraction the thing already named).
  - 联同 X → :companion X.
  - 受 X 影响 的 Y → (Y :ARG1-of (影响-01 :ARG0 X)).
  - 若 / 如果 X ，Y → (have-condition-91 :ARG1 Y :ARG2 X).
- Questions inside a clause:
  - 问 她 如何 认识 博士 → (问-01 :ARG1 (认识-01 :manner (umr-unknown))).
  - 不 知道 他 是 谁 → (知道-01 :polarity - :ARG1 (umr-unknown :ARG1-of (identity-91 :ARG2 他))).
  - 为何 V → (umr-unknown :reason-of V).
- Background clauses:
  - X 时 → :temporal (时 :op1 X), or simply :temporal (事发-01). X 后 → :temporal (后 :op1 X). A bare 后 ("后 被 开除") → :temporal (后) with no :op1.
  - X 期间 / 以前 / 前 / 前夕 likewise. 直到 X → :temporal (直到 :op1 X).
  - 事发 后 三天 / 几小时 → (implicit-argument :op1 (temporal-quantity … :temporal (后 :op1 (事发-01)))).
  - 从 + time → (开始 :op1 date). 自 X 以来 → :range (以来 :op1 X). 四个月内 → :range (内 :op1 (temporal-quantity …)).
  - 在 X 上 / 中 / 内 / 下 → :place (上 / 中 / 内 / 下 :op1 X). 藏 在 背包 中 → :place (中 :op1 (背包)).
  - Historical periods → :era. 大 萧条 → (date-entity :era (大萧条)).
- Times and frequency:
  - Clock times: (date-entity :time (sNh / h19m30)).
  - 当地 时间 → :timezone (时间 :mod (当地)) in the same date-entity.
  - Relative days go INSIDE the date-entity: 当晚 22 点 33 分 → (date-entity :day (当晚) :time (h22m33)). 第二天 1 点 32 分 → (date-entity :day (第二天) :time (h13m32)). 翌日 下午 → (date-entity :day (翌日) :timezone (下午)). 第二天 早上 → (第二天 :temporal (早上)).
  - 每天 两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
  - A duration → :duration (temporal-quantity :quant 3 :unit (天)).
  - Dates: (date-entity :year 2024 :month 4 :day 1). 1930 年代 → (date-entity :era 1930). 20 世纪 30 年代 → (date-entity :decade 30 :century 20). 16 年前 → :temporal (前 :op1 (temporal-quantity …)).
  - :temporal (word): 当晚, 当时, 随后, 其后, 事先, 早前, 最后, 最终, 终于, 后来, 曾, 曾经, 刚, 正在, 最近, 甫.
- Distances, scores and quantities:
  - 距离 为 2 公里 左右 → (距离-01 :ARG0 (and A B) :ARG1 (左右 :op1 (distance-quantity :quant 2 :unit (公里)))).
  - 给 这集 6.7 分 (满分 10) → (给-01 :ARG2 (score-on-scale-91 :ARG1 6.7 :ARG3 10)).
  - 发行量 达到 N 份 → (量 :quant-of (发行-01 …) :ARG1-of (have-quant-91 :ARG2 N :unit (份))).
  - 120 万 → 1200000. 一百万 英镑 → (monetary-quantity :quant 1000000 :unit (英镑)).
- Resources and prizes:
  - X 有 N 美元 的 预算 → have-91 with (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity …))).
  - 价值 五万美元 的 X → (X :ARG0-of (价值-01 :ARG1 money)).
  - 捐出 N 作为 基金 → (monetary-quantity … :ARG1-of (作为-01 :ARG2 (基金))).
- Predicates and nouns:
  - "称 / 宣布 / 认定 X 是 / 为 Y" → NO identity-91. Use the verb's own arguments:
    - 称 事件 是 "…袭击" → (称-01 :ARG1 (事件) :ARG2 (袭击-01 …));
    - 宣布 事件 为 恐怖 袭击 → (宣布-01 :ARG1 (事件) :ARG2 (袭击 :mod (恐怖)));
    - 认定 其 为 自杀 攻击 → (认定-02 :ARG1 X :ARG2 (攻击-01 :manner (自杀-01)));
    - 被 认为 对 X 不利 → (认为-02 :ARG1 thing :ARG2 (不利-01 :ARG1 X)).
    - Both runs used identity-91 here in five sentences.
  - 称 + a clause → 称-02 :ARG1 content. 称 X 为 / 是 Y → 称-01 :ARG1 X :ARG2 Y.
  - 有 "…" 联系 / 跟 X 有 联系 → (联系-02 :ARG1 X :ARG1 the other), with no 有 node. 有 X 的 嫌疑 → exist-91.
  - 疑似 X 的 Y → (Y :ARG0-of (疑似-01 :ARG1 X)), with (author :neutral-affirmative 疑似-node).
  - 怀疑 (is suspected of A, B, C) → (怀疑-01 :ARG1 (and A B C)), and each of A, B, C gets neutral-affirmative.
  - 受伤-01 takes :ARG0 (the injured). 成为-01: :ARG0 theme :ARG1 result.
  - Adverb-like words that have a PropBank sense became predicates over the event in the latest gold: 照常 举行 → (照常-01 :ARG0 (举行-01 …)); 不断 扩大 → (不断-01 :ARG0 (扩大-01)); 顺利 夺冠 → (顺利-01 :ARG0 (夺冠-01)); 共同 演出 → (演出-01 :ARG0-of (共同-01)). Look these up. Adverbs with no sense stay :mod / :manner.
  - Event nouns that head an argument and have a sense took -01 in the latest gold: 同情-01, 愤怒-01, 声明-01, 计划-01, 行动-01, 自信-01, 警觉-01, 非议-01, 追思-01, 可疑-01, 惨重-01, 不利-01. Plain nouns stay plain: 袭击 used as a label, 爆炸案, 事件, 地震, 申请, and role nouns (记者, 主席).
  - 须 + verb → 须-01, state. 必须 → 必须-01.
  - 告诉 / 告知 → :ARG0 speaker :ARG1 content :ARG2 hearer.
  - 有关 X 的 Y → (Y :ARG0-of (有关-01 :ARG2 X)). 相关 X → (X :ARG1-of (相关-01)).
  - Superlative: 最 X → (have-degree-91 :ARG2 (X-01) :ARG3 (最)). 最 深切 的 同情 → (同情-01 :manner (深切 :degree intensifier)).
  - Senses seen in the gold, from earlier documents:
    - 阻止-02, 回到-01 (never 回到-00), 回-01, 道别-01, 相识-01, 闲聊-01, 赞扬-02, 表示-02, 认为-02, 加入-02, 深信-01, 来临-01, 设在-01, 改为-01, 充当-01, 修改-01, 错-01, 有限-01, 众多-01, 不足-01, 被迫-01, 专用-01, 重-02, 异常-01, 格格不入-01.
    - -00 senses: 制伏-00, 诱使-00, 出演-00, 动手脚-00, 改掉-00, 编剧-00, 得分-00.
  - Senses from the latest gold: 声称-01, 被捕-01 (:ARG0 the arrested), 破-02, 投入-02, 指定-02, 要求-02, 认领-00, 走失-00, 走散-00, 掀翻-00, 穿透-00, 礼拜-00, 布告-00, 抵-02, 拍到-01 (:ARG2 the person), 惹来-01, 发动-02, 不知-01, 道-01, 获知-01, 决议-01.
  - Four-character idioms written as ONE token are one concept with a sense: 幸免于难-01, 全军覆没-01, 硕果仅存-01, 退而求其次-01, 大打折扣-01, 舍身取命-00. Never split them.
  - Other senses: 成-01, 成为-01, 跌-01, 摄-00, 当-02, 领养-00, 注销-00, 植入-00, 历经-01, 评为-01, 出土-01, 置-01, 要求-03, 分-01, 穿-01, 来到-01, 专访-01, 作为-02, 展示-01, 批-01, 售-01, 追溯-02, 限于-01, 通过-03 (exam) or 通过-01 (law), 满-02, 位于-01, 允许-01, 继续-01, 开始-01, 拥有-01, 引用-01, 报导-01, 宣称-01, 显示-01, 看-05, 有-04, 有-06, 具-01, 让-02, 来自-01, 设-01.
  - NEVER write 是-00, 是-01, 有-00, 有-01, 有-03, 但-00, 获-00, 尽管-00 or 事实上-00. 是 → identity-91. 有 → have-91 or exist-91. 尽管 → but-91. 事实上 → :mod (事实上).
  - 可: usually no node, with (author :neutral-affirmative e).
- Tokens:
  - Use the Chinese words as written, one node per token. 笔记本 计算机 → (计算机 :mod (笔记本)). 黑丝带 → (丝带 :mod (黑)). 多国 → (国 :quant (多)). 袭击 案 → (案 :mod (袭击-01)).
  - Exception: one word split into meaningless pieces was merged in the gold: 大 萧条 → 大萧条; 失败 品 → 失败品; 座 堂 → "座堂"; 特拉福德板 球场 → "特拉福德" "板球场".
  - Single compound tokens were split: 基因工程 → (工程 :mod (基因)); 此后 → (后 :op1 此); 反恐 → (反-01 :ARG1 (恐)); 恐怖主义 → (主义 :mod (恐怖)); 总教练 → (教练 :mod (总)).
  - Kept whole: 此前, 当时, 今日, 众人, 各地, 各大, 别人, 本季, 名人, 影评人, 前所未有, 打从心底, 团结之城.
  - Adjectives used as predicates take their own -01 sense (严重-01, 有趣-01). Use have-mod-91 only when no sense exists (神情 憔悴 → have-mod-91 :ARG1 神情 :ARG2 憔悴).
- Reported speech and opinions:
  - The content of 表示 / 称 / 指 / 认为 / 报导 / 宣布 / 声明 / 写道 is a full event under :ARG1. EVERY event inside it carries `:quote <reporting event>`, including what is announced (宣布 将 举行 X → 举行-01 :quote 宣布-node). Runs 1 and 2 mostly forgot :quote.
  - Sources: 据 X → :source X. 据传 → :mod (据传).
  - Modal of the content:
    - Events inside a person's quoted words take the SPEAKER as conceiver: (speaker-var :full-affirmative e), or :full-negative for a negated event, plus (author :full-affirmative speaker-var).
    - Events in a cited report or rumour → partial-affirmative. 可能 → neutral-affirmative.
- Existence: "Place 有 N 个 Y" → exist-91 :ARG1 place :ARG2 theme. 伤者 中 有 12 人 是 儿童 → (identity-91 :ARG1 (人 :quant 12 :ARG1-of (include-91 :ARG2 (者 :ARG0-of (伤-01)))) :ARG2 (儿童)).
- Units and numbers:
  - Classifiers are never dropped, and are always a node: 一个 实验室 → :quant 1 :unit (个). 一家 酒店 → :quant 1 :unit (家). 60 辆 救护车 → :quant 60 :unit (辆).
  - Vague numbers are word nodes (所有, 一些, 大量, 大批, 许多, 部分, 数, 几 → :quant (sNx / word)). 十多 分钟 → (temporal-quantity :quant (十多) :unit (分钟)). 约 100 → (约 :op1 100).
- Modal words:
  - 能 / 能够 / 可以 / 可能 → (author :neutral-affirmative e). 不太可能 → neutral-negative. 不能 接受 → neutral-negative.
  - 会 (future or schedule) → no node. 须 → a 须-01 node with (须-node :unspecified e).
  - 不 / 未 / 没有 / 并非 → :polarity - on the event, and (author :full-negative e) INSTEAD of full-affirmative. Run 2 wrote both values for the same event four times.
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 都, 已, 已经, 仍, 并, 却, 分别, 更, 只, 主要, 原本, 其中, 才, 就, 早, 甚至, 竟, 至少, 相当, 几乎, 正好, 先.
  - :manner: 亲自, 一同, 纷纷, 逐渐, 秘密, 特意, 悄悄地, 忽然, 明显, 不约而同, 联手-01.
  - :temporal: 目前, 同时, 后来, 当时, 随后, 不久, 最终, 曾, 暂时, 正.
  - :frequency: 经常, 有时, 频繁.
  - 很 / 非常 / 太 / 十分 / 极其 → `:degree intensifier`.
- Aspect:
  - Single events (each plot step, an arrest, an announcement, a cancellation) → performance.
  - States in modifiers: 死者 / 遇难 / 罹难 / 轻伤 / 走失 / 滞留 / 聚集 / 可疑 → state. 死-01 in 死者 → state.
  - Ongoing activities (调查, 行动, 寻找, 购买 as a purpose, 正在 离开) → activity. 住 (live somewhere) → activity.
  - Filming as a practice, regular broadcasting, 支援 (a network), 工作 → habitual.
  - 计划 / 打算 / 试图 / 令 / 诱使 → endeavor. process only for nested goals and purposes (改造 under 试图, 合成 under 打算).
  - Always state: identity-91, have-91, exist-91, include-91, have-reason-91, role rolesets, 须-01, adjectives, 认为, 深信, 欣赏, 喜欢, 满意, 拥有, 位于, 包括, 属, 关联, 熟知, 怀疑.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for EVERY event node, including identity-91, have-91, have-reason-91 and events under 后 or :purpose, except where a rule above gives another value. Write each one once.
  - e must be a defined event variable.
- Temporal triples:
  - News reports (the latest gold, a 60-sentence news article):
    - Give EVERY sentence its own anchor: (document-creation-time :before main event), or (document-creation-time :before date-entity) plus (date-entity :overlap event).
    - Then link each sub-event of the sentence to the main event with :overlap / :before / :after.
    - Do NOT chain the main events of different sentences with :after. Run 1 did this and missed nearly every triple.
  - A plot summary or story told in order: link each sentence's first event to the event of the PREVIOUS sentence ("parent = the immediately preceding event"). Switch back to document-creation-time when the text leaves the story.
  - Inside a sentence, link each sub-event to the main event (:overlap, :before, :after).
- Coreference: link EVERY mention of each recurring entity and event, each to its previous mention, in news as in any other document.
  - Entities: the main people (格兰德 / 亚莉安娜, 阿比迪 / 萨尔曼 / 袭击者, 他 / 他们 / 其), places (曼彻斯特, 竞技场, 体育场), organizations (曼联 / 球会), 演唱会.
  - Events: the central event under all its names (爆炸, 事发, 事件, 袭击, 爆炸案) → :same-event.
  - A family member to the family group → :subset-of.
  - The latest gold had about 100 coref triples. Run 2 wrote 11.
  - Both ends must be defined variables of entity or event nodes, never name nodes.

The practice material is given to you in 11 parts; this is part 11. The current notes already hold what you wrote from the earlier parts.

## Practice document 18 (zh-t0007)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年 2 月 5 日 在 日本 发布 。
2	此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。
3	江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。
4	他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。
5	可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。
6	他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事件 等 。
7	柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。
8	金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。
9	但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。
10	他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。
11	之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。
12	经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。
13	但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。
14	在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。
15	轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。
16	在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。
17	而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。
18	之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。
19	柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。
20	柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。
21	金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的 死者 是 另 一个 掌权者 双叶 要 。
22	透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。
23	柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。
24	在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。
25	柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。
26	浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。
27	金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。
28	可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。
29	金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。
30	他们 亦 发现 了 土田 文子 。
31	金田一 最后 揭露 真凶 为 日冲 龙平 。
32	日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。
33	鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。
34	此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。
35	在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。
36	他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。
37	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。
38	他们 还 在 地下 矿坑 发现 大量 炸弹 。
39	二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
40	柯南 之后 亦 击败 浅见 京太郎 。
41	在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。
42	他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。
43	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。
44	他们 还 遇到 鸟羽 美悠 。
45	二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
46	但 日冲 龙平 却 带走 了 日冲 龙一 。
47	金田一 最终 成功 击败 日冲 龙平 。
48	二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿 抢 到手 ， 并 把 岛屿 名称 更 改为 夕闇岛 。
49	而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。
50	此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。
51	大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。
52	在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。
53	「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。
54	「 移动 」 指令 能 让玩家 移动 至 不同 地点 。
55	「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。
56	「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。
57	而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。
58	此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 的 关键词 。
59	除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。
60	俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。
61	3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。
62	笔记 调查 即 检查 物品 并 填写 答案 。
63	当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。
64	「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。
65	在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。
66	在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。
67	当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。
68	若 生命 条 下跌 至 零 ， 游戏 将会 结束 。
69	此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。
70	足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。
71	滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。
72	定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。
73	锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。
74	于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒险 解谜 任天堂 DS 游戏 ， 并且 表示 此 游戏 将会于 2009 年 2 月 5 日 发布 ， 其 价格 为 5040 円 （ 含税 ） 。
75	此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。
76	此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。
77	此 游戏 的 销量 不错 。
78	在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
79	在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。
80	在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
81	截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。
82	截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG1 (s1g / game
        :name (s1gn / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》")
        :medium (s1p / product :name (s1pn / name :op1 "任天堂" :op2 "DS"))
        :ARG1-of (s1k / 开发-01
            :ARG0 (s1c / company :name (s1cn / name :op1 "南梦宫" :op2 "万代" :op3 "游戏"))
            :aspect performance))
    :place (s1j / country :name (s1jn / name :op1 "日本"))
    :temporal (s1d / date-entity :year 2009 :month 2 :day 5)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / 作为-02
    :ARG0 (s2z / 章节 :mod (s2e / 每个) :part-of (s2g / game :mod (s2c / 此)))
    :ARG1 (s2and / and
        :op1 (s2k / person :name (s2kn / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2m / person :name (s2mn / name :op1 "金田一一")))
    :manner (s2j / 交替-01 :ARG0 s2and :aspect habitual)
    :ARG2 (s2zh / 主角)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3l / 来到-01
    :ARG0 (s3g / person :refer-number plural
        :ARG2-of (include-91
            :ARG1 (and
                :op1 (s3k / person :name (s3kn / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3r / person :name (s3rn / name :op1 "毛利" :op2 "兰"))
                :op3 (s3m / person :name (s3mn / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3a / person :name (s3an / name :op1 "阿笠" :op2 "博士"))
                :op5 (s3d / 等))))
    :ARG1 (s3i / island :name (s3in / name :op1 "夕闇岛") :mod (s3tj / 胜地 :mod (s3lv / 旅游)))
    :purpose (s3t / 调查-01
        :ARG0 s3g
        :ARG1 (s3x / 现象 :mod (s3y / 思义 :mod (s3bu / 不可)) :topic (s3z / 神隐-00))
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 遇上-01
    :ARG0 (s4g / person :refer-number plural :refer-person 3rd)
    :ARG1 (s4q / person :name (s4qn / name :op1 "七濑美雪"))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5k / 杀-01
        :ARG1 (s5m / person
            :name (s5mn / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (s5r / have-rel-role-91
                :ARG2 (s5j / person :name (s5jn / name :op1 "金田一"))
                :ARG3 (s5tx / 同学 :mod (s5zh / 中学))))
        :temporal (s5q / 期间 :op1 (s5x / 寻找-01
            :ARG0 (s5g / person :refer-number plural)
            :ARG1 s5j
            :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 发现-01
    :ARG0 (s6g / person :refer-number plural)
    :ARG1 (s6e / 事件 :mod (s6qi / 奇怪) :quant (s6qq / 很多)
        :ARG0-of (s6i / 包括-01
            :ARG1 (and
                :op1 (s6c / island :name (s6cn / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                    :ARG1-of (s6dj / 描述-01 :ARG0 (s6jt / person :name (s6jtn / name :op1 "金田一")) :aspect performance))
                :op2 (s6x / 惨剧 :temporal (s6p / 前 :op1 (s6tq / temporal-quantity :quant 25 :unit (s6yy / 年))))
                :op3 (s6zi / 自杀-01 :ARG1 (s6hy / person :name (s6hyn / name :op1 "一之濑" :op2 "惠一")) :aspect performance)
                :op4 (s6dz / 等))
            :aspect state))
    :temporal (s6t / 调查-01 :ARG0 s6g :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7f / 找出-01
        :ARG0 (s7k / person :name (s7kn / name :op1 "柯南"))
        :ARG1 (s7p / person :name (s7pn / name :op1 "滨田" :op2 "凉子")
            :ARG1-of (s7id1 / identity-91 :ARG2 (s7zj / 真凶) :aspect state))
        :mod (s7cg / 成功)
        :temporal (s7zz / 最终)
        :aspect performance)
    :op2 (s7is / identity-91
        :ARG1 s7p
        :ARG2 (s7sn / person :name (s7snn / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7hr / have-rel-role-91
                :ARG2 (s7hy / person :name (s7hyn / name :op1 "惠一"))
                :ARG3 (s7nv / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8l / 来到-01
    :ARG0 (s8j / person :name (s8jn / name :op1 "金田一"))
    :ARG1 (s8i / island :name (s8in / name :op1 "夕闇岛"))
    :reason (s8y / 邀请-01
        :ARG0 (s8m / person :name (s8mn / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8j
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9f / 发现-01
        :ARG0 (s9and / and
            :op1 (s9j / person :name (s9jn / name :op1 "金田一"))
            :op2 (s9k / person :name (s9kn / name :op1 "剑持"))
            :ARG1-of (s9x / 神隐-00 :aspect performance))
        :ARG1 (s9h / have-place-91
            :ARG1 s9and
            :ARG2 (s9i / island :name (s9in / name :op1 "夕闇岛")
                :temporal (s9p / 前 :op1 (s9tq / temporal-quantity :quant 25 :unit (s9yy / 年)))
                :ARG1-of (s9id / identity-91
                    :ARG2 (s9o / island :name (s9on / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))
                    :aspect state))
            :aspect state)
        :mod (s9cg / 却)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10u / 使用-01
    :ARG0 (s10g / person :refer-person 3rd :refer-number plural)
    :ARG1 (s10b / 徽章 :mod (s10dt / 侦探) :mod (s10tx / 通信)
        :ARG1-of (s10j / 捡回-01 :aspect performance))
    :purpose (s10c / 通信-00
        :ARG0 s10g
        :ARG2 (s10k / person :name (s10kn / name :op1 "柯南"))
        :aspect process)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11b / 杀-01
    :ARG1 (s11m / person :name (s11mn / name :op1 "一名" :op2 "男子")
        :quant 1 :unit (s11u / 名))
    :location (s11l / 图书馆)
    :temporal (s11t / 之后)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12j / person :name (s12jn / name :op1 "金田一"))
    :ARG1 (s12x / 为-02
        :ARG1 (s12z / 真凶)
        :ARG2 (s12m / person :name (s12mn / name :op1 "鸟羽" :op2 "美鹤")
            :ARG1-of (s12c / 声称-01 :ARG0 s12m :ARG1 (s12id / identity-91 :ARG1 s12m :ARG2 (s12m2 / person :name (s12mn2 / name :op1 "鸟羽" :op2 "美鹤")))))
        :aspect state)
    :temporal (s12t / 经过-01 :ARG1 (s12tt / 调查-01 :ARG0 s12j) :aspect performance)
    :mod (s12ze / 终于)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13r / 带走-01
        :ARG0 (s13ry / person :name (s13ryn / name :op1 "日冲龙平") :mod (s13lx / 矿工 ) :ARG1-of (s13ld / 领袖-00))
        :ARG1 (s13m / person :name (s13mn / name :op1 "美鹤"))
        :mod (s13sui / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14b / 袭击-01
    :ARG1 (s14i / island :name (s14in / name :op1 "夕闇岛") :ARG1-of (s14ll / 所在-01))
    :instrument (s14bb / 炸弹)
    :mod (s14jt / 接连)
    :temporal (s14j / 解决-01 :ARG0 s14jj :ARG1 s14c :aspect performance)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15f / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15b / 轮船)
        :op2 (s15c / 餐厅 :mod (s15d / 海上))
        :op3 (s15e / 馆 :mod (s15g / 乡土 :mod (s15h / 数据))))
    :mod (s15j / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 发现-01
    :ARG0 (s16k / person :name (s16kn / name :op1 "柯南"))
    :ARG1 (s16m / 矿坑 :mod (s16n / 废弃))
    :location (s16l / 资料馆 :mod (s16p / 乡土) :ARG1-of (s16q / 炸毁-01 :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / 神隐-00
    :ARG1 (s17g / group :ARG2-of (include-91 :ARG1 (s17n / 少年 :mod (s17t / 侦探)))
    :temporal (s17c / 调查-01 :ARG1 (s17m / 矿坑 :mod (s17n2 / 废弃)))
    :mod (s17h / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18f / 发现-01
    :ARG0 (s18k / person :name (s18kn / name :op1 "柯南"))
    :ARG1 (s18r / and
        :op1 (s18j / person :name (s18jn / name :op1 "箍山" :op2 "彻") :ARG1-of (s18x / 记者-00))
        :op2 (s18y / person :name (s18yn / name :op1 "宫濑") :ARG1-of (s18ydao / have-rel-role-91 :ARG2 s18j :ARG3 (s18dao / 导师)))
        :ARG1-of (s18z / 尸体))
    :temporal (s18c / 接连)
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19f / 发现-01
    :ARG0 (s19k / person :name (s19kn / name :op1 "柯南"))
    :ARG1 (s19h / 袭击-01 :mod (s19a / 炸弹) :ARG1-of (s19b / 事件-00)
        :ARG1-of (s19i / exist-91 :ARG1 s19h :ARG2 (s19j / 犯人 :quant 2)))
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20f / 找出-01
    :ARG0 (s20k / person :name (s20kn / name :op1 "柯南"))
    :ARG1 (s20h / person :name (s20hn / name :op1 "仓本" :op2 "高史")
        :ARG1-of (s20i / identity-91 :ARG2 (s20c / 抄袭者)))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21f / 解决-01
    :ARG0 (s21k / person :name (s21kn / name :op1 "金田一"))
    :ARG1 (s21ms / 杀人-00)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22f / 找出-01
    :ARG0 (s22k / person :name (s22kn / name :op1 "金田一"))
    :ARG1 (s22z / person :name (s22zn / name :op1 "须永" :op2 "秀雄"))
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23f / 参加-01
    :ARG0 (s23k / person :name (s23kn / name :op1 "柯南"))
    :ARG1 (s23b / 宴会 :ARG1-of (s23h / 举办-01 :ARG0 (s23z / person :name (s23zn / name :op1 "掌权者"))))
    :purpose (s23t / 调查-01 :ARG0 s23k :ARG1 (s23x / 惨剧 :temporal (s23p / 前 :op1 (s23tq / temporal-quantity :quant 25 :unit (s23y / 年))))
        :aspect process)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24f / 杀-01
    :ARG1 (s24a / and
        :op1 (s24k / person :name (s24kn / name :op1 "土田" :op2 "幸惠"))
        :op2 (s24y / person :name (s24yn / name :op1 "水川" :op2 "英二")))
    :location (s24s / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25f / 找出-01
    :ARG0 (s25k / person :name (s25kn / name :op1 "柯南"))
    :ARG1 (s25p / person :name (s25pn / name :op1 "土田" :op2 "明美"))
    :temporal (s25tt / 最终)
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26f / 掳走-01
    :ARG0 (s26k / person :name (s26kn / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26b / person :name (s26bn / name :op1 "土田" :op2 "文子"))
        :op2 (s26c / person :name (s26cn / name :op1 "水川" :op2 "助吉")))
    :temporal (s26t / 逃走-01 :ARG0 s26k :aspect performance)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27f / 带到-01
    :ARG0 (s27k / person :name (s27kn / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27h / person :name (s27hn / name :op1 "浅见" :op2 "京太郎"))
    :ARG2 (s27g / 公馆 :mod (s27m / 镇长 :ARG1-of? ) )
    :temporal (s27t / 侦破-01 :ARG0 (s27jj / 金田一) :ARG1 s27z)
    :mod (s27b / 便)
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG1 (s28f / 包围-01
        :ARG0 (s28q / person :name (s28qn / name :op1 "矿工"))
        :ARG1 (s28g / 公馆)
        :mod (s28m / 便)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29f / 发现-01
    :ARG0 (s29k / person :name (s29kn / name :op1 "金田一"))
    :ARG1 (s29b / 尸体 :quant 1 :unit (s29u / 具))
    :mod (s29w / 还)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30f / 发现-01
    :ARG0 (s30g / person :refer-person 3rd :refer-number plural)
    :ARG1 (s30h / person :name (s30hn / name :op1 "土田" :op2 "文子"))
    :mod (s30m / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31f / 揭露-01
    :ARG0 (s31k / person :name (s31kn / name :op1 "金田一"))
    :ARG1 (s31p / person :name (s31pn / name :op1 "日冲" :op2 "龙平")
        :ARG1-of (s31i / identity-91 :ARG2 (s31c / 真凶)))
    :temporal (s31t / 最后)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32b / 困-01
    :ARG0 (s32r / person :name (s32rn / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s32g / group :refer-number plural :ARG2-of (include-91 :ARG1 (s32k / person :name (s32kn / name :op1 "金田一"))))
    :ARG2 (s32s / 小屋 :mod (s32t / 炸弹))
    :mod (s32r2 / 随即)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33f / 表明-01
    :ARG0 (s33k / person :name (s33kn / name :op1 "鸟羽" :op2 "美悠"))
    :ARG1 (s33p / person :name (s33pn / name :op1 "鸟羽" :op2 "美悠")
        :ARG1-of (s33i / identity-91 :ARG2 (s33q / 姊姊 :mod (s33ms / 美佐))))
    :temporal (s33t / 之后)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34h / 有-03
    :ARG1 (s34g / 游戏 :mod (s34c / 此)
        :part (s34e / 结局 :quant 2 :ARG1-of (s34ak / 分别-00)))
    :ARG2 (s34ex / and
        :op1 (s34kn / ending :name (s34kn2 / name :op1 "柯南" :op2 "结局"))
        :op2 (s34jn / ending :name (s34jn2 / name :op1 "金田一" :op2 "结局")))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35f / 知道-01
    :ARG0 (s35k / person :name (s35kn / name :op1 "柯南"))
    :ARG1 (s35i / identity-91
        :ARG1 (s35o / island :name (s35on / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))
        :ARG2 (s35p / island :name (s35pn / name :op1 "日暮" :op2 "岛")))
    :temporal (s35t / 在-01 :ARG1 (s35c / 结局-01 :ARG0 s35k))
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36f / 来到-01
    :ARG0 (s36g / person :refer-person 3rd :refer-number plural)
    :ARG1 (s36i / island :name (s36in / name :op1 "日暮" :op2 "岛"))
    :reason (s36b / 因此)
    :purpose (s36c / 连手-00 :ARG0 s36g :ARG2 (s36ky / 破案-01 :ARG0 s36g :aspect process))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37f / 杀掉-01
        :ARG0 (s37k / person :name (s37kn / name :op1 "炸弹"))
        :ARG1 (s37j / person :name (s37jn / name :op1 "熊田" :op2 "巡警"))
        :temporal (s37t / 说出-01 :ARG0 s37j :ARG1 (s37x / 惨剧 :temporal (s37p / 前 :op1 (s37tq / temporal-quantity :quant 25 :unit (s37y / 年)))) :aspect process)
        :mod (s37q / 却)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38f / 发现-01
    :ARG0 (s38g / person :refer-person 3rd :refer-number plural)
    :ARG1 (s38b / 炸弹 :quant (s38qq / 大量)
        :location (s38m / 矿坑 :mod (s38d / 地下)))
    :mod (s38w / 还)
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39f / 侦破-01
    :ARG0 (s39g / person :quant 2)
    :ARG1 (s39c / 案件)
    :manner (s39k / 合作-01 :ARG0 s39g :aspect performance)
    :temporal (s39x / 发现-01 :ARG0 s39g :ARG1 (s39r / identity-91
        :ARG1 (s39zr / person :name (s39zn / name :op1 "久保" :op2 "哲也"))
        :ARG2 (s39h / person :name (s39hn / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s39ap / identity-91 :ARG2 (s39ha / 掌权者 :mod (s39hq / 最高)))))
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40f / 击败-01
    :ARG0 (s40k / person :name (s40kn / name :op1 "柯南"))
    :ARG1 (s40j / person :name (s40jn / name :op1 "浅见" :op2 "京太郎"))
    :mod (s40w / 亦)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41f / 知道-01
    :ARG0 (s41k / person :name (s41kn / name :op1 "金田一"))
    :ARG1 (s41i / identity-91
        :ARG1 (s41p / island :name (s41pn / name :op1 "日暮" :op2 "岛"))
        :ARG2 (s41o / island :name (s41on / name :op1 "他们" ) ))
    :temporal (s41t / 结局-01 :ARG0 s41k :aspect performance)
    :aspect performance)

# ::snt 42
# sentence level graph:
(s42f / 回到-01
    :ARG0 (s42g / person :refer-person 3rd :refer-number plural)
    :ARG1 (s42i / island :name (s42in / name :op1 "夕闇岛"))
    :reason (s42b / 因此)
    :purpose (s42c / 连手-00 :ARG0 s42g :ARG2 (s42k / person :name (s42kn / name :op1 "柯南")) :aspect process)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43f / 杀掉-01
        :ARG1 (s43j / person :name (s43jn / name :op1 "熊田" :op2 "巡警"))
        :temporal (s43t / 说出-01 :ARG0 s43j :ARG1 (s43x / 惨剧 :temporal (s43p / 前 :op1 (s43tq / temporal-quantity :quant 25 :unit (s43y / 年)))) :aspect process)
        :mod (s43q / 却)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44f / 遇到-01
    :ARG0 (s44g / person :refer-person 3rd :refer-number plural)
    :ARG1 (s44h / person :name (s44hn / name :op1 "鸟羽" :op2 "美悠"))
    :mod (s44w / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45f / 侦破-01
    :ARG0 (s45g / person :quant 2)
    :ARG1 (s45c / 案件)
    :manner (s45k / 合作-01 :ARG0 s45g :aspect performance)
    :temporal (s45x / 发现-01 :ARG0 s45g :ARG1 (s45r / identity-91
        :ARG1 (s45zr / person :name (s45zn / name :op1 "久保" :op2 "哲也"))
        :ARG2 (s45h / person :name (s45hn / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s45ap / identity-91 :ARG2 (s45ha / 掌权者 :mod (s45hq / 最高)))))
    :aspect performance)

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46f / 带走-01
        :ARG0 (s46k / person :name (s46kn / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46j / person :name (s46jn / name :op1 "日冲" :op2 "龙一"))
        :mod (s46q / 却)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47f / 击败-01
    :ARG0 (s47k / person :name (s47kn / name :op1 "金田一"))
    :ARG1 (s47j / person :name (s47jn / name :op1 "日冲" :op2 "龙平"))
    :mod (s47c / 最终)
    :mod (s47s / 成功)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48f / 知道-01
    :ARG0 (s48g / person :quant 2)
    :ARG1 (s48i / 惨剧 :temporal (s48p / 前 :op1 (s48tq / temporal-quantity :quant 25 :unit (s48y / 年)))
        :ARG1-of (s48id / identity-91 :ARG2 (s48j / 找到-01 :ARG0 (s48zj / 夕闇岛) :ARG1 (s48jj / 金矿))))
    :mod (s48ff / 最终)
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49f / 报复-01
    :ARG0 (s49g / and
        :op1 (s49k / person :name (s49kn / name :op1 "日冲" :op2 "龙平"))
        :op2 (s49m / person :name (s49mn / name :op1 "夕闇岛") :quant 等))
    :ARG1 (s49w / 惨剧)
    :ARG2 (s49z / person :name (s49zn / name :op1 "日冲" :op2 "龙一"))
    :manner (s49mo / 重现-01 :ARG0 s49g :ARG1 (s49x / 惨剧) :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50h / 进行-01
    :ARG0 (s50g / 游戏 :mod (s50c / 此))
    :ARG1 (s50m / 形式 :ARG1-of (s50i / identity-91 :ARG2 (s50v / 视觉小说)))
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51f / 进行-01
    :ARG0 (s51g / 游戏 :quant (s51q / 大部分))
    :ARG1 (s51m / 形式 :ARG1-of (s51i / identity-91 :ARG2 (s51v / 侦查)))
    :aspect habitual)

# ::snt 52
# sentence level graph:
(s52f / 需要-01
    :ARG0 (s52g / person :name (s52gn / name :op1 "玩家"))
    :ARG1 (s52h / 选择-01 :ARG0 s52g :ARG1 (s52i / 指令)
        :manner (s52j / 轻触-00 :ARG0 s52g :ARG1 (s52k / 荧幕)))
    :aspect state)

# ::snt 53
# sentence level graph:
(s53f / 能-02
    :ARG1 (s53g / 让-02 :ARG0 (s53h / thing :mod (s53i / 对话 :mod (s53j / 指令)))
        :ARG1 (s53k / person :name (s53kn / name :op1 "玩家"))
        :ARG2 (s53l / 沟通-01 :ARG0 s53k :ARG1 (s53m / 角色 :quant (s53q / 不同)))
        :aspect state)
    :aspect state)

# ::snt 54
# sentence level graph:
(s54f / 能-02
    :ARG1 (s54g / 让-02 :ARG0 (s54h / thing :mod (s54i / 移动 :mod (s54j / 指令)))
        :ARG1 (s54k / person :name (s54kn / name :op1 "玩家"))
        :ARG2 (s54l / 移动-01 :ARG0 s54k :ARG2 (s54m / 地点 :quant (s54q / 不同)))
        :aspect state)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55f / 能-02
    :ARG1 (s55g / 让-02 :ARG0 (s55h / thing :mod (s55i / 调查 :mod (s55j / 指令)))
        :ARG1 (s55k / person :name (s55kn / name :op1 "玩家"))
        :ARG2 (s55l / 调查-01 :ARG0 s55k :ARG1 (s55m / 事物 :mod (s55q / 可疑)))
        :aspect state)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56f / 能-02
    :ARG1 (s56g / 让-02 :ARG0 (s56h / thing :mod (s56i / 检查 :mod (s56j / 关键词)))
        :ARG1 (s56k / person :name (s56kn / name :op1 "玩家"))
        :ARG2 (s56l / 检查-01 :ARG0 s56k :ARG1 (s56m / 关键词 :ARG1-of (s56p / 所得-00)) )
        :aspect state)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57f / 就是-00
    :ARG1 (s57g / 指令 :mod (s57h / 特别))
    :ARG2 (s57i / or
        :op1 (s57j / 启动-01 :ARG0 (s57k / person :name (s57kn / name :op1 "主角")) :ARG1 (s57l / 对决-01 :ARG0 s57k :ARG1 (s57m / 真凶)))
        :op2 (s57n / 使用-01 :ARG1 (s57o / 徽章 :mod (s57p / 通信))))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58f / 使用-01
    :ARG0 (s58g / 游戏 :mod (s58h / 此))
    :ARG1 (s58i / 系统 :mod (s58j / 关键词))
    :aspect state)

# ::snt 59
# sentence level graph:
(s59f / 包含-01
    :ARG0 (s59g / 游戏 :mod (s59h / 此))
    :ARG1 (s59i / 调查 :quant 3 :unit (s59j / 种) :mod (s59k / 特殊))
    :mod (s59l / 还)
    :aspect state)

# ::snt 60
# sentence level graph:
(s60f / 利用-01
    :ARG0 (s60g / person :refer-number plural)
    :ARG1 (s60h / 调查-01 :ARG1 (s60i / 俯视图))
    :purpose (s60j / 所在-01 :ARG1 (s60k / 人物 :mod (s60l / 不同)))
    :aspect performance)

# ::snt 61
# sentence level graph:
(s61f / 显示-01
    :ARG0 (s61g / 调查 :mod (s61h / 3D))
    :ARG1 (s61i / 证物)
    :aspect habitual)

# ::snt 62
# sentence level graph:
(s62f / 检查-01
    :ARG0 (s62g / person :refer-person 3rd :refer-number plural)
    :ARG1 (s62i / 物品)
    :aspect habitual)

# ::snt 63
# sentence level graph:
(s63f / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63h / 阶段 :name (s63hn / name :op1 "解决"))
    :temporal (s63t / 后)
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64f / 分为-01
    :ARG1 (s64g / 阶段 :name (s64gn / name :op1 "解决"))
    :ARG2 (s64h / 部分 :quant 2)
    :aspect state)

# ::snt 65
# sentence level graph:
(s65f / 需要-01
    :ARG0 (s65g / person :refer-number plural)
    :ARG1 (s65h / 放置-01 :ARG0 s65g :ARG1 (s65i / 关键词) :location (s65j / 位置 :mod (s65k / 概念图)))
    :aspect state)

# ::snt 66
# sentence level graph:
(s66f / 需要-01
    :ARG0 (s66g / person :refer-number plural)
    :ARG1 (s66h / 反驳-01 :ARG0 s66g :ARG1 (s66i / 自辩) :ARG2 (s66j / 犯人) :manner (s66k / 出示-01 :ARG0 s66g :ARG1 (s66l / 证物 :quant (s66m / 不同))))
    :aspect state)

# ::snt 67
# sentence level graph:
(s67f / 扣减-00
    :ARG1 (s67g / 条 :mod (s67h / 生命) :poss (s67i / 其))
    :temporal (s67j / 当-02 :ARG1 (s67k / 出示-01 :ARG0 (s67l / person :refer-number plural) :ARG1 (s67m / 关键词 :mod (s67n / 错误))))
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68f / 结束-01
    :ARG1 (s68g / 游戏)
    :condition (s68h / 下跌-02 :ARG1 (s68i / 零) :ARG0 (s68j / 条 :mod (s68k / 生命)))
    :aspect process)

# ::snt 69
# sentence level graph:
(s69f / 附设-01
    :ARG0 (s69g / 游戏 :mod (s69h / 此))
    :ARG1 (s69i / 游戏 :quant (s69j / 不少) :mod (s69k / 小))
    :ARG2-of (s69l / 包括-01 :ARG1 (and
        :op1 (s69m / 游戏 :mod (s69n / 足球))
        :op2 (s69o / 游戏 :mod (s69p / 滑板))
        :op3 (s69q / 游戏 :mod (s69r / 定时炸弹 :ARG1 (s69s / 拆除-01)))
        :op4 (s69t / 游戏 :mod (s69u / 锁 :ARG1 (s69v / 解除-01)))))
    :aspect performance)

# ::snt 70
# sentence level graph:
(s70f / 踢-01
    :ARG0 (s70g / person :name (s70gn / name :op1 "柯南"))
    :ARG1 (s70h / 足球)
    :direction (s70i / 标靶)
    :manner (s70j / 控制-01 :ARG0 s70g :ARG1 s70h)
    :aspect process)

# ::snt 71
# sentence level graph:
(s71f / 控制-01
    :ARG0 (s71g / person :name (s71gn / name :op1 "柯南"))
    :ARG1 (s71h / 避过-00 :ARG0 s71g :ARG1 (s71i / 障碍物))
    :manner (s71j / 尽快)
    :goal (s71k / 终点)
    :aspect process)

# ::snt 72
# sentence level graph:
(s72f / 拆除-01
    :ARG0 (s72g / person :refer-number plural)
    :ARG1 (s72h / 炸弹)
    :temporal (s72i / 一定-00)
    :aspect process)

# ::snt 73
# sentence level graph:
(s73f / 重组-00
    :ARG0 (s73g / person :refer-number plural)
    :ARG1 (s73h / 轨道)
    :purpose (s73i / 解除-01 :ARG1 (s73j / 锁))
    :aspect process)

# ::snt 74
# sentence level graph:
(s74f / 宣布-01
    :ARG0 (s74g / company :name (s74gn / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
    :ARG1 (s74h / 游戏 :mod (s74i / 冒险) :mod (s74j / 解谜) :medium (s74k / product :name (s74kn / name :op1 "任天堂" :op2 "DS")))
    :temporal (s74l / date-entity :year 2008 :month 11 :day 28)
    :aspect performance)

# ::snt 75
# sentence level graph:
(s75f / 携手-00
    :ARG0 (s75g / and :op1 (s75h / person :name (s75hn / name :op1 "江户川" :op2 "柯南")) :op2 (s75i / person :name (s75in / name :op1 "金田一一")))
    :location (s75j / 游戏 :medium (s75k / product :name (s75kn / name :op1 "NDS")))
    :aspect performance)

# ::snt 76
# sentence level graph:
(s76f / 创刊-00
    :ARG1 (s76g / 游戏 :ARG1-of (s76h / 纪念-01 :ARG1 (s76i / 周年 :quant 50)))
    :mod (s76j / 亦)
    :aspect state)

# ::snt 77
# sentence level graph:
(s77f / 不错-00
    :ARG1 (s77g / 销量 :poss (s77h / 此 :mod (s77i / 游戏)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78f / 售出-01
    :ARG0 (s78g / 游戏 :mod (s78h / 此))
    :ARG1 (s78i / 套 :quant 24470 :unit (s78j / 套) :mod (s78k / 游戏))
    :temporal (s78l / 后 :op1 (s78m / 发布-01 :ARG1 s78g))
    :aspect performance)

# ::snt 79
# sentence level graph:
(s79f / 下降-02
    :ARG0 (s79g / 销量)
    :ARG1 (s79h / 套 :quant 13753 :unit (s79i / 套))
    :temporal (s79j / 接着)
    :aspect performance)

# ::snt 80
# sentence level graph:
(s80f / 售出-01
    :ARG0 (s80g / 游戏 :mod (s80h / 此))
    :ARG1 (s80i / 套 :quant 19973 :unit (s80j / 套))
    :aspect performance)

# ::snt 81
# sentence level graph:
(s81f / 售出-01
    :ARG0 (s81g / 游戏 :mod (s81h / 此))
    :ARG1 (s81i / 套 :quant 73929 :unit (s81j / 套))
    :location (s81k / country :name (s81l / name :op1 "日本"))
    :mod (s81m / 已)
    :temporal (s81n / date-entity :year 2009 :month 12 :day 21)
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82f / 售出-01
    :ARG0 (s82g / 游戏 :mod (s82h / 此))
    :ARG1 (s82i / 套 :quant (s82j / 逾) :op1 80000 :unit (s82k / 套))
    :location (s82l / country :name (s82m / name :op1 "日本"))
    :mod (s82n / 已)
    :temporal (s82o / date-entity :year 2013 :month 7 :day 6)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1f :before s2a)
               (document-creation-time :overlap s2a)
               (s3l :after s2a)
               (s5k :after s3l)
               (s6f :after s5k)
               (s7f :after s6f)
               (s8l :after s7f)
               (s9f :after s8l)
               (s10u :after s9f))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1k)
            (author :full-affirmative s2a)
            (author :full-affirmative s2j)
            (author :full-affirmative s3l)
            (author :full-affirmative s3t)
            (author :full-affirmative s4e)
            (author :full-affirmative s5k)
            (author :full-affirmative s6f)
            (author :full-affirmative s7f)
            (author :full-affirmative s8l)
            (author :full-affirmative s9f)
            (author :full-affirmative s10u))
    :coref ((s3g :same-entity s4g)
            (s4g :same-entity s5g)
            (s5j :same-entity s8j)
            (s6g :same-entity s10g)
            (s7p :same-entity s12m)
            (s8j :same-entity s12j))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1g / game
            :name (s1gn / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》")
            :ARG1-of (s1kf / 开发-01
                :ARG0 (s1co / company
                    :name (s1con / name :op1 "南梦宫" :op2 "万代" :op3 "游戏"))
                :aspect performance)
            :medium (s1pr / product
                :name (s1pn / name :op1 "任天堂" :op2 "DS")))
        :ARG2 (s1gt / game
            :quant 1
            :unit (s1u / 款))
        :aspect state)
    :op2 (s1f / 发布-01
        :ARG1 s1g
        :temporal (s1d / date-entity :year 2009 :month 2 :day 5)
        :place (s1j / country
            :name (s1jn / name :op1 "日本"))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 作为-01
    :ARG0 (s2and / and
        :op1 (s2k / individual-person
            :name (s2kn / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2j / individual-person
            :name (s2jn / name :op1 "金田一一")))
    :ARG1 (s2c / 章节
        :mod (s2e / 每个)
        :part-of (s2g / game
            :mod (s2t / 此)))
    :ARG2 (s2m / 主角)
    :manner (s2jt / 交替)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3l / 来到-01
    :ARG0 (s3p / 人
        :ARG2-of (s3inc / include-91
            :ARG1 (s3and / and
                :op1 (s3k / individual-person
                    :name (s3kn / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3r / individual-person
                    :name (s3rn / name :op1 "毛利" :op2 "兰"))
                :op3 (s3x / individual-person
                    :name (s3xn / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3ag / individual-person
                    :name (s3agn / name :op1 "阿笠" :op2 "博士"))
                :op5 (s3d / 等)))))
    :ARG1 (s3i / island
        :name (s3in / name :op1 "夕闇岛")
        :mod (s3tr / 旅游胜地))
    :purpose (s3dx / 调查-01
        :ARG0 s3p
        :ARG1 (s3ph / 现象
            :mod (s3b / 不可)
            :mod (s3si / 思义)
            :topic (s3sh / 神隐-00))
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4m / 遇上-01
        :ARG0 (s4p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4q / individual-person
            :name (s4qn / name :op1 "七濑" :op2 "美雪"))
        :aspect performance)
    :op2 (s4d / 决定-01
        :ARG0 s4p
        :ARG1 (s4x / 协助-02
            :ARG0 s4p
            :ARG1 s4q
            :ARG2 (s4f / 寻找-01
                :ARG0 s4q
                :ARG1 (s4and / and
                    :op1 (s4k / individual-person
                        :name (s4kn / name :op1 "金田一一")
                        :ARG1-of (s4sh / 神隐-00 :aspect performance))
                    :op2 (s4jj / individual-person
                        :name (s4jn / name :op1 "剑持勇")
                        :ARG1-of (s4ih / identity-91
                            :ARG2 (s4cj / 刑事))))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5d / 杀-01
    :ARG1 (s5n / individual-person
        :name (s5nn / name :op1 "鸟羽" :op2 "美佐")
        :ARG1-of (s5r / have-rel-role-92
            :ARG2 (s5k / individual-person
                :name (s5kn / name :op1 "金田一"))
            :ARG3 (s5tx / 同学)))
    :temporal (s5q / 期间
        :op1 (s5x / 寻找-01
            :ARG1 s5k
            :aspect process))
    :mod (s5kc / 可是)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6f / 发现-01
    :ARG0 (s6p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6inc / 包括-01
        :ARG0 (s6e / 事件
            :quant (s6m / 很多)
            :mod (s6qi / 奇怪))
        :ARG1 (s6and / and
            :op1 (s6isl / island
                :name (s6isn / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                :ARG1-of (s6ds / 描述-01
                    :ARG0 (s6jt / individual-person
                        :name (s6jtn / name :op1 "金田一"))))
            :op2 (s6yc / 惨剧
                :temporal (s6qq / 前
                    :op1 (s6tq / temporal-quantity
                        :quant 25
                        :unit (s6yr / 年))))
            :op3 (s6sj / 事件
                :topic (s6zk / 自杀-01
                    :ARG1 (s6hj / individual-person
                        :name (s6hjn / name :op1 "一之濑" :op2 "惠一"))))
            :op4 (s6dd / 等)))
        :mod (s6ot / 其中)
        :aspect state)
    :temporal (s6cy / 调查-01
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 找出-01
        :ARG0 (s7k / individual-person
            :name (s7kn / name :op1 "柯南"))
        :ARG1 (s7l / individual-person
            :name (s7ln / name :op1 "滨田" :op2 "凉子")
            :ARG1-of (s7ia / identity-91
                :ARG2 (s7zc / 真凶)))
        :temporal (s7zh / 最终)
        :mod (s7cg / 成功)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7sf / 身份
            :mod (s7zs / 真实)
            :possessor s7l)
        :ARG2 (s7hz / individual-person
            :name (s7hzn / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7r / have-rel-role-92
                :ARG2 (s7hy / individual-person
                    :name (s7hyn / name :op1 "惠一"))
                :ARG3 (s7nd / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8c / 来到-01
    :ARG0 (s8k / individual-person
        :name (s8kn / name :op1 "金田一"))
    :ARG1 (s8i / island
        :name (s8in / name :op1 "夕闇岛"))
    :reason (s8r / 邀请-01
        :ARG0 (s8m / individual-person
            :name (s8mn / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8k
        :aspect performance)
    :mod (s8z / 则)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9f / 发现-01
        :ARG0 (s9and / and
            :op1 (s9k / individual-person
                :name (s9kn / name :op1 "金田一")
                :ARG1-of (s9sh / 神隐-00 :aspect performance))
            :op2 (s9j / individual-person
                :name (s9jn / name :op1 "剑持")))
        :ARG1 (s9hp / have-place-91
            :ARG1 s9and
            :ARG2 (s9dao / 岛屿
                :quant 1
                :unit (s9ge / 个)
                :ARG1-of (s9ji / identity-91
                    :ARG2 (s9lb / island
                        :name (s9lbn / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))))
            :aspect state)
        :mod (s9q / 却)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10u / 使用-01
    :ARG0 (s10p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s10b / 徽章
        :mod (s10d / 侦探)
        :mod (s10tt / 通信)
        :ARG1-of (s10r / 捡回-01
            :aspect performance))
    :purpose (s10c / 通信-00
        :ARG0 s10p
        :ARG2 (s10kk / individual-person
            :name (s10kn / name :op1 "柯南"))
        :aspect activity)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11k / 杀-01
        :ARG1 (s11m / 男子
            :quant 1
            :unit (s11y / 名))
        :place (s11lib / 图书馆)
        :temporal (s11h / 之后)
        :aspect performance)
    :op2 (s11c / 声称-01
        :ARG0 (s11p / 人
            :mod (s11dao / 岛上)
            :mod (s11du / 都))
        :ARG1 (s11id / identity-91
            :ARG1 (s11ta / person
                :mod (s11na / 那个))
            :ARG2 (s11dz / individual-person
                :name (s11dzn / name :op1 "一之濑" :op2 "惠一")
                :ARG0-of (s11zh / 掌权-01
                    :place (s11is / island)
                    :aspect state))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12k / individual-person
        :name (s12kn / name :op1 "金田一"))
    :ARG1 (s12z / person
        :ARG0-of (s12c / 声称-01
            :ARG1 (s12id / identity-91
                :ARG1 s12z
                :ARG2 (s12m / individual-person
                    :name (s12mn / name :op1 "鸟羽" :op2 "美鹤")
                    :ARG1-of (s12rr / have-rel-role-92
                        :ARG2 (s12ms / individual-person
                            :name (s12msn / name :op1 "鸟羽" :op2 "美佐"))
                        :ARG3 (s12ma / 母亲)))
                :aspect state)
            :aspect performance))
    :temporal (s12i / 调查-01
        :aspect performance)
    :temporal (s12ff / 终于)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13t / 带走-01
        :ARG0 (s13r / individual-person
            :name (s13rn / name :op1 "日冲龙平")
            :ARG1-of (s13id / identity-91
                :ARG2 (s13lr / 领袖
                    :mod (s13kg / 矿工))))
        :ARG1 (s13m / individual-person
            :name (s13mn / name :op1 "美鹤"))
        :temporal (s13sj / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 袭击-01
    :ARG1 (s14is / island
        :name (s14isn / name :op1 "夕闇岛")
        :ARG2-of (s14hp / have-place-91
            :ARG1 (s14k / individual-person
                :name (s14kn / name :op1 "柯南"))))
    :instrument (s14b / 炸弹)
    :manner (s14c / 接连)
    :temporal (s14j / 解破-00
        :ARG0 (s14jt / individual-person
            :name (s14jtn / name :op1 "金田一"))
        :ARG1 (s14al / 案件))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 炸毁-01
    :ARG1 (s15and / and
        :op1 (s15s / 轮船)
        :op2 (s15r / 餐厅
            :mod (s15h / 海上))
        :op3 (s15g / 馆
            :mod (s15x / 乡土)
            :mod (s15y / 数据)))
    :mod (s15j / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16d / 发现-01
    :ARG0 (s16k / individual-person
        :name (s16kn / name :op1 "柯南"))
    :ARG1 (s16m / 矿坑
        :quant 1
        :unit (s16g / 个)
        :mod (s16w / 废弃))
    :temporal (s16y / 炸毁-01
        :ARG1 (s16z / 资料馆
            :mod (s16x / 乡土))
        :aspect performance)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / 神隐-00
    :ARG1 (s17g / 少年侦探团)
    :temporal (s17t / 当晚)
    :temporal (s17i / 调查-01
        :ARG1 (s17m / 矿坑
            :mod (s17w / 废弃))
        :aspect performance)
    :mod (s17y / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18f / 发现-01
        :ARG0 (s18k / individual-person
            :name (s18kn / name :op1 "柯南"))
        :ARG1 (s18sh / 尸体
            :possessor (s18and / and
                :op1 (s18j / person
                    :name (s18jn / name :op1 "箍" :op2 "山彻")
                    :ARG0-of (s18ii / 调查-01
                        :ARG1 (s18yc / 惨剧
                            :temporal (s18qq / 前
                                :op1 (s18tq / temporal-quantity
                                    :quant 25
                                    :unit (s18yy / 年))))
                        :aspect performance))
                :op2 (s18d / person
                    :name (s18dn / name :op1 "宫濑"))))
        :temporal (s18z / 之后)
        :manner (s18m / 接连)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18fj / 附近
            :op1 s18sh)
        :ARG2 (s18bomb / 炸弹)
        :mod (s18j2 / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19f / 发现-01
    :ARG0 (s19k / individual-person
        :name (s19kn / name :op1 "柯南"))
    :ARG1 (s19ex / exist-91
        :ARG1 (s19e / 事件
            :topic (s19at / 袭击-01
                :instrument (s19b / 炸弹)
                :aspect performance))
        :ARG2 (s19p / 犯人
            :quant 2
            :ARG1-of (s19id / identity-91
                :ARG2 (s19and / and
                    :op1 (s19zx / 真凶)
                    :op2 (s19zz / 者
                        :ARG0-of (s19cc / 抄袭-01
                            :aspect performance)))
            :aspect state))
        :aspect state)
    :mod (s19g / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20f / 找出-01
        :ARG0 (s20k / individual-person
            :name (s20kn / name :op1 "柯南"))
        :ARG1 (s20id / identity-91
            :ARG1 (s20zz / 者
                :ARG0-of (s20cc / 抄袭-01
                    :aspect performance))
            :ARG2 (s20cb / person
                :name (s20cbn / name :op1 "仓本" :op2 "高史")
                :ARG1-of (s20hr / have-role-91
                    :ARG3 (s20ms / 秘书
                        :possessor (s20mb / person
                            :name (s20mbn / name :op1 "木本" :op2 "阳司")
                            :ARG0-of (s20zq / 掌权-01
                                :place (s20is / island)
                                :aspect state)))))
            :aspect state)
        :temporal (s20zj / 最终)
        :aspect performance)
    :ARG2 (s20y / 掳走-01
        :ARG0 (s20zx / 真凶)
        :ARG1 s20mb
        :temporal (s20sj / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 发现-01
        :ARG0 (s21j / individual-person
            :name (s21jn / name :op1 "金田一"))
        :ARG1 (s21g / 女孩
            :quant 1
            :unit (s21ge / 个)
            :ARG0-of (s21mu / 目睹-01
                :ARG1 (s21ev / 事件
                    :topic (s21k / 杀-01
                        :aspect performance)))
            :ARG1-of (s21sf / 失忆-00
                :aspect performance))
        :place (s21b / 海滩)
        :temporal (s21af / 后
            :op1 (s21jj / 解决-01
                :ARG1 (s21ev2 / 事件
                    :topic (s21kill2 / 杀-01
                        :ARG1 (s21yzi / individual-person
                            :name (s21yzn / name :op1 "一之濑" :op2 "惠一")))
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op2 (s21c / 声称-01
        :ARG0 (s21ld / 岛民
            :mod (s21dd / 都))
        :ARG1 (s21id / identity-91
            :ARG1 (s21dz / 者
                :ARG0-of (s21sd / 死-01
                    :aspect performance))
            :ARG2 (s21sy / person
                :name (s21syn / name :op1 "双叶" :op2 "要")
                :ARG0-of (s21zs / 掌权-01
                    :aspect state))
            :aspect state)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22z / 找出-01
        :ARG0 (s22jj / individual-person
            :name (s22jjn / name :op1 "金田一"))
        :ARG1 (s22cu / individual-person
            :name (s22cun / name :op1 "须永" :op2 "秀雄")
            :ARG1-of (s22id / identity-91
                :ARG2 (s22zc / 真凶)))
        :medium (s22ev / 证词
            :possessor (s22g / 女孩
                :ARG1-of (s22f / 失忆-00
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s22t / 逃走-01
        :ARG0 s22cu
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23p / 参加-01
    :ARG0 (s23k / individual-person
        :name (s23kn / name :op1 "柯南"))
    :ARG1 (s23b / 宴会
        :ARG1-of (s23j / 举办-01
            :ARG0 (s23z / person
                :ARG0-of (s23m / 掌权-01
                    :place (s23is / island
                        :name (s23isn / name :op1 "夕闇岛"))
                    :aspect state))
            :aspect performance))
    :purpose (s23d / 调查-01
        :ARG1 (s23y / 惨剧
            :temporal (s23q / 前
                :op1 (s23t / temporal-quantity
                    :quant 25
                    :unit (s23n / 年))))
        :aspect process)
    :mod (s23g / 故)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24k / 杀-01
    :place (s24y / 宴会)
    :ARG1 (s24and / and
        :op1 (s24yh / individual-person
            :name (s24yhn / name :op1 "土田" :op2 "幸惠")
            :ARG1-of (s24r1 / have-rel-role-92
                :ARG2 (s24wz / person
                    :name (s24wzn / name :op1 "土田" :op2 "文子")
                    :ARG0-of (s24zz / 掌权-01
                        :place (s24is1 / island)
                        :aspect state))
                :ARG3 (s24nd / 女儿)))
        :op2 (s24yy / individual-person
            :name (s24yyn / name :op1 "水川" :op2 "英二")
            :ARG1-of (s24r2 / have-rel-role-92
                :ARG2 (s24zs / person
                    :name (s24zsn / name :op1 "水川" :op2 "助吉")
                    :ARG0-of (s24zq / 掌权-01
                        :place (s24is2 / island)
                        :aspect state))
                :ARG3 (s24er / 儿子))))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25f / 发现-01
        :ARG0 (s25k / individual-person
            :name (s25kn / name :op1 "柯南"))
        :ARG1 (s25m / individual-person
            :name (s25mn / name :op1 "土田" :op2 "明美")
            :ARG1-of (s25id / identity-91
                :ARG2 (s25zc / 真凶))
            :ARG1-of (s25r / have-rel-role-92
                :ARG2 (s25wz / individual-person
                    :name (s25wzn / name :op1 "土田" :op2 "文子"))
                :ARG3 (s25nd / 女儿)))
        :temporal (s25zj / 最终)
        :aspect performance)
    :ARG2 (s25id2 / identity-91
        :ARG1 (s25zh / 者
            :ARG0-of (s25zx / 指使-01
                :aspect performance))
        :ARG2 (s25ka / individual-person
            :name (s25kan / name :op1 "浅见" :op2 "京太郎"))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26g / 掳走-01
    :ARG0 (s26k / individual-person
        :name (s26kn / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26and / and
        :op1 (s26w / individual-person
            :name (s26wn / name :op1 "土田" :op2 "文子"))
        :op2 (s26z / individual-person
            :name (s26zn / name :op1 "水川" :op2 "助吉")))
    :temporal (s26e / 逃走-01
        :ARG0 s26k
        :aspect performance)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27b / 带到-01
    :temporal (s27hu / 后
        :op1 (s27y / 侦破-01
            :ARG0 (s27k / individual-person
                :name (s27kn / name :op1 "金田一"))
            :ARG1 (s27a / 案件)
            :aspect performance))
    :ARG0 (s27r / individual-person
        :name (s27rn / name :op1 "日冲" :op2 "龙平"))
    :ARG1 s27k
    :goal (s27g / 公馆
        :possessor (s27p / individual-person
            :name (s27pn / name :op1 "三井" :op2 "镇长")))
    :mod (s27m / 便)
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG1 (s28f / 包围-01
        :temporal (s28hh / 后
            :op1 (s28j / 进入-01
                :ARG0 (s28k / individual-person
                    :name (s28kn / name :op1 "金田一"))
                :ARG1 (s28g / 公馆)
                :aspect performance))
        :ARG0 (s28m / 矿工)
        :ARG1 s28g
        :mod (s28d / 便)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29f / 发现-01
        :ARG0 (s29k / individual-person
            :name (s29kn / name :op1 "金田一"))
        :ARG1 (s29b / 尸体
            :quant 1
            :unit (s29u / 具))
        :mod (s29hu / 还)
        :aspect performance)
    :op2 (s29c / 声称-01
        :ARG0 (s29g / 人
            :ARG2-of (s29inc / include-91
                :ARG1 (s29and / and
                    :op1 (s29r / individual-person
                        :name (s29rn / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s29d / 等))))
        :ARG1 (s29id / identity-91
            :ARG1 (s29z / 者
                :ARG0-of (s29sd / 死-01
                    :aspect performance))
            :ARG2 (s29mz / individual-person
                :name (s29mzn / name :op1 "三井" :op2 "镇长"))
            :aspect state)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30f / 发现-01
    :ARG0 (s30p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30w / individual-person
        :name (s30wn / name :op1 "土田" :op2 "文子"))
    :mod (s30y / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31m / 揭露-01
    :ARG0 (s31k / individual-person
        :name (s31kn / name :op1 "金田一"))
    :ARG1 (s31r / individual-person
        :name (s31rn / name :op1 "日冲" :op2 "龙平")
        :ARG1-of (s31id / identity-91
            :ARG2 (s31zc / 真凶)))
    :temporal (s31t / 最后)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32k / 困-01
        :ARG0 (s32r / individual-person
            :name (s32rn / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32g / 人
            :ARG2-of (s32inc / include-91
                :ARG1 (s32and / and
                    :op1 (s32jt / individual-person
                        :name (s32jtn / name :op1 "金田一"))
                    :op2 (s32d / 等))))
        :place (s32xw / 小屋
            :mod (s32b / 炸弹))
        :temporal (s32sj / 随即)
        :aspect performance)
    :op2 (s32j / 救出-01
        :ARG0 (s32m / individual-person
            :name (s32mn / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 s32g
        :mod (s32hx / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33t / 表明-01
    :ARG0 (s33m / individual-person
        :name (s33mn / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33id / identity-91
        :ARG1 s33m
        :ARG2 (s33y / individual-person
            :name (s33yn / name :op1 "鸟羽" :op2 "美悠")
            :ARG1-of (s33r / have-rel-role-92
                :ARG2 (s33z / individual-person
                    :name (s33zn / name :op1 "鸟羽" :op2 "美佐"))
                :ARG3 (s33jj / 姊姊)))
        :mod (s33g / 其实)
        :aspect state)
    :temporal (s33tt / 之后)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34g / game
        :mod (s34t / 此))
    :ARG2 (s34j / 结局
        :quant 2
        :ARG1-of (s34i / identity-91
            :ARG2 (s34and / and
                :op1 (s34k / 结局
                    :possessor (s34ck / individual-person
                        :name (s34ckn / name :op1 "柯南")))
                :op2 (s34kk / 结局
                    :possessor (s34cc / individual-person
                        :name (s34ccn / name :op1 "金田一"))))
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35k / 知道-01
    :place (s35p / 结局
        :possessor (s35c / individual-person
            :name (s35cn / name :op1 "柯南")))
    :ARG0 s35c
    :ARG1 (s35id / identity-91
        :ARG1 (s35il / island
            :name (s35iln / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
            :mod (s35so / 所谓))
        :ARG2 (s35ri / island
            :name (s35rin / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36c / 来到-01
        :ARG0 (s36p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36i / island
            :name (s36in / name :op1 "日暮" :op2 "岛"))
        :reason (s36t / thing
            :refer-number singular)
        :aspect performance)
    :op2 (s36f / 破案-01
        :ARG0 (s36and / and
            :op1 s36p
            :op2 (s36k / individual-person
                :name (s36kn / name :op1 "金田一")))
        :manner (s36l / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37k / 杀掉-01
        :ARG0 (s37bo / 炸弹)
        :ARG1 (s37c / individual-person
            :name (s37cn / name :op1 "熊田" :op2 "巡警"))
        :temporal (s37s / 说出-01
            :ARG0 s37c
            :ARG1 (s37y / 惨剧
                :temporal (s37q / 前
                    :op1 (s37t / temporal-quantity
                        :quant 25
                        :unit (s37n / 年))))
            :aspect process)
        :mod (s37m / 却)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38f / 发现-01
    :ARG0 (s38p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38b / 炸弹
        :quant (s38m / 大量))
    :place (s38k / 矿坑
        :mod (s38d / 地下))
    :mod (s38h / 还)
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39h / 合作-01
        :ARG0 (s39r / 人
            :quant 2)
        :ARG1 (s39f / 侦破-01
            :ARG0 s39r
            :ARG1 (s39c / 案件)
            :aspect performance)
        :aspect performance)
    :op2 (s39d / 发现-01
        :ARG0 s39r
        :ARG1 (s39id / identity-91
            :ARG1 (s39zh / 真凶)
            :ARG2 (s39kb / individual-person
                :name (s39kbn / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39ii / identity-91
        :ARG1 s39kb
        :ARG2 (s39lt / individual-person
            :name (s39ln / name :op1 "日冲" :op2 "龙一")
            :ARG0-of (s39m / 掌权-01
                :ARG1-of (s39dg / have-degree-91
                    :ARG2 (s39gao / 高)
                    :ARG3 (s39zui / 最))
                :place (s39is / island
                    :name (s39isn / name :op1 "夕闇岛"))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40b / 击败-01
    :ARG0 (s40k / individual-person
        :name (s40kn / name :op1 "柯南"))
    :ARG1 (s40z / individual-person
        :name (s40zn / name :op1 "浅见" :op2 "京太郎"))
    :temporal (s40t / 之后)
    :mod (s40y / 亦)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41k / 知道-01
    :place (s41p / 结局
        :possessor (s41c / individual-person
            :name (s41cn / name :op1 "金田一")))
    :ARG0 s41c
    :ARG1 (s41id / identity-91
        :ARG1 (s41i / 岛屿
            :ARG2-of (s41hp / have-place-91
                :ARG1 (s41p2 / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41r / island
            :name (s41rn / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42c / 回到-01
        :ARG0 (s42p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42i / island
            :name (s42in / name :op1 "夕闇岛"))
        :reason (s42t / thing
            :refer-number singular)
        :aspect performance)
    :op2 (s42f / 破案-01
        :ARG0 (s42and / and
            :op1 s42p
            :op2 (s42k / individual-person
                :name (s42kn / name :op1 "柯南")))
        :manner (s42l / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43k / 杀掉-01
        :ARG1 (s43c / individual-person
            :name (s43cn / name :op1 "熊田" :op2 "巡警"))
        :temporal (s43s / 说出-01
            :ARG0 s43c
            :ARG1 (s43y / 惨剧
                :temporal (s43q / 前
                    :op1 (s43t / temporal-quantity
                        :quant 25
                        :unit (s43n / 年))))
            :aspect process)
        :mod (s43m / 却)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44f / 遇到-01
    :ARG0 (s44p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44y / individual-person
        :name (s44yn / name :op1 "鸟羽" :op2 "美悠"))
    :mod (s44h / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45h / 合作-01
        :ARG0 (s45r / 人
            :quant 2)
        :ARG1 (s45f / 侦破-01
            :ARG0 s45r
            :ARG1 (s45c / 案件)
            :aspect performance)
        :aspect performance)
    :op2 (s45d / 发现-01
        :ARG0 s45r
        :ARG1 (s45id / identity-91
            :ARG1 (s45zh / 真凶)
            :ARG2 (s45kb / individual-person
                :name (s45kbn / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45ii / identity-91
        :ARG1 s45kb
        :ARG2 (s45lt / individual-person
            :name (s45ln / name :op1 "日冲" :op2 "龙一")
            :ARG0-of (s45m / 掌权-01
                :ARG1-of (s45dg / have-degree-91
                    :ARG2 (s45gao / 高)
                    :ARG3 (s45zui / 最))
                :place (s45is / island
                    :name (s45isn / name :op1 "夕闇岛"))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46t / 带走-01
        :ARG0 (s46r / individual-person
            :name (s46rn / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46s / individual-person
            :name (s46sn / name :op1 "日冲" :op2 "龙一"))
        :mod (s46m / 却)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47c / 击败-01
    :ARG0 (s47k / individual-person
        :name (s47kn / name :op1 "金田一"))
    :ARG1 (s47r / individual-person
        :name (s47rn / name :op1 "日冲" :op2 "龙平"))
    :temporal (s47t / 最终)
    :mod (s47m / 成功)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48k / 知道-01
        :temporal (s48t / 最终)
        :ARG0 (s48e / 人
            :quant 2)
        :ARG1 (s48id / identity-91
            :ARG1 (s48c / 惨剧
                :temporal (s48q / 前
                    :op1 (s48tq / temporal-quantity
                        :quant 25
                        :unit (s48nn / 年))))
            :ARG2 (s48f / 找到-01
                :ARG0 (s48ii / island
                    :name (s48iin / name :op1 "夕闇岛"))
                :ARG1 (s48g / 金矿)
                :aspect performance)
            :aspect state)
        :aspect state)
    :op2 (s48j / 杀掉-01
        :ARG0 (s48ri / island
            :name (s48rin / name :op1 "日暮" :op2 "岛")
            :ARG1-of (s48ld / 领导-01
                :ARG0 (s48rr / individual-person
                    :name (s48rrn / name :op1 "日冲" :op2 "龙一"))))
        :ARG1 (s48and / and
            :op1 (s48zp / person
                :ARG0-of (s48lz / 掌权-01
                    :place s48ii
                    :aspect state))
            :op2 (s48jm / 居民))
        :mod (s48qq / 全部)
        :aspect performance)
    :op3 (s48qz / 抢-01
        :ARG0 s48ri
        :ARG1 (s48gg / 金矿)
        :mod (s48dd / 到手)
        :aspect performance)
    :op4 (s48bb / 改为-01
        :ARG1 (s48nm / 名称
            :possessor (s48ps / 岛屿))
        :end-state (s48i9 / island
            :name (s48i9n / name :op1 "夕闇岛"))
        :mod (s48gn / 更)
        :mod (s48bing / 并)
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i / identity-91
        :ARG1 (s49g / 人
            :ARG2-of (s49inc / include-91
                :ARG1 (s49and / and
                    :op1 (s49r1 / individual-person
                        :name (s49r1n / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s49d / 等))))
        :ARG2 (s49z / 者
            :ARG0-of (s49sh / 生还-01
                :place (s49is / island
                    :name (s49isn / name :op1 "夕闇岛"))
                :aspect performance))
        :aspect state)
    :op2 (s49b / 报复-01
        :ARG0 s49g
        :ARG1 (s49ch / 重现-01
            :ARG1 (s49cc / 惨剧
                :temporal (s49qq / 前
                    :op1 (s49tq / temporal-quantity
                        :quant 25
                        :unit (s49y / 年))))
            :aspect process)
        :ARG2 (s49r2 / person
            :name (s49r2n / name :op1 "日冲" :op2 "龙一等")
            :ARG0-of (s49rr / 掌权-01
                :place (s49dr / island
                    :name (s49drn / name :op1 "日暮" :op2 "岛"))
                :aspect state))
        :manner (s49fs / 方式)
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50i / identity-91
        :ARG1 (s50g / game
            :mod (s50t / 此))
        :ARG2 (s50j / 进行-04
            :manner (s50f / 形式
                :ARG1-of (s50k / identity-91
                    :ARG2 (s50v / 视觉小说)))
            :aspect performance)
        :aspect state)
    :op2 (s50d / 发展-01
        :ARG1 (s50z / 主线
            :mod (s50y / 故事)
            :possessor s50g)
        :manner (s50m / 形式
            :ARG1-of (s50k2 / identity-91
                :ARG2 (s50w / 单线)))
        :reason (s50r / thing
            :refer-number singular)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51p / 进行-04
    :ARG1 (s51g / game
        :quant (s51m / 大部分))
    :mod (s51d / 都)
    :manner (s51f / 形式
        :ARG1-of (s51i / identity-91
            :ARG2 (s51z / 侦查-01
                :aspect activity)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52r / 需要-01
        :ARG1 (s52x / 选择-01
            :ARG0 (s52p / 玩家)
            :ARG1 (s52c / 指令)
            :manner (s52t / 轻触-00
                :ARG1 (s52sc / 荧幕))
            :aspect process)
        :place (s52in / 侦查-01
            :aspect activity)
        :aspect state)
    :op2 (s52ii / identity-91
        :ARG1 s52c
        :ARG2 (s52and / and
            :op1 (s52dui / 对话)
            :op2 (s52ym / 移动)
            :op3 (s52dc / 调查)
            :op4 (s52jc / 检查-01
                :ARG1 (s52gj / 关键词))
            :op5 (s52te / 指令
                :mod (s52tt / 特别)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53l / 让-02
        :ARG0 (s53ds / 指令
            :mod (s53dh / 对话))
        :ARG1 (s53pl / 玩家)
        :ARG2 (s53c / 沟通-01
            :ARG0 s53pl
            :ARG2 (s53r / 角色
                :mod (s53bu / 不同))
            :aspect process)
        :aspect state)
    :op2 (s53g / 获取-01
        :ARG0 s53pl
        :ARG1 (s53and / and
            :op1 (s53i / 信息)
            :op2 (s53y / 意见))
        :mod (s53ym / 一定)
        :mod (s53bing / 并)
        :aspect process))

# ::snt 54
# sentence level graph:
(s54l / 让-02
    :ARG0 (s54c / 指令
        :mod (s54m / 移动))
    :ARG1 (s54p / 玩家)
    :ARG2 (s54mv / 移动-01
        :ARG0 s54p
        :goal (s54pl / 地点
            :mod (s54bu / 不同))
        :aspect process)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55l / 让-02
    :ARG0 (s55c / 指令
        :mod (s55m / 调查))
    :ARG1 (s55p / 玩家)
    :ARG2 (s55iv / 调查-01
        :ARG0 s55p
        :ARG1 (s55ob / 事物
            :mod (s55sk / 可疑)
            :place (s55pl / 所在地
                :possessor s55p))
        :aspect process)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56l / 让-02
    :ARG0 (s56c / 指令
        :mod (s56m / 检查)
        :mod (s56kw / 关键词))
    :ARG1 (s56p / 玩家)
    :ARG2 (s56j / 检查-01
        :ARG0 s56p
        :ARG1 (s56k / 关键词
            :ARG1-of (s56got / 获取-01
                :aspect performance)
            :ARG1-of (s56id / identity-91
                :ARG2 (s56and / and
                    :op1 (s56e / 证据)
                    :op2 (s56w / 证言)
                    :op3 (s56r / 证人))))
        :aspect process)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i / identity-91
    :ARG1 (s57sp / 指令
        :mod (s57t / 特别))
    :ARG2 (s57or / or
        :op1 (s57q / 指令
            :ARG1-of (s57st / 启动-01
                :ARG1 (s57dui / 对决-01
                    :ARG0 (s57and / and
                        :op1 (s57zh / 主角)
                        :op2 (s57zz / 真凶)))))
        :op2 (s57u / 使用-01
            :ARG1 (s57bh / 徽章
                :mod (s57tg / 通信))))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58u / 使用-01
        :ARG0 (s58g / game
            :mod (s58t / 此))
        :ARG1 (s58sy / 系统
            :mod (s58kw / 关键词))
        :aspect state)
    :op2 (s58s / subtract-91
        :ARG1 (s58l / 让-02
            :ARG0 s58sy
            :ARG1 (s58pl / 玩家)
            :ARG2 (s58j / 结合-01
                :ARG0 s58pl
                :ARG1 (s58kw2 / 关键词
                    :mod (s58xg / 相关))
                :purpose (s58d / 得出-01
                    :ARG0 s58pl
                    :ARG1 (s58nk / 关键词
                        :quant 1
                        :unit (s58ge / 个)
                        :mod (s58nw / 新))
                    :aspect process)
                :aspect process)
            :aspect neutral-affirmative)
        :ARG2 (s58x / 让-02
            :ARG0 s58sy
            :ARG1 s58pl
            :ARG2 (s58jc / 检查-01
                :ARG0 s58pl
                :ARG1 (s58kk / 关键词
                    :ARG1-of (s58gt / 获取-01
                        :aspect performance))
                :aspect process)
            :aspect state)))

# ::snt 59
# sentence level graph:
(s59s / subtract-91
    :ARG1 (s59i / 包含-01
        :ARG0 (s59g / game
            :mod (s59t / 此))
        :ARG1 (s59c / 调查
            :quant 3
            :unit (s59u / 种)
            :mod (s59xs / 形式)
            :mod (s59f / 特殊)
            :ARG1-of (s59id / identity-91
                :ARG2 (s59and / and
                    :op1 (s59a / 调查
                        :mod (s59ma / 俯视图))
                    :op2 (s59b / 调查
                        :mod (s59m3 / 3D))
                    :op3 (s59d / 调查
                        :mod (s59n / 笔记)))))
        :aspect state)
    :ARG2 (s59x / thing
        :refer-number singular))

# ::snt 60
# sentence level graph:
(s60i / identity-91
    :ARG1 (s60t / 调查
        :mod (s60m / 俯视图))
    :ARG2 (s60u / 利用-01
        :ARG1 (s60v / 调查
            :mod (s60mm / 俯视图))
        :ARG2 (s60p / 所在地
            :possessor (s60r / 人和物
                :mod (s60dd / 不同)))
        :temporal (s60fa / 发生-01
            :ARG0 (s60kz / 凶案))
        :aspect process)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61a / and
    :op1 (s61i / identity-91
        :ARG1 (s61t / 调查
            :mod (s61m3 / 3D))
        :ARG2 (s61d / 显示-01
            :ARG1 (s61z / 证物)
            :manner (s61f / 形式
                :ARG1-of (s61id / identity-91
                    :ARG2 (s61l / 立体)))
            :aspect process)
        :aspect state)
    :op2 (s61w / 让-02
        :ARG1 (s61p / 玩家)
        :ARG2 (s61c / 检查-01
            :ARG0 s61p
            :ARG1 (s61pt / 部分
                :part-of s61z
                :mod (s61ge / 每个))
            :aspect process)
        :aspect state))

# ::snt 62
# sentence level graph:
(s62i / identity-91
    :ARG1 (s62t / 调查
        :mod (s62m / 笔记))
    :ARG2 (s62a / and
        :op1 (s62c / 检查-01
            :ARG1 (s62w / 物品)
            :aspect process)
        :op2 (s62f / 填写-01
            :ARG1 (s62ad / 答案)
            :mod (s62bg / 并)
            :aspect process))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63f / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63s / 阶段
        :mod (s63j / 解决))
    :temporal (s63h / 后
        :op1 (s63u / 使用-01
            :ARG0 (s63p / 玩家)
            :ARG1 (s63t / 指令
                :mod (s63tt / 特别))
            :aspect performance))
    :mod (s63m / 就)
    :aspect process)

# ::snt 64
# sentence level graph:
(s64f / 分为-01
    :ARG1 (s64j / 阶段
        :mod (s64k / 解决))
    :ARG2 (s64n / 部分
        :quant 2
        :ARG1-of (s64i / identity-91
            :ARG2 (s64a / and
                :op1 (s64o / 组织-01
                    :ARG1 (s64c / 概念图)
                    :aspect process)
                :op2 (s64d / 对峙-01
                    :ARG0 (s64fn / 犯人)
                    :aspect process))))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65n / 需要-01
    :temporal (s65tt / 组织-01
        :ARG1 (s65c / 概念图)
        :aspect process)
    :ARG1 (s65p / 放置-01
        :ARG0 (s65pl / 玩家)
        :ARG1 (s65k / 关键词
            :mod (s65d / 不同))
        :ARG2 (s65w / 位置
            :mod (s65dd / 不同)
            :part-of s65c)
        :aspect process)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66n / 需要-01
    :temporal (s66d / 对峙-01
        :ARG0 (s66pl / 玩家)
        :ARG1 (s66c / 犯人)
        :aspect process)
    :ARG1 (s66z / 出示-01
        :ARG0 s66pl
        :ARG1 (s66ev / 证物
            :mod (s66bt / 不同))
        :purpose (s66f / 反驳-01
            :ARG0 s66pl
            :ARG1 (s66zi / 自辩
                :possessor s66c)
            :ARG2 s66c
            :aspect process)
        :aspect process)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67d / 扣减-00
    :temporal (s67t / 出示-01
        :ARG0 (s67p / 玩家)
        :ARG1 (s67k / 关键词
            :mod (s67ce / 错误))
        :aspect performance)
    :ARG1 (s67c / 条
        :mod (s67gl / 生命)
        :possessor s67p)
    :mod (s67j / 就)
    :aspect process)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68e / 结束-01
        :ARG1 (s68g / 游戏)
        :aspect process)
    :ARG2 (s68d / 下跌-02
        :ARG0 (s68c / 条
            :mod (s68gl / 生命))
        :ARG1 (s68z / 零)
        :aspect performance)
    :aspect state)

# ::snt 69
# sentence level graph:
(s69a / 附设-01
    :ARG0 (s69g / game
        :mod (s69t / 此))
    :ARG1 (s69x / 小游戏
        :quant (s69q / 不少)
        :ARG0-of (s69inc / 包括-01
            :ARG1 (s69and / and
                :op1 (s69g1 / 游戏
                    :mod (s69zu / 足球))
                :op2 (s69g2 / 游戏
                    :mod (s69zb / 滑板))
                :op3 (s69g3 / 游戏
                    :mod (s69bomb / 拆除-01
                        :ARG1 (s69b / 炸弹
                            :mod (s69dt / 定时))))
                :op4 (s69g4 / 游戏
                    :mod (s69j / 解除-01
                        :ARG1 (s69lk / 锁))))
            :aspect state)))
    :aspect performance)

# ::snt 70
# sentence level graph:
(s70i / identity-91
    :ARG1 (s70g / 游戏
        :mod (s70f / 足球))
    :ARG2 (s70c / 控制-01
        :ARG1 (s70k / individual-person
            :name (s70kn / name :op1 "柯南"))
        :temporal (s70n / 内
            :op1 (s70tm / 时间
                :mod (s70yd / 一定)))
        :ARG2 (s70kick / 踢-01
            :ARG0 s70k
            :ARG1 (s70ball / 足球)
            :goal (s70bi / 标靶)
            :purpose (s70dd / 得分-00
                :ARG0 s70k)
            :aspect process)
        :aspect process)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i / identity-91
    :ARG1 (s71g / 游戏
        :mod (s71f / 滑板))
    :ARG2 (s71c / 控制-01
        :ARG1 (s71k / individual-person
            :name (s71kn / name :op1 "柯南"))
        :ARG2 (s71a / and
            :op1 (s71b / 避过-00
                :ARG0 s71k
                :ARG1 (s71o / 障碍物)
                :aspect performance)
            :op2 (s71d / 到达-01
                :ARG0 s71k
                :ARG1 (s71e / 终点)
                :temporal (s71x / 尽快)
                :aspect process))
        :aspect process)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i / identity-91
    :ARG1 (s72g / 游戏
        :mod (s72x / 拆除-01
            :ARG1 (s72b / 炸弹
                :mod (s72dt / 定时))))
    :ARG2 (s72c / 拆除-01
        :ARG1 (s72d / 炸弹)
        :temporal (s72n / 内
            :op1 (s72tm / 时间
                :mod (s72yd / 一定)))
        :aspect process)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i / identity-91
    :ARG1 (s73g / 游戏
        :mod (s73j / 解除-01
            :ARG1 (s73l / 锁)))
    :ARG2 (s73c / 重组-01
        :ARG1 (s73t / 轨道)
        :purpose (s73u / 使-01
            :ARG1 (s73b / 球)
            :ARG2 (s73f / 到达-01
                :ARG0 s73b
                :ARG1 (s73e / 终点)
                :path (s73w / 通过-01
                    :ARG0 s73b
                    :ARG1 s73t)
                :aspect process))
        :aspect process)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74c / 宣布-01
        :ARG0 (s74co / company
            :name (s74con / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74i / identity-91
            :ARG1 (s74g / game
                :mod (s74gx / 此))
            :ARG2 (s74g2 / game
                :quant 1
                :unit (s74gu / 个)
                :mod (s74gm / 冒险)
                :mod (s74gn / 解谜)
                :medium (s74pr / product
                    :name (s74pn / name :op1 "任天堂" :op2 "DS")))
            :quote s74c
            :aspect state)
        :temporal (s74d / date-entity :year 2008 :month 11 :day 28)
        :place (s74m / 招待会
            :quant 1
            :unit (s74ge / 个)
            :mod (s74nw / 新闻
                :mod (s74yx / 游戏)))
        :aspect performance)
    :op2 (s74b / 表示-01
        :ARG0 s74co
        :ARG1 (s74f / 发布-01
            :ARG1 s74g
            :temporal (s74dd / date-entity :year 2009 :month 2 :day 5)
            :quote s74b
            :aspect process)
        :aspect performance)
    :op3 (s74id / identity-91
        :ARG1 (s74pq / 价格
            :possessor s74g)
        :ARG2 (s74mq / monetary-quantity
            :quant 5040
            :unit (s74y / 円)
            :mod (s74hs / 含税-00))
        :aspect state))

# ::snt 75
# sentence level graph:
(s75i / identity-91
    :ARG1 (s75g / game
        :mod (s75t / 此))
    :ARG2 (s75x / game
        :ARG1-of (s75c / 合作-01
            :ARG0 (s75and / and
                :op1 (s75k / individual-person
                    :name (s75kn / name :op1 "江户川" :op2 "柯南"))
                :op2 (s75j / individual-person
                    :name (s75jn / name :op1 "金田一一")))
            :place (s75nd / game
                :medium (s75pd / product
                    :name (s75pdn / name :op1 "NDS")))
            :manner (s75lh / 连手)
            :mod (s75sc / 首次)
            :aspect performance))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i / identity-91
    :ARG1 (s76g / game
        :mod (s76t / 此))
    :ARG2 (s76x / game
        :ARG1-of (s76n / 纪念-01
            :ARG1 (s76cr / 创刊-00
                :ARG1 (s76and / and
                    :op1 (s76m1 / magazine
                        :name (s76m1n / name :op1 "周刊" :op2 "少年" :op3 "Sunday"))
                    :op2 (s76m2 / magazine
                        :name (s76m2n / name :op1 "周刊" :op2 "少年" :op3 "Magazine")))
                :temporal (s76tq / temporal-quantity
                    :quant 50
                    :unit (s76y / 年))
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 77
# sentence level graph:
(s77h / have-mod-91
    :ARG1 (s77s / 销量
        :possessor (s77g / game
            :mod (s77t / 此)))
    :ARG2 (s77b / 不错)
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78c / 售出-01
        :ARG0 (s78g / game
            :mod (s78ci / 此))
        :ARG1 (s78t / 游戏
            :quant 24470
            :unit (s78u / 套))
        :temporal (s78w / 星期
            :quant 1
            :unit (s78wu / 个)
            :temporal (s78f / 后
                :op1 (s78pb / 发布-01
                    :ARG1 s78g
                    :aspect performance)))
        :mod (s78gg / 共)
        :aspect performance)
    :op2 (s78hd / have-degree-91
        :ARG1 s78g
        :ARG2 (s78xs / 销量)
        :ARG3 (s78ord / ordinal-entity
            :value 6)
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79d / 下降-02
        :temporal (s79w / 星期
            :quant 1
            :unit (s79uu2 / 个)
            :mod (s79jj / 接着))
        :ARG0 (s79g / 销量
            :possessor (s79gm / game))
        :ARG1 (s79t / 游戏
            :quant 13753
            :unit (s79uu / 套))
        :aspect performance)
    :op2 (s79p / 排行-01
        :ARG0 s79gm
        :ARG1 (s79o / ordinal-entity
            :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80c / 售出-01
        :ARG0 (s80g / game
            :mod (s80ci / 此))
        :ARG1 (s80t / 游戏
            :quant 19973
            :unit (s80u / 套))
        :temporal (s80w / 星期
            :ord (s80o / ordinal-entity
                :value 2)
            :temporal (s80dt / date-entity :year 2009 :month 2))
        :mod (s80gg / 共)
        :aspect performance)
    :op2 (s80hd / have-degree-91
        :ARG1 s80g
        :ARG2 (s80xs / 销量)
        :ARG3 (s80ord / ordinal-entity
            :value 6)
        :aspect state))

# ::snt 81
# sentence level graph:
(s81s / 售出-01
    :ARG0 (s81g / game
        :mod (s81t / 此))
    :ARG1 (s81x / 游戏
        :quant 73929
        :unit (s81u / 套))
    :place (s81j / country
        :name (s81jn / name :op1 "日本"))
    :temporal (s81z / 截至
        :op1 (s81d / date-entity :year 2009 :month 12 :day 21))
    :mod (s81m / 已)
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82s / 售出-01
    :ARG0 (s82g / game
        :mod (s82t / 此))
    :ARG1 (s82x / 游戏
        :quant (s82q / 逾-01
            :ARG1 80000
            :aspect state)
        :unit (s82u / 套))
    :place (s82j / country
        :name (s82jn / name :op1 "日本"))
    :temporal (s82z / 截至
        :op1 (s82d / date-entity :year 2013 :month 7 :day 6))
    :mod (s82m / 已)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (document-creation-time :before s3l)
               (document-creation-time :overlap s50g)
               (s3l :after s4m)
               (s4m :after s5d)
               (s5d :after s6f)
               (s6f :after s7c)
               (s7c :after s9f)
               (s9f :after s10u)
               (s10u :after s11k)
               (s11k :after s12f)
               (s12f :after s13t)
               (s13t :after s14a)
               (s14a :after s15a)
               (s15a :after s16d)
               (s16d :after s17a)
               (s17a :after s18f)
               (s18f :after s19f)
               (s19f :after s20f)
               (s20f :after s21f)
               (s21f :after s22z)
               (s22z :after s23p)
               (s23p :after s24k)
               (s24k :after s25f)
               (s25f :after s26g)
               (s26g :after s27b)
               (s27b :after s28f)
               (s28f :after s29f)
               (s29f :after s30f)
               (s30f :after s31m)
               (s31m :after s32j)
               (s32j :after s33t)
               (s33t :after s35k)
               (s35k :after s36c)
               (s36c :after s37k)
               (s37k :after s38f)
               (s38f :after s39d)
               (s39d :after s40b)
               (s40b :after s41k)
               (s41k :after s42c)
               (s42c :after s43k)
               (s43k :after s44f)
               (s44f :after s47c)
               (s47c :after s48k))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1kf)
            (author :full-affirmative s1f)
            (author :full-affirmative s2a)
            (author :full-affirmative s3l)
            (author :full-affirmative s3dx)
            (author :full-affirmative s4m)
            (author :full-affirmative s4d)
            (author :full-affirmative s4x)
            (author :full-affirmative s4f)
            (author :full-affirmative s5d)
            (author :full-affirmative s5x)
            (author :full-affirmative s6f)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6inc)
            (author :full-affirmative s6ds)
            (author :full-affirmative s6zk)
            (author :full-affirmative s7c)
            (author :full-affirmative s7i)
            (author :full-affirmative s8c)
            (author :full-affirmative s9f)
            (author :full-affirmative s10u)
            (author :full-affirmative s10c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c)
            (author :full-affirmative s12f)
            (author :full-affirmative s12c)
            (author :full-affirmative s13t)
            (author :full-affirmative s14a)
            (author :full-affirmative s15a)
            (author :full-affirmative s16d)
            (author :full-affirmative s17a)
            (author :full-affirmative s18f)
            (author :full-affirmative s19f)
            (author :full-affirmative s20f)
            (author :full-affirmative s21f)
            (author :full-affirmative s22z)
            (author :full-affirmative s23p)
            (author :full-affirmative s24k)
            (author :full-affirmative s25f)
            (author :full-affirmative s26g)
            (author :full-affirmative s27b)
            (author :full-affirmative s28f)
            (author :full-affirmative s29f)
            (author :full-affirmative s30f)
            (author :full-affirmative s31m)
            (author :full-affirmative s32j)
            (author :full-affirmative s33t)
            (author :full-affirmative s34e)
            (author :full-affirmative s35k)
            (author :full-affirmative s36c)
            (author :full-affirmative s36f)
            (author :full-affirmative s37k)
            (author :full-affirmative s38f)
            (author :full-affirmative s39d)
            (author :full-affirmative s40b)
            (author :full-affirmative s41k)
            (author :full-affirmative s42c)
            (author :full-affirmative s42f)
            (author :full-affirmative s43k)
            (author :full-affirmative s44f)
            (author :full-affirmative s46t)
            (author :full-affirmative s47c)
            (author :full-affirmative s48k)
            (author :full-affirmative s48j)
            (author :full-affirmative s49b)
            (author :full-affirmative s50j)
            (author :full-affirmative s50d)
            (author :full-affirmative s51p)
            (author :full-affirmative s52r)
            (author :full-affirmative s53l)
            (author :full-affirmative s54l)
            (author :full-affirmative s55l)
            (author :full-affirmative s56l)
            (author :full-affirmative s57u)
            (author :neutral-affirmative s58x)
            (author :full-affirmative s58u)
            (author :full-affirmative s59i)
            (author :full-affirmative s60u)
            (author :full-affirmative s61d)
            (author :full-affirmative s62c)
            (author :full-affirmative s63f)
            (author :full-affirmative s64f)
            (author :full-affirmative s65n)
            (author :full-affirmative s66n)
            (author :full-affirmative s67d)
            (author :full-affirmative s68h)
            (author :full-affirmative s69a)
            (author :full-affirmative s70c)
            (author :full-affirmative s71c)
            (author :full-affirmative s72c)
            (author :full-affirmative s73c)
            (author :full-affirmative s74c)
            (author :full-affirmative s75x)
            (author :full-affirmative s76x)
            (author :full-affirmative s77h)
            (author :full-affirmative s78c)
            (author :full-affirmative s79d)
            (author :full-affirmative s80c)
            (author :full-affirmative s81s)
            (author :full-affirmative s82s))
    :coref ((s3k :same-entity s4k)
            (s4q :same-entity s7l)
            (s4k :same-entity s9k)
            (s9k :same-entity s12z)
            (s7k :same-entity s20k)
            (s14k :same-entity s16k)
            (s16k :same-entity s19k)
            (s19k :same-entity s25k)
            (s25k :same-entity s28k)
            (s6jt :same-entity s9k)
            (s12m :same-event s13m)
            (s3p :same-entity s36p)
            (s36p :same-entity s41p2)
            (s7c :same-event s11k)
            (s18sh :same-entity s19e)
            (s20zz :same-entity s23z)
            (s22cu :same-entity s22cu)
            (s35c :same-entity s41c)
            (s39kb :same-entity s45kb)
            (s48rr :same-entity s49r2)
            (s48ii :same-entity s49is)
            (s74g :same-entity s78g)
            (s78g :same-entity s79gm)
            (s79gm :same-entity s80g)
            (s80g :same-entity s81g)
            (s81g :same-entity s82g))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1g / game
        :name (s1n / name
            :op1 "《"
            :op2 "名"
            :op3 "侦探"
            :op4 "柯南"
            :op5 "&"
            :op6 "金田一"
            :op7 "少年"
            :op8 "之"
            :op9 "事件簿"
            :op10 "两"
            :op11 "大名"
            :op12 "侦探"
            :op13 "的"
            :op14 "相逢"
            :op15 "》"))
    :ARG2 (s1x / 游戏
        :quant 1
        :unit (s1x2 / 款)
        :ARG1-of (s1x3 / 开发-01
            :ARG0 (s1c2 / company
                :name (s1n3 / name
                    :op1 "南梦宫"
                    :op2 "万代"
                    :op3 "游戏"))
            :aspect performance)
        :ARG1-of (s1x4 / 发布-01
            :temporal (s1d2 / date-entity
                :year 2009
                :month 2
                :day 5)
            :place (s1c3 / country
                :name (s1n4 / name
                    :op1 "日本"))
            :aspect performance)
        :medium (s1p / product
            :name (s1n2 / name
                :op1 "任天堂"
                :op2 "DS")))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2x / 作为-02
    :ARG0 (s2a / and
        :op1 (s2i2 / individual-person
            :name (s2n / name
                :op1 "江户川"
                :op2 "柯南"))
        :op2 (s2i3 / individual-person
            :name (s2n2 / name
                :op1 "金田一")))
    :ARG1 (s2x2 / 主角)
    :ARG2 (s2x3 / 章节
        :mod (s2x4 / 每个)
        :part (s2x5 / 游戏
            :mod (s2x6 / 此)))
    :manner (s2x7 / 交替-01
        :ARG0 s2a
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x / 来到-01
    :ARG0 (s3x8 / 一行人
        :ARG2-of (s3i5 / include-91
            :ARG1 (s3a / and
                :op1 (s3i6 / individual-person
                    :name (s3n2 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s3i7 / individual-person
                    :name (s3n3 / name
                        :op1 "毛利"
                        :op2 "兰"))
                :op3 (s3i8 / individual-person
                    :name (s3n4 / name
                        :op1 "毛利"
                        :op2 "小五郎"))
                :op4 (s3i9 / individual-person
                    :name (s3n5 / name
                        :op1 "阿笠"
                        :op2 "博士"))
                :op5 (s3x9 / 等))
            :aspect state))
    :ARG1 (s3i2 / island
        :name (s3n / name
            :op1 "夕闇岛")
        :ARG1-of (s3i3 / identity-91
            :ARG2 (s3x3 / 胜地
                :place-of (s3x4 / 旅游-01
                    :aspect process))
            :aspect state))
    :purpose (s3x2 / 调查-01
        :ARG0 s3x8
        :ARG1 (s3x5 / 神隐
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3x6 / 现象
                    :mod (s3x7 / 不可思义))))
        :aspect performance)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4x / 遇上-01
        :ARG0 (s4p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4i5 / individual-person
            :name (s4n3 / name
                :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4x2 / 决定-01
        :ARG0 s4p
        :ARG1 (s4x3 / 协助-02
            :ARG0 s4p
            :ARG1 s4i5
            :ARG2 (s4x4 / 寻找-01
                :ARG1 (s4a / and
                    :op1 (s4i2 / individual-person
                        :name (s4n / name
                            :op1 "金田一"))
                    :op2 (s4i3 / individual-person
                        :name (s4n2 / name
                            :op1 "剑持勇")
                        :ARG1-of (s4i4 / identity-91
                            :ARG2 (s4x5 / 刑事)))
                    :ARG0-of (s4x6 / 神隐-00
                        :aspect performance))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 杀-01
        :ARG1 (s5i2 / individual-person
            :name (s5n / name
                :op1 "鸟羽"
                :op2 "美佐")
            :ARG1-of (s5h / have-rel-role-91
                :ARG2 (s5i5 / individual-person
                    :name (s5n2 / name
                        :op1 "金田一"))
                :ARG3 (s5x2 / 同学
                    :temporal (s5x3 / 中学))))
        :temporal (s5x4 / 期间
            :op1 (s5x5 / 寻找-01
                :ARG1 s5i5
                :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 发现-01
    :ARG0 (s6p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6x2 / 事件
        :quant (s6x4 / 很多)
        :ARG0-of (s6x5 / 奇怪-01
            :aspect state)
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6e / event
                :name (s6n / name
                    :op1 "另"
                    :op2 "一个"
                    :op3 "夕闇岛")
                :ARG1-of (s6x9 / 描述-01
                    :ARG0 (s6i3 / individual-person
                        :name (s6n2 / name
                            :op1 "金田一"))
                    :aspect state))
            :ARG2 (s6x6 / 惨剧
                :temporal (s6x10 / 前
                    :op1 (s6t / temporal-quantity
                        :quant 25
                        :unit (s6x11 / 年))))
            :ARG3 (s6x7 / 事件
                :ARG1-of (s6i4 / identity-91
                    :ARG2 (s6x12 / 自杀-01
                        :ARG0 (s6i5 / individual-person
                            :name (s6n3 / name
                                :op1 "一之濑"
                                :op2 "惠一"))
                        :aspect performance)))
            :ARG4 (s6x8 / 等)
            :aspect state))
    :temporal (s6x3 / 调查-01
        :ARG0 s6p
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 找出-01
        :ARG0 (s7i3 / individual-person
            :name (s7n / name
                :op1 "柯南"))
        :ARG1 (s7x2 / 真凶
            :ARG1-of (s7i4 / identity-91
                :ARG2 (s7i5 / individual-person
                    :name (s7n2 / name
                        :op1 "滨田"
                        :op2 "凉子"))
                :aspect state))
        :temporal (s7x3 / 最终)
        :mod (s7x4 / 成功)
        :aspect performance)
    :op2 (s7i2 / identity-91
        :ARG1 (s7x5 / 身份
            :possessor s7i4
            :ARG0-of (s7x6 / 真实-01
                :aspect state))
        :ARG2 (s7i6 / individual-person
            :name (s7n3 / name
                :op1 "一之濑"
                :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7i7 / individual-person
                    :name (s7n4 / name
                        :op1 "惠一"))
                :ARG3 (s7x7 / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8x / 来到-01
    :ARG0 (s8i2 / individual-person
        :name (s8n / name
            :op1 "金田一"))
    :ARG1 (s8i3 / island
        :name (s8n2 / name
            :op1 "夕闇岛"))
    :reason (s8x2 / 邀请-01
        :ARG0 (s8i4 / individual-person
            :name (s8n3 / name
                :op1 "鸟羽"
                :op2 "美佐"))
        :ARG1 s8i2
        :ARG2 (s8x3 / 来-01
            :ARG0 s8i2
            :ARG1 s8i3
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 发现-01
        :ARG0 (s9a / and
            :op1 (s9i2 / individual-person
                :name (s9n / name
                    :op1 "金田一"))
            :op2 (s9i3 / individual-person
                :name (s9n2 / name
                    :op1 "剑持"))
            :ARG0-of (s9x8 / 神隐-00
                :aspect performance))
        :ARG1 (s9h / have-location-91
            :ARG1 s9a
            :ARG2 (s9x2 / 岛屿
                :quant 1
                :unit (s9x3 / 个)
                :ARG0-of (s9x4 / 看似-01
                    :ARG1 (s9i4 / island
                        :name (s9n3 / name
                            :op1 "夕闇岛")
                        :temporal (s9x5 / 前
                            :op1 (s9t / temporal-quantity
                                :quant 25
                                :unit (s9x6 / 年)))
                        :ARG0-of (s9x7 / 即-02
                            :ARG2 (s9i6 / island
                                :name (s9n5 / name
                                    :op1 "另"
                                    :op2 "一个"
                                    :op3 "夕闇岛"))
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s9x9 / 却)))

# ::snt 10
# sentence level graph:
(s10x / 通信-00
    :ARG0 (s10p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG2 (s10i2 / individual-person
        :name (s10n / name
            :op1 "柯南"))
    :instrument (s10x4 / 徽章
        :mod (s10x5 / 通信-01
            :aspect process)
        :mod (s10x6 / 侦探)
        :ARG1-of (s10x7 / 捡回-01
            :ARG0 s10p
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11x / 杀-01
        :ARG1 (s11x3 / 男子
            :quant 1
            :unit (s11x4 / 名))
        :place (s11x5 / 图书馆)
        :temporal (s11x6 / 之后)
        :aspect performance)
    :op2 (s11x2 / 声称-01
        :ARG0 (s11x7 / 人
            :place (s11x8 / 岛上))
        :ARG1 (s11i2 / identity-91
            :ARG1 (s11x10 / 人
                :mod (s11x11 / 那)
                :unit (s11x12 / 个))
            :ARG2 (s11i3 / individual-person
                :name (s11n / name
                    :op1 "一之濑"
                    :op2 "惠一")
                :ARG1-of (s11i4 / identity-91
                    :ARG2 (s11x13 / 者
                        :ARG0-of (s11x14 / 掌权-01
                            :place (s11x15 / 岛上)
                            :aspect state))
                    :aspect state))
            :aspect state)
        :mod (s11x9 / 都)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12x / 发现-01
    :ARG0 (s12i2 / individual-person
        :name (s12n / name
            :op1 "金田一"))
    :ARG1 (s12i3 / identity-91
        :ARG1 (s12x2 / 真凶)
        :ARG2 (s12i4 / individual-person
            :ARG0-of (s12x3 / 声称-01
                :ARG1 (s12i5 / individual-person
                    :name (s12n2 / name
                        :op1 "鸟羽"
                        :op2 "美鹤")
                    :ARG1-of (s12i6 / identity-91
                        :ARG2 (s12x4 / 母亲
                            :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12i7 / individual-person
                                    :name (s12n3 / name
                                        :op1 "鸟羽"
                                        :op2 "美佐"))))
                        :aspect state))
                :aspect state))
        :aspect state)
    :manner (s12x5 / 调查-01
        :ARG0 s12i2
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13x / 带走-01
        :ARG0 (s13i2 / individual-person
            :name (s13n / name
                :op1 "日冲龙平")
            :ARG1-of (s13i4 / identity-91
                :ARG2 (s13x3 / 领袖
                    :mod (s13x4 / 矿工))
                :aspect state))
        :ARG1 (s13i3 / individual-person
            :name (s13n2 / name
                :op1 "美鹤"))
        :temporal (s13x2 / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 袭击-01
    :ARG1 (s14i2 / island
        :name (s14n / name
            :op1 "夕闇岛")
        :ARG1-of (s14x6 / 所在-01
            :ARG0 (s14i4 / individual-person
                :name (s14n3 / name
                    :op1 "柯南"))
            :aspect state))
    :instrument (s14x2 / 炸弹)
    :manner (s14x3 / 接连-01)
    :temporal (s14x5 / 破解-01
        :ARG0 (s14i3 / individual-person
            :name (s14n2 / name
                :op1 "金田一"))
        :ARG1 (s14x4 / 案件)
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15x / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15x2 / 轮船)
        :op2 (s15x3 / 餐厅
            :place (s15x5 / 海上))
        :op3 (s15x4 / 馆
            :topic (s15x7 / 数据
                :mod (s15x8 / 乡土))))
    :quant (s15x9 / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16x / 发现-01
    :ARG0 (s16i2 / individual-person
        :name (s16n / name
            :op1 "柯南"))
    :ARG1 (s16x2 / 矿坑
        :quant 1
        :unit (s16x3 / 个)
        :ARG1-of (s16x4 / 废弃-01
            :aspect state))
    :place (s16x5 / 下
        :op1 (s16x6 / 馆
            :topic (s16x7 / 资料
                :mod (s16x8 / 乡土))
            :ARG1-of (s16x9 / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 神隐-00
    :ARG0 (s17x2 / 团
        :part (s17x3 / 侦探
            :mod (s17x4 / 少年)))
    :temporal (s17x5 / 当晚)
    :temporal (s17x6 / 调查-01
        :ARG0 s17x2
        :ARG1 (s17x8 / 矿坑
            :ARG1-of (s17x9 / 废弃-01
                :aspect performance))
        :aspect activity)
    :mod (s17x7 / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "柯南"))
        :ARG1 (s18x4 / 尸体
            :possessor (s18a2 / and
                :op1 (s18i3 / individual-person
                    :name (s18n2 / name
                        :op1 "箍"
                        :op2 "山彻")
                    :ARG1-of (s18i5 / identity-91
                        :ARG2 (s18x5 / 记者
                            :ARG0-of (s18x6 / 调查-01
                                :ARG1 (s18x7 / 惨剧
                                    :temporal (s18x8 / 前
                                        :op1 (s18t / temporal-quantity
                                            :unit (s18x9 / 年)
                                            :quant 25)))
                                :aspect activity))))
                :op2 (s18i4 / individual-person
                    :name (s18n3 / name
                        :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91
                        :ARG2 s18i3
                        :ARG3 (s18x10 / 导师)))))
        :mod (s18x2 / 接连)
        :temporal (s18x3 / 之后)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18x11 / 附近
            :op1 s18x4)
        :ARG2 (s18x12 / 炸弹)
        :mod (s18x13 / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19x / 发现-01
    :ARG0 (s19i2 / individual-person
        :name (s19n / name
            :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19x4 / 事件
            :ARG1-of (s19i3 / identity-91
                :ARG2 (s19x6 / 袭击-01
                    :instrument (s19x7 / 炸弹)
                    :aspect performance)
                :aspect state))
        :ARG2 (s19x5 / 犯人
            :quant 2
            :unit (s19x8 / 个)
            :ARG1-of (s19i4 / identity-91
                :ARG2 (s19a / and
                    :op1 (s19x9 / 真凶)
                    :op2 (s19x10 / 者
                        :ARG0-of (s19x11 / 抄袭-01
                            :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19x2 / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20x / 找出-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "柯南"))
        :ARG1 (s20x4 / 者
            :ARG0-of (s20x5 / 抄袭-01
                :aspect performance)
            :ARG1-of (s20i3 / identity-91
                :ARG2 (s20i4 / individual-person
                    :name (s20n2 / name
                        :op1 "仓本"
                        :op2 "高史")
                    :ARG1-of (s20h2 / have-rel-role-91
                        :ARG2 (s20i7 / individual-person
                            :name (s20n3 / name
                                :op1 "木本"
                                :op2 "阳司")
                            :ARG1-of (s20x7 / 者
                                :ARG0-of (s20x8 / 掌权-01
                                    :aspect state
                                    :place (s20x9 / 上
                                        :op1 (s20x10 / 岛屿)))))
                        :ARG3 (s20x6 / 秘书)))
                :aspect state))
        :temporal (s20x3 / 最终)
        :aspect performance)
    :ARG2 (s20x2 / 掳走-01
        :ARG0 (s20x12 / 真凶
            :mod (s20x13 / 袭击-01
                :instrument (s20x14 / 炸弹)
                :aspect performance))
        :ARG1 s20i7
        :temporal (s20x11 / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 发现-01
        :ARG0 (s21i2 / individual-person
            :name (s21n / name
                :op1 "金田一"))
        :ARG1 (s21x3 / 女孩
            :ARG0-of (s21x4 / 失忆-00
                :reason (s21x5 / 目睹-01
                    :ARG0 s21x3
                    :ARG1 (s21x9 / 事件
                        :ARG1-of (s21i3 / identity-91
                            :ARG2 (s21x10 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect state)
                :aspect state)
            :quant 1
            :unit (s21x6 / 个))
        :place (s21x7 / 上
            :op1 (s21x8 / 海滩))
        :temporal (s21x11 / 后
            :op1 (s21x12 / 解决-01
                :ARG0 s21i2
                :ARG1 (s21x13 / 事件
                    :ARG1-of (s21i4 / identity-91
                        :ARG2 (s21x14 / 杀-01
                            :ARG1 (s21i5 / individual-person
                                :name (s21n2 / name
                                    :op1 "一之濑"
                                    :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op2 (s21x2 / 声称-01
        :ARG0 (s21x15 / 岛民)
        :ARG1 (s21i6 / identity-91
            :ARG1 (s21x16 / 者
                :ARG0-of (s21x17 / 死-01
                    :place (s21x18 / 事件
                        :mod (s21x19 / 该)
                        :ARG1-of (s21i7 / identity-91
                            :ARG2 (s21x20 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect performance))
            :ARG2 (s21x21 / 者
                :ARG0-of (s21x22 / 掌权-01
                    :aspect state)
                :mod (s21x23 / 另)
                :quant 1
                :unit (s21x24 / 个)
                :ARG1-of (s21i8 / identity-91
                    :ARG2 (s21i9 / individual-person
                        :name (s21n3 / name
                            :op1 "双叶"
                            :op2 "要"))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s21x25 / 都)))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22x / 找出-01
        :ARG0 (s22i2 / individual-person
            :name (s22n / name
                :op1 "金田一"))
        :ARG1 (s22i3 / individual-person
            :name (s22n2 / name
                :op1 "须永"
                :op2 "秀雄")
            :ARG1-of (s22i5 / identity-91
                :ARG2 (s22x6 / 真凶)
                :aspect state))
        :medium (s22x3 / 证词
            :ARG1 (s22i4 / implicit-predicate
                :ARG0 (s22x4 / 女孩
                    :ARG0-of (s22x5 / 失忆-00
                        :aspect state))))
        :aspect performance)
    :ARG2 (s22x2 / 逃走-01
        :ARG0 s22i3
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 参加-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "柯南"))
    :ARG1 (s23x2 / 宴会
        :ARG1-of (s23x3 / 举办-01
            :ARG0 (s23x4 / 者
                :ARG0-of (s23x5 / 掌权-01
                    :aspect state
                    :place (s23i3 / island
                        :name (s23n2 / name
                            :op1 "夕闇岛"))))
            :aspect performance))
    :purpose (s23x6 / 调查-01
        :ARG0 s23i2
        :ARG1 (s23x7 / 惨剧
            :temporal (s23x8 / 前
                :op1 (s23t / temporal-quantity
                    :quant 25
                    :unit (s23x9 / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 杀-01
    :ARG1 (s24a / and
        :op1 (s24i2 / individual-person
            :name (s24n / name
                :op1 "土田"
                :op2 "幸惠")
            :ARG1-of (s24h / have-rel-role-91
                :ARG2 (s24i4 / individual-person
                    :name (s24n3 / name
                        :op1 "土田"
                        :op2 "文子")
                    :ARG1-of (s24i5 / identity-91
                        :ARG2 (s24x4 / 者
                            :ARG0-of (s24x5 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x3 / 女儿)
                :aspect state))
        :op2 (s24i3 / individual-person
            :name (s24n2 / name
                :op1 "水川"
                :op2 "英二")
            :ARG1-of (s24h2 / have-rel-role-91
                :ARG2 (s24i6 / individual-person
                    :name (s24n4 / name
                        :op1 "水川"
                        :op2 "助吉")
                    :ARG1-of (s24i7 / identity-91
                        :ARG2 (s24x7 / 者
                            :ARG0-of (s24x8 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x6 / 儿子)
                :aspect state)))
    :place (s24x2 / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25x / 发现-01
        :ARG0 (s25i3 / individual-person
            :name (s25n / name
                :op1 "柯南"))
        :ARG1 (s25i4 / identity-91
            :ARG1 (s25x2 / 真凶)
            :ARG2 (s25i5 / individual-person
                :name (s25n2 / name
                    :op1 "土田"
                    :op2 "明美")
                :ARG1-of (s25h / have-rel-role-91
                    :ARG2 (s25i6 / individual-person
                        :name (s25n3 / name
                            :op1 "土田"
                            :op2 "文子"))
                    :ARG3 (s25x3 / 女儿)))
            :aspect state)
        :temporal (s25x4 / 最终)
        :aspect performance)
    :ARG2 (s25i2 / identity-91
        :ARG1 (s25x5 / 者
            :ARG0-of (s25x6 / 指使-01
                :ARG1 s25i5
                :aspect performance))
        :ARG2 (s25i7 / individual-person
            :name (s25n4 / name
                :op1 "浅见"
                :op2 "京太郎")
            :ARG1-of (s25i8 / identity-91
                :ARG2 (s25x8 / 真凶
                    :mod (s25x9 / 袭击-01
                        :instrument (s25x10 / 炸弹)
                        :aspect performance))
                :aspect state))
        :mod (s25x7 / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26x / 掳走-01
    :ARG0 (s26i2 / individual-person
        :name (s26n / name
            :op1 "浅见"
            :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26i3 / individual-person
            :name (s26n2 / name
                :op1 "土田"
                :op2 "文子"))
        :op2 (s26i4 / individual-person
            :name (s26n3 / name
                :op1 "水川"
                :op2 "助吉")))
    :temporal (s26x2 / 逃走-01
        :ARG0 s26i2
        :aspect activity)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27x / 带到-01
    :ARG0 (s27i2 / individual-person
        :name (s27n / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG1 (s27i3 / individual-person
        :name (s27n2 / name
            :op1 "金田一"))
    :ARG2 (s27x2 / 公馆
        :possessor (s27i4 / individual-person
            :name (s27n3 / name
                :op1 "三井"
                :op2 "镇长")))
    :temporal (s27x3 / 后
        :op1 (s27x4 / 侦破-01
            :ARG0 s27i3
            :ARG1 (s27x5 / 案件)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG2 (s28x / 包围-01
        :ARG0 (s28x2 / 矿工)
        :ARG1 (s28x3 / 公馆)
        :mod (s28x4 / 便)
        :temporal (s28x5 / 后
            :op1 (s28x6 / 进入-01
                :ARG0 (s28i2 / individual-person
                    :name (s28n / name
                        :op1 "金田一"))
                :ARG1 s28x3
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 发现-01
        :ARG0 (s29i2 / individual-person
            :name (s29n / name
                :op1 "金田一"))
        :ARG1 (s29x4 / 尸体
            :quant 1
            :unit (s29x5 / 具))
        :mod (s29x3 / 还)
        :aspect performance)
    :op2 (s29x2 / 声称-01
        :ARG0 (s29x6 / 人
            :ARG2-of (s29i6 / include-91
                :ARG1 (s29a / and
                    :op1 (s29i3 / individual-person
                        :name (s29n2 / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s29x7 / 等))))
        :ARG1 (s29i4 / identity-91
            :ARG1 (s29x8 / 者
                :ARG0-of (s29x9 / 死-01
                    :aspect performance))
            :ARG2 (s29i5 / individual-person
                :name (s29n3 / name
                    :op1 "三井"
                    :op2 "镇长")))
        :mod (s29x10 / 则)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30x / 发现-01
    :ARG0 (s30p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30i2 / individual-person
        :name (s30n / name
            :op1 "土田"
            :op2 "文子"))
    :mod (s30x2 / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 揭露-01
    :ARG0 (s31i2 / individual-person
        :name (s31n / name
            :op1 "金田一"))
    :ARG1 (s31i3 / identity-91
        :ARG1 (s31x3 / 真凶)
        :ARG2 (s31i4 / individual-person
            :name (s31n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :aspect state)
    :temporal (s31x2 / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32x / 困-01
        :ARG0 (s32i3 / individual-person
            :name (s32n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s32x4 / 人
            :ARG2-of (s32i5 / include-91
                :ARG1 (s32a / and
                    :op1 (s32i4 / individual-person
                        :name (s32n3 / name
                            :op1 "金田一"))
                    :op2 (s32x5 / 等))))
        :ARG2 (s32x6 / 中
            :op1 (s32x7 / 小屋
                :mod (s32x8 / 炸弹)))
        :aspect state
        :temporal (s32x9 / 随即))
    :op2 (s32x2 / 救出-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "鸟羽"
                :op2 "美鹤"))
        :ARG1 s32x4
        :mod (s32x3 / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 表明-01
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "鸟羽"
            :op2 "美鹤"))
    :ARG1 (s33i3 / identity-91
        :ARG1 s33i2
        :ARG2 (s33i4 / individual-person
            :name (s33n2 / name
                :op1 "鸟羽"
                :op2 "美悠")
            :ARG1-of (s33h / have-rel-role-91
                :ARG2 (s33i5 / individual-person
                    :name (s33n3 / name
                        :op1 "鸟羽"
                        :op2 "美佐"))
                :ARG3 (s33x3 / 姊姊)))
        :aspect state)
    :temporal (s33x2 / 之后)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34x2 / 游戏
        :mod (s34x4 / 此))
    :ARG2 (s34x3 / 结局
        :quant 2
        :unit (s34x5 / 个)
        :ARG1-of (s34i2 / identity-91
            :ARG2 (s34a / and
                :op1 (s34x6 / 结局
                    :topic (s34i3 / individual-person
                        :name (s34n / name
                            :op1 "柯南")))
                :op2 (s34x7 / 结局
                    :topic (s34i4 / individual-person
                        :name (s34n2 / name
                            :op1 "金田一"))))
            :mod (s34x8 / 分别-01)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 知道-01
    :ARG0 (s35i2 / individual-person
        :name (s35n / name
            :op1 "柯南"))
    :ARG1 (s35i3 / identity-91
        :ARG1 (s35i6 / island
            :name (s35n4 / name
                :op1 "另"
                :op2 "一个"
                :op3 "夕闇岛")
            :ARG1-of (s35x5 / 所谓-01
                :aspect state))
        :ARG2 (s35i5 / island
            :name (s35n3 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s35x2 / 结局
        :topic s35i2)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 来到-01
        :ARG0 (s36p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36i2 / island
            :name (s36n / name
                :op1 "日暮"
                :op2 "岛"))
        :reason (s36t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s36x2 / 破案-01
        :ARG0 (s36a2 / and
            :op1 s36p
            :op2 (s36i3 / individual-person
                :name (s36n2 / name
                    :op1 "金田一")))
        :manner (s36x3 / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37x / 杀掉-01
        :ARG1 (s37i2 / individual-person
            :name (s37n / name
                :op1 "熊田"
                :op2 "巡警"))
        :instrument (s37x2 / 炸弹)
        :temporal (s37x3 / 说出-01
            :ARG0 s37i2
            :ARG1 (s37x4 / 惨剧
                :temporal (s37x5 / 前
                    :op1 (s37t / temporal-quantity
                        :quant 25
                        :unit (s37x6 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38x / 发现-01
    :ARG0 (s38p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38x2 / 炸弹
        :quant (s38x6 / 大量))
    :mod (s38x3 / 还)
    :place (s38x4 / 矿坑
        :place (s38x5 / 地下))
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39x / 合作-01
        :ARG0 (s39x2 / 人
            :quant 2)
        :ARG1 (s39x3 / 侦破-01
            :ARG0 s39x2
            :ARG1 (s39x4 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s39x5 / 发现-01
        :ARG0 s39x2
        :ARG1 (s39i3 / identity-91
            :ARG1 (s39x6 / 真凶)
            :ARG2 (s39i4 / individual-person
                :name (s39n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39i2 / identity-91
        :ARG1 s39i4
        :ARG2 (s39i5 / individual-person
            :name (s39n2 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s39i6 / identity-91
                :ARG2 (s39x7 / 者
                    :ARG0-of (s39x8 / 掌权-01
                        :aspect state
                        :place (s39i7 / island
                            :name (s39n3 / name
                                :op1 "夕闇岛")))
                    :ARG1-of (s39h / have-degree-91
                        :ARG2 (s39x9 / 高)
                        :ARG3 (s39x10 / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40x / 击败-01
    :ARG0 (s40i2 / individual-person
        :name (s40n / name
            :op1 "柯南"))
    :ARG1 (s40i3 / individual-person
        :name (s40n2 / name
            :op1 "浅见"
            :op2 "京太郎"))
    :mod (s40x2 / 亦)
    :temporal (s40x3 / 之后)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41x / 知道-01
    :ARG0 (s41i2 / individual-person
        :name (s41n / name
            :op1 "金田一"))
    :ARG1 (s41i3 / identity-91
        :ARG1 (s41x3 / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41p / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41i4 / island
            :name (s41n2 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s41x2 / 结局
        :topic s41i2)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42x / 回到-01
        :ARG0 (s42p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42i2 / island
            :name (s42n / name
                :op1 "夕闇岛"))
        :reason (s42t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s42x2 / 破案-01
        :ARG0 (s42a2 / and
            :op1 s42p
            :op2 (s42i3 / individual-person
                :name (s42n2 / name
                    :op1 "柯南")))
        :manner (s42x3 / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43x / 杀掉-01
        :ARG1 (s43i2 / individual-person
            :name (s43n / name
                :op1 "熊田"
                :op2 "巡警"))
        :temporal (s43x2 / 说出-01
            :ARG0 s43i2
            :ARG1 (s43x3 / 惨剧
                :temporal (s43x4 / 前
                    :op1 (s43t / temporal-quantity
                        :quant 25
                        :unit (s43x5 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44x / 遇到-01
    :ARG0 (s44p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44i2 / individual-person
        :name (s44n / name
            :op1 "鸟羽"
            :op2 "美悠"))
    :mod (s44x2 / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 合作-01
        :ARG0 (s45x4 / 人
            :quant 2)
        :ARG1 (s45x2 / 侦破-01
            :ARG0 s45x4
            :ARG1 (s45x3 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s45x5 / 发现-01
        :ARG0 s45x4
        :ARG1 (s45i2 / identity-91
            :ARG1 (s45x6 / 真凶)
            :ARG2 (s45i3 / individual-person
                :name (s45n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45i4 / identity-91
        :ARG1 s45i3
        :ARG2 (s45i5 / individual-person
            :name (s45n3 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s45i6 / identity-91
                :ARG2 (s45x7 / 者
                    :ARG1-of (s45h / have-degree-91
                        :ARG2 (s45x9 / 高)
                        :ARG3 (s45x8 / 最))
                    :ARG0-of (s45x10 / 掌权-01
                        :aspect state
                        :place (s45i7 / island
                            :name (s45n2 / name
                                :op1 "夕闇岛"))))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46x / 带走-01
        :ARG0 (s46i2 / individual-person
            :name (s46n / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s46i3 / individual-person
            :name (s46n2 / name
                :op1 "日冲"
                :op2 "龙一"))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47x / 击败-01
    :ARG0 (s47i2 / individual-person
        :name (s47n / name
            :op1 "金田一"))
    :ARG1 (s47i3 / individual-person
        :name (s47n2 / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG0-of (s47x2 / 成功-01
        :aspect state)
    :temporal (s47x3 / 最终)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48x / 知道-01
    :ARG0 (s48x2 / 人
        :quant 2)
    :ARG1 (s48i2 / identity-91
        :ARG1 (s48x8 / 惨剧
            :temporal (s48x9 / 前
                :op1 (s48t / temporal-quantity
                    :quant 25
                    :unit (s48x10 / 年))))
        :ARG2 (s48c / consecutive
            :op1 (s48x7 / 找到-01
                :ARG1 (s48x11 / 金矿)
                :place (s48i3 / island
                    :name (s48n / name
                        :op1 "夕闇岛"))
                :aspect performance)
            :op2 (s48x5 / 杀掉-01
                :ARG0 (s48i4 / island
                    :name (s48n2 / name
                        :op1 "日暮"
                        :op2 "岛")
                    :ARG1-of (s48x16 / 领导-01
                        :ARG0 (s48i7 / individual-person
                            :name (s48n4 / name
                                :op1 "日冲"
                                :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48a2 / and
                    :op1 (s48x13 / 者
                        :ARG0-of (s48x15 / 掌权-01
                            :aspect state
                            :place s48i3))
                    :op2 (s48x14 / 居民
                        :ARG0-of (s48i6 / implicit-predicate
                            :ARG1 s48i3)))
                :quant (s48x12 / 全部)
                :aspect performance)
            :op3 (s48x4 / 抢-04
                :ARG0 s48i4
                :ARG1 s48x11
                :aspect performance)
            :op4 (s48x19 / 更改-01
                :ARG0 s48i4
                :ARG1 (s48x17 / 名称
                    :possessor s48n2)
                :aspect performance
                :end-state (s48i9 / island
                    :name (s48n5 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :temporal (s48x6 / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / identity-91
        :ARG1 (s49x2 / 人
            :ARG2-of (s49i8 / include-91
                :ARG1 (s49a2 / and
                    :op1 (s49i3 / individual-person
                        :name (s49n / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s49x3 / 等))))
        :ARG2 (s49x4 / 者
            :ARG0-of (s49x5 / 生还-01
                :aspect performance
                :place (s49i4 / island
                    :name (s49n2 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :op2 (s49x / 报复-01
        :ARG0 s49x2
        :ARG2 (s49x6 / 者
            :ARG0-of (s49x7 / 掌权-01
                :aspect state
                :place (s49i5 / island
                    :name (s49n3 / name
                        :op1 "日暮"
                        :op2 "岛")))
            :example (s49a3 / and
                :op1 (s49i6 / individual-person
                    :name (s49n4 / name
                        :op1 "日冲"
                        :op2 "龙一"))
                :op2 (s49x8 / 等)))
        :manner (s49x9 / 方式
            :ARG1-of (s49i7 / identity-91
                :ARG2 (s49x10 / 重现-01
                    :ARG1 (s49x11 / 惨剧
                        :temporal (s49x12 / 前
                            :op1 (s49t / temporal-quantity
                                :quant 25
                                :unit (s49x13 / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50h / have-reason-91
    :ARG1 (s50x / 发展-05
        :ARG0 (s50x9 / 主线
            :part (s50x8 / 故事
                :part s50x3))
        :manner (s50x10 / 形式
            :mod (s50x11 / 单线))
        :aspect performance)
    :ARG2 (s50x2 / 进行-04
        :ARG0 (s50x3 / 游戏
            :mod (s50x4 / 此))
        :manner (s50x5 / 形式
            :ARG1-of (s50i2 / identity-91
                :ARG2 (s50x6 / 小说
                    :mod (s50x7 / 视觉))
                :aspect state))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 进行-04
    :ARG0 (s51x2 / 游戏
        :quant (s51x3 / 大部分))
    :manner (s51x4 / 形式
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x5 / 侦查-01
                :aspect process)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x4 / 选择-01
        :ARG0 (s52x2 / 玩家)
        :ARG1 (s52x22 / 指令)
        :aspect performance
        :manner (s52x / 需要-02
            :ARG0 s52x2
            :ARG2 (s52x3 / 触-01
                :ARG0 s52x2
                :ARG1 (s52x5 / 荧幕)
                :manner (s52x6 / 轻)
                :aspect performance)
            :aspect state))
    :op2 (s52i2 / identity-91
        :ARG1 (s52x7 / 指令)
        :ARG2 (s52a3 / and
            :op1 (s52x8 / 指令
                :purpose (s52x9 / 对话-01
                    :aspect process))
            :op2 (s52x10 / 指令
                :purpose (s52x14 / 移动-01
                    :aspect process))
            :op3 (s52x11 / 指令
                :purpose (s52x15 / 调查-01
                    :aspect process))
            :op4 (s52x12 / 指令
                :purpose (s52x16 / 检查-01
                    :ARG1 (s52x18 / 词
                        :mod (s52x19 / 关键))
                    :aspect process))
            :op5 (s52x13 / 指令
                :mod (s52x17 / 特别)))
        :aspect state
        :mod (s52x21 / 分别))
    :topic (s52x20 / 侦查-01
        :aspect performance))

# ::snt 53
# sentence level graph:
(s53x / 让-02
    :ARG0 (s53x2 / 指令
        :purpose (s53x3 / 对话-01
            :aspect process))
    :ARG1 (s53x4 / 玩家)
    :ARG2 (s53a / and
        :op1 (s53x5 / 沟通-01
            :ARG0 s53x4
            :ARG1 (s53x7 / 角色
                :mod (s53x8 / 不同)
                :refer-number plural)
            :aspect performance)
        :op2 (s53x6 / 获取-01
            :ARG0 s53x4
            :ARG1 (s53a2 / and
                :op1 (s53x9 / 信息)
                :op2 (s53x10 / 意见)
                :mod (s53x12 / 一定))
            :aspect performance))
    :aspect state)

# ::snt 54
# sentence level graph:
(s54x / 让-02
    :ARG0 (s54x2 / 指令
        :purpose (s54x3 / 移动-01
            :aspect process))
    :ARG1 (s54x4 / 玩家)
    :ARG2 (s54x5 / 移动-01
        :ARG0 s54x4
        :goal (s54x6 / 地点
            :mod (s54x7 / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55x / 让-02
    :ARG0 (s55x2 / 指令
        :purpose (s55x5 / 调查-01
            :aspect process))
    :ARG1 (s55x3 / 玩家)
    :ARG2 (s55x4 / 调查-01
        :ARG0 s55x3
        :ARG1 (s55x6 / 事物
            :ARG0-of (s55x7 / 可疑-01
                :aspect state)
            :place (s55x8 / 地
                :ARG1-of (s55x9 / 所在-01
                    :ARG0 s55x3
                    :aspect state)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56x / 让-02
    :ARG0 (s56x2 / 指令
        :purpose (s56x5 / 检查-01
            :ARG1 (s56x6 / 词
                :mod (s56x7 / 关键))
            :aspect process))
    :ARG1 (s56x3 / 玩家)
    :ARG2 (s56x4 / 检查-01
        :ARG1 (s56x8 / 词
            :mod (s56x9 / 关键)
            :ARG1-of (s56x10 / 得-01
                :ARG0 s56x3
                :aspect performance)
            :ARG1-of (s56i2 / identity-91
                :ARG2 (s56a / and
                    :op1 (s56x11 / 证据)
                    :op2 (s56x12 / 证言)
                    :op3 (s56x13 / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i2 / identity-91
    :ARG1 (s57x / 指令
        :mod (s57x2 / 特别))
    :ARG2 (s57a / and
        :op1 (s57x3 / 指令
            :ARG0-of (s57x5 / 启动-01
                :ARG1 (s57x6 / 对决-01
                    :ARG0 (s57a2 / and
                        :op1 (s57x7 / 主角)
                        :op2 (s57x8 / 真凶))
                    :aspect performance)
                :aspect performance))
        :op2 (s57x4 / 使用-01
            :ARG1 (s57x9 / 徽章
                :purpose (s57x10 / 通信-00
                    :aspect process))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58x / 让-02
    :ARG0 (s58x2 / 系统
        :part (s58x3 / 词
            :mod (s58x4 / 关键))
        :ARG1-of (s58x5 / 使用-01
            :ARG0 (s58x6 / 游戏
                :mod (s58x7 / 此))
            :aspect state))
    :ARG1 (s58a / and
        :op1 (s58x8 / 结合-02
            :ARG0 (s58x12 / 玩家)
            :ARG1 (s58x9 / 词
                :mod (s58x10 / 关键)
                :mod (s58x11 / 相关))
            :ARG2 (s58x13 / 词
                :mod (s58x14 / 关键)
                :mod (s58x15 / 新)
                :quant 1
                :unit (s58x16 / 个))
            :aspect performance
            :modal-predicate s58x)
        :op2 (s58x18 / 检查-01
            :ARG0 s58x12
            :ARG1 (s58x19 / 词
                :mod (s58x20 / 关键)
                :ARG1-of (s58x22 / 得-01
                    :ARG0 s58x12
                    :aspect performance))
            :aspect performance))
    :aspect state)

# ::snt 59
# sentence level graph:
(s59x / 包含-01
    :ARG0 (s59x15 / 游戏
        :mod (s59x16 / 此))
    :ARG1 (s59x4 / 调查
        :ARG1-of (s59i2 / identity-91
            :ARG2 (s59a2 / and
                :op1 (s59x5 / 调查
                    :instrument (s59x6 / 俯视图))
                :op2 (s59x7 / 调查
                    :mod (s59x8 / 3d))
                :op3 (s59x9 / 调查
                    :instrument (s59x10 / 笔记)))
            :mod (s59x11 / 分别)
            :aspect state)
        :manner (s59x12 / 形式
            :unit (s59x13 / 种)
            :quant 3)
        :ARG0-of (s59x14 / 特殊-01
            :aspect state))
    :aspect state
    :mod (s59x3 / 还)
    :ARG1-of (s59s / subtract-91
        :ARG2 (s59t / thing
            :refer-number singular
            :refer-person 3rd)))

# ::snt 60
# sentence level graph:
(s60i2 / identity-91
    :ARG1 (s60x / 调查
        :instrument (s60x2 / 俯视图))
    :ARG2 (s60x3 / 调查-01
        :ARG1 (s60x5 / 地
            :ARG1-of (s60x6 / 所在-01
                :ARG0 (s60a / and
                    :op1 (s60x7 / 人
                        :ARG0-of (s60x9 / 不同-01
                            :aspect state))
                    :op2 (s60x8 / 物
                        :ARG0-of s60x9))
                :temporal (s60x10 / 发生-01
                    :ARG0 (s60x11 / 凶案)
                    :aspect performance)
                :aspect state))
        :instrument (s60x4 / 俯视图)
        :aspect endeavor)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i2 / identity-91
    :ARG1 (s61x / 调查
        :mod (s61x2 / 3d))
    :ARG2 (s61h / have-reason-91
        :ARG1 (s61x3 / 让-02
            :ARG1 (s61x8 / 检查-01
                :ARG0 (s61x9 / 玩家)
                :ARG1 (s61x10 / 部分
                    :mod (s61x11 / 每个)
                    :part (s61x12 / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61x4 / 显示-01
            :ARG1 (s61x7 / 证物)
            :manner (s61x5 / 形式
                :mod (s61x6 / 立体))
            :aspect performance))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i2 / identity-91
    :ARG1 (s62x / 调查
        :instrument (s62x2 / 笔记))
    :ARG2 (s62a / and
        :op1 (s62x3 / 检查-01
            :ARG1 (s62x5 / 物品)
            :aspect performance)
        :op2 (s62x4 / 填写-01
            :ARG1 (s62x6 / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63x / 进入-01
    :ARG0 (s63x2 / 游戏)
    :ARG1 (s63x3 / 阶段
        :temporal-of (s63x4 / 解决-01
            :aspect process))
    :temporal (s63x5 / 后
        :op1 (s63x6 / 使用-01
            :ARG0 (s63x7 / 玩家)
            :ARG1 (s63x8 / 指令
                :ARG0-of (s63x9 / 特别-01
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64x / 分为-01
    :ARG1 (s64x2 / 阶段
        :temporal-of (s64x4 / 解决-01
            :aspect process))
    :ARG2 (s64x3 / 部分
        :quant 2
        :ARG1-of (s64i2 / identity-91
            :ARG2 (s64a / and
                :op1 (s64x9 / 组织-01
                    :ARG1 (s64x10 / 概念图)
                    :aspect performance)
                :op2 (s64x6 / 对峙-01
                    :ARG0 (s64a2 / and
                        :op1 (s64i3 / implicit-argument)
                        :op2 (s64x5 / 犯人))
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65x / 需要-02
    :ARG0 (s65x2 / 玩家)
    :ARG1 (s65x3 / 放置-01
        :ARG1 (s65x6 / 词
            :mod (s65x7 / 关键)
            :mod (s65x8 / 不同))
        :place (s65x9 / 位置
            :mod (s65x10 / 不同)
            :part (s65x11 / 概念图))
        :aspect performance)
    :temporal (s65x4 / 组织-02
        :ARG0 s65x2
        :ARG1 (s65x5 / 概念图)
        :aspect performance)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66x / 需要-02
    :ARG0 (s66x2 / 玩家)
    :ARG2 (s66x3 / 出示-01
        :ARG0 s66x2
        :ARG1 (s66x6 / 证物
            :mod (s66x7 / 不同))
        :purpose (s66x8 / 反驳-01
            :ARG0 s66x2
            :ARG1 (s66x9 / 自辩
                :ARG1-of (s66i2 / implicit-argument))
            :aspect performance)
        :aspect performance)
    :topic (s66x4 / 对峙-01
        :ARG0 (s66a / and
            :op1 s66x2
            :op2 (s66x10 / 玩家))
        :aspect performance)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67x / 扣减-00
    :ARG1 (s67x2 / 生命条
        :possessor s67x4)
    :temporal (s67x3 / 出示-01
        :ARG0 (s67x4 / 玩家)
        :ARG1 (s67x5 / 关键词
            :mod (s67x6 / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68x / 结束-01
        :ARG1 (s68x2 / 游戏)
        :aspect performance)
    :ARG2 (s68x3 / 下跌-02
        :ARG0 (s68x4 / 生命条)
        :ARG1 (s68e / energy-quantity
            :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69x / 附设-01
    :ARG0 (s69x2 / 游戏
        :mod (s69x4 / 此))
    :ARG1 (s69x3 / 游戏
        :quant (s69x6 / 不少)
        :mod (s69x7 / 小)
        :ARG0-of (s69x8 / 包括-01
            :ARG1 (s69a / and
                :op1 (s69x9 / 游戏
                    :topic (s69x13 / 足球))
                :op2 (s69x10 / 游戏
                    :topic (s69x14 / 滑板))
                :op3 (s69x11 / 游戏
                    :topic (s69x15 / 拆除-01
                        :ARG1 (s69x16 / 炸弹
                            :mod (s69x17 / 定时))
                        :aspect process))
                :op4 (s69x12 / 游戏
                    :topic (s69x18 / 解除-01
                        :ARG1 (s69x19 / 锁)
                        :aspect process)))
            :aspect state))
    :mod (s69x5 / 亦)
    :aspect state)

# ::snt 70
# sentence level graph:
(s70i2 / identity-91
    :ARG1 (s70x / 游戏
        :topic (s70x3 / 足球))
    :ARG2 (s70x2 / 控制-01
        :ARG1 (s70i3 / individual-person
            :name (s70n / name
                :op1 "柯南")
            :ARG0-of (s70x4 / 踢-01
                :ARG1 (s70x5 / 足球)
                :goal (s70x6 / 上
                    :op1 (s70x7 / 标靶))
                :aspect performance))
        :purpose (s70x8 / 得分-00
            :ARG0 s70i3
            :aspect performance)
        :temporal (s70x9 / 内
            :op1 (s70x10 / 时间
                :mod (s70x11 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i2 / identity-91
    :ARG1 (s71x / 游戏
        :topic (s71x2 / 滑板))
    :ARG2 (s71x3 / 控制-01
        :ARG1 (s71i3 / individual-person
            :name (s71n / name
                :op1 "柯南")
            :ARG0-of (s71x4 / 避过-01
                :ARG1 (s71x6 / 障碍物)
                :aspect performance)
            :ARG0-of (s71x5 / 到达-01
                :ARG0 s71i3
                :ARG1 (s71x8 / 终点)
                :temporal (s71x7 / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i2 / identity-91
    :ARG1 (s72x6 / 游戏
        :topic (s72x7 / 拆除-01
            :ARG1 (s72x8 / 炸弹
                :mod (s72x9 / 定时))
            :aspect process))
    :ARG2 (s72x / 拆除-01
        :ARG1 (s72x2 / 炸弹)
        :temporal (s72x3 / 内
            :op1 (s72x4 / 时间
                :mod (s72x5 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i2 / identity-91
    :ARG1 (s73x / 游戏
        :topic (s73x2 / 解除-01
            :ARG1 (s73x3 / 锁)
            :aspect process))
    :ARG2 (s73x4 / 重组-01
        :ARG1 (s73x9 / 轨道)
        :cause-of (s73c / consecutive
            :op1 (s73x5 / 通过-02
                :ARG0 (s73x10 / 球)
                :ARG1 (s73x11 / 轨道)
                :aspect performance)
            :op2 (s73x6 / 到达-01
                :ARG0 s73x10
                :ARG1 (s73x12 / 终点)
                :aspect performance))
        :purpose (s73x7 / 解除-01
            :ARG1 (s73x8 / 锁)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74x / 宣布-01
        :ARG0 (s74c / company
            :name (s74n / name
                :op1 "NAMCO"
                :op2 "BANDAI"
                :op3 "Games"
                :op4 "Inc"
                :op5 "."))
        :ARG1 (s74i2 / identity-91
            :ARG1 (s74x7 / 游戏
                :mod (s74x8 / 此))
            :ARG2 (s74x9 / 游戏
                :topic (s74x10 / 解谜)
                :topic (s74x11 / 冒险)
                :quant 1
                :unit (s74x12 / 个)
                :medium (s74p / product
                    :name (s74n3 / name
                        :op1 "任天堂"
                        :op2 "DS")))
            :aspect state)
        :aspect performance
        :temporal (s74d / date-entity
            :year 2008
            :month 11
            :day 28))
    :op2 (s74x2 / 表示-01
        :ARG0 s74c
        :ARG1 (s74a2 / and
            :op1 (s74x13 / 发布-01
                :ARG1 (s74s / s74i2)
                :temporal (s74d2 / date-entity
                    :year 2009
                    :month 2
                    :day 5)
                :aspect performance)
            :op2 (s74i3 / identity-91
                :ARG1 (s74x14 / 价格
                    :possessor s74s)
                :ARG2 (s74m / monetary-quantity
                    :value 5040
                    :unit (s74x15 / 円)
                    :ARG2-of (s74i4 / include-91
                        :ARG1 (s74x16 / 税)))
                :aspect state))
        :aspect performance)
    :place (s74x3 / 招待会
        :unit (s74x4 / 个)
        :quant 1
        :mod (s74x5 / 新闻
            :mod (s74x6 / 游戏))))

# ::snt 75
# sentence level graph:
(s75i2 / identity-91
    :ARG1 (s75x / 游戏
        :mod (s75x3 / 此))
    :ARG2 (s75x2 / 游戏
        :place-of (s75x4 / 合作-01
            :ARG0 (s75a / and
                :op1 (s75i6 / individual-person
                    :name (s75n3 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s75i5 / individual-person
                    :name (s75n2 / name
                        :op1 "金田一"))
                :ARG1-of (s75i4 / identity-91
                    :ARG2 (s75x6 / 名侦探
                        :part (s75x7 / 界
                            :mod (s75x8 / 漫画
                                :mod (s75x9 / 推理-01
                                    :aspect process)))
                        :mod (s75x10 / 大)
                        :quant 2)
                    :aspect state))
            :aspect performance
            :ord (s75o / ordinal-entity
                :value 1)
            :place (s75x5 / 游戏
                :medium (s75p / product
                    :name (s75n / name
                        :op1 "NDS")))))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i2 / identity-91
    :ARG1 (s76x / 游戏
        :mod (s76x2 / 此))
    :ARG2 (s76x3 / 游戏
        :mod (s76x4 / 纪念-01
            :ARG1 (s76x5 / 周年
                :age 50
                :duration-of (s76b / before
                    :op1 (s76x6 / 创刊-01
                        :ARG0 (s76a / and
                            :op1 (s76m / magazine
                                :name (s76n / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Sunday"))
                            :op2 (s76m2 / magazine
                                :name (s76n2 / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Magazine")))
                        :aspect performance)))
            :aspect process))
    :aspect state
    :mod (s76x7 / 亦))

# ::snt 77
# sentence level graph:
(s77x / 不错-01
    :ARG0 (s77x2 / 销量
        :mod (s77x3 / 游戏
            :mod (s77x4 / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78x / 售出-01
        :ARG1 (s78x2 / 游戏
            :unit (s78x3 / 套)
            :quant 24470)
        :mod (s78x4 / 共)
        :temporal (s78x12 / 星期
            :quant 1
            :unit (s78x13 / 个)
            :duration-of (s78x14 / 后
                :op1 (s78x15 / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i2 / identity-91
        :ARG1 (s78x5 / 游戏
            :mod (s78x6 / 此))
        :ARG2 (s78x7 / 游戏
            :mod-of (s78x8 / 销量
                :ARG1-of (s78h2 / have-degree-91
                    :ARG2 (s78x9 / 高)
                    :ARG3 (s78o / ordinal-entity
                        :value 6))
                :temporal s78x12))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79x / 下降-02
        :ARG0 (s79x2 / 销量
            :mod (s79t / thing
                :refer-number singular
                :refer-person 3rd))
        :ARG1 (s79x3 / 游戏
            :quant 13753
            :unit (s79x4 / 套))
        :temporal (s79x6 / 星期
            :quant 1
            :unit (s79x7 / 个)
            :ARG1-of (s79x8 / 接着-01
                :aspect state))
        :aspect state)
    :op2 (s79x5 / 排行-01
        :ARG0 s79x2
        :ARG1 (s79o / ordinal-entity
            :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80x / 售出-01
        :ARG1 (s80x2 / 游戏
            :quant 19973
            :unit (s80x3 / 套))
        :mod (s80x4 / 共)
        :temporal (s80x8 / 星期
            :ord (s80o2 / ordinal-entity
                :value 2)
            :temporal (s80d / date-entity
                :year 2009
                :month 2))
        :aspect performance)
    :op2 (s80i2 / identity-91
        :ARG1 (s80x5 / 游戏
            :mod (s80x6 / 此))
        :ARG2 (s80x7 / 游戏
            :mod-of (s80x9 / 销量
                :ARG1-of (s80h / have-degree-91
                    :ARG2 (s80x10 / 高)
                    :ARG3 (s80o / ordinal-entity
                        :value 6))))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81x / 售出-01
    :ARG1 (s81x2 / 游戏
        :quant 73939
        :unit (s81x3 / 套))
    :place (s81c / country
        :name (s81n / name
            :op1 "日本"))
    :mod (s81x4 / 已)
    :temporal (s81x5 / 截至
        :op1 (s81d / date-entity
            :year 2009
            :month 12
            :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82x / 售出-01
    :ARG1 (s82x2 / 逾-01
        :ARG1 (s82x3 / 游戏
            :quant 80000
            :unit (s82x4 / 套))
        :aspect state)
    :place (s82c / country
        :name (s82n / name
            :op1 "日本"))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1d2 :overlap s1x4)
        (s1x4 :overlap s1i2)
        (s1x4 :before s1x3)
        (document-creation-time :before s1d2)
        (document-creation-time :overlap s2x)
        (s2x :overlap s2x7)
        (document-creation-time :before s3x)
        (s3x :overlap s3x2)
        (s3x :after s4x)
        (s4x :after s4x2)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x4)
        (s4x4 :before s4x6)
        (s4x4 :overlap s5x5)
        (s5x5 :contained s5x)
        (s3x2 :overlap s6x3)
        (s6x3 :contained s6x)
        (s6x :overlap s6x5)
        (s6x5 :overlap s6i2)
        (s6i2 :overlap s6x9)
        (s6i2 :before s6x12)
        (s6x :after s7x)
        (s7x :overlap s7i2)
        (s7i2 :overlap s7x6)
        (document-creation-time :before s8x)
        (s8x :before s8x2)
        (s8x :overlap s8x3)
        (s8x :after s9x)
        (s9x :overlap s9h)
        (s9h :overlap s9x4)
        (s9x4 :overlap s9x7)
        (s9x :overlap s9x8)
        (s9x :after s10x)
        (s10x :before s10x7)
        (s10x :after s11x)
        (s11x :after s11x2)
        (s11x2 :overlap s11i2)
        (s11x2 :after s12x)
        (s12x :overlap s12i3)
        (s12i3 :overlap s12x3)
        (s12x :before s12x5)
        (s12x :after s13x)
        (s12x :overlap s14x5)
        (s14x :overlap s14x5)
        (s14x :overlap s14x6)
        (s14x :after s15x)
        (s15x :after s16x)
        (s16x :after s16x4)
        (s16x :before s16x9)
        (s16x :after s17x)
        (s17x6 :contained s17x)
        (s17x6 :overlap s17x9)
        (s17x :after s18x)
        (s18x :overlap s18e)
        (s18x :before s18x6)
        (s18x :after s19x)
        (s19x :overlap s19e)
        (s19e :overlap s19i3)
        (s19i3 :before s19x6)
        (s19i3 :overlap s19i4)
        (s19i4 :before s19x11)
        (s19x :after s20x)
        (s20x :before s20x5)
        (s20x :overlap s20i3)
        (s20i3 :overlap s20x8)
        (s20x :after s20x2)
        (s20x2 :before s20x13)
        (s14x5 :overlap s21x12)
        (s21x :overlap s21x4)
        (s21x4 :overlap s21x5)
        (s21x5 :before s21x10)
        (s21x :before s21x12)
        (s21x :overlap s21x2)
        (s21x2 :before s21x17)
        (s21x17 :overlap s21x20)
        (s21x2 :overlap s21x22)
        (s21x2 :after s22x)
        (s22x :overlap s22i5)
        (s22x :overlap s22x5)
        (s22x :after s22x2)
        (document-creation-time :before s23x)
        (s23x :overlap s23x3)
        (s23x3 :overlap s23x5)
        (s23x :overlap s23x6)
        (s23x :after s24x)
        (s24x :overlap s24x5)
        (s24x :overlap s24x8)
        (s24x :after s25x)
        (s25x :overlap s25i4)
        (s25x :overlap s25i2)
        (s25i2 :before s25x6)
        (s25i2 :before s25x9)
        (s25x :after s26x)
        (s26x :overlap s26x2)
        (s22x :after s27x)
        (s27x :before s27x4)
        (s27x :after s28x)
        (s28x :before s28x6)
        (s28x6 :after s29x)
        (s29x :after s29x2)
        (s29x2 :before s29x9)
        (s29x :after s30x)
        (s30x :after s31x)
        (s31x :after s32x)
        (s32x :after s32x2)
        (s32x2 :after s33x)
        (document-creation-time :overlap s34e)
        (document-creation-time :before s35x)
        (s35x :overlap s35i3)
        (s35x :overlap s35x5)
        (s35x :after s36x)
        (s36x :after s36x2)
        (s36x :after s37x)
        (s37x :before s37x3)
        (s37x :after s38x)
        (s38x :overlap s39x)
        (s39x :overlap s39x3)
        (s39x :overlap s39x5)
        (s39x5 :overlap s39i3)
        (s39x5 :overlap s39i2)
        (s39x5 :overlap s39x8)
        (s39x5 :after s40x)
        (document-creation-time :before s41x)
        (s41x :overlap s41i3)
        (s41x :after s42x)
        (s42x :after s42x2)
        (s42x :after s43x)
        (s43x :before s43x2)
        (s43x :after s44x)
        (s44x :overlap s45x)
        (s45x :overlap s45x2)
        (s45x :overlap s45x5)
        (s45x5 :overlap s45i2)
        (s45x5 :overlap s45i4)
        (s45i4 :overlap s45x10)
        (s45x5 :after s46x)
        (s46x :after s47x)
        (s47x :overlap s47x2)
        (document-creation-time :before s48x)
        (s48x :before s48x7)
        (s48x7 :after s48x5)
        (s48x5 :overlap s48x16)
        (s48x5 :overlap s48x15)
        (s48x5 :after s48x4)
        (s48x4 :after s48x19)
        (document-creation-time :before s49x5)
        (s49x5 :after s49x)
        (s49x :overlap s49x7)
        (s49x :overlap s49x10)
        (document-creation-time :overlap s50x)
        (s50x :overlap s50x2)
        (s50x2 :overlap s51x)
        (document-creation-time :overlap s52x)
        (s52x :overlap s52x3)
        (s52x :overlap s52x4)
        (s52x :overlap s52x20)
        (document-creation-time :overlap s53x)
        (s53x :overlap s53x5)
        (s53x :overlap s53x6)
        (document-creation-time :overlap s54x)
        (s54x :overlap s54x5)
        (document-creation-time :overlap s55x)
        (s55x :overlap s55x4)
        (s55x4 :overlap s55x7)
        (s55x4 :overlap s55x9)
        (document-creation-time :overlap s56x)
        (s56x :overlap s56x4)
        (s56x4 :before s56x10)
        (s57i2 :overlap s57x5)
        (s57x5 :overlap s57x7)
        (s57i2 :overlap s57x4)
        (s57x4 :overlap s57x10)
        (document-creation-time :overlap s57i2)
        (document-creation-time :overlap s58x)
        (s58x :overlap s58x5)
        (s58x :overlap s58x8)
        (s58x18 :before s58x22)
        (document-creation-time :overlap s59x)
        (s59x :overlap s59x14)
        (document-creation-time :overlap s60x3)
        (s60x3 :overlap s60x6)
        (s60x6 :overlap s60x9)
        (s60x3 :before s60x10)
        (document-creation-time :overlap s61x3)
        (s61x8 :overlap s61x4)
        (document-creation-time :overlap s62x3)
        (s62x3 :overlap s62x4)
        (document-creation-time :overlap s63x)
        (s63x :before s63x6)
        (s63x6 :overlap s63x9)
        (document-creation-time :overlap s64x)
        (s64x :overlap s64x9)
        (s64x :overlap s64x6)
        (document-creation-time :overlap s65x)
        (s65x :overlap s65x3)
        (s65x :overlap s65x4)
        (document-creation-time :overlap s66x)
        (s66x :overlap s66x3)
        (s66x3 :overlap s66x8)
        (s66x :overlap s66x4)
        (document-creation-time :overlap s67x)
        (s67x :before s67x3)
        (document-creation-time :overlap s68x3)
        (s68x :before s68x3)
        (document-creation-time :overlap s69x)
        (s69x :overlap s69x8)
        (document-creation-time :overlap s70i2)
        (s70i2 :overlap s70x4)
        (s70x4 :after s70x8)
        (document-creation-time :overlap s71i2)
        (s71i2 :overlap s71x3)
        (s71x3 :overlap s71x4)
        (s71x4 :overlap s71x5)
        (document-creation-time :overlap s72i2)
        (s72i2 :overlap s72x)
        (document-creation-time :overlap s73i2)
        (s73i2 :overlap s73x4)
        (s73x4 :overlap s73x5)
        (s73x4 :overlap s73x6)
        (s73x4 :after s73x7)
        (s74d :overlap s74x)
        (s74x2 :overlap s74x)
        (s74d2 :overlap s74x13)
        (s74x13 :overlap s74i3)
        (document-creation-time :before s74d)
        (document-creation-time :before s74d2)
        (document-creation-time :overlap s75i2)
        (s75i2 :overlap s75x4)
        (document-creation-time :overlap s76i2)
        (s76i2 :overlap s76x4)
        (s76x4 :before s76x6)
        (document-creation-time :overlap s77x)
        (s74x13 :after s78x)
        (s78x :before s78x15)
        (s78x :overlap s78i2)
        (s79x :before s78x15)
        (s79x :overlap s79x8)
        (s79x :overlap s79x5)
        (s80x8 :overlap s80x)
        (s80x :overlap s80i2)
        (s81x :overlap s81x5))
    :modal ((root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (s3x8 :full-affirmative s3x)
        (s3x :unspecified s3x2)
        (author :full-affirmative s3x8)
        (root :modal author)
        (author :full-affirmative s4p)
        (author :full-affirmative s4p)
        (s4p :full-affirmative s4x3)
        (s4x3 :unspecified s4x4)
        (s4p :full-affirmative s4x2)
        (s4x2 :unspecified s4x3)
        (author :full-affirmative s4p)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9h)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x8)
        (root :modal author)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11i4)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12i6)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x)
        (root :modal author)
        (author :full-affirmative s13i4)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x9)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18e)
        (root :modal author)
        (author :full-affirmative s19x6)
        (author :full-affirmative s19i3)
        (author :full-affirmative s19x11)
        (author :full-affirmative s19i4)
        (author :full-affirmative s19x)
        (author :full-affirmative s19e)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x8)
        (author :full-affirmative s20i3)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x13)
        (author :full-affirmative s20x2)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21i3)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x14)
        (author :full-affirmative s21i4)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x20)
        (author :full-affirmative s21i7)
        (author :full-affirmative s21x17)
        (author :full-affirmative s21x22)
        (author :full-affirmative s21i8)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22i5)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i5)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24i7)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25i4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x6)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25i8)
        (author :full-affirmative s25i2)
        (root :modal author)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x2)
        (root :modal author)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31i3)
        (author :full-affirmative s31x)
        (root :modal author)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34i2)
        (author :full-affirmative s34e)
        (root :modal author)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35i3)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x2)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x)
        (root :modal author)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39x)
        (author :full-affirmative s39i3)
        (author :full-affirmative s39x5)
        (author :full-affirmative s39x8)
        (author :full-affirmative s39i6)
        (author :full-affirmative s39i2)
        (root :modal author)
        (author :full-affirmative s40x)
        (root :modal author)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x)
        (author :full-affirmative s42x2)
        (root :modal author)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (root :modal author)
        (author :full-affirmative s44x)
        (root :modal author)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x)
        (author :full-affirmative s45i2)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45i6)
        (author :full-affirmative s45i4)
        (root :modal author)
        (author :full-affirmative s46x)
        (root :modal author)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x16)
        (author :full-affirmative s48x15)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x19)
        (author :full-affirmative s48i2)
        (author :full-affirmative s48x)
        (root :modal author)
        (author :full-affirmative s49x5)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x10)
        (author :full-affirmative s49i7)
        (author :full-affirmative s49x)
        (root :modal author)
        (author :full-affirmative s50x)
        (author :full-affirmative s50i2)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x)
        (root :modal author)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x3)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x4)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (root :modal author)
        (author :full-affirmative s53x2)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x5)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x6)
        (author :neutral-affirmative s53x2)
        (root :modal author)
        (author :full-affirmative s54x2)
        (s54x2 :full-affirmative s54x)
        (s54x :unspecified s54x5)
        (author :neutral-affirmative s54x2)
        (root :modal author)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (s55x2 :full-affirmative s55x)
        (s55x :unspecified s55x4)
        (author :neutral-affirmative s55x2)
        (root :modal author)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (s56x2 :full-affirmative s56x)
        (s56x :unspecified s56x4)
        (author :neutral-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57a2)
        (s57a2 :full-affirmative s57x5)
        (s57x5 :unspecified s57x6)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (root :modal author)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58x2)
        (author :neutral-affirmative s58x2)
        (s58x2 :full-affirmative s58x)
        (s58x :unspecified s58x8)
        (author :neutral-affirmative s58x2)
        (root :modal author)
        (author :full-affirmative s59i2)
        (author :full-affirmative s59x12)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x14)
        (root :modal author)
        (author :full-affirmative s60x9)
        (author :full-affirmative s60x10)
        (author :full-affirmative s60x6)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60i2)
        (root :modal author)
        (s61x9 :full-affirmative s61x3)
        (s61x3 :unspecified s61x8)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (root :modal author)
        (author :full-affirmative s62x3)
        (author :full-affirmative s62x4)
        (author :full-affirmative s62i2)
        (root :modal author)
        (author :full-affirmative s63x4)
        (author :full-affirmative s63x9)
        (author :full-affirmative s63x6)
        (author :full-affirmative s63x)
        (root :modal author)
        (author :full-affirmative s64x4)
        (author :full-affirmative s64x9)
        (author :full-affirmative s64x6)
        (author :full-affirmative s64i2)
        (author :full-affirmative s64x)
        (root :modal author)
        (s65x2 :full-affirmative s65x)
        (s65x :unspecified s65x3)
        (author :full-affirmative s65x2)
        (author :full-affirmative s65x2)
        (root :modal author)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x8)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x3)
        (author :full-affirmative s66x2)
        (author :full-affirmative s66x2)
        (root :modal author)
        (author :full-affirmative s67x3)
        (author :full-affirmative s67x)
        (root :modal author)
        (s68x4 :full-affirmative s68h)
        (s68h :unspecified s68x)
        (author :full-affirmative s68x4)
        (root :modal author)
        (author :full-affirmative s69x15)
        (author :full-affirmative s69x18)
        (author :full-affirmative s69x8)
        (author :full-affirmative s69x)
        (root :modal author)
        (s70i3 :full-affirmative s70x2)
        (s70x2 :unspecified s70x4)
        (s70i3 :full-affirmative s70x4)
        (s70x4 :unspecified s70x8)
        (author :full-affirmative s70i3)
        (author :full-affirmative s70i3)
        (root :modal author)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x4)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x5)
        (author :full-affirmative s71i3)
        (author :full-affirmative s71i3)
        (root :modal author)
        (author :full-affirmative s72x7)
        (author :full-affirmative s72x)
        (author :full-affirmative s72i2)
        (root :modal author)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (s73x10 :full-affirmative s73x4)
        (s73x4 :unspecified s73x7)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (root :modal author)
        (author :full-affirmative s74i2)
        (author :full-affirmative s74x)
        (author :full-affirmative s74x13)
        (author :full-affirmative s74i3)
        (author :full-affirmative s74x2)
        (root :modal author)
        (author :full-affirmative s75x9)
        (author :full-affirmative s75i6)
        (author :full-affirmative s75x4)
        (author :full-affirmative s75i2)
        (root :modal author)
        (author :full-affirmative s76x6)
        (author :full-affirmative s76x4)
        (author :full-affirmative s76i2)
        (root :modal author)
        (author :full-affirmative s77x)
        (root :modal author)
        (author :full-affirmative s78x15)
        (author :full-affirmative s78x)
        (author :full-affirmative s78i2)
        (root :modal author)
        (author :full-affirmative s79x8)
        (author :full-affirmative s79x)
        (author :full-affirmative s79x5)
        (root :modal author)
        (author :full-affirmative s80x)
        (author :full-affirmative s80i2)
        (root :modal author)
        (author :full-affirmative s81x)
        (root :modal author)
        (author :full-affirmative s82x2)
        (author :full-affirmative s82x))
    :coref ((s1g :same-entity s2x5)
        (s2i2 :same-entity s3i6)
        (s3x8 :same-entity s4p)
        (s2i3 :same-entity s4i2)
        (s4i2 :same-entity s5i5)
        (s4x4 :same-event s5x5)
        (s5i5 :same-entity s6i3)
        (s4p :same-entity s6p)
        (s3x2 :same-event s6x3)
        (s3i6 :same-entity s7i3)
        (s6i5 :same-entity s7i7)
        (s6i3 :same-entity s8i2)
        (s3i2 :same-entity s8i3)
        (s5i2 :same-entity s8i4)
        (s8x :same-event s8x3)
        (s8i2 :same-entity s9i2)
        (s8i3 :same-entity s9i4)
        (s4i3 :same-entity s9i3)
        (s9a :same-entity s10p)
        (s7i3 :same-entity s10i2)
        (s7i7 :same-entity s11i3)
        (s9i2 :same-entity s12i2)
        (s8i4 :same-entity s12i7)
        (s12i5 :same-entity s13i3)
        (s9i6 :same-entity s14i2)
        (s10i2 :same-entity s14i4)
        (s12i2 :same-entity s14i3)
        (s14i4 :same-entity s16i2)
        (s16x2 :same-entity s17x8)
        (s16i2 :same-entity s18i2)
        (s18i2 :same-entity s19i2)
        (s14x :same-event s19x6)
        (s19i2 :same-entity s20i2)
        (s19x10 :same-entity s20x4)
        (s19x9 :same-entity s20x12)
        (s14i3 :same-entity s21i2)
        (s11i3 :same-entity s21i5)
        (s14x5 :same-event s21x12)
        (s21x3 :same-entity s22x4)
        (s21i2 :same-entity s22i2)
        (s20i2 :same-entity s23i2)
        (s14i2 :same-entity s23i3)
        (s18x7 :same-event s23x7)
        (s23i2 :same-entity s25i3)
        (s24i4 :same-entity s25i6)
        (s25i7 :same-entity s26i2)
        (s25i6 :same-entity s26i3)
        (s24i6 :same-entity s26i4)
        (s22i2 :same-entity s27i3)
        (s13i2 :same-entity s27i2)
        (s22x :same-event s27x4)
        (s27i3 :same-entity s28i2)
        (s27x2 :same-entity s28x3)
        (s28i2 :same-entity s29i2)
        (s27i2 :same-entity s29i3)
        (s27i4 :same-entity s29i5)
        (s30p :subset-of s29x6)
        (s30p :subset-of s29i2)
        (s26i3 :same-entity s30i2)
        (s29i2 :same-entity s31i2)
        (s29i3 :same-entity s31i4)
        (s31i4 :same-entity s32i3)
        (s31i2 :same-entity s32i4)
        (s13i3 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s12i7 :same-entity s33i5)
        (s2x5 :same-entity s34x2)
        (s25i3 :same-entity s34i3)
        (s32i4 :same-entity s34i4)
        (s34x6 :same-entity s35x2)
        (s34i3 :same-entity s35i2)
        (s9i6 :same-entity s35i6)
        (s36p :subset-of s35i2)
        (s35i5 :same-entity s36i2)
        (s35x :same-event s36t)
        (s34i4 :same-entity s36i3)
        (s23x7 :same-entity s37x4)
        (s36p :same-entity s38p)
        (s39x2 :subset-of s36i3)
        (s39x2 :subset-of s35i2)
        (s32i3 :same-entity s39i5)
        (s35i2 :same-entity s40i2)
        (s26i2 :same-entity s40i3)
        (s36i3 :same-entity s41i2)
        (s34x7 :same-entity s41x2)
        (s36i2 :same-entity s41i4)
        (s41p :subset-of s41i2)
        (s41p :same-entity s42p)
        (s40i2 :same-entity s42i3)
        (s41x :same-event s42t)
        (s37i2 :same-entity s43i2)
        (s37x4 :same-event s43x3)
        (s42p :same-entity s44p)
        (s33i4 :same-entity s44i2)
        (s45x4 :subset-of s42i3)
        (s45x4 :subset-of s41i2)
        (s39i4 :same-entity s45i3)
        (s39i5 :same-entity s45i5)
        (s42i2 :same-entity s45i7)
        (s45i5 :same-entity s46i3)
        (s32i3 :same-entity s46i2)
        (s41i2 :same-entity s47i2)
        (s46i2 :same-entity s47i3)
        (s45x4 :same-entity s48x2)
        (s43x3 :same-event s48x8)
        (s45i7 :same-entity s48i3)
        (s36i2 :same-entity s48i4)
        (s46i3 :same-entity s48i7)
        (s47i3 :same-entity s49i3)
        (s48i3 :same-entity s49i4)
        (s48i7 :same-entity s49i6)
        (s48i4 :same-entity s49i5)
        (s48x8 :same-event s49x11)
        (s34x2 :same-entity s50x3)
        (s52x8 :same-entity s53x2)
        (s52x10 :same-entity s54x2)
        (s52x11 :same-entity s55x2)
        (s52x12 :same-entity s56x2)
        (s52x13 :same-entity s57x)
        (s50x3 :same-entity s58x6)
        (s58x6 :same-entity s59x15)
        (s58x2 :same-entity s59t)
        (s59x5 :same-entity s60x)
        (s59x7 :same-entity s61x)
        (s59x9 :same-entity s62x)
        (s57x :same-entity s63x8)
        (s63x3 :same-entity s64x2)
        (s64x9 :same-event s65x4)
        (s64x6 :same-event s66x4)
        (s59x15 :same-entity s69x2)
        (s69x9 :same-entity s70x)
        (s42i3 :same-entity s70i3)
        (s69x10 :same-entity s71x)
        (s70i3 :same-entity s71i3)
        (s69x11 :same-entity s72x6)
        (s69x12 :same-entity s73x)
        (s69x2 :same-entity s74x7)
        (s74x7 :same-entity s75x)
        (s71i3 :same-entity s75i4)
        (s47i2 :same-entity s75i5)
        (s75x :same-entity s76x)
        (s76x :same-entity s77x3)
        (s74x13 :same-event s78x15)
        (s76x :same-entity s78x5)
        (s78x5 :same-entity s79t)
        (s78x5 :same-entity s80x5)
        (s1c3 :same-entity s81c)
        (s81c :same-entity s82c)))

### Differences between run 1 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: identity-91; identity-91 :ARG1 game; identity-91 :ARG2 游戏; 游戏; 游戏 :quant 1; 游戏 :unit 款; 款; 开发-01 :ARG1 游戏; 发布-01 :ARG1 游戏; 游戏 :medium product; identity-91 :aspect state
  you have, the gold does not: 发布-01 :ARG1 game; game :medium product; 开发-01 :ARG1 game
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: 作为-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; name :op1 "金田一"; 作为-02 :ARG1 主角; 作为-02 :ARG2 章节; 章节 :part 游戏; 游戏; 游戏 :mod 此; 交替-01 :aspect performance
  you have, the gold does not: 作为-02 :ARG0 章节; game :part 章节; game; game :mod 此; 作为-02 :ARG1 and; and :op1 person; person; person :name name; and :op2 person; person; person :name name; name :op1 "金田一一"; 交替-01 :aspect habitual; 作为-02 :ARG2 主角
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: 来到-01 :ARG0 一行人; 一行人; include-91 :ARG2 一行人; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; and :op3 individual-person; individual-person ... (23 more)
  you have, the gold does not: 来到-01 :ARG0 person; person; person :refer-number plural; None :ARG2 person; None; None :ARG1 None; None; None :op1 person; person; person :name name; None :op2 person; person; person :name name; None :op3 person ... (19 more)
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: consecutive; consecutive :op1 遇上-01; 遇上-01 :ARG1 individual-person; individual-person; individual-person :name name; consecutive :op2 决定-01; 决定-01; 决定-01 :ARG0 person; 决定-01 :ARG1 协助-02; 协助-02; 协助-02 :ARG0 person; 协助-02 :ARG1 individual-person; 协助-02 :ARG2 寻找-01; 寻找-01 ... (22 more)
  you have, the gold does not: 遇上-01 :ARG1 person; person; person :name name
Sentence 5 (可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。)
  the gold has, you do not: 杀-01 :ARG1 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91 :ARG2 individual-person; individual-person; individual-person :name name; 同学 :temporal 中学; 寻找-01 :ARG1 individual-person; 寻找-01 :aspect activity
  you have, the gold does not: 杀-01 :ARG1 person; person; person :name name; have-rel-role-91 :ARG1 person; have-rel-role-91 :ARG2 person; person; person :name name; 同学 :mod 中学; 寻找-01 :ARG0 person; person; person :refer-number plural; 寻找-01 :ARG1 person; 寻找-01 :aspect performance
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: person :refer-person 3rd; 奇怪-01 :ARG0 事件; 奇怪-01; 奇怪-01 :aspect state; include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :ARG0 individual-person; individual-person; individual-person :name name; 描述-01 :aspect state ... (11 more)
  you have, the gold does not: 事件 :mod 奇怪; 奇怪; 包括-01 :ARG0 事件; 包括-01; 包括-01 :ARG1 None; None; None :op1 island; island; island :name name; 描述-01 :ARG1 island; 描述-01 :ARG0 person; person; person :name name; 描述-01 :aspect performance ... (7 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 找出-01 :ARG0 individual-person; individual-person; individual-person :name name; 找出-01 :ARG1 真凶; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 身份; 身份; 身份 :possessor identity-91; 真实-01 :ARG0 身份; 真实-01; 真实-01 :aspect state ... (7 more)
  you have, the gold does not: 找出-01 :ARG0 person; person; person :name name; 找出-01 :ARG1 person; person; person :name name; identity-91 :ARG1 person; identity-91 :ARG2 真凶; identity-91 :ARG1 person; identity-91 :ARG2 person; person; person :name name; have-rel-role-91 :ARG1 person; have-rel-role-91 :ARG2 person ... (2 more)
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 来到-01 :ARG0 individual-person; individual-person; individual-person :name name; 邀请-01 :ARG0 individual-person; individual-person; individual-person :name name; 邀请-01 :ARG1 individual-person; 邀请-01 :ARG2 来-01; 来-01; 来-01 :ARG0 individual-person; 来-01 :ARG1 island; 来-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: 来到-01 :ARG0 person; person; person :name name; 邀请-01 :ARG0 person; person; person :name name; 邀请-01 :ARG1 person; 来到-01 :aspect performance
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; 神隐-00 :ARG0 and; 发现-01 :ARG1 have-location-91; have-location-91; have-location-91 :ARG1 and; have-location-91 :ARG2 岛屿; 岛屿; 岛屿 :quant 1; 岛屿 :unit 个 ... (11 more)
  you have, the gold does not: and :op1 person; person; person :name name; and :op2 person; person; person :name name; 神隐-00 :ARG1 and; 发现-01 :ARG1 have-place-91; have-place-91; have-place-91 :ARG1 and; have-place-91 :ARG2 island; identity-91 :ARG1 island; identity-91; identity-91 :ARG2 island ... (3 more)
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-00 :ARG2 individual-person; individual-person; individual-person :name name; 通信-00 :instrument 徽章; 徽章 :mod 通信-01; 通信-01; 通信-01 :aspect process; 捡回-01 :ARG0 person; 通信-00 :aspect performance
  you have, the gold does not: 使用-01; 使用-01 :ARG0 person; 使用-01 :ARG1 徽章; 徽章 :mod 通信; 通信; 使用-01 :purpose 通信-00; 通信-00 :ARG2 person; person; person :name name; 通信-00 :aspect process; 使用-01 :aspect performance
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: consecutive; consecutive :op1 杀-01; 杀-01 :ARG1 男子; 男子; 男子 :quant 1; 男子 :unit 名; 杀-01 :place 图书馆; consecutive :op2 声称-01; 声称-01; 声称-01 :ARG0 人; 人; 人 :place 岛上; 岛上; 声称-01 :ARG1 identity-91 ... (26 more)
  you have, the gold does not: 杀-01 :ARG1 person; person; person :name name; name :op1 "一名"; name :op2 "男子"; person :quant 1; person :unit 名; 杀-01 :location 图书馆
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 identity-91; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; individual-person; 声称-01 :ARG0 individual-person; 声称-01 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 母亲 ... (13 more)
  you have, the gold does not: 发现-01 :ARG0 person; person; person :name name; 发现-01 :ARG1 为-02; 为-02; 为-02 :ARG1 真凶; 为-02 :ARG2 person; person; person :name name; 声称-01 :ARG1 person; 声称-01 :ARG0 person; 声称-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 person ... (11 more)
Sentence 13 (但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。)
  the gold has, you do not: 带走-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 领袖; 领袖; 领袖 :mod 矿工; identity-91 :aspect state; 带走-01 :ARG1 individual-person; individual-person; individual-person :name name; 带走-01 :temporal 随即
  you have, the gold does not: 带走-01 :ARG0 person; person; person :name name; person :mod 矿工; 领袖-00 :ARG1 person; 领袖-00; 带走-01 :ARG1 person; person; person :name name; 带走-01 :mod 随即
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 所在-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "柯南"; 所在-01 :aspect state; 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; individual-person; individual-person :name name; name ... (4 more)
  you have, the gold does not: 袭击-01 :mod 接连; 接连; 袭击-01 :temporal 解决-01; 解决-01; 解决-01 :ARG0 s14jj; 解决-01 :ARG1 s14c; 解决-01 :aspect performance
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 餐厅 :place 海上; 馆 :topic 数据; 数据 :mod 乡土; 炸毁-01 :quant 均
  you have, the gold does not: 餐厅 :mod 海上; 馆 :mod 乡土; 乡土 :mod 数据; 炸毁-01 :mod 均
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 矿坑 :quant 1; 矿坑 :unit 个; 个; 废弃-01 :ARG1 矿坑; 废弃-01; 废弃-01 :aspect state; 发现-01 :place 下; 下; 下 :op1 馆; 馆; 馆 :topic 资料 ... (3 more)
  you have, the gold does not: 发现-01 :ARG0 person; person; person :name name; 矿坑 :mod 废弃; 废弃; 发现-01 :location 资料馆; 资料馆; 资料馆 :mod 乡土; 炸毁-01 :ARG1 资料馆
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探 :mod 少年; 神隐-00 :temporal 当晚; 当晚; 神隐-00 :temporal 调查-01; 调查-01 :ARG0 团; 废弃-01 :ARG1 矿坑; 废弃-01; 废弃-01 :aspect performance; 调查-01 :aspect activity; 神隐-00 :mod 亦; 神隐-00 :aspect performance
  you have, the gold does not: 神隐-00 :ARG1 group; group; None :ARG2 group; None; None :ARG1 少年; 少年 :mod 侦探; group :temporal 调查-01; 矿坑 :mod 废弃; 废弃; group :mod 亦; group :aspect performance
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: and :op1 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 尸体; 尸体 :possessor and; and; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "箍"; name :op2 "山彻"; identity-91 :ARG1 individual-person; identity-91 ... (32 more)
  you have, the gold does not: 发现-01 :ARG0 person; person; person :name name; 发现-01 :ARG1 and; and :op1 person; person; person :name name; name :op1 "箍山"; name :op2 "彻"; 记者-00 :ARG1 person; 记者-00; and :op2 person; person; person :name name ... (4 more)
Sentence 19 (柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。)
  the gold has, you do not: 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 exist-91; exist-91 :ARG1 事件; 事件; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 袭击-01; 袭击-01 :instrument 炸弹; 袭击-01 :aspect performance; identity-91 :aspect state; 犯人 :unit 个; 个 ... (15 more)
  you have, the gold does not: 发现-01 :ARG0 person; person; person :name name; 发现-01 :ARG1 袭击-01; 袭击-01 :mod 炸弹; 事件-00 :ARG1 袭击-01; 事件-00; exist-91 :ARG1 袭击-01; exist-91 :ARG1 袭击-01
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: but-91; but-91 :ARG1 找出-01; 找出-01 :ARG0 individual-person; individual-person; individual-person :name name; 找出-01 :ARG1 者; 者; 抄袭-01 :ARG0 者; 抄袭-01; 抄袭-01 :aspect performance; identity-91 :ARG1 者; identity-91 :ARG2 individual-person; individual-person; individual-person :name name ... (35 more)
  you have, the gold does not: 找出-01 :ARG0 person; person; person :name name; 找出-01 :ARG1 person; person; person :name name; identity-91 :ARG1 person; identity-91 :ARG2 抄袭者; 抄袭者
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: and; and :op1 发现-01; 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 女孩; 女孩; 失忆-00 :ARG0 女孩; 失忆-00; 失忆-00 :reason 目睹-01; 目睹-01; 目睹-01 :ARG0 女孩; 目睹-01 :ARG1 事件 ... (79 more)
  you have, the gold does not: 解决-01 :ARG0 person; person; person :name name; 解决-01 :ARG1 杀人-00; 杀人-00
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: but-91; but-91 :ARG1 找出-01; 找出-01 :ARG0 individual-person; individual-person; individual-person :name name; 找出-01 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 真凶; 真凶; identity-91 :aspect state; 找出-01 :medium 证词 ... (12 more)
  you have, the gold does not: 找出-01 :ARG0 person; person; person :name name; 找出-01 :ARG1 person; person; person :name name
Sentence 23 (柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。)
  the gold has, you do not: 参加-01 :ARG0 individual-person; individual-person; individual-person :name name; 举办-01 :ARG0 者; 者; 掌权-01 :ARG0 者; 掌权-01; 掌权-01 :aspect state; 掌权-01 :place island; island; island :name name; name :op1 "夕闇岛"; 举办-01 :aspect performance; 调查-01 :ARG0 individual-person ... (1 more)
  you have, the gold does not: 参加-01 :ARG0 person; person; person :name name; 举办-01 :ARG0 person; person; person :name name; name :op1 "掌权者"; 调查-01 :ARG0 person; 调查-01 :aspect process
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: and :op1 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "土田"; name :op2 "文子"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 者 ... (31 more)
  you have, the gold does not: and :op1 person; person; person :name name; and :op2 person; person; person :name name; 杀-01 :location 宴会
Sentence 25 (柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。)
  the gold has, you do not: but-91; but-91 :ARG1 发现-01; 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; 真凶; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person ... (39 more)
  you have, the gold does not: 找出-01; 找出-01 :ARG0 person; person; person :name name; 找出-01 :ARG1 person; person; person :name name; 找出-01 :temporal 最终; 找出-01 :aspect performance
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 掳走-01 :ARG0 individual-person; individual-person; individual-person :name name; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; 逃走-01 :ARG0 individual-person; 逃走-01 :aspect activity
  you have, the gold does not: 掳走-01 :ARG0 person; person; person :name name; and :op1 person; person; person :name name; and :op2 person; person; person :name name; 逃走-01 :ARG0 person; 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  the gold has, you do not: 带到-01 :ARG0 individual-person; individual-person; individual-person :name name; 带到-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "金田一"; 公馆 :possessor individual-person; individual-person; individual-person :name name; name; name :op1 "三井"; name :op2 "镇长"; 带到-01 :temporal 后 ... (6 more)
  you have, the gold does not: 带到-01 :ARG0 person; person; person :name name; 带到-01 :ARG1 person; person; person :name name; name :op1 "浅见"; name :op2 "京太郎"; 公馆 :mod 镇长; 镇长; 镇长 :ARG1-of? None; 带到-01 :temporal 侦破-01; 侦破-01 :ARG0 金田一; 金田一 ... (3 more)
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91 :ARG2 包围-01; 包围-01 :ARG0 矿工; 矿工; 包围-01 :temporal 后; 后; 后 :op1 进入-01; 进入-01; 进入-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "金田一"; 进入-01 :ARG1 公馆; 进入-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 包围-01; 包围-01 :ARG0 person; person; person :name name; name :op1 "矿工"
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; consecutive :op2 声称-01; 声称-01; 声称-01 :ARG0 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; and; and :op1 individual-person ... (23 more)
  you have, the gold does not: 发现-01 :ARG0 person; person; person :name name
Sentence 30 (他们 亦 发现 了 土田 文子 。)
  the gold has, you do not: 发现-01 :ARG1 individual-person; individual-person; individual-person :name name
  you have, the gold does not: 发现-01 :ARG1 person; person; person :name name
Sentence 31 (金田一 最后 揭露 真凶 为 日冲 龙平 。)
  the gold has, you do not: 揭露-01 :ARG0 individual-person; individual-person; individual-person :name name; 揭露-01 :ARG1 identity-91; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; identity-91 :aspect state; 揭露-01 :aspect state
  you have, the gold does not: 揭露-01 :ARG0 person; person; person :name name; 揭露-01 :ARG1 person; person; person :name name; identity-91 :ARG1 person; identity-91 :ARG2 真凶; 揭露-01 :aspect performance
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: consecutive; consecutive :op1 困-01; 困-01 :ARG0 individual-person; individual-person; individual-person :name name; 困-01 :ARG1 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name ... (19 more)
  you have, the gold does not: 困-01 :ARG0 person; person; person :name name; 困-01 :ARG1 group; group; group :refer-number plural; None :ARG2 group; None; None :ARG1 person; person; person :name name; 困-01 :ARG2 小屋; 困-01 :mod 随即; 困-01 :aspect performance
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: 表明-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "美鹤"; 表明-01 :ARG1 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person; individual-person :name name ... (6 more)
  you have, the gold does not: 表明-01 :ARG0 person; person; person :name name; 表明-01 :ARG1 person; person; person :name name; name :op2 "美悠"; identity-91 :ARG1 person; identity-91 :ARG2 姊姊; 姊姊 :mod 美佐; 美佐; 表明-01 :aspect performance
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: exist-91; exist-91 :ARG1 游戏; exist-91 :ARG2 结局; 结局 :unit 个; 个; identity-91 :ARG1 结局; identity-91; identity-91 :ARG2 and; and :op1 结局; 结局; 结局 :topic individual-person; individual-person; individual-person :name name; and :op2 结局 ... (8 more)
  you have, the gold does not: 有-03; 有-03 :ARG1 游戏; 游戏 :part 结局; 分别-00 :ARG1 结局; 分别-00; 有-03 :ARG2 and; and :op1 ending; ending; ending :name name; name :op2 "结局"; and :op2 ending; ending; ending :name name; name :op2 "结局" ... (1 more)
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  the gold has, you do not: 知道-01 :ARG0 individual-person; individual-person; individual-person :name name; 所谓-01 :ARG1 island; 所谓-01; 所谓-01 :aspect state; identity-91 :aspect state; 知道-01 :topic 结局; 结局; 结局 :topic individual-person; 知道-01 :aspect state
  you have, the gold does not: 知道-01 :ARG0 person; person; person :name name; 知道-01 :temporal 在-01; 在-01; 在-01 :ARG1 结局-01; 结局-01; 结局-01 :ARG0 person; 知道-01 :aspect performance
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and; and :op1 来到-01; 来到-01 :reason thing; thing; thing :refer-number singular; thing :refer-person 3rd; and :op2 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; individual-person; individual-person :name name; name ... (4 more)
  you have, the gold does not: 来到-01 :reason 因此; 因此; 来到-01 :purpose 连手-00; 连手-00; 连手-00 :ARG0 person; 连手-00 :ARG2 破案-01; 破案-01 :ARG0 person; 破案-01 :aspect process
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: 杀掉-01 :ARG1 individual-person; individual-person; individual-person :name name; 杀掉-01 :instrument 炸弹; 炸弹; 说出-01 :ARG0 individual-person
  you have, the gold does not: 杀掉-01 :ARG0 person; person; person :name name; name :op1 "炸弹"; 杀掉-01 :ARG1 person; person; person :name name; name; 说出-01 :ARG0 person; 杀掉-01 :mod 却; 却
Sentence 38 (他们 还 在 地下 矿坑 发现 大量 炸弹 。)
  the gold has, you do not: 发现-01 :place 矿坑; 矿坑 :place 地下
  you have, the gold does not: 炸弹 :location 矿坑; 矿坑 :mod 地下
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and; and :op1 合作-01; 合作-01 :ARG0 人; 人; 人 :quant 2; 合作-01 :ARG1 侦破-01; 侦破-01 :ARG0 人; 侦破-01 :aspect performance; 合作-01 :aspect state; and :op2 发现-01; 发现-01 :ARG0 人; identity-91 :ARG1 真凶; 真凶; identity-91 :ARG2 individual-person ... (28 more)
  you have, the gold does not: 侦破-01 :ARG0 person; person; person :quant 2; 侦破-01 :manner 合作-01; 合作-01 :ARG0 person; 合作-01 :aspect performance; 侦破-01 :temporal 发现-01; 发现-01 :ARG0 person; identity-91 :ARG1 person; person; person :name name; identity-91 :ARG2 person; person; person :name name ... (5 more)
Sentence 40 (柯南 之后 亦 击败 浅见 京太郎 。)
  the gold has, you do not: 击败-01 :ARG0 individual-person; individual-person; individual-person :name name; 击败-01 :ARG1 individual-person; individual-person; individual-person :name name; 击败-01 :temporal 之后; 之后
  you have, the gold does not: 击败-01 :ARG0 person; person; person :name name; 击败-01 :ARG1 person; person; person :name name
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: 知道-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 岛屿; 岛屿; have-location-91 :ARG2 岛屿; have-location-91; have-location-91 :ARG1 person; person :refer-person 3rd; person :refer-number plural; identity-91 :aspect state; 知道-01 :topic 结局; 结局; 结局 :topic individual-person ... (1 more)
  you have, the gold does not: 知道-01 :ARG0 person; person :name name; identity-91 :ARG1 island; island; island :name name; name; name :op1 "他们"; 知道-01 :temporal 结局-01; 结局-01; 结局-01 :ARG0 person; 结局-01 :aspect performance; 知道-01 :aspect performance
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and; and :op1 回到-01; 回到-01 :reason thing; thing; thing :refer-number singular; thing :refer-person 3rd; and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; individual-person; individual-person :name name ... (3 more)
  you have, the gold does not: 回到-01 :reason 因此; 因此; 回到-01 :purpose 连手-00; 连手-00; 连手-00 :ARG0 person; 连手-00 :ARG2 person; person; person :name name; 连手-00 :aspect process
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: 杀掉-01 :ARG1 individual-person; individual-person; individual-person :name name; 说出-01 :ARG0 individual-person
  you have, the gold does not: 杀掉-01 :ARG1 person; person; person :name name; 说出-01 :ARG0 person; 杀掉-01 :mod 却; 却
Sentence 44 (他们 还 遇到 鸟羽 美悠 。)
  the gold has, you do not: 遇到-01 :ARG1 individual-person; individual-person; individual-person :name name
  you have, the gold does not: 遇到-01 :ARG1 person; person; person :name name
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and; and :op1 合作-01; 合作-01 :ARG0 人; 人; 人 :quant 2; 合作-01 :ARG1 侦破-01; 侦破-01 :ARG0 人; 侦破-01 :aspect performance; 合作-01 :aspect state; and :op2 发现-01; 发现-01 :ARG0 人; identity-91 :ARG1 真凶; 真凶; identity-91 :ARG2 individual-person ... (28 more)
  you have, the gold does not: 侦破-01 :ARG0 person; person; person :quant 2; 侦破-01 :manner 合作-01; 合作-01 :ARG0 person; 合作-01 :aspect performance; 侦破-01 :temporal 发现-01; 发现-01 :ARG0 person; identity-91 :ARG1 person; person; person :name name; identity-91 :ARG2 person; person; person :name name ... (5 more)
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  the gold has, you do not: 带走-01 :ARG0 individual-person; individual-person; individual-person :name name; 带走-01 :ARG1 individual-person; individual-person; individual-person :name name
  you have, the gold does not: 带走-01 :ARG0 person; person; person :name name; 带走-01 :ARG1 person; person; person :name name; 带走-01 :mod 却; 却
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 击败-01 :ARG0 individual-person; individual-person; individual-person :name name; 击败-01 :ARG1 individual-person; individual-person; individual-person :name name; 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state; 击败-01 :temporal 最终
  you have, the gold does not: 击败-01 :ARG0 person; person; person :name name; 击败-01 :ARG1 person; person; person :name name; 击败-01 :mod 最终; 击败-01 :mod 成功; 成功
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: 知道-01 :ARG0 人; 人; 人 :quant 2; 知道-01 :ARG1 identity-91; identity-91 :ARG2 consecutive; consecutive; consecutive :op1 找到-01; 找到-01 :place island; island; island :name name; name; name :op1 "夕闇岛"; 找到-01 :aspect performance; consecutive :op2 杀掉-01 ... (52 more)
  you have, the gold does not: 知道-01 :ARG0 person; person; person :quant 2; 知道-01 :ARG1 惨剧; identity-91 :ARG2 找到-01; 找到-01 :ARG0 夕闇岛; 夕闇岛; 知道-01 :mod 最终; 知道-01 :aspect performance
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 等; 等; identity-91 :ARG2 者 ... (41 more)
  you have, the gold does not: 报复-01 :ARG0 and; and :op1 person; person; person :name name; and :op2 person; person; person :name name; person :quant 等; 报复-01 :ARG1 惨剧; 报复-01 :ARG2 person; person; person :name name; 报复-01 :manner 重现-01; 重现-01 :ARG0 and ... (1 more)
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 发展-05; 发展-05; 发展-05 :ARG0 主线; 主线; 主线 :part 故事; 故事; 故事 :part 游戏; 发展-05 :manner 形式; 形式 :mod 单线; 单线; 发展-05 :aspect performance; have-reason-91 :ARG2 进行-04; 进行-04 ... (9 more)
  you have, the gold does not: 进行-01; 进行-01 :ARG0 游戏; 进行-01 :ARG1 形式; identity-91 :ARG2 视觉小说; 视觉小说; 进行-01 :aspect performance
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: 进行-04; 进行-04 :ARG0 游戏; 进行-04 :manner 形式; identity-91 :ARG2 侦查-01; 侦查-01; 侦查-01 :aspect process; 进行-04 :aspect performance
  you have, the gold does not: 进行-01; 进行-01 :ARG0 游戏; 进行-01 :ARG1 形式; identity-91 :ARG2 侦查; 侦查; 进行-01 :aspect habitual
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and; and :op1 选择-01; 选择-01 :ARG0 玩家; 玩家; 选择-01 :aspect performance; 选择-01 :manner 需要-02; 需要-02; 需要-02 :ARG0 玩家; 需要-02 :ARG2 触-01; 触-01; 触-01 :ARG0 玩家; 触-01 :ARG1 荧幕; 触-01 :manner 轻; 轻 ... (42 more)
  you have, the gold does not: 需要-01; 需要-01 :ARG0 person; person; person :name name; name; name :op1 "玩家"; 需要-01 :ARG1 选择-01; 选择-01 :ARG0 person; 选择-01 :manner 轻触-00; 轻触-00; 轻触-00 :ARG0 person; 轻触-00 :ARG1 荧幕; 需要-01 :aspect state
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令 :purpose 对话-01; 对话-01; 对话-01 :aspect process; 让-02 :ARG1 玩家; 玩家; 让-02 :ARG2 and; and; and :op1 沟通-01; 沟通-01 :ARG0 玩家; 角色 :mod 不同; 角色 :refer-number plural; 沟通-01 :aspect performance; and :op2 获取-01 ... (11 more)
  you have, the gold does not: 能-02; 能-02 :ARG1 让-02; 让-02 :ARG0 thing; thing; thing :mod 对话; 对话; 对话 :mod 指令; 让-02 :ARG1 person; person; person :name name; name; name :op1 "玩家"; 让-02 :ARG2 沟通-01; 沟通-01 :ARG0 person ... (2 more)
Sentence 54 (「 移动 」 指令 能 让玩家 移动 至 不同 地点 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令 :purpose 移动-01; 移动-01 :aspect process; 让-02 :ARG1 玩家; 玩家; 移动-01; 移动-01 :ARG0 玩家; 移动-01 :goal 地点; 地点 :mod 不同; 移动-01 :aspect performance
  you have, the gold does not: 能-02; 能-02 :ARG1 让-02; 让-02 :ARG0 thing; thing; thing :mod 移动; 移动; 移动 :mod 指令; 让-02 :ARG1 person; person; person :name name; name; name :op1 "玩家"; 移动-01 :ARG0 person; 移动-01 :ARG2 地点 ... (2 more)
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令 :purpose 调查-01; 调查-01 :aspect process; 让-02 :ARG1 玩家; 玩家; 调查-01; 调查-01 :ARG0 玩家; 可疑-01 :ARG0 事物; 可疑-01; 可疑-01 :aspect state; 事物 :place 地; 地; 所在-01 :ARG1 地; 所在-01 ... (3 more)
  you have, the gold does not: 能-02; 能-02 :ARG1 让-02; 让-02 :ARG0 thing; thing; thing :mod 调查; 调查; 调查 :mod 指令; 让-02 :ARG1 person; person; person :name name; name; name :op1 "玩家"; 调查-01 :ARG0 person; 事物 :mod 可疑 ... (2 more)
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令; 指令 :purpose 检查-01; 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 检查-01 :aspect process; 让-02 :ARG1 玩家; 玩家; 检查-01; 检查-01 :ARG1 词; 词; 词 :mod 关键 ... (17 more)
  you have, the gold does not: 能-02; 能-02 :ARG1 让-02; 让-02 :ARG0 thing; thing; thing :mod 检查; 检查; 检查 :mod 关键词; 关键词; 让-02 :ARG1 person; person; person :name name; name; name :op1 "玩家"; 检查-01 :ARG0 person ... (5 more)
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 指令; identity-91 :ARG2 and; and; and :op1 指令; 指令; 启动-01 :ARG0 指令; 对决-01 :ARG0 and; and; and :op1 主角; 主角; and :op2 真凶; 对决-01 :aspect performance; 启动-01 :aspect performance ... (6 more)
  you have, the gold does not: 就是-00; 就是-00 :ARG1 指令; 就是-00 :ARG2 or; or; or :op1 启动-01; 启动-01 :ARG0 person; person; person :name name; name; name :op1 "主角"; 对决-01 :ARG0 person; 对决-01 :ARG1 真凶; or :op2 使用-01; 徽章 :mod 通信 ... (2 more)
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02; 让-02 :ARG0 系统; 系统 :part 词; 词; 词 :mod 关键; 关键; 让-02 :ARG1 and; and; and :op1 结合-02; 结合-02; 结合-02 :ARG0 玩家; 玩家; 结合-02 :ARG1 词; 词 ... (28 more)
  you have, the gold does not: 系统 :mod 关键词; 关键词
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: identity-91 :ARG1 调查; identity-91; identity-91 :ARG2 and; and; and :op1 调查; 调查; 调查 :instrument 俯视图; 俯视图; and :op2 调查; 调查; 调查 :mod 3d; 3d; and :op3 调查; 调查 ... (18 more)
  you have, the gold does not: 调查 :quant 3; 调查 :unit 种; 调查 :mod 特殊; 特殊
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :instrument 俯视图; identity-91 :ARG2 调查-01; 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01 :ARG0 and; and; and :op1 人; 人; 不同-01 :ARG0 人; 不同-01 ... (14 more)
  you have, the gold does not: 利用-01; 利用-01 :ARG0 person; person; person :refer-number plural; 利用-01 :ARG1 调查-01; 调查-01 :ARG1 俯视图; 利用-01 :purpose 所在-01; 所在-01 :ARG1 人物; 人物; 人物 :mod 不同; 不同; 利用-01 :aspect performance
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查 :mod 3d; 3d; identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 让-02; 让-02; 让-02 :ARG1 检查-01; 检查-01; 检查-01 :ARG0 玩家; 玩家; 检查-01 :ARG1 部分; 部分 ... (13 more)
  you have, the gold does not: 显示-01 :ARG0 调查; 调查 :mod 3D; 3D; 显示-01 :aspect habitual
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :instrument 笔记; 笔记; identity-91 :ARG2 and; and; and :op1 检查-01; 检查-01 :aspect performance; and :op2 填写-01; 填写-01; 填写-01 :ARG1 答案; 答案; 填写-01 :aspect performance ... (1 more)
  you have, the gold does not: 检查-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 检查-01 :aspect habitual
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 解决-01 :temporal 阶段; 解决-01; 解决-01 :aspect process; 后 :op1 使用-01; 使用-01; 使用-01 :ARG0 玩家; 玩家; 使用-01 :ARG1 指令; 指令; 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state; 使用-01 :aspect performance
  you have, the gold does not: 阶段 :name name; name; name :op1 "解决"
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: 解决-01 :temporal 阶段; 解决-01; 解决-01 :aspect process; identity-91 :ARG1 部分; identity-91; identity-91 :ARG2 and; and; and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 概念图; 组织-01 :aspect performance; and :op2 对峙-01; 对峙-01 ... (8 more)
  you have, the gold does not: 阶段 :name name; name; name :op1 "解决"
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02; 需要-02 :ARG0 玩家; 玩家; 需要-02 :ARG1 放置-01; 放置-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 不同; 不同; 放置-01 :place 位置; 位置 :mod 不同; 不同; 位置 :part 概念图 ... (8 more)
  you have, the gold does not: 需要-01; 需要-01 :ARG0 person; person; person :refer-number plural; 需要-01 :ARG1 放置-01; 放置-01 :ARG0 person; 放置-01 :ARG1 关键词; 关键词; 放置-01 :location 位置; 位置 :mod 概念图; 需要-01 :aspect state
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: 需要-02; 需要-02 :ARG0 玩家; 玩家; 需要-02 :ARG2 出示-01; 出示-01 :ARG0 玩家; 证物 :mod 不同; 出示-01 :purpose 反驳-01; 反驳-01 :ARG0 玩家; implicit-argument :ARG1 自辩; implicit-argument; 反驳-01 :aspect performance; 出示-01 :aspect performance; 需要-02 :topic 对峙-01; 对峙-01 ... (7 more)
  you have, the gold does not: 需要-01; 需要-01 :ARG0 person; person; person :refer-number plural; 需要-01 :ARG1 反驳-01; 反驳-01 :ARG0 person; 反驳-01 :ARG2 犯人; 犯人; 反驳-01 :manner 出示-01; 出示-01 :ARG0 person; 证物 :quant 不同; 需要-01 :aspect state
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 扣减-00 :ARG1 生命条; 生命条; 生命条 :possessor 玩家; 扣减-00 :temporal 出示-01; 出示-01 :ARG0 玩家; 玩家; 出示-01 :aspect performance
  you have, the gold does not: 扣减-00 :ARG1 条; 条; 条 :mod 生命; 生命; 条 :poss 其; 其; 扣减-00 :temporal 当-02; 当-02; 当-02 :ARG1 出示-01; 出示-01 :ARG0 person; person; person :refer-number plural
Sentence 68 (若 生命 条 下跌 至 零 ， 游戏 将会 结束 。)
  the gold has, you do not: have-condition-91; have-condition-91 :ARG1 结束-01; 结束-01 :aspect performance; have-condition-91 :ARG2 下跌-02; 下跌-02 :ARG0 生命条; 生命条; 下跌-02 :ARG1 energy-quantity; energy-quantity; energy-quantity :quant 0; 下跌-02 :aspect performance
  you have, the gold does not: 结束-01 :condition 下跌-02; 下跌-02 :ARG1 零; 零; 下跌-02 :ARG0 条; 条; 条 :mod 生命; 生命; 结束-01 :aspect process
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 包括-01 :ARG0 游戏; 包括-01 :ARG1 and; and; and :op1 游戏; 游戏 :topic 足球; and :op2 游戏; 游戏 :topic 滑板; and :op3 游戏; 游戏 :topic 拆除-01; 拆除-01 :ARG1 炸弹; 炸弹; 炸弹 :mod 定时; 定时; 拆除-01 :aspect process ... (8 more)
  you have, the gold does not: 包括-01 :ARG2 附设-01; 包括-01 :ARG1 None; None; None :op1 游戏; 游戏 :mod 足球; None :op2 游戏; 游戏 :mod 滑板; None :op3 游戏; 游戏 :mod 定时炸弹; 定时炸弹; 定时炸弹 :ARG1 拆除-01; None :op4 游戏; 游戏 :mod 锁; 锁 :ARG1 解除-01 ... (1 more)
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 足球; identity-91 :ARG2 控制-01; 控制-01 :ARG1 individual-person; individual-person; individual-person :name name; 踢-01 :ARG0 individual-person; 足球; 踢-01 :goal 上; 上; 上 :op1 标靶; 踢-01 :aspect performance ... (12 more)
  you have, the gold does not: 踢-01 :ARG0 person; person; person :name name; 踢-01 :direction 标靶; 踢-01 :manner 控制-01; 控制-01 :ARG0 person; 控制-01 :ARG1 足球; 踢-01 :aspect process
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 滑板; 滑板; identity-91 :ARG2 控制-01; 控制-01 :ARG1 individual-person; individual-person; individual-person :name name; 避过-01 :ARG0 individual-person; 避过-01; 避过-01 :ARG1 障碍物; 避过-01 :aspect performance; 到达-01 :ARG0 individual-person ... (7 more)
  you have, the gold does not: 控制-01 :ARG0 person; person; person :name name; 控制-01 :ARG1 避过-00; 避过-00; 避过-00 :ARG0 person; 避过-00 :ARG1 障碍物; 控制-01 :manner 尽快; 控制-01 :goal 终点; 控制-01 :aspect process
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 拆除-01; 炸弹 :mod 定时; 定时; identity-91 :ARG2 拆除-01; 拆除-01; 拆除-01 :ARG1 炸弹; 炸弹; 拆除-01 :temporal 内; 内; 内 :op1 时间; 时间 ... (4 more)
  you have, the gold does not: 拆除-01 :ARG0 person; person; person :refer-number plural; 拆除-01 :temporal 一定-00; 一定-00
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 解除-01; 解除-01 :aspect process; identity-91 :ARG2 重组-01; 重组-01; 重组-01 :ARG1 轨道; consecutive :cause 重组-01; consecutive; consecutive :op1 通过-02; 通过-02; 通过-02 :ARG0 球; 球 ... (16 more)
  you have, the gold does not: 重组-00; 重组-00 :ARG0 person; person; person :refer-number plural; 重组-00 :ARG1 轨道; 重组-00 :purpose 解除-01; 重组-00 :aspect process
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏; 游戏 :topic 解谜; 游戏 :topic 冒险; 游戏 :quant 1; 游戏 :unit 个; 个 ... (41 more)
  you have, the gold does not: 宣布-01 :ARG1 游戏; 游戏 :mod 冒险; 游戏 :mod 解谜
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏; 合作-01 :place 游戏; 合作-01; 合作-01 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person ... (24 more)
  you have, the gold does not: 携手-00; 携手-00 :ARG0 and; and :op1 person; person; person :name name; and :op2 person; person; person :name name; name :op1 "金田一一"; 携手-00 :location 游戏; 携手-00 :aspect performance
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏; 游戏 :mod 纪念-01; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; 创刊-01; 创刊-01 :ARG0 and; and ... (18 more)
  you have, the gold does not: 创刊-00; 创刊-00 :ARG1 游戏; 纪念-01 :ARG1 游戏; 周年 :quant 50; 创刊-00 :mod 亦; 创刊-00 :aspect state
Sentence 77 (此 游戏 的 销量 不错 。)
  the gold has, you do not: 不错-01; 不错-01 :ARG0 销量; 销量 :mod 游戏; 游戏 :mod 此; 不错-01 :aspect state
  you have, the gold does not: 不错-00; 不错-00 :ARG1 销量; 销量 :poss 此; 此 :mod 游戏; 不错-00 :aspect state
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: and; and :op1 售出-01; 售出-01 :ARG1 游戏; 游戏 :unit 套; 游戏 :quant 24470; 售出-01 :mod 共; 共; 售出-01 :temporal 星期; 星期; 星期 :quant 1; 星期 :unit 个; 个; 后 :duration 星期; 发布-01 :aspect performance ... (16 more)
  you have, the gold does not: 售出-01 :ARG0 游戏; 售出-01 :ARG1 套; 套 :quant 24470; 套 :unit 套; 套; 套 :mod 游戏; 售出-01 :temporal 后; 发布-01 :ARG1 游戏
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: and; and :op1 下降-02; 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 下降-02 :ARG1 游戏; 游戏; 游戏 :quant 13753; 游戏 :unit 套; 下降-02 :temporal 星期; 星期; 星期 :quant 1; 星期 :unit 个 ... (12 more)
  you have, the gold does not: 下降-02 :ARG1 套; 套 :quant 13753; 套 :unit 套; 套; 下降-02 :temporal 接着; 接着; 下降-02 :aspect performance
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: and; and :op1 售出-01; 售出-01 :ARG1 游戏; 游戏 :quant 19973; 游戏 :unit 套; 售出-01 :mod 共; 共; 售出-01 :temporal 星期; 星期; 星期 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 星期 :temporal date-entity; date-entity ... (18 more)
  you have, the gold does not: 售出-01 :ARG0 游戏; 售出-01 :ARG1 套; 套 :quant 19973; 套 :unit 套; 套
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 售出-01 :ARG1 游戏; 游戏 :quant 73939; 游戏 :unit 套; 售出-01 :place country; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity
  you have, the gold does not: 售出-01 :ARG0 游戏; 游戏 :mod 此; 此; 售出-01 :ARG1 套; 套 :quant 73929; 套 :unit 套; 套; 售出-01 :location country; 售出-01 :temporal date-entity
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  the gold has, you do not: 售出-01 :ARG1 逾-01; 逾-01; 逾-01 :ARG1 游戏; 游戏 :quant 80000; 游戏 :unit 套; 逾-01 :aspect state; 售出-01 :place country
  you have, the gold does not: 售出-01 :ARG0 游戏; 游戏 :mod 此; 此; 售出-01 :ARG1 套; 套 :quant 逾; 逾; 套 :op1 80000; 套 :unit 套; 套; 售出-01 :location country; 售出-01 :mod 已; 已; 售出-01 :temporal date-entity; date-entity ... (3 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (作为-02(s2) :overlap 交替-01(s2)); (game(s1) :same-entity 游戏(s2)); (document-creation-time :before 来到-01(s3)); (来到-01(s3) :overlap 调查-01(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (individual-person(s2) :same-entity individual-person(s3)); (来到-01(s3) :after 遇上-01(s4)); (遇上-01(s4) :after 决定-01(s4)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (协助-02(s4) :unspecified 寻找-01(s4)); (person(s4) :full-affirmative 决定-01(s4)); (决定-01(s4) :unspecified 协助-02(s4)); (author :full-affirmative person(s4)) ... (744 more)
  you have, the gold does not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :before 作为-02(s2)); (来到-01(s3) :after 作为-02(s2)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 调查-01(s3)); (author :full-affirmative 遇上-01(s4)); (person(s3) :same-entity person(s4)); (杀-01(s5) :after 来到-01(s3)); (person(s4) :same-entity person(s5)); (发现-01(s6) :after 杀-01(s5)); (找出-01(s7) :after 发现-01(s6)); (来到-01(s8) :after 找出-01(s7)); (person(s5) :same-entity person(s8)); (发现-01(s9) :after 来到-01(s8)); (使用-01(s10) :after 发现-01(s9)); (author :full-affirmative 使用-01(s10)); (person(s6) :same-entity person(s10)); (person(s7) :same-entity person(s12)); (person(s8) :same-entity person(s12))

### Differences between run 2 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: identity-91 :ARG2 游戏; 游戏; 游戏 :quant 1; 游戏 :unit 款; 开发-01 :ARG1 游戏; 发布-01 :ARG1 游戏; 游戏 :medium product
  you have, the gold does not: and; and :op1 identity-91; 开发-01 :ARG1 game; game :medium product; identity-91 :ARG2 game; game; game :quant 1; game :unit 款; and :op2 发布-01; 发布-01 :ARG1 game
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: 作为-02; 作为-02 :ARG0 and; name :op1 "金田一"; 作为-02 :ARG1 主角; 作为-02 :ARG2 章节; 章节 :part 游戏; 游戏; 游戏 :mod 此; 作为-02 :manner 交替-01; 交替-01; 交替-01 :ARG0 and; 交替-01 :aspect performance; 作为-02 :aspect state
  you have, the gold does not: 作为-01; 作为-01 :ARG0 and; name :op1 "金田一一"; 作为-01 :ARG1 章节; game :part 章节; game; game :mod 此; 作为-01 :ARG2 主角; 作为-01 :manner 交替; 交替; 作为-01 :aspect state
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: 来到-01 :ARG0 一行人; 一行人; include-91 :ARG2 一行人; include-91 :aspect state; 来到-01 :ARG1 island; island; island :name name; name; name :op1 "夕闇岛"; identity-91 :ARG1 island; identity-91; identity-91 :ARG2 胜地; 胜地; 旅游-01 :place 胜地 ... (16 more)
  you have, the gold does not: 来到-01 :ARG0 人; 人; include-91 :ARG2 人
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: consecutive; consecutive :op1 遇上-01; name :op1 "七濑美雪"; consecutive :op2 决定-01; name :op1 "金田一"; 神隐-00 :ARG0 and
  you have, the gold does not: and :op1 遇上-01; name :op1 "七濑"; name :op2 "美雪"; and :op2 决定-01; 寻找-01 :ARG0 individual-person; and; name :op1 "金田一一"; 神隐-00 :ARG1 individual-person
Sentence 5 (可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。)
  the gold has, you do not: but-91; but-91 :ARG1 杀-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 同学; 同学 :temporal 中学; 中学; 寻找-01 :aspect activity
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 同学; 寻找-01 :aspect process; 杀-01 :mod 可是; 可是
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: 发现-01 :ARG1 事件; 奇怪-01 :ARG0 事件; 奇怪-01; 奇怪-01 :aspect state; include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; include-91 :ARG3 事件; identity-91 :ARG1 事件 ... (11 more)
  you have, the gold does not: 发现-01 :ARG1 包括-01; 包括-01; 包括-01 :ARG0 事件; 事件 :mod 奇怪; 奇怪; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name; 描述-01 :ARG1 island; and :op2 惨剧; and :op3 事件; 事件 :topic 自杀-01 ... (5 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 找出-01 :ARG1 真凶; identity-91 :ARG1 真凶; 身份 :possessor identity-91; 真实-01 :ARG0 身份; 真实-01; 真实-01 :aspect state; identity-91 :ARG2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 女儿; identity-91 :aspect state
  you have, the gold does not: 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; 身份 :mod 真实; 真实; 身份 :possessor individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 邀请-01 :ARG2 来-01; 来-01; 来-01 :ARG0 individual-person; 来-01 :ARG1 island; 来-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: 来到-01 :mod 则; 则; 来到-01 :aspect performance
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: 神隐-00 :ARG0 and; 发现-01 :ARG1 have-location-91; have-location-91; have-location-91 :ARG1 and; have-location-91 :ARG2 岛屿; 看似-01 :ARG0 岛屿; 看似-01; 看似-01 :ARG1 island; name :op1 "夕闇岛"; island :temporal 前; 前; 前 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 25 ... (12 more)
  you have, the gold does not: 神隐-00 :ARG1 individual-person; 发现-01 :ARG1 have-place-91; have-place-91; have-place-91 :ARG1 and; have-place-91 :ARG2 岛屿; identity-91 :ARG1 岛屿; identity-91; identity-91 :ARG2 island; have-place-91 :aspect state; 发现-01 :aspect performance
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-00 :instrument 徽章; 徽章 :mod 通信-01; 通信-01; 通信-01 :aspect process; 捡回-01 :ARG0 person; 通信-00 :aspect performance
  you have, the gold does not: 使用-01; 使用-01 :ARG0 person; 使用-01 :ARG1 徽章; 徽章 :mod 通信; 通信; 使用-01 :purpose 通信-00; 通信-00 :aspect activity; 使用-01 :aspect performance
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: consecutive; consecutive :op1 杀-01; consecutive :op2 声称-01; 人 :place 岛上; identity-91 :ARG1 人; 人; 人 :mod 那; 那; 人 :unit 个; 个; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 者 ... (6 more)
  you have, the gold does not: and; and :op1 杀-01; and :op2 声称-01; 人 :mod 岛上; 人 :mod 都; identity-91 :ARG1 person; person; person :mod 那个; 那个; 掌权-01 :ARG0 individual-person; 掌权-01 :place island; island; 声称-01 :aspect performance
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: 发现-01 :ARG1 identity-91; identity-91 :ARG1 真凶; 真凶; 声称-01 :ARG0 individual-person; 声称-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 母亲; have-rel-role-91 :ARG3 母亲; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person; 声称-01 :aspect state; identity-91 :aspect state ... (2 more)
  you have, the gold does not: 发现-01 :ARG1 person; person; 声称-01 :ARG0 person; 声称-01 :ARG1 identity-91; identity-91 :ARG1 person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 母亲; 声称-01 :aspect performance; 发现-01 :temporal 调查-01; 发现-01 :temporal 终于; 终于
Sentence 13 (但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。)
  the gold has, you do not: identity-91 :aspect state
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 所在-01 :ARG1 island; 所在-01; 所在-01 :ARG0 individual-person; 所在-01 :aspect state; 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; 破解-01 :ARG1 案件; 破解-01 :aspect activity
  you have, the gold does not: have-place-91 :ARG2 island; have-place-91; have-place-91 :ARG1 individual-person; 袭击-01 :manner 接连; 接连; 袭击-01 :temporal 解破-00; 解破-00; 解破-00 :ARG0 individual-person; 解破-00 :ARG1 案件
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 餐厅 :place 海上; 馆 :topic 数据; 数据 :mod 乡土; 炸毁-01 :quant 均
  you have, the gold does not: 餐厅 :mod 海上; 馆 :mod 乡土; 馆 :mod 数据; 炸毁-01 :mod 均
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 废弃-01 :ARG1 矿坑; 废弃-01; 废弃-01 :aspect state; 发现-01 :place 下; 下; 下 :op1 馆; 馆; 馆 :topic 资料; 资料; 资料 :mod 乡土; 炸毁-01 :ARG1 馆
  you have, the gold does not: 矿坑 :mod 废弃; 废弃; 发现-01 :temporal 炸毁-01; 炸毁-01 :ARG1 资料馆; 资料馆; 资料馆 :mod 乡土
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 少年; 调查-01 :ARG0 团; 废弃-01 :ARG1 矿坑; 废弃-01; 废弃-01 :aspect performance; 调查-01 :aspect activity
  you have, the gold does not: 神隐-00 :ARG1 少年侦探团; 少年侦探团; 矿坑 :mod 废弃; 废弃; 调查-01 :aspect performance
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: and :op1 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 记者; 记者; 调查-01 :ARG0 记者; 调查-01 :aspect activity; and :op2 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91 ... (4 more)
  you have, the gold does not: and :op1 person; person; person :name name; 调查-01 :ARG0 person; 调查-01 :aspect performance; and :op2 person; person; person :name name; 发现-01 :manner 接连
Sentence 19 (柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。)
  the gold has, you do not: identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; 犯人 :unit 个; 个; identity-91; identity-91 :aspect state
  you have, the gold does not: 事件 :topic 袭击-01
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: 找出-01 :ARG1 者; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person; individual-person :name name; 者 :ARG1 individual-person; 者; 掌权-01 :ARG0 者; 掌权-01 :place 上; 上 ... (9 more)
  you have, the gold does not: 找出-01 :ARG1 identity-91; identity-91 :ARG2 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 秘书; 秘书 :possessor person; person; person :name name; 掌权-01 :ARG0 person; 掌权-01 :place island; island; 掳走-01 :ARG1 person
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: 失忆-00 :ARG0 女孩; 失忆-00 :reason 目睹-01; identity-91 :ARG1 事件; identity-91 :ARG2 杀人-01; 杀人-01; 杀人-01 :aspect performance; 目睹-01 :aspect state; 失忆-00 :aspect state; 发现-01 :place 上; 上; 上 :op1 海滩; 解决-01 :ARG0 individual-person; identity-91 :ARG1 事件; identity-91 ... (30 more)
  you have, the gold does not: 事件 :topic 杀-01; 失忆-00 :ARG1 女孩; 失忆-00 :aspect performance; 发现-01 :place 海滩; 事件 :topic 杀-01; 杀-01; 事件 :aspect performance; 岛民 :mod 都; identity-91 :ARG2 person; person; person :name name; 掌权-01 :ARG0 person; 声称-01 :aspect performance
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: identity-91 :aspect state; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩; 失忆-00 :ARG0 女孩; 失忆-00 :aspect state
  you have, the gold does not: 证词 :possessor 女孩; 失忆-00 :ARG1 女孩; 失忆-00 :aspect performance
Sentence 23 (柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。)
  the gold has, you do not: 举办-01 :ARG0 者; 者; 掌权-01 :ARG0 者; 调查-01 :ARG0 individual-person; 调查-01 :aspect activity
  you have, the gold does not: 举办-01 :ARG0 person; person; 掌权-01 :ARG0 person; 调查-01 :aspect process; 参加-01 :mod 故; 故
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 者; 掌权-01 :ARG0 者; identity-91 :aspect state; have-rel-role-91 :ARG3 女儿; have-rel-role-91 :aspect state; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person ... (12 more)
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 person; person; person :name name; 掌权-01 :ARG0 person; 掌权-01 :place island; island; have-rel-role-92 :ARG3 女儿; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 person; person; person :name name ... (4 more)
Sentence 25 (柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。)
  the gold has, you do not: 发现-01 :ARG1 identity-91; identity-91 :ARG1 真凶; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 女儿; 指使-01 :ARG1 individual-person; identity-91 :ARG2 individual-person; identity-91; 真凶; 真凶 :mod 袭击-01; 袭击-01; 袭击-01 :instrument 炸弹; 炸弹 ... (5 more)
  you have, the gold does not: 发现-01 :ARG1 individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 逃走-01 :aspect activity
  you have, the gold does not: 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  the gold has, you do not: 带到-01 :ARG2 公馆
  you have, the gold does not: 带到-01 :goal 公馆; 带到-01 :mod 便; 便
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91 :ARG2 包围-01
  you have, the gold does not: but-91 :ARG1 包围-01
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; consecutive :op2 声称-01; 声称-01 :mod 则; 则; 声称-01 :aspect state
  you have, the gold does not: and :op1 发现-01; and :op2 声称-01; and; identity-91 :aspect state; 声称-01 :aspect performance
Sentence 31 (金田一 最后 揭露 真凶 为 日冲 龙平 。)
  the gold has, you do not: 揭露-01 :ARG1 identity-91; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; identity-91 :aspect state; 揭露-01 :aspect state
  you have, the gold does not: 揭露-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; 揭露-01 :aspect performance
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: consecutive; consecutive :op1 困-01; 困-01 :ARG2 中; 中; 中 :op1 小屋; 困-01 :aspect state; consecutive :op2 救出-01
  you have, the gold does not: and :op1 困-01; and; 困-01 :place 小屋; 困-01 :aspect performance; and :op2 救出-01
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 姊姊; 表明-01 :aspect state
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 姊姊; identity-91 :mod 其实; 其实; 表明-01 :aspect performance
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: exist-91 :ARG1 游戏; 游戏; 游戏 :mod 此; 结局 :unit 个; 个; 结局 :topic individual-person; 结局 :topic individual-person; identity-91 :mod 分别-01; 分别-01
  you have, the gold does not: exist-91 :ARG1 game; game; game :mod 此; 结局 :possessor individual-person; 结局 :possessor individual-person
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  the gold has, you do not: 所谓-01 :ARG1 island; 所谓-01; 所谓-01 :aspect state; 知道-01 :topic 结局; 结局 :topic individual-person
  you have, the gold does not: 知道-01 :place 结局; 结局 :possessor individual-person; island :mod 所谓; 所谓
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: thing :refer-person 3rd
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: 杀掉-01 :instrument 炸弹
  you have, the gold does not: 杀掉-01 :ARG0 炸弹; 杀掉-01 :mod 却; 却
Sentence 38 (他们 还 在 地下 矿坑 发现 大量 炸弹 。)
  the gold has, you do not: 矿坑 :place 地下
  you have, the gold does not: 矿坑 :mod 地下
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :aspect state; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 者; 掌权-01 :ARG0 者; have-degree-91 :ARG1 者; identity-91 :aspect state
  you have, the gold does not: 合作-01 :aspect performance; 掌权-01 :ARG0 individual-person; have-degree-91 :ARG1 掌权-01
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: have-location-91 :ARG2 岛屿; have-location-91; have-location-91 :ARG1 person; 知道-01 :topic 结局; 结局 :topic individual-person
  you have, the gold does not: 知道-01 :place 结局; 结局 :possessor individual-person; have-place-91 :ARG2 岛屿; have-place-91; have-place-91 :ARG1 person
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: thing :refer-person 3rd
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  you have, the gold does not: 杀掉-01 :mod 却; 却
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :aspect state; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 者; have-degree-91 :ARG1 者; 掌权-01 :ARG0 者; identity-91 :aspect state
  you have, the gold does not: 合作-01 :aspect performance; 掌权-01 :ARG0 individual-person; have-degree-91 :ARG1 掌权-01
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  you have, the gold does not: 带走-01 :mod 却; 却
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state
  you have, the gold does not: 击败-01 :mod 成功; 成功
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: identity-91 :ARG2 consecutive; consecutive; consecutive :op1 找到-01; 找到-01 :place island; consecutive :op2 杀掉-01; 领导-01 :aspect state; and :op1 者; 者; 掌权-01 :ARG0 者; implicit-predicate :ARG0 居民; implicit-predicate; implicit-predicate :ARG1 island; 杀掉-01 :quant 全部; consecutive :op3 抢-04 ... (11 more)
  you have, the gold does not: and :op1 知道-01; identity-91 :ARG2 找到-01; 找到-01 :ARG0 island; and :op2 杀掉-01; and; and :op1 person; person; 掌权-01 :ARG0 person; 杀掉-01 :mod 全部; and :op3 抢-01; 抢-01; 抢-01 :ARG0 island; 抢-01 :ARG1 金矿; 金矿 ... (14 more)
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: 报复-01 :ARG2 者; 者; 掌权-01 :ARG0 者; 者 :example and; and; and :op1 individual-person; individual-person; individual-person :name name; name :op2 "龙一"; and :op2 等; 等; identity-91 :ARG1 方式; identity-91; identity-91 :ARG2 重现-01 ... (2 more)
  you have, the gold does not: 报复-01 :ARG1 重现-01; 重现-01 :aspect process; 报复-01 :ARG2 person; person; person :name name; name :op2 "龙一等"; 掌权-01 :ARG0 person
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 发展-05; 发展-05; 发展-05 :ARG0 主线; 主线 :part 故事; 故事 :part 游戏; 发展-05 :manner 形式; 形式 :mod 单线; 发展-05 :aspect performance; have-reason-91 :ARG2 进行-04; 进行-04 :ARG0 游戏; 游戏; 游戏 :mod 此; identity-91 :ARG2 小说 ... (3 more)
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG1 game; game; game :mod 此; identity-91 :ARG2 进行-04; identity-91; identity-91 :ARG2 视觉小说; 视觉小说; and :op2 发展-01; 发展-01; 发展-01 :ARG1 主线; 主线 :mod 故事; 主线 :possessor game ... (8 more)
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: 进行-04 :ARG0 游戏; 游戏; 游戏 :quant 大部分; 侦查-01 :aspect process
  you have, the gold does not: 进行-04 :ARG1 game; game; game :quant 大部分; 进行-04 :mod 都; 都; 侦查-01 :aspect activity
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and :op1 选择-01; 选择-01 :aspect performance; 选择-01 :manner 需要-02; 需要-02; 需要-02 :ARG0 玩家; 需要-02 :ARG2 触-01; 触-01; 触-01 :ARG0 玩家; 触-01 :ARG1 荧幕; 触-01 :manner 轻; 轻; 触-01 :aspect performance; 需要-02 :aspect state; and :op1 指令 ... (27 more)
  you have, the gold does not: and :op1 需要-01; 需要-01; 需要-01 :ARG1 选择-01; 选择-01 :manner 轻触-00; 轻触-00; 轻触-00 :ARG1 荧幕; 选择-01 :aspect process; 需要-01 :place 侦查-01; 侦查-01 :aspect activity; 需要-01 :aspect state; and :op1 对话; 对话; and :op2 移动; 移动 ... (5 more)
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 指令 :purpose 对话-01; 对话-01; 对话-01 :aspect process; 让-02 :ARG2 and; and :op1 沟通-01; 沟通-01 :ARG1 角色; 角色 :refer-number plural; 沟通-01 :aspect performance; and :mod 一定; 获取-01 :aspect performance
  you have, the gold does not: and :op1 让-02; 指令 :mod 对话; 对话; 让-02 :ARG2 沟通-01; 沟通-01 :ARG2 角色; 沟通-01 :aspect process; 获取-01 :mod 一定; 获取-01 :mod 并; 并; 获取-01 :aspect process
Sentence 54 (「 移动 」 指令 能 让玩家 移动 至 不同 地点 。)
  the gold has, you do not: 指令 :purpose 移动-01; 移动-01; 移动-01 :aspect performance
  you have, the gold does not: 指令 :mod 移动; 移动
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 指令 :purpose 调查-01; 调查-01; 可疑-01 :ARG0 事物; 可疑-01; 可疑-01 :aspect state; 事物 :place 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 玩家; 所在-01 :aspect state; 调查-01 :aspect performance
  you have, the gold does not: 指令 :mod 调查; 调查; 事物 :mod 可疑; 可疑; 事物 :place 所在地; 所在地; 所在地 :possessor 玩家
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 指令 :purpose 检查-01; 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 检查-01; 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 得-01 :ARG1 词; 得-01; 得-01 :ARG0 玩家; 得-01 :aspect performance ... (3 more)
  you have, the gold does not: 指令 :mod 检查; 检查; 指令 :mod 关键词; 关键词; 检查-01 :ARG0 玩家; 检查-01 :ARG1 关键词; 关键词; 获取-01 :ARG1 关键词; 获取-01; 获取-01 :aspect performance; identity-91 :ARG1 关键词
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 指令; 启动-01 :ARG0 指令; and; 对决-01 :aspect performance; 启动-01 :aspect performance; and :op2 使用-01; 徽章 :purpose 通信-00; 通信-00; 通信-00 :aspect process; 使用-01 :aspect performance
  you have, the gold does not: identity-91 :ARG2 or; or; or :op1 指令; 启动-01 :ARG1 指令; or :op2 使用-01; 徽章 :mod 通信; 通信
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 系统 :part 词; 词; 词 :mod 关键; 关键; 使用-01 :ARG0 游戏; 游戏; 游戏 :mod 此; 让-02 :ARG1 and; and :op1 结合-02; 结合-02; 结合-02 :ARG0 玩家; 结合-02 :ARG1 词; 词; 词 :mod 关键 ... (21 more)
  you have, the gold does not: and :op1 使用-01; 使用-01 :ARG0 game; game; game :mod 此; 系统 :mod 关键词; 关键词; and :op2 subtract-91; subtract-91; subtract-91 :ARG1 让-02; 让-02 :ARG1 玩家; 让-02 :ARG2 结合-01; 结合-01; 结合-01 :ARG0 玩家; 结合-01 :ARG1 关键词 ... (24 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: 包含-01 :ARG0 游戏; 游戏; 游戏 :mod 此; 调查 :instrument 俯视图; 调查 :mod 3d; 3d; 调查 :instrument 笔记; identity-91 :mod 分别; 分别; identity-91 :aspect state; 调查 :manner 形式; 形式 :unit 种; 形式 :quant 3; 特殊-01 :ARG0 调查 ... (5 more)
  you have, the gold does not: 包含-01 :ARG0 game; game; game :mod 此; 调查 :quant 3; 调查 :unit 种; 调查 :mod 形式; 调查 :mod 特殊; 特殊; 调查 :mod 俯视图; 调查 :mod 3D; 3D; 调查 :mod 笔记
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: 调查 :instrument 俯视图; identity-91 :ARG2 调查-01; 调查-01; 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 and; and; and :op1 人; 人; 不同-01 :ARG0 人; 不同-01; 不同-01 :aspect state ... (8 more)
  you have, the gold does not: 调查 :mod 俯视图; identity-91 :ARG2 利用-01; 利用-01; 利用-01 :ARG1 调查; 调查; 调查 :mod 俯视图; 利用-01 :ARG2 所在地; 所在地; 所在地 :possessor 人和物; 人和物; 人和物 :mod 不同; 不同; 利用-01 :temporal 发生-01; 利用-01 :aspect process
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: 调查 :mod 3d; 3d; identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 让-02; 让-02 :ARG1 检查-01; 部分 :part 证物; 检查-01 :aspect performance; have-reason-91 :ARG2 显示-01; 证物; 形式 :mod 立体; 显示-01 :aspect performance
  you have, the gold does not: and; and :op1 identity-91; 调查 :mod 3D; 3D; identity-91 :ARG2 显示-01; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 立体; 显示-01 :aspect process; and :op2 让-02; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01; 证物 :part 部分; 检查-01 :aspect process
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: 调查 :instrument 笔记; 检查-01 :aspect performance; 填写-01 :aspect performance
  you have, the gold does not: 调查 :mod 笔记; 检查-01 :aspect process; 填写-01 :mod 并; 并; 填写-01 :aspect process
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 解决-01 :temporal 阶段; 解决-01; 解决-01 :aspect process; 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state; 进入-01 :aspect performance
  you have, the gold does not: 阶段 :mod 解决; 解决; 指令 :mod 特别; 特别; 进入-01 :mod 就; 就; 进入-01 :aspect process
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: 解决-01 :temporal 阶段; 解决-01; 解决-01 :aspect process; 组织-01 :aspect performance; 对峙-01 :ARG0 and; and; and :op1 implicit-argument; implicit-argument; and :op2 犯人; 对峙-01 :aspect performance; identity-91 :aspect state
  you have, the gold does not: 阶段 :mod 解决; 解决; 组织-01 :aspect process; 对峙-01 :ARG0 犯人; 对峙-01 :aspect process
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02; 需要-02 :ARG0 玩家; 需要-02 :ARG1 放置-01; 放置-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 不同; 放置-01 :place 位置; 位置 :part 概念图; 放置-01 :aspect performance; 需要-02 :temporal 组织-02; 组织-02; 组织-02 :ARG0 玩家 ... (4 more)
  you have, the gold does not: 需要-01; 需要-01 :temporal 组织-01; 组织-01; 组织-01 :ARG1 概念图; 概念图 :part 位置; 组织-01 :aspect process; 需要-01 :ARG1 放置-01; 放置-01 :ARG0 玩家; 放置-01 :ARG1 关键词; 关键词; 关键词 :mod 不同; 放置-01 :ARG2 位置; 放置-01 :aspect process; 需要-01 :aspect state
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: 需要-02; 需要-02 :ARG0 玩家; 需要-02 :ARG2 出示-01; implicit-argument :ARG1 自辩; implicit-argument; 反驳-01 :aspect performance; 出示-01 :aspect performance; 需要-02 :topic 对峙-01; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家; 玩家; 对峙-01 :aspect performance ... (1 more)
  you have, the gold does not: 需要-01; 需要-01 :temporal 对峙-01; 对峙-01 :ARG0 玩家; 对峙-01 :ARG1 犯人; 犯人; 对峙-01 :aspect process; 需要-01 :ARG1 出示-01; 自辩 :possessor 犯人; 反驳-01 :ARG2 犯人; 反驳-01 :aspect process; 出示-01 :aspect process; 需要-01 :aspect state
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 扣减-00 :ARG1 生命条; 生命条; 生命条 :possessor 玩家; 扣减-00 :aspect performance
  you have, the gold does not: 扣减-00 :ARG1 条; 条; 条 :mod 生命; 生命; 条 :possessor 玩家; 扣减-00 :mod 就; 就; 扣减-00 :aspect process
Sentence 68 (若 生命 条 下跌 至 零 ， 游戏 将会 结束 。)
  the gold has, you do not: 结束-01 :aspect performance; 下跌-02 :ARG0 生命条; 生命条; 下跌-02 :ARG1 energy-quantity; energy-quantity; energy-quantity :quant 0
  you have, the gold does not: 结束-01 :aspect process; 下跌-02 :ARG0 条; 条; 条 :mod 生命; 生命; 下跌-02 :ARG1 零; 零; have-condition-91 :aspect state
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 附设-01 :ARG0 游戏; 游戏 :mod 此; 附设-01 :ARG1 游戏; 游戏 :quant 不少; 游戏 :mod 小; 小; 包括-01 :ARG0 游戏; 游戏 :topic 足球; 游戏 :topic 滑板; 游戏; 游戏 :topic 拆除-01; 拆除-01 :aspect process; 游戏; 游戏 :topic 解除-01 ... (4 more)
  you have, the gold does not: 附设-01 :ARG0 game; game; game :mod 此; 附设-01 :ARG1 小游戏; 小游戏; 小游戏 :quant 不少; 包括-01 :ARG0 小游戏; 游戏 :mod 足球; 游戏 :mod 滑板; 游戏 :mod 拆除-01; 游戏 :mod 解除-01
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: 游戏 :topic 足球; 踢-01 :goal 上; 上; 上 :op1 标靶; 踢-01 :aspect performance; 控制-01 :purpose 得分-00; 得分-00 :aspect performance; 控制-01 :aspect performance
  you have, the gold does not: 游戏 :mod 足球; 控制-01 :ARG2 踢-01; 踢-01 :goal 标靶; 踢-01 :purpose 得分-00; 踢-01 :aspect process; 控制-01 :aspect process
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: 游戏 :topic 滑板; 避过-01 :ARG0 individual-person; 避过-01; 避过-01 :ARG1 障碍物; 避过-01 :aspect performance; 到达-01 :ARG0 individual-person; 到达-01 :aspect performance; 控制-01 :aspect performance
  you have, the gold does not: 游戏 :mod 滑板; 控制-01 :ARG2 and; and; and :op1 避过-00; 避过-00; 避过-00 :ARG0 individual-person; 避过-00 :ARG1 障碍物; 避过-00 :aspect performance; and :op2 到达-01; 到达-01 :aspect process; 控制-01 :aspect process
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: 游戏 :topic 拆除-01; 拆除-01 :aspect performance
  you have, the gold does not: 游戏 :mod 拆除-01
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: 游戏 :topic 解除-01; 解除-01 :aspect process; consecutive :cause 重组-01; consecutive; consecutive :op1 通过-02; 通过-02; 通过-02 :ARG0 球; 通过-02 :ARG1 轨道; 轨道; 通过-02 :aspect performance; consecutive :op2 到达-01; 到达-01 :aspect performance; 重组-01 :purpose 解除-01; 解除-01 ... (4 more)
  you have, the gold does not: 游戏 :mod 解除-01; 重组-01 :purpose 使-01; 使-01; 使-01 :ARG1 球; 使-01 :ARG2 到达-01; 到达-01 :path 通过-01; 通过-01; 通过-01 :ARG0 球; 通过-01 :ARG1 轨道; 到达-01 :aspect process; 重组-01 :aspect process
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: identity-91 :ARG1 游戏; 游戏 :mod 此; identity-91 :ARG2 游戏; 游戏; 游戏 :topic 解谜; 游戏 :topic 冒险; 游戏 :quant 1; 游戏 :unit 个; 游戏 :medium product; 表示-01 :ARG1 and; and; and :op1 发布-01; 发布-01 :ARG1 s74i2; s74i2 ... (10 more)
  you have, the gold does not: identity-91 :ARG1 game; game; game :mod 此; identity-91 :ARG2 game; game; game :quant 1; game :unit 个; game :mod 冒险; game :mod 解谜; game :medium product; identity-91 :quote 宣布-01; 宣布-01 :place 招待会; 表示-01 :ARG1 发布-01; 发布-01 :ARG1 game ... (7 more)
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; identity-91 :ARG2 游戏; 游戏; 合作-01 :place 游戏; name :op1 "金田一"; identity-91 :ARG1 and; identity-91; identity-91 :ARG2 名侦探; 名侦探; 名侦探 :part 界; 界; 界 :mod 漫画 ... (14 more)
  you have, the gold does not: identity-91 :ARG1 game; game; game :mod 此; identity-91 :ARG2 game; game; 合作-01 :ARG1 game; name :op1 "金田一一"; 合作-01 :place game; game; game :medium product; 合作-01 :manner 连手; 连手; 合作-01 :mod 首次; 首次
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; identity-91 :ARG2 游戏; 游戏; 游戏 :mod 纪念-01; 纪念-01 :ARG1 周年; 周年; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; 创刊-01; 创刊-01 :ARG0 and ... (4 more)
  you have, the gold does not: identity-91 :ARG1 game; game; game :mod 此; identity-91 :ARG2 game; game; 纪念-01 :ARG1 game; 纪念-01 :ARG1 创刊-00; 创刊-00; 创刊-00 :ARG1 and; 创刊-00 :temporal temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 年; 年 ... (2 more)
Sentence 77 (此 游戏 的 销量 不错 。)
  the gold has, you do not: 不错-01; 不错-01 :ARG0 销量; 销量 :mod 游戏; 游戏; 游戏 :mod 此; 不错-01 :aspect state
  you have, the gold does not: have-mod-91; have-mod-91 :ARG1 销量; 销量 :possessor game; game; game :mod 此; have-mod-91 :ARG2 不错; 不错; have-mod-91 :aspect state
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 后 :duration 星期; and :op2 identity-91; identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; identity-91 :ARG2 游戏; 游戏; 销量 :mod 游戏; have-degree-91 :ARG1 销量; have-degree-91 :ARG2 高; 高; 销量 :temporal 星期; identity-91 :aspect state
  you have, the gold does not: 售出-01 :ARG0 game; game; game :mod 此; 星期 :temporal 后; 发布-01 :ARG1 game; and :op2 have-degree-91; have-degree-91 :ARG1 game; have-degree-91 :ARG2 销量; have-degree-91 :aspect state
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 接着-01 :ARG1 星期; 接着-01; 接着-01 :aspect state; 下降-02 :aspect state; 排行-01 :ARG0 销量
  you have, the gold does not: 星期 :mod 接着; 接着; 销量 :possessor game; game; 下降-02 :aspect performance; 排行-01 :ARG0 game
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: and :op2 identity-91; identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; identity-91 :ARG2 游戏; 游戏; 销量 :mod 游戏; have-degree-91 :ARG1 销量; have-degree-91 :ARG2 高; 高; identity-91 :aspect state
  you have, the gold does not: 售出-01 :ARG0 game; game; game :mod 此; and :op2 have-degree-91; have-degree-91 :ARG1 game; have-degree-91 :ARG2 销量; have-degree-91 :aspect state
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939
  you have, the gold does not: 售出-01 :ARG0 game; game; game :mod 此; 此; 游戏 :quant 73929
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  the gold has, you do not: 售出-01 :ARG1 逾-01; 逾-01 :ARG1 游戏; 游戏 :quant 80000
  you have, the gold does not: 售出-01 :ARG0 game; game; game :mod 此; 此; 售出-01 :ARG1 游戏; 游戏 :quant 逾-01; 逾-01 :ARG1 80000; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity; date-entity :year 2013; date-entity :month 7; date-entity :day 6 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :overlap 作为-02(s2)); (作为-02(s2) :overlap 交替-01(s2)); (author :full-affirmative 交替-01(s2)); (author :full-affirmative 作为-02(s2)); (game(s1) :same-entity 游戏(s2)); (来到-01(s3) :overlap 调查-01(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (individual-person(s2) :same-entity individual-person(s3)); (遇上-01(s4) :after 决定-01(s4)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (协助-02(s4) :unspecified 寻找-01(s4)); (person(s4) :full-affirmative 决定-01(s4)); (决定-01(s4) :unspecified 协助-02(s4)); (author :full-affirmative person(s4)) ... (584 more)
  you have, the gold does not: (document-creation-time :before 发布-01(s1)); (author :full-affirmative 作为-01(s2)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 遇上-01(s4)); (author :full-affirmative 决定-01(s4)); (author :full-affirmative 协助-02(s4)); (author :full-affirmative 寻找-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (遇上-01(s4) :after 杀-01(s5)); (杀-01(s5) :after 发现-01(s6)); (author :full-affirmative 包括-01(s6)); (individual-person(s4) :same-entity individual-person(s7)); (找出-01(s7) :after 发现-01(s9)); (individual-person(s6) :same-entity individual-person(s9)); (发现-01(s9) :after 使用-01(s10)); (author :full-affirmative 使用-01(s10)); (使用-01(s10) :after 杀-01(s11)); (找出-01(s7) :same-event 杀-01(s11)); (杀-01(s11) :after 发现-01(s12)); (individual-person(s9) :same-entity person(s12)); (individual-person(s12) :same-event individual-person(s13)); (带走-01(s13) :after 袭击-01(s14)); (individual-person(s16) :same-entity individual-person(s19)); (尸体(s18) :same-entity 事件(s19)); (individual-person(s7) :same-entity individual-person(s20)); (找出-01(s20) :after 发现-01(s21)); (发现-01(s21) :after 找出-01(s22)); (individual-person(s22) :same-entity individual-person(s22)) ... (42 more)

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
