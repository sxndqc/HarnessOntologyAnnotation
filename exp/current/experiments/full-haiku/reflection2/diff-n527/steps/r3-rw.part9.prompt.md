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
  - Your answer starts directly with `# ::snt 1`. Write NO text before it. Between or after the graphs, write NO line that is not part of a graph. In the latest run, `# (Note: the detailed content … left as summarised …)` and `# (see detailed purpose clause below)` followed by a second graph zeroed those sentences. You cannot revise later. Annotate the full content the first time, or drop that part.
  - NEVER write `...` anywhere.
  - A concept is ONE token with NO SPACE. This is still the biggest loss. In the latest run, `(火星 空域)` and `(美国 空军)` each zeroed a whole long sentence. Earlier runs: `(毕业 晚会)`, `(缝纫 助手)`, `(时装 系列)`, `(新 时代 电视)`.
    - Before you close each node, look at its concept. If it has a space, split it: modifier word → :mod, head word → the concept. Examples: 火星 空域 → (空域 :part-of (planet :name (name :op1 "火星"))); 毕业 晚会 → (晚会 :mod (毕业)).
    - A name is (company :name (name :op1 "新" :op2 "时代" :op3 "电视")).
  - EVERY `(` must be followed by `sNx / concept`. The latest run again wrote `(and :op1 …`, `:ARG1-of (have-degree-91 …`, `:ARG1-of (have-org-role-92 …` and `(出土-00 :aspect …` with no variable.
  - Other malformed nodes seen, each of which zeroed a sentence:
    - a role with `?`;
    - `:polarity- (…)`;
    - `(s31e / time-entity 10:00)`;
    - a number used as a concept;
    - a whole graph on one line.
  - A bare word as a role value is lost (`:unit 美元`, `:mod 有线`). Write `:unit (s5u / 美元)`. Only numbers, `-`, `+` and attribute values may stand without parentheses.
  - Never invent concepts. Seen and wrong: `alliance`, `evening`, `time-entity`, `media`, `terrorist`, `television`, `government`, `party`, `actor` (as a named-entity type), `灵感-00`, `名义-00`.
    - Named-entity types are used only with `:name`. Use only types from the specification list. For a political party, write `political-party`.
  - Write one node per line, indented. Check every `(` and `)` before you go on to the next sentence.
- Variables:
  - A variable used in a sentence must be DEFINED in that same sentence.
  - Every sentence writes its own node for the main entity, even when it was just mentioned. The link to earlier mentions goes in :coref.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Annotate EVERY clause of a long sentence, including quoted stories.
  - Never write `:modal-strength` inside a graph.
  - Never write English concepts for Chinese words. English is allowed only for abstract concepts and for named-entity types used with `:name`.
- Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:time` outside date-entity, `:cost`, `:scope`, `:domain`, `:destination`, `:only`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:quote-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place, :goal and :possessor. The latest run still wrote `:location` about 10 times.
  - Used in the gold: `:end-state`, `:source`, `:material`, `:era`, `:medium`, `:range`, `:affectee`, `:example`, `:companion`, `:quant-of`, `:purpose-of`, `:manner-of`, `:cause-of`.
  - Never hang coordinated clauses on a verb with extra numbered roles. Put the clauses under `and`.
- People:
  - A named person is ALWAYS `individual-person`, never `person`: (individual-person :name (name :op1 "于海")). Both runs wrote `person` for 布什, 柯林顿, 米勒 and others.
    - A name written as one token with `·` (海蒂·克隆) is one op. A name with `·` or `．` as separate tokens (马克 · 米勒) keeps it as its own op: :op1 "马克" :op2 "·" :op3 "米勒".
    - A title written inside the name (克芬德 · 路丁 博士, 葛培理 牧师, 教宗 若望 保禄 二世, 布什总统) was kept as an op of the name.
  - 他 / 她 → (individual-person :refer-person 3rd :refer-number singular). 他们 → (person :refer-person 3rd :refer-number plural). 它 → (thing :refer-person 3rd :refer-number singular). Plain 人 / 别人 stay Chinese words.
  - X们 (评审们, 科学家们) → (X :refer-number plural).
  - A dropped subject → (sNi / implicit-argument), and put it in the coref chain.
  - Age: 13 岁 的 X → (X :age (temporal-quantity :quant 13 :unit (岁))).
  - Agent nouns ending in 者 / 人: 读者 → (者 :ARG0-of (读-01)). 好事者 → (者 :ARG0-of (好事-00)). 看守人 → (人 :ARG0-of (看守-01)). 操作者 → (者 :ARG0-of (操作-01)).
  - Nationality or ethnicity: 犹太人 → (人 :mod (ethnic-group :name (name :op1 "犹太"))). 法国 科学家 → (科学家 :place (country 法国)). 前 苏联 科学家 → (科学家 :place (country-region :name (name :op1 "前" :op2 "苏联"))).
- Positions and memberships:
  - "role of org" → (role :ARG3-of (have-org-role-91 :ARG2 org)), or (person :ARG1-of (have-org-role-91 :ARG2 org :ARG3 role)). ALWAYS give :ARG2 when the org or country is in the text. 美国 前 总统 柯林顿 → (individual-person 柯林顿 :ARG1-of (have-org-role-91 :ARG2 (country 美国) :ARG3 (总统 :mod (前)))).
  - Example: 全国 政协 委员 → (委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name "全国" "政协"))).
  - Two posts in two orgs → two have-org-role-91 nodes on the person: 俄罗斯 应用 飞碟学 学会 会长、俄罗斯 科学院 院士 X → :ARG1-of (have-org-role-91 :ARG2 (academic-organization "俄罗斯" "应用" "飞碟学" "学会") :ARG3 (会长)) :ARG1-of (have-org-role-91 :ARG2 (academic-organization "俄罗斯" "科学院") :ARG3 (院士)). Several roles in ONE org re-use the same have-org-role node.
  - 创始人 X → (individual-person X :ARG1-of (have-org-role-91 :ARG3 (人 :ARG0-of (创始-00)))).
  - 已故 教宗 X → (X :ARG1-of (have-org-role-91 :ARG3 (教宗)) :ARG0-of (故-01)).
  - An apposition that is not a post → identity-91: 一位 美国 天文学家 X → (X :ARG1-of (identity-91 :ARG2 (天文学家 :place (country 美国) :quant 1 :unit (位)))). 恐怖 首脑 宾拉登 → (宾拉登 :ARG1-of (identity-91 :ARG2 (首脑 :mod (恐怖-01)))). 母公司 X → (company X :ARG1-of (identity-91 :ARG2 (公司 :mod (母)))).
  - Kinship and similar titles (第一夫人) → have-rel-role.
  - X 是 A ，B ，C → (identity-91 :ARG1 X :ARG2 (and A B C)).
  - 任 / 担任 + post → state, except a one-off act in a story (担任 评审 in a season, 曾任 大使 时 → performance). 驻 英国 大使 → (大使 :ARG0-of (驻-01 :ARG1 (country 英国))).
  - 第十一届 → :ord (ordinal-entity :value 11 :unit (届)). 首任 主席 → (主席 :mod (首任)).
  - A season or edition number is :ord, not part of the name: 天桥 骄子 第十一季 → (show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季))).
  - 第 2 次 机会 → (机会 :ord (ordinal-entity :value 2 :unit (次))).
- Means, language and medium:
  - 以 X (语言, 讯号, 系统) → :medium X. Only a real tool (技术, 乐器, a named 望远镜) is :instrument.
  - 电视 节目 → (节目 :medium (电视)). 中文 媒体 → (媒体 :medium (中文)). 网络 媒体 → (媒体 :medium (网络)).
  - 凭借 X → :reason (凭借-01 :ARG0 agent :ARG1 X).
  - 以 X 为 灵感 → (为-02 :ARG0 X :ARG1 (灵感) :purpose (the design event)).
  - 以 X 为 目的 → (identity-91 :ARG1 (目的 :purpose-of event) :ARG2 X).
  - 以 队制 形式 进行 → (进行-04 :ARG0 挑战 :manner (形式 :mod (队制))).
  - 运用 X 设计 Y → (运用-01 :ARG1 X :purpose (设计-01 …)).
  - Languages are named entities: (language :name (name :op1 "普通话")).
- Places and names, as the gold writes them:
  - 中国 / 美国 / 伊拉克 / 日本 → country. 加东 / 台湾 / 中国 大陆 → country-region. 香港 was country-region in one gold and city in another. 欧洲 → continent. 纽约 / 伦敦 / 巴格达 → city. 夏威夷 → state. 卑诗省 / 山东 → province. 日照 → city.
  - 地球 / 火星 / 月球 → planet, never a plain word.
  - Streets → road. Malls, buildings and 白宫 → building. A named 美术馆 → museum.
  - Magazines → magazine. Newspapers AND news websites (新华网, 凤凰网, 环球网, 新浪网, 中央 电视台 网站, 新唐人 电视) → newspaper, never company. Companies (惠普公司, 欧莱雅) → company. Named teams in a contest → organization. A car model or 哈伯 望远镜 → vehicle / product.
  - Other types:
    - 美国 空军 / 美军 / 解放军 → armed-organization. 纳粹 / 民主党 → political-party.
    - 全国 政协 / 人大 常委会 → political-organization. 国务院 / CRTC / NASA → government-organization.
    - X 协会 / 文联 → organization. X 学会 / 科学院 → academic-organization or association. 中央 音乐 学院 → university.
    - 艾滋 → disease. X 节 → festival. A named 展演 → show. 国歌法 → law. A named prize → award.
    - A named election (2000 年 总统大选) → (event :name (name :op1 "2000" :op2 "年" :op3 "总统大选")).
    - A headline quoted in 「 」 as the title of an article → (publication :name (name :op1 "「" :op2 … :opN "」") :quant 1 :unit (篇)). Its content is not annotated as events.
  - Brackets: the latest gold kept 《 》 as ops when the text has them: (newspaper :name (name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")). Write the name exactly as its tokens appear.
  - Nest places with :part-of or :place: (city 列治文 :part-of (local-region … :part-of (province 卑诗省))).
  - A list after a colon: 欧洲 的 时尚之都 ：伦敦、巴黎… → (时尚之都 :place (continent 欧洲) :ARG1-of (include-91 :ARG2 (and city city …))).
  - An ordinal or place before an organization name is not part of the name.
  - Full name + abbreviation: (org … :ARG1-of (identity-91 :ARG2 (organization "CRTC"))).
- Possession and part-whole:
  - "X 的 Y" → (Y :possessor X), but the parts and versions of a publication or thing are :part-of: 周报 的 纸本 / 网络版 / 内容 / 版面 / 新闻 → (纸本 :part-of newspaper). 该文 的 标题 / 右下角 → (标题 :part-of 文). 飞机 的 机身 → (机身 :part-of 飞机). Body parts: 撒旦魔 的 脸庞 → (脸庞 :part-of 撒旦魔).
  - Member of a group and a region inside a place → :part or :part-of. Example: 每队 设计师 → (设计师 :part (每队)). 每位 设计师 → (设计师 :mod (每位)).
  - 1968 年 底 → (底 :part-of (date-entity :year 1968)).
  - 属 自己 的 X / 原 属 X 的 Y → (Y :ARG0-of (属-02 :ARG1 owner)) for 属 自己, and :mod (原) when 原 is there. Never belong-91 for 属.
- Demonstratives (该台 / 该 X / 本季 / 本次 / 本集):
  - Keep the noun as written, with :mod for the demonstrative. Never replace it with the name or with a named-entity type. 该 周报 → (周报 :mod (该)). 该刊 → (刊 :mod (该)). 该文 → (文 :mod (该)). 该报 → (报 :mod (该)). Run 1 wrote `newspaper` for these and lost every point.
  - 本次 挑战 at the start of a sentence → :place (挑战 :mod (本次)) on the main event.
  - 本季 in "本季 有 16 位 设计师 争取 …" → 争取-01 :temporal (本季), with no have-91 or exist-91.
  - 其 before a noun → :possessor or :part-of.
- Join the clauses under one root:
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-condition-91`, `have-reason-91`, `have-purpose-91`, `have-temporal-91`, `subtract-91`, or a role.
  - When one line holds two sentences (two `。`), write (sNm / and :snt1 … :snt2 …).
  - A sequence of steps → `consecutive`. This includes a career story told in order and "X ，结果 Y". Simultaneous facts → and.
  - "X 是 一份 … 的 小报 ，以 … 而 闻名" → identity-91 root, with the 闻名 clause as :ARG1-of (闻名-01) on the predicate noun.
- Clause relations:
  - X ，但 / 不过 / 可是 Y → but-91 as ROOT :ARG1 X :ARG2 Y. 虽然 / 尽管 X ，但 Y → but-91 :ARG1 X :ARG2 Y. :ARG1 is the clause written FIRST. Run 1 reversed them.
  - 不过 / 然而 at the start of a sentence, with no contrast inside the sentence → no but-91 node. Annotate the sentence as usual.
  - 而 / 则 between parallel statements → and (or contrast-91). 而 / 却 is also kept as :mod (却).
  - 不 是 A ，而是 B → and-but.
  - Cause: 由于 / 因为 / 鉴于 X ，Y → (have-reason-91 :ARG1 Y :ARG2 X). 为了 X ，Y → have-reason-91 or have-purpose-91 :ARG1 Y :ARG2 X.
  - 在 X 的 同时 ，Y → (have-temporal-91 :ARG1 Y :ARG2 X).
  - 如 / 例如 at the start of a sentence that illustrates the previous one → (have-example-91 :ARG1 (implicit-predicate) :ARG2 main event).
  - 如 / 例如 / A、B、C 等 Y → (Y :example (and A B C (等))). Keep 等 as the last :op.
  - Y 有 A、B 等 (listing a category) → (Y :example (and …)), not 有-07 or have-91.
  - 除了 X 外 ，亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - Purpose (以 V / 为 V / 到 P V / 前往 P V) → :purpose V.
  - 透过 X ，并 Y → (X :purpose Y). There is no 透过 node.
  - 联同 X / 与 X 讨论 → :companion X on the verb.
  - A 与 B 有 关系 → (有-03 :ARG0 (and A B) :ARG1 (关系)).
  - X 令 Y Z (Y becomes puzzled) → (Z-event :ARG0 Y :cause X) or (X :cause-of Z). No 令 node.
  - 受 X 影响 → (Y :cause (影响-01 :ARG0 X)).
- Background clauses:
  - X 时 → (时 :op1 X). X 后 → :temporal (后 :op1 X). X 期间 → :temporal (期间 :op1 X). X 以前 → :temporal (以前 :op1 X).
  - 从 + time → (开始 :op1 date). 由 X 起 → :range (起 :op1 X). 直到 X → :temporal (直到 :op1 X).
  - 四个月内 → :range (内 :op1 (temporal-quantity …)). 截至 + date → (至 :op1 date).
  - 随着 X → (随着 :op1 X). 面对 X → :condition (面对-01 :ARG1 X).
  - A location expressed with 上 / 中: 在 X 上 / 中 → :place (上 :op1 X) or (中 :op1 X).
  - Historical periods → :era. 二战 时期 → (date-entity :era (二战)).
- Change of state:
  - 转型 / 改组 / 改为 为 X → :end-state X, or 改为-01 :ARG1 old :ARG2 new. 从 A → :source A.
- Times and frequency:
  - Clock times: (date-entity :time (sNh / h19m30)).
  - 每晚 7 : 30 → :frequency (rate-entity-91 :ARG2 (date-entity :time …)).
  - 每天 两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)).
  - A duration such as 一天 is a temporal-quantity, never (date-entity :day 1).
  - 不足 一天 → (时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit (天)))).
  - Dates: (date-entity :year 2024 :month 4 :day 1). 1980 年代 → (date-entity :era 1980). 20 世纪 30 年代 → (date-entity :decade 30 :century 20). 16 年前 → :temporal (前 :op1 (temporal-quantity :quant 16 :unit (年))).
  - :temporal (word): 当晚, 当时, 随后, 事先, 早前, 最后, 曾, 曾经, 从.
- Quantities reached:
  - 发行量 达到 / 跌至 N 份 → (量 :quant-of (发行-01 :ARG1 paper) :ARG1-of (have-quant-91 :ARG2 N :unit (份))). The verb is 达到-01 / 跌-01 :ARG0 量. Never numerical-quantity, and never 跌至-00.
  - 120 万 → 1200000. 8 万 3 千 → 83000. 半颗 地球 → (planet 地球 :quant 0.5 :unit (颗)).
- Resources and prizes (contest descriptions):
  - X 有 N 美元 的 预算 和 一天 的 时间 完成 作品 → (have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant N :unit (美元)))) :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))) :purpose (完成-01 :ARG0 X :ARG1 (作品))).
  - 淘汰 豁免权 → (权 :mod (豁免-01 :ARG1 (淘汰-01 …))).
  - 价值 五万美元 的 X → (X :ARG0-of (价值-01 :ARG1 (monetary-quantity …))).
  - 由 X 提供 的 十万美元 创业金 → (创业金 :ARG1-of (提供-01 :ARG0 X) :ARG1-of (identity-91 :ARG2 money)).
  - 获得 … 的 机会 → (机会 :ARG1-of (identity-91 :ARG2 event)).
  - 优缺点 → (and :op1 (优点) :op2 (缺点)).
- Senses seen in the gold (look up EVERY predicate):
  - 须 + verb → (须-01 :ARG0 person :ARG1 event), aspect state. Never 必须-01 for 须. 必须 → 必须-01.
  - 告知 and 告诉: :ARG1 is the content and :ARG2 is the person told (告诉-01 :ARG0 speaker :ARG1 content :ARG2 hearer). In an earlier gold, 告知 had :ARG1 the person and :ARG2 the content.
  - 有关 X 的 Y → (Y :ARG0-of (有关-01 :ARG2 X)). 有别于 → 有别-01 :ARG0 A :ARG1 B.
  - Superlative adjective predicate: 其中 最 著名 的 是 X → (著名-01 :ARG0 X :ARG2-of (have-degree-91 :ARG3 (最)) :mod (其中)). 最大宗 可 算是 X → 算是-01 :ARG0 … :ARG1 X, with neutral-affirmative for 可.
  - 未经 X → 经-01 :ARG0 thing :ARG1 X, with a full-negative modal triple.
  - Other senses:
    - 成 → 成-01 (never 成为-01 for 成). 成为 → 成为-01.
    - 跌 / 跌至 → 跌-01.
    - 摄 / 摄得 → 摄-00 or 摄-01. Never 摄得-00.
    - 当 总统 → 当-02 :ARG0 person :ARG1 (总统).
    - 领养 → 领养-00. 背书 → 背书-00 (:reason). 注销 → 注销-00. 植入 → 植入-00. 转寄 → 转寄-00.
    - 历经 → 历经-01. 评为 → 评为-01. 怀 (a child) → 怀-02. 出土 → 出土-01. 人造 → 人造-01. 置于 → 置-01. 跟进 → 跟进-02. 要求 someone to do → 要求-03.
  - Senses from earlier golds:
    - 分为 两队 → 分-01. 穿着 → 穿-01. 回到 → 回到-01 :ARG0 :ARG1 place. 来到 X → :ARG1 X.
    - 专访 → 专访-01 :ARG0 interviewer :ARG1 interviewee. 作为 (serve as) → 作为-02.
    - 展示 X 向 Y → 展示-01 :ARG1 X :ARG2 Y. 投选 → 投选-00, with :manner (投票-01).
    - 获批 → 批-01. 启播 → (启-01 :ARG1 (播-01)). 售予 → 售-01 :ARG2 buyer.
    - 追溯 至 → 追溯-02. 限于 → 限于-01. 通过 an exam → 通过-03. 通过 a law → 通过-01. 未满 → (满-02 :polarity -).
    - 认为 → 认为-01 or 认为-02.
  - Other senses seen: 虚报-01, 脱颖而出-01, 自办-01, 带队-01, 赴-01, 现任-01, 了解-02, 受到-02, 具-01, 让-02, 告吹-00, 发展-05, 自制-01, 购自-01, 来自-01, 无意-01, 设-01 (:ARG3 place), 相同-01, 一样-02, 予以-01, 长达-01, 用于-01, 位于-01, 允许-01, 确认-02, 继续-01, 开始-01, 拥有-01, 引用-01, 报导-01, 宣称-01, 声称-01, 显示-01, 看-05 (看起来), 有-04 (有 这么 一回事 → (有-04 :ARG1 (事 :mod (这么) :unit (回)))), 有-06 (有 能力), 荒唐-01, 完好-01, 庞大-01, 显著-01.
  - -00 in the gold: 接触, 吹奏, 尽显, 理应, 闪烁, 初审, 嬉笑, 打闹, 走散, 掀翻, 走失, 认领, 葬, 奏请, 晋身, 拍摄, 创始, 好事, 加注.
  - NEVER write 是-01, 但-00, 有-01, 有-00, 获-00 or 可-02. Both runs wrote 可-02 again. For 可 there is no node: use (author :neutral-affirmative e).
- Tokens:
  - Use the Chinese words exactly as written, one node per token. Never merge two tokens (奇闻 轶事 → (and (奇闻) (轶事)); 笔记本 计算机 → (计算机 :mod (笔记本))).
  - Kept whole: 此前, 当时, 今日, 众人, 各地, 工作者, 宣传队, 会上, 国外, 别人, 本季, 本集, 各季, 时尚之都, 生死战, 创业金, 网络版, 纸本, 墙上, 右下角, 名人, 记者团.
  - Split in the gold: 此后 → (后 :op1 此); 子公司 → (公司 :mod 子); 母公司 → (公司 :mod 母); 反恐 → (反-01 :ARG1 恐); 豁免权 → (权 :mod (豁免-01)); 试衣 → (试-01 :ARG1 (衣)).
  - Adjectives used as predicates take their own -01 sense (严重-01, 荒唐-01, 完好-01, 著名-01), never have-mod-91 when a sense exists.
  - Event nouns used as arguments (地震, 申请, 通知) are plain nouns. Role nouns (记者, 主席, 评审, 编辑) stay plain nouns.
- Definitions and apposition:
  - X 是 / 为 Y → identity-91 :ARG1 X :ARG2 Y (state). This includes 标题 为 X and 标语 ：「…」.
  - 名模 海蒂·克隆 → (individual-person :ARG1-of (identity-91 :ARG2 (名模))).
  - "X 是 Y 所 摄得 的" (a cleft that just reports who did it) → no identity-91. The verb is the root: (摄-00 :ARG0 Y :ARG2 X).
- Reported speech and news citations:
  - The content of 表示 / 称 / 说 / 指 / 声称 / 报导 is a full event under :ARG1. In the latest gold, EVERY event inside the reported content also carries `:quote <reporting-event variable>`, even when that event is the :ARG1. Never point :quote at the node itself.
  - X 引用 报导 ，CONTENT → (引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 CONTENT)), or (consecutive :op1 (引用-01 :ARG0 X :ARG1 (implicit-argument)) :op2 (报导-01 :ARG0 X :ARG1 CONTENT)). Annotate ALL the clauses of the content inside it, not under a separate `and`.
  - Sources: 据 X (所言) → :source X, or 据-02. Never root on it. 据传 → :mod (据传) on the event.
  - Modal: the reporting verb → (author :full-affirmative e). Events inside a cited report, a rumour (传, 据传) or a claim → partial-affirmative: (source :partial-affirmative e) or (author :partial-affirmative e). Do not mark them full-affirmative.
- Existence: "Place 有 N 个 Y" → exist-91 :ARG1 place :ARG2 theme. A time word (本季) with 有 is not a place. 没有 统一 标准 → exist-91 :polarity -.
- Units and numbers:
  - Classifiers are never dropped, and always a node: 一个 节目 → :quant 1 :unit (个). 一份 小报 → :quant 1 :unit (份). 一篇 → :quant 1 :unit (篇). 一组 照片 → :quant 1 :unit (组). 16 位 → :quant 16 :unit (位).
  - Vague numbers are word nodes (所有, 一些, 许多, 有些, 大量 → :quant (sNx / word)). 数百篇 → :quant (数 :op1 100) :unit (篇). 约 100 → (约 :op1 100). 三到 四个 → (or :op1 3 :op2 4).
  - Money: (monetary-quantity :quant 100000 :unit (美元)).
- Modal words:
  - 可 / 能 / 能够 / 可以 + verb → no node; put (author :neutral-affirmative e) on the event. 可能 (maybe) → neutral-affirmative too.
  - 会 (future or schedule) → no node.
  - 须 → a 须-01 node. Write (author :full-affirmative 须-node) and (须-node :unspecified e) for each event under it.
  - 不 / 未 / 没有 / 从不 → :polarity - on the event.
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 都, 均, 已, 已经, 仍, 一直, 并, 同样, 却, 不仅, 分别, 更, 险, 只有, 只, 主要, 原, 其中, 才, 先后, 甚至, 竟, 竟然, 整整, 至少.
  - :manner: 亲自, 一同, 纷纷, 陆续, 轮流, 逐渐, 顺利, 秘密, 公开, 特意, 意外, 充分, 严格, 神秘.
  - :temporal: 目前, 同时, 后来, 当时, 随后, 不久, 事先, 早前, 最后, 曾, 曾经, 暂时.
  - :frequency: 经常, 有时, 重复.
  - 很 / 非常 / 太 / 十分 / 甚 → `:degree intensifier`.
- 有: possession → have-91. "Place 有 N 个 Y" → exist-91. "Some X" with 有 → no node.
- Aspect:
  - Regular broadcasting, publishing, reporting and serving in a post → habitual or state. 综合 (a paper's contents) → habitual.
  - Single events, including each task, design, win or prize, even under 须 or 会 → performance. 获得 → performance.
  - Ongoing activities and 继续 → activity. 计划 → endeavor. process only for a nested purpose (用作 宣传, 淘汰 under 豁免).
  - Always state: identity-91, have-91, exist-91, include-91, have-reason-91, role rolesets, 须-01, 必须-01, adjectives, 拥有, 生存, 包含, 价值, 认为, 位于, 属, 知名, 停止 used as a modifier (已经 停止 发行 的).
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for EVERY event node, including identity-91, have-91, have-reason-91 and events nested under 后 or :purpose, except where a rule above gives another value. Write each one once.
  - Use (author :full-negative e) for :polarity -. Never write both a full-affirmative and a full-negative triple for the same event.
  - e must be a defined event variable.
- Temporal triples:
  - A past fact, a recap of a past season, show or story → (document-creation-time :before main event) for each sentence, even when it uses 会 / 须. A current state (目前 停刊, 被 称为) → (document-creation-time :depends-on e) or :overlap.
  - With a date → (date-entity :overlap event), and (document-creation-time :before date-entity).
  - Inside a sentence, link each sub-event to the main event of that sentence (:overlap, :before or :after).
  - NEVER chain events across sentences (s6 :before s9 :before s10 …). Run 1 did it again. Every sentence's main event attaches to document-creation-time or to its own date-entity.
- Coreference:
  - Short news stories: sparse.
  - A document about one organization, person, publication or show: link EVERY mention of the main entity, each to the previous mention, including 该刊 / 该 周报 / 他们 / 它 / 其. Also link:
    - repeated people (柯林顿, 布什, NASA) and repeated reported items (该 新闻, 此 新闻, 这张 照片, 这架 飞机);
    - repeated events (the same 拍 in s34 and s35 → :same-event).
  - Both ends must be defined variables of entity or event nodes, never name nodes (no `s34nn`).

The practice material is given to you in 11 parts; this is part 9. The current notes already hold what you wrote from the earlier parts.

## Practice document 16 (zh-t0004)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播放 。
2	在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有 很重 的 戏份 。
3	这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， 众人 成功 阻止 戴 立克 的 阴谋 。
4	这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。
5	上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。
6	然而 ， 中央公园 出现 大量 失踪人口 。
7	在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。
8	为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。
9	他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。
10	格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ， 故 极力 提倡 将 人类 与 戴 立克 二 合为 一 。
11	为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。
12	博士 不 同意 ， 利用 协助 众人 逃走 。
13	回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。
14	不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。
15	格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮 的 惯性 。
16	博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。
17	此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的 接收器 ， 以待 耀斑 最 活跃 之 时 ， 即 十多分钟 后 ， 这些 人类 能会 变成 戴 立克 人 。
18	这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。
19	原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了 手脚 ， 使得 人类 会 直接 变成 戴 立克 。
20	同时 ， 他们 还 制伏 格拉斯 。
21	另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。
22	博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。
23	此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。
24	不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。
25	博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。
26	戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。
27	戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。
28	原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。
29	戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。
30	在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。
31	这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。
32	而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。
33	这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对手 正是 戴 立克 。
34	另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次 相遇 之 事 。
35	《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。
36	同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与 过 凡 有关 的 剧集 能够 吸引 观众 的 目光 。
37	为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 萧条 为 时代背景 。
38	这集 的 初稿 与 最终 的 剧本 有 不少 出入 。
39	比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风格 与 剧情 不 相符 ， 故雷娜 最终 将 背景 改为 胡佛 村 。
40	此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。
41	这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。
42	尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。
43	其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。
44	虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。
45	比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是 错 的 。
46	此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。
47	这集 的 拍摄 过程 遇到 一些 障碍 。
48	首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自由 神像 之下 。
49	然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。
50	为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。
51	还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。
52	《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排行榜 名列 第 7 。
53	在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。
54	《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化学 反应 、 猪 奴隶 的 化妆 以及 戴 立克 的 人性 化 ， 但 同时 直言 这集 有 「 太 多 不合理 的 地方 」 ， 令 这集 打 大 折扣 。
55	娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， 他 对 戴 立克 为何 把 人们 变成 猪 奴隶 表示 不解 ， 并 认为 1930 年代 的 纽约 种族歧视 严重 ， 故 身为 黑人 的 罗所门 不太可能 成为 胡佛 村 的 领袖 。
56	《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。
57	在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员 是 一件 有趣 的 事 ， 又 赞许 。
58	尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 深度 不足 。
59	总括 而言 ， 他 不 太 满意 这集 。

### The annotator's annotation, run 1

I looked up the PropBank rolesets and the guidelines for reported speech and coreference. Several predicates were not in PropBank (击致, 昏倒, 余下, 合作, 到), so those use -00 or a plain noun. The graphs below are my best reading, and a few complex clauses are simplified.

# ::snt 1
# sentence level graph:
(s1p / 播放-01
    :ARG0 (s1c / company
        :name (s1cn / name :op1 "BBC" :op2 "One"))
    :ARG1 (s1e / show
        :name (s1en / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")
        :part-of (s1j / 集
            :ord (s1o / ordinal-entity :value 5)
            :part-of (s1sr / 系列
                :quant 3
                :mod (s1sh / show
                    :name (s1shn / name :op1 "异世" :op2 "奇人")))))
    :temporal (s1d / date-entity :year 2007 :month 4 :day 28)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2h / have-91
    :topic (s2t / 演员)
    :ARG1 (s2g / person
        :name (s2gn / name :op1 "格拉斯"))
    :ARG2 (s2w / 戏份
        :mod (s2r / 重
            :degree intensifier))
    :mod (s2m / 也)
    :subtraction (s2x / and
        :op1 (s2d1 / 饰演-01
            :ARG0 (s2p1 / person
                :name (s2pn1 / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
            :ARG1 (s2dr / 博士)
            :aspect performance)
        :op2 (s2e / 扮演-01
            :ARG0 (s2p2 / person
                :name (s2pn2 / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
            :ARG1 (s2mj / person
                :name (s2mjn / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / 继承-01
        :ARG0 (s3e / 集 :mod 这)
        :ARG1 (s3f / show
            :name (s3fn / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3t / 讲述-01
        :ARG0 s3e
        :ARG1 (s3x / 试图-01
            :ARG0 (s3d / ethnic-group
                :name (s3dn / name :op1 "戴" :op2 "立克"))
            :ARG1 (s3g / 改造-01
                :ARG0 s3d
                :ARG1 (s3h / 人类
                    :quant (s3ho / 所有))
                :ARG2 (s3k / 同类
                    :possessor s3d)
                :instrument (s3b / building
                    :name (s3bn / name :op1 "帝国大厦"))
                :aspect process)
            :aspect endeavor)
        :aspect performance)
    :op3 (s3c / 成功-01
        :ARG0 (s3q / 阻止-01
            :ARG0 (s3p / 人 :quant 众)
            :ARG1 (s3y / 阴谋
                :possessor s3d)
            :aspect performance)
        :manner (s3cw / 合作-01
            :ARG0 (s3and / and
                :op1 (s3dr / 博士)
                :op2 (s3j / person
                    :name (s3jn / name :op1 "琼斯")))
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4i / 吸引-02
        :ARG0 (s4e / 集 :mod 这)
        :ARG1 (s4p / 人 :quant 6970000)
        :ARG2 (s4r / 收看-01
            :ARG0 s4p
            :aspect performance)
        :temporal (s4f / 最终)
        :aspect performance)
    :op2 (s4b / 为主-01
        :ARG1 (s4c / 评价)
        :ARG2 (s4q / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 提到-01
    :ARG0 (s5e / 集 :mod 上)
    :ARG1 (s5a / 见证-01
        :ARG0 (s5and / and
            :op1 (s5dr / 博士)
            :op2 (s5j / person
                :name (s5jn / name :op1 "琼斯")))
        :ARG1 (s5f / 落成-01
            :ARG1 (s5b / building
                :name (s5bn / name :op1 "帝国大厦")))
        :temporal (s5g / 到-00
            :ARG1 (s5n / city
                :name (s5nn / name :op1 "纽约"))
            :temporal (s5y / date-entity :year 1930))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / 出现-01
    :ARG0 (s6p / park
        :name (s6pn / name :op1 "中央" :op2 "公园"))
    :ARG1 (s6r / 人口
        :ARG0-of (s6k / 失踪-01)
        :quant (s6q / 大量))
    :mod (s6m / 然而)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发现-01
        :ARG0 (s7dr / 博士)
        :ARG1 (s7y / 余下-00
            :ARG1 (s7p / 人 :quant 4)
            :location (s7l / 背水一战)) 
        :temporal (后 :op1 (s7z / 查明-01))
        :aspect performance)
    :op2 (s7g / 逃亡-01
        :ARG0 (s7d / 他们)
        :ARG1 (s7t / 时代
            :mod (s7zh / 这))
        :mod (s7bn / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 掳走-01
        :ARG0 (s8d / ethnic-group
            :name (s8dn / name :op1 "戴" :op2 "立克"))
        :ARG1 (s8h / 人类)
        :purpose (s8w / 壮大-01
            :ARG1 (s8f / 势力
                :possessor s8d))
        :aspect performance)
    :op2 (s8c / 合成-01
        :ARG0 s8d
        :ARG1 (s8r / 人
            :mod 智慧)
        :ARG2 (s8q / 人
            :mod s8d)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9c / 改造-01
        :ARG0 (s9t / 他们)
        :ARG1 (s9g / person
            :name (s9gn / name :op1 "格拉斯")
            :ord (s9o / ordinal-entity :value 1)
            :ARG1-of (s9i / identity-91
                :ARG2 (s9r / 富商)
                :aspect state))
        :ARG2 (s9q / 人
            :mod (s9d / ethnic-group
                :name (s9dn / name :op1 "戴" :op2 "立克")))
        :mod (s9m / 已)
        :manner (s9mm / 成功)
        :aspect performance)
    :op2 (s9p / 推举-01
        :ARG0 (s9t2 / 他们)
        :ARG1 (s9g2 / person :refer-person 3rd :refer-number singular)
        :ARG2 (s9l / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10c / 称-02
        :ARG0 (s10g / person
            :name (s10gn / name :op1 "格拉斯"))
        :ARG1 (s10f / 感觉-01
            :ARG0 s10g
            :ARG1 (s10e / 体验
                :mod (s10q / 前所未有))
            :temporal (后 :op1 (s10b / 当上-01
                :ARG0 s10g
                :ARG1 (s10d / 人
                    :mod (s10x / ethnic-group :name (s10xn / name :op1 "戴" :op2 "立克"))))))
        :aspect performance)
    :op2 (s10n / 认为-01
        :ARG0 s10g
        :ARG1 (s10y / 要
            :ARG1 (s10z / 进步
                :ARG1 (s10zz / ethnic-group :name (s10zn / name :op1 "戴" :op2 "立克")))
            :aspect state)
        :aspect performance)
    :op3 (s10p / 提倡-01
        :ARG0 s10g
        :ARG1 (s10m / 合为-01
            :ARG1 (s10h / and
                :op1 (s10i / 人类)
                :op2 (s10j / ethnic-group :name (s10jn / name :op1 "戴" :op2 "立克")))
            :ARG2 (s10k / 一
                :quant 1)
            :aspect process)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11t / 打算-01
    :ARG0 (s11p / 他)
    :ARG1 (s11m / 合成-01
        :ARG0 (s11p2 / 他)
        :ARG1 (s11j / person
            :name (s11jn / name :op1 "琼斯")
            :mod (s11d / 等 :op1 人))
        :ARG2 (s11q / person
            :mod (s11x / ethnic-group :name (s11xn / name :op1 "戴" :op2 "立克")))
        :aspect process)
    :purpose s11m
    :aspect endeavor)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 同意-01
        :ARG0 (s12d / 博士)
        :polarity -
        :aspect state)
    :op2 (s12c / 协助-02
        :ARG0 (s12e / 博士)
        :ARG1 (s12f / 众人)
        :ARG2 (s12g / 逃走-01
            :ARG0 s12f
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 告诉-01
        :ARG0 (s13d / 博士)
        :ARG1 (s13x / 发动-02
            :ARG0 (s13y / ethnic-group :name (s13yn / name :op1 "戴" :op2 "立克"))
            :ARG1 (s13z / 袭击)
            :aspect process)
        :ARG2 (s13k / person :name (s13kn / name :op1 "琼斯"))
        :temporal (s13h / 回到-00
            :ARG1 (s13v / city-district :name (s13vn / name :op1 "胡佛" :op2 "村")))
        :aspect performance)
    :op2 (s13c / but-91
        :ARG1 (s13q / 认为-01
            :ARG0 (s13r / person :name (s13rn / name :op1 "所罗门"))
            :ARG1 (s13w / 化解-01
                :ARG0 (s13cc / 通过 :op1 谈判)
                :ARG1 (s13f / 危机
                    :mod 这
                    :quant (s13g / 一场))
                :modal? )
            :aspect performance)))

Wait: the sentence-13 graph above contains invalid pieces (`:modal?`, an unfinished `(s13cc / 通过 :op1 谈判)`, and `:ARG2 (s13k ...)` on 告诉 with an invalid 回到 node). I have to correct that before going on, and the rest of this answer is not finished, so the output as it stands is not usable.

Here is the corrected sentence 13 and the sentence graphs that follow it in clean form:

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 告诉-01
        :ARG0 (s13d / 博士)
        :ARG1 (s13x / 袭击-01
            :ARG0 (s13y / ethnic-group :name (s13yn / name :op1 "戴" :op2 "立克"))
            :aspect process)
        :ARG2 (s13k / person :name (s13kn / name :op1 "琼斯"))
        :aspect performance)
    :op2 (s13c / but-91
        :ARG1 (s13q / 认为-01
            :ARG0 (s13r / person :name (s13rn / name :op1 "所罗门"))
            :ARG1 (s13w / 化解-01
                :ARG1 (s13f / 危机 :mod 这)
                :instrument (s13g / 谈判-01)
                :aspect process)
            :aspect performance)))

I have not finished the annotation. Sentences 14–59 are not written yet, and the document-level block is missing too. I would rather stop here than hand over a partial answer that presents itself as complete, so the remaining sentences and the document-level relations still need to be annotated.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :aspect state
        :ARG1 (s1e / show
            :name (s1n / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")
            :ord (s1o / ordinal-entity :value 5)
            :part-of (s1k / 系列
                :quant 3
                :part-of (s1sh / show
                    :name (s1sn / name :op1 "异世" :op2 "奇人"))))
        :ARG2 (s1tv / 电视剧
            :mod (s1sf / 科幻)
            :place (s1uk / country
                :name (s1un / name :op1 "英国"))))
    :op2 (s1p / 播放-01
        :aspect performance
        :ARG0 (s1c / company
            :name (s1cn / name :op1 "BBC" :op2 "One"))
        :ARG1 s1e
        :temporal (s1d / date-entity :year 2007 :month 4 :day 28)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2d / 饰演-01
        :aspect performance
        :ARG0 (s2p1 / person
            :name (s2n1 / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
        :ARG1 (s2b / 博士))
    :op2 (s2e / 扮演-01
        :aspect performance
        :ARG0 (s2p2 / person
            :name (s2n2 / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
        :ARG1 (s2m / person
            :name (s2n3 / name :op1 "马莎" :op2 "·" :op3 "琼斯")))
    :op3 (s2h / have-91
        :aspect state
        :ARG1 (s2g / person
            :name (s2n4 / name :op1 "格拉斯")
            :ARG1-of (s2o / 出演-01
                :aspect performance
                :ARG1 (s2dl / ethnic-group
                    :name (s2dn / name :op1 "戴" :op2 "立克"))))
        :ARG2 (s2w / 戏份
            :mod (s2z / 重
                :degree intensifier))
        :mod (s2y / 也)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / 继承-01
        :aspect state
        :ARG0 (s3e / 集 :mod (s3zz / 这))
        :ARG1 (s3ss / show
            :name (s3sn / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿")))
    :op2 (s3t / 讲述-01
        :aspect performance
        :ARG0 s3e
        :ARG1 (s3tr / 试图-01
            :aspect process
            :ARG0 (s3dl / ethnic-group
                :name (s3dn / name :op1 "戴" :op2 "立克"))
            :ARG1 (s3g / 改造-01
                :aspect process
                :ARG0 s3dl
                :ARG1 (s3h / 人类
                    :quant (s3q / 所有))
                :ARG2 (s3k / 同类
                    :possessor s3dl)
                :instrument (s3bd / building
                    :name (s3bn / name :op1 "帝国大厦")))))
    :op3 (s3z / 阻止-01
        :aspect performance
        :ARG0 (s3c3 / 众人)
        :ARG1 (s3ps / 阴谋
            :possessor s3dl)
        :manner (s3hz / 合作-01
            :aspect performance
            :ARG0 (s3an / and
                :op1 (s3bs / 博士)
                :op2 (s3qs / person
                    :name (s3qn / name :op1 "琼斯"))))
        :mod (s3cg / 成功)))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-02
        :aspect performance
        :ARG0 (s4e / 集 :mod (s4ze / 这))
        :ARG1 (s4p / 人 :quant 6970000)
        :ARG2 (s4v / 收看-01
            :aspect performance
            :ARG0 s4p)
        :temporal (s4z / 最终)
        :mod (s4g / 共))
    :op2 (s4r / 评价-01
        :aspect performance
        :ARG1 s4e
        :ARG2 (s4j / 为主-01
            :aspect state
            :ARG1 (s4q / 不过不失))))

# ::snt 5
# sentence level graph:
(s5p / 提到-01
    :aspect performance
    :ARG0 (s5e / 集 :mod (s5z / 上))
    :ARG1 (s5t / 到-01
        :aspect performance
        :ARG1 (s5and / and
            :op1 (s5b / 博士)
            :op2 (s5q / person
                :name (s5n / name :op1 "琼斯")))
        :goal (s5ny / city
            :name (s5nn / name :op1 "纽约")
            :temporal (s5yr / date-entity :year 1930))
        :purpose (s5v / 见证-01
            :aspect performance
            :ARG1 (s5lc / 落成-01
                :aspect performance
                :ARG0 (s5bd / building
                    :name (s5bn / name :op1 "帝国大厦"))))))

# ::snt 6
# sentence level graph:
(s6o / 出现-01
    :aspect performance
    :ARG0 (s6p / park
        :name (s6n / name :op1 "中央公园"))
    :ARG1 (s6r / 人口
        :quant (s6q / 大量)
        :ARG0-of (s6m / 失踪-01
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发现-01
        :aspect performance
        :ARG0 (s7b / 博士)
        :ARG1 (s7x / 余下-00
            :aspect state
            :ARG1 (s7n / person :refer-person 3rd :refer-number plural :quant 4)
            :temporal (s7h / 后
                :op1 (s7sh / show
                    :name (s7sn / name :op1 "背水一战")))
            :mod (s7j / 仅))
        :temporal (s7h2 / 后
            :op1 (s7q / 查明-01
                :aspect performance)))
    :op2 (s7l / 逃亡-01
        :aspect performance
        :ARG0 s7n
        :goal (s7t / 时代
            :mod (s7z / 这))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8ab / 掳走-01
        :aspect performance
        :ARG0 (s8t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s8h / 人类)
        :purpose (s8v / 壮大-01
            :aspect performance
            :ARG0 s8t
            :ARG1 (s8sl / 势力
                :possessor s8t)))
    :op2 (s8hc / 合成-01
        :aspect performance
        :ARG0 s8t
        :ARG1 (s8r / 人
            :ARG1-of (s8hv / have-91
                :aspect state
                :ARG2 (s8zh / 智慧)))
        :ARG2 (s8dl / ethnic-group
            :name (s8dn / name :op1 "戴" :op2 "立克")))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9g / 改造-01
        :aspect performance
        :ARG0 (s9t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s9ph / person
            :mod (s9fs / 富商)
            :ord (s9ord / ordinal-entity :value 1)
            :name (s9n / name :op1 "格拉斯"))
        :ARG2 (s9dl / ethnic-group
            :name (s9dn / name :op1 "戴" :op2 "立克"))
        :mod (s9cg / 成功)
        :mod (s9yi / 已))
    :op2 (s9j / 推举-01
        :aspect performance
        :ARG0 s9t
        :ARG1 s9ph
        :ARG2 (s9lead / 首领)))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10c / 称-02
        :aspect performance
        :ARG0 (s10p / person
            :name (s10n / name :op1 "格拉斯")))
    :op2 (s10f / 感觉-01
        :aspect performance
        :ARG0 s10p
        :ARG1 (s10e / 体验
            :mod (s10q / 前所未有)
            :ARG1-of (s10i / identity-91
                :ARG2 (s10em / 感情)))
        :temporal (s10tm / 后
            :op1 (s10cu / 当上-01
                :aspect performance
                :ARG1 s10p
                :ARG2 (s10dl / ethnic-group
                    :name (s10dn / name :op1 "戴" :op2 "立克"))))
        :quote s10c)
    :op3 (s10g / 认为-01
        :aspect state
        :ARG0 s10p
        :ARG1 (s10hc / have-condition-91
            :ARG1 (s10x / 拥有-01
                :aspect process
                :ARG0 s10dl2
                :ARG1 (s10em2 / 感情))
            :ARG2 (s10j / 进步-01
                :aspect process
                :ARG1 s10dl2
                :mod (s10zhen / 真正)))
        :quote s10c)
    :op4 (s10ex / 提倡-01
        :aspect performance
        :ARG0 s10p
        :ARG1 (s10hm / 合为-01
            :aspect process
            :ARG1 (s10rr / and
                :op1 (s10h / 人类)
                :op2 s10dl2)
            :ARG2 (s10y / 一))
        :mod (s10jl / 极力)))

# ::snt 11
# sentence level graph:
(s11a / 打算-01
    :aspect state
    :ARG0 (s11p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s11h / 合成-01
        :aspect process
        :ARG0 s11p
        :ARG1 (s11q / 人
            :ARG2-of (s11inc / include-91
                :ARG1 (s11and / and
                    :op1 (s11j / person
                        :name (s11jn / name :op1 "琼斯"))
                    :op2 (s11d / 等))))
        :ARG2 (s11e / ethnic-group
            :name (s11en / name :op1 "戴" :op2 "立克")))
    :purpose-of? (s11ff / 为此))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 同意-01
        :aspect state
        :polarity -
        :ARG0 (s12b / 博士))
    :op2 (s12u / 利用-01
        :aspect performance
        :ARG0 s12b
        :ARG1 (s12h / 协助-02
            :aspect performance
            :ARG0 s12b
            :ARG1 (s12p / 众人)
            :ARG2 (s12l / 逃走-01
                :aspect performance
                :ARG0 s12p))))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 告诉-01
        :aspect performance
        :ARG0 (s13and / and
            :op1 (s13b / 博士)
            :op2 (s13q / person
                :name (s13qn / name :op1 "琼斯")))
        :ARG1 (s13f / 发动-01
            :aspect process
            :ARG0 (s13dl / ethnic-group
                :name (s13dn / name :op1 "戴" :op2 "立克"))
            :ARG1 (s13x / 袭击-01
                :aspect process
                :ARG0 s13dl
                :quant 1))
        :ARG2 (s13sl / person
            :name (s13sn / name :op1 "所罗门")))
    :op2 (s13n / 认为-01
        :aspect state
        :ARG0 s13sl
        :ARG1 (s13ke / 可-02
            :aspect state
            :ARG1 (s13h / 化解-01
                :aspect process
                :ARG0 s13sl
                :ARG1 (s13c / 危机
                    :mod (s13zh / 这场))
                :manner (s13tp / 谈判-01
                    :aspect activity)))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14k / 杀害-01
        :aspect performance
        :ARG0 (s14dl / ethnic-group
            :name (s14dn / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14p / person :refer-person 3rd :refer-number singular)
        :mod (s14ye / 也))
    :op2 (s14b / 带到-01
        :aspect performance
        :ARG0 (s14g / 众人
            :mod s14dl2)
        :ARG1 (s14bb / 博士)
        :ARG2 (s14lab / 实验室
            :quant 1
            :part-of (s14bd / building
                :name (s14bn / name :op1 "帝国大厦")))
        :manner (s14zl / 指令
            :possessor (s14gl / person
                :name (s14gln / name :op1 "格拉斯")))))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15c / 继续-01
        :aspect performance
        :ARG0 (s15g / person
            :name (s15gn / name :op1 "格拉斯"))
        :ARG1 (s15y / 游说-01
            :aspect performance
            :ARG0 s15g
            :ARG1 (s15b / 博士)
            :ARG2 (s15hp / 合成-01
                :aspect process
                :poss-of? s15b)))
    :op2 (s15z / 指-02
        :aspect performance
        :ARG0 s15g
        :ARG1 (s15w / 重生-00
            :aspect performance
            :ARG0 (s15pl / person :refer-person 3rd :refer-number plural)
            :location (s15ns / 星球))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16d / 同意-01
        :aspect state
        :ARG0 (s16b / 博士))
    :op2 (s16h / 协助-02
        :aspect performance
        :ARG0 s16b
        :ARG1 (s16g / person
            :name (s16gn / name :op1 "格拉斯"))
        :ARG2 (s16i / 注入-01
            :aspect performance
            :ARG0 s16g
            :ARG1 (s16dna / DNA
                :possessor (s16dl / ethnic-group
                    :name (s16dn / name :op1 "戴" :op2 "立克")))
            :ARG2 (s16dead / 人
                :ARG1-of (s16de / 死-01
                    :aspect state)))))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17e / 解释-01
        :aspect performance
        :ARG0 (s17g / person
            :name (s17gn / name :op1 "格拉斯"))
        :ARG1 (s17n / 需要-01
            :aspect state
            :ARG0 (s17j / 基因工程
                :mod (s17gg / 这))
            :ARG1 (s17q / 能源
                :quant (s17mm / 大量))))
    :op2 (s17b / 建立-01
        :aspect performance
        :ARG0 (s17t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s17bd / building
            :name (s17bn / name :op1 "帝国大厦"))
        :location-of? (s17ny / 纽约市))
    :op3 (s17i / 安装-01
        :aspect performance
        :ARG0 s17t
        :ARG1 (s17rc / 接收器
            :quant 1
            :mod (s17sp / 特别))
        :location (s17tt / 天台))
    :op4 (s17c / 变成-01
        :aspect process
        :ARG1 (s17pp / 人类)
        :ARG2 (s17dl / ethnic-group
            :name (s17dn / name :op1 "戴" :op2 "立克"))))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18c / 完成-01
        :aspect performance
        :ARG1 (s18jg / 基因工程)
        :temporal (s18sz / 这时))
    :op2 (s18w / 等待-01
        :aspect activity
        :ARG0 (s18p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s18ff / 来临-00
            :aspect performance
            :ARG1 (s18fl / 耀斑)))
    :op3 (s18f / 发现-01
        :aspect performance
        :ARG0 (s18g / person
            :name (s18gn / name :op1 "格拉斯"))
        :ARG1 (s18jq / 出现异常-00
            :aspect performance
            :ARG1 (s18jq2 / 基因))
        :mod (s18hh / 忽然)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19r / 产生-01
        :aspect performance
        :ARG0 (s19dl / ethnic-group
            :name (s19dn / name :op1 "戴" :op2 "立克"))
        :ARG1 (s19sus / 怀疑-01
            :aspect state
            :ARG0 s19dl
            :ARG1 (s19g / person
                :name (s19gn / name :op1 "格拉斯")))
        :mod (s19yi / 已)
        :temporal (s19yuan / 原来))
    :op2 (s19rr / 认为-01
        :aspect state
        :ARG0 s19dl
        :ARG1 (s19ta / 态度
            :poss-of? s19g
            :mod (s19rq / 偏软)))
    :op3 (s19dd / 动-01
        :aspect performance
        :ARG0 s19dl
        :ARG1 (s19sh / 手脚)
        :location (s19gc / 工程))
    :op4 (s19ss / 使得-00
        :aspect state
        :ARG1 (s19bs / 人类)
        :ARG2 (s19ch / 变成-01
            :aspect process
            :ARG1 s19bs
            :ARG2 s19dl)))

# ::snt 20
# sentence level graph:
(s20a / 制伏-01
    :aspect performance
    :ARG0 (s20d / ethnic-group
        :name (s20dn / name :op1 "戴" :op2 "立克"))
    :ARG1 (s20g / person
        :name (s20gn / name :op1 "格拉斯"))
    :mod (s20tg / 同时))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 明白-01
        :aspect performance
        :ARG0 (s21q / person
            :name (s21qn / name :op1 "琼斯"))
        :ARG1 (s21zs / 指示
            :ARG0 (s21b / 博士)
            :ARG2 (s21sh / person
                :refer-person 3rd
                :refer-number singular)
            :location (s21hc / 村
                :mod (s21hu / 胡佛)))
        :temporal (s21tc / 此前))
    :op2 (s21g / 走到-01
        :aspect performance
        :ARG0 (s21qq / person
            :name (s21qn2 / name :op1 "琼斯"))
        :ARG1 (s21tl / person
            :name (s21tln / name :op1 "塔罗" :op2 "拉"))
        :goal (s21tl2 / 天台
            :part-of (s21bd / building
                :name (s21bn / name :op1 "帝国大厦")))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22r / 赶到-01
        :aspect performance
        :ARG0 (s22b / 博士)
        :ARG1 (s22tt / 天台))
    :op2 (s22t / 拆走-00
        :aspect process
        :ARG0 s22b
        :ARG1 (s22jq / 接收器
            :mod (s22ne / 那))
        :purpose-of? s22ff)
    :op3 (s22h / 击致-00
        :aspect performance
        :polarity -
        :ARG1 s22b
        :ARG2 (s22zz / 昏倒-00
            :aspect performance
            :ARG1 s22b)
        :mod (s22fe / 反而)))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23p / 派出-01
        :aspect performance
        :ARG0 (s23d / ethnic-group
            :name (s23dn / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23pig / 猪
            :ARG1-of (s23nu / 奴隶-00 :aspect state))
        :ARG2 (s23k / 杀掉-01
            :aspect process
            :ARG0 (s23pig2 / 猪)
            :ARG1 (s23bs / 博士)))
    :op2 (s23r / 相救-00
        :aspect performance
        :ARG0 (s23qs / person
            :name (s23qn / name :op1 "琼斯"))
        :ARG1 (s23bs2 / 博士)
        :temporal (s23sh / 此时))
    :op3 (s23s / 幸免-01
        :aspect performance
        :ARG0 s23bs2
        :ARG1 (s23zz / 灾难-00 :aspect state)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24w / 醒来-01
        :aspect performance
        :ARG1 (s24b / 博士)
        :temporal (s24bh / 后
            :op1 (s24bu / 不久)))
    :op2 (s24k / 意识-01
        :aspect performance
        :ARG0 s24b
        :ARG1 (s24pp / 人
            :refer-number plural
            :ARG1-of (s24g / 改造-01
                :aspect performance
                :ARG2 (s24dl / ethnic-group
                    :name (s24dn / name :op1 "戴" :op2 "立克"))
                :mod (s24yi / 已)))))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 深信-00
        :aspect state
        :ARG0 (s25bb / 博士)
        :ARG1 (s25r / 改造-01
            :aspect process
            :ARG0 (s25dl / ethnic-group
                :name (s25dn / name :op1 "戴" :op2 "立克"))
            :ARG1 (s25p / 人类
                :quant (s25dm / 更多))))
    :op2 (s25y / 诱使-01
        :aspect performance
        :ARG0 s25bb
        :ARG1 s25dl
        :ARG2 (s25c / 来到-01
            :aspect performance
            :ARG1 s25dl
            :goal (s25jt / 剧院
                :poss-of? (s25tl / person
                    :name (s25tln / name :op1 "塔罗" :op2 "拉")))))))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26f / 发现-01
        :aspect performance
        :ARG0 (s26dl / ethnic-group
            :name (s26dn / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26zz / 踪影
            :possessor (s26bb / 博士)))
    :op2 (s26k / 杀死-01
        :aspect process
        :ARG0 s26dl
        :ARG1 (s26p / person :refer-person 3rd :refer-number singular)
        :temporal (s26h / 后
            :op1 s26f))
    :op3 (s26r / 救-01
        :aspect performance
        :ARG0 (s26g / person
            :name (s26gn / name :op1 "格拉斯"))
        :ARG1 s26bb
        :manner (s26sq / 舍身取命-00
            :aspect performance)))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27s / 见-01
        :aspect performance
        :ARG0 s27dl
        :ARG1 (s27ah / 攻击-01
            :aspect process
            :ARG0 (s27rb / ethnic-group
                :name (s27rn / name :op1 "戴" :op2 "立克")
                :ARG1-of (s27g / 改造-01 :aspect performance))
            :ARG1 (s27bb / 博士)))
    :op2 (s27o / 服从-01
        :aspect performance
        :polarity -
        :ARG0 (s27tt / person :refer-person 3rd :refer-number plural)
        :ARG1 (s27zl / 指令))
    :op3 (s27f / 开火-00
        :aspect performance
        :ARG0 s27tt
        :ARG1 (s27dl2 / ethnic-group
            :name (s27dl2n / name :op1 "戴" :op2 "立克"))
        :manner (s27fx / 反向)))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28h / 协助-02
        :aspect performance
        :ARG0 (s28bb / 博士)
        :ARG1 (s28g / person
            :name (s28gn / name :op1 "格拉斯"))
        :ARG2 (s28j / 进入-01
            :aspect performance
            :ARG0 s28g
            :ARG1 (s28jg / 基因工程)))
    :op2 (s28jj / 加入-01
        :aspect performance
        :ARG0 s28bb
        :ARG1 (s28gg / 基因
            :poss-of? (s28tl / 领主
                :mod (s28sj / 时间))))
    :op3 (s28c / 使得-00
        :aspect state
        :ARG1 (s28dl / ethnic-group
            :name (s28dn / name :op1 "戴" :op2 "立克"))
        :ARG2 (s28rs / 反抗-01
            :aspect state
            :ARG0 s28dl
            :ARG1 (s28ys / 意识)
            :mod (s28hu / 还)))
    :op4 (s28zz / 悄悄地-00
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 不敌-01
        :aspect performance
        :ARG0 (s29dl / ethnic-group
            :name (s29dn / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29fp / 火力
            :mod (s29qj / 强劲)))
    :op2 (s29ag / 袭击-01
        :aspect performance
        :ARG1 s29dl
        :mod (s29jj / 几乎))
    :op3 (s29qz / 覆没-00
        :aspect performance
        :ARG1 (s29qj2 / 军
            :mod (s29ll / 全)))
    :op4 (s29jd / 决定-01
        :aspect performance
        :ARG0 (s29yt / 一台
            :quant 1
            :ARG1-of (s29hp / 硕果仅存-00 :aspect state))
        :ARG1 (s29lt / 逃到-01
            :aspect performance
            :ARG0 s29yt
            :goal (s29sk / 时空
                :quant 1
                :mod (s29bi / 别)))))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30dd / 道别-00
        :aspect performance
        :ARG0 (s30bb / 博士)
        :ARG1 (s30lg / 人
            :ARG2-of (s30inc / include-91
                :ARG1 (s30and / and
                    :op1 (s30pl / person
                        :name (s30pn / name :op1 "培" :op2 "罗拉"))
                    :op2 (s30dg / 等)))))
    :op2 (s30rr / 回到-00
        :aspect performance
        :ARG0 (s30bb2 / 博士)
        :ARG1 (s30zs / 底部
            :part-of (s30sy / statue
                :name (s30sn / name :op1 "自由" :op2 "神像"))))
    :op3 (s30cc / 乘坐-01
        :aspect performance
        :ARG0 s30bb2
        :ARG1 (s30ts / vehicle
            :name (s30tn / name :op1 "TARDIS"))
        :manner? (s30lv / 离开-01
            :aspect performance
            :ARG0 s30bb2)))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31g / 改造-01
        :aspect performance
        :polarity -
        :ARG0 (s31dl / ethnic-group
            :name (s31dn / name :op1 "戴" :op2 "立克"))
        :ARG1 (s31p / 人类)
        :ARG2 (s31k / 同类
            :possessor s31dl)
        :mod (s31sc / 首次))
    :op2 (s31h / 有-01
        :aspect state
        :ARG0 (s31dl2 / ethnic-group
            :name (s31dn2 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s31jh / 计划
            :mod (s31ci / 此)
            :temporal (s31jl / 就)))
    :location (s31bk / show
        :name (s31bn / name :op1 "背水一战")))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32e / 目睹-01
        :aspect performance
        :ARG0 (s32p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s32c / 成为-01
            :aspect performance
            :ARG1 (s32g / person
                :name (s32gn / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德")
                :mod (s32nw / 神秘 :degree intensifier))
            :ARG2 (s32dl / ethnic-group
                :name (s32dn / name :op1 "戴" :op2 "立克")))
        :mod (s32q / 亲眼))
    :op2 (s32ji / 集
        :mod (s32zh / 系列-00)))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33b / 是-00
        :aspect state
        :polarity -
        :ARG1 (s33ep / show
            :name (s33en / name :op1 "异世" :op2 "奇人")
            :mod (s33bl / 首部))
        :ARG2 (s33bg / 帝国大厦
            :mod (s33fb / 背景)))
    :op2 (s33c / 到过-01
        :aspect performance
        :ARG0 s33dl
        :ARG1 (s33dd / 追捕
            :mod (s33yr / 1966)))
    :op3 (s33oo / 对手-00
        :aspect state
        :ARG1 (s33dl2 / ethnic-group
            :name (s33dn2 / name :op1 "戴" :op2 "立克"))))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34c / 闲聊-00
        :aspect performance
        :ARG0 (s34tl / person
            :name (s34tn / name :op1 "塔罗" :op2 "拉"))
        :ARG1 (s34qs / person
            :name (s34qn / name :op1 "琼斯")))
    :op2 (s34p / 指-02
        :aspect performance
        :ARG0 s34qs
        :ARG1 (s34rr / 相识-00
            :aspect performance
            :ARG0 (s34bb / 博士)
            :location (s34hs / 医院)))
    :op3 (s34zz / 指-02
        :aspect performance
        :ARG0 s34qs
        :ARG1 (s34sa / show
            :name (s34sn / name :op1 "史密斯" :op2 "与" :op3 "琼斯")))) 

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35w / 编写-01
        :aspect performance
        :ARG0 (s35sp / person
            :name (s35sn / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35sc / 剧本
            :ARG1-of (s35hp / 原本-00 :aspect state)))
    :op2 (s35c / 出任-01
        :aspect performance
        :ARG0 s35sp
        :ARG1 (s35jb / 编剧
            :poss-of? (s35zb / show
                :name (s35zn / name :op1 "眨眼"))))
    :op3 (s35h / 交由-01
        :aspect performance
        :ARG0? (s35pp / person :refer-person 3rd :refer-number singular)
        :ARG1 (s35jb2 / 剧本
            :mod (s35zj / 这集))
        :ARG2 (s35fz / 负责-01
            :aspect state
            :ARG0 s35sp)))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36s / 设在-01
        :aspect performance
        :ARG1 (s36bg / 背景
            :mod (s36zt / 这集))
        :ARG2 (s36yr / 1930
            :ARG1-of (s36tm / 特意-00)))
    :op2 (s36c / 认为-01
        :aspect state
        :ARG0 (s36dv / person
            :name (s36dn / name :op1 "戴维斯"))
        :ARG1 (s36lw / 侧重-01
            :aspect state
            :ARG1 (s36ls / 系列
                :quant 2
                :mod (s36ps / 过去))
            :ARG2 (s36fr / 当代 :mod? (s36wh / 未来))))
    :op3 (s36x / 吸引-01
        :aspect process
        :ARG0 (s36zz / 剧集
            :mod (s36yg / 制作-01
                :aspect process
                :ARG0 (s36tv / 过 凡)
                :ARG1 (s36ys / 有关
                    :aspect state)))
        :ARG1 (s36gt / 观众
            :poss-of? (s36ye / 目光))))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37b / 观看-01
        :aspect performance
        :ARG0 (s37re / person
            :name (s37rn / name :op1 "雷娜"))
        :ARG1 (s37mv / 电影
            :mod (s37mo / 怪兽)
            :quant (s37sm / 一些)
            :mod (s37jd / 旧时)))
    :op2 (s37i / 包括-01
        :aspect state
        :ARG0 (s37ww / 电影
            :quant (s37ww2 / 一些))
        :ARG1 (s37dx / work-of-art
            :name (s37dn / name :op1 "《" :op2 "科学" :op3 "怪人" :op4 "》")
            :ARG1-of (s37sc / 上映-01
                :aspect performance
                :temporal (s37yr / date-entity :year 1931))))
    :op3 (s37ca / 使-01
        :aspect performance
        :ARG0 (s37zl / 这 :mod? (s37zj / 这))
        :ARG1 (s37ea / person :refer-person 3rd :refer-number singular)
        :ARG2 (s37ec / 把
            :mod (s37ec2 / 最终)))
    :op4 (s37eb / 以-00
        :aspect state
        :ARG1 (s37bs / 大 萧条
            :mod (s37dd / 时代背景))))

# ::snt 38
# sentence level graph:
(s38a / 有-01
    :aspect state
    :ARG0 (s38d / 初稿
        :ord (s38o / ordinal-entity :value 1)
        :mod (s38zs / 这集))
    :ARG1 (s38jh / 出入
        :quant (s38bu / 不少)))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39d / 打算-01
        :aspect state
        :ARG0 (s39r / person
            :name (s39rn / name :op1 "雷娜"))
        :ARG1 (s39e / 设在-01
            :aspect process
            :ARG1 (s39bg / 背景)
            :ARG2 (s39bar / bar
                :location-of? (s39jk / 酒吧))))
    :op2 (s39n / 认为-01
        :aspect state
        :ARG0 (s39rw / person
            :name (s39rw2 / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯"))
        :ARG1 (s39ms / 不相符-00
            :aspect state
            :polarity -
            :ARG1 (s39jj / 风格
                :mod (s39yy / 爵士乐))
            :ARG2 (s39ww / 剧情)))
    :op3 (s39c / 改为-01
        :aspect performance
        :ARG0 (s39rr / person
            :name (s39rn2 / name :op1 "雷娜"))
        :ARG1 (s39bg2 / 背景)
        :ARG2 (s39hv / 村
            :mod (s39hu / 胡佛))))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40d / 删除-01
        :aspect performance
        :ARG1 (s40q / 情节
            :ARG1-of (s40nn / 发现-01
                :aspect performance
                :ARG0 (s40tl / person
                    :name (s40tn / name :op1 "塔罗" :op2 "拉"))))
        :mod (s40ye / 也))
    :op2 (s40j / 笼子
        :mod (s40zh / 装满
            :aspect state)))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41t / 取景-01
        :aspect performance
        :ARG0 (s41sh / 镜头
            :quant (s41bd / 大部份))
        :ARG1 (s41nw / city
            :name (s41nn / name :op1 "纽约")))
    :op2 (s41i / 包括-01
        :aspect state
        :ARG0 s41sh
        :ARG1 (s41and / and
            :op1 (s41p / park
                :name (s41pn / name :op1 "中央公园"))
            :op2 (s41b / building
                :name (s41bn / name :op1 "帝国大厦"))
            :op3 (s41s / work-of-art
                :name (s41sn / name :op1 "自由" :op2 "神像")))))

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42c / 完成-01
        :aspect performance
        :ARG0 (s42d / person
            :name (s42dn / name :op1 "占士" :op2 "·" :op3 "史唐"))
        :ARG1 (s42w / 拍摄-01
            :aspect performance
            :ARG1 (s42o / 外景
                :quant (s42all / 所有)))
        :temporal (s42t / 天
            :quant 3
            :unit (s42u / 天)))
    :op2 (s42m / 尽管-00
        :aspect state
        :ARG1 (s42zp / 地点
            :quant (s42zd / 众多)))
    :mod (s42j / 就))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43m / 取景-01
        :aspect performance
        :ARG0 (s43rr / 镜头
            :mod (s43zz / 其余))
        :ARG1 (s43uk / country
            :name (s43un / name :op1 "英国")))
    :op2 (s43c / 充当-00
        :aspect performance
        :ARG0 (s43pk / 公园
            :name (s43pn / name :op1 "布特" :op2 "公园")
            :location (s43cd / city
                :name (s43cn / name :op1 "卡迪夫")))
        :ARG1 (s43hv / city-district
            :name (s43hn / name :op1 "胡佛" :op2 "村")))
    :op3 (s43th / 拍摄-01
        :aspect performance
        :ARG1 (s43tt / theater
            :name (s43tn / name :op1 "剧院")
            :location (s43tl / city
                :name (s43tln / name :op1 "朗" :op2 "达喀尔" :op3 "嫩" :op4 "塔夫")))))

# ::snt 44
# sentence level graph:
(s44a / and
    :op1 (s44sh / 拍摄-01
        :aspect performance
        :ARG1 (s44ep / 这集
            :mod (s44zf / 实景))
        :location (s44uk / country
            :name (s44un / name :op1 "美国")))
    :op2 (s44cc / 考虑-01
        :aspect state
        :ARG1 (s44nn / 需要-01
            :aspect state
            :ARG0 (s44jx / 剧情)))
    :op3 (s44mm / 修改-00
        :aspect performance
        :ARG1 (s44dd / 距离
            :part-of (s44lb / 地标
                :quant (s44yi / 一些)))))

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45v / 看到-01
        :aspect state
        :ARG0 (s45pp / 胡佛
            :name (s45pn / name :op1 "胡佛" :op2 "村"))
        :ARG1 (s45fz / 正面
            :part-of (s45bd / building
                :name (s45bn / name :op1 "帝国大厦")))
        :mod (s45kq / 可)
        :manner (s45qc / 清楚))
    :op2 (s45dd / 距离
        :ARG1 (s45cp / 中央公园)
        :ARG2 (s45bd2 / building
            :name (s45bn2 / name :op1 "帝国大厦"))
        :quant 2
        :unit (s45km / 公里)
        :mod (s45zx / 左右))
    :op3 (s45sh / 设定-01
        :aspect state
        :ARG1 (s45dz / 错
            :mod (s45sl / 是)
            :degree intensifier)))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46d / 距离-00
        :aspect state
        :ARG1 (s46sb / 自由 神像
            :mod (s46zs / 剧中))
        :ARG2 (s46tb / building
            :name (s46tn / name :op1 "帝国大厦"))
        :mod (s46xw / 相当)
        :degree intensifier)
    :op2 (s46vd / 距离-00
        :aspect state
        :polarity -
        :ARG1 (s46jj / 距离
            :quant 8
            :unit (s46km / 公里)))
    :op3 (s46ds / 事实上-00
        :aspect state))

# ::snt 47
# sentence level graph:
(s47a / 遇到-01
    :aspect performance
    :ARG0 (s47pj / 拍摄过程
        :poss-of? (s47cl / 这集))
    :ARG1 (s47zz / 障碍
        :quant (s47mm / 一些)))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 问题
        :mod (s48sj / 首先)
        :topic (s48jy / 经费))
    :op2 (s48rr / 打算-01
        :aspect state
        :ARG0 (s48p / person
            :name (s48pn / name :op1 "雷娜"))
        :ARG1 (s48nn / 停泊-01
            :aspect process
            :ARG0 (s48tt / vehicle
                :name (s48tn / name :op1 "TARDIS"))
            :location (s48ab / 屋顶
                :part-of (s48bd / theater
                    :name (s48bn / name :op1 "百老汇" :op2 "剧院")))))
    :op3 (s48cc / 改-01
        :aspect performance
        :ARG1 (s48pl / 地点)
        :ARG2 (s48sc / 地点
            :location (s48sh / 自由 神像))))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / 问题
        :mod (s49rr / 然后)
        :topic (s49pd / 道具))
    :op2 (s49fd / 发现-01
        :aspect performance
        :ARG0 (s49jz / 剧组)
        :ARG1 (s49nn / 准备-01
            :polarity -
            :aspect state
            :ARG1 (s49gg / 手套
                :mod (s49tz / 特制)
                :mod? (s49sg / 格拉斯)))
        :temporal (s49qq / 前一刻)))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50t / 解决-01
        :aspect performance
        :ARG1 (s50pq / 问题
            :mod (s50dd / 这)))
    :op2 (s50w / 要求-01
        :aspect performance
        :ARG0 (s50jy / 剧组)
        :ARG1 (s50yz / 演员)
        :ARG2 (s50dh / 戴上-01
            :aspect process
            :ARG0 s50yz
            :ARG1 (s50ss / 手套
                :mod (s50jj / 烧焊)
                :ARG1-of (s50zz / 专用-00 :aspect state)))))

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51b / 难题
        :mod (s51sk / 拍摄))
    :op2 (s51t / 延迟-01
        :aspect performance
        :ARG0 (s51dd / 拍摄-01
            :aspect performance
            :location (s51cp / park
                :name (s51pn / name :op1 "中央公园")))
        :ARG2 (s51ff / 光线
            :mod (s51bz / 不足))))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52f / 首播-01
        :aspect performance
        :ARG0 (s52tv / company
            :name (s52tn / name :op1 "BBC" :op2 "One"))
        :ARG1 (s52e / show
            :name (s52en / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :temporal (s52d / date-entity :year 2007 :month 4 :day 28))
    :op2 (s52a2 / 吸引-02
        :aspect performance
        :ARG0 s52e
        :ARG1 (s52rr / 人 :quant 6970000)
        :ARG2 (s52sh / 收看-01
            :aspect performance
            :ARG0 s52rr))
    :op3 (s52n / 名列-01
        :aspect state
        :ARG0 s52e
        :ARG1 (s52ra / 排行榜
            :mod (s52xi / 收视)
            :ARG2-of (s52wk / 星期
                :mod (s52gh / 该)))
        :ord (s52ord / ordinal-entity :value 7)))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53n / 得分-00
        :aspect state
        :ARG0 (s53zz / 这集)
        :quant 85
        :unit (s53ff / 分))
    :op2 (s53m / 满意-01
        :aspect state
        :ARG0 (s53rv / person
            :name (s53rn / name :op1 "影评" :op2 "人"))
        :ARG1 s53zz
        :degree intensifier
        :mod (s53dg / 大致)))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54g / 给-01
        :aspect performance
        :ARG0 (s54ig / company
            :name (s54in / name :op1 "IGN"))
        :ARG1 (s54gs / 分
            :quant 6.7
            :ARG1-of (s54fp / 满分-00
                :aspect state
                :quant 10))
        :ARG2 (s54ts / person
            :name (s54tn / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")))
    :op2 (s54b / 欣赏-01
        :aspect state
        :ARG0 s54ts
        :ARG1 (s54hr / 化学 反应
            :poss-of? (s54dd / person
                :name (s54dn / name :op1 "田纳特")))
        :mod (s54ww / 欣赏))
    :op3 (s54d / 直言-00
        :aspect state
        :ARG0 s54ts
        :ARG1 (s54yr / 地方
            :mod (s54bu / 不合理
                :degree intensifier)))
    :op4 (s54h / 打-01
        :aspect performance
        :ARG0 s54ts
        :ARG1 (s54wd / 折扣
            :mod (s54dc / 大))
        :mod (s54gg / 同时)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55g / 给-01
        :aspect performance
        :ARG0 (s55ar / person
            :name (s55an / name :op1 "阿拉斯" :op2 "代尔"))
        :ARG1 (s55pb / 评分
            :quant (s55bb / B)
            :ARG1-of (s55x / 给-01 :aspect performance)))
    :op2 (s55p / 赞扬-01
        :aspect performance
        :ARG0 s55ar
        :ARG1 (s55jx / person
            :name (s55jn / name :op1 "琼斯")))
    :op3 (s55n / 认为-01
        :aspect state
        :ARG0 s55ar
        :ARG1 (s55zr / 种族歧视
            :mod (s55ny / 严重)
            :location (s55nc / city
                :name (s55nn / name :op1 "纽约")))
        :quote s55ar)
    :op4 (s55u / 可能-00
        :aspect state
        :polarity -
        :ARG1 (s55hh / 成为-01
            :aspect process
            :ARG1 (s55lm / person
                :mod (s55bh / 黑人)
                :name (s55ln / name :op1 "罗所门"))
            :ARG2 (s55lb / 领袖
                :poss-of? (s55hc / village
                    :name (s55hn / name :op1 "胡佛" :op2 "村")))))
    :op5 (s55e / 表示-01
        :aspect performance
        :ARG0 s55ar
        :ARG1 (s55dl / 不解-00
            :aspect state
            :ARG0 s55ar
            :ARG1 (s55zz / 戴立克 :mod? (s55bg / 把人变成猪奴隶)))))

# ::snt 56
# sentence level graph:
(s56a / and
    :op1 (s56l / 喜欢-01
        :aspect state
        :ARG0 (s56nm / person
            :name (s56nn / name :op1 "尼克" :op2 "·" :op3 "里昂斯"))
        :ARG1 (s56dl / ethnic-group
            :name (s56dn / name :op1 "戴" :op2 "立克")))
    :op2 (s56z / 指-02
        :aspect performance
        :ARG0 s56nm
        :ARG1 (s56jj / 为主-01
            :aspect state
            :ARG1 (s56ll / 集
                :mod (s56zh / 这))
            :ARG2 (s56ss / 杀戮
                :op1? (s56tt / 逃跑))))
    :op3 (s56mm / 觉得-01
        :aspect state
        :ARG0 (s56ew / person :refer-person 3rd :refer-number plural)
        :ARG1 (s56zz / 沉闷-00
            :aspect state)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57w / 认为-01
        :aspect state
        :ARG0 (s57au / 作者)
        :ARG1 (s57ac / 加入-01
            :aspect performance
            :ARG1 (s57aa / 演员
                :mod (s57us / 美国)
                :example (s57and / and
                    :op1 (s57ad / person
                        :name (s57adn / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲"))
                    :op2 (s57ar / person
                        :name (s57arn / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))))
            :mod? (s57wy / 有趣)))
    :op2 (s57zz / 赞许-01
        :aspect performance
        :ARG0 s57au
        :mod (s57yy / 又)))

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58c / 欣赏-01
        :aspect state
        :ARG0 (s58au / 作者)
        :ARG1 (s58sd / and
            :op1 (s58ee / 企图-01
                :aspect process
                :ARG0 (s58dl / ethnic-group
                    :name (s58dn / name :op1 "戴" :op2 "立克"))
                :ARG1 (s58gr / 改造-01
                    :aspect process
                    :ARG0 s58dl
                    :ARG1 (s58rl / 人类)))
            :op2 (s58bf / 设在-01
                :aspect process
                :ARG1 (s58bg / 背景)
                :ARG2 (s58ny / city
                    :name (s58nn / name :op1 "纽约市")
                    :mod (s58dz / 大 萧条))))
        :mod (s58hi / 还))
    :op2 (s58n / 认为-01
        :aspect state
        :ARG0 s58au
        :ARG1 (s58fp / 发挥-01
            :aspect state
            :polarity -
            :ARG0 (s58rn / person
                :name (s58rn2 / name :op1 "雷娜"))
            :ARG1 (s58zd / 两点
                :mod (s58ts / 这)))
        :ARG2 (s58gf / 深度
            :mod (s58zz / 故事
                :poss-of? s58zz)))))

# ::snt 59
# sentence level graph:
(s59a / 满意-01
    :aspect state
    :polarity -
    :ARG0 (s59p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s59e / 集
        :mod (s59zh / 这))
    :degree intensifier
    :mod (s59zz / 总括))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (document-creation-time :before s1d)
               (s1d :overlap s1p)
               (s5p :after s1p)
               (s6o :after s5p)
               (s7f :after s6o)
               (s8ab :after s7f)
               (s9g :after s8ab)
               (s10c :after s9g)
               (s11a :after s10c)
               (s12d :after s11a)
               (s13t :after s12d)
               (s14k :after s13t)
               (s15c :after s14k)
               (s16a :after s15c)
               (s52f :after s13t)
               (s52d :overlap s52f))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1i)
            (author :full-affirmative s2a)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s2h)
            (author :full-affirmative s3t)
            (author :full-affirmative s3g)
            (author :full-affirmative s3z)
            (author :full-affirmative s4x)
            (author :full-affirmative s4r)
            (author :full-affirmative s5p)
            (author :full-affirmative s6o)
            (author :full-affirmative s7f)
            (author :full-affirmative s8ab)
            (author :full-affirmative s9g)
            (author :full-affirmative s10c)
            (author :full-affirmative s10f)
            (author :full-affirmative s10g)
            (author :full-affirmative s11a)
            (author :full-affirmative s12d)
            (author :negative? s12d)
            (author :full-affirmative s13t)
            (author :full-affirmative s14k)
            (author :full-affirmative s52f)
            (author :full-affirmative s52a2)
            (author :full-affirmative s55n)
            (s10p :full-affirmative s10f)
            (s10p :full-affirmative s10g)
            (s55ar :full-affirmative s55n)
            (s11a :full-affirmative s11h)
            (s13ke :neutral-affirmative s13h))
    :coref ((s1e :same-entity s3e)
            (s3e :same-entity s52e)
            (s2b :same-entity s3bs)
            (s3bs :same-entity s5b)
            (s5b :same-entity s7b)
            (s2g :same-entity s9ph)
            (s9ph :same-entity s10p)
            (s2m :same-entity s3qs)
            (s3qs :same-entity s5q)
            (s3dl :same-entity s8dl)
            (s8dl :same-entity s9dl)
            (s3bd :same-entity s5bd)
            (s6p :same-entity s41p)
            (s5ny :same-entity s41nw)
            (s7n :subset-of s2b)
            (s9t :same-entity s8t)
            (s13sl :same-entity s55ar)
            (s6o :same-event s7f)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i4 / identity-91
        :ARG1 (s1s / show
            :name (s1n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :ARG2 (s1x2 / 集
            :part (s1x3 / 系列
                :part (s1s2 / show
                    :name (s1n3 / name
                        :op1 "异世"
                        :op2 "奇人")
                    :ARG1-of (s1i3 / identity-91
                        :ARG2 (s1x4 / 电视剧
                            :topic (s1x5 / 科幻)
                            :place (s1c / country
                                :name (s1n2 / name
                                    :op1 "英国")))
                        :aspect state))
                :ord (s1o / ordinal-entity
                    :value 3))
            :ord (s1o2 / ordinal-entity
                :value 5))
        :aspect state)
    :op2 (s1x / 播放-01
        :ARG0 (s1c2 / company
            :name (s1n4 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 s1s
        :aspect performance
        :temporal (s1d / date-entity
            :year 2007
            :month 4
            :day 28)))

# ::snt 2
# sentence level graph:
(s2h / have-91
    :ARG0 (s2i7 / individual-person
        :ARG0-of (s2x2 / 出演-00
            :ARG1 (s2i2 / individual-person
                :name (s2n5 / name
                    :op1 "格拉斯")
                :ARG1-of (s2i3 / identity-91
                    :ARG2 (s2x5 / 人
                        :mod (s2e / ethnic-group
                            :name (s2n / name
                                :op1 "戴"
                                :op2 "立克")))
                    :aspect state)
                :subtraction (s2a / and
                    :op1 (s2x8 / 博士
                        :ARG1-of (s2x9 / 饰演-01
                            :ARG0 (s2i6 / individual-person
                                :name (s2n4 / name
                                    :op1 "戴维"
                                    :op2 "·"
                                    :op3 "田纳特"))
                            :aspect performance))
                    :op2 (s2i4 / individual-person
                        :name (s2n3 / name
                            :op1 "马莎"
                            :op2 "·"
                            :op3 "琼斯")
                        :mod (s2x6 / 固有)
                        :ARG1-of (s2x7 / 扮演-01
                            :ARG0 (s2i5 / individual-person
                                :name (s2n2 / name
                                    :op1 "费马"
                                    :op2 "·"
                                    :op3 "阿吉曼"))
                            :aspect performance)))
                :ARG0-of (s2x12 / 出演-01
                    :aspect performance))
            :aspect performance))
    :ARG1 (s2x3 / 戏份
        :ARG0-of (s2x4 / 重-02
            :degree intensifier
            :aspect state))
    :mod (s2x / 也)
    :aspect state
    :topic (s2x11 / 演员))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 继承-01
        :ARG0 (s3x6 / 集
            :mod (s3x7 / 这))
        :ARG1 (s3s2 / show
            :name (s3n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "在"
                :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3x2 / 讲述-01
        :ARG0 s3x6
        :ARG1 (s3c / consecutive
            :op1 (s3x3 / 试图-01
                :ARG0 (s3e / ethnic-group
                    :name (s3n2 / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s3x4 / 改造-01
                    :ARG0 s3e
                    :ARG1 (s3x8 / 人类
                        :quant (s3x9 / 所有))
                    :ARG2 (s3x10 / 同类
                        :possessor s3e)
                    :aspect process
                    :medium (s3b / building
                        :name (s3n3 / name
                            :op1 "帝国大厦")))
                :aspect performance)
            :op2 (s3x5 / 阻止-02
                :ARG0 (s3x14 / 众人)
                :ARG1 (s3x12 / 阴谋)
                :mod (s3x11 / 成功)
                :reason (s3x13 / 合作-01
                    :ARG0 (s3a2 / and
                        :op1 (s3x15 / 博士)
                        :op2 (s3i4 / individual-person
                            :name (s3n4 / name
                                :op1 "琼斯")))
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-02
        :ARG0 (s4x3 / 集
            :mod (s4x4 / 这))
        :ARG1 (s4x5 / 人
            :quant 6970000
            :mod (s4x7 / 共))
        :ARG2 (s4x6 / 收看-01
            :aspect performance)
        :temporal (s4x2 / 最终)
        :aspect performance)
    :op2 (s4x8 / 为主-01
        :ARG0 (s4x9 / 评价)
        :ARG1 (s4x10 / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / 提到-01
    :ARG0 (s5x5 / 集
        :mod (s5x6 / 上))
    :ARG1 (s5x2 / 到-01
        :ARG0 (s5a / and
            :op1 (s5i3 / individual-person
                :name (s5n2 / name
                    :op1 "琼斯"))
            :op2 (s5x7 / 博士))
        :ARG1 (s5c / city
            :name (s5n3 / name
                :op1 "纽约")
            :temporal (s5d / date-entity
                :year 1930))
        :purpose (s5x3 / 见证-01
            :ARG0 s5a
            :ARG1 (s5x4 / 落成-01
                :ARG0 (s5b / building
                    :name (s5n4 / name
                        :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG2 (s6x / 出现-01
        :ARG0 (s6p / park
            :name (s6n / name
                :op1 "中央公园"))
        :ARG1 (s6x2 / 人口
            :ARG0-of (s6x3 / 失踪-01
                :aspect state)
            :quant (s6x4 / 大量))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 发现-01
    :ARG0 (s7x10 / 博士)
    :ARG1 (s7a / and
        :op1 (s7x4 / 余下-01
            :ARG0 (s7e / ethnic-group
                :name (s7n2 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s7x9 / 人
                :quant 4
                :ARG1-of (s7i4 / identity-91
                    :ARG2 (s7p / person
                        :refer-person 3rd
                        :refer-number plural)
                    :aspect state))
            :temporal (s7x6 / 后
                :op1 (s7s2 / show
                    :name (s7n3 / name
                        :op1 "背水一战")))
            :aspect performance)
        :op2 (s7x5 / 逃亡-01
            :ARG0 s7x9
            :ARG1 (s7x7 / 时代
                :mod (s7x8 / 这))
            :aspect performance))
    :temporal (s7x2 / 后
        :op1 (s7x3 / 查明-01
            :ARG0 s7x10
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x / 掳走-01
        :ARG0 (s8p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8x2 / 人类)
        :purpose (s8x8 / 壮大-01
            :ARG1 (s8x9 / 势力
                :mod s8p)
            :aspect process)
        :aspect performance)
    :op2 (s8x3 / 合成-01
        :ARG0 s8p
        :ARG1 (s8x4 / 人
            :ARG0-of (s8x5 / 具-01
                :ARG1 (s8x6 / 智慧)
                :aspect state))
        :result (s8x7 / 人
            :mod (s8e / ethnic-group
                :name (s8n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 改造-01
        :ARG0 (s9p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s9x2 / 人类
            :ord (s9o / ordinal-entity
                :value 1
                :unit (s9x3 / 名))
            :ARG1-of (s9i2 / identity-91
                :ARG0 (s9i3 / individual-person
                    :name (s9n / name
                        :op1 "格拉斯")
                    :ARG1-of (s9i4 / identity-91
                        :ARG0 (s9x4 / 富商)
                        :aspect state))
                :aspect state))
        :ARG2 (s9x5 / 人
            :mod (s9e / ethnic-group
                :name (s9n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance
        :mod (s9x8 / 成功))
    :op2 (s9x6 / 推举-01
        :ARG0 s9p
        :ARG1 s9x2
        :ARG2 (s9x7 / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 称-02
        :ARG0 (s10i2 / individual-person
            :name (s10n / name
                :op1 "格拉斯"))
        :ARG1 (s10x2 / 感觉-01
            :ARG0 s10i2
            :ARG1 (s10x3 / 体验
                :mod (s10x4 / 前所未有)
                :ARG1-of (s10i4 / identity-91
                    :ARG0 (s10x5 / 感情)
                    :aspect state)
                :possessor (s10e / ethnic-group
                    :name (s10n2 / name
                        :op1 "戴"
                        :op2 "立克")))
            :aspect performance
            :temporal (s10x15 / 后
                :op1 (s10x17 / 当上-01
                    :ARG0 s10i2
                    :ARG1 (s10x16 / 人
                        :mod s10e)
                    :aspect performance)))
        :aspect performance)
    :op2 (s10h / have-reason-91
        :ARG0 (s10x6 / 认为-01
            :ARG0 s10i2
            :ARG1 (s10x7 / 拥有-01
                :ARG0 (s10i3 / individual-person)
                :ARG1 (s10x8 / 感情)
                :purpose (s10x9 / 进步-01
                    :ARG0 s10e
                    :mod (s10x10 / 真正)
                    :aspect process)
                :aspect process)
            :aspect state)
        :ARG1 (s10x11 / 提倡-01
            :ARG0 s10i2
            :ARG1 (s10x13 / 合为-01
                :ARG0 s10i2
                :ARG1 (s10s2 / species
                    :quant 2
                    :ARG0-of (s10i5 / identity-91
                        :ARG1 (s10a2 / and
                            :op1 (s10x14 / 人类)
                            :op2 s10e)
                        :aspect state))
                :ARG2 (s10s3 / species
                    :quant 1)
                :aspect process)
            :mod (s10x12 / 极力)
            :aspect performance)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11x / 打算-01
    :ARG0 (s11p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s11x2 / 合成-01
        :ARG0 s11p
        :ARG1 (s11x3 / 人
            :example (s11a / and
                :op1 (s11i2 / individual-person
                    :name (s11n / name
                        :op1 "琼斯"))
                :op2 (s11x4 / 等)))
        :result (s11x5 / 人
            :mod (s11e / ethnic-group
                :name (s11n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect process)
    :purpose (s11t / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect endeavor)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 同意-01
        :ARG0 (s12x2 / 博士)
        :aspect performance
        :polarity -)
    :op2 (s12x3 / 协助-02
        :ARG0 s12x2
        :ARG1 (s12x5 / 人
            :quant (s12x6 / 众))
        :ARG2 (s12x4 / 逃走-01
            :ARG0 s12x5
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 回到-01
        :ARG1 (s13c2 / city-district
            :name (s13n / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect performance)
    :op2 (s13x2 / 告诉-01
        :ARG0 (s13a / and
            :op1 (s13x3 / 博士)
            :op2 (s13i3 / individual-person
                :name (s13n3 / name
                    :op1 "琼斯")))
        :ARG1 (s13x4 / 发动-01
            :ARG0 (s13e / ethnic-group
                :name (s13n4 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s13x5 / 袭击
                :quant 1
                :unit (s13x6 / 场))
            :aspect process)
        :ARG2 (s13i2 / individual-person
            :name (s13n2 / name
                :op1 "所罗门"))
        :aspect performance)
    :op3 (s13b / but-91
        :ARG2 (s13x7 / 认为-01
            :ARG0 (s13s / s13i2)
            :ARG1 (s13x8 / 可-02
                :ARG0 (s13x9 / 化解-01
                    :ARG1 (s13x10 / 危机
                        :mod (s13x11 / 这)
                        :unit (s13x12 / 场))
                    :manner (s13x13 / 谈判-01
                        :aspect process)
                    :aspect process)
                :aspect state))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14x / 杀害-01
        :ARG0 (s14e / ethnic-group
            :name (s14n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s14p / person
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s14x3 / 带到-01
        :ARG0 s14e
        :ARG1 (s14x6 / 博士)
        :ARG2 (s14x4 / 实验室
            :quant 1
            :unit (s14x5 / 个)
            :place (s14b / building
                :name (s14n2 / name
                    :op1 "帝国大厦")))
        :cause (s14x8 / 指令
            :possessor (s14i2 / individual-person
                :name (s14n4 / name
                    :op1 "格拉斯")))
        :aspect performance)
    :manner (s14x2 / 不料))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 继续-01
        :ARG0 (s15i2 / individual-person
            :name (s15n / name
                :op1 "格拉斯"))
        :ARG1 (s15x2 / 游说-01
            :ARG0 s15i2
            :ARG1 (s15x3 / 博士)
            :ARG2 (s15x4 / 计划
                :mod (s15x5 / 合成-01
                    :aspect process)
                :possessor s15i2)
            :aspect endeavor)
        :aspect endeavor)
    :op2 (s15x6 / 退而求其次-01
        :ARG0 s15i2
        :aspect performance)
    :op3 (s15c / consecutive
        :op1 (s15x7 / 到-01
            :ARG0 (s15a2 / and
                :op1 (s15p / person
                    :refer-person 3rd
                    :refer-number plural)
                :op2 (s15e / ethnic-group
                    :name (s15n2 / name
                        :op1 "戴"
                        :op2 "立克"
                        :op3 "人")))
            :ARG1 (s15x8 / 星球
                :mod (s15x9 / 新)
                :quant 1
                :unit (s15x10 / 个))
            :aspect activity)
        :op2 (s15x11 / 过-01
            :ARG1 (s15x13 / 新生)
            :mod (s15x12 / 重)
            :aspect process))
    :op4 (s15x14 / 改掉-00
        :ARG0 s15e
        :ARG1 (s15x15 / 惯性
            :mod (s15x16 / 入侵-01
                :aspect process)
            :mod (s15x17 / 杀戮-01
                :aspect process))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 同意-01
        :ARG0 (s16x3 / 博士)
        :aspect state)
    :op2 (s16x2 / 协助-02
        :ARG0 s16x3
        :ARG1 (s16i2 / individual-person
            :name (s16n / name
                :op1 "格拉斯"))
        :ARG2 (s16x4 / 注入-01
            :ARG0 s16x3
            :ARG1 (s16d / dna
                :possessor (s16e / ethnic-group
                    :name (s16n3 / name
                        :op1 "戴"
                        :op2 "立克")))
            :ARG2 (s16x5 / 人
                :mod (s16p / planet
                    :name (s16n2 / name
                        :op1 "地球"))
                :ARG0-of (s16x6 / 死-01
                    :mod (s16x7 / 已)
                    :aspect state))
            :ARG2-of (s16x8 / 成为-01
                :ARG0 s16x5
                :ARG1 (s16x9 / 人
                    :mod s16e)
                :aspect performance)
            :aspect performance)
        :aspect endeavor))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17i2 / implicit-argument)
    :op2 (s17h / have-reason-91
        :ARG1 (s17x / 解释-01
            :ARG0 (s17i3 / individual-person
                :name (s17n / name
                    :op1 "格拉斯"))
            :ARG3 (s17x2 / 需要-03
                :ARG0 (s17x3 / 工程
                    :mod (s17x4 / 基因))
                :aspect state))
        :ARG2 (s17a2 / and
            :op1 (s17x5 / 建立-01
                :ARG0 (s17p / person
                    :refer-person 3rd
                    :refer-number plural
                    :ARG0-of (s17x23 / 以-01
                        :ARG1 (s17x24 / 身份
                            :ARG1-of (s17i4 / identity-91
                                :ARG2 (s17x25 / 业主)))
                        :aspect state))
                :ARG1 (s17b / building
                    :name (s17n3 / name
                        :op1 "帝国大厦"))
                :ARG2 (s17c / city
                    :name (s17n2 / name
                        :op1 "纽约市"))
                :aspect performance)
            :op2 (s17x6 / 安装-01
                :ARG0 s17p
                :ARG1 (s17x7 / 接收器
                    :mod (s17x8 / 特别)
                    :quant 1
                    :unit (s17x10 / 个))
                :ARG2 (s17x9 / 天台)
                :aspect performance)
            :purpose (s17x11 / 待-01
                :ARG1 (s17x12 / 时
                    :temporal-of (s17x13 / 活跃-01
                        :ARG1 (s17x14 / 耀斑)
                        :degree intensifier
                        :aspect state))
                :aspect process)
            :ARG0-of (s17x15 / 即-02
                :ARG1 (s17x16 / 变成-01
                    :ARG1 (s17x17 / 人类
                        :mod (s17x18 / 这些))
                    :ARG2 (s17x19 / 人
                        :mod (s17e / ethnic-group
                            :name (s17n4 / name
                                :op1 "戴"
                                :op2 "立克")))
                    :temporal (s17x20 / 后
                        :op1 (s17t / temporal-quantity
                            :quant (s17x21 / 十多)
                            :unit (s17x22 / 分钟)))
                    :aspect process)
                :aspect state))))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 完成-01
        :ARG0 (s18x4 / 工程
            :mod (s18x5 / 基因))
        :mod (s18x6 / 已)
        :temporal (s18x7 / 时
            :mod (s18x8 / 这)))
    :op2 (s18x2 / 等待-01
        :ARG0 (s18x11 / 人
            :refer-number plural)
        :ARG1 (s18x9 / 来临-01
            :ARG0 (s18x10 / 耀斑))
        :temporal (s18x15 / 正在))
    :op3 (s18x3 / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "格拉斯"))
        :ARG1 (s18x13 / 异常-01
            :ARG0 (s18x14 / 基因))
        :manner (s18x12 / 忽然)))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19i3 / implicit-predicate)
    :ARG2 (s19h2 / have-reason-91
        :ARG1 (s19x / 動手脚-00
            :ARG1 (s19x4 / 工程)
            :aspect performance
            :cause-of (s19x2 / 变成-01
                :ARG0 (s19x3 / 人类)
                :aspect process))
        :ARG2 (s19a / and
            :op1 (s19x12 / 怀疑-01
                :ARG0 (s19x13 / 其余
                    :part (s19e2 / ethnic-group
                        :name (s19n2 / name
                            :op1 "戴"
                            :op2 "立克")))
                :ARG1 (s19i2 / individual-person
                    :name (s19n / name
                        :op1 "格拉斯"))
                :aspect state)
            :op2 (s19x8 / 认为-01
                :ARG0 (s19e / ethnic-group)
                :ARG1 (s19h3 / have-mod-91
                    :ARG0 (s19x11 / 态度)
                    :ARG1 (s19x9 / 软
                        :mod (s19x10 / 偏))
                    :aspect state)
                :aspect state)
            :op3 (s19x5 / 格格不入-01
                :ARG0 (s19a2 / and
                    :op1 (s19x6 / 作风
                        :temporal (s19x7 / 过去)))
                :aspect state))))

# ::snt 20
# sentence level graph:
(s20x / 制伏-00
    :ARG0 (s20p / person
        :refer-number plural
        :refer-person 3rd)
    :ARG1 (s20i2 / individual-person
        :name (s20n / name
            :op1 "格拉斯"))
    :temporal (s20x2 / 同时)
    :mod (s20x3 / 还)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21c / contrast-91
    :ARG2 (s21c2 / consecutive
        :op1 (s21x3 / 明白-01
            :ARG0 (s21i3 / individual-person
                :name (s21n4 / name
                    :op1 "琼斯"))
            :ARG1 (s21x5 / 指示-02
                :ARG0 (s21x6 / 博士)
                :aspect performance
                :place (s21c3 / city-district
                    :name (s21n3 / name
                        :op1 "胡佛"
                        :op2 "村")))
            :aspect state
            :temporal (s21x4 / 终于))
        :op2 (s21x / 走到-01
            :ARG0 (s21a / and
                :op1 (s21i2 / individual-person
                    :name (s21n2 / name
                        :op1 "塔罗"
                        :op2 "拉")))
            :ARG1 (s21x2 / 天台
                :place (s21b / building
                    :name (s21n / name
                        :op1 "帝国大厦")))
            :aspect performance)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 赶到-01
        :ARG0 (s22x6 / 博士)
        :ARG1 (s22x9 / 天台)
        :temporal (s22x7 / 时
            :mod (s22x14 / 这))
        :mod (s22x8 / 也)
        :aspect performance)
    :op2 (s22x2 / 试图-01
        :ARG0 s22x6
        :ARG1 (s22x10 / 拆走
            :ARG0 s22x6
            :ARG1 (s22x11 / 接收器
                :mod (s22x12 / 那))
            :aspect process)
        :aspect performance)
    :op3 (s22x3 / 成功-01
        :ARG0 s22x10
        :aspect performance
        :polarity -)
    :op4 (s22x4 / 击-01
        :ARG0 (s22x5 / 闪电)
        :ARG1 s22x6
        :result (s22x13 / 昏倒-01
            :ARG0 s22x6
            :aspect state)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23c / consecutive
    :op1 (s23x / 派出-01
        :ARG0 (s23e / ethnic-group
            :name (s23n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s23x3 / 奴隶
            :mod (s23x4 / 猪))
        :ARG1 (s23x5 / 试图-01
            :ARG0 s23x3
            :ARG1 (s23x6 / 杀掉-01
                :ARG0 s23x3
                :ARG1 (s23x7 / 博士)
                :aspect process)
            :aspect endeavor)
        :temporal (s23x8 / 此时)
        :aspect performance)
    :op2 (s23x2 / 幸免于难-01
        :ARG0 s23x7
        :reason (s23a / and
            :op1 (s23x9 / 出手-01
                :ARG0 (s23i3 / individual-person
                    :name (s23n2 / name
                        :op1 "琼斯"))
                :aspect performance)
            :op2 (s23x10 / 相救-00
                :ARG0 s23i3
                :aspect performance))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24c / consecutive
    :op1 (s24x / 醒来-01
        :ARG0 (s24x3 / 博士)
        :temporal (s24x4 / 后
            :ARG0 (s24x5 / 不久))
        :aspect state)
    :op2 (s24x2 / 意识-01
        :ARG0 s24x3
        :ARG1 (s24x6 / 改造-01
            :ARG1 (s24x7 / 人们)
            :ARG2 (s24e / ethnic-group
                :name (s24n / name
                    :op1 "戴"
                    :op2 "立克"))
            :mod (s24x8 / 已))))

# ::snt 25
# sentence level graph:
(s25h / have-reason-91
    :ARG0 (s25x / 深信-01
        :ARG0 (s25x3 / 博士)
        :ARG1 (s25x4 / 改造-01
            :ARG0 (s25e / ethnic-group
                :name (s25n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s25x5 / 人类
                :quant (s25x6 / 更多))
            :aspect process)
        :aspect state)
    :ARG1 (s25x2 / 诱使-00
        :ARG0 s25x3
        :ARG1 (s25e2 / ethnic-group
            :name (s25n2 / name
                :op1 "戴"
                :op2 "立克"))
        :ARG2 (s25x7 / 来到-01
            :ARG0 s25e2
            :ARG1 (s25x8 / 剧院
                :place-of (s25x9 / 工作-01
                    :ARG0 (s25i2 / individual-person
                        :name (s25n3 / name
                            :op1 "塔罗"
                            :op2 "拉"))
                    :aspect habitual))
            :aspect performance)
        :aspect endeavor))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 试图-01
        :ARG0 (s26e / ethnic-group
            :name (s26n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s26x3 / 杀死-01
            :ARG0 s26e
            :ARG1 (s26x4 / 博士))
        :temporal (s26x5 / 后
            :op1 (s26x6 / 发现-01
                :ARG0 s26e
                :ARG1 (s26x7 / 踪影
                    :possessor s26x4))))
    :op2 (s26x2 / 舍身取命-00
        :ARG0 (s26i2 / individual-person
            :name (s26n2 / name
                :op1 "格拉斯")))
    :op3 (s26x8 / 救-01
        :ARG0 s26i2
        :ARG1 s26x4
        :frequency (s26r / rate-entity-91
            :ARG1 1)))

# ::snt 27
# sentence level graph:
(s27b / but-91
    :ARG0 (s27c / consecutive
        :op1 (s27x / 见-01
            :ARG0 (s27e / ethnic-group
                :name (s27n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s27x2 / 此)
            :aspect state)
        :op2 (s27x3 / 令-01
            :ARG0 s27e
            :ARG1 (s27e2 / ethnic-group
                :name (s27n2 / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s27x6 / 改造-01
                    :temporal (s27x7 / 刚)
                    :aspect performance))
            :ARG2 (s27x4 / 攻击-01
                :ARG0 s27e2
                :ARG1 (s27x5 / 博士)
                :aspect process)
            :aspect endeavor))
    :ARG1 (s27x8 / 开火-01
        :ARG0 s27e2
        :ARG1 s27e
        :substitute (s27x9 / 服从-01
            :ARG0 s27e2
            :ARG1 (s27x10 / 指令)
            :aspect performance
            :polarity -)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28h / have-reason-91
    :ARG2 (s28x / 加入-02
        :ARG0 (s28x12 / 博士)
        :ARG2 (s28x9 / 基因
            :part-of (s28x10 / 领主
                :mod (s28x11 / 时间)))
        :aspect performance
        :causer (s28h2 / have-91
            :ARG0 (s28e / ethnic-group
                :name (s28n / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s28x4 / 改造-01
                    :aspect performance))
            :ARG1 (s28x2 / 意识
                :mod (s28x3 / 反抗-01
                    :aspect habitual))
            :aspect state)
        :temporal (s28x5 / 协助-02
            :ARG1 (s28i2 / individual-person
                :name (s28n2 / name
                    :op1 "格拉斯"))
            :ARG2 (s28x6 / 进入-01
                :ARG1 (s28x7 / 工程
                    :mod (s28x8 / 基因)))
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 不敌-01
        :ARG0 (s29e / ethnic-group
            :name (s29n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s29x4 / 袭击
            :mod (s29x5 / 火力)
            :mod (s29x6 / 强劲))
        :aspect state)
    :op2 (s29x2 / 全军覆没-01
        :mod (s29x7 / 几乎)
        :aspect state)
    :op3 (s29x3 / 决定-01
        :ARG0 (s29x12 / 台
            :quant 1
            :ARG0-of (s29x13 / 硕果仅存-01
                :aspect state))
        :ARG1 (s29x8 / 逃到-01
            :ARG1 (s29x9 / 时空
                :mod (s29x10 / 别)
                :quant 1
                :unit (s29x11 / 个))
            :aspect process)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30c / consecutive
    :op1 (s30x / 道别-01
        :ARG0 (s30a2 / and
            :op1 (s30x6 / 博士)
            :op2 (s30i3 / individual-person
                :name (s30n2 / name
                    :op1 "钟斯")))
        :ARG1 (s30x4 / 人
            :example (s30a / and
                :op1 (s30i2 / individual-person
                    :name (s30n / name
                        :op1 "培"
                        :op2 "罗拉"))
                :op2 (s30x5 / 等)))
        :aspect performance)
    :op2 (s30x2 / 回到-01
        :ARG0 s30a2
        :ARG1 (s30x7 / 底部
            :part-of (s30w / work-of-art
                :name (s30n4 / name
                    :op1 "自由"
                    :op2 "神像")))
        :aspect performance)
    :op3 (s30x3 / 乘坐-01
        :ARG0 s30a2
        :ARG1 (s30s / ship
            :name (s30n3 / name
                :op1 "TARDIS"))
        :aspect state)
    :op4 (s30x9 / 离开-01
        :ARG0 s30a2
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i2 / identity-91
        :ARG1 (s31x / 集
            :mod (s31x2 / 这))
        :ARG2 (s31x3 / 改造-01
            :ARG0 (s31e / ethnic-group
                :name (s31n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s31x4 / 人类)
            :ARG2 (s31x5 / 同类
                :possessor s31e)
            :ord (s31o / ordinal-entity
                :value 1
                :unit (s31x6 / 次))
            :aspect performance)
        :aspect state
        :polarity -)
    :op2 (s31h2 / have-91
        :ARG0 s31e
        :ARG1 (s31x7 / 计划
            :mod (s31x8 / 此))
        :mod (s31x9 / 就)
        :aspect state
        :place (s31s / show
            :name (s31n2 / name
                :op1 "背水一战"))))

# ::snt 32
# sentence level graph:
(s32x / 目睹-01
    :ARG1 (s32x2 / 成为-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "克拉拉"
                :op2 "·"
                :op3 "奥"
                :op4 "斯瓦尔德")
            :ARG1-of (s32i3 / identity-91
                :ARG2 (s32x3 / 女子
                    :mod (s32x4 / 神秘))
                :aspect state))
        :ARG1 (s32e / ethnic-group
            :name (s32n2 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect performance)
    :mod (s32x5 / 亲眼)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33i2 / identity-91
        :ARG1 (s33x2 / 集
            :mod (s33x3 / 这))
        :ARG2 (s33x4 / 剧集
            :part-of (s33s2 / show
                :name (s33n4 / name
                    :op1 (s33x14 / 异世)
                    :op2 (s33x13 / 奇人))
                :ord (s33o / ordinal-entity
                    :unit (s33x6 / 部)
                    :value 1)
                :ARG0-of (s33x11 / 为-02
                    :ARG1 (s33x12 / 背景)
                    :ARG2 (s33b / building
                        :name (s33n / name
                            :op1 "帝国大厦"))
                    :aspect state)))
        :aspect state
        :polarity -)
    :op2 (s33x / 到-01
        :ARG1 (s33x7 / 这儿)
        :mod (s33x8 / 就)
        :temporal (s33s / show
            :name (s33n2 / name
                :op1 "追捕")
            :temporal (s33d / date-entity
                :year 1966))
        :mod (s33x9 / 早)
        :aspect performance)
    :op3 (s33i3 / identity-91
        :ARG1 (s33x10 / 对手
            :possessor (s33p / person
                :refer-number singular
                :refer-person 3rd))
        :ARG2 (s33e / ethnic-group
            :name (s33n3 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 问-01
        :ARG0 s34i2
        :ARG1 (s34x5 / 认识-01
            :ARG0 s34i3
            :ARG1 (s34x6 / 博士)
            :manner (s34u / umr-unknown)
            :aspect state)
        :ARG2 s34i3
        :temporal (s34x3 / 时
            :op1 (s34x4 / 闲聊-01
                :ARG0 (s34a / and
                    :op1 (s34i2 / individual-person
                        :name (s34n / name
                            :op1 "塔罗拉"))
                    :op2 (s34i3 / individual-person
                        :name (s34n2 / name
                            :op1 "琼斯")))
                :aspect activity))
        :aspect performance)
    :op2 (s34x2 / 指-02
        :ARG0 s34i3
        :ARG1 (s34x7 / 相识-01
            :ARG0 (s34a2 / and
                :op1 s34i3
                :op2 s34x6)
            :place (s34x8 / 医院)
            :ARG1-of (s34i4 / identity-91
                :ARG2 (s34x9 / 事
                    :ARG1-of (s34i5 / identity-91
                        :ARG2 (s34x10 / 相遇-01
                            :ARG0 (s34x11 / 人
                                :quant 2)
                            :ord (s34o / ordinal-entity
                                :value 1
                                :unit (s34x12 / 次))
                            :temporal (s34s / show
                                :name (s34n3 / name
                                    :op1 "史密斯"
                                    :op2 "与"
                                    :op3 "琼斯"))
                            :aspect state))))
            :aspect performance)
        :aspect state))

# ::snt 35
# sentence level graph:
(s35b / but-91
    :ARG1 (s35x / 编写-01
        :ARG0 (s35i2 / individual-person
            :name (s35n / name
                :op1 "史蒂芬"
                :op2 "·"
                :op3 "莫法特"))
        :ARG1 (s35x2 / 剧本
            :part-of (s35s / show
                :name (s35n2 / name
                    :op1 "戴"
                    :op2 "立克"
                    :op3 "的"
                    :op4 "进化")))
        :aspect performance
        :mod (s35x12 / 原本))
    :ARG2 (s35h / have-reason-91
        :ARG0 (s35x3 / 出任-01
            :ARG0 s35i2
            :ARG1 (s35x10 / 编剧-00
                :ARG1 (s35s2 / show
                    :name (s35n3 / name
                        :op1 "眨眼"))
                :aspect habitual)
            :temporal (s35x11 / 后来)
            :aspect state)
        :ARG1 (s35x4 / 交由-01
            :ARG2 (s35x5 / 负责-01
                :ARG1 (s35x6 / 剧本
                    :part-of (s35x7 / 集
                        :mod (s35x8 / 这)))
                :aspect state)
            :mod (s35x9 / 才)
            :aspect performance)
        :aspect state))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 安排-01
        :ARG1 (s36x2 / 设在-01
            :ARG1 (s36x3 / 背景
                :possessor (s36x4 / 集
                    :mod (s36x5 / 这)))
            :ARG2 (s36d / date-entity
                :year 1930)
            :aspect state)
        :manner (s36x6 / 特意)
        :aspect performance)
    :op2 (s36h / have-reason-91
        :ARG0 (s36x7 / 认为-01
            :ARG0 (s36i2 / individual-person
                :name (s36n / name
                    :op1 "戴维斯"))
            :ARG1 (s36x8 / 侧重-01
                :ARG1 (s36x9 / 系列
                    :quant 2
                    :unit (s36x10 / 个))
                :ARG2 (s36a2 / and
                    :op1 (s36x11 / 当代)
                    :op2 (s36x12 / 未来))
                :aspect state
                :mod (s36x18 / 过于))
            :aspect state)
        :ARG1 (s36x13 / 认为-01
            :ARG0 s36i2
            :ARG1 (s36x14 / 吸引-01
                :ARG0 (s36x17 / 剧集)
                :ARG1 (s36x15 / 目光
                    :possessor (s36x16 / 观众))
                :aspect state)
            :aspect state)
        :aspect state))

# ::snt 37
# sentence level graph:
(s37x / 观看-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "雷娜"))
    :ARG1 (s37x3 / 电影
        :mod (s37x4 / 怪兽)
        :temporal (s37x5 / 旧时)
        :quant (s37x6 / 一些)
        :ARG0-of (s37x7 / 包括-01
            :ARG1 (s37w / work-of-art
                :name (s37n2 / name
                    :op1 "科学"
                    :op2 "怪人")
                :ARG1-of (s37x8 / 上映-01
                    :temporal (s37d / date-entity
                        :year 1931)
                    :aspect performance))
            :aspect state))
    :reason (s37t / thing
        :refer-person 3rd
        :refer-number singular)
    :manner (s37x2 / 特意)
    :aspect habitual
    :cause-of (s37x9 / 为-02
        :ARG0 s37i2
        :ARG1 (s37x10 / 背景
            :mod (s37x11 / 时代)
            :possessor (s37x14 / 集
                :mod (s37x15 / 这)))
        :ARG2 (s37d2 / date-entity
            :era (s37x12 / 大萧条))
        :temporal (s37x13 / 最终)
        :aspect state))

# ::snt 38
# sentence level graph:
(s38h / have-91
    :ARG0 (s38a / and
        :op1 (s38x3 / 稿
            :part-of (s38x5 / 集
                :mod (s38x6 / 这))
            :ord (s38o / ordinal-entity
                :value 1))
        :op2 (s38x7 / 剧本
            :mod (s38x8 / 最终)))
    :ARG1 (s38x / 出入
        :quant (s38x2 / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39i2 / implicit-argument
    :example (s39h / have-reason-91
        :ARG1 (s39b / but-91
            :ARG1 (s39x / 打算-01
                :ARG0 (s39i3 / individual-person
                    :name (s39n / name
                        :op1 "雷娜"))
                :ARG1 (s39x2 / 设在-01
                    :ARG0 s39i3
                    :ARG1 (s39x3 / 背景)
                    :ARG2 (s39x4 / 内
                        :op1 (s39x5 / 酒吧))
                    :aspect state)
                :aspect state)
            :ARG2 (s39x19 / 认为-01
                :ARG0 (s39i6 / individual-person
                    :name (s39n4 / name
                        :op1 "拉塞尔"
                        :op2 "·"
                        :op3 "T"
                        :op4 "·"
                        :op5 "戴维斯")
                    :ARG0-of (s39i7 / identity-91
                        :ARG1 (s39a4 / and
                            :op1 (s39x28 / 制作人
                                :place (s39x29 / 剧集)
                                :mod (s39x30 / 执行-01
                                    :aspect habitual))
                            :op2 (s39x26 / 编剧
                                :mod (s39x27 / 总)))
                        :aspect state))
                :ARG1 (s39x20 / 相符-01
                    :ARG0 (s39a3 / and
                        :op1 (s39x22 / 风格
                            :manner-of (s39x23 / 爵士乐
                                :ARG1-of (s39x24 / 播出-01
                                    :ARG0 (s39x25 / 酒吧)
                                    :aspect habitual)))
                        :op2 (s39x21 / 剧情))
                    :polarity -
                    :aspect state)
                :aspect state))
        :ARG2 (s39x6 / 改为-01
            :ARG0 s39i3
            :ARG1 s39x4
            :ARG2 (s39c / city-district
                :name (s39n2 / name
                    :op1 "胡佛"
                    :op2 "村")))
        :aspect performance))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40i4 / implicit-predicate)
    :op2 (s40x / 删除-01
        :ARG1 (s40x2 / 情节
            :ARG0-of (s40x3 / 发现-01
                :ARG0 (s40i3 / individual-person
                    :name (s40n3 / name
                        :op1 "塔罗拉"))
                :ARG1 (s40x9 / 笼子)
                :aspect performance
                :place (s40b / building
                    :name (s40n2 / name
                        :op1 "帝国大厦")
                    :ARG2-of (s40x4 / 装满-01
                        :ARG1 (s40x5 / 失败品
                            :ARG1-of (s40x6 / 实验-01
                                :aspect performance
                                :ARG0-of (s40i2 / identity-91
                                    :ARG1 (s40x7 / 改造-01
                                        :ARG2 (s40x8 / 人
                                            :mod (s40e / ethnic-group
                                                :name (s40n / name
                                                    :op1 "戴"
                                                    :op2 "立克")))
                                        :aspect performance))))
                        :aspect state))))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41x / 取景-01
        :ARG1 (s41c / city
            :name (s41n / name
                :op1 "纽约"))
        :aspect habitual)
    :op2 (s41i2 / implicit-predicate
        :ARG1 (s41x2 / 镜头
            :quant (s41x3 / 大部份)
            :part-of (s41x4 / 集
                :mod (s41x5 / 这))
            :ARG0-of (s41x6 / 包括-01
                :ARG1 (s41a2 / and
                    :op1 (s41p / park
                        :name (s41n2 / name
                            :op1 "中央公园"))
                    :op2 (s41b / building
                        :name (s41n3 / name
                            :op1 "帝国大厦"))
                    :op3 (s41w / work-of-art
                        :name (s41n4 / name
                            :op1 "自由"
                            :op2 "神像")))
                :aspect state))))

# ::snt 42
# sentence level graph:
(s42b / but-91
    :ARG0 (s42x / 众多-01
        :ARG0 (s42x2 / 地点
            :place-of (s42x3 / 拍摄-01
                :aspect habitual))
        :aspect state)
    :ARG1 (s42x4 / 完成-01
        :ARG0 (s42i2 / individual-person
            :name (s42n / name
                :op1 "占士"
                :op2 "·"
                :op3 "史唐")
            :ARG1-of (s42i3 / identity-91
                :ARG2 (s42x10 / 导演)
                :aspect state))
        :ARG1 (s42x7 / 拍摄-01
            :aspect habitual
            :quant (s42x8 / 所有)
            :place (s42x9 / 外景))
        :duration (s42t / temporal-quantity
            :mod (s42x5 / 只)
            :unit (s42x6 / 天)
            :quant 3)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43a2 / and
        :op1 (s43x / 取景-01
            :ARG1 (s43c / country
                :name (s43n / name
                    :op1 "英国"))
            :aspect habitual)
        :op2 (s43i2 / implicit-predicate
            :ARG1 (s43x8 / 其余
                :part (s43x9 / 镜头))))
    :op2 (s43x2 / 充当-01
        :ARG1 (s43p / park
            :name (s43n2 / name
                :op1 "布特"
                :op2 "公园")
            :ARG0-of (s43x3 / 位于-01
                :ARG1 (s43c3 / city
                    :name (s43n4 / name
                        :op1 "卡迪夫"))
                :aspect state))
        :ARG2 (s43c2 / city-district
            :name (s43n3 / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect state)
    :op3 (s43x4 / 拍摄-01
        :ARG1 (s43x5 / 剧院)
        :place (s43c4 / city
            :name (s43n5 / name
                :op1 "朗达卡嫩塔夫"))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44b / but-91
    :ARG1 (s44x / 拍摄-01
        :ARG1 (s44x2 / 实景
            :part-of (s44x3 / 集
                :mod (s44x4 / 这)))
        :place (s44c / country
            :name (s44n / name
                :op1 "美国"))
        :aspect habitual)
    :ARG2 (s44x5 / 修改-01
        :ARG1 (s44x6 / 距离
            :ARG0-of (s44i2 / identity-91
                :ARG1 (s44x10 / 之间
                    :op1 (s44x11 / 地标
                        :quant (s44x12 / 一些)))
                :aspect state))
        :reason (s44x7 / 考虑-01
            :ARG1 (s44x8 / 需要-01
                :ARG1 (s44x9 / 剧情)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 45
# sentence level graph:
(s45i2 / implicit-argument
    :example (s45a / and
        :op1 (s45h / have-reason-91
            :ARG1 (s45a2 / and
                :op1 (s45x / 看到-01
                    :ARG1 (s45x2 / 正面
                        :part-of (s45b / building
                            :name (s45n / name
                                :op1 "帝国大厦")))
                    :place (s45c / city-district
                        :name (s45n2 / name
                            :op1 "胡佛"
                            :op2 "村"))
                    :place (s45x3 / 中
                        :op1 (s45x4 / 剧))
                    :aspect state)
                :op2 (s45b2 / but-91
                    :ARG2 (s45x5 / 距离-01
                        :ARG0 (s45a3 / and
                            :op1 (s45p / park
                                :name (s45n3 / name
                                    :op1 "中央公园"))
                            :op2 s45b)
                        :ARG1 (s45x6 / 左右
                            :op1 (s45d / distance-quantity
                                :value 2
                                :unit (s45x7 / 公里)))
                        :mod (s45x11 / 事实上)
                        :aspect state)))
            :ARG2 (s45x8 / 错-01
                :ARG0 (s45x9 / 设定
                    :mod (s45x10 / 这))
                :aspect state)
            :aspect state)))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46i2 / implicit-predicate)
    :op2 (s46b / but-91
        :ARG1 (s46x / 有限-01
            :ARG1 (s46x2 / 距离-01
                :ARG0 (s46a2 / and
                    :op1 (s46w / work-of-art
                        :name (s46n / name
                            :op1 "自由"
                            :op2 "神像")
                        :place (s46x6 / 剧中))
                    :op2 (s46b2 / building
                        :name (s46n2 / name
                            :op1 "帝国大厦")))
                :aspect state)
            :aspect state
            :mod (s46x7 / 相当))
        :ARG2 (s46x3 / 距离-01
            :ARG1 (s46x5 / 两者)
            :ARG2 (s46d / distance-quantity
                :unit (s46x4 / 公里)
                :value 8)
            :aspect state
            :mod (s46x8 / 事实上))))

# ::snt 47
# sentence level graph:
(s47x / 遇到-01
    :ARG1 (s47x2 / 障碍
        :quant (s47x3 / 一些))
    :duration (s47x4 / 拍摄-01
        :ARG1 (s47x5 / 集
            :mod (s47x6 / 这))
        :aspect performance)
    :aspect state)

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48e / exist-91
        :ARG1 (s48x2 / 问题
            :ARG1-of (s48i2 / identity-91
                :ARG2 (s48b / but-91
                    :ARG1 (s48x9 / 打算-01
                        :ARG0 (s48i3 / individual-person
                            :name (s48n4 / name
                                :op1 "雷娜"))
                        :ARG1 (s48x11 / 停泊-01
                            :ARG0 (s48s / ship
                                :name (s48n3 / name
                                    :op1 "TARDIS"))
                            :ARG1 (s48x12 / 屋顶
                                :part-of (s48t / theater
                                    :name (s48n2 / name
                                        :op1 "百老汇"
                                        :op2 "剧院")))
                            :aspect process)
                        :aspect state
                        :mod (s48x10 / 原先))
                    :ARG2 (s48x3 / 改-01
                        :ARG1 (s48x8 / 地点)
                        :ARG2 (s48x7 / 下
                            :op1 (s48w / work-of-art
                                :name (s48n / name
                                    :op1 "自由"
                                    :op2 "神像")))
                        :aspect performance
                        :reason (s48x4 / 考虑-01
                            :ARG1 (s48x5 / 有限-01
                                :ARG0 (s48x6 / 资金)
                                :aspect state)
                            :aspect state)))
                :aspect state)
            :topic (s48x13 / 经费))
        :aspect state))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / implicit-predicate)
    :op2 (s49e / exist-91
        :ARG1 (s49x2 / 问题
            :ARG1-of (s49i3 / identity-91
                :ARG2 (s49x3 / 发现-01
                    :ARG0 (s49x12 / 剧组)
                    :ARG1 (s49x9 / 准备-01
                        :ARG1 (s49x10 / 手套
                            :possessor (s49i4 / individual-person
                                :name (s49n / name
                                    :op1 "格拉斯"))
                            :mod (s49x11 / 特制))
                        :aspect performance)
                    :aspect state
                    :temporal (s49x4 / 直到
                        :op1 (s49t / temporal-quantity
                            :mod (s49x5 / 前
                                :op1 (s49x6 / 拍摄-01))
                            :unit (s49x7 / 刻)
                            :value 1))
                    :mod (s49x8 / 才))
                :aspect state)
            :topic (s49x13 / 道具))
        :aspect state))

# ::snt 50
# sentence level graph:
(s50x / 要求-01
    :ARG0 (s50x2 / 剧组)
    :ARG1 (s50x3 / 演员)
    :ARG2 (s50x4 / 戴上-01
        :ARG0 s50x3
        :ARG1 (s50x5 / 手套
            :material (s50x6 / 皮制)
            :ARG1-of (s50x7 / 专用-01
                :ARG2 (s50x8 / 烧焊)
                :aspect state))
        :aspect process)
    :purpose (s50x9 / 解决-01
        :ARG1 (s50x10 / 问题
            :mod (s50x11 / 这))
        :aspect process)
    :aspect state
    :mod (s50x12 / 只能))

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51x / 难题
        :mod (s51x2 / 拍摄-01
            :aspect habitual)
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x3 / 被迫-01
                :ARG1 (s51x4 / 延迟-01
                    :ARG0 (s51x5 / 拍摄-01
                        :ARG1 (s51x6 / 幕
                            :quant 1
                            :mod (s51x7 / 其中)
                            :place (s51p / park
                                :name (s51n / name
                                    :op1 "中央公园")))
                        :aspect habitual)
                    :aspect state)
                :reason (s51x8 / 不足-01
                    :ARG0 (s51x9 / 光线)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x / 首播-01
        :ARG0 (s52c / company
            :name (s52n2 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 (s52s / show
            :name (s52n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :temporal (s52d / date-entity
            :year 2007
            :month 4
            :day 28)
        :aspect performance)
    :op2 (s52x2 / 吸引-02
        :ARG0 s52s
        :ARG1 (s52x3 / 人
            :quant 6970000)
        :ARG2 (s52x5 / 收看-01
            :aspect performance)
        :mod (s52x4 / 共)
        :aspect performance)
    :op3 (s52x6 / 名列-01
        :ARG0 s52s
        :ARG1 (s52o / ordinal-entity
            :value 7)
        :place (s52x7 / 排行榜
            :mod (s52x8 / 收视)
            :temporal (s52x9 / 星期
                :mod (s52x10 / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53i2 / identity-91
        :ARG1 (s53x6 / 得分-00
            :ARG0 (s53x7 / 集
                :mod (s53x8 / 这))
            :aspect performance)
        :ARG2 (s53s / score-entity
            :value 85
            :unit (s53x9 / 分))
        :aspect state)
    :op2 (s53x / 满意-01
        :ARG0 (s53x2 / 影评人)
        :ARG1 s53x7
        :mod (s53x5 / 大致)
        :aspect state)
    :topic (s53x3 / 指数
        :degree-of (s53x4 / 欣赏-01
            :aspect habitual)))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x16 / 给-01
        :ARG0 (s54i5 / individual-person
            :name (s54n4 / name
                :op1 "特"
                :op2 "拉维斯"
                :op3 "·"
                :op4 "费科")
            :ARG0-of (s54h2 / have-org-role-91
                :ARG1 (s54c / company
                    :name (s54n5 / name
                        :op1 "IGN"))))
        :ARG1 (s54x18 / 集
            :mod (s54x19 / 这))
        :ARG2 (s54s / score-on-scale-91
            :ARG1 6.7
            :ARG3 10
            :ARG1-of (s54h3 / have-mod-91
                :ARG2 (s54x20 / 不过不失)
                :aspect state))
        :aspect performance)
    :op2 (s54x / 欣赏-01
        :ARG0 s54i5
        :ARG1 (s54a2 / and
            :op1 (s54x2 / 反应-01
                :ARG0 (s54x3 / 化学)
                :ARG1 (s54a3 / and
                    :op1 (s54i2 / individual-person
                        :name (s54n / name
                            :op1 "田纳特"))
                    :op2 (s54i3 / individual-person
                        :name (s54n2 / name
                            :op1 "阿吉曼")))
                :aspect performance)
            :op2 (s54x4 / 化妆-01
                :ARG1 (s54x5 / 奴隶
                    :mod (s54x6 / 猪))
                :aspect performance)
            :op3 (s54x7 / 人性化
                :mod (s54e / ethnic-group
                    :name (s54n3 / name
                        :op1 "戴"
                        :op2 "立克"))))
        :aspect state)
    :op3 (s54b / but-91
        :ARG2 (s54x8 / 直言-01
            :ARG0 s54i5
            :ARG1 (s54h / have-91
                :ARG0 s54x18
                :ARG1 (s54x12 / 地方
                    :mod (s54x13 / 合理
                        :polarity -)
                    :quant (s54x14 / 太多))
                :cause-of (s54x15 / 大打折扣-01
                    :ARG0 s54x18
                    :aspect performance)
                :aspect state)
            :temporal (s54x9 / 同时)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x4 / 给-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "阿拉斯"
                :op2 "代尔")
            :ARG0-of (s55h / have-org-role-91
                :ARG1 (s55n2 / newspaper
                    :name (s55n3 / name
                        :op1 "影音"
                        :op2 "俱乐部")
                    :ARG1 (s55i3 / identity-91
                        :ARG2 (s55x5 / 报纸
                            :mod (s55x6 / 娱乐))
                        :aspect state))))
        :ARG1 (s55x8 / 集
            :mod (s55x9 / 这))
        :ARG2 (s55s / score-on-scale-91
            :ARG1 (s55b / b))
        :aspect performance)
    :op2 (s55x / 赞扬-02
        :ARG0 s55i2
        :ARG1 (s55a2 / and
            :op1 (s55x7 / 作用-01
                :ARG0 (s55i5 / individual-person
                    :name (s55n8 / name
                        :op1 "琼斯"))
                :place (s55x10 / 剧中)
                :aspect performance)
            :op2 (s55x2 / 演出-01
                :ARG0 (s55x3 / 配角
                    :refer-number plural)
                :aspect habitual))
        :aspect performance)
    :op3 (s55b2 / but-91
        :ARG2 (s55x11 / 表示-02
            :ARG0 s55i2
            :ARG1 (s55x12 / 不解-01
                :ARG0 s55i2
                :ARG1 (s55u / umr-unknown
                    :reason-of (s55x13 / 变成-01
                        :ARG0 (s55e / ethnic-group
                            :name (s55n4 / name
                                :op1 "戴"
                                :op2 "立克"))
                        :ARG1 (s55x14 / 人
                            :refer-number plural)
                        :ARG2 (s55x15 / 奴隶
                            :mod (s55x16 / 猪))
                        :aspect performance))
                :aspect state)
            :aspect performance))
    :op4 (s55x17 / 认为-01
        :ARG0 s55i2
        :ARG1 (s55h2 / have-reason-91
            :ARG1 (s55x18 / 严重-01
                :ARG0 (s55x19 / 歧视
                    :mod (s55x20 / 种族))
                :place (s55c / city
                    :name (s55n5 / name
                        :op1 "纽约"))
                :temporal (s55d / date-entity
                    :era 1930)
                :aspect state)
            :ARG2 (s55x21 / 成为-01
                :ARG0 (s55i4 / individual-person
                    :name (s55n7 / name
                        :op1 "罗所门")
                    :ARG0-of (s55x23 / 身为-01
                        :ARG1 (s55x24 / 黑人)
                        :aspect state))
                :ARG1 (s55x22 / 领袖
                    :place (s55c2 / city-district
                        :name (s55n6 / name
                            :op1 "胡佛"
                            :op2 "村")))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56a / and
    :op1 (s56x / 喜欢-01
        :ARG0 (s56i2 / individual-person
            :name (s56n2 / name
                :op1 "尼克"
                :op2 "·"
                :op3 "里昂斯")
            :ARG1-of (s56h / have-org-role-91
                :ARG2 (s56m / magazine
                    :name (s56n3 / name
                        :op1 "DVD"
                        :op2 "Talk"))))
        :ARG1 (s56x9 / 人
            :mod (s56e / ethnic-group
                :name (s56n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect state)
    :op2 (s56b / but-91
        :ARG2 (s56x2 / 指-02
            :ARG0 s56i2
            :ARG1 (s56x3 / 为主-01
                :ARG0 (s56x10 / 集
                    :mod (s56x11 / 这))
                :ARG1 (s56a2 / and
                    :op1 (s56x4 / 杀戮-01
                        :aspect process)
                    :op2 (s56x5 / 逃跑-01
                        :aspect process))
                :cause-of (s56x6 / 觉得-01
                    :ARG0 (s56x7 / 人)
                    :ARG1 (s56x8 / 沉闷)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 认为-02
        :ARG0 (s57x3 / 作者
            :ARG0-of (s57i4 / implicit-predicate
                :ARG1 (s57b / book
                    :name (s57n4 / name
                        :op1 "谁"
                        :op2 "是"
                        :op3 "博士")
                    :ARG1-of (s57i5 / identity-91
                        :ARG2 (s57b2 / book
                            :name (s57n5 / name
                                :op1 "Who"
                                :op2 "Is"
                                :op3 "the"
                                :op4 "Doctor"))))))
        :ARG1 (s57x4 / 加入-02
            :ARG1 (s57x5 / 演员
                :mod (s57c / country
                    :name (s57n / name
                        :op1 "美国"))
                :example (s57a2 / and
                    :op1 (s57i2 / individual-person
                        :name (s57n2 / name
                            :op1 "安德鲁"
                            :op2 "·"
                            :op3 "嘉菲"))
                    :op2 (s57i3 / individual-person
                        :name (s57n3 / name
                            :op1 "赖安"
                            :op2 "·"
                            :op3 "卡恩斯"))))
            :aspect performance)
        :ARG2 (s57x6 / 事
            :value 1
            :unit (s57x7 / 件)
            :ARG0-of (s57x8 / 有趣-01))
        :aspect state)
    :op2 (s57x2 / 赞许-01
        :aspect state))

# ::snt 58
# sentence level graph:
(s58b / but-91
    :ARG1 (s58x / 欣赏-01
        :ARG0 (s58x3 / 作者)
        :ARG1 (s58a / and
            :op1 (s58x4 / 企图-01
                :ARG0 (s58e / ethnic-group
                    :name (s58n / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s58x5 / 改造-01
                    :ARG1 (s58x6 / 人类)
                    :aspect process)
                :aspect state)
            :op2 (s58x7 / 设在-01
                :ARG1 (s58x8 / 背景)
                :ARG2 (s58c / city
                    :name (s58n2 / name
                        :op1 "纽约市")
                    :temporal (s58d / date-entity
                        :era (s58x9 / 大萧条)))
                :aspect state))
        :aspect state)
    :ARG2 (s58x2 / 认为-01
        :ARG0 s58x3
        :ARG1 (s58x10 / 发挥-01
            :ARG0 (s58i2 / individual-person
                :name (s58n3 / name
                    :op1 "雷娜"))
            :ARG1 s58a
            :mod (s58x11 / 好好)
            :cause-of (s58x12 / 不足-01
                :ARG0 (s58x13 / 深度
                    :possessor (s58x14 / 故事))
                :aspect state)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59x / 满意-01
    :ARG0 (s59p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s59x2 / 集
        :mod (s59x3 / 这))
    :mod (s59x4 / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1i4 :overlap s1x)
        (s1x :overlap s1d)
        (s2x2 :overlap s2x6)
        (s2x6 :overlap s2x7)
        (s2h :overlap s2x2)
        (s2x7 :overlap s2x4)
        (document-creation-time :before s2x2)
        (s3x :overlap s3x2)
        (s3x2 :overlap s3x3)
        (s3x3 :overlap s3x4)
        (s3x4 :after s3x5)
        (s3x5 :after s3x13)
        (document-creation-time :before s3x)
        (s4x :overlap s4x6)
        (s4x :overlap s4x8)
        (document-creation-time :before s4x)
        (s3x :overlap s5x2)
        (s5x2 :overlap s5x3)
        (document-creation-time :before s5x)
        (s5x2 :after s6x)
        (s6x :overlap s6x3)
        (s7x :before s7x4)
        (s7x4 :after s7x5)
        (s7x4 :overlap s7x5)
        (s7x :before s7x2)
        (s6x :after s7x)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x :after s8x3)
        (s8x3 :overlap s8x5)
        (s8x :after s9x)
        (s9x :after s9x6)
        (s9x6 :after s10x)
        (s10x :overlap s10x2)
        (s10x2 :before s10x17)
        (s10x2 :after s10x6)
        (s10x6 :overlap s10x7)
        (s10x7 :after s10x9)
        (s10x6 :overlap s10x11)
        (s10x6 :after s10x13)
        (s10x2 :after s11x)
        (s11x :overlap s11x2)
        (s11x :after s12x)
        (s12x :overlap s12x3)
        (s12x3 :overlap s12x4)
        (s12x4 :after s13x)
        (s13x :after s13x2)
        (s13x2 :overlap s13x7)
        (s13x2 :after s13x4)
        (s13x7 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (s13x9 :overlap s13x13)
        (s13x7 :after s14x)
        (s14x :overlap s14x3)
        (s14x3 :after s15x)
        (s15x :overlap s15x2)
        (s15x2 :overlap s15x5)
        (s15x :overlap s15x6)
        (s15x6 :after s15x7)
        (s15x7 :overlap s15x11)
        (s15x6 :overlap s15x14)
        (s15x :after s16x)
        (s16x :overlap s16x2)
        (s16x2 :before s16x6)
        (s16x2 :overlap s16x4)
        (s16x4 :after s16x8)
        (s15x :overlap s17x)
        (s17x :overlap s17x2)
        (s17x2 :before s17x5)
        (s17x5 :overlap s17x23)
        (s17x5 :overlap s17x6)
        (s17x6 :overlap s17x11)
        (s17x11 :after s17x13)
        (s17x :overlap s17x15)
        (s17x15 :overlap s17x16)
        (s17x :after s18x)
        (s18x :overlap s18x2)
        (s18x :overlap s18x3)
        (s18x3 :overlap s18x13)
        (s18x3 :before s19x)
        (s19x :after s19x2)
        (s19x :before s19x12)
        (s19x12 :overlap s19x8)
        (s19x8 :overlap s19h3)
        (s19x8 :overlap s19x5)
        (s19x :overlap s20x)
        (document-creation-time :before s21x3)
        (s21x3 :before s21x5)
        (s21x3 :after s21x)
        (s21x :overlap s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x3)
        (s22x3 :after s22x4)
        (s22x4 :overlap s22x13)
        (s22x13 :overlap s23x)
        (s23x :overlap s23x5)
        (s23x5 :overlap s23x6)
        (s22x5 :after s23x2)
        (s23x2 :before s23x9)
        (s23x9 :overlap s23x10)
        (s23x10 :after s24x)
        (s24x :after s24x2)
        (s24x2 :before s24x6)
        (s24x2 :overlap s25x)
        (s25x :after s25x4)
        (s25x :overlap s25x2)
        (s25x2 :overlap s25x7)
        (s25x9 :contained s25x7)
        (s25x2 :after s26x)
        (s26x :overlap s26x3)
        (s26x :before s26x6)
        (s26x :after s26x2)
        (s26x2 :overlap s26x8)
        (s26x8 :after s27x)
        (s27x :overlap s27x3)
        (s27x3 :before s27x6)
        (s27x3 :overlap s27x4)
        (s27x3 :after s27x8)
        (s27x8 :overlap s27x9)
        (s27x8 :before s28x)
        (s27x :overlap s28x4)
        (s27x4 :overlap s28x5)
        (s28x5 :overlap s28x6)
        (s28x :after s29x)
        (s29x :overlap s29x2)
        (s29x2 :after s29x3)
        (s29x3 :overlap s29x13)
        (s29x3 :overlap s29x8)
        (s29x8 :after s30x)
        (s30x :after s30x2)
        (s30x2 :after s30x3)
        (s30x3 :overlap s30x9)
        (document-creation-time :before s31x3)
        (s31x3 :overlap s31h2)
        (document-creation-time :before s32x)
        (s32x :overlap s32x2)
        (document-creation-time :before s33d)
        (s33x :overlap s33d)
        (document-creation-time :before s34x)
        (s34x :before s34x5)
        (s34x :overlap s34x4)
        (s34x :overlap s34x2)
        (s34x7 :overlap s34x10)
        (s34x2 :before s34x7)
        (document-creation-time :before s35x)
        (s35x :after s35x3)
        (s35x3 :after s35x4)
        (s35x4 :overlap s35x5)
        (document-creation-time :before s36x)
        (s36x :overlap s36x2)
        (s36x :overlap s36x7)
        (s36x7 :overlap s36x8)
        (s36x7 :overlap s36x13)
        (s36x13 :after s36x14)
        (document-creation-time :before s37x)
        (s37x :overlap s37x7)
        (s37x :before s37x8)
        (s36x :after s37x)
        (document-creation-time :before s38h)
        (document-creation-time :before s39x)
        (s39x :overlap s39x2)
        (s39x2 :overlap s39x19)
        (s39x19 :overlap s39x20)
        (s39x20 :overlap s39x24)
        (s39x :after s39x6)
        (document-creation-time :before s40x)
        (s40x :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x4 :before s40x6)
        (s40x6 :overlap s40x7)
        (document-creation-time :before s41x)
        (s41x :overlap s41x6)
        (document-creation-time :before s42x)
        (s42x :overlap s42x3)
        (s42x3 :overlap s42x4)
        (s42x4 :overlap s42x7)
        (document-creation-time :before s43x)
        (s43x :overlap s43x2)
        (s43x2 :overlap s43x3)
        (s43x :overlap s43x4)
        (document-creation-time :before s44x)
        (s44x :before s44x5)
        (s44x5 :overlap s44x7)
        (s44x7 :overlap s44x8)
        (s1x :after s47x)
        (document-creation-time :before s48x9)
        (s48x9 :overlap s48x11)
        (s48x9 :after s48x3)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x5)
        (document-creation-time :before s49x3)
        (s49x2 :after s50x)
        (s50x :overlap s50x4)
        (s50x :overlap s50x9)
        (document-creation-time :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :overlap s51x5)
        (s51x3 :overlap s51x8)
        (s52d :overlap s52x)
        (document-creation-time :before s52d)
        (s52x :overlap s52x2)
        (s52x2 :overlap s52x5)
        (s52x2 :overlap s52x6)
        (document-creation-time :before s53x6)
        (s53x6 :overlap s53x)
        (document-creation-time :before s54x16)
        (s54x16 :overlap s54x)
        (s54x :overlap s54x2)
        (s54x :overlap s54x4)
        (s54x :overlap s54x8)
        (s54x8 :overlap s54h)
        (s54x8 :overlap s54x15)
        (document-creation-time :before s55x4)
        (s55x4 :overlap s55x)
        (s55x :overlap s55x7)
        (s55x :overlap s55x2)
        (s55x :overlap s55x11)
        (s55x11 :overlap s55x12)
        (s55x12 :overlap s55x13)
        (s55x11 :overlap s55x17)
        (s55x17 :overlap s55x18)
        (s55x18 :overlap s55x21)
        (s55x21 :overlap s55x23)
        (document-creation-time :before s56x)
        (s56x :overlap s56x2)
        (s56x2 :overlap s56x3)
        (s56x3 :before s56x6)
        (document-creation-time :before s57x)
        (s57x :before s57x4)
        (s57x :overlap s57x8)
        (s57x2 :overlap s58x)
        (s58x :before s58x4)
        (s58x4 :overlap s58x5)
        (s58x4 :overlap s58x7)
        (s58x :overlap s58x2)
        (s58x2 :before s58x10)
        (s58x10 :after s58x12)
        (s58x2 :overlap s59x))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2h)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x4)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x2)
        (root :modal author)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x8)
        (root :modal author)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x3)
        (root :modal author)
        (author :full-affirmative s9i4)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x6)
        (author :full-affirmative s10i5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x17)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x3)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :partial-affirmative s13x4)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (root :modal author)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x11)
        (author :full-affirmative s15x16)
        (author :full-affirmative s15x17)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x8)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x2)
        (root :modal author)
        (author :full-affirmative s17x2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x23)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x13)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x15)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19h2)
        (author :full-affirmative s19x2)
        (author :full-negative s19x7)
        (author :full-affirmative s19x12)
        (author :full-affirmative s19x10)
        (author :full-affirmative s19h3)
        (author :full-affirmative s19x8)
        (author :full-negative s19x5)
        (root :modal author)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x10)
        (author :full-affirmative s22x2)
        (author :full-negative s22x3)
        (author :full-affirmative s22x13)
        (author :full-affirmative s22x4)
        (root :modal author)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x2)
        (root :modal author)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x3)
        (author :full-negative s27x9)
        (author :full-affirmative s27x8)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x10)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28h)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x3)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x2)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x3)
        (author :full-negative s31i2)
        (author :full-affirmative s31h2)
        (root :modal author)
        (author :full-affirmative s32i3)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-negative s33i2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x11)
        (root :modal author)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x10)
        (author :full-affirmative s34x7)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x10)
        (author :full-affirmative s35x3)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35h)
        (root :modal author)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x8)
        (author :full-affirmative s36x7)
        (author :partial-affirmative s36x14)
        (author :neutral-affirmative s36x14)
        (author :full-affirmative s36h)
        (root :modal author)
        (author :full-affirmative s37x8)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x9)
        (root :modal author)
        (author :full-affirmative s38h)
        (root :modal author)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x30)
        (author :full-affirmative s39i7)
        (author :full-affirmative s39x24)
        (author :full-negative s39x20)
        (author :full-affirmative s39x19)
        (author :full-affirmative s39h)
        (root :modal author)
        (author :full-affirmative s40x8)
        (author :full-affirmative s40x7)
        (author :full-affirmative s40x5)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x6)
        (author :full-affirmative s40x4)
        (root :modal author)
        (author :full-affirmative s41x)
        (author :full-affirmative s41x6)
        (root :modal author)
        (author :full-affirmative s42x3)
        (author :full-affirmative s42x)
        (author :full-affirmative s42i3)
        (author :full-affirmative s42x7)
        (author :full-affirmative s42x4)
        (root :modal author)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x3)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x4)
        (root :modal author)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x8)
        (author :full-affirmative s44x7)
        (author :full-affirmative s44x5)
        (root :modal author)
        (author :neutral-affirmative s45x)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x8)
        (author :full-affirmative s45h)
        (root :modal author)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46x)
        (author :full-affirmative s46x3)
        (root :modal author)
        (author :full-affirmative s47x4)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x12)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x8)
        (author :full-affirmative s48i3)
        (author :full-affirmative s48i2)
        (root :modal author)
        (author :full-affirmative s49x6)
        (author :full-affirmative s49x4)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x9)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49e)
        (root :modal author)
        (author :full-affirmative s50x7)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x9)
        (author :full-affirmative s50x)
        (root :modal author)
        (author :full-affirmative s51x2)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x4)
        (author :full-negative s51x8)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51i2)
        (root :modal author)
        (author :full-affirmative s52x)
        (author :full-affirmative s52x5)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x6)
        (root :modal author)
        (author :full-affirmative s53x6)
        (author :full-affirmative s53i2)
        (author :full-affirmative s53x)
        (root :modal author)
        (author :full-affirmative s54h3)
        (author :full-affirmative s54x16)
        (author :full-affirmative s54x2)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-negative s54x13)
        (author :full-affirmative s54x15)
        (author :full-affirmative s54h)
        (author :full-affirmative s54x8)
        (root :modal author)
        (author :full-affirmative s55i3)
        (author :full-affirmative s55x4)
        (author :full-affirmative s55x7)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x13)
        (author :full-affirmative s55x12)
        (author :full-affirmative s55x11)
        (author :full-affirmative s55x18)
        (author :full-affirmative s55x23)
        (author :neutral-negative s55x21)
        (author :full-affirmative s55h2)
        (author :full-affirmative s55x17)
        (root :modal author)
        (author :full-affirmative s56x)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56x6)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (author :full-affirmative s58x5)
        (author :full-affirmative s58x4)
        (author :full-affirmative s58x7)
        (author :full-affirmative s58x)
        (author :full-negative s58x10)
        (author :full-affirmative s58x12)
        (author :full-negative s58x10)
        (author :full-affirmative s58x2)
        (root :modal author)
        (author :partial-negative s59x)
        (author :partial-negative s59x))
    :coref ((s1s :same-entity s3x6)
        (s2x5 :same-entity s3x15)
        (s2i4 :same-entity s3i4)
        (s3x6 :same-entity s4x3)
        (s3s2 :same-entity s5x5)
        (s3s2 :same-entity s5x5)
        (s3x15 :same-entity s5x7)
        (s3i4 :same-entity s5i3)
        (s3b :same-entity s5b)
        (s7e :subset-of s7x9)
        (s5x7 :same-entity s7x10)
        (s3e :same-entity s7e)
        (s7x9 :same-entity s8p)
        (s7e :same-entity s8e)
        (s7x9 :same-entity s9p)
        (s8e :same-entity s9e)
        (s9i3 :same-entity s10i2)
        (s9e :same-entity s10e)
        (s10x9 :same-event s11t)
        (s10i2 :same-entity s11p)
        (s5a :same-entity s11x3)
        (s10e :same-entity s11e)
        (s11x3 :same-entity s12x5)
        (s12x2 :same-entity s13x3)
        (s11i2 :same-entity s13i3)
        (s11e :same-entity s13e)
        (s13x4 :same-event s13x10)
        (s13x3 :same-entity s14x6)
        (s10i2 :same-entity s14i2)
        (s13i2 :same-entity s14p)
        (s13e :same-entity s14e)
        (s14i2 :same-entity s15i2)
        (s14x6 :same-entity s15x3)
        (s14x3 :same-entity s15x)
        (s15x3 :same-entity s16x3)
        (s15i2 :same-entity s16i2)
        (s15e :same-entity s16e)
        (s16x :same-event s17i2)
        (s16i2 :same-entity s17i3)
        (s14b :same-entity s17b)
        (s5c :same-entity s17c)
        (s16e :same-entity s17e)
        (s17i3 :same-entity s18i2)
        (s17x14 :same-entity s18x10)
        (s18i2 :same-entity s19i2)
        (s17e :same-entity s19e)
        (s18x3 :same-event s19i3)
        (s19i2 :same-entity s20i2)
        (s19e :same-entity s20p)
        (s13i3 :same-entity s21i2)
        (s16x3 :same-entity s21x4)
        (s17b :same-entity s21b)
        (s13c2 :same-entity s21c2)
        (s21x4 :same-entity s22x6)
        (s21x5 :same-entity s22x9)
        (s17x7 :same-entity s22x11)
        (s22x6 :same-entity s23x7)
        (s21i2 :same-entity s23i3)
        (s19e :same-entity s23e)
        (s23x7 :same-entity s24x3)
        (s17x17 :same-entity s24x7)
        (s23e :same-entity s24e)
        (s24x3 :same-entity s25x3)
        (s23e :same-entity s25e)
        (s21i3 :same-entity s25i2)
        (s25e :same-entity s26e)
        (s25x3 :same-entity s26x4)
        (s19i2 :same-entity s26i2)
        (s26e :same-entity s27e)
        (s24x6 :same-event s27x6)
        (s26x4 :same-entity s27x5)
        (s26x2 :same-event s27x2)
        (s27x5 :same-entity s28x2)
        (s26i2 :same-entity s28i2)
        (s27x6 :same-event s28x10)
        (s27e2 :same-entity s28e)
        (s27e2 :same-entity s29e)
        (s28x2 :same-entity s30x6)
        (s21i3 :same-entity s30i2)
        (s23i3 :same-entity s30i3)
        (s1s :same-entity s31x)
        (s28x10 :subset-of s31x3)
        (s29e :same-entity s31e)
        (s31e :same-entity s32e)
        (s21b :same-entity s33b)
        (s1s2 :same-entity s33s2)
        (s3e :same-entity s33e)
        (s30x6 :same-entity s34x6)
        (s30i2 :same-entity s34i2)
        (s23i3 :same-entity s34i3)
        (s34x5 :same-event s34x7)
        (s34x7 :same-event s34x10)
        (s1s :same-entity s35s)
        (s35s :same-entity s36x4)
        (s36x13 :same-event s37t)
        (s36x4 :same-entity s37x14)
        (s37x14 :same-entity s38x5)
        (s37i2 :same-entity s39i3)
        (s13c2 :same-entity s39c)
        (s36i2 :same-entity s39i6)
        (s1s2 :same-entity s39x29)
        (s34i2 :same-entity s40i2)
        (s5b :same-entity s40b)
        (s33e :same-entity s40e)
        (s39h :same-event s40i4)
        (s38x5 :same-entity s41x4)
        (s6p :same-entity s41p)
        (s5b :same-entity s41b)
        (s30w :same-entity s41w)
        (s5c :same-entity s41c)
        (s39c :same-entity s43c2)
        (s1s :same-entity s44x3)
        (s40b :same-entity s45b)
        (s43c2 :same-entity s45c)
        (s41p :same-entity s45p)
        (s41w :same-entity s46w)
        (s45b :same-entity s46b2)
        (s45a :same-event s46i2)
        (s46w :same-entity s48w)
        (s28i2 :same-entity s49i4)
        (s48e :same-event s49i2)
        (s49x5 :same-entity s50x2)
        (s49x6 :same-event s50x10)
        (s45p :same-entity s51p)
        (s1s :same-entity s52s)
        (s1x :same-event s52x)
        (s52s :same-entity s53x7)
        (s53x7 :same-entity s54x18)
        (s2i7 :same-entity s54i2)
        (s2i6 :same-entity s54i3)
        (s3e :same-entity s54e)
        (s54x18 :same-entity s55x8)
        (s34i3 :same-entity s55i5)
        (s54e :same-entity s55e)
        (s54x5 :same-entity s55x15)
        (s13i2 :same-entity s55i4)
        (s45c :same-entity s55c2)
        (s55e :same-entity s56e)
        (s1s :same-entity s56x10)
        (s57x3 :same-entity s58x3)
        (s56e :same-entity s58e)
        (s5c :same-entity s58c)
        (s39i3 :same-entity s58i2)
        (s58x3 :same-entity s59p)
        (s56x10 :same-entity s59x2)))

### Differences between run 1 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 show; identity-91 :ARG2 集; 集 :part 系列; 系列 :part show; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 电视剧; 电视剧; 电视剧 :topic 科幻; 科幻; 电视剧 :place country ... (10 more)
  you have, the gold does not: 集 :part show; 系列 :part 集; 系列 :quant 3; 系列 :mod show
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; individual-person; 出演-00 :ARG0 individual-person; 出演-00; 出演-00 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 人; 人; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name ... (27 more)
  you have, the gold does not: have-91 :ARG1 person; person; person :name name; have-91 :ARG2 戏份; 戏份 :mod 重; 重; 重 :degree intensifier; have-91 :subtraction and; and :op1 饰演-01; 饰演-01 :ARG0 person; person; person :name name; and :op2 扮演-01; 扮演-01 :ARG0 person ... (5 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 这; 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 改造-01 :medium building; 试图-01 :aspect performance; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 成功; 阻止-02 :reason 合作-01 ... (4 more)
  you have, the gold does not: 讲述-01 :ARG1 试图-01; 改造-01 :instrument building; 试图-01 :aspect endeavor; and :op3 成功-01; 成功-01; 成功-01 :ARG0 阻止-01; 阻止-01; 阻止-01 :ARG0 人; 人; 人 :quant 众; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :aspect performance; 成功-01 :manner 合作-01 ... (4 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 这; 人 :mod 共; 共; 为主-01 :ARG0 评价; 为主-01 :ARG1 不过不失
  you have, the gold does not: 收看-01 :ARG0 人; 为主-01 :ARG1 评价; 为主-01 :ARG2 不过不失
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 上; 提到-01 :ARG1 到-01; 到-01; 到-01 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 博士; 到-01 :ARG1 city; city :temporal date-entity; 到-01 :purpose 见证-01; 落成-01 :ARG0 building; 落成-01 :aspect performance; 到-01 :aspect performance
  you have, the gold does not: 提到-01 :ARG1 见证-01; and :op1 博士; and :op2 person; person; person :name name; 落成-01 :ARG1 building; 见证-01 :temporal 到-00; 到-00; 到-00 :ARG1 city; 到-00 :temporal date-entity
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91; but-91 :ARG2 出现-01; name :op1 "中央公园"; 失踪-01 :aspect state
  you have, the gold does not: name :op1 "中央"; name :op2 "公园"; 出现-01 :mod 然而; 然而
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG1 and; and :op1 余下-01; 余下-01; 余下-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 余下-01 :ARG1 人; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; person ... (17 more)
  you have, the gold does not: and :op1 发现-01; 发现-01 :ARG1 余下-00; 余下-00; 余下-00 :ARG1 人; 余下-00 :location 背水一战; 背水一战; 发现-01 :temporal None; None; None :op1 查明-01; 逃亡-01 :ARG0 他们; 他们; 逃亡-01 :mod 并; 并
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: consecutive; consecutive :op1 掳走-01; 掳走-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 势力 :mod person; 壮大-01 :aspect process; consecutive :op2 合成-01; 合成-01 :ARG0 person; 具-01 :ARG0 人; 具-01; 具-01 :ARG1 智慧; 智慧 ... (2 more)
  you have, the gold does not: and; and :op1 掳走-01; 掳走-01 :ARG0 ethnic-group; 势力 :possessor ethnic-group; and :op2 合成-01; 合成-01 :ARG0 ethnic-group; 人 :mod 智慧; 合成-01 :ARG2 人
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: consecutive; consecutive :op1 改造-01; 改造-01 :ARG0 person; person :refer-number plural; 改造-01 :ARG1 人类; 人类; 人类 :ord ordinal-entity; ordinal-entity :unit 名; 名; identity-91 :ARG1 人类; identity-91 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person ... (7 more)
  you have, the gold does not: and; and :op1 改造-01; 改造-01 :ARG0 他们; 他们; 改造-01 :ARG1 person; person :name name; person :ord ordinal-entity; identity-91 :ARG1 person; identity-91 :ARG2 富商; 改造-01 :mod 已; 已; 改造-01 :manner 成功; and :op2 推举-01; 推举-01 :ARG0 他们 ... (4 more)
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; 感觉-01 :ARG0 individual-person; identity-91 :ARG1 体验; identity-91; identity-91 :ARG0 感情; 感情; identity-91 :aspect state; 体验 :possessor ethnic-group; 感觉-01 :aspect performance; 感觉-01 :temporal 后; 后; 后 :op1 当上-01 ... (36 more)
  you have, the gold does not: 称-02 :ARG0 person; person; person :name name; 感觉-01 :ARG0 person; 感觉-01 :temporal None; None; None :op1 当上-01; 当上-01 :ARG0 person; and :op2 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 要; 要; 要 :ARG1 进步; 进步 ... (19 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 打算-01 :ARG0 person; person :refer-number singular; person :refer-person 3rd; 合成-01 :ARG0 person; 合成-01 :ARG1 人; 人; 人 :example and; and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 等; 合成-01 :result 人; 人 ... (5 more)
  you have, the gold does not: 打算-01 :ARG0 他; 他; 合成-01 :ARG0 他; 他; 合成-01 :ARG1 person; person :name name; person :mod 等; 等 :op1 人; 合成-01 :ARG2 person; person; person :mod ethnic-group; 打算-01 :purpose 合成-01
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: 同意-01 :aspect performance; 协助-02 :ARG1 人; 人; 人 :quant 众; 众; 逃走-01 :ARG0 人
  you have, the gold does not: 同意-01 :aspect state; 博士; 协助-02 :ARG1 众人; 众人; 逃走-01 :ARG0 众人
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; 回到-01; 回到-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "胡佛"; name :op2 "村"; 回到-01 :aspect performance; consecutive :op2 告诉-01; 告诉-01 :ARG0 and; and :op1 博士; and :op2 individual-person; individual-person ... (27 more)
  you have, the gold does not: and :op1 告诉-01; 告诉-01 :ARG0 博士; 告诉-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :ARG0 ethnic-group; 袭击-01 :aspect process; 告诉-01 :ARG2 person; person; person :name name; and :op2 but-91; but-91 :ARG1 认为-01; 认为-01 :ARG0 person; person; person :name name ... (3 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; 杀害-01; 杀害-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 杀害-01 :ARG1 person; person; person :refer-number singular; person :refer-person 3rd; 杀害-01 :aspect performance ... (25 more)
  you have, the gold does not: empty
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and; and :op1 继续-01; 继续-01; 继续-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "格拉斯"; 继续-01 :ARG1 游说-01; 游说-01; 游说-01 :ARG0 individual-person; 游说-01 :ARG1 博士; 博士; 游说-01 :ARG2 计划 ... (55 more)
  you have, the gold does not: empty
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01; 同意-01 :ARG0 博士; 博士; 同意-01 :aspect state; and :op2 协助-02; 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 individual-person; individual-person; individual-person :name name; name; name :op1 "格拉斯" ... (32 more)
  you have, the gold does not: empty
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and; and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01; 解释-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "格拉斯"; 解释-01 :ARG3 需要-03; 需要-03 ... (83 more)
  you have, the gold does not: empty
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: and; and :op1 完成-01; 完成-01; 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 完成-01 :mod 已; 已; 完成-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 等待-01 ... (23 more)
  you have, the gold does not: empty
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01; 变成-01 :ARG0 人类; 人类 ... (42 more)
  you have, the gold does not: empty
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; person; person :refer-number plural; person :refer-person 3rd; 制伏-00 :ARG1 individual-person; individual-person; individual-person :name name; name; name :op1 "格拉斯"; 制伏-00 :temporal 同时; 同时; 制伏-00 :mod 还; 还 ... (1 more)
  you have, the gold does not: empty
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; consecutive; consecutive :op1 明白-01; 明白-01; 明白-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "琼斯"; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 博士 ... (28 more)
  you have, the gold does not: empty
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01; 赶到-01 :ARG0 博士; 博士; 赶到-01 :ARG1 天台; 天台; 赶到-01 :temporal 时; 时; 时 :mod 这; 这; 赶到-01 :mod 也; 也; 赶到-01 :aspect performance ... (27 more)
  you have, the gold does not: empty
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01; 派出-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 派出-01 :ARG1 奴隶; 奴隶; 奴隶 :mod 猪; 猪; 派出-01 :ARG1 试图-01 ... (30 more)
  you have, the gold does not: empty
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: consecutive; consecutive :op1 醒来-01; 醒来-01; 醒来-01 :ARG0 博士; 博士; 醒来-01 :temporal 后; 后; 后 :ARG0 不久; 不久; 醒来-01 :aspect state; consecutive :op2 意识-01; 意识-01; 意识-01 :ARG0 博士; 意识-01 :ARG1 改造-01 ... (11 more)
  you have, the gold does not: empty
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 深信-01; 深信-01 :ARG0 博士; 博士; 深信-01 :ARG1 改造-01; 改造-01; 改造-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 改造-01 :ARG1 人类 ... (30 more)
  you have, the gold does not: empty
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 试图-01 :ARG1 杀死-01; 杀死-01; 杀死-01 :ARG0 ethnic-group; 杀死-01 :ARG1 博士; 博士 ... (22 more)
  you have, the gold does not: empty
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91; but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01; 见-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 见-01 :ARG1 此; 此; 见-01 :aspect state ... (33 more)
  you have, the gold does not: empty
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG2 加入-02; 加入-02; 加入-02 :ARG0 博士; 博士; 加入-02 :ARG2 基因; 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :aspect performance; 加入-02 :causer have-91; have-91 ... (29 more)
  you have, the gold does not: empty
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01; 不敌-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 火力; 袭击 :mod 强劲 ... (26 more)
  you have, the gold does not: empty
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive; consecutive :op1 道别-01; 道别-01; 道别-01 :ARG0 and; and; and :op1 博士; 博士; and :op2 individual-person; individual-person; individual-person :name name; name; name :op1 "钟斯"; 道别-01 :ARG1 人; 人 ... (36 more)
  you have, the gold does not: empty
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 改造-01; 改造-01; 改造-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴" ... (29 more)
  you have, the gold does not: empty
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 目睹-01; 目睹-01 :ARG1 成为-01; 成为-01; 成为-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "克拉拉"; name :op2 "·"; name :op3 "奥"; name :op4 "斯瓦尔德"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女子 ... (14 more)
  you have, the gold does not: empty
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 剧集; 剧集; show :part 剧集; show; show :name name; name; name :op1 异世 ... (52 more)
  you have, the gold does not: empty
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 问-01; 问-01 :ARG0 individual-person; 问-01 :ARG1 认识-01; 认识-01; 认识-01 :ARG0 individual-person; 认识-01 :ARG1 博士; 博士; 认识-01 :manner umr-unknown; umr-unknown; 认识-01 :aspect state; 问-01 :ARG2 individual-person; 问-01 :temporal 时 ... (54 more)
  you have, the gold does not: empty
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91; but-91 :ARG1 编写-01; 编写-01; 编写-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "史蒂芬"; name :op2 "·"; name :op3 "莫法特"; 编写-01 :ARG1 剧本; 剧本; show :part 剧本; show ... (40 more)
  you have, the gold does not: empty
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and; and :op1 安排-01; 安排-01; 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 背景; 背景 :possessor 集; 集; 集 :mod 这; 这; 设在-01 :ARG2 date-entity; date-entity; date-entity :year 1930 ... (44 more)
  you have, the gold does not: empty
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 观看-01; 观看-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "雷娜"; 观看-01 :ARG1 电影; 电影; 电影 :mod 怪兽; 怪兽; 电影 :temporal 旧时; 旧时; 电影 :quant 一些; 一些 ... (40 more)
  you have, the gold does not: empty
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91; have-91 :ARG0 and; and; and :op1 稿; 稿; 集 :part 稿; 集; 集 :mod 这; 这; 稿 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; and :op2 剧本; 剧本 ... (7 more)
  you have, the gold does not: empty
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; but-91; but-91 :ARG1 打算-01; 打算-01; 打算-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "雷娜"; 打算-01 :ARG1 设在-01; 设在-01 ... (65 more)
  you have, the gold does not: empty
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 删除-01; 删除-01 :ARG1 情节; 情节; 发现-01 :ARG0 情节; 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "塔罗拉" ... (30 more)
  you have, the gold does not: empty
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: and; and :op1 取景-01; 取景-01; 取景-01 :ARG1 city; city; city :name name; name; name :op1 "纽约"; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 镜头; 镜头 :quant 大部份 ... (26 more)
  you have, the gold does not: empty
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 众多-01; 众多-01 :ARG0 地点; 地点; 拍摄-01 :place 地点; 拍摄-01; 拍摄-01 :aspect habitual; 众多-01 :aspect state; but-91 :ARG1 完成-01; 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name ... (24 more)
  you have, the gold does not: empty
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 取景-01; 取景-01; 取景-01 :ARG1 country; country; country :name name; name; name :op1 "英国"; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余 ... (36 more)
  you have, the gold does not: empty
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 实景; 实景; 集 :part 实景; 集; 集 :mod 这; 这; 拍摄-01 :place country; country; country :name name; name; name :op1 "美国" ... (23 more)
  you have, the gold does not: empty
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and; and :op1 看到-01; 看到-01; 看到-01 :ARG1 正面; 正面; building :part 正面; building; building :name name ... (43 more)
  you have, the gold does not: empty
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; but-91; but-91 :ARG1 有限-01; 有限-01; 有限-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 and; and; and :op1 work-of-art; work-of-art; work-of-art :name name ... (26 more)
  you have, the gold does not: empty
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01; 遇到-01 :ARG1 障碍; 障碍; 障碍 :quant 一些; 一些; 遇到-01 :duration 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 集; 集; 集 :mod 这; 这; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: empty
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 but-91; but-91; but-91 :ARG1 打算-01; 打算-01; 打算-01 :ARG0 individual-person; individual-person; individual-person :name name ... (46 more)
  you have, the gold does not: empty
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 发现-01; 发现-01; 发现-01 :ARG0 剧组; 剧组; 发现-01 :ARG1 准备-01 ... (29 more)
  you have, the gold does not: empty
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 剧组; 要求-01 :ARG1 演员; 演员; 要求-01 :ARG2 戴上-01; 戴上-01; 戴上-01 :ARG0 演员; 戴上-01 :ARG1 手套; 手套; 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01 ... (14 more)
  you have, the gold does not: empty
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and; and :op1 难题; 难题; 难题 :mod 拍摄-01; 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01 ... (19 more)
  you have, the gold does not: empty
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: and; and :op1 首播-01; 首播-01; 首播-01 :ARG0 company; company; company :name name; name; name :op1 "BBC"; name :op2 "One"; 首播-01 :ARG1 show; show; show :name name; name; name :op1 "戴" ... (36 more)
  you have, the gold does not: empty
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 得分-00; 得分-00; 得分-00 :ARG0 集; 集; 集 :mod 这; 这; 得分-00 :aspect performance; identity-91 :ARG2 score-entity; score-entity; score-entity :value 85; score-entity :unit 分 ... (15 more)
  you have, the gold does not: empty
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: and; and :op1 给-01; 给-01; 给-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "特"; name :op2 "拉维斯"; name :op3 "·"; name :op4 "费科"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 company ... (79 more)
  you have, the gold does not: empty
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: and; and :op1 给-01; 给-01; 给-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 newspaper; newspaper; newspaper :name name ... (112 more)
  you have, the gold does not: empty
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and; and :op1 喜欢-01; 喜欢-01; 喜欢-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "尼克"; name :op2 "·"; name :op3 "里昂斯"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 magazine; magazine ... (41 more)
  you have, the gold does not: empty
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and; and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; book; book :name name; name; name :op1 "谁"; name :op2 "是"; name :op3 "博士" ... (47 more)
  you have, the gold does not: empty
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: but-91; but-91 :ARG1 欣赏-01; 欣赏-01; 欣赏-01 :ARG0 作者; 作者; 欣赏-01 :ARG1 and; and; and :op1 企图-01; 企图-01; 企图-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴" ... (44 more)
  you have, the gold does not: empty
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01; 满意-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 满意-01 :ARG1 集; 集; 集 :mod 这; 这; 满意-01 :mod 总括而言; 总括而言; 满意-01 :aspect state
  you have, the gold does not: empty
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before date-entity(s1)); (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (root :modal author); (author :full-affirmative identity-91(s1)); (author :full-affirmative 播放-01(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (root :modal author); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 扮演-01(s2)); (author :full-affirmative 重-02(s2)); (author :full-affirmative have-91(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (root :modal author); (author :full-affirmative 继承-01(s3)); (author :full-affirmative 改造-01(s3)); (author :full-affirmative 试图-01(s3)); (author :full-affirmative 合作-01(s3)) ... (691 more)

### Differences between run 2 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: identity-91 :ARG2 集; 集; 集 :part 系列; identity-91 :ARG1 show; identity-91; 电视剧 :topic 科幻; 系列 :ord ordinal-entity; ordinal-entity :value 3; 集 :ord ordinal-entity; ordinal-entity; identity-91 :aspect state
  you have, the gold does not: show :ord ordinal-entity; 系列 :quant 3; show :part 系列; 电视剧 :mod 科幻
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; individual-person; 出演-00 :ARG0 individual-person; 出演-00; 出演-00 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 人; 人; 人 :mod ethnic-group; identity-91 :aspect state; individual-person :subtraction and ... (22 more)
  you have, the gold does not: and :op1 饰演-01; 饰演-01 :ARG0 person; person; person :name name; and :op2 扮演-01; 扮演-01 :ARG0 person; person; person :name name; 扮演-01 :ARG1 person; person; person :name name; and :op3 have-91; have-91 :ARG1 person; person ... (7 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 继承-01 :aspect performance; 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 改造-01 :medium building; 试图-01 :aspect performance; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 阻止-02 :reason 合作-01; and :op2 individual-person; individual-person ... (2 more)
  you have, the gold does not: 继承-01 :aspect state; 讲述-01 :ARG1 试图-01; 试图-01 :aspect process; 改造-01 :instrument building; and :op3 阻止-01; 阻止-01; 阻止-01 :aspect performance; 阻止-01 :ARG0 众人; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :manner 合作-01; and :op2 person; person; person :name name ... (1 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共; and :op2 为主-01; 为主-01 :ARG0 评价; 评价
  you have, the gold does not: 收看-01 :ARG0 人; 吸引-02 :mod 共; and :op2 评价-01; 评价-01; 评价-01 :aspect performance; 评价-01 :ARG1 集; 评价-01 :ARG2 为主-01
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 到-01 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 博士; 到-01 :ARG1 city; 见证-01 :ARG0 and
  you have, the gold does not: 到-01 :ARG1 and; and :op1 博士; and :op2 person; person; person :name name; 到-01 :goal city
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91; but-91 :ARG2 出现-01
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG1 and; and :op1 余下-01; 余下-01; 余下-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 余下-01 :ARG1 人; 人; 人 :quant 4; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person ... (7 more)
  you have, the gold does not: and :op1 发现-01; 发现-01 :ARG1 余下-00; 余下-00; 余下-00 :aspect state; 余下-00 :ARG1 person; person :quant 4; 余下-00 :temporal 后; 余下-00 :mod 仅; 仅; 逃亡-01 :ARG0 person; 逃亡-01 :goal 时代
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: consecutive; consecutive :op1 掳走-01; 势力 :mod person; 壮大-01 :aspect process; consecutive :op2 合成-01; 具-01 :ARG0 人; 具-01; 具-01 :ARG1 智慧; 具-01 :aspect state; 合成-01 :result 人; 人; 人 :mod ethnic-group
  you have, the gold does not: and; and :op1 掳走-01; 壮大-01 :aspect performance; 壮大-01 :ARG0 person; 势力 :possessor person; and :op2 合成-01; have-91 :ARG1 人; have-91; have-91 :aspect state; have-91 :ARG2 智慧; 合成-01 :ARG2 ethnic-group
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: consecutive; consecutive :op1 改造-01; 改造-01 :ARG1 人类; 人类; 人类 :ord ordinal-entity; ordinal-entity :unit 名; 名; identity-91 :ARG1 人类; identity-91; identity-91 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 ... (8 more)
  you have, the gold does not: and; and :op1 改造-01; 改造-01 :ARG1 person; person; person :mod 富商; person :ord ordinal-entity; person :name name; 改造-01 :ARG2 ethnic-group; 改造-01 :mod 已; 已; and :op2 推举-01; 推举-01 :ARG1 person
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; 称-02 :ARG1 感觉-01; 感觉-01 :ARG0 individual-person; identity-91 :ARG0 感情; identity-91 :aspect state; 体验 :possessor ethnic-group; 当上-01 :ARG0 individual-person; 当上-01 :ARG1 人; 人; 人 :mod ethnic-group; and :op2 have-reason-91; have-reason-91 ... (22 more)
  you have, the gold does not: 称-02 :ARG0 person; person; person :name name; and :op2 感觉-01; 感觉-01 :ARG0 person; identity-91 :ARG2 感情; 当上-01 :ARG1 person; 当上-01 :ARG2 ethnic-group; 感觉-01 :quote 称-02; and :op3 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 have-condition-91; have-condition-91; have-condition-91 :ARG1 拥有-01 ... (10 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 人 :example and; and :op1 individual-person; individual-person; individual-person :name name; 合成-01 :result 人; 人; 人 :mod ethnic-group; 打算-01 :purpose thing; thing; thing :refer-person 3rd; thing :refer-number singular; 打算-01 :aspect endeavor
  you have, the gold does not: 打算-01 :aspect state; include-91 :ARG2 人; include-91; include-91 :ARG1 and; and :op1 person; person; person :name name; 合成-01 :ARG2 ethnic-group; 打算-01 :purpose-of? 为此; 为此
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: 同意-01 :aspect performance; and :op2 协助-02; 协助-02 :ARG1 人; 人; 人 :quant 众; 众; 逃走-01 :ARG0 人
  you have, the gold does not: 同意-01 :aspect state; and :op2 利用-01; 利用-01; 利用-01 :aspect performance; 利用-01 :ARG0 博士; 利用-01 :ARG1 协助-02; 协助-02 :ARG1 众人; 众人; 逃走-01 :ARG0 众人
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; 回到-01; 回到-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "胡佛"; name :op2 "村"; 回到-01 :aspect performance; consecutive :op2 告诉-01; and :op2 individual-person; individual-person; individual-person :name name; 发动-01 :ARG1 袭击 ... (19 more)
  you have, the gold does not: and :op1 告诉-01; and; and :op2 person; person; person :name name; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :aspect process; 袭击-01 :ARG0 ethnic-group; 袭击-01 :quant 1; 告诉-01 :ARG2 person; person; person :name name; and :op2 认为-01 ... (7 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: 带到-01 :ARG0 ethnic-group; 实验室 :unit 个; 个; 实验室 :place building; 带到-01 :cause 指令; 指令 :possessor individual-person; individual-person; individual-person :name name; and :manner 不料; 不料
  you have, the gold does not: 杀害-01 :mod 也; 也; 带到-01 :ARG0 众人; 众人; 众人 :mod s14dl2; building :part 实验室; 带到-01 :manner 指令; 指令 :possessor person; person; person :name name
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: 继续-01 :ARG0 individual-person; individual-person; individual-person :name name; 游说-01 :ARG0 individual-person; 游说-01 :ARG2 计划; 计划; 计划 :mod 合成-01; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01; 退而求其次-01; 退而求其次-01 :ARG0 individual-person; 退而求其次-01 :aspect performance ... (40 more)
  you have, the gold does not: 继续-01 :aspect performance; 继续-01 :ARG0 person; person :name name; 游说-01 :aspect performance; 游说-01 :ARG0 person; 游说-01 :ARG2 合成-01; 合成-01 :poss-of? 博士; and :op2 指-02; 指-02; 指-02 :aspect performance; 指-02 :ARG0 person; 指-02 :ARG1 重生-00; 重生-00; 重生-00 :aspect performance ... (3 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: 协助-02 :ARG1 individual-person; individual-person; individual-person :name name; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 人 :mod planet; planet; planet :name name; name; name :op1 "地球"; 死-01 :ARG0 人; 死-01 :mod 已 ... (9 more)
  you have, the gold does not: 协助-02 :aspect performance; 协助-02 :ARG1 person; person; person :name name; 注入-01 :ARG0 person; 注入-01 :ARG1 DNA; DNA; DNA :possessor ethnic-group; 死-01 :ARG1 人
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG0 individual-person; individual-person; individual-person :name name; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因 ... (50 more)
  you have, the gold does not: and :op1 解释-01; 解释-01 :aspect performance; 解释-01 :ARG0 person; person :name name; 解释-01 :ARG1 需要-01; 需要-01; 需要-01 :aspect state; 需要-01 :ARG0 基因工程; 基因工程; 基因工程 :mod 这; 这; 需要-01 :ARG1 能源; 能源; 能源 :quant 大量 ... (9 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :mod 已; 已; 完成-01 :temporal 时; 时; 时 :mod 这; 这; 等待-01 :ARG0 人; 人; 人 :refer-number plural; 等待-01 :ARG1 来临-01; 来临-01 ... (11 more)
  you have, the gold does not: 完成-01 :aspect performance; 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 等待-01 :aspect activity; 等待-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 等待-01 :ARG1 来临-00; 来临-00; 来临-00 :aspect performance; 来临-00 :ARG1 耀斑 ... (9 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; have-reason-91 :ARG2 and; and :op1 怀疑-01; 怀疑-01 :ARG0 其余 ... (23 more)
  you have, the gold does not: and :op1 产生-01; 产生-01; 产生-01 :aspect performance; 产生-01 :ARG0 ethnic-group; 产生-01 :ARG1 怀疑-01; 怀疑-01 :ARG0 ethnic-group; 怀疑-01 :ARG1 person; person; person :name name; 产生-01 :mod 已; 已; 产生-01 :temporal 原来; 原来; 认为-01 :ARG1 态度 ... (17 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; person :refer-number plural; person :refer-person 3rd; 制伏-00 :ARG1 individual-person; individual-person; individual-person :name name; 制伏-00 :temporal 同时; 制伏-00 :mod 还; 还; 制伏-00 :aspect performance
  you have, the gold does not: 制伏-01; 制伏-01 :aspect performance; 制伏-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 制伏-01 :ARG1 person; person :name name; name; 制伏-01 :mod 同时
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; consecutive; consecutive :op1 明白-01; 明白-01 :ARG0 individual-person; individual-person; individual-person :name name; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 指示-02 :aspect performance; 指示-02 :place city-district; city-district; city-district :name name ... (12 more)
  you have, the gold does not: and :op1 明白-01; 明白-01 :aspect performance; 明白-01 :ARG0 person; person; person :name name; 明白-01 :ARG1 指示; 指示; 指示 :ARG0 博士; 指示 :ARG2 person; person; person :refer-person 3rd; person :refer-number singular; 指示 :location 村; 村 ... (14 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: 赶到-01 :temporal 时; 时; 时 :mod 这; 这; 赶到-01 :mod 也; 也; and :op2 试图-01; 试图-01; 试图-01 :ARG0 博士; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process ... (16 more)
  you have, the gold does not: and :op2 拆走-00; 拆走-00; 拆走-00 :aspect process; 拆走-00 :ARG0 博士; 拆走-00 :ARG1 接收器; 拆走-00 :purpose-of? s22ff; and :op3 击致-00; 击致-00; 击致-00 :aspect performance; 击致-00 :polarity -; 击致-00 :ARG1 博士; 击致-00 :ARG2 昏倒-00; 昏倒-00; 昏倒-00 :aspect performance ... (3 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01 :ARG1 奴隶; 奴隶; 奴隶 :mod 猪; 派出-01 :ARG1 试图-01; 试图-01; 试图-01 :ARG0 奴隶; 试图-01 :ARG1 杀掉-01; 杀掉-01 :ARG0 奴隶; 试图-01 :aspect endeavor; 派出-01 :temporal 此时; consecutive :op2 幸免于难-01; 幸免于难-01 ... (10 more)
  you have, the gold does not: and :op1 派出-01; 派出-01 :ARG1 猪; 奴隶-00 :ARG1 猪; 奴隶-00; 奴隶-00 :aspect state; 派出-01 :ARG2 杀掉-01; 杀掉-01 :ARG0 猪; 猪; 相救-00 :ARG0 person; person; person :name name; 相救-00 :ARG1 博士; 博士; 相救-00 :temporal 此时 ... (7 more)
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: consecutive; consecutive :op1 醒来-01; 醒来-01 :ARG0 博士; 后 :ARG0 不久; 醒来-01 :aspect state; consecutive :op2 意识-01; 意识-01 :ARG1 改造-01; 改造-01 :ARG1 人们; 人们
  you have, the gold does not: and; and :op1 醒来-01; 醒来-01 :aspect performance; 醒来-01 :ARG1 博士; 后 :op1 不久; and :op2 意识-01; 意识-01 :aspect performance; 意识-01 :ARG1 人; 人; 人 :refer-number plural; 改造-01 :ARG1 人; 改造-01 :aspect performance
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 深信-01; 深信-01 :ARG0 博士; 深信-01 :ARG1 改造-01; 深信-01 :aspect state; have-reason-91 :ARG1 诱使-00; 诱使-00; 诱使-00 :ARG0 博士; 诱使-00 :ARG1 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克" ... (11 more)
  you have, the gold does not: and; and :op1 深信-00; 深信-00; 深信-00 :aspect state; 深信-00 :ARG0 博士; 深信-00 :ARG1 改造-01; and :op2 诱使-01; 诱使-01; 诱使-01 :aspect performance; 诱使-01 :ARG0 博士; 诱使-01 :ARG1 ethnic-group; 诱使-01 :ARG2 来到-01; 来到-01 :ARG1 ethnic-group; 来到-01 :goal 剧院 ... (3 more)
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; 试图-01 :ARG1 杀死-01; 杀死-01 :ARG1 博士; 试图-01 :temporal 后; consecutive :op2 舍身取命-00; 舍身取命-00 :ARG0 individual-person; individual-person; individual-person :name name; consecutive :op3 救-01; 救-01 :ARG0 individual-person; 救-01 :frequency rate-entity-91 ... (2 more)
  you have, the gold does not: and; and :op1 发现-01; 发现-01 :aspect performance; and :op2 杀死-01; 杀死-01 :aspect process; 杀死-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 杀死-01 :temporal 后; and :op3 救-01; 救-01 :aspect performance; 救-01 :ARG0 person; person ... (3 more)
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91; but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01 :ARG0 ethnic-group; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 令-01; 令-01 :ARG0 ethnic-group; 令-01 :ARG1 ethnic-group; 改造-01 :temporal 刚; 刚 ... (9 more)
  you have, the gold does not: and; and :op1 见-01; 见-01 :aspect performance; 见-01 :ARG0 s27dl; 见-01 :ARG1 攻击-01; and :op2 服从-01; 服从-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; and :op3 开火-00; 开火-00; 开火-00 :aspect performance; 开火-00 :ARG0 person ... (3 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG2 加入-02; 加入-02; 加入-02 :ARG0 博士; 加入-02 :ARG2 基因; 领主 :part 基因; 加入-02 :aspect performance; 加入-02 :causer have-91; have-91; have-91 :ARG0 ethnic-group; 改造-01 :ARG1 ethnic-group; 改造-01; 改造-01 :aspect performance; have-91 :ARG1 意识 ... (11 more)
  you have, the gold does not: and; and :op1 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 person; person; person :name name; 进入-01 :aspect performance; 进入-01 :ARG0 person; 进入-01 :ARG1 基因工程; 基因工程; and :op2 加入-01; 加入-01; 加入-01 :aspect performance; 加入-01 :ARG0 博士 ... (15 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 不敌-01 :aspect state; consecutive :op2 全军覆没-01; 全军覆没-01; 全军覆没-01 :mod 几乎; 全军覆没-01 :aspect state; consecutive :op3 决定-01; 决定-01 :ARG0 台; 台 ... (9 more)
  you have, the gold does not: and; and :op1 不敌-01; 不敌-01 :aspect performance; 不敌-01 :ARG1 火力; 火力 :mod 强劲; and :op2 袭击-01; 袭击-01; 袭击-01 :aspect performance; 袭击-01 :ARG1 ethnic-group; 袭击-01 :mod 几乎; and :op3 覆没-00; 覆没-00; 覆没-00 :aspect performance; 覆没-00 :ARG1 军 ... (14 more)
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive; consecutive :op1 道别-01; 道别-01; 道别-01 :ARG0 and; and :op1 博士; and :op2 individual-person; individual-person; individual-person :name name; name :op1 "钟斯"; 道别-01 :ARG1 人; 人 :example and; and :op1 individual-person; individual-person; individual-person :name name ... (18 more)
  you have, the gold does not: and :op1 道别-00; 道别-00; 道别-00 :aspect performance; 道别-00 :ARG0 博士; 道别-00 :ARG1 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; and :op1 person; person; person :name name; and :op2 回到-00; 回到-00; 回到-00 :aspect performance ... (14 more)
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 改造-01; 改造-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 次; identity-91 :aspect state; identity-91 :polarity - ... (7 more)
  you have, the gold does not: and :op1 改造-01; 改造-01 :polarity -; 改造-01 :mod 首次; 首次; and :op2 有-01; 有-01; 有-01 :aspect state; 有-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 有-01 :ARG1 计划; 计划 :temporal 就 ... (2 more)
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 成为-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女子; 女子; 女子 :mod 神秘; identity-91 :aspect state; 成为-01 :ARG1 ethnic-group; 目睹-01 :aspect state
  you have, the gold does not: and; and :op1 目睹-01; 目睹-01 :aspect performance; 目睹-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 成为-01 :ARG1 person; person; person :name name; person :mod 神秘; 神秘 :degree intensifier; 成为-01 :ARG2 ethnic-group; and :op2 集 ... (3 more)
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 剧集; 剧集; show :part 剧集; name :op1 异世; 异世; name :op2 奇人; 奇人; show :ord ordinal-entity ... (42 more)
  you have, the gold does not: and :op1 是-00; 是-00; 是-00 :aspect state; 是-00 :polarity -; 是-00 :ARG1 show; name :op1 "异世"; name :op2 "奇人"; show :mod 首部; 首部; 是-00 :ARG2 帝国大厦; 帝国大厦; 帝国大厦 :mod 背景; and :op2 到过-01; 到过-01 ... (10 more)
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 问-01; 问-01 :ARG0 individual-person; 问-01 :ARG1 认识-01; 认识-01; 认识-01 :ARG0 individual-person; 认识-01 :ARG1 博士; 认识-01 :manner umr-unknown; umr-unknown; 认识-01 :aspect state; 问-01 :ARG2 individual-person; 问-01 :temporal 时; 时 ... (41 more)
  you have, the gold does not: and :op1 闲聊-00; 闲聊-00; 闲聊-00 :aspect performance; 闲聊-00 :ARG0 person; person; person :name name; name :op1 "塔罗"; name :op2 "拉"; 闲聊-00 :ARG1 person; person; person :name name; and :op2 指-02; 指-02 :aspect performance; 指-02 :ARG0 person ... (10 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91; but-91 :ARG1 编写-01; 编写-01 :ARG0 individual-person; individual-person; individual-person :name name; show :part 剧本; name :op1 "戴"; name :op2 "立克"; name :op3 "的"; name :op4 "进化"; 编写-01 :mod 原本; 原本; but-91 :ARG2 have-reason-91; have-reason-91 ... (21 more)
  you have, the gold does not: and; and :op1 编写-01; 编写-01 :ARG0 person; person; person :name name; 原本-00 :ARG1 剧本; 原本-00; 原本-00 :aspect state; and :op2 出任-01; 出任-01 :aspect performance; 出任-01 :ARG0 person; 出任-01 :ARG1 编剧; 编剧; 编剧 :poss-of? show ... (9 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and; and :op1 安排-01; 安排-01; 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 背景; 背景 :possessor 集; 集; 集 :mod 这; 这; 设在-01 :ARG2 date-entity; date-entity; date-entity :year 1930 ... (44 more)
  you have, the gold does not: empty
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 观看-01; 观看-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "雷娜"; 观看-01 :ARG1 电影; 电影; 电影 :mod 怪兽; 怪兽; 电影 :temporal 旧时; 旧时; 电影 :quant 一些; 一些 ... (40 more)
  you have, the gold does not: empty
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91; have-91 :ARG0 and; and; and :op1 稿; 稿; 集 :part 稿; 集; 集 :mod 这; 这; 稿 :ord ordinal-entity; and :op2 剧本; 剧本; 剧本 :mod 最终; 最终 ... (2 more)
  you have, the gold does not: 有-01; 有-01 :aspect state; 有-01 :ARG0 初稿; 初稿; 初稿 :ord ordinal-entity; 初稿 :mod 这集; 这集; 有-01 :ARG1 出入
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; but-91; but-91 :ARG1 打算-01; 打算-01 :ARG0 individual-person; individual-person; individual-person :name name; 设在-01 :ARG0 individual-person; 设在-01 :ARG2 内; 内; 内 :op1 酒吧; 设在-01 :aspect state ... (42 more)
  you have, the gold does not: and :op1 打算-01; 打算-01 :ARG0 person; person; person :name name; 设在-01 :aspect process; 设在-01 :ARG2 bar; bar; bar :location-of? 酒吧; and :op2 认为-01; 认为-01 :ARG0 person; person; person :name name; 认为-01 :ARG1 不相符-00; 不相符-00 ... (17 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 发现-01 :ARG0 情节; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "塔罗拉"; 发现-01 :ARG1 笼子; 发现-01 :place building; building; building :name name; name; name :op1 "帝国大厦" ... (21 more)
  you have, the gold does not: and :op1 删除-01; 发现-01 :ARG1 情节; 发现-01 :ARG0 person; person; person :name name; name :op1 "塔罗"; name :op2 "拉"; 删除-01 :mod 也; 也; and :op2 笼子; 笼子 :mod 装满; 装满; 装满 :aspect state
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 集 :part 镜头; 集; 集 :mod 这; 这
  you have, the gold does not: 取景-01 :aspect performance; 取景-01 :ARG0 镜头; and :op2 包括-01
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 众多-01; 众多-01 :ARG0 地点; 拍摄-01 :place 地点; 拍摄-01 :aspect habitual; 众多-01 :aspect state; but-91 :ARG1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 导演 ... (12 more)
  you have, the gold does not: and; and :op1 完成-01; 完成-01 :ARG0 person; person; person :name name; 拍摄-01 :aspect performance; 拍摄-01 :ARG1 外景; 外景 :quant 所有; 完成-01 :temporal 天; 天 :quant 3; 天 :unit 天; 天; and :op2 尽管-00; 尽管-00 ... (6 more)
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 其余 :part 镜头; and :op2 充当-01; 充当-01; 充当-01 :ARG1 park; park; park :name name; 位于-01 :ARG0 park; 位于-01 ... (9 more)
  you have, the gold does not: 取景-01 :aspect performance; 取景-01 :ARG0 镜头; 镜头 :mod 其余; and :op2 充当-00; 充当-00; 充当-00 :aspect performance; 充当-00 :ARG0 公园; 公园; 公园 :name name; 公园 :location city; 充当-00 :ARG1 city-district; 拍摄-01 :aspect performance; 拍摄-01 :ARG1 theater; theater ... (8 more)
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01 :ARG1 实景; 集 :part 实景; 集; 集 :mod 这; 这; 拍摄-01 :place country; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; 修改-01; 修改-01 :ARG1 距离; identity-91 :ARG0 距离; identity-91 ... (7 more)
  you have, the gold does not: and; and :op1 拍摄-01; 拍摄-01 :aspect performance; 拍摄-01 :ARG1 这集; 这集; 这集 :mod 实景; 拍摄-01 :location country; and :op2 考虑-01; 需要-01 :ARG0 剧情; and :op3 修改-00; 修改-00; 修改-00 :aspect performance; 修改-00 :ARG1 距离; 地标 :part 距离
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and; 看到-01 :place city-district; city-district; city-district :name name; 看到-01 :place 中; 中; 中 :op1 剧; 剧; and :op2 but-91 ... (26 more)
  you have, the gold does not: 看到-01 :ARG0 胡佛; 胡佛; 胡佛 :name name; 看到-01 :mod 可; 可; 看到-01 :manner 清楚; 清楚; and :op2 距离; 距离; 距离 :ARG1 中央公园; 中央公园; 距离 :ARG2 building; building; building :name name ... (12 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; but-91; but-91 :ARG1 有限-01; 有限-01; 有限-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 and; and; and :op1 work-of-art; work-of-art; work-of-art :name name ... (26 more)
  you have, the gold does not: empty
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 集; 集; 集 :mod 这; 这; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :aspect performance; 遇到-01 :ARG0 拍摄过程; 拍摄过程; 拍摄过程 :poss-of? 这集; 这集
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 but-91; but-91; but-91 :ARG1 打算-01; 打算-01; 打算-01 :ARG0 individual-person; individual-person; individual-person :name name ... (46 more)
  you have, the gold does not: empty
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 发现-01; 手套 :possessor individual-person; individual-person; individual-person :name name; name; name :op1 "格拉斯"; 准备-01 :aspect performance ... (16 more)
  you have, the gold does not: and :op1 问题; 问题 :mod 然后; 然后; and :op2 发现-01; 发现-01 :aspect performance; 准备-01 :polarity -; 准备-01 :aspect state; 手套 :mod? 格拉斯; 格拉斯; 发现-01 :temporal 前一刻; 前一刻
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01; 专用-01 :ARG2 烧焊; 专用-01 :aspect state; 要求-01 :purpose 解决-01; 解决-01 :aspect process; 要求-01 :aspect state; 要求-01 :mod 只能; 只能
  you have, the gold does not: and; and :op1 解决-01; 解决-01 :aspect performance; and :op2 要求-01; 要求-01 :aspect performance; 手套 :mod 烧焊; 专用-00 :ARG1 手套; 专用-00; 专用-00 :aspect state
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 拍摄-01; 拍摄-01 :ARG1 幕; 幕; 幕 :quant 1; 幕 :mod 其中; 其中; 幕 :place park ... (8 more)
  you have, the gold does not: 难题 :mod 拍摄; 拍摄; and :op2 延迟-01; 延迟-01 :aspect performance; 拍摄-01 :aspect performance; 拍摄-01 :location park; 延迟-01 :ARG2 光线; 光线 :mod 不足; 不足
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 吸引-02 :mod 共; 共; 名列-01 :ARG1 ordinal-entity; 名列-01 :place 排行榜; 排行榜 :temporal 星期
  you have, the gold does not: 收看-01 :ARG0 人; 名列-01 :ARG1 排行榜; 星期 :ARG2 排行榜; 名列-01 :ord ordinal-entity
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 得分-00; 得分-00 :ARG0 集; 集; 集 :mod 这; 这; 得分-00 :aspect performance; identity-91 :ARG2 score-entity; score-entity; score-entity :value 85; score-entity :unit 分; identity-91 :aspect state; 满意-01 :ARG0 影评人 ... (7 more)
  you have, the gold does not: and :op1 得分-00; 得分-00 :aspect state; 得分-00 :ARG0 这集; 这集; 得分-00 :quant 85; 得分-00 :unit 分; 满意-01 :ARG0 person; person; person :name name; name; name :op1 "影评"; name :op2 "人"; 满意-01 :ARG1 这集; 满意-01 :degree intensifier
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: and; and :op1 给-01; 给-01; 给-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "特"; name :op2 "拉维斯"; name :op3 "·"; name :op4 "费科"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 company ... (79 more)
  you have, the gold does not: empty
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: 给-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 newspaper; newspaper; newspaper :name name; name :op1 "影音"; name :op2 "俱乐部"; newspaper :ARG1 identity-91; identity-91; identity-91 :ARG2 报纸; 报纸 ... (89 more)
  you have, the gold does not: 给-01 :ARG0 person; person; person :name name; 给-01 :ARG1 评分; 评分; 评分 :quant B; B; 给-01 :ARG1 评分; 给-01; 给-01 :aspect performance; and :op2 赞扬-01; 赞扬-01; 赞扬-01 :aspect performance; 赞扬-01 :ARG0 person ... (37 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: 喜欢-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 magazine; magazine; magazine :name name; name :op1 "DVD"; name :op2 "Talk"; 喜欢-01 :ARG1 人; 人; 人 :mod ethnic-group; name ... (19 more)
  you have, the gold does not: 喜欢-01 :ARG0 person; person; person :name name; 喜欢-01 :ARG1 ethnic-group; and :op2 指-02; 指-02 :aspect performance; 指-02 :ARG0 person; 为主-01 :ARG1 集; 为主-01 :ARG2 杀戮; 杀戮; 杀戮 :op1? 逃跑; 逃跑; and :op3 觉得-01; 觉得-01 :ARG0 person ... (6 more)
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; book; book :name name; name :op1 "谁"; name :op2 "是"; name :op3 "博士"; identity-91 :ARG1 book; identity-91; identity-91 :ARG2 book ... (32 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :aspect state; 认为-01 :ARG0 作者; 认为-01 :ARG1 加入-01; 加入-01; 加入-01 :aspect performance; 加入-01 :ARG1 演员; 演员 :mod 美国; 美国; and :op1 person; person; person :name name; and :op2 person ... (8 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: but-91; but-91 :ARG1 欣赏-01; 欣赏-01; 欣赏-01 :ARG0 作者; 作者; 欣赏-01 :ARG1 and; and; and :op1 企图-01; 企图-01; 企图-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴" ... (44 more)
  you have, the gold does not: empty
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01 :mod 总括而言; 总括而言
  you have, the gold does not: 满意-01 :polarity -; 满意-01 :degree intensifier; 满意-01 :mod 总括; 总括
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 重-02(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (author :full-affirmative 继承-01(s3)); (author :full-affirmative 试图-01(s3)); (author :full-affirmative 合作-01(s3)); (author :full-affirmative 阻止-02(s3)); (人(s2) :same-entity 博士(s3)); (individual-person(s2) :same-entity individual-person(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (吸引-02(s4) :overlap 为主-01(s4)); (document-creation-time :before 吸引-02(s4)); (author :full-affirmative 收看-01(s4)); (author :full-affirmative 为主-01(s4)); (集(s3) :same-entity 集(s4)) ... (645 more)
  you have, the gold does not: (document-creation-time :before 播放-01(s1)); (date-entity(s1) :overlap 播放-01(s1)); (author :full-affirmative and(s2)); (author :full-affirmative 饰演-01(s2)); (author :full-affirmative 阻止-01(s3)); (博士(s2) :same-entity 博士(s3)); (person(s2) :same-entity person(s3)); (author :full-affirmative 评价-01(s4)); (提到-01(s5) :after 播放-01(s1)); (person(s3) :same-entity person(s5)); (出现-01(s6) :after 提到-01(s5)); (发现-01(s7) :after 出现-01(s6)); (person(s7) :subset-of 博士(s2)); (出现-01(s6) :same-event 发现-01(s7)); (掳走-01(s8) :after 发现-01(s7)); (ethnic-group(s3) :same-entity ethnic-group(s8)); (改造-01(s9) :after 掳走-01(s8)); (person(s2) :same-entity person(s9)); (person(s9) :same-entity person(s8)); (称-02(s10) :after 改造-01(s9)); (person(s10) :full-affirmative 感觉-01(s10)); (person(s10) :full-affirmative 认为-01(s10)); (person(s9) :same-entity person(s10)); (打算-01(s11) :after 称-02(s10)); (打算-01(s11) :full-affirmative 合成-01(s11)); (同意-01(s12) :after 打算-01(s11)); (author :full-affirmative 同意-01(s12)); (告诉-01(s13) :after 同意-01(s12)) ... (8 more)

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
