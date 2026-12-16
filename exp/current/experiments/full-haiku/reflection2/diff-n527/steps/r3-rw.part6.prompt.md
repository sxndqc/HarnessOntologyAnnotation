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
  - A concept is ONE token with NO SPACE. Spaces inside a concept zeroed 6 sentences in one run. Seen: `(s12ns / 新 时代 电视)`, `(s19n / 全国性 收费 电视)`, `(s26tz / 不同 时区)`, `(s31kr / 韩语 节目)`, `(s17cn / 中国 大陆 和 台湾)`, `(s6cr / 视讯 委员会 :name …)`, `(s2hp / 和平 村`.
    - Turn a phrase into nested nodes: 不同 时区 → (时区 :mod (不同)).
    - A name is (company :name (name :op1 "新" :op2 "时代" :op3 "电视")).
  - Other malformed nodes seen, each of which zeroed a sentence:
    - a role with `?` (`:location?`, `:ARG1-of? `, `:concession-of?`, `:op2? `);
    - `:polarity- (…)`;
    - `(s31e / time-entity 10:00)` and `(s28f / 7:30)`;
    - `(s13m / 有 ...)`;
    - `...` inside a graph;
    - a whole graph on one line;
    - a node with no variable: `(identity-91 :ARG2 …`, `(and :op1 …`, `(ordinal-entity :value 1)`.
  - EVERY `(` must be followed by `sNx / concept`. This includes `and`, `or`, `have-…-91`, `identity-91`, `ordinal-entity`, entity types and name nodes.
  - A bare word as a role value is lost. Seen: `:mod 有线`, `:ARG2 大`, `:season 秋季`, `:dayperiod 晚`, `:unit 米`. Write `:mod (s3y / 有线)`. Only numbers, `-`, `+` and attribute values may stand without parentheses.
  - Never invent concepts. Seen and wrong: `alliance`, `evening`, `time-entity`, `世界电视-00`, `城市电视-00`, `名义-00`, `收入-01` for the noun 收入.
    - Named-entity types are used only with `:name`. An unnamed 港口 or 医院 is the Chinese word itself.
    - Never use a type as a variable's concept with a Chinese name pasted in, such as `(s11p / 新 时代 集团 :name …)`.
  - Write one node per line, indented. Check every `(` and `)` before going on to the next sentence.
- Variables:
  - A variable used in a sentence must be DEFINED in that same sentence. Run 1 used `s5w`, `s7w`, `s13c`, `s19c`, … from other sentences or never defined them.
  - Every sentence writes its own node for the company even when it was just mentioned (城市 电视 → `(s13c / company :name …)`). The link to earlier mentions goes in :coref.
  - Document-level triples use only variables defined in the graphs.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Never leave a graph empty or unfinished. Never write a sentence twice. Annotate EVERY clause of a long sentence, including lists of 8 program names.
  - Your answer starts directly with `# ::snt 1`.
  - Never write `:modal-strength` inside a graph.
  - Never write English concepts for Chinese words. English is allowed only for abstract concepts and for named-entity types used with `:name`.
- Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:time` outside date-entity, `:cost`, `:scope`, `:domain`, `:destination`, `:only`, `:nationality`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:time-after`, `:quote-of`, `:condition-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place, :goal and :possessor.
  - Used in the gold: `:end-state`, `:source`, `:material`, `:era`, `:medium`, `:range`.
  - Never hang coordinated clauses on a verb with extra numbered roles. Put the clauses under `and`.
- Means, language and medium:
  - 以 X (语言, 讯号, 有线 电视, 系统) → :medium X. Only a real tool (技术) is :instrument.
  - Languages are named entities: 普通话, 粤语, 国语, 韩语, 越南语, 中文 → (language :name (name :op1 "普通话")).
  - 韩语 节目 / 中文 电视台 / 普通话 节目 → (节目 :medium (language …)).
- Places and names, as the gold writes them:
  - 加东 / 加西 / 台湾 / 香港 / 中国 大陆 → country-region. 中国 → country. 卑诗省 → (province "卑诗省"): one op, the token unsplit.
  - Streets (甘比街, 百老汇 西街) → road. Malls and buildings (时代坊) → building.
  - Nest places with :part-of or :place: 卑诗省 大 温哥华 地区 的 列治文 → (city 列治文 :part-of (local-region "大" "温哥华" "地区" :part-of (province 卑诗省))).
  - Program and show titles keep 《 》 as ops: (broadcast-program :name (name :op1 "《" :op2 "在" … :op6 "》")).
  - X 公司 with a name → company. CRTC → government-organization.
  - Full name + abbreviation: (government-organization "加拿大" "视讯" "委员会" :ARG1-of (identity-91 :ARG2 (organization "CRTC"))).
- Possession and part-whole:
  - "Org 的 Y" (牌照, 节目, 资产, 历史) → (Y :possessor org) in this gold. An earlier gold wrote (Y :possessor-of X) (女子 的 自由, 世界中央厨房 的 车队); both are seen.
  - Member of a group and a region inside a place → (smaller :part larger) or :part-of. Example: (频道 :part-of company).
  - 该台 的 最大 股东 → (股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod 该)) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最))).
  - X 集团 子公司 Y → (Y :ARG1-of (identity-91 :ARG2 (公司 :mod (子) :part (company X)))).
  - 原 属 X 的 Y → (Y :ARG0-of (属-02 :ARG1 X :mod (原))).
  - 同属 X 的 Y → (Y :ARG1-of (属-02 :ARG0 X :mod (同))).
- 该台 / 该 X / 此 X:
  - Write (台 :mod 该) or the token 该台 itself. Never replace it with the company name.
  - 之 / 其 referring to a company → (thing :refer-person 3rd :refer-number singular).
- Join the clauses under one root:
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-condition-91`, `have-cause-91`/`have-reason-91`, `subtract-91`, or a role such as :cause, :purpose or :temporal.
  - When one line holds two sentences (two `。`), write (sNm / and :snt1 … :snt2 …).
  - A sequence of steps → `consecutive`. Simultaneous facts → and.
- Clause relations:
  - X ，但 Y → but-91 is the ROOT, with :ARG1 X :ARG2 Y. Never put but-91 as an extra :opN of an `and`.
  - 虽然 X ，但 Y → but-91 or contrast-91. 即使 X ，还是 Z → but-91.
  - 而 / 则 between two parallel statements → contrast-91 or and.
  - 不 是 A ，而是 B → and-but.
  - Cause: 由于 / 因为 / 有见于 / 见 X ，(因此) Y and "Y ，因此 Z" → (have-reason-91 or have-cause-91 :ARG1 result :ARG2 cause). This document used have-reason-91 throughout, including "…，计划 因此 告吹".
  - 除了 X 外 ，亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 以 V / 为 V (purpose) → :purpose V.
  - 受 X 影响 → (Y :cause (影响-01 :ARG0 X)). Y 因 X 而 V → have-cause-91.
- Background clauses:
  - X 时 → (时 :op1 X). X 后 → :temporal (后 :op1 X). 改组 后 → (后 :op1 (改组-01)). X 前 / 之前 / 期间 → same pattern.
  - 两年 内 → (内 :op1 (temporal-quantity :quant 2 :unit (年))).
  - 随着 X → (随着 :op1 X). 截至 / 至 + date → (至 :op1 date). 面对 X → :condition (面对-01 :ARG1 X).
  - Historical periods → :era. Non-Gregorian dates are kept as written (民国 :year (十三)).
- Change of state:
  - 转型 / 改组 / 改为 为 X → :end-state X. 从 A → :source A.
  - 将 之 从 有线 电视台 转型 为 地面 广播 频道 → (转型-01 :ARG0 (thing …) :source (电视台 :mod 有线) :end-state (频道 :mod (广播 :mod 地面))).
  - 联同 X → :companion X.
- Times and frequency:
  - Clock times: (date-entity :time (sNh / h19m30)). Examples: 11 : 30 pm → h23m30, 10 : 00 → h10m00.
  - 每晚 7 : 30 → :frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30))).
  - 每天 两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
  - 介乎 A 和 B → 介乎-01 :ARG0 X :ARG1 (range :op1 A :op2 B).
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)). 长度 为 一 小时 → identity-91 :ARG1 (长度) :ARG2 (temporal-quantity …).
  - Several dates → :temporal (and :op1 (date-entity …) :op2 (date-entity …)).
  - 同年 秋季 → (date-entity :year 2001 :season (秋季)). 同年 alone → re-use the date node.
  - Dates: (date-entity :year 2024 :month 4 :day 1 :dayperiod (sNx / 晚)).
  - 当晚 / 今日 / 当时 / 现时 / 当年 / 随后 → :temporal (word).
- Senses seen in the gold (look up EVERY predicate):
  - 获批 → 批-01 (no node for 获). 批予 → (批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient)).
  - 启播 → (启-01 :ARG1 (播-01)).
  - 售予 → 售-01 :ARG2 buyer.
  - 追溯 至 → 追溯-02 :ARG0 thing :ARG1 origin.
  - 限于 → 限于-01 (ARG0 theme, ARG1 range) or 限于-02.
  - 告吹-00, 回放-00, 发展-05, 自制-01 (有 自制 节目 → 自制-01, no 有), 购自-01 :ARG2 source, 调往-01, 来自-01, 无意-01, 属-02, 讲-01, 操-01.
  - 设 / 设于 (总部 设于 X) → 设-01 :ARG1 thing :ARG3 place.
  - 不同 → 不同-01 :ARG0 (and A B); 同-01 :polarity - is also seen. 和 X 相同 → 相同-01. 和 X 一样 → 一样-02.
  - 要求 person V → 要求-02. 要求 V → 要求-01. NEVER 要求-03.
  - 认为 + clause → 认为-01.
  - Other senses seen: 予以-01, 长达-01, 离-02, 用于-01, 位于-01, 视-01, 允许-01 (:ARG1 the one permitted, :ARG2 the act), 确认-02, 继续-01, 开始-01.
  - -00 in the gold: 走散, 掀翻, 穿透, 走失, 认领, 失忆, 染疫, 遇袭, 葬, 诉, 奏请, 考查, 穿着, 告吹, 回放.
  - Never write 是-01, 但-00, 有-01, 获-00 or 可-02.
- Tokens:
  - Use the Chinese words exactly as written, one node per token. Never merge or translate them.
  - Kept whole: 此前, 婚后, 当时, 后来, 今日, 当日, 众人, 每人, 该国, 各地, 数千, 定义户, 数码制式, 另一条, 姊妹台, 一种, 工作者, 幸存者, 遇难者, 受害者.
  - One-token verbs that keep their sense: 刻有-01, 配有-01, 迁至-01, 来自-01, 设有-01, 称为-01, 写道-01, 改为-01, 位于-01, 简称-01, 购自-01, 用于-01.
  - Split in the gold: 获批, 启播, 批予 (above); 此后 → (后 :op1 此); 这时 → (时 :mod 这); 子公司 → (公司 :mod 子); 反恐 → (反-01 :ARG1 恐); 最富 → have-degree-91; 水浸 → (浸-01 :ARG2 水).
  - Adjectives used as predicates take their own -01 sense, never have-mod-91. Seen: 严重-01, 大-01, 少-01, 安全-01, 有限-01.
  - Event nouns used as arguments (地震, 申请 as "the application", 限制 as a noun, 通知) are plain nouns, with no sense and no aspect.
  - Role nouns (记者, 主席, 主播, 官员) stay plain nouns.
- Definitions and apposition:
  - X 是 Y → identity-91 :ARG1 X :ARG2 Y (state).
  - 两条 频道 ，分别 是 A 和 B → (频道 :ARG1-of (identity-91 :ARG2 (and A B))).
  - 自制 新闻 节目 《晚间 新闻》 → (show :name … :ARG1-of (identity-91 :ARG2 (节目 :mod 新闻 :ARG1-of 自制-01))).
  - Kinship: 章建国 （即 章小蕙 之父） → (person :ARG1-of (have-rel-role-91 :ARG2 (person 章小蕙) :ARG3 (父))).
  - X 等 语言 → (语言 :ARG2-of (include-91 :ARG1 (and X Y Z (等)))).
  - 组织 X / 风暴 X → (X :ARG1-of (identity-91 :ARG2 组织)).
- Reported speech:
  - The content of 表示 / 称 / 认为 / 说 is a full event under :ARG1. 表示 无意 放弃 → 表示-01 :ARG1 (无意-01 :ARG1 放弃-01).
  - 在 X 上 表示 → :place X.
- Sources: 据 / 根据 X → :source X or :ARG1-of (have-source-91 :ARG2 X). Never root on it.
- Units and numbers:
  - Classifiers are never dropped: 两条 频道 → :quant 2 :unit (条). 一间 电视台 → :quant 1 :unit (间).
  - Ordinals: 1 台 → (台 :ord (ordinal-entity :value 1)).
  - Vague numbers are word nodes (数十, 一些, 大部分 → :mod or :quant). 约 100 → (约 :op1 100).
  - Money: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)). 斥资 X 收购 Y → (斥资-01 :ARG1 收购-01 :ARG2 money).
- Modal words:
  - 可 / 能 / 可以 + verb → no node; put (author :neutral-affirmative e) on the event.
  - 必须 X 才能 Y → (Y :condition (X :mod (必须)) :mod (才能)).
  - 不 / 未 / 并未 → :polarity - on the event.
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 都, 均, 已, 仍, 曾, 一直, 再次, 再度, 重新, 遂, 分别, 主要, 重点, 全面, 原, 其中.
  - :manner: 亲自, 一同, 纷纷, 陆续, 轮流, 逐渐, 集中.
  - :temporal: 目前, 现时, 同时, 后来, 当时, 随后, 不久.
  - 很 / 非常 → `:degree intensifier`.
- 有: possession → have-91. "Place 有 N 个 Y" → exist-91. "Some X" with 有 → no node.
- Aspect:
  - Regular broadcasting, serving and producing (播放, 广播, 服务, 担任) → habitual.
  - Single past events → performance.
  - Ongoing activities → activity. Unrealized goals and purposes → process.
  - 计划 → endeavor (this gold).
  - Always state: identity-91, have-91, exist-91, include-91, role rolesets, adjectives, 认为, 位于, 限于, 来自, 属.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for EVERY event node; write each one once and never write both values for one event.
  - With :polarity - write (author :full-negative e) only.
  - e must be a defined event variable.
- Temporal triples:
  - Past events → (document-creation-time :before e). Ongoing states and current facts → (document-creation-time :overlap e).
  - With a date → (date-entity :overlap event).
  - Inside a sentence, link each sub-event to the main event with :overlap, :before or :after.
- Coreference:
  - It varies by document. Short news stories: sparse, the main event and entity only.
  - A document about one organization: the gold links EVERY mention of the main company (城市 电视, 该台, 其), each to the previous mention. It also links other repeated organizations (CRTC, 新 时代 集团, 世界 电视), places, and a repeated event (申请 → later 申请).
  - Both ends must be defined variables of entity or event nodes, never name nodes and never the same node twice.

The practice material is given to you in 11 parts; this is part 6. The current notes already hold what you wrote from the earlier parts.

## Practice document 13 (zh-t0005)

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
    :op1 (s1b / 毕业-01
        :aspect performance
        :ARG0 (s1c / person
            :name (s1d / name :op1 "于海")
            :ARG1-of (s1e / identity-91
                :ARG2 (s1f / 指挥家)
                :aspect state))
        :ARG1 (s1g / and
            :op1 (s1h / school
                :name (s1i / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1j / university
                :name (s1k / name :op1 "北京" :op2 "大学"))))
    :op2 (s1l / 考入-01
        :aspect performance
        :ARG0 s1c
        :ARG1 (s1m / organization
            :name (s1n / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1o / date-entity :year 1970)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 任-01
        :aspect performance
        :ARG0 (s2c / person :refer-person 3rd :refer-number singular)
        :ARG1 (s2d / and
            :op1 (s2e / 演奏员)
            :op2 (s2f / 指挥)
            :op3 (s2g / 队长 :mod (s2h / 乐队))
            :op4 (s2i / 团长 :mod (s2j / 副)))
        :temporal (s2k / date-interval
            :op1 (s2l / date-entity :year 1990)
            :op2 (s2m / date-entity :year 2011 :month 7)))
    :op2 (s2n / 任-01
        :aspect state
        :ARG0 s2c
        :ARG1 (s2o / 总监 :mod (s2p / 音乐))
        :temporal (s2q / 现在)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :aspect state
        :ARG1 (s3c / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3d / 委员 :mod (s3e / 政协) :mod (s3f / 全国)))
    :op2 (s3g / identity-91
        :aspect state
        :ARG1 s3c
        :ARG2 (s3h / 委员 :mod (s3i / 文联) :mod (s3j / 全国)))
    :op3 (s3k / identity-91
        :aspect state
        :ARG1 s3c
        :ARG2 (s3l / 主席 :mod (s3m / 学会) :mod (s3n / 管乐)))
    :op4 (s3o / 享受-01
        :aspect state
        :ARG0 s3c
        :ARG1 (s3p / 津贴
            :mod (s3q / 政府)
            :mod (s3r / 特殊)
            :ARG1-of (s3s / 颁发-01
                :ARG0 (s3t / government-organization
                    :name (s3u / name :op1 "国务院"))))))

# ::snt 4
# sentence level graph:
(s4a / 知名-01
    :aspect state
    :ARG0 (s4b / person :name (s4c / name :op1 "于海"))
    :reason (s4d / 担任-01
        :aspect performance
        :ARG0 s4b
        :frequency (s4e / 多次)
        :ARG1 (s4f / 指挥-01
            :aspect performance
            :ARG0 s4b
            :ARG1 (s4g / 演奏-01
                :aspect performance
                :ARG1 (s4h / 国歌))
            :mod (s4i / 庆典)
            :mod (s4j / 国家))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 当选-01
        :aspect performance
        :ARG0 (s5c / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5d / 委员 :mod (s5e / 政协) :mod (s5f / 全国))
        :temporal (s5g / 后 :op1 (s5h / date-entity :year 2008)))
    :op2 (s5i / 提出-01
        :aspect performance
        :ARG0 s5c
        :ARG1 (s5j / 提案-01
            :aspect state
            :ARG1 (s5k / 立法-01
                :aspect performance
                :ARG1 (s5l / 国歌)))
        :location (s5m / 会议 :mod (s5n / 政协) :mod (s5o / 全国))
        :duration (s5p / temporal-quantity :quant 10 :unit (s5q / 年))
        :mod (s5r / 连续))
    :op3 (s5s / 成为-01
        :aspect performance
        :ARG1 s5c
        :ARG2 (s5t / 人
            :mod (s5u / 建议)
            :mod (s5v / 主要)
            :ARG0-of (s5w / 建议-01
                :aspect state
                :ARG1 (s5x / 立法-01
                    :aspect performance
                    :ARG1 (s5y / 国歌))))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :aspect performance
        :ARG0 (s6c / person :name (s6d / name :op1 "于海"))
        :place (s6e / city :name (s6f / name :op1 "日照"))
        :temporal (s6g / date-entity :year 1955 :month 3))
    :op2 (s6h / 成长-01
        :aspect performance
        :ARG0 s6c
        :place (s6i / city :name (s6j / name :op1 "高密")))
    :op3 (s6k / 喜欢-01
        :aspect state
        :ARG0 s6c
        :ARG1 (s6l / 文艺)
        :mod (s6m / 从小)))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 参加-01
        :aspect performance
        :ARG0 (s7c / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7d / 队 :mod (s7e / 宣传) :mod (s7f / 学校))
        :temporal (s7g / 年级 :mod (s7h / 小学)))
    :op2 (s7i / 学习-01
        :aspect activity
        :ARG0 s7c
        :ARG1 (s7j / 乐器
            :mod (s7k / 民族)
            :example (s7l / and :op1 (s7m / 竹笛) :op2 (s7n / 口琴) :op3 (s7o / 二胡)))
        :mod (s7p / 自))
    :op3 (s7q / 演奏-01
        :aspect performance
        :ARG0 s7c
        :ARG1 (s7r / and
            :op1 (s7s / 歌
                :mod (s7t / 语录))
            :op2 (s7u / 片段
                :mod (s7v / 样板戏)))
        :instrument (s7w / 乐器 :quant (s7x / 一些))
        :mod (s7y / 已经)
        :temporal (s7z / 当时)))

# ::snt 8
# sentence level graph:
(s8a / 尽显-00
    :aspect performance
    :ARG1 (s8b / 天赋
        :mod (s8c / 音乐)
        :poss (s8d / person :refer-person 3rd :refer-number singular))
    :temporal (s8e / 后 :op1 (s8f / 幼年 :mod (s8g / 他))))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 虚报-00
        :aspect performance
        :ARG0 (s9c / person :name (s9d / name :op1 "于海") :age 13)
        :ARG1 (s9e / 年龄)
        :temporal (s9f / 底 :mod (s9g / 1968 :op1 (s9h / date-entity :year 1968))))
    :op2 (s9i / 报名-01
        :aspect performance
        :ARG0 s9c
        :ARG1 (s9j / 参加-01
            :aspect process
            :ARG0 s9c
            :ARG1 (s9k / 工程兵))))

# ::snt 10
# sentence level graph:
(s10a / contrast-91
    :ARG1 (s10b / 录取-01
        :aspect performance
        :polarity -
        :ARG1 (s10c / person :refer-person 3rd :refer-number singular)
        :cause (s10d / 未满-00 :aspect state :ARG1 s10c :ARG2 (s10e / 年龄 :mod (s10f / 要求))))
    :ARG2 (s10g / 通过-01
        :aspect performance
        :ARG1 (s10h / and
            :op1 (s10i / 体检)
            :op2 (s10j / 政审))
        :mod (s10k / 全部)
        :ARG0 s10c))

# ::snt 11
# sentence level graph:
(s11a / 招生-01
    :aspect habitual
    :ARG0 (s11b / organization :name (s11c / name :op1 "解放军" :op2 "军乐团"))
    :ARG1 (s11d / 山东)
    :temporal (s11e / date-entity :year 1969 :month 10)
    :mod (s11f / 整个 :mod (s11g / 高密)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 入选-01
        :aspect performance
        :polarity -
        :ARG0 (s12c / person :name (s12d / name :op1 "于海"))
        :cause (s12e / 咳嗽-00 :aspect performance :ARG0 s12c))
    :op2 (s12f / 通知-01
        :aspect performance
        :ARG0 (s12g / person :refer-person 3rd :refer-number singular)
        :ARG1 (s12h / 体检-01 :aspect process :ARG0 s12c)
        :temporal (s12i / 后 :op1 (s12j / 数天))))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 通过-01
        :aspect performance
        :ARG0 (s13c / person :name (s13d / name :op1 "于海"))
        :ARG1 (s13e / 体检-01 :aspect performance :ARG0 s13c)
        :mod (s13f / 顺利)
        :temporal (s13g / 年龄 :quant 15 :unit (s13h / 岁)))
    :op2 (s13i / 考入-01
        :aspect performance
        :ARG0 s13c
        :ARG1 (s13j / organization
            :name (s13k / name :op1 "解放军" :op2 "军乐团"))
        :manner (s13l / 努力 :poss s13c)
        :manner (s13m / 天赋)))

# ::snt 14
# sentence level graph:
(s14a / 开始-01
    :aspect performance
    :ARG0 (s14b / person :name (s14c / name :op1 "于海"))
    :ARG1 (s14d / 学习-01
        :aspect activity
        :ARG0 s14b
        :ARG1 (s14e / 音乐))
    :temporal (s14f / 之后 :op1 (s14g / 考入-01 :aspect performance :ARG0 s14b :ARG1 (s14h / organization :name (s14i / name :op1 "解放军" :op2 "军乐团"))))
    :mod (s14j / 才)
    :mod (s14k / 正式))

# ::snt 15
# sentence level graph:
(s15a / 接触-01
    :aspect performance
    :polarity -
    :ARG0 (s15b / person :name (s15c / name :op1 "于海"))
    :ARG1 (s15d / 乐器 :mod (s15e / 西洋))
    :mod (s15f / 完全)
    :temporal (s15g / 离开 :ARG0 s15b :ARG1 (s15h / 家乡)))

# ::snt 16
# sentence level graph:
(s16a / 分配-01
    :aspect performance
    :ARG0 (s16b / person :refer-number plural :ARG2-of (s16c / 老师))
    :ARG1 (s16d / 吹奏-01
        :aspect process
        :ARG0 (s16e / person :name (s16f / name :op1 "于海"))
        :ARG1 (s16g / 单簧管))
    :temporal (s16h / 后 :op1 (s16i / 进入-01 :aspect performance :ARG0 s16e :ARG1 (s16j / organization :name (s16k / name :op1 "军乐团")))))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 处于-00
        :aspect state
        :ARG1 (s17c / 时期
            :mod (s17d / 文化 :mod (s17e / 大革命))
            :mod (s17f / 当年)))
    :op2 (s17g / 每天-00
        :aspect habitual
        :ARG0 (s17h / 学员 :poss (s17i / 军乐团))
        :quant (s17j / 不到)
        :duration (s17k / temporal-quantity :quant 1 :unit (s17l / 小时)))
    :op3 (s17m / 利用-01
        :aspect performance
        :ARG0 (s17n / person :name (s17o / name :op1 "于海"))
        :ARG1 (s17p / 休息 :ARG0 (s17q / person :refer-number plural))
        :ARG1 (s17r / 练习-01 :aspect activity :ARG0 s17n :ARG1 (s17s / 单簧管)))
    :op4 (s17t / 学习-01
        :aspect activity
        :ARG0 s17n
        :ARG1 (s17u / and :op1 (s17v / 视唱) :op2 (s17w / 练耳) :op3 (s17x / 理论 :mod (s17y / 音乐)))))

# ::snt 18
# sentence level graph:
(s18a / 掌握-01
    :aspect performance
    :ARG0 (s18b / person :name (s18c / name :op1 "于海"))
    :ARG1 (s18d / 要领
        :mod (s18e / 乐器 :mod (s18f / 西洋)))
    :manner (s18g / 勤奋)
    :manner (s18h / 悟性))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 脱颖而出-00
        :aspect performance
        :ARG1 (s19c / person :name (s19d / name :op1 "于海"))
        :temporal (s19e / 考核 :mod (s19f / 之后)))
    :op2 (s19g / 进入-01
        :aspect performance
        :ARG0 s19c
        :ARG1 (s19h / 阶段
            :mod (s19i / 学习)
            :mod (s19j / 院校)
            :mod (s19k / 紧张)
            :mod (s19l / 正规))
        :temporal (s19m / 之后)))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 任-01
        :aspect performance
        :ARG0 (s20c / person :name (s20d / name :op1 "于海"))
        :ARG1 (s20e / and :op1 (s20f / 演奏员) :op2 (s20g / 指挥) :op3 (s20h / 队长) :op4 (s20i / 团长 :mod (s20j / 副)))
        :temporal (s20k / date-interval
            :op1 (s20l / date-entity :year 1990)
            :op2 (s20m / date-entity :year 2003 :month 3)))
    :op2 (s20n / 出任-01
        :aspect performance
        :ARG0 s20c
        :ARG1 (s20o / 团长 :mod (s20p / 军乐团))
        :temporal (s20q / date-entity :year 2003 :month 3))
    :op3 (s20r / 担任-01
        :aspect performance
        :polarity -
        :ARG0 s20c
        :ARG1 (s20s / 团长)
        :temporal (s20t / 至 :op1 (s20u / date-entity :year 2010 :month 7))))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 自办-00
        :aspect performance
        :ARG0 (s21c / person :name (s21d / name :op1 "于海"))
        :ARG1 (s21e / 学会 :mod (s21f / 管乐) :mod (s21g / 中国) ...))
    :op2 (s21h / 推举-01
        :aspect performance
        :ARG1 s21c
        :ARG2 (s21i / 主席 :mod (s21j / 首任))
        :temporal (s21k / date-entity :year 2004)))

# ::snt 22
# sentence level graph:
(s22a / 举办-01
    :aspect performance
    :ARG0 (s22b / person :name (s22c / name :op1 "于海"))
    :ARG1 (s22d / 展演
        :mod (s22e / 团队 :mod (s22f / 管乐) :mod (s22g / 非职业) :mod (s22h / 优秀))
        :name (s22i / name :op1 "中国" :op2 "首届"))
    :temporal (s22j / date-entity :year 2005))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 放到-00
        :aspect process
        :ARG0 (s23c / person :name (s23d / name :op1 "于海"))
        :ARG1 (s23e / 精力 :mod (s23f / 更多))
        :ARG2 (s23g / 推广-01 :aspect activity :ARG1 (s23h / 管乐)))
    :op2 (s23i / 举办-01
        :aspect habitual
        :ARG0 s23c
        :ARG1 (s23j / 讲座 :mod (s23k / 音乐) :mod (s23l / 普及))
        :location (s23m / 高校 :mod (s23n / 各大)))
    :op3 (s23o / 带队-00
        :aspect habitual
        :ARG0 s23c
        :location (s23p / 地方 :mod (s23q / 全国) :mod (s23r / 各地))
        :ARG1 (s23s / 演出-01 :aspect performance :ARG0 s23c))
    :op4 (s23t / 欢迎-01
        :aspect performance
        :ARG1 s23c
        :mod (s23u / 热烈)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :aspect state
        :ARG0 (s24c / person :name (s24d / name :op1 "于海"))
        :ARG1 (s24e / 副 :mod (s24f / 主任) :mod (s24g / 资格 :mod (s24h / 评审)))
        :mod (s24i / 还))
    :op2 (s24j / 担任-01
        :aspect state
        :ARG0 s24c
        :ARG1 (s24k / 评委 :mod (s24l / 比赛 :mod (s24m / 音乐) :mod (s24n / 全国性)))
        :mod (s24o / 许多))
    :op3 (s24p / 赴-00
        :aspect habitual
        :ARG0 s24c
        :destination (s24q / country :name (s24r / name :op1 "国外"))
        :ARG1 (s24s / 担任-01 :aspect performance :ARG0 s24c :ARG1 (s24t / 评委 :mod (s24u / 管乐) :mod (s24v / 国际)))
        :frequency (s24w / 多次))
    :op4 (s24x / 聘-01
        :aspect performance
        :ARG0 (s24y / organization :name (s24z / name :op1 "教育部"))
        :ARG1 s24c
        :ARG2 (s24aa / 委员 :mod (s24ab / 艺术 :mod (s24ac / 教育)) :mod (s24ad / 全国))
        :temporal (s24ae / date-entity :year 2010)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 兼职-00
        :aspect state
        :ARG1 (s25c / person :name (s25d / name :op1 "于海"))
        :ARG2 (s25e / 教授
            :mod (s25f / 大学 :quant 十余)))
    :op2 (s25g / 策划-01
        :aspect performance
        :ARG0 s25c
        :ARG1 (s25h / and
            :op1 (s25i / 节 :mod (s25j / 管乐) :mod (s25k / 南昌) :mod (s25l / 国际) :mod (s25m / 军乐))
            :op2 (s25n / 节 :mod (s25o / 管乐) :mod (s25p / 上海))
            :op3 (s25q / 夏令营 :mod (s25r / 管乐) :mod (s25s / 青少年) :mod (s25t / 青岛) :mod (s25u / 中国))))
    :op3 (s25v / 担任-01
        :aspect state
        :ARG0 s25c
        :ARG1 (s25w / 总监 :mod (s25x / 艺术))
        :mod (s25y / 并)))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 当选-01
        :aspect performance
        :ARG0 (s26c / person :name (s26d / name :op1 "于海"))
        :ARG1 (s26e / 委员 :mod (s26f / 政协) :mod (s26g / 全国) :ord (s26h / ordinal-entity :value 11))
        :temporal (s26i / date-entity :year 2008))
    :op2 (s26j / 进入-01
        :aspect performance
        :ARG0 s26c
        :ARG1 (s26k / 政界)
        :mod (s26l / 从此))
    :op3 (s26m / 连任-01
        :aspect performance
        :ARG0 s26c
        :temporal (s26n / date-entity :year 2013)))

# ::snt 27
# sentence level graph:
(s27a / 提出-01
    :aspect performance
    :ARG0 (s27b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s27c / 提案-01
        :aspect state
        :ARG1 (s27d / 立法-01
            :aspect performance
            :ARG1 (s27e / 国歌)))
    :location (s27f / 会议 :mod (s27g / 政协) :mod (s27h / 全国))
    :duration (s27i / temporal-quantity :quant 10 :unit (s27j / 年))
    :temporal (s27k / 后 :op1 (s27l / date-entity :year 2008)))

# ::snt 28
# sentence level graph:
(s28a / 表示-01
    :aspect performance
    :ARG0 (s28b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :aspect performance
        :ARG1 (s28d / 乱象 :mod (s28e / 一些) :mod (s28f / 国歌 ...))
        :topic (s28g / 使用-01 :aspect state :ARG1 (s28h / 国歌)))
    :location (s28i / 会 :mod (s28j / 会上))
    :quote s28a
    :example (s28k / and :op1 (s28l / 改变-01 :aspect performance :ARG1 (s28m / 速度 :poss (s28n / 国歌)) :mod (s28o / 随意)) :op2 (s28p / 嬉笑-00 :aspect performance :ARG0 (s28q / person :refer-number plural)) :op3 (s28r / 打闹-00 :aspect performance :ARG0 s28q))
    :mod (s28s / 近年来))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 作出-01
        :aspect performance
        :ARG0 (s29c / person :refer-number plural :mod (s29d / 一些))
        :ARG1 (s29e / 行为
            :mod (s29f / 不尊重)
            :ARG1-of (s29g / 侮辱-01 :aspect performance :ARG0 s29c :ARG1 (s29h / 国歌))))
    :op2 (s29i / 篡改-01
        :aspect performance
        :ARG0 (s29j / person :refer-number plural :mod (s29k / 一些))
        :ARG1 (s29l / 歌 :mod (s29m / 二奶) ... )))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 变动-01
        :aspect performance
        :ARG1 (s30c / 国歌)
        :frequency (s30d / 几次)
        :temporal (s30e / 历史 :mod (s30f / 上)))
    :op2 (s30g / 统一-01
        :aspect state
        :polarity -
        :ARG1 (s30h / 乐谱 :mod (s30i / 版本)))
    :op3 (s30j / 有-00
        :aspect state
        :polarity -
        :ARG1 (s30k / 标准 :mod (s30l / 统一)) :ARG2 (s30m / 唱奏)))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 看到-01
        :aspect performance
        :ARG0 (s31c / person :name (s31d / name :op1 "于海"))
        :ARG1 (s31e / 新闻
            :ARG1-of (s31f / 报道-01 :aspect performance :ARG0 (s31g / media) :ARG1 (s31h / 版本 :ARG1-of (s31i / 引用-01 :aspect performance :mod (s31j / 曲谱) :mod (s31k / 国歌) :quant (s31l / 几十处)))))
        :temporal (s31m / date-entity :year 2017 :month 6))
    :op2 (s31n / 表示-01
        :aspect performance
        :ARG0 s31c
        :ARG1 (s31o / 现象 :mod (s31p / 这些) :ARG1-of (s31q / 应该-00 :polarity - :mod (s31r / 太))))
    :op3 (s31s / 提交-01 :aspect performance :ARG1 (s31t / 草案 :mod (s31u / 国歌法)) :ARG2 (s31v / organization :name (s31w / name :op1 "全国" :op2 "人大" :op3 "常委会")))
    :op4 (s31x / 初审-00 :aspect performance :ARG1 s31t))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 发表-01
        :aspect performance
        :ARG0 (s32c / person :refer-person 3rd :refer-number singular)
        :ARG1 (s32d / 文章)
        :ARG3 (s32e / newspaper :name (s32f / name :op1 "《" :op2 "中国" :op3 "艺术" :op4 "报" :op5 "》")))
    :op2 (s32g / 表示-01
        :aspect performance
        :ARG0 s32c
        :ARG1 (s32h / 存在-01
            :aspect state
            :ARG1 (s32i / 问题 :mod (s32j / 教育) :mod (s32k / 意识) :mod (s32l / 国歌)))
        :mod (s32m / 还)
        :temporal (s32n / 当时)))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33b / 认为-02
        :aspect state
        :ARG0 (s33c / person :name (s33d / name :op1 "于海"))
        :ARG1 (s33e / 国歌)
        :ARG2 (s33f / 声音 :mod (s33g / 第一) :mod (s33h / 国家) :ARG1-of (s33i / identity-91 :ARG2 (s33j / 标志 :mod (s33k / 声音))))
        :mod (s33l / 为此))
    :op2 (s33m / 受到-01
        :aspect process
        :ARG1 (s33n / 国歌)
        :ARG2 (s33o / 保护-01 :aspect process :ARG1 (s33p / 法律 :ARG0-of ...)))
    :op3 (s33q / 立法-01
        :aspect process
        :ARG1 (s33r / 保护-01 :aspect process :ARG1 s33n))
    :mod (s33s / 必须))

# ::snt 34
# sentence level graph:
(s34a / 希望-01
    :aspect state
    :ARG0 (s34b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34c / 反映-02
        :aspect process
        :ARG0 (s34d / 立法-01 :aspect process :ARG1 s34b ...)
        :ARG1 (s34e / 精神 :mod (s34f / 民族) :mod (s34g / 爱国))
        :ARG2 (s34h / 故事 :mod (s34i / 中国)))
    :manner (s34j / 通过-05 :aspect process :ARG1 (s34k / 立法-01 :aspect process)))

# ::snt 35
# sentence level graph:
(s35a / 表决-01
    :aspect performance
    :ARG0 (s35b / organization :name (s35c / name :op1 "第十二届" :op2 "全国" :op3 "人民" :op4 "代表" :op5 "大会" :op6 "常务" :op7 "委员会"))
    :ARG1 (s35d / 法 :mod (s35e / 国歌) :name (s35f / name :op1 "中华" :op2 "人民" :op3 "共和国"))
    :temporal (s35g / date-entity :year 2017 :month 9 :day 1))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 宣布-01
        :aspect performance
        :ARG1 (s36c / 通过-01 :aspect performance :ARG1 s35d))
    :op2 (s36d / 写下-01
        :aspect performance
        :ARG0 (s36e / person :name (s36f / name :op1 "于海"))
        :ARG1 (s36g / 感慨)
        :mod (s36h / 也)
        :quote s36d))

# ::snt 37
# sentence level graph:
(s37a / 呼吁-01
    :aspect performance
    :ARG0 (s37b / person :name (s37c / name :op1 "于海"))
    :ARG1 (s37d / 喜欢-01
        :aspect process
        :ARG0 (s37e / child :quant (s37f / 更多))
        :ARG1 (s37g / 艺术 :mod (s37h / 管乐)))
    :location (s37i / 会上))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 获评-00
        :aspect performance
        :ARG1 (s38c / person :name (s38d / name :op1 "于海"))
        :ARG2 (s38e / award :name (s38f / name :op1 "第四届" :op2 "北京" :op3 "十大" :op4 "杰出" :op5 "青年")) )
    :op2 (s38g / 评选-01
        :aspect performance
        :ARG0 (s38h / 周报 :mod (s38i / 音乐) :name (s38j / name :op1 "《" :op2 "音乐" :op3 "周报" :op4 "》"))
        :ARG1 (s38k / 人物 :mod (s38l / 年度) :mod (s38m / 中国) :mod (s38n / 音乐) :quant 2009)
        :ARG2 s38c))

# ::snt 39
# sentence level graph:
(s39a / 授予-01
    :aspect performance
    :ARG0 (s39b / organization :name (s39c / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39d / 称号 :name (s39e / name :op1 "德艺双馨" :op2 "的" :op3 "名师" :op4 "名家"))
    :ARG2 (s39f / person :name (s39g / name :op1 "于海"))
    :temporal (s39h / date-entity :year 2011))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 评价-02
        :aspect performance
        :ARG0 (s40c / newspaper :name (s40d / name :op1 "《" :op2 "解放军报" :op3 "》"))
        :ARG1 (s40e / 指挥 :mod (s40f / 军中) :mod (s40g / 青年) :mod (s40h / 第一))
        :ARG2 (s40i / person :name (s40j / name :op1 "于海"))
        :temporal (s40k / date-entity :year 1995 :month 11 :day 20)
        :quote (s40l / 称-02 :aspect performance :ARG0 s40c :ARG1 (s40m / 指挥-01 :aspect state :ARG0 s40i :ARG1 (s40n / 动作 :mod (s40o / 朴实) :mod (s40p / 大方)))))
    :op2 (s40q / 誉为-00
        :aspect performance
        :ARG1 s40i
        :ARG2 (s40r / 指挥家 :mod (s40s / 军旅) :mod (s40t / 人气) :mod (s40u / 影响力))
        :location (s40v / country :name (s40w / name :op1 "国内")))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1o)
               (s1o :overlap s1l)
               (s1l :before s2b)
               (s2b :before s6b)
               (s6b :before s9b)
               (s9b :before s20b)
               (s20b :before s26b)
               (s26b :before s31b)
               (s31b :before s35a)
               (s35a :before s38b)
               (s38b :before s39b)
               (s39b :before s40b))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s1l)
            (author :full-affirmative s2b)
            (author :full-affirmative s2n)
            (author :full-affirmative s3b)
            (author :full-affirmative s3g)
            (author :full-affirmative s3k)
            (author :full-affirmative s3o)
            (author :full-affirmative s4a)
            (author :full-affirmative s4d)
            (author :full-affirmative s5b)
            (author :full-affirmative s5i)
            (author :full-affirmative s5s)
            (author :full-affirmative s6b)
            (author :full-affirmative s6h)
            (author :full-affirmative s6k)
            (author :full-affirmative s20b)
            (author :full-affirmative s26b)
            (author :full-affirmative s27a)
            (author :full-affirmative s28a)
            (author :full-affirmative s31b)
            (author :full-affirmative s35a)
            (author :full-affirmative s36b)
            (author :full-affirmative s37a)
            (author :full-affirmative s38b)
            (author :full-affirmative s39a)
            (author :full-affirmative s40b))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s3c)
            (s3c :same-entity s4b)
            (s4b :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s8d)
            (s9c :same-entity s10c)
            (s10c :same-entity s12g)
            (s26c :same-entity s27b)
            (s27b :same-entity s28b)
            (s28b :same-entity s33c)
            (s33c :same-entity s36e)
            (s36e :same-entity s37b)
            (s37b :same-entity s38c)
            (s38c :same-entity s39g)
            (s39g :same-entity s40i)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 毕业-01
        :ARG0 (s1y / person
            :name (s1yn / name :op1 "于海")
            :place (s1r / city :name (s1rn / name :op1 "日照")))
        :ARG1 (s1sa / and
            :op1 (s1sc / school :name (s1scn / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1sd / university :name (s1sdn / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op2 (s1k / 考入-01
        :ARG0 s1y
        :ARG1 (s1j / armed-organization :name (s1jn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2r / and
    :op1 (s2a / 担任-01
        :ARG0 (s2y / person :name (s2yn / name :op1 "于海"))
        :ARG1 (s2p / and
            :op1 (s2q / 演奏员)
            :op2 (s2w / 指挥)
            :op3 (s2e / 队长 :mod (s2e2 / 乐队))
            :op4 (s2u / 团长 :mod (s2v / 副))
            :op5 (s2t / 团长))
        :place (s2g / armed-organization :name (s2gn / name :op1 "解放军" :op2 "军乐团"))
        :temporal (s2d / date-interval
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect performance)
    :op2 (s2b / 担任-01
        :ARG0 s2y
        :ARG1 (s2c / 总监 :mod (s2x / 音乐))
        :place s2g
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3c / 委员 :mod (s3cg / government-organization :name (s3cgn / name :op1 "全国" :op2 "政协")))
        :mod (s3m / 也)
        :temporal (s3t / 同时)
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3tg / 特殊)
            :ARG1-of (s3f / 颁发-01
                :ARG0 (s3gc / government-organization :name (s3gcn / name :op1 "国务院"))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4w / 知名-01
    :ARG1 (s4y / person :name (s4yn / name :op1 "于海"))
    :reason (s4d / 担任-01
        :ARG0 s4y
        :ARG1 (s4g / 指挥-01
            :ARG0 s4y
            :ARG1 (s4n / 演奏-01
                :ARG1 (s4an / 国歌)
                :aspect performance)
            :aspect performance)
        :frequency (s4f / 多次)
        :place (s4c / 活动 :mod (s4q / 庆典))
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5c / 当选-01
        :ARG0 (s5y / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5ww / 委员 :mod (s5gcg / government-organization :name (s5gcn / name :op1 "全国" :op2 "政协")))
        :temporal (s5h / 后 :op1 (s5d / date-entity :year 2008))
        :aspect performance)
    :op2 (s5t / 提出-01
        :ARG0 s5y
        :ARG1 (s5p / 提案
            :topic (s5l / 立法-01
                :ARG1 (s5g / 国歌)
                :aspect process))
        :duration (s5u / temporal-quantity :quant 10 :unit (s5uu / 年))
        :mod (s5lx / 连续)
        :place (s5m / 会议 :mod s5gcg)
        :aspect performance)
    :op3 (s5b / 成为-01
        :ARG1 s5y
        :ARG2 (s5rr / 人
            :mod (s5zz / 主要)
            :ARG0-of (s5jj / 建议-01 :ARG1 s5p :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6o / 出生-01
        :ARG0 (s6y / person :name (s6yn / name :op1 "于海"))
        :place (s6r / city :name (s6rn / name :op1 "日照"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6y
        :place (s6gl / city :name (s6gln / name :op1 "高密"))
        :aspect performance)
    :op3 (s6h / 喜欢-01
        :ARG0 s6y
        :ARG1 (s6w / 文艺)
        :temporal (s6c / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7p / 参加-01
        :ARG0 (s7y / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7b / 宣传队 :mod (s7sx / 学校))
        :temporal (s7x / 小学)
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7y
        :ARG1 (s7z / 自学-01
            :ARG0 s7y
            :ARG1 (s7d / and
                :op1 (s7d1 / 竹笛)
                :op2 (s7d2 / 口琴)
                :op3 (s7d3 / 二胡))
            :aspect performance)
        :aspect performance)
    :op3 (s7e / 演奏-01
        :ARG0 s7y
        :ARG1 (s7f / 片段
            :mod (s7f1 / and
                :op1 (s7f2 / 语录歌)
                :op2 (s7f3 / 样板戏)))
        :temporal (s7t / 当时)
        :mod (s7j / 已经)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8r / and
    :op1 (s8f / 为主-01
        :ARG1 (s8m / 摸索-00
            :ARG0 (s8y / person :refer-person 3rd :refer-number singular)
            :aspect performance)
        :temporal (s8yn / 幼年)
        :aspect state)
    :op2 (s8t / 尽显-00
        :ARG1 (s8g / 天赋 :mod (s8mu / 音乐) :possessor s8y)
        :temporal (s8zh / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9v / 虚报-00
        :ARG0 (s9y / person :name (s9yn / name :op1 "于海") :age 13)
        :ARG1 (s9a / 年龄)
        :temporal (s9d / date-entity :year 1968)
        :aspect performance)
    :op2 (s9p / 报名-01
        :ARG0 s9y
        :ARG1 (s9q / 参加-01
            :ARG0 s9y
            :ARG1 (s9b / military :name (s9bn / name :op1 "工程兵"))
            :aspect process)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10l / 录取-01
        :ARG1 (s10y / person :refer-person 3rd :refer-number singular)
        :polarity -
        :reason (s10m / 满足-01
            :ARG0 s10y
            :ARG1 (s10n / 要求 :mod (s10nn / 年龄))
            :polarity -
            :aspect state)
        :aspect performance)
    :ARG2 (s10t / 通过-01
        :ARG1 (s10x / and
            :op1 (s10x1 / 体检)
            :op2 (s10x2 / 政审))
        :mod (s10q / 全部)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11c / 招生-01
        :ARG0 (s11g / armed-organization :name (s11gn / name :op1 "解放军" :op2 "军乐团"))
        :goal (s11sh / province :name (s11shn / name :op1 "山东"))
        :temporal (s11d / date-interval
            :op1 (s11d1 / date-entity :year 1969 :month 10))
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11h / city :name (s11hn / name :op1 "高密") :mod (s11z / 整个))
        :ARG2 (s11n / 名额 :quant 8 :unit (s11u / 个))
        :mod (s11o / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12r / but-91
    :ARG1 (s12j / 接到-01
        :ARG0 (s12y / person :refer-person 3rd :refer-number singular)
        :ARG1 (s12g / 通知-01
            :ARG2 s12y
            :ARG1 (s12tt / 体检-00
                :ARG1 s12y
                :mod (s12re / 再次)
                :aspect process)
            :aspect performance)
        :temporal (s12h / 后 :op1 (s12hh / temporal-quantity :quant 数 :unit (s12u / 天)))
        :reason (s12v / 空缺-00
            :ARG1 (s12m / 名额 :quant 1 :unit (s12w / 个))
            :place (s12lx / county :name (s12lxn / name :op1 "临县"))
            :aspect state)
        :aspect performance)
    :ARG2 (s12n / 入选-01
        :ARG0 s12y
        :polarity -
        :reason (s12c / 导致-01
            :ARG0 (s12k / 咳嗽-01 :ARG0 s12y :aspect performance)
            :ARG1 (s12x / exist-91
                :ARG1 (s12fb / 肺部)
                :ARG2 (s12cd / 钙化点)
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13r / and
    :op1 (s13t / 通过-01
        :ARG0 (s13y / person :refer-person 3rd :refer-number singular :age 15)
        :ARG1 (s13x / 体检-00)
        :mod (s13ho / 顺利)
        :temporal (s13h / 后来)
        :temporal (s13c / 当时)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13y
        :ARG1 (s13j / armed-organization :name (s13jn / name :op1 "解放军" :op2 "军乐团"))
        :instrument (s13q / and
            :op1 (s13q1 / 努力)
            :op2 (s13q2 / 天赋))
        :mod (s13m / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14r / 开始-01
    :ARG0 (s14y / person :name (s14yn / name :op1 "于海"))
    :ARG1 (s14x / 学习-01
        :ARG0 s14y
        :ARG1 (s14m / 音乐)
        :mod (s14z / 正式)
        :aspect performance)
    :mod (s14c / 才)
    :temporal (s14h / 之后
        :op1 (s14k / 考入-01
            :ARG0 s14y
            :ARG1 (s14j / armed-organization :name (s14jn / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / 接触-01
    :ARG0 (s15y / person :refer-person 3rd :refer-number singular)
    :ARG1 (s15i / 乐器 :mod (s15w / 西洋))
    :polarity -
    :mod (s15f / 完全)
    :temporal (s15b / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15y
            :ARG1 (s15h / 家乡)
            :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16b / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16y / person :refer-person 3rd :refer-number singular)
    :ARG2 (s16c / 吹奏-01
        :ARG0 s16y
        :ARG1 (s16d / 单簧管)
        :aspect process)
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16y
            :ARG1 (s16k / armed-organization :name (s16kn / name :op1 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17a / and
        :op1 (s17u / 利用-01
            :ARG0 (s17y / person :refer-person 3rd :refer-number singular)
            :ARG1 (s17t / 时间 :mod (s17x / 休息))
            :aspect performance)
        :op2 (s17e / 练习-01
            :ARG0 s17y
            :ARG1 (s17n / 单簧管)
            :manner (s17q / 偷偷)
            :aspect activity)
        :op3 (s17l / 学习-01
            :ARG0 s17y
            :ARG1 (s17an / and
                :op1 (s17v / 视唱)
                :op2 (s17vv / 练耳)
                :op3 (s17th / 理论 :mod 音乐))
            :aspect performance))
    :ARG2 (s17r / 处于-01
        :ARG1 (s17g / 学员)
        :ARG2 (s17k / 时期 :mod (s17kc / 大革命 :mod (s17kf / 文化)))
        :temporal (s17dd / 当年)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / 掌握-01
    :ARG0 (s18y / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18l / 要领 :mod (s18i / 乐器 :mod (s18w / 西洋)))
    :instrument (s18k / and
        :op1 (s18k1 / 勤奋)
        :op2 (s18k2 / 悟性))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19j / 脱颖而出-01
        :ARG0 (s19y / person :name (s19yn / name :op1 "于海"))
        :temporal (s19k / 考核 :mod (s19h / 之后))
        :aspect performance)
    :op2 (s19j2 / 进入-01
        :ARG0 s19y
        :ARG1 (s19p / 阶段
            :mod (s19q / 学习-01
                :ARG0 s19y
                :ARG1 (s19v / 院校
                    :mod (s19zz / and
                        :op1 (s19z1 / 正规)
                        :op2 (s19z2 / 紧张)))
                :aspect performance))
        :temporal (s19h2 / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20d / 担任-01
        :ARG0 (s20y / person :name (s20yn / name :op1 "于海"))
        :ARG1 (s20p / and
            :op1 (s20p1 / 演奏员)
            :op2 (s20p2 / 指挥)
            :op3 (s20p3 / 队长 :mod (s20p4 / 乐队))
            :op4 (s20p5 / 团长 :mod (s20p6 / 副)))
        :place (s20g / armed-organization :name (s20gn / name :op1 "解放军" :op2 "军乐团"))
        :mod (s20x / 先后)
        :temporal (s20t / date-interval
            :op1 (s20t1 / date-entity :year 1990)
            :op2 (s20t2 / date-entity :year 2003 :month 3))
        :aspect performance)
    :op2 (s20c / 出任-01
        :ARG0 s20y
        :ARG1 (s20q / 团长
            :place (s20gc / armed-organization :name (s20gcn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团")))
        :temporal (s20t3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20n / 不再-01
        :ARG1 (s20e / 担任-01
            :ARG0 s20y
            :aspect state)
        :temporal (s20z1 / date-entity :year 2010 :month 7)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21r / and
    :op1 (s21b / 举办-01
        :ARG0 (s21y / person :name (s21yn / name :op1 "于海"))
        :ARG1 (s21a / association
            :name (s21an / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21p / 推举-01
        :ARG1 s21y
        :ARG2 (s21c / 主席 :ord (s21o / ordinal-entity :value 1))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 举办-01
    :ARG1 (s22e / event
        :name (s22n / name
            :op1 "“" :op2 "中国" :op3 "首届" :op4 "非职业" :op5 "优秀" :op6 "管乐" :op7 "团队" :op8 "展演" :op9 "”"))
    :temporal (s22t / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23p / 推广-01
        :ARG0 (s23y / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23g / 管乐)
        :temporal (s23d / 后 :op1 (s23d1 / date-entity :year 2010 :month 7))
        :aspect process)
    :op2 (s23h / 举办-01
        :ARG0 s23y
        :ARG1 (s23k / 讲座 :mod (s23k2 / 普及) :mod (s23k3 / 音乐))
        :place (s23l / 高校 :mod (s23l2 / 各大))
        :mod (s23m / 先后)
        :aspect performance)
    :op3 (s23b / 带队-01
        :ARG0 s23y
        :ARG1 (s23tm / 团队)
        :place (s23pl / 各地 :mod (s23pq / 全国))
        :mod (s23f / 经常)
        :aspect habitual)
    :op4 (s23c / 演出-01
        :ARG0 s23y
        :place (s23pn / and
            :op1 (s23p1 / 部队)
            :op2 (s23p2 / 学校)
            :op3 (s23p3 / 机关)
            :op4 (s23p4 / 厂矿))
        :aspect habitual)
    :op5 (s23w / 欢迎-01
        :ARG1 s23y
        :mod (s23w2 / 热烈)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :ARG0 (s24y / person :refer-person 3rd :refer-number singular)
        :ARG1 (s24c / 执委)
        :mod (s24h / 还)
        :aspect state)
    :op2 (s24d / 担任-01
        :ARG0 s24y
        :ARG1 (s24e / 评委 :mod (s24e2 / 比赛))
        :aspect state)
    :op3 (s24g / 赴-01
        :ARG0 s24y
        :ARG1 (s24gc / 国外)
        :frequency (s24f / 多次)
        :aspect habitual)
    :op4 (s24l / 聘-01
        :ARG0 (s24ed / government-organization :name (s24edn / name :op1 "教育部"))
        :ARG1 s24y
        :ARG2 (s24lm / 常委 :mod (s24lm2 / 委员会))
        :temporal (s24t / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25r / and
    :op1 (s25i / identity-91
        :ARG1 (s25y / person :name (s25yn / name :op1 "于海"))
        :ARG2 (s25j / 教授 :mod (s25k / 兼职))
        :mod (s25cw / 此外)
        :mod (s25mm / 也)
        :aspect state)
    :op2 (s25p / 策划-01
        :ARG0 s25y
        :ARG1 (s25v / 活动 :mod (s25v1 / 大型))
        :aspect performance)
    :op3 (s25d / 担任-01
        :ARG0 s25y
        :ARG1 (s25tz / 总监 :mod (s25tt / 艺术))
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26r / and
    :op1 (s26c / 当选-01
        :ARG0 (s26y / person :name (s26yn / name :op1 "于海"))
        :ARG1 (s26w / 委员 :mod (s26g / government-organization :name (s26gn / name :op1 "全国" :op2 "政协")))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26y
        :ARG1 (s26p / 政界)
        :mod (s26f / 从此)
        :purpose (s26q / 参政-00 :ARG0 s26y :aspect activity)
        :aspect performance)
    :op3 (s26l / 连任-01
        :ARG0 s26y
        :temporal (s26e / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27r / and
    :op1 (s27c / 当选-01
        :ARG0 (s27y / person :refer-person 3rd :refer-number singular)
        :ARG1 (s27w / 委员 :mod (s27g / government-organization :name (s27gn / name :op1 "全国" :op2 "政协")))
        :temporal (s27h / 后 :op1 (s27d / date-entity :year 2008))
        :aspect performance)
    :op2 (s27t / 提出-01
        :ARG0 s27y
        :ARG1 (s27p / 提案
            :topic (s27l / 立法-01
                :ARG1 (s27gg / 国歌)
                :aspect process))
        :duration (s27du / temporal-quantity :quant 10 :unit (s27uu / 年))
        :place (s27m / 会议 :mod s27g)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28s / 表示-01
    :ARG0 (s28y / person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28x / 乱象 :mod (s28x2 / 一些))
        :temporal (s28j / 来 :op1 (s28j2 / 近年))
        :quote s28s
        :aspect performance)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29r / and
    :op1 (s29a / 作出-01
        :ARG0 (s29p / person :quant (s29q / 一些))
        :ARG1 (s29b / 行为 :mod (s29c / 不尊重))
        :aspect performance)
    :op2 (s29m / 篡改-01
        :ARG0 (s29p2 / person :quant (s29q2 / 一些))
        :ARG1 (s29n / 国歌)
        :end-state (s29g / 歌 :mod (s29h / 二奶))
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30r / and
    :op1 (s30e / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30c / 变动 :quant (s30q / 几))
        :place (s30hs / 历史)
        :aspect performance)
    :op2 (s30u / 统一-01
        :ARG1 (s30v / 版本 :mod (s30vv / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30w / 统一-01
        :ARG1 (s30x / 标准)
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31r / and
    :op1 (s31v / 看-02
        :ARG0 (s31y / person :name (s31yn / name :op1 "于海"))
        :ARG1 (s31d / 发现-01
            :ARG0 (s31m / 音乐家 :mod (s31o / 老))
            :ARG1 (s31n / 新闻)
            :aspect performance)
        :temporal (s31w / date-entity :year 2017 :month 6)
        :aspect performance)
    :op2 (s31t / 表示-01
        :ARG0 s31y
        :ARG1 (s31e / 应该-01
            :ARG1 (s31x / 现象 :mod (s31xx / 这些))
            :polarity -
            :quote s31t
            :aspect state)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32r / and
    :op1 (s32p / 发表-01
        :ARG0 (s32y / person :refer-person 3rd :refer-number singular)
        :ARG1 (s32a / 文章)
        :place (s32n / newspaper :name (s32nn / name :op1 "《" :op2 "中国" :op3 "艺术" :op4 "报" :op5 "》"))
        :aspect performance)
    :op2 (s32s / 表示-01
        :ARG0 s32y
        :ARG1 (s32x / exist-91
            :ARG1 (s32c / 意识 :mod (s32g / 教育))
            :ARG2 (s32q / 问题)
            :mod (s32a2 / 也)
            :quote s32s
            :aspect state)
        :temporal s32p
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33r / and
    :op1 (s33c / 认为-01
        :ARG0 (s33y / person :name (s33yn / name :op1 "于海"))
        :ARG1 (s33i / identity-91
            :ARG1 (s33g / 国歌)
            :ARG2 (s33v / 声音 :mod (s33w / 第一))
            :aspect state)
        :aspect performance)
    :op2 (s33b / 必须-01
        :ARG1 (s33l / 立法-01
            :ARG1 (s33ak / 法律)
            :purpose (s33pp / 保护-01
                :ARG0 s33ak
                :ARG1 (s33g2 / 国歌))
            :aspect process)
        :aspect state))

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34y / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34r / 反映-02
        :ARG0 (s34l / 立法-01 :ARG1 (s34lb / 法律) :aspect process)
        :ARG1 (s34c / and
            :op1 (s34c1 / 民族精神)
            :op2 (s34c2 / 爱国主义情结)
            :op3 (s34c3 / 中国故事))
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35p / 通过-01
    :ARG0 (s35om / government-organization :name (s35on / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会"))
    :ARG1 (s35l / law :name (s35ln / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36w / 写下-01
    :ARG0 (s36y / person :name (s36yn / name :op1 "于海"))
    :ARG1 (s36f / 感慨)
    :temporal (s36h / 后
        :op1 (s36d / 宣布-01
            :ARG1 (s36p / 通过-01 :ARG1 (s36l / law :name (s36ln / name :op1 "国歌" :op2 "法")) :aspect performance)
            :aspect performance))
    :mod (s36m / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37r / 呼吁-01
    :ARG0 (s37y / person :name (s37yn / name :op1 "于海"))
    :ARG2 (s37l / 让-02
        :ARG1 (s37k / 孩子 :quant (s37q / 更多))
        :ARG2 (s37h / 喜欢-01
            :ARG0 s37k
            :ARG1 (s37ar / 艺术 :mod (s37mu / 管乐))
            :aspect state)
        :aspect process)
    :mod (s37mm / 另外)
    :temporal (s37hz / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38r / and
    :op1 (s38g / 获评-00
        :ARG1 (s38y / person :name (s38yn / name :op1 "于海"))
        :ARG2 (s38a / award
            :name (s38an / name :op1 "“" :op2 "第四届" :op3 "北京" :op4 "十大" :op5 "杰出" :op6 "青年" :op7 "”"))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38b / 评选-01
        :ARG0 (s38n / newspaper :name (s38nn / name :op1 "《" :op2 "音乐" :op3 "周报" :op4 "》"))
        :ARG1 (s38t / 人物 :mod (s38tt / 年度))
        :ARG2 s38y
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39g / 授予-01
    :ARG0 (s39o / military :name (s39on / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39a / 名师 :mod (s39m / 名家) :mod (s39dd / 德艺双馨))
    :ARG2 (s39y / person :name (s39yn / name :op1 "于海"))
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40r / and
    :op1 (s40p / 出版-01
        :ARG1 (s40np / newspaper :name (s40npn / name :op1 "《" :op2 "解放军报" :op3 "》"))
        :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
        :aspect performance)
    :op2 (s40c / 评价-02
        :ARG0 s40np
        :ARG1 (s40t / 指挥 :mod (s40tt2 / 军中))
        :ARG2 (s40y / person :name (s40yn / name :op1 "于海"))
        :aspect performance)
    :op3 (s40s / 称-02
        :ARG0 s40np
        :ARG1 (s40z / 动作 :mod (s40zz / 指挥) :quote s40s :aspect state)
        :aspect performance)
    :op4 (s40h / 誉为-01
        :ARG0 (s40j / 乐评界)
        :ARG1 s40y
        :ARG2 (s40k / 指挥家 :mod (s40kk / 军旅))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :overlap s2b)
               (document-creation-time :overlap s3x)
               (document-creation-time :overlap s4w)
               (s1b :after s1k)
               (s1k :after s2a)
               (s2a :after s2b)
               (s2a :after s6o)
               (s6o :after s6g)
               (s6g :after s7p)
               (s7p :after s7k)
               (s7k :after s7z)
               (s7z :after s7e)
               (s7e :after s9v)
               (s9v :after s9p)
               (s9p :after s9q)
               (s9q :after s10l)
               (s10l :after s11c)
               (s11c :after s12n)
               (s12n :after s12c)
               (s12c :after s12j)
               (s12j :after s13t)
               (s13t :after s13k)
               (s13k :after s14r)
               (s14r :after s15l)
               (s15l :after s15c)
               (s15c :after s16b)
               (s16b :after s16j)
               (s16j :after s17u)
               (s17u :after s17e)
               (s17e :after s17l)
               (s17l :after s17r)
               (s17r :after s18a)
               (s18a :after s19j)
               (s19j :after s19j2)
               (s19j2 :after s20d)
               (s20d :after s20c)
               (s20c :after s20n)
               (s20n :after s21b)
               (s21b :after s21p)
               (s21p :after s22b)
               (s22b :after s23p)
               (s23p :after s23h)
               (s23h :after s23b)
               (s23b :after s23c)
               (s23c :after s23w)
               (s23w :after s24b)
               (s24b :after s24d)
               (s24d :after s24g)
               (s24g :after s24l)
               (s24l :after s25i)
               (s25i :after s25p)
               (s25p :after s25d)
               (s25d :after s26c)
               (s26c :after s26j)
               (s26j :after s26l)
               (s26l :after s26q)
               (s26q :after s27c)
               (s27c :after s27t)
               (s27t :after s27l)
               (s27l :after s28s)
               (s28s :after s28c)
               (s28c :after s29a)
               (s29a :after s29m)
               (s29m :after s30e)
               (s30e :after s30u)
               (s30u :after s30w)
               (s30w :after s31v)
               (s31v :after s31d)
               (s31d :after s31t)
               (s31t :after s31e)
               (s31e :after s32p)
               (s32p :after s32s)
               (s32s :after s32x)
               (s32x :after s33c)
               (s33c :after s33i)
               (s33i :after s33b)
               (s33b :after s33l)
               (s33l :after s33pp)
               (s33pp :after s34h)
               (s34h :after s34r)
               (s34r :after s34l)
               (s34l :after s35p)
               (s35p :after s36w)
               (s36w :after s36d)
               (s36d :after s37r)
               (s37r :after s37l)
               (s37l :after s37h)
               (s37h :after s38g)
               (s38g :after s38b)
               (s38b :after s39g)
               (s39g :after s40p)
               (s40p :after s40c)
               (s40c :after s40s)
               (s40s :after s40h))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2a)
            (author :full-affirmative s2b)
            (author :full-affirmative s3i)
            (author :full-affirmative s3x)
            (author :full-affirmative s4w)
            (author :full-affirmative s4d)
            (author :full-affirmative s4g)
            (author :full-affirmative s4n)
            (author :full-affirmative s5c)
            (author :full-affirmative s5t)
            (author :full-affirmative s5l)
            (author :full-affirmative s5jj)
            (author :full-affirmative s5b)
            (author :full-affirmative s6o)
            (author :full-affirmative s6g)
            (author :full-affirmative s6h)
            (author :full-affirmative s7p)
            (author :full-affirmative s7k)
            (author :full-affirmative s7z)
            (author :full-affirmative s7e)
            (author :full-affirmative s8f)
            (author :full-affirmative s8m)
            (author :full-affirmative s8t)
            (author :full-affirmative s9v)
            (author :full-affirmative s9p)
            (author :full-affirmative s9q)
            (author :full-negative s10l)
            (author :full-affirmative s10t)
            (author :full-affirmative s11c)
            (author :full-affirmative s11e)
            (author :full-affirmative s12j)
            (author :full-affirmative s12g)
            (author :full-affirmative s12tt)
            (author :full-negative s12n)
            (author :full-affirmative s12c)
            (author :full-affirmative s12k)
            (author :full-affirmative s12x)
            (author :full-affirmative s12v)
            (author :full-affirmative s13t)
            (author :full-affirmative s13k)
            (author :full-affirmative s14r)
            (author :full-affirmative s14x)
            (author :full-affirmative s14k)
            (author :full-affirmative s15l)
            (author :full-negative s15c)
            (author :full-affirmative s16b)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17u)
            (author :full-affirmative s17e)
            (author :full-affirmative s17l)
            (author :full-affirmative s17r)
            (author :full-affirmative s18a)
            (author :full-affirmative s19j)
            (author :full-affirmative s19j2)
            (author :full-affirmative s19q)
            (author :full-affirmative s20d)
            (author :full-affirmative s20c)
            (author :full-affirmative s20n)
            (author :full-affirmative s20e)
            (author :full-affirmative s21b)
            (author :full-affirmative s21p)
            (author :full-affirmative s22b)
            (author :full-affirmative s23p)
            (author :full-affirmative s23h)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s23w)
            (author :full-affirmative s24b)
            (author :full-affirmative s24d)
            (author :full-affirmative s24g)
            (author :full-affirmative s24l)
            (author :full-affirmative s25i)
            (author :full-affirmative s25p)
            (author :full-affirmative s25d)
            (author :full-affirmative s26c)
            (author :full-affirmative s26j)
            (author :full-affirmative s26l)
            (author :full-affirmative s26q)
            (author :full-affirmative s27c)
            (author :full-affirmative s27t)
            (author :full-affirmative s27l)
            (author :full-affirmative s28s)
            (author :full-affirmative s28c)
            (author :full-affirmative s29a)
            (author :full-affirmative s29m)
            (author :full-affirmative s30e)
            (author :full-negative s30u)
            (author :full-negative s30w)
            (author :full-affirmative s31v)
            (author :full-affirmative s31d)
            (author :full-affirmative s31t)
            (author :full-negative s31e)
            (author :full-affirmative s32p)
            (author :full-affirmative s32s)
            (author :full-affirmative s32x)
            (author :full-affirmative s33c)
            (author :full-affirmative s33i)
            (author :full-affirmative s33b)
            (author :full-affirmative s33l)
            (author :full-affirmative s33pp)
            (author :full-affirmative s34h)
            (author :full-affirmative s34r)
            (author :full-affirmative s34l)
            (author :full-affirmative s35p)
            (author :full-affirmative s36w)
            (author :full-affirmative s36d)
            (author :full-affirmative s37r)
            (author :full-affirmative s37l)
            (author :full-affirmative s37h)
            (author :full-affirmative s38g)
            (author :full-affirmative s38b)
            (author :full-affirmative s39g)
            (author :full-affirmative s40p)
            (author :full-affirmative s40c)
            (author :full-affirmative s40s)
            (author :full-affirmative s40h))
    :coref ((s1y :same-entity s2y)
            (s2y :same-entity s3p)
            (s3p :same-entity s4y)
            (s4y :same-entity s5y)
            (s5y :same-entity s6y)
            (s6y :same-entity s7y)
            (s7y :same-entity s8y)
            (s8y :same-entity s9y)
            (s9y :same-entity s10y)
            (s10y :same-entity s12y)
            (s12y :same-entity s13y)
            (s13y :same-entity s14y)
            (s14y :same-entity s15y)
            (s15y :same-entity s16y)
            (s16y :same-entity s17y)
            (s17y :same-entity s18y)
            (s18y :same-entity s19y)
            (s19y :same-entity s20y)
            (s20y :same-entity s21y)
            (s21y :same-entity s23y)
            (s23y :same-entity s24y)
            (s24y :same-entity s25y)
            (s25y :same-entity s26y)
            (s26y :same-entity s27y)
            (s27y :same-entity s28y)
            (s28y :same-entity s31y)
            (s31y :same-entity s32y)
            (s32y :same-entity s33y)
            (s33y :same-entity s34y)
            (s34y :same-entity s36y)
            (s36y :same-entity s37y)
            (s37y :same-entity s38y)
            (s38y :same-entity s39y)
            (s39y :same-entity s40y)))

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
  the gold has, you do not: and :op1 identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG2 人; 人; 人 :place city; city; city :name name; name :op1 "日照"; city :place province; province; province :name name; name :op1 "山东" ... (46 more)
  you have, the gold does not: and :op1 毕业-01; 毕业-01 :ARG0 person; person; person :name name; identity-91 :ARG1 person; and :op1 school; school; school :name name; and :op2 考入-01; 考入-01 :ARG0 person
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "解放军"; name :op2 "军乐团"; consecutive :op2 指挥 ... (20 more)
  you have, the gold does not: 任-01 :aspect performance; 任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; 任-01 :temporal date-interval; date-interval; date-interval :op1 date-entity ... (7 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; identity-91 :ARG2 and; and; and :op1 委员; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op2 "政协" ... (47 more)
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG2 委员; 委员 :mod 政协; 政协; 委员 :mod 全国; 全国; and :op2 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 person; identity-91 :ARG2 委员 ... (15 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; 知名-01 :ARG0 individual-person; individual-person; individual-person :name name; have-reason-91 :ARG2 担任-01; 担任-01 :ARG0 individual-person; 担任-01 :ARG1 指挥; 指挥; 指挥 :mod 演奏-01; 指挥 :place 活动; 活动; 活动 :topic 庆典; 庆典 :mod 重大 ... (4 more)
  you have, the gold does not: 知名-01 :ARG0 person; person; person :name name; 知名-01 :reason 担任-01; 担任-01 :ARG0 person; 担任-01 :ARG1 指挥-01; 指挥-01; 指挥-01 :aspect performance; 指挥-01 :ARG0 person; 指挥-01 :ARG1 演奏-01; 指挥-01 :mod 庆典; 指挥-01 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :place 会议; 会议 :mod government-organization; government-organization; government-organization :name name ... (23 more)
  you have, the gold does not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :mod 政协; 政协; 委员 :mod 全国; 全国; 当选-01 :temporal 后; 后 :op1 date-entity; and :op2 提出-01; 提出-01 :aspect performance ... (18 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 出生-01 :ARG0 individual-person; individual-person; individual-person :name name; city :place province; province; province :name name; name :op1 "山东"; 成长-01 :ARG0 出生-01; name; 喜欢-01 :ARG0 individual-person; 喜欢-01 :temporal 从小
  you have, the gold does not: 出生-01 :ARG0 person; person; person :name name; 成长-01 :ARG0 person; 喜欢-01 :ARG0 person; 喜欢-01 :mod 从小
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 参加-01 :ARG1 宣传队; 宣传队; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学 ... (22 more)
  you have, the gold does not: 参加-01 :aspect performance; 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 参加-01 :ARG1 队; 队; 队 :mod 宣传; 宣传; 队 :mod 学校; 参加-01 :temporal 年级; 年级 :mod 小学; and :op2 学习-01; 学习-01 ... (11 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; 为主-01; 为主-01 :ARG0 and; and; and :op1 学习-01; 学习-01; 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :ARG1 音乐; 学习-01 :aspect performance ... (18 more)
  you have, the gold does not: 尽显-00 :aspect performance; 尽显-00 :ARG1 天赋; 天赋 :poss person; person; person :refer-person 3rd; person :refer-number singular; 尽显-00 :temporal 后; 后; 后 :op1 幼年; 幼年 :mod 他; 他
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and :op1 虚报-01; 虚报-01; 虚报-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; 虚报-01 :ARG1 年龄; 虚报-01 :temporal 底; date-entity :part 底; 虚报-01 :aspect performance ... (9 more)
  you have, the gold does not: and :op1 虚报-00; 虚报-00; 虚报-00 :aspect performance; 虚报-00 :ARG0 person; person; person :name name; person :age 13; 虚报-00 :ARG1 年龄; 虚报-00 :temporal 底; 底 :mod 1968; 1968; 1968 :op1 date-entity; 报名-01 :ARG0 person; 报名-01 :ARG1 参加-01 ... (4 more)
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: but-91; but-91 :ARG1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 通过-03 :ARG1 and; 通过-03 :mod 全部; 通过-03 :aspect performance; but-91 :ARG2 录取-01; 录取-01 :ARG1 individual-person; 录取-01 :reason 满-02; 满-02 ... (4 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 录取-01; 录取-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 录取-01 :cause 未满-00; 未满-00; 未满-00 :aspect state; 未满-00 :ARG1 person; 未满-00 :ARG2 年龄; 年龄 :mod 要求; contrast-91 :ARG2 通过-01; 通过-01 ... (4 more)
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and; and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 到-01 :ARG1 province; province; province :name name; name; name :op1 "山东"; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01 ... (18 more)
  you have, the gold does not: 招生-01 :aspect habitual; 招生-01 :ARG0 organization; organization; organization :name name; 招生-01 :ARG1 山东; 山东; 招生-01 :temporal date-entity; 招生-01 :mod 整个; 整个 :mod 高密; 高密
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 接到-01; 接到-01 :ARG0 individual-person; individual-person; individual-person :name name; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01 ... (35 more)
  you have, the gold does not: and; and :op1 入选-01; 入选-01 :ARG0 person; person; person :name name; 入选-01 :cause 咳嗽-00; 咳嗽-00; 咳嗽-00 :aspect performance; 咳嗽-00 :ARG0 person; and :op2 通知-01; 通知-01; 通知-01 :aspect performance; 通知-01 :ARG0 person; person ... (8 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; temporal-quantity; temporal-quantity :quant 15; temporal-quantity :unit 岁; 满-02 :temporal 当时 ... (23 more)
  you have, the gold does not: and :op1 通过-01; 通过-01; 通过-01 :aspect performance; 通过-01 :ARG0 person; person; person :name name; name :op1 "于海"; 通过-01 :ARG1 体检-01; 体检-01; 体检-01 :aspect performance; 体检-01 :ARG0 person; 通过-01 :mod 顺利; 通过-01 :temporal 年龄; 年龄 ... (11 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 开始-01; 开始-01 :ARG0 individual-person; individual-person; individual-person :name name; 学习-01 :aspect process; 开始-01 :aspect activity
  you have, the gold does not: 开始-01 :aspect performance; 开始-01 :ARG0 person; person; person :name name; 学习-01 :aspect activity; 学习-01 :ARG0 person; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 person; 考入-01 :ARG1 organization; organization; organization :name name; 开始-01 :mod 正式 ... (1 more)
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 之前; 之前 :op1 离开-01; 离开-01; 离开-01 :ARG0 individual-person; 离开-01 :ARG1 家乡; 离开-01 :aspect performance; 接触-00 :aspect performance ... (1 more)
  you have, the gold does not: 接触-01; 接触-01 :aspect performance; 接触-01 :polarity -; 接触-01 :ARG0 person; person; person :name name; name; name :op1 "于海"; 接触-01 :ARG1 乐器; 接触-01 :mod 完全; 完全; 接触-01 :temporal 离开; 离开; 离开 :ARG0 person ... (1 more)
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG0 老师; 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: 分配-01 :ARG0 person; person; person :refer-number plural; 老师 :ARG2 person; 分配-01 :ARG1 吹奏-01; 吹奏-01; 吹奏-01 :aspect process; 吹奏-01 :ARG0 person; person; person :name name; name; name :op1 "于海"; 吹奏-01 :ARG1 单簧管; 进入-01 :ARG0 person ... (5 more)
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "解放军"; name :op2 "军乐团"; have-91 :ARG1 时间; 时间; 时间 :purpose 学习-01 ... (47 more)
  you have, the gold does not: and :op1 处于-00; 处于-00; 处于-00 :aspect state; 处于-00 :ARG1 时期; 时期 :mod 文化; 文化; 文化 :mod 大革命; 大革命; 时期 :mod 当年; and :op2 每天-00; 每天-00; 每天-00 :aspect habitual; 每天-00 :ARG0 学员; 学员 :poss 军乐团 ... (26 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :ARG1 and; and; and :op1 勤奋 ... (3 more)
  you have, the gold does not: 掌握-01 :aspect performance; 掌握-01 :ARG0 person; person; person :name name; name; name :op1 "于海"; 掌握-01 :manner 勤奋; 掌握-01 :manner 悟性
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive; consecutive :op1 脱颖而出-01; 脱颖而出-01; 脱颖而出-01 :ARG0 individual-person; individual-person; individual-person :name name; 脱颖而出-01 :ARG1 考核; 考核 :temporal 之后; 脱颖而出-01 :aspect performance; consecutive :op2 进入-01; 进入-01 :ARG0 individual-person; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person ... (2 more)
  you have, the gold does not: and; and :op1 脱颖而出-00; 脱颖而出-00; 脱颖而出-00 :aspect performance; 脱颖而出-00 :ARG1 person; person; person :name name; 脱颖而出-00 :temporal 考核; 考核 :mod 之后; and :op2 进入-01; 进入-01 :ARG0 person; 阶段 :mod 学习; 学习; 阶段 :mod 院校 ... (2 more)
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; 任-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "解放军"; name :op2 "军乐团"; have-org-role-91 :ARG3 指挥 ... (32 more)
  you have, the gold does not: and :op1 任-01; 任-01 :aspect performance; 任-01 :ARG0 person; person; person :name name; and; 任-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity; and :op2 出任-01; 出任-01 :aspect performance; 出任-01 :ARG0 person; 团长 :mod 军乐团 ... (7 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; association; association :name name; name; name :op1 "中国"; name :op2 "音乐家"; name :op3 "协会"; name :op4 "管乐"; name :op5 "学会" ... (13 more)
  you have, the gold does not: empty
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG0 implicit-argument; implicit-argument; 举办-01 :ARG1 show; show; show :name name; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"; 举办-01 :temporal 翌年; 翌年
  you have, the gold does not: 举办-01 :ARG0 person; person; person :name name; name :op1 "于海"; 举办-01 :ARG1 展演; 展演; 展演 :mod 团队; 团队; 团队 :mod 管乐; 管乐; 团队 :mod 非职业; 非职业; 团队 :mod 优秀; 优秀 ... (5 more)
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01; 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 放到-01 :ARG1 精力; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; and; and :op1 推广-01; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance ... (51 more)
  you have, the gold does not: and :op1 放到-00; 放到-00; 放到-00 :aspect process; 放到-00 :ARG0 person; person; person :name name; name; name :op1 "于海"; 放到-00 :ARG1 精力; 精力 :mod 更多; 更多; 放到-00 :ARG2 推广-01; 推广-01 :aspect activity; 举办-01 :aspect habitual ... (20 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 担任-01 :ARG1 and; and; and :op1 执委; 执委; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军" ... (46 more)
  you have, the gold does not: 担任-01 :aspect state; 担任-01 :ARG0 person; person; person :name name; name :op1 "于海"; 担任-01 :ARG1 副; 副 :mod 主任; 副 :mod 资格; 资格; 资格 :mod 评审; 评审; 担任-01 :mod 还; 还; 担任-01 :aspect state ... (31 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG2 教授; 教授 :mod 兼职; 兼职; 教授 :place 大学; 大学 :unit 所; 所; 大学 :example and; and :op1 school; school ... (57 more)
  you have, the gold does not: and :op1 兼职-00; 兼职-00; 兼职-00 :aspect state; 兼职-00 :ARG1 person; person; person :name name; 兼职-00 :ARG2 教授; 教授 :mod 大学; 策划-01 :ARG0 person; 策划-01 :ARG1 and; and :op1 节; 节; 节 :mod 管乐; 管乐 ... (25 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协 :ord ordinal-entity; ordinal-entity :unit 届; 届; 政协 :mod 全国; consecutive :op2 进入-01; 进入-01 :ARG0 individual-person ... (8 more)
  you have, the gold does not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :name name; 委员 :mod 政协; 委员 :mod 全国; 委员 :ord ordinal-entity; and :op2 进入-01; 进入-01 :ARG0 person; 进入-01 :mod 从此; and :op3 连任-01; 连任-01 :aspect performance; 连任-01 :ARG0 person
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :mod 连续; 连续; 后 :op1 当选-01; 当选-01; 当选-01 :ARG0 individual-person; 当选-01 :ARG1 委员 ... (7 more)
  you have, the gold does not: 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 提案-01 :aspect state; 立法-01 :aspect performance; 立法-01 :ARG1 国歌; 提出-01 :location 会议; 会议; 会议 :mod 政协; 会议 :mod 全国; 后 :op1 date-entity
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 表示-01 :ARG1 出现-01; 出现-01; 出现-01 :ARG0 使用-01; 使用-01; 使用-01 :ARG1 国歌; 国歌; 使用-01 :aspect performance; 出现-01 :ARG1 乱象; 乱象 ... (49 more)
  you have, the gold does not: empty
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01; 作出-01 :ARG0 人; 人; 人 :quant 一些; 一些; 作出-01 :ARG1 行为; 行为; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎 ... (29 more)
  you have, the gold does not: empty
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: and :op1 经历-01; 经历-01; 经历-01 :ARG0 国歌; 经历-01 :ARG1 变动; 变动; 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; 经历-01 :aspect performance; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本 ... (22 more)
  you have, the gold does not: and :op1 变动-01; 变动-01; 变动-01 :aspect performance; 变动-01 :ARG1 国歌; 变动-01 :frequency 几次; 几次; 变动-01 :temporal 历史; 历史 :mod 上; 上; and :op2 统一-01; 统一-01; 统一-01 :aspect state; 统一-01 :polarity -; 统一-01 :ARG1 乐谱 ... (7 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: 看到-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 发现-01; 发现-01 :ARG0 音乐家; 音乐家; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位 ... (43 more)
  you have, the gold does not: 看到-01 :aspect performance; 看到-01 :ARG0 person; person; person :name name; 报道-01 :ARG1 新闻; 报道-01 :ARG0 media; media; 报道-01 :ARG1 版本; 引用-01 :mod 曲谱; 引用-01 :mod 国歌; 引用-01 :quant 几十处; 几十处; 看到-01 :temporal date-entity; 表示-01 :ARG0 person ... (16 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 存在-01 :ARG0 意识; 意识 :mod 教育; 教育 :mod 国歌; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 表示-01 :temporal 发表-01; 发表-01 :ARG0 individual-person; 发表-01 :place newspaper; name :op1 "中国" ... (3 more)
  you have, the gold does not: and; and :op1 发表-01; 发表-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 发表-01 :ARG3 newspaper; name :op1 "《"; name :op2 "中国"; name :op3 "艺术"; name :op4 "报"; name :op5 "》"; and :op2 表示-01; 表示-01 :aspect performance ... (7 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02 :ARG0 individual-person; individual-person; individual-person :name name; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01 ... (24 more)
  you have, the gold does not: and :op1 认为-02; 认为-02 :ARG0 person; person; person :name name; 认为-02 :ARG1 国歌; 认为-02 :ARG2 声音; 声音 :mod 第一; 第一; identity-91 :ARG1 声音; 认为-02 :mod 为此; 为此; and :op2 受到-01; 受到-01 :aspect process; 受到-01 :ARG1 国歌 ... (10 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01; 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; and; and :op1 精神; 精神; 精神 :mod 民族; 民族; and :op2 情结 ... (22 more)
  you have, the gold does not: empty
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; 会议; 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op3 "代表"; name :op4 "大会"; name :op5 "常务" ... (22 more)
  you have, the gold does not: 表决-01 :ARG0 organization; organization; organization :name name; name :op1 "第十二届"; name :op2 "全国"; name :op3 "人民"; name :op4 "代表"; name :op5 "大会"; name :op6 "常务"; name :op7 "委员会"; 表决-01 :ARG1 法; 法; 法 :mod 国歌; 国歌 ... (1 more)
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: 写下-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; 中; 中 :op1 国歌; 国歌; exist-91 :ARG2 故事; 故事 ... (35 more)
  you have, the gold does not: and :op1 宣布-01; 通过-01 :ARG1 s35d; and :op2 写下-01; 写下-01 :ARG0 person; person :name name; 写下-01 :mod 也; 也; 写下-01 :quote 写下-01
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01 :ARG0 individual-person; individual-person; individual-person :name name; 呼吁-01 :ARG2 让-02; 让-02; 让-02 :ARG1 孩子; 孩子; 孩子 :quant 更多; 让-02 :ARG2 喜欢-01; 喜欢-01 :ARG0 孩子; 喜欢-01 :aspect state; 让-02 :aspect endeavor; 呼吁-01 :place 会上
  you have, the gold does not: 呼吁-01 :ARG0 person; person; person :name name; 呼吁-01 :ARG1 喜欢-01; 喜欢-01 :aspect process; 喜欢-01 :ARG0 child; child; child :quant 更多; 呼吁-01 :location 会上
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; individual-person; individual-person :name name; 评为-01 :ARG2 award; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届 ... (20 more)
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :aspect performance; 获评-00 :ARG1 person; person; person :name name; 获评-00 :ARG2 award; name :op1 "第四届"; name :op2 "北京"; name :op3 "十大"; name :op4 "杰出"; name :op5 "青年"; 评选-01 :ARG0 周报; 周报 ... (12 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家 ... (4 more)
  you have, the gold does not: 授予-01 :ARG0 organization; organization; organization :name name; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 称号; 称号; 称号 :name name; name; name :op1 "德艺双馨"; name :op2 "的"; name :op3 "名师"; name :op4 "名家"; 授予-01 :ARG2 person ... (4 more)
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: name :op1 "解放军报"; 出版-01 :ARG1 newspaper; 出版-01; 出版-01 :temporal date-entity; 出版-01 :aspect performance; 评价-02 :ARG1 individual-person; individual-person; individual-person :name name; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :place 军中 ... (85 more)
  you have, the gold does not: name :op1 "《"; name :op2 "解放军报"; name :op3 "》"; 评价-02 :ARG1 指挥; 指挥 :mod 军中; 指挥 :mod 第一; 第一; 评价-02 :ARG2 person; person; person :name name; 评价-02 :temporal date-entity; 评价-02 :quote 称-02; 称-02; 称-02 :aspect performance ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)) ... (352 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (考入-01(s1) :before 任-01(s2)); (author :full-affirmative 任-01(s2)); (person(s1) :same-entity person(s2)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (person(s2) :same-entity person(s3)); (person(s3) :same-entity person(s4)); (person(s4) :same-entity person(s5)); (任-01(s2) :before 出生-01(s6)); (person(s5) :same-entity person(s6)); (person(s6) :same-entity person(s7)); (person(s7) :same-entity person(s8)); (出生-01(s6) :before 虚报-00(s9)); (person(s9) :same-entity person(s10)); (person(s10) :same-entity person(s12)); (虚报-00(s9) :before 任-01(s20)); (任-01(s20) :before 当选-01(s26)); (person(s26) :same-entity person(s27)); (当选-01(s26) :before 看到-01(s31)); (看到-01(s31) :before 表决-01(s35)); (person(s33) :same-entity person(s36)); (person(s36) :same-entity person(s37)); (表决-01(s35) :before 获评-00(s38)); (author :full-affirmative 获评-00(s38)); (person(s37) :same-entity person(s38)); (获评-00(s38) :before organization(s39)) ... (3 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG2 人; 人; 人 :place city; city :place province; province; province :name name; name :op1 "山东"; identity-91 :aspect state; and :op2 identity-91 ... (49 more)
  you have, the gold does not: and :op1 毕业-01; 毕业-01 :ARG0 person; person; person :name name; person :place city; and :op1 school; school; school :name name; and :op2 考入-01; 考入-01 :ARG0 person; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: and :op1 任-01; 任-01; 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长 ... (17 more)
  you have, the gold does not: and :op1 担任-01; 担任-01; 担任-01 :ARG0 person; person; person :name name; name :op1 "于海"; 担任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; 担任-01 :place armed-organization ... (12 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; identity-91 :ARG2 and; and; and :op1 委员; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; political-organization :ord and; and ... (47 more)
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG2 委员; 委员 :mod government-organization; identity-91 :mod 也; 也; identity-91 :temporal 同时; 同时; 享受-01 :ARG0 person; government-organization; government-organization :name name
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; 知名-01 :ARG0 individual-person; individual-person; individual-person :name name; have-reason-91 :ARG2 担任-01; 担任-01 :ARG0 individual-person; 担任-01 :ARG1 指挥; 指挥; 指挥 :mod 演奏-01; 指挥 :place 活动; 活动 :topic 庆典; 庆典 :mod 重大; 重大 ... (4 more)
  you have, the gold does not: 知名-01 :ARG1 person; person; person :name name; 知名-01 :reason 担任-01; 担任-01 :ARG0 person; 担任-01 :ARG1 指挥-01; 指挥-01; 指挥-01 :ARG0 person; 指挥-01 :ARG1 演奏-01; 指挥-01 :aspect performance; 担任-01 :place 活动; 活动 :mod 庆典
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 提案-01 :aspect performance; 提出-01 :temporal 后; 后 :op1 当选-01 ... (20 more)
  you have, the gold does not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :mod government-organization; 当选-01 :temporal 后; 后 :op1 date-entity; and :op2 提出-01; 提出-01 :ARG0 person; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01 ... (7 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 出生-01 :ARG0 individual-person; individual-person; individual-person :name name; city :place province; province; province :name name; name :op1 "山东"; 成长-01 :ARG0 出生-01; name; 喜欢-01 :ARG0 individual-person
  you have, the gold does not: 出生-01 :ARG0 person; person; person :name name; 成长-01 :ARG0 person; 喜欢-01 :ARG0 person
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; between :op2 年级 ... (29 more)
  you have, the gold does not: 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 宣传队 :mod 学校; 参加-01 :temporal 小学; 参加-01 :aspect performance; 开始-01 :ARG0 person; 自学-01 :ARG0 person; 自学-01 :ARG1 and; 自学-01 :aspect performance; 演奏-01 :ARG0 person; 演奏-01 :ARG1 片段; 片段 :mod and ... (6 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; 为主-01 :ARG0 and; and :op1 学习-01; 学习-01; 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :ARG1 音乐; 学习-01 :aspect performance; and :op2 了解-02; 了解-02 ... (13 more)
  you have, the gold does not: and :op1 为主-01; 为主-01 :ARG1 摸索-00; 摸索-00; 摸索-00 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 摸索-00 :aspect performance; 为主-01 :temporal 幼年; and :op2 尽显-00; 尽显-00 :ARG1 天赋; 天赋 :possessor person; 尽显-00 :aspect performance
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and :op1 虚报-01; 虚报-01; 虚报-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; 虚报-01 :ARG1 年龄; 虚报-01 :temporal 底; 底; date-entity :part 底 ... (10 more)
  you have, the gold does not: and :op1 虚报-00; 虚报-00; 虚报-00 :ARG0 person; person; person :name name; person :age 13; 虚报-00 :ARG1 年龄; 虚报-00 :temporal date-entity; 虚报-00 :aspect performance; 报名-01 :ARG0 person; 报名-01 :ARG1 参加-01; 参加-01 :ARG0 person; 参加-01 :ARG1 military; military ... (4 more)
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: but-91 :ARG1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 通过-03 :ARG1 and; 通过-03 :mod 全部; 通过-03 :aspect performance; but-91 :ARG2 录取-01; 录取-01 :ARG1 individual-person; 录取-01 :reason 满-02; 满-02; 满-02 :ARG0 年龄 ... (3 more)
  you have, the gold does not: but-91 :ARG1 录取-01; 录取-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 录取-01 :reason 满足-01; 满足-01; 满足-01 :ARG0 person; 满足-01 :ARG1 要求; 要求 :mod 年龄; 满足-01 :polarity -; 满足-01 :aspect state; but-91 :ARG2 通过-01; 通过-01 ... (3 more)
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01
  you have, the gold does not: and :op1 招生-01; 招生-01 :goal province; 招生-01 :temporal date-interval; date-interval; date-interval :op1 date-entity
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 接到-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01 ... (23 more)
  you have, the gold does not: but-91; but-91 :ARG1 接到-01; 接到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接到-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG2 person; 通知-01 :ARG1 体检-00; 体检-00; 体检-00 :ARG1 person; 体检-00 :mod 再次; 体检-00 :aspect process ... (24 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; temporal-quantity; temporal-quantity :quant 15; temporal-quantity :unit 岁; 岁 ... (16 more)
  you have, the gold does not: and :op1 通过-01; 通过-01; 通过-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; person :age 15; 通过-01 :ARG1 体检-00; 体检-00; 通过-01 :mod 顺利; 通过-01 :temporal 后来; 后来; 通过-01 :temporal 当时; 通过-01 :aspect performance ... (4 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :ARG0 individual-person; individual-person; individual-person :name name; 学习-01 :aspect process; 开始-01 :aspect activity
  you have, the gold does not: 开始-01 :ARG0 person; person; person :name name; 学习-01 :ARG0 person; 学习-01 :mod 正式; 正式; 学习-01 :aspect performance; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 离开-01 :ARG0 individual-person; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接触-01 :ARG1 乐器; 接触-01 :polarity -; 接触-01 :mod 完全; 完全; 接触-01 :temporal 之前; 离开-01 :ARG0 person; 接触-01 :aspect performance
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: 分配-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 分配-01 :ARG2 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 person; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect process; 进入-01 :ARG0 person; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name ... (1 more)
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; name; name :op1 "解放军"; name :op2 "军乐团"; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员 ... (47 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 利用-01; 利用-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 时间 :mod 休息; 休息; and :op2 练习-01; 练习-01 :ARG0 person; 练习-01 :manner 偷偷; 偷偷; 练习-01 :aspect activity; and :op3 学习-01 ... (15 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :ARG1 and; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 掌握-01 :instrument and; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive; consecutive :op1 脱颖而出-01; 脱颖而出-01 :ARG0 individual-person; individual-person; individual-person :name name; 脱颖而出-01 :ARG1 考核; 考核 :temporal 之后; consecutive :op2 进入-01; 进入-01 :ARG0 individual-person; 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 学习-01 :aspect process; 阶段 :mod 正规 ... (1 more)
  you have, the gold does not: and; and :op1 脱颖而出-01; 脱颖而出-01 :ARG0 person; person; person :name name; 脱颖而出-01 :temporal 考核; 考核 :mod 之后; and :op2 进入-01; 进入-01 :ARG0 person; 阶段 :mod 学习-01; 学习-01 :ARG0 person; 学习-01 :ARG1 院校; 院校 :mod and; and ... (5 more)
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; 任-01; 任-01 :ARG0 individual-person; individual-person; individual-person :name name; 任-01 :ARG1 and; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队 ... (21 more)
  you have, the gold does not: and :op1 担任-01; 担任-01 :ARG0 person; person; person :name name; 担任-01 :ARG1 and; and; 队长 :mod 乐队; 担任-01 :place armed-organization; 担任-01 :mod 先后; 担任-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity; 担任-01 :aspect performance ... (10 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; 自办-01 :temporal date-entity; 自办-01 :aspect performance; consecutive :op2 推举-01; 推举-01 :ARG1 implicit-argument; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 举办-01; 举办-01; 举办-01 :ARG0 person; person; person :name name; name :op1 "于海"; 举办-01 :ARG1 association; name; 举办-01 :temporal date-entity; 举办-01 :aspect performance; and :op2 推举-01; 推举-01 :ARG1 person; 主席 :ord ordinal-entity ... (2 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG0 implicit-argument; implicit-argument; 举办-01 :ARG1 show; show; show :name name; name :op1 "中国"; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: 举办-01 :ARG1 event; event; event :name name; name :op1 "“"; name :op2 "中国"; name :op3 "首届"; name :op4 "非职业"; name :op5 "优秀"; name :op6 "管乐"; name :op7 "团队"; name :op8 "展演"; name :op9 "”"
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01; 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 放到-01 :ARG1 精力; 精力; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; and :op2 普及-01 ... (31 more)
  you have, the gold does not: 推广-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 推广-01 :temporal 后; 推广-01 :aspect process; 举办-01 :ARG0 person; 讲座 :mod 普及; 普及; 讲座 :mod 音乐; 举办-01 :mod 先后; 带队-01 :ARG0 person; 带队-01 :ARG1 团队; 团队 ... (12 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 担任-01 :ARG1 and; and; and :op1 执委; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op2 "艺术" ... (49 more)
  you have, the gold does not: 担任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 担任-01 :ARG1 执委; 担任-01 :mod 还; 还; 担任-01 :aspect state; 担任-01 :ARG0 person; 评委 :mod 比赛; 担任-01 :aspect state; 赴-01 :ARG0 person; 赴-01 :aspect habitual; 聘-01 :ARG0 government-organization ... (4 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: identity-91 :ARG1 individual-person; individual-person; individual-person :name name; 教授 :place 大学; 大学; 大学 :unit 所; 所; 大学 :example and; and; and :op1 school; school; school :name name; name; name :op1 "北京" ... (51 more)
  you have, the gold does not: identity-91 :ARG1 person; person; person :name name; identity-91 :mod 此外; 此外; identity-91 :mod 也; 也; 策划-01 :ARG0 person; 担任-01 :ARG0 person; 担任-01 :aspect performance
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11 ... (12 more)
  you have, the gold does not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :name name; 委员 :mod government-organization; government-organization; government-organization :name name; name; name :op1 "全国"; name :op2 "政协"; and :op2 进入-01; 进入-01 :ARG0 person; 进入-01 :mod 从此 ... (7 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 提案-01 :aspect performance; 提出-01 :mod 连续; 连续; 提出-01 :temporal 后; 后 :op1 当选-01 ... (8 more)
  you have, the gold does not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :mod government-organization; government-organization; government-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 当选-01 :temporal 后; 后 :op1 date-entity ... (9 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 出现-01 :ARG0 使用-01; 使用-01; 使用-01 :ARG1 国歌; 国歌; 使用-01 :aspect performance; 乱象 :quant 一些; 乱象 :example and; and; and :op1 改变-01; 改变-01 ... (42 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 乱象 :mod 一些; 出现-01 :temporal 来; 来; 来 :op1 近年; 近年; 出现-01 :quote 表示-01; 出现-01 :aspect performance
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01 :ARG0 人; 人; 人 :quant 一些; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至; 甚至 ... (16 more)
  you have, the gold does not: and :op1 作出-01; 作出-01 :ARG0 person; person; person :quant 一些; 行为 :mod 不尊重; 不尊重; and :op2 篡改-01; 篡改-01 :ARG0 person; person; person :quant 一些; 篡改-01 :end-state 歌; 歌 :mod 二奶
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 变动 :unit 次; 次; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; and :op3 exist-91; exist-91; exist-91 :ARG1 方面; 方面; 方面 :example and ... (15 more)
  you have, the gold does not: and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state; and :op3 统一-01; 统一-01; 统一-01 :ARG1 标准; 统一-01 :polarity -; 统一-01 :aspect state
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and :op1 看到-01; 看到-01; 看到-01 :ARG0 individual-person; individual-person; individual-person :name name; 看到-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位 ... (58 more)
  you have, the gold does not: and :op1 看-02; 看-02; 看-02 :ARG0 person; person; person :name name; 看-02 :ARG1 发现-01; 发现-01 :ARG1 新闻; 发现-01 :aspect performance; 看-02 :temporal date-entity; 看-02 :aspect performance; 表示-01 :ARG0 person; 表示-01 :ARG1 应该-01; 应该-01; 应该-01 :ARG1 现象 ... (4 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 存在-01 :temporal 当时; 当时; 存在-01 :aspect state ... (5 more)
  you have, the gold does not: and; and :op1 发表-01; 发表-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; name :op1 "《"; name :op2 "中国"; name :op3 "艺术"; name :op4 "报"; name :op5 "》"; and :op2 表示-01; 表示-01 :ARG0 person; 表示-01 :ARG1 exist-91 ... (7 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; individual-person; individual-person :name name; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01 ... (29 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :ARG0 person; person; person :name name; 认为-01 :ARG1 identity-91; 声音 :mod 第一; 第一; 认为-01 :aspect performance; and :op2 必须-01; 必须-01 :ARG1 立法-01; 立法-01 :ARG1 法律; 国歌; 立法-01 :aspect process ... (1 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; and :op1 精神; 精神; 精神 :mod 民族; 民族; and :op2 情结; 情结; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国 ... (13 more)
  you have, the gold does not: 希望-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 反映-02 :ARG0 立法-01; 立法-01 :ARG1 法律; 法律; and :op1 民族精神; 民族精神; and :op2 爱国主义情结; 爱国主义情结; and :op3 中国故事; 中国故事
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01; 表决-01 :ARG0 会议; 会议; 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name :op5 "常务"; name :op6 "委员会"; political-organization :ord ordinal-entity ... (14 more)
  you have, the gold does not: 通过-01 :ARG0 government-organization; government-organization; government-organization :name name; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: 写下-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; 中; 中 :op1 国歌; 国歌; exist-91 :ARG2 故事 ... (32 more)
  you have, the gold does not: 写下-01 :ARG0 person; person :name name; 通过-01 :ARG1 law; law; law :name name; name :op1 "国歌"; name :op2 "法"; 写下-01 :mod 也; 也
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01 :ARG0 individual-person; individual-person; individual-person :name name; 让-02 :aspect endeavor; 呼吁-01 :place 会上
  you have, the gold does not: 呼吁-01 :ARG0 person; person; person :name name; 让-02 :aspect process; 呼吁-01 :mod 另外; 另外; 呼吁-01 :temporal 会上
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; individual-person; individual-person :name name; 评为-01 :ARG2 award; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届 ... (19 more)
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :ARG1 person; person; person :name name; 获评-00 :ARG2 award; name :op1 "“"; name :op2 "第四届"; name :op3 "北京"; name :op4 "十大"; name :op5 "杰出"; name :op6 "青年"; name :op7 "”"; 获评-00 :temporal date-entity ... (9 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; and; and :op1 名师; and :op2 名家; 名家 :mod 德艺双馨; 授予-01 :ARG2 implicit-argument; implicit-argument
  you have, the gold does not: 授予-01 :ARG0 military; military; military :name name; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 名师; 名师 :mod 名家; 授予-01 :ARG2 person; person; person :name name; name; name :op1 "于海"
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; name :op1 "解放军报"; 评价-02 :ARG1 individual-person; individual-person; individual-person :name name; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 指挥 :ord ordinal-entity ... (84 more)
  you have, the gold does not: and :op1 出版-01; name :op1 "《"; name :op2 "解放军报"; name :op3 "》"; and :op2 评价-02; 评价-02 :ARG1 指挥; 指挥 :mod 军中; 评价-02 :ARG2 person; person; person :name name; and :op3 称-02; 称-02; 称-02 :ARG0 newspaper; 称-02 :ARG1 动作 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)) ... (257 more)
  you have, the gold does not: (document-creation-time :before 毕业-01(s1)); (毕业-01(s1) :after 考入-01(s1)); (document-creation-time :overlap 担任-01(s2)); (考入-01(s1) :after 担任-01(s2)); (担任-01(s2) :after 担任-01(s2)); (author :full-affirmative 担任-01(s2)); (author :full-affirmative 担任-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :overlap 享受-01(s3)); (author :full-affirmative identity-91(s3)); (person(s2) :same-entity person(s3)); (author :full-affirmative 指挥-01(s4)); (person(s3) :same-entity person(s4)); (person(s4) :same-entity person(s5)); (担任-01(s2) :after 出生-01(s6)); (person(s5) :same-entity person(s6)); (成长-01(s6) :after 参加-01(s7)); (参加-01(s7) :after 开始-01(s7)); (开始-01(s7) :after 自学-01(s7)); (自学-01(s7) :after 演奏-01(s7)); (person(s6) :same-entity person(s7)); (author :full-affirmative 摸索-00(s8)); (person(s7) :same-entity person(s8)); (演奏-01(s7) :after 虚报-00(s9)); (虚报-00(s9) :after 报名-01(s9)); (报名-01(s9) :after 参加-01(s9)); (author :full-affirmative 虚报-00(s9)); (person(s8) :same-entity person(s9)) ... (126 more)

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
