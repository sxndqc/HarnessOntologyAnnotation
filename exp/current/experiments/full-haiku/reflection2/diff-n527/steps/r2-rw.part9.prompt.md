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

- READ FIRST: most points are lost to structure, not to labels. In the last three practice documents, more than half of every graph was scored "None" because nodes had no variable.
  - Write exactly ONE rooted graph per sentence. An extra root is lost, along with everything inside it.
  - EVERY node needs a variable, and so does THE ROOT. In the newspaper document, both runs again wrote roots such as `(and`, `(but-91`, `(have-reason-91`, `(identity-91`, `(引用-01` or `(拥有-01` with no variable. They also wrote children such as `:mod (超市)`, `(country :name …)`, `(newspaper :name …)` and `(date-entity :year 2007)` with no variable. Every one of those nodes became "None", and every edge into or out of it was lost.
  - The gold numbers the nodes of sentence N in the order they are written: sNx, sNx2, sNx3 … Do the same. Write one node per line, indented. After each sentence, check that every `(` is followed by `variable / concept`.
  - Write the variable, a space, `/`, a space, then the concept. Seen and wrong: `(s3identity-91`, `(s35x回顾01`. Each became a new, wrong concept.
  - This also applies to `name` nodes, every :mod / :unit / :quant / :temporal / :place child, every `and`, every date-entity, quantity and ordinal-entity, every `:op1` child of 后 / 内 / 起 / 上 / 中 / 期间, and every classifier.
  - The examples in these notes leave out variables for brevity. You must still add them.
  - Long documents (50 or more sentences): keep each graph simple rather than leaving it unfinished. A small graph whose nodes all have variables scores far better than a rich graph without them.
  - Write only the graphs and the document-level block.
    - Never write a sentence about your work before, between or after graphs. Both runs opened with a paragraph again.
    - Never write drafts, placeholders, `...`, `?` (seen: `:ARG1-of?`, `:poss?`, `看起来-00?`), stray commas, empty roles, or invented concepts (`name-of`, `tv-program`, `sold`, `organization-NASA`).
  - Never write `:modal-strength` inside a graph.
  - Never write a string or a bare number as a node. Never write a role with no child. Never put two words in one node: `(撒旦魔 狰狞)` and `(2002 年 十大 假)` are wrong.
  - Never use a variable before it is defined or that is not defined. Never reuse a variable from another sentence. Document-level triples must use the exact variables of the graphs.
  - Within a sentence, a participant mentioned again (a person, 其 / 自己 / 他, a newspaper) is ONE node re-used by its variable.
  - Never invent relations.
    - Seen and wrong: `:location`, `:poss`, `:domain`, `:destination`, `:source` for 从, `:end-state`, `:only`, `:nationality`, `:op` on a noun, `:coord`, `:ability`, `:week`, `:ref`, `:coref` inside a graph, `:time-after`, `:same-event-as`, `:mod-also`, `:quote-of`, `:quant-group`, `:condition-of`, `:coref-note`.
    - Use :place for locations, :goal for destinations and :possessor for possessors.
  - Join the clauses under one root: `and`, `consecutive`, `but-91`, `have-cause-91`, `have-reason-91`, `have-purpose-91`, `have-temporal-91`, `have-condition-91`, or a role such as :cause or :temporal.
  - When one line holds two sentences (two `。`), the gold wrote `(s1m / and :snt1 (…) :snt2 (…))`, not multi-sentence.
- Tokens:
  - Use the Chinese words exactly as written, one node per token. A token is everything between two spaces.
  - Never split a token.
    - Seen and wrong: 本季 → (季 :mod 本); 各季 → 季 + 各; 每队 → (队 :quant 每); 优胜者 → (者 :ARG0-of 胜出-01); 时装周; 生死战; 贞孝节烈; 节孝祠; 各地; 明清.
    - Kept whole in the gold: 此前, 婚后, 次年, 当时, 后来, 首任, 本季, 每队, 每位, 十强, 四强, 优胜者, 时装周, 时尚之都, 生死战, 节目组, 创业金, 墙上, 卫星云图, 轩然大波, 天文学家, 第一夫人, 黑暗中, 荒诞不经, 博君一笑, 篇幅, 表面上.
  - Never merge separate tokens: 武装 人员 → (人员 :mod (武装-01)).
  - Never translate a word into English, and never replace it with another word.
    - Seen and wrong: 多 → 很多; 许多 → 很多; 此前 → 之前; 致使 → 导致-01; 优胜 → 胜出-01; 母 → 母公司.
  - The gold splits these tokens:
    - Nouns: 此后 → :temporal (后 :op1 此); 关键词 → (词 :mod 关键); 资料馆 → (馆 :topic 资料); 子公司 → (公司 :mod 子); 工程兵 → (兵 :topic 工程).
    - Predicates: 反恐 → (反-01 :ARG1 恐); 试衣 → (试-01 :ARG1 衣); 最富 → have-degree-91 :ARG2 (富-01 :ARG1 创意) :ARG3 最.
    - 发行量 → (量 :quant-of (发行-01 :ARG1 paper) :ARG1-of (have-quant-91 :ARG2 1200000 :unit 份)).
    - 豁免权 → (权 :mod (豁免-01 :ARG1 (淘汰-01 …))).
  - Agent nouns are 者 or 人 plus a predicate:
    - 好事者 → (者 :ARG0-of 好事-00); 读者 → (者 :ARG0-of 读-01); 受害者 → (者 :ARG1-of 受害-01); 看守人 → (人 :ARG0-of (看守-01 :ARG1 博物馆)); 操作者 → (者 :ARG0-of 操作-01).
    - 创始人 → (人 :ARG0-of 创始-00), as ARG3 of have-org-role-91.
    - Lexicalized agent nouns stay whole: 优胜者.
  - Verb tokens with no PropBank entry are split into PropBank verbs: 有别于 → 有别-01; 分为 → 分-01; 启播 → (启-01 :ARG1 播-01); 获评 为 → 评为-01.
  - Tokens that have their own sense are kept whole: 迁至-01, 购自-01, 调往-01, 自办-01, 无意-01, 来自-01, 设有-01, 称为-01, 写道-01, 现任-01, 不再-01, 用作-01, 改为-01, 贴到-01, 送进-01, 看成-01, 写成-01, 算是-01, 拍到-01, 得知-01, 发回-01, 纯属-01, 吓坏-01.
  - Look up every predicate. Prefer -01 and the whole token, and never write -00 when PropBank has the token. Never write 是-01, 但-00 or 有-01 for existence.
  - 有 senses:
    - X 与 Y 有 关系 → (有-03 :ARG0 (and X Y) :ARG1 (关系 :mod 暧昧)).
    - 有 能力 → (有-06 :ARG0 x :ARG1 能力).
    - 有 这么 一回事 → (有-04 :ARG1 (事 :mod 这么 :quant 1 :unit 回)).
  - Other senses:
    - 看起来 → 看-05 (ARG0 the thing that looks so). 把 X 当 Y 看 → 看-10 (:ARG1 X :ARG2 Y). 看 a photo → 看-02.
    - 必须 → 必须-01 (a node, like 须). 被 指 → 指-02 (:ARG1 the claim). 所言 → 言-02 (:ARG0 the speaker, :ARG1 the content).
    - 称 → 称-02. 要求 → 要求-03. 认为 → 认为-01 or 认为-02.
  - Senses seen in earlier gold: 希望-01, 了解-02, 摸索-02, 反映-02, 追溯-02, 指导-02, 协助-02, 进行-04. 继续 V → (继续-01 :ARG1 V). 开始 V → (开始-01 :ARG1 V).
  - Negated words: 不同 → 不同-01. 达不到 → (达-01 :polarity -). 不信任 → (信任-01 :polarity -). 不 符合 → (符合-01 :polarity -).
  - Kinship, occupation and role nouns stay plain nouns, never -00: 记者, 编辑, 主席, 委员, 评审, 主持人, 顾问, 总监, 科学家, 院士, 会长.
  - A heading or title line ("争议 ：") is a plain noun with no sense and no aspect.
- Names:
  - Use one `:opN` per token, as written. 《 》 are ops of newspaper names in this corpus: 《 世界 新闻 周报 》 → (newspaper :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"). The same holds for 《 大纪元 时报 》. Without the brackets, use only the words.
  - A token containing · is ONE op (海蒂·克隆). A separate · token is its own op: 格内洛索 · 波普 → "格内洛索" "·" "波普".
  - Quoted headlines 「 … 」 are publication names with every token as an op, the brackets included: (publication :op1 "「" :op2 "苏联" :op3 "复制" :op4 "一万个" :op5 "希特勒" :op6 "」" :quant 1 :unit 篇).
  - An abbreviation in brackets is not part of the name: X （ CRTC ） → (X :ARG1-of (identity-91 :ARG2 (organization "CRTC"))).
  - Types:
    - Newspapers, news websites and TV stations cited as sources → newspaper: 新华网, 凤凰网, 环球网, 新浪网, 新唐人 电视, 中央 电视台 网站.
    - TV programs → show or broadcast-program. Companies, stores and brands → company. Competition teams → organization.
    - NASA → government-organization. 美国 空军, 美军, 解放军 → armed-organization. 纳粹, 民主党 → political-party. 科学院, 学会 → academic-organization.
    - 地球, 火星, 月球 → planet. 白宫, 参议院 (the place) → building. 夏威夷 → state. 前 苏联 → (country-region "前" "苏联"). 犹太人 → (人 :mod (ethnic-group "犹太")). 艾滋 → disease. 哈伯 望远镜 → product.
    - Countries: 美国, 中国, 日本. city: 纽约, 香港, 巴格达. country-region: 台湾. continent: 欧洲.
  - A nationality or origin before a noun is :place, not :mod: 美国 小报 → (小报 :place (country "美国")); 法国 科学家 → (科学家 :place country).
  - Apposition (超级 名模 X, 母公司 美国 媒体 公司) → (named-entity :ARG1-of (identity-91 :ARG2 (公司 :mod 母))).
  - Titles: 前 美国 总统 柯林顿 → (person :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod 前))). 教宗, 会长, 院士 and 编辑 of 该刊 work the same way. Write have-org-role-91 as the gold does, not -92. 第一夫人 → have-rel-role-91 :ARG3.
  - Biographies: the opening list of appositions is an `and` of identity-91s. A dropped subject → (implicit-argument), linked by coref.
- Units and numbers:
  - Units are Chinese words, and classifiers are never dropped: 一份 小报 → (小报 :quant 1 :unit 份); 一张 照片 → :quant 1 :unit 张; 16 位 设计师 → :quant 16 :unit 位.
  - Numbers:
    - Digits → a number. 120 万 → 1200000. 8 万 3 千份 → 83000 :unit 份. 五万美元 → (monetary-quantity :quant 50000 :unit 美元).
    - 数百篇 → :quant (数 :op1 100) :unit 篇. 100% → (percentage-entity :value 100). 半颗 地球 → :quant 0.5 :unit 颗. 三到 四个 → (or :op1 3 :op2 4).
  - Budgets: X 美元 的 预算 → (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity …))). 价值 X 的 N → (N :ARG0-of (价值-01 :ARG1 …)).
  - Ordinals:
    - 第 2 次 机会 → (机会 :ord (ordinal-entity :value 2 :unit 次)).
    - 第十一届 → (ordinal-entity :value 11 :unit 届).
  - Bounds: 逾 N → (逾-01 :ARG1 …); 约 100 → :quant (约 :op1 100).
- Dates and times:
  - Date parts are nodes with variables: :weekday (星期六), :dayperiod (下午).
  - Decades: 1980 年代 → (date-entity :era 1980). 20 世纪 30 年代 → (date-entity :decade 30 :century 20).
  - 至 2007 年 → :temporal (date-entity :year 2007) directly. 直到 2012 年 → :temporal (直到 :op1 date). 2004 年 开始 → :temporal (开始 :op1 date). 2004 年 以前 → :temporal (以前 :op1 date).
  - Relative times: N 年前 → :temporal (前 :op1 (temporal-quantity :quant 16 :unit 年)). 在 四个月内 → :range (内 :op1 …). 美国 历史 上 → :temporal (上 :op1 (历史 :place country)).
  - In X 时 with an event X → :temporal X directly. 在 X 的 同时 ，Y → (have-temporal-91 :ARG1 Y :ARG2 X).
  - A named event as a time: 2000 年 总统大选 时 → :temporal (event "2000" "年" "总统大选").
- Frequent predicates and constructions:
  - Modal verbs that are words become nodes, aspect state, with the subject re-used inside:
    - 须 / 必须 → (必须-01 :ARG0 event).
    - 可 算是 → 算是-01, plus neutral-affirmative.
    - 会 ("will") is not a node.
  - Reporting and citing:
    - X 引用 报导 ，content → (引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 content)), or a consecutive / and of 引用-01 and 报导-01.
    - Every event in the content carries `:quote <variable of the reporting event>` inside the graph. This includes the content of 指, 称, 表示 and 宣称.
    - The content events are full nodes: who did what, where. Do not reduce them to a noun.
  - Headings and claims:
    - X 以 Y 而 闻名 → (闻名-01 :ARG1 X :reason Y).
    - X 以 Y 为 目的 → (identity-91 :ARG1 (目的 :purpose-of X) :ARG2 Y).
    - X 都是 真实 的 → (have-mod-91 :ARG1 X :ARG2 真实 :mod 都).
    - 该文 的 标题 为 X → (identity-91 :ARG1 (标题 :part-of 文) :ARG2 X).
  - 属 自己 的 节目 → (节目 :ARG0-of (属-02 :ARG1 owner)).
  - Media and place nouns: 电视 节目 → :medium 电视. 中文 媒体 → :medium 中文. 网络 谣言 → :place 网络.
  - Earlier patterns:
    - 以 X 为 灵感 → 为-02. 以 X 作为 Y → 作为-01. 有关 X 的 N → (N :ARG0-of (有关-01 :ARG2 X)).
    - 为 person 设计 → :affectee. 联同 X → :companion. 由 X 提供 的 Y → (Y :ARG1-of (提供-01 :ARG0 X)).
  - Victims of 罹难-01, 受伤-01, 死亡-01 → :ARG1. Victims of 身亡-01 → :ARG0.
  - Passive 被 / 遭 / 受 / 获 / 为…所 is never a node.
  - 请 + imperative inside a quote → no 请 node; put `:mode imperative` on the event.
- Adverbs become nodes:
  - :mod nodes: 也, 亦, 还, 又, 并, 都, 却, 已, 已经, 仍, 仍然, 依然, 只, 只有 (on the noun), 甚至, 竟然, 据传, 其中, 不仅, 结果, 特别.
  - :manner nodes: 亲自, 一同, 纷纷, 秘密, 特意, 严格, 充分, 公开, 意外, 神秘.
  - :temporal nodes: 曾 / 曾经, 目前, 同时, 暂时, 即将, 事先, 早前, 最后, 随后.
  - :duration: 短暂.
  - :frequency: 经常, 有时, 重复, 多次, 每天.
  - 此外 / 另外 opening a sentence with no 除 clause → no node.
- Degree:
  - 很 / 非常 / 十分 / 甚 → `:degree intensifier`.
  - 最 + adjective → have-degree-91 :ARG3 最. The gold wrote (著名-01 :ARG2-of (have-degree-91 :ARG3 最)) when the adjective is the predicate.
  - 太 饿 → (饿-01 :ARG2-of (have-degree-91 :ARG3 太)).
  - 十大 X 之一 → (thing :ARG1-of (include-91 :ARG2 (X :quant 10 …))).
- Copulas: 是 / 为 / 即 between two nouns → identity-91. A list of predicates → one identity-91 per item, joined by and.
- Discourse connectives:
  - Contrast:
    - 虽然 X ，不过 / 但 Y → (but-91 :ARG1 X :ARG2 Y): the 虽然 clause first.
    - X ，但 Y → but-91 :ARG1 X :ARG2 Y.
    - 尽管 X ，Y 仍 → in this document, (but-91 :ARG1 Y :ARG2 X). Earlier documents used :concession.
    - 而是 → and-but.
    - 不过 / 然而 opening a sentence with no first clause in it: the gold sometimes wrote but-91 around the single clause (s47). Never put an implicit-argument in it.
  - Cause and purpose:
    - 由于 + noun → :reason noun.
    - Clause-level 因为 X ，Y, 因 X 而 Y, X ，因此 Y, X ，因而 Y → (have-reason-91 :ARG1 Y :ARG2 X).
    - 因为 X ，为 Z ，于是 Y → (have-reason-91 :ARG1 (have-purpose-91 :ARG1 Y :ARG2 Z) :ARG2 X).
    - Purpose: 为 / 为了 / 以 + verb → :purpose (or have-purpose-91 at clause level).
  - Sequence: X ，结果 Y or X ，后来 Y → consecutive. X ，以致于 Y → have-reason-91.
  - 除了 X 外 → subtract-91. 如 + a whole sentence (an example) → (have-example-91 :ARG1 implicit-predicate :ARG2 event).
  - Examples: X 、 Y 等 N → (N :example (and … :opN 等)).
  - 并 / 、 / 和 / 与 / 及 / 而 joining clauses → and. 或 → or.
  - Questions: 是否 → truth-value. 谁 / 什么 → umr-unknown.
- Negation: 不 / 没 / 未 / 非 / 无 / 从不 → `:polarity -` on the event, plus (author :full-negative e).
- Demonstratives and pronouns:
  - 该 / 此 / 这 / 这些 → :mod on the noun (该刊 → (刊 :mod 该), 该文 → (文 :mod 该)).
  - 他们, when it stands for a newspaper → (person :refer-person 3rd :refer-number plural). 它 → (thing :refer-person 3rd :refer-number singular). 他 / 她 → individual-person, 3rd, singular.
  - 科学家 们 → (科学家 :refer-number plural).
- Aspect:
  - Events that happened → performance.
  - Recurring publishing, reporting and selling (发行, 报导 as a practice, 综合, 读) → habitual.
  - Ongoing → activity (继续-01, 引用 as ongoing).
  - Unrealized goals and purposes → process (as the purpose of 为 / 以, or a story's 复制, 查证, 解释).
  - Always state: identity-91, have-91, have-mod-91, exist-91, have-org-role-91, 必须-01 / 须-01, 算是-01, 属-02, 有-03 / 有-04 / 有-06, adjectives, 认为, 坚称, 显示, and holding a post.
- Modal triples:
  - Write (root :modal author) once.
  - Then write (author :full-affirmative e) for every event and (author :full-negative e) for every event with :polarity -.
  - e must be the variable of a defined EVENT node. Never write a triple for a noun, a name, `and` or but-91.
  - 可 / 可以 / 能 / 可能 → neutral-affirmative on the event.
  - Under 须 / 必须: full-affirmative on the modal itself, and (必须 :unspecified e) for the events under it.
  - Reported content (tabloid stories, 据传, 称, 指, 声称): (author :full-affirmative reporting-event), (author :full-affirmative source-entity), then (source-entity :partial-affirmative content-event). Use partial-affirmative also for author-level hedged claims.
- Temporal triples:
  - Give each sentence ONE link to document-creation-time, from its main event: (document-creation-time :before main) for past narration.
    - Use :depends-on for a present state (目前 停刊, 被 称为).
    - With a date: (document-creation-time :before date) and (date :overlap e).
  - Chain every other event to an event of its own sentence: (main :overlap e), (main :before e), (main :after e).
  - Never chain one sentence's event to another sentence's event. Never link an event to itself or to a non-event.
- Coreference:
  - Link repeated mentions of the document's main entities as a CHAIN, each to its previous mention: (s1n :same-entity s2x2), (s2x2 :same-entity s3x2), ….
    - Do not link every mention to the first one: run 2 did, and the triples did not match.
    - Include pronouns (他们, 它) and 该刊 / 该 周报 / 周报.
  - Use :same-event for a repeated event (the same 拍 photo story told twice), and :subset-of for a member of a group.
  - Both ends must be defined entity or event nodes, never a name node. Never link a node to itself.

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

# ::snt 1
# sentence level graph:
(and :op1 (s1i / identity-91
        :ARG1 (s1e / 集 :ord (ordinal-entity :value 5)
            :mod (s1t / show :name (n1t / name :op1 "《" :op2 "戴" :op3 "立克" :op4 "的" :op5 "进化" :op6 "》"))
            :part-of (s1se / 系列 :quant 3
                :part-of (s1sh / show :name (n1s / name :op1 "《" :op2 "异世" :op3 "奇人" :op4 "》"))))
        :ARG2 (s1tv / 电视剧 :mod (科幻) :mod (s1c / country :name (n1c / name :op1 "英国")))
        :aspect state)
    :op2 (s1b / 播放-01
        :ARG1 s1e
        :place (s1ch / company :name (n1ch / name :op1 "BBC" :op2 "One"))
        :temporal (s1d / date-entity :year 2007 :month 4 :day 28)
        :aspect performance))

# ::snt 2
# sentence level graph:
(subtract-91
    :ARG1 (s2h / have-91
        :ARG1 (s2g / individual-person :name (n2g / name :op1 "格拉斯")
            :ARG0-of (s2a / 演-01 :ARG1 (s2dl / 人 :mod (戴立克))))
        :ARG2 (s2f / 戏份 :ARG1-of (s2r / 重-01 :ARG1 s2f :degree intensifier))
        :mod (也)
        :aspect state)
    :ARG2 (and :op1 (s2x / 饰演-01 :ARG0 (s2t / individual-person :name (n2t / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
            :ARG1 (s2dr / 博士)
            :aspect state)
        :op2 (s2y / 扮演-01 :ARG0 (s2f2 / individual-person :name (n2f / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
            :ARG1 (s2m / individual-person :name (n2m / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
            :aspect state)))

# ::snt 3
# sentence level graph:
(and :op1 (s3j / 继承-01
        :ARG0 (s3e / 集 :mod (s3d / thing :refer-number singular :refer-person 3rd))
        :ARG1 (s3s / show :name (n3s / name :op1 "《" :op2 "戴" :op3 "立克" :op4 "在" :op5 "曼哈顿" :op6 "》"))
        :aspect performance)
    :op2 (s3k / 讲述-01
        :ARG0 s3e
        :ARG1 (s3t / 试图-01
            :ARG0 (s3dl / 戴立克)
            :ARG1 (s3c / 改造-01
                :ARG0 s3dl
                :ARG1 (s3p / 人类 :quant (所有))
                :ARG2 (s3tl / 同类 :possessor s3dl)
                :instrument (s3b / building :name (n3b / name :op1 "帝国" :op2 "大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s3z / 阻止-01
        :ARG0 (s3ch / individual-person :name (n3c / name :op1 "众人"))
        :ARG1 (s3y / 阴谋 :possessor s3dl)
        :mod (成功)
        :place (下 :op1 (s3hz / 合作-01 :ARG0 (and :op1 (s3bs / individual-person :name (n3bs / name :op1 "博士")) :op2 (s3ql / individual-person :name (n3ql / name :op1 "琼斯")))))
        :aspect performance))

# ::snt 4
# sentence level graph:
(and :op1 (s4i / 吸引-01
        :ARG0 (s4e / 集 :mod (s4d / thing :refer-number singular :refer-person 3rd))
        :ARG1 (s4p / 人 :quant 6970000 :ARG0-of (s4w / 观看-01 :ARG1 s4e))
        :mod (最终)
        :aspect performance)
    :op2 (s4v / 评价-01
        :ARG1 s4e
        :ARG2 (s4b / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5p / 提到-01
    :ARG0 (s5c / 集 :mod (s5s / 上))
    :ARG1 (s5g / 到-01
        :ARG0 (s5a / and :op1 (s5bs / individual-person :name (n5bs / name :op1 "博士"))
            :op2 (s5qs / individual-person :name (n5qs / name :op1 "琼斯")))
        :goal (s5n / city :name (n5n / name :op1 "纽约") :temporal (s5y / date-entity :year 1930))
        :purpose (s5w / 见证-01
            :ARG0 s5a
            :ARG1 (s5f / 落成-01
                :ARG1 (s5b / building :name (n5b / name :op1 "帝国" :op2 "大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(but-91
    :ARG1 (implicit-predicate)
    :ARG2 (s6o / 出现-01
        :ARG0 (s6pk / park :name (n6pk / name :op1 "中央" :op2 "公园"))
        :ARG1 (s6p / 人口 :mod (失踪) :quant (很多))
        :aspect performance))

# ::snt 7
# sentence level graph:
(and :op1 (s7f / 发现-01
        :ARG0 (s7d / individual-person :name (n7d / name :op1 "博士"))
        :ARG1 (s7l / 余下-01
            :ARG1 (s7p / 人 :quant 4 :refer-person 3rd :refer-number plural :mod (戴立克))
            :temporal (后 :op1 (s7b / show :name (n7b / name :op1 "《" :op2 "背水" :op3 "一战" :op4 "》")))
            :aspect state)
        :temporal (后 :op1 (s7c / 查明-01 :aspect performance))
        :aspect performance)
    :op2 (s7e / 逃亡-01
        :ARG0 s7p
        :ARG1 (s7t / 时代 :mod (这))
        :mod (并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(and :op1 (s8l / 掳走-01
        :ARG0 (s8w / 他们)
        :ARG1 (s8r / 人类)
        :purpose (s8q / 壮大-01 :ARG1 (s8f / 势力 :possessor s8w))
        :aspect performance)
    :op2 (s8h / 合成-01
        :ARG0 s8w
        :ARG1 (s8e / 人 :ARG0-of (s8x / 具-01 :ARG1 (s8z / 智慧)))
        :result (s8d / 人 :mod (戴立克))
        :mod (并)
        :aspect performance))

# ::snt 9
# sentence level graph:
(and :op1 (s9c / 改造-01
        :ARG0 (s9w / 他们)
        :ARG1 (s9g / individual-person :name (n9g / name :op1 "格拉斯") :mod (富商) :ord (ordinal-entity :value 1) :ARG1-of (s9h / 人类-00?))
        :result (s9d / 人 :mod (戴立克))
        :mod (已)
        :mod (成功)
        :aspect performance)
    :op2 (s9t / 推举-01
        :ARG0 s9w
        :ARG1 s9g
        :ARG2 (s9l / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(and :op1 (s10s / 称-02
        :ARG0 (s10g / individual-person :name (n10g / name :op1 "格拉斯"))
        :ARG1 (s10c / 成为-01
            :ARG0 s10g
            :ARG1 (s10p / 人 :mod (戴立克))
            :temporal (后 :op1 s10c)
            :aspect performance)
        :aspect performance)
    :op2 (have-reason-91
        :ARG1 (s10t / 提倡-01
            :ARG0 s10g
            :ARG1 (s10m / 合-01
                :ARG1 (s10h / 人类)
                :ARG2 (s10a / 戴立克)
                :result (一)
                :aspect performance)
            :aspect performance)
        :ARG2 (s10n / 认为-01
            :ARG0 s10g
            :ARG1 (have-condition-91
                :ARG1 (s10y / 拥有-01 :ARG0 s10a :ARG1 (s10f / 感情) :aspect state)
                :ARG2 (s10j / 进步-01 :ARG1 s10a :mod (真正) :aspect performance))
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11d / 打算-01
    :ARG0 (s11g / individual-person :name (n11g / name :op1 "他"))
    :ARG1 (s11m / 合成-01
        :ARG0 (s11g2 / person :refer-person 3rd :refer-number singular)
        :ARG1 (s11p / 人 :ARG2-of (include-91 :ARG1 (and :op1 (s11q / individual-person :name (n11q / name :op1 "琼斯")) :op2 (等))))
        :result (s11r / 人 :mod (戴立克))
        :aspect performance)
    :reason (thing :refer-number singular :refer-person 3rd)
    :aspect state)

# ::snt 12
# sentence level graph:
(consecutive :op1 (s12y / 同意-01
        :ARG0 (s12b / 博士)
        :polarity -
        :aspect state)
    :op2 (s12u / 利用-01
        :ARG0 s12b
        :ARG1 (s12c / 协助-02
            :ARG0 s12b
            :ARG1 (s12o / 人 :refer-number plural :mod (众)) 
            :ARG2 (s12e / 逃走-01 :ARG0 s12o :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(but-91
    :ARG1 (s13b / 告诉-01
        :ARG0 (s13a / and :op1 (s13d / individual-person :name (n13d / name :op1 "博士"))
            :op2 (s13q / individual-person :name (n13q / name :op1 "琼斯")))
        :ARG1 (s13f / 发动-01
            :ARG0 (s13tr / 戴立克)
            :ARG1 (s13x / 袭击-01 :quant 1 :unit (场))
            :aspect performance)
        :ARG2 (s13so / individual-person :name (n13so / name :op1 "所罗门"))
        :temporal (s13h / 回到-01 :ARG1 (s13v / village :name (n13v / name :op1 "胡佛" :op2 "村")) :aspect performance)
        :aspect performance)
    :ARG2 (s13m / 认为-01
        :ARG0 s13so
        :ARG1 (s13c / 化解-01
            :ARG1 (s13w / 危机 :mod (这 :quant 1 :unit (场)))
            :instrument (s13g / 谈判-01)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(and-contrast :op1 (s14k / 杀害-01
        :ARG0 (s14dl / 戴立克)
        :ARG1 (s14h / person :refer-person 3rd :refer-number singular)
        :mod (也)
        :aspect performance)
    :op2 (s14l / 带到-01
        :ARG0 (s14dd / 戴立克 :mod (一众))
        :ARG1 (s14bd / individual-person :name (n14bd / name :op1 "博士"))
        :goal (s14ex / 实验室 :quant 1 :unit (个) :place (s14bld / building :name (n14bld / name :op1 "帝国" :op2 "大厦")))
        :condition? (s14fn / 下 :op1 (s14zl / 指令 :possessor (s14gl / individual-person :name (n14gl / name :op1 "格拉斯"))))
        :aspect performance))

# ::snt 15
# sentence level graph:
(and :op1 (s15y / 游说-01
        :ARG0 (s15g / individual-person :name (n15g / name :op1 "格拉斯"))
        :ARG1 (s15b / individual-person :name (n15b / name :op1 "博士"))
        :ARG2 (s15p / 计划 :topic (合成-01 :ARG1 (s15x / 人)))
        :aspect activity)
    :op2 (s15z / 指-01
        :ARG0 s15g
        :ARG1 (s15n / 新生-01
            :ARG0 (s15t / 他们)
            :companion (s15dl / 人 :mod (戴立克))
            :place (s15q / 星球 :mod (新) :quant 1 :unit (个))
            :aspect performance)
        :aspect state)
    :op3 (s15w / 改-01
        :ARG0 (s15t2 / 他们)
        :ARG1 (s15i / 惯性 :mod (and :op1 (入侵) :op2 (杀戮)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(and :op1 (s16t / 同意-01
        :ARG0 (s16b / individual-person :name (n16b / name :op1 "博士"))
        :aspect performance)
    :op2 (s16h / 协助-01
        :ARG0 s16b
        :ARG1 (s16p / 注入-01
            :ARG0 s16b
            :ARG1 (s16d / 地球人 :mod (已) :mod (死))
            :ARG2 (s16dna / DNA :poss (s16dl / 戴立克))
            :aspect performance)
        :aspect performance)
    :op3 (s16g / 令-01
        :ARG0 s16b
        :ARG1 (s16th / 他们)
        :ARG2 (s16c / 成为-01 :ARG1 (s16dr / 人 :mod (戴立克)) :aspect performance)
        :aspect state))

# ::snt 17
# sentence level graph:
(and :op1 (s17g / 解释-01
        :ARG0 (s17gl / individual-person :name (n17g / name :op1 "格拉斯"))
        :ARG1 (s17ge / 工程 :mod (基因) :needs? (s17n / 需要-02 :ARG0 s17ge :ARG2 (s17x / 能源 :quant (大量))))
        :aspect state)
    :op2 (s17b / 建立-01
        :ARG0 (s17bd / 他们)
        :ARG1 (s17bu / building :name (n17bu / name :op1 "帝国" :op2 "大厦"))
        :ARG2 (s17id / 身份 :mod (业主))
        :place (s17c / city :name (n17c / name :op1 "纽约市"))
        :aspect performance)
    :op3 (s17i / 安装-01
        :ARG0 s17bd
        :ARG1 (s17r / 接收器 :quant 1 :unit (个) :mod (特别))
        :location? (s17t / 天台)
        :aspect performance)
    :op4 (s17h / 变-01
        :ARG1 (s17p / 人类)
        :ARG2 (s17q / 人 :mod (戴立克))
        :temporal (后 :op1 (s17bw / 十多分钟) :quant (s17fl / 耀斑))
        :modal? (s17mm / 能)
        :aspect performance))

# ::snt 18
# sentence level graph:
(and :op1 (s18c / 完成-01
        :ARG1 (s18g / 基因工程)
        :temporal (s18t / 这时)
        :mod (已)
        :aspect performance)
    :op2 (s18e / 等待-01
        :ARG0 (s18p / 众人)
        :ARG1 (s18y / 来临-01 :ARG1 (s18x / 耀斑))
        :aspect activity)
    :op3 (s18f / 发现-01
        :ARG0 (s18gl / individual-person :name (n18g / name :op1 "格拉斯"))
        :ARG1 (s18gg / 基因 :ARG1-of (s18ab / 异常-01 :ARG1 s18gg))
        :mod (忽然)
        :aspect performance))

# ::snt 19
# sentence level graph:
(have-reason-91
    :ARG1 (s19c / 动-01
        :ARG0 (s19o / 其余 :mod (戴立克))
        :ARG1 (s19t / 手脚 :mod (工程))
        :mod (因而)
        :aspect performance)
    :ARG2 (s19d / 怀疑-01
        :ARG0 (s19dl / 戴立克)
        :ARG1 (s19g / individual-person :name (n19g / name :op1 "格拉斯"))
        :aspect state)
    :result (s19k / 使-01
        :ARG0 s19c
        :ARG1 (s19hm / 人类)
        :ARG2 (s19z / 变-01 :ARG1 s19hm :ARG2 (s19zd / 戴立克) :mod (直接) :aspect performance)
        :aspect performance))

# ::snt 20
# sentence level graph:
(and :op1 (s20c / 制伏-01
        :ARG0 (s20d / 他们)
        :ARG1 (s20g / individual-person :name (n20g / name :op1 "格拉斯"))
        :mod (还)
        :mod (同时)
        :aspect performance))

# ::snt 21
# sentence level graph:
(and :op1 (s21m / 明白-01
        :ARG0 (s21j / individual-person :name (n21j / name :op1 "琼斯"))
        :ARG1 (s21x / 指示-01 :ARG0 (s21b / individual-person :name (n21b / name :op1 "博士"))
            :ARG2 (s21q / individual-person :name (n21q / name :op1 "琼斯"))
            :location (s21v / 村 :name (n21vn / name :op1 "胡佛" :op2 "村")))
        :mod (终于)
        :aspect performance)
    :op2 (s21w / 走-01
        :ARG0 (s21wl / and :op1 s21j :op2 (s21ta / individual-person :name (n21ta / name :op1 "塔罗" :op2 "拉")))
        :destination (s21bt / building :name (n21bt2 / name :op1 "帝国" :op2 "大厦") :part-of (s21tp / 天台))
        :aspect performance))

# ::snt 22
# sentence level graph:
(and-contrast :op1 (s22a / 拆-01
        :ARG0 (s22b / individual-person :name (n22b / name :op1 "博士"))
        :ARG1 (s22r / 接收器 :mod (那))
        :mod (试图)
        :mod (也)
        :aspect performance)
    :op2 (s22c / 击-01
        :ARG0 (s22e / 闪电)
        :ARG1 s22b
        :result (s22f / 昏倒-01 :ARG1 s22b)
        :mod (反而)
        :aspect performance))

# ::snt 23
# sentence level graph:
(and :op1 (s23d / 杀掉-01
        :ARG0 (s23c / 猪 :ARG0-of? (s23sl / 奴隶))
        :ARG1 (s23b / individual-person :name (n23b / name :op1 "博士"))
        :aspect performance)
    :op2 (s23r / 相救-00
        :ARG0 (s23j / individual-person :name (n23j / name :op1 "琼斯"))
        :ARG1 s23b
        :temporal (s23x / 下 :op1 (s23c2 / 出手-01 :ARG0 s23j))
        :aspect performance)
    :op3 (s23a / 幸免于难-01
        :ARG1 s23b
        :aspect performance))

# ::snt 24
# sentence level graph:
(and :op1 (s24w / 醒来-01
        :ARG0 (s24b / individual-person :name (n24b / name :op1 "博士"))
        :temporal (后 :op1 (s24n / 不久))
        :aspect performance)
    :op2 (s24y / 意识-01
        :ARG0 s24b
        :ARG1 (s24c / 改造-01
            :ARG0 (s24dl / 戴立克)
            :ARG1 (s24p / 人)
            :ARG2 (s24q / 戴立克)
            :mod (已)
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(have-reason-91
    :ARG1 (s25d / 诱使-01
        :ARG0 (s25b / individual-person :name (n25b / name :op1 "博士"))
        :ARG1 (s25c / 戴立克)
        :ARG2 (s25l / 来到-01 :ARG1 (s25t / 剧院 :place (s25tr / village :name (n25tn / name :op1 "塔罗" :op2 "拉")))
            :aspect performance)
        :aspect performance)
    :ARG2 (s25e / 深信-01
        :ARG0 s25b
        :ARG1 (s25f / 拿-01
            :ARG0 s25c
            :ARG1 (s25g / 人 :mod (更多) :quant (多) :refer-number plural)
            :ARG2 (s25i / 改造-01 :ARG1 s25g :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(and :op1 (s26f / 发现-01
        :ARG0 (s26d / 戴立克)
        :ARG1 (s26b / 踪影 :possessor (individual-person :name (n26b / name :op1 "博士")))
        :temporal (后 :op1 s26f)
        :aspect performance)
    :op2 (s26k / 杀死-01
        :ARG0 (s26a / 戴立克)
        :ARG1 (s26bb / individual-person :name (n26bb / name :op1 "博士"))
        :mod (试图)
        :aspect performance)
    :op3 (s26r / 救-01
        :ARG0 (s26g / individual-person :name (n26g / name :op1 "格拉斯"))
        :ARG1 (s26h / individual-person :name (n26h / name :op1 "博士"))
        :mod (舍身)
        :aspect performance))

# ::snt 27
# sentence level graph:
(and :op1 (s27j / 攻击-01
        :ARG0 (s27c / 戴立克 :mod (刚) :ARG1-of (s27r / 改造-01))
        :ARG1 (s27b / individual-person :name (n27b / name :op1 "博士"))
        :mod (见此令)
        :aspect performance)
    :op2 (but-91
        :ARG1 (s27f / 服从-01 :polarity - :ARG0 (s27g / 他们) :ARG1 (s27h / 指令) :mod (不但) :aspect performance)
        :ARG2 (s27i / 开火-01 :ARG0 (s27k / 他们) :ARG1 (s27l / 戴立克) :mod (反向) :aspect performance)))

# ::snt 28
# sentence level graph:
(have-reason-91
    :ARG1 (s28k / 有-01
        :ARG0 (s28c / 戴立克 :ARG1-of (s28d / 改造-01))
        :ARG1 (s28e / 意识 :mod (反抗))
        :aspect state)
    :ARG2 (s28f / 加入-02
        :ARG0 (s28g / individual-person :name (n28g / name :op1 "博士"))
        :ARG1 (s28h / 基因 :poss (s28t / 时间领主))
        :ARG2 (s28x / 进入-01 :ARG0 s28g :ARG1 (s28gg / 基因工程) :aspect performance)
        :mod (悄悄地) :mod (还)
        :aspect performance))

# ::snt 29
# sentence level graph:
(and :op1 (s29a / 敌-01
        :ARG0 (s29b / 戴立克)
        :ARG1 (s29c / 火力 :mod (强劲))
        :polarity -
        :aspect performance)
    :op2 (s29d / 袭击-01
        :ARG0 s29b
        :ARG1 (s29e / 覆没-01 :ARG0 (s29f / 全军) :mod (几乎))
        :aspect performance)
    :op3 (s29g / 决定-01
        :ARG0 (s29h / 一台 :quant 1 :unit (台) :mod (硕果仅存))
        :ARG1 (s29i / 逃到-01 :ARG0 s29h :ARG1 (s29j / 时空 :mod (别) :quant 1 :unit (个)) :aspect performance)
        :aspect performance))

# ::snt 30
# sentence level graph:
(and :op1 (s30a / 道别-01
        :ARG0 (s30b / individual-person :name (n30b / name :op1 "博士"))
        :ARG1 (s30c / 人 :ARG2-of (include-91 :ARG1 (and :op1 (s30d / individual-person :name (n30d / name :op1 "培" :op2 "罗拉")) :op2 (等))))
        :aspect performance)
    :op2 (s30e / 回到-01
        :ARG0 (s30f / and :op1 s30b :op2 (s30g / individual-person :name (n30g / name :op1 "钟斯")))
        :ARG1 (s30h / 底部 :part-of (s30i / 神像 :mod (自由)))
        :aspect performance)
    :op3 (s30j / 乘坐-01
        :ARG0 s30f
        :ARG1 (s30k / vehicle :name (n30k / name :op1 "TARDIS"))
        :aspect performance)
    :op4 (s30l / 离开-01 :ARG0 s30f :aspect performance))

# ::snt 31
# sentence level graph:
(and :op1 (s31a / 并非-00?)
    )

# ::snt 31
# sentence level graph:
(and-contrast :op1 (s31b / 改造-01
        :ARG0 (s31c / 戴立克)
        :ARG1 (s31d / 人类)
        :ARG2 (s31e / 同类 :possessor s31c)
        :mod (首次)
        :polarity -
        :aspect performance)
    :op2 (s31f / 计划-01
        :ARG0 s31c
        :ARG1 (s31g / 人类)
        :place (s31h / 中 :op1 (s31i / 背水一战 ...))
        :aspect state))

# ::snt 32
# sentence level graph:
(and :op1 (s32a / 目睹-01
        :ARG0 (s32b / individual-person :name (n32b / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德"))
        :ARG1 (s32c / 成为-01 :ARG1 (s32d / 戴立克) :aspect performance)
        :mod (亲眼)
        :temporal (一 :op1 (s32e / 集 :quant 1 :part-of (s32f / 系列 :ord (ordinal-entity :value 8))))
        :aspect performance))

# ::snt 33
# sentence level graph:
(and :op1 (s33a / 到-01
        :ARG0 (s33b / individual-person :name (n33b / name :op1 "他"))
        :ARG1 (s33c / building :name (n33c / name :op1 "帝国" :op2 "大厦"))
        :temporal (早 :op1 (s33d / 1966 年)) 
        :aspect performance)
    :op2 (s33e / 对手 :ARG1-of (s33f / 是-01 :ARG1 (s33g / 戴立克)))
    :op3 (s33h / 首部 :mod (不是) :mod (这集) :ARG1-of (s33i / 背景-01 :ARG2 s33c)))

# ::snt 34
# sentence level graph:
(and :op1 (s34a / 闲聊-01
        :ARG0 (s34b / individual-person :name (n34b / name :op1 "塔罗" :op2 "拉"))
        :ARG1 (s34c / 认识-01 :ARG0 s34b :ARG1 (s34d / individual-person :name (n34d / name :op1 "博士")))
        :aspect performance)
    :op2 (s34e / 指-01
        :ARG0 (s34f / individual-person :name (n34f / name :op1 "琼斯"))
        :ARG1 (s34g / 相识-01 :location (s34h / hospital :name (n34h / name :op1 "医院")) :aspect performance)
        :aspect performance))

# ::snt 35
# sentence level graph:
(but-91
    :ARG1 (s35a / 编写-01
        :ARG0 (s35b / individual-person :name (n35b / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35c / 剧本 :topic (s35d / show :name (n35d / name :op1 "《" :op2 "戴" :op3 "立克" :op4 "的" :op5 "进化" :op6 "》")))
        :aspect performance)
    :ARG2 (s35e / 出任-01
        :ARG0 s35b
        :ARG1 (s35f / 编剧 :topic (s35g / show :name (n35g / name :op1 "《" :op2 "眨眼" :op3 "》")))
        :temporal (后来)
        :aspect performance))

# ::snt 36
# sentence level graph:
(and :op1 (s36a / 设-01
        :ARG1 (s36b / 背景)
        :ARG2 (s36c / 1930 年 :time? )
        :mod (特意)
        :aspect performance)
    :op2 (s36d / 认为-01
        :ARG0 (s36e / individual-person :name (n36e / name :op1 "戴维斯"))
        :ARG1 (s36f / 侧重-01 :ARG0 (s36g / 系列 :quant 2 :mod (过去)) :ARG1 (s36h / 时代 :mod (当代) :mod (未来)) :mod (过于))
        :aspect state)
    :op3 (s36i / 吸引-01
        :ARG0 (s36j / 剧集 :ARG1-of (s36k / 有关-01 :ARG2 (s36l / 凡 :mod? (过)) ) )
        :ARG1 (s36m / 观众)
        :aspect performance))

# ::snt 37
# sentence level graph:
(and :op1 (s37a / 观看-01
        :ARG0 (s37b / individual-person :name (n37b / name :op1 "雷娜"))
        :ARG1 (s37c / 电影 :mod (怪兽) :mod (旧时) :quant (一些))
        :mod (特意)
        :aspect performance)
    :op2 (s37d / 上映-01
        :ARG1 (s37e / 科学 :mod (怪人))
        :temporal (date-entity :year 1931)
        :aspect performance)
    :op3 (s37f / 使-01
        :ARG0 (s37g / 这 :mod (也))
        :ARG1 s37b
        :ARG2 (s37h / 把 :topic (s37i / 集 :mod (这)) )
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / 有-01
    :ARG0 (s38b / 初稿 :part-of (s38c / 集 :mod (这)) :mod (与) :mod (最终))
    :ARG1 (s38d / 出入 :quant (不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(but-91
    :ARG1 (s39a / 打算-01
        :ARG0 (s39b / individual-person :name (n39b / name :op1 "雷娜"))
        :ARG1 (s39c / 设-01 :ARG1 (s39d / 背景) :ARG3 (s39e / 酒吧 :place (s39f / 内)))
        :mod (起初)
        :aspect state)
    :ARG2 (s39g / 认为-01
        :ARG0 (s39h / individual-person :name (n39h / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯"))
        :ARG1 (s39i / 不相符-01 :ARG1 (s39j / 风格 :mod (爵士乐) :mod (酒吧)) :ARG2 (s39k / 剧情))
        :aspect state)
    :result? )

# ::snt 40
# sentence level graph:
(s40a / 删除-01
    :ARG1 (s40b / 情节 :mod (塔罗拉)? )
    :mod (也)
    :aspect performance)

# ::snt 41
# sentence level graph:
(and :op1 (s41a / 取景-01
        :ARG0 (s41b / 镜头 :quant (大部份) :mod (这集))
        :ARG1 (s41c / city :name (n41c / name :op1 "纽约"))
        :aspect performance)
    :op2 (s41d / 包括-01
        :ARG0 s41b
        :ARG1 (and :op1 (s41e / park :name (n41e / name :op1 "中央" :op2 "公园"))
            :op2 (s41f / building :name (n41f / name :op1 "帝国" :op2 "大厦"))
            :op3 (s41g / 神像 :mod (自由)))
        :aspect performance))

# ::snt 42
# sentence level graph:
(but-91
    :ARG1 (s42a / 完成-01
        :ARG0 (s42b / individual-person :name (n42b / name :op1 "占士" :op2 "·" :op3 "史唐"))
        :ARG1 (s42c / 拍摄-01 :ARG1 (s42d / 外景) :mod (所有))
        :temporal (s42e / temporal-quantity :quant 3 :unit (天))
        :aspect performance)
    :ARG2 (s42f / 众多 :mod (拍摄 地点))
    )

# ::snt 43
# sentence level graph:
(and :op1 (s43a / 取景-01
        :ARG0 (s43b / 镜头 :mod (其余))
        :ARG1 (s43c / country :name (n43c / name :op1 "英国"))
        :aspect performance)
    :op2 (s43d / 充当-01
        :ARG0 (s43e / park :name (n43e / name :op1 "布特" :op2 "公园") :place (s43f / city :name (n43f / name :op1 "卡迪夫")))
        :ARG1 (s43g / 村 :name (n43g / name :op1 "胡佛" :op2 "村"))
        :aspect state)
    :op3 (s43h / 拍摄-01
        :ARG1 (s43i / 剧院 :place (s43j / 朗 :op1 (s43k / 达喀尔 :op1 (s43l / 嫩塔夫)))))
        :aspect performance))

# ::snt 44
# sentence level graph:
(but-91
    :ARG1 (s44a / 拍摄-01
        :ARG1 (s44b / 这集)
        :place (s44c / country :name (n44c / name :op1 "美国"))
        :aspect performance)
    :ARG2 (s44d / 修改-02
        :ARG0 (s44e / 一些)
        :ARG1 (s44f / 距离 :part-of (s44g / 地标))
        :mod (考虑到)
        :aspect performance))

# ::snt 45
# sentence level graph:
(and :op1 (s45a / 看到-01
        :ARG0 (s45b / 村 :mod (胡佛))
        :ARG1 (s45c / 正面 :part-of (s45d / building :name (n45d / name :op1 "帝国" :op2 "大厦")))
        :place (s45e / 剧中)
        :mod (清楚地)
        :aspect performance)
    :op2 (s45f / 距离-01
        :ARG1 (s45g / 中央公园)
        :ARG2 s45d
        :ARG3 (s45h / distance-quantity :quant 2 :unit (公里))
        :aspect state)
    :op3 (s45i / 错-01 :ARG1 (s45j / 设定) :aspect state))

# ::snt 46
# sentence level graph:
(but-91
    :ARG1 (s46a / 相当-01
        :ARG1 (s46b / 距离 :part-of (s46c / 神像) :mod (自由) :mod (有限))
        :place (剧中)
        :aspect state)
    :ARG2 (s46d / 距离-01
        :ARG1 (s46e / 距离 :part-of (s46f / 两者))
        :ARG3 (s46g / distance-quantity :quant 8 :unit (公里))
        :mod (事实上)
        :aspect state))

# ::snt 47
# sentence level graph:
(s47a / 遇到-01
    :ARG0 (s47b / 拍摄过程 :part-of (s47c / 集 :mod (这)))
    :ARG1 (s47d / 障碍 :quant (一些))
    :aspect performance)

# ::snt 48
# sentence level graph:
(and :op1 (s48a / 问题 :topic (s48b / 经费) :mod (首先))
    :op2 (but-91
        :ARG1 (s48c / 打算-01
            :ARG0 (s48d / individual-person :name (n48d / name :op1 "雷娜"))
            :ARG1 (s48e / 停泊-01 :ARG0 (s48f / TARDIS) :ARG1 (s48g / 屋顶 :part-of (s48h / theater :name (n48h / name :op1 "百老汇" :op2 "剧院"))))
            :aspect state)
        :ARG2 (s48i / 考虑到-01 :ARG1 (s48j / 资金 :mod (有限)) :result (s48k / 改-01 :ARG0 s48d :ARG1 (s48l / 地点) :ARG2 (s48m / 之下 :place (s48n / 神像 :mod (自由)))) :aspect performance)))

# ::snt 49
# sentence level graph:
(and :op1 (s49a / 问题 :topic (s49b / 道具) :mod (然后))
    :op2 (s49c / 发现-01
        :ARG0 (s49d / 剧组)
        :ARG1 (s49e / 准备-01 :polarity - :ARG1 (s49f / 手套 :mod (特制) :topic (s49g / individual-person :name (n49g / name :op1 "格拉斯"))))
        :temporal (前一刻 :op1 (s49h / 拍摄-01 :ARG1 s49f))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50a / 要求-02
    :ARG0 (s50b / 剧组)
    :ARG1 (s50c / 戴上-01 :ARG0 (s50d / 演员) :ARG1 (s50e / 手套 :mod (烧焊) :mod (皮制) :mod (专用)))
    :mod (只能)
    :purpose (s50f / 解决-01 :ARG1 (s50g / 问题 :mod (这)))
    :aspect performance)

# ::snt 51
# sentence level graph:
(and :op1 (s51a / 难题 :topic (s51b / 拍摄))
    :op2 (s51c / 延迟-01
        :ARG0 (s51d / 幕 :part-of (s51e / 中央公园) :quant 1 :unit (幕))
        :ARG1 (s51f / 拍摄-01 :ARG1 s51d)
        :reason (s51g / 光线 :mod (不足))
        :mod (就)
        :aspect performance))

# ::snt 52
# sentence level graph:
(and :op1 (s52a / 首播-01
        :ARG0 (s52b / broadcast-program :name (n52b / name :op1 "《" :op2 "戴" :op3 "立克" :op4 "的" :op5 "进化" :op6 "》"))
        :ARG1 (s52c / country :name (n52c / name :op1 "BBC" :op2 "One"))
        :temporal (s52d / date-entity :year 2007 :month 4 :day 28)
        :aspect performance)
    :op2 (s52e / 吸引-01
        :ARG0 (s52f / 集 :mod (这))
        :ARG1 (s52g / 人 :quant 6970000 :ARG0-of (s52h / 观看-01 :ARG1 s52f))
        :aspect performance)
    :op3 (s52i / 名列-01
        :ARG0 s52f
        :ARG1 (s52j / 排行榜 :mod (收视) :mod (该星期) :ord (ordinal-entity :value 7))
        :aspect state))

# ::snt 53
# sentence level graph:
(and :op1 (s53a / 得分-01
        :ARG0 (s53b / 集 :mod (这))
        :ARG1 (s53c / score-entity :quant 85)
        :topic (s53d / 指数 :mod (欣赏))
        :aspect state)
    :op2 (s53e / 满意-01
        :ARG0 (s53f / 影评人)
        :ARG1 (s53g / 集 :mod (这))
        :mod (大致)
        :aspect state))

# ::snt 54
# sentence level graph:
(and :op1 (s54a / 给-01
        :ARG0 (s54b / individual-person :name (n54b / name :op1 "《" :op2 "IGN" :op3 "》" :op4 "的" :op5 "特" :op6 "·" :op7 "拉维斯" :op8 "·" :op9 "费科"))
        :ARG1 (s54c / 评分 :ARG1 (s54d / 集 :mod (这)) :quant 6.7 :unit (分))
        :ARG2 (s54e / 不过不失)
        :location (s54f / 满分 :quant 10 :unit (分))
        :aspect performance)
    :op2 (s54g / 欣赏-01
        :ARG0 s54b
        :ARG1 (s54h / 化学反应 :mod? (s54i / 田纳特) :mod? (s54j / 阿吉曼))
        :aspect state)
    :op3 (s54k / 直言-01
        :ARG0 s54b
        :ARG1 (s54l / 有-01 :ARG0 (s54m / 集 :mod (这)) :ARG1 (s54n / 地方 :mod (太多) :mod (不合理)) :aspect state)
        :aspect performance)
    :op4 (s54o / 打-01
        :ARG0 s54m
        :ARG1 (s54p / 折扣 :mod (大)) :aspect performance))

# ::snt 55
# sentence level graph:
(but-91
    :ARG1 (and :op1 (s55a / 给-01
            :ARG0 (s55b / 报纸 :name (n55b / name :op1 "《" :op2 "影音" :op3 "俱乐部" :op4 "》"))
            :ARG1 (s55c / 评分 :ARG1 (s55d / 集 :mod (这)) :quant (B))
            :ARG2 (s55e / individual-person :name (n55e / name :op1 "阿拉斯代尔"))
            :aspect performance)
        :op2 (s55f / 赞扬-01
            :ARG0 s55e
            :ARG1 (s55g / individual-person :name (n55g / name :op1 "琼斯"))
            :aspect performance))
    :ARG2 (s55h / 表示-01
        :ARG0 s55e
        :ARG1 (s55i / 不解-01 :ARG0 s55e :ARG1 (s55j / 为何 :ARG0 (s55k / 戴立克) :ARG1 (s55l / 人们) :ARG2 (s55m / 变成-01 :ARG1 s55l :ARG2 (s55n / 猪 :mod? (奴隶))))
            :aspect state)
        :aspect performance))

# ::snt 56
# sentence level graph:
(but-91
    :ARG1 (s56a / 喜欢-01
        :ARG0 (s56b / individual-person :name (n56b / name :op1 "《" :op2 "DVD" :op3 "Talk" :op4 "》" :op5 "的" :op6 "尼克" :op7 "·" :op8 "里昂斯"))
        :ARG1 (s56c / 人 :mod (戴立克))
        :aspect state)
    :ARG2 (s56d / 指-01
        :ARG0 s56b
        :ARG1 (s56e / 集 :mod (这) :topic (s56f / 杀戮 :op? (s56g / 逃跑)))
        :aspect state))

# ::snt 57
# sentence level graph:
(and :op1 (s57a / 认为-01
        :ARG0 (s57b / 作者)
        :ARG1 (s57c / 是-01 :ARG1 (s57d / 加入-01 :ARG0 (s57e / 演员 :mod (美国)) :ARG1 (s57f / individual-person :name (n57f / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲")))
            :ARG2 (s57g / 事 :mod (有趣)))
        :aspect state)
    :op2 (s57h / 赞许-01
        :ARG0 s57b
        :aspect performance))

# ::snt 58
# sentence level graph:
(but-91
    :ARG1 (s58a / 欣赏-01
        :ARG0 (s58b / 作者)
        :ARG1 (s58c / 企图-01 :ARG0 (s58d / 戴立克) :ARG1 (s58e / 改造-01 :ARG1 (s58f / 人类)) :mod (还)
            :aspect performance)
        :aspect state)
    :ARG2 (s58g / 认为-01
        :ARG0 s58b
        :ARG1 (s58h / 发挥-01 :ARG0 (s58i / individual-person :name (n58i / name :op1 "雷娜")) :polarity - :mod (好好) :ARG1 (s58j / 两点 :quant 2))
        :aspect state))

# ::snt 59
# sentence level graph:
(s59a / 满意-01
    :ARG0 (s59b / 他)
    :ARG1 (s59c / 集 :mod (这))
    :polarity -
    :mod (太)
    :mod (总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1b)
        (s1b :after s1d)
        (s3j :after s1b)
        (s4i :after s3j)
        (s5p :after s4i)
        (s7f :after s5p)
        (s9c :after s7f)
        (s11d :after s9c))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s2h)
        (author :full-affirmative s3j)
        (author :full-affirmative s4i)
        (author :full-affirmative s5p)
        (author :full-affirmative s6o)
        (author :full-affirmative s7f)
        (author :full-affirmative s8l)
        (author :full-affirmative s9c)
        (author :full-affirmative s11d)
        (author :full-negative s12y)
        (author :neutral-affirmative s13c)
        (author :full-affirmative s14k)
        (author :full-affirmative s15y)
        (author :full-affirmative s16t)
        (author :neutral-affirmative s17n)
        (author :full-affirmative s18c))
    :coref ((s1d :same-entity s1d)
        (s2g :same-entity s2g)
        (s3s :same-entity s3s)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1e / 集 :name (s1en / name :op1 "《" :op2 "戴" :op3 "立克" :op4 "的" :op5 "进化" :op6 "》")
        :ord (s1o / ordinal-entity :value 5)
        :part-of (s1s / 系列 :quant 3 :mod (s1b / broadcast-program :name (s1bn / name :op1 "《" :op2 "异世" :op3 "奇人" :op4 "》")))
        :ARG1-of (s1p / 播放-01 :ARG0 (s1c / company :name (s1cn / name :op1 "BBC" :op2 "One")) :temporal (s1d / date-entity :year 2007 :month 4 :day 28) :aspect performance))
    :ARG2 (s1t / 电视剧 :mod (s1sf / 科幻) :mod (s1uk / country :name (s1un / name :op1 "英国")))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-91
    :ARG1 (s2g / individual-person :name (s2gn / name :op1 "格拉斯") :mod (s2k / 人 :mod (戴立克)))
    :ARG2 (s2f / 戏份 :ARG0-of (s2w / 重-02 :degree intensifier))
    :mod (s2a / 也)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3j / 继承-01 :ARG0 (s3e / 集 :mod (这)) :ARG1 (s3b / broadcast-program :name (s3bn / name :op1 "《" :op2 "戴" :op3 "立克" :op4 "在" :op5 "曼哈顿" :op6 "》")) :aspect state)
    :op2 (s3t / 讲述-01 :ARG0 s3e
        :ARG1 (s3k / 试图-01 :ARG0 (s3dl / 戴立克)
            :ARG1 (s3g / 改造-01 :ARG0 s3dl :ARG1 (s3r / 人类 :quant (所有)) :ARG2 (s3tt / 同类 :possessor s3dl) :instrument (s3m / 帝国大厦)))
        :aspect state)
    :op3 (s3z / 阻止-01 :ARG0 (s3p / 众人) :ARG1 (s3y / 阴谋 :possessor s3dl) :mod (成功)
        :manner (s3co / 合作-01 :ARG0 (s3ad / and :op1 (s3d / individual-person :name (s3dn / name :op1 "博士")) :op2 (s3q / individual-person :name (s3qn / name :op1 "琼斯"))))
        :aspect performance))

# ::snt 4
# sentence level graph:
(and
    :op1 (s4a / 吸引-01 :ARG0 (s4e / 集 :mod (这)) :ARG1 (s4p / 人 :quant 6970000 :ARG0-of (s4v / 收看-01 :ARG1 s4e)) :mod (最终) :aspect performance)
    :op2 (s4r / 评价-01 :ARG1 (s4m / 主 :op1 (s4bf / 不失 :mod (不过))) :aspect state))

# ::snt 5
# sentence level graph:
(s5p / 提到-01
    :ARG0 (s5j / 集 :mod (上))
    :ARG1 (s5v / 见证-01
        :ARG0 (s5a / and
            :op1 (s5d / individual-person :name (s5dn / name :op1 "博士"))
            :op2 (s5q / individual-person :name (s5qn / name :op1 "琼斯")))
        :ARG1 (s5b / 落成-01 :ARG1 (s5bld / 帝国大厦))
        :temporal (s5n / 纽约 :temporal (s5y / date-entity :year 1930)))
    :aspect performance)

# ::snt 6
# sentence level graph:
(but-91
    :ARG2 (s6v / 出现-01 :ARG0 (s6c / 中央公园) :ARG1 (s6pop / 人口 :quant (很多) :ARG1-of (s6l / 失踪-01))
        :aspect performance))

# ::snt 7
# sentence level graph:
(and
    :op1 (s7h / 发现-01 :ARG0 (s7d / individual-person :name (s7dn / name :op1 "博士"))
        :ARG1 (s7l / 余下-01 :ARG1 (s7r / 人 :quant 4 :possessor (s7t / person :refer-person 3rd :refer-number plural))
            :location (s7b / 背水一战) :temporal (s7af / 后 :op1 (s7ch / 查明-01 :aspect performance)))
        :aspect performance)
    :op2 (s7e / 逃亡-01 :ARG0 (s7f / 戴立克) :ARG1 (s7g / 时代 :mod (这)) :aspect performance))

# ::snt 8
# sentence level graph:
(and
    :op1 (s8g / 掳走-01 :ARG0 (s8h / 他们) :ARG1 (s8r / 人类) :purpose (s8q / 壮大-01 :ARG0 (s8w / 他们) :ARG1 (s8f / 势力)) :aspect performance)
    :op2 (s8c / 合成-01 :ARG0 (s8x / 他们) :ARG1 (s8p / 人 :ARG1-of (s8z / 具 :ARG0-of? ) :mod (智慧)) :ARG2 (s8y / 戴立克人) :aspect performance))

# ::snt 9
# sentence level graph:
(and
    :op1 (s9c / 改造-01 :ARG0 (s9t / 他们) :ARG1 (s9m / 人类 :quant 1 :unit (名) :mod (首) :mod (富商 :name (s9g / individual-person :name (s9gn / name :op1 "格拉斯")))) :ARG2 (s9k / 戴立克人) :aspect performance)
    :op2 (s9p / 推举-01 :ARG0 (s9q / 他们) :ARG1 (s9h / individual-person :name (s9hn / name :op1 "格拉斯")) :ARG2 (s9l / 首领) :aspect performance))

# ::snt 10
# sentence level graph:
(and
    :op1 (s10s / 称-01 :ARG0 (s10g / individual-person :name (s10gn / name :op1 "格拉斯")) :ARG1 (s10c / 当上-01 :ARG1 s10g :ARG2 (戴立克人)) :aspect performance)
    :op2 (s10f / 感觉-01 :ARG0 s10g :ARG1 (s10e / 体验 :mod (前所未有) :mod (戴立克) :ARG1-of (s10f2 / 感情-00-skip)) :aspect performance)
    :op3 (s10n / 认为-01 :ARG0 s10g :ARG1 (s10q / 进步-01 :ARG1 戴立克 :temporal (s10j / 感情-02)) :aspect state)
    :op4 (s10x / 提倡-01 :ARG0 s10g :ARG1 (s10y / 合为-01 :ARG1 (人类) :ARG2 (戴立克)) :aspect state))

# ::snt 11
# sentence level graph:
(s11m / 合成-01 :ARG0 (s11h / individual-person :name (s11hn / name :op1 "格拉斯")) :ARG1 (s11j / individual-person :name (s11jn / name :op1 "琼斯") :mod (等) ) :ARG2 (s11w / 戴立克人) :purpose? :aspect performance)

# ::snt 12
# sentence level graph:
(and
    :op1 (s12a / 同意-02 :ARG0 (s12b / individual-person :name (s12bn / name :op1 "博士")) :polarity - :aspect performance)
    :op2 (s12c / 协助-02 :ARG0 (s12d / individual-person :name (s12dn / name :op1 "博士")) :ARG1 (s12e / 众人) :ARG2 (s12f / 逃走-01 :ARG0 s12e) :aspect performance))

# ::snt 13
# sentence level graph:
(and
    :op1 (s13a / 回到-01 :ARG1 (s13v / 村 :name (s13vn / name :op1 "胡佛" :op2 "村")) :aspect performance)
    :op2 (s13b / 告诉-01 :ARG0 (and :op1 (s13c / individual-person :name (s13cn / name :op1 "博士")) :op2 (s13d / individual-person :name (s13dn / name :op1 "琼斯")))
        :ARG1 (s13e / 发动-01 :ARG0 戴立克 :ARG1 (s13f / 袭击 :quant 1 :unit (场)) :temporal? ) :ARG2 (s13g / individual-person :name (s13gn / name :op1 "所罗门")) :aspect performance)
    :op3 (s13h / but-91 :ARG1 (s13i / 认为-01 :ARG0 s13g :ARG1 (s13j / 化解-01 :ARG0 (s13k / 通过 :op1 谈判) :ARG1 (s13l / 危机 :mod (这)) :mod (可)) ))

# ::snt 14
# sentence level graph:
(and
    :op1 (s14a / 杀害-01 :ARG0 戴立克 :ARG1 (s14p / individual-person :name (s14pn / name :op1 "所罗门")) :mod (也) :aspect performance)
    :op2 (s14b / 带到-01 :ARG0 戴立克 :ARG1 (s14d / individual-person :name (s14dn / name :op1 "博士")) :ARG2 (s14e / 实验室 :mod (一个) :place (s14f / 大厦 :name (s14fn / name :op1 "帝国大厦"))) :instrument? :aspect performance))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15a / 游说-01 :ARG0 (s15b / individual-person :name (s15bn / name :op1 "格拉斯")) :ARG1 (s15c / individual-person :name (s15cn / name :op1 "博士")) :ARG2 (s15d / 合成-01 :ARG1 (s15e / 计划 :poss (s15f / individual-person :name (s15fn / name :op1 "格拉斯")))) :aspect performance)
    :op2 (s15g / 指-01 :ARG0 s15b :ARG1 (s15h / 重过-01 :ARG0 (s15i / 他们) :ARG1 (s15j / 新生-01 :ARG0 s15i :location (s15k / 星球 :mod (新) :mod (一个)))) :aspect state)
    :op3 (s15m / 改掉-01 :ARG0 s15i :ARG1 (s15n / 惯性 :ARG1-of (s15o / 入侵-01 :mod? ) ) :aspect performance))

# ::snt 16
# sentence level graph:
(and
    :op1 (s16a / 同意-02 :ARG0 (s16b / individual-person :name (s16bn / name :op1 "博士")) :aspect performance)
    :op2 (s16c / 协助-02 :ARG0 s16b :ARG1 (s16d / 注入-01 :ARG0 s16b :ARG1 (s16e / DNA :poss (戴立克)) :ARG2 (s16f / 人 :mod (地球) :ARG1-of (s16g / 死-01 :ARG0? )) :aspect performance)
    :op3 (s16h / 令-02 :ARG0 s16b :ARG1 (s16i / 他们) :ARG2 (s16j / 成为-01 :ARG1 s16i :ARG2 (戴立克人)) :aspect performance))

# ::snt 17
# sentence level graph:
(and
    :op1 (s17a / 解释-01 :ARG0 (s17b / individual-person :name (s17bn / name :op1 "格拉斯")) :ARG1 (s17c / 需要-02 :ARG0 (s17d / 基因工程) :ARG2 (s17e / 能源 :quant (很多))) :aspect state)
    :op2 (s17f / 建立-01 :ARG0 (s17g / 他们) :ARG1 (s17h / 大厦 :name (s17hn / name :op1 "帝国" :op2 "大厦")) :place (s17i / 纽约市 :name (s17in / name :op1 "纽约" :op2 "市")) :manner (s17j / 业主 :mod (身份)) :aspect performance)
    :op3 (s17k / 安装-01 :ARG0 s17g :ARG1 (s17l / 接收器 :mod (特别)) :place (s17m / 天台) :aspect performance)
    :op4 (s17n / 变成-01 :ARG1 (s17o / 人类 :quant (这) :mod (这些)) :ARG2 (戴立克人) :modal? :temporal (s17p / 后 :op1 (s17q / 分钟 :quant 10 :unit (分钟))) :aspect process))

# ::snt 18
# sentence level graph:
(and
    :op1 (s18a / 完成-01 :ARG1 (s18b / 基因工程) :temporal (s18c / 这时) :aspect performance)
    :op2 (s18d / 等待-01 :ARG0 (s18e / 众人) :ARG1 (s18f / 来临-01 :ARG0 (s18g / 耀斑)) :aspect activity)
    :op3 (s18h / 发现-01 :ARG0 (s18i / individual-person :name (s18in / name :op1 "格拉斯")) :ARG1 (s18j / 出现异常-01 :ARG1 (s18k / 基因)) :temporal (s18l / 忽然) :aspect performance))

# ::snt 19
# sentence level graph:
(and
    :op1 (s19a / 怀疑-01 :ARG0 (s19b / 戴立克 :quant (其余)) :ARG1 (s19c / individual-person :name (s19cn / name :op1 "格拉斯")) :aspect performance)
    :op2 (s19d / 认为-01 :ARG0 s19b :ARG1 (s19e / 偏软-01 :ARG1 (s19f / 态度 :poss s19c)) :aspect state)
    :op3 (s19g / 动-01 :ARG0 s19b :ARG1 (s19h / 手脚 :mod (工程)) :purpose? :reason (s19i / 格格不入-01 :ARG1 (s19j / 作风 :mod (戴立克 :temporal (过去))))  :aspect performance)
    :op4 (s19k / 使得-01 :ARG0 s19g :ARG1 (s19l / 变成-01 :ARG1 (s19m / 人类) :ARG2 (戴立克)) :aspect performance))

# ::snt 20
# sentence level graph:
(and
    :op1 (s20a / 制伏-01 :ARG0 (s20b / 他们) :ARG1 (s20c / individual-person :name (s20cn / name :op1 "格拉斯")) :mod (还) :aspect performance)
    :mod (同时))

# ::snt 21
# sentence level graph:
(consecutive
    :op1 (s21a / 明白-01 :ARG0 (s21b / individual-person :name (s21bn / name :op1 "琼斯")) :ARG1 (s21c / 指示-01 :ARG0 (s21d / individual-person :name (s21dn / name :op1 "博士")) :ARG1 (s21e / 指示 :recipient (s21f / 她)) :place (s21g / 村 :name (s21gn / name :op1 "胡佛" :op2 "村")) :temporal (s21h / 此前)) :aspect performance)
    :op2 (s21i / 走到-01 :ARG0 (and :op1 s21b :op2 (s21j / individual-person :name (s21jn / name :op1 "塔罗" :op2 "拉"))) :ARG1 (s21k / 天台 :part-of (s21l / 大厦 :name (s21ln / name :op1 "帝国" :op2 "大厦"))) :aspect performance))

# ::snt 22
# sentence level graph:
(and
    :op1 (s22a / 赶到-01 :ARG0 (s22b / individual-person :name (s22bn / name :op1 "博士")) :ARG1 (s22c / 天台) :temporal (s22d / 这时) :mod (也) :aspect performance)
    :op2 (s22e / 拆走-01 :ARG0 s22b :ARG1 (s22f / 接收器 :mod (那)) :aspect performance)
    :op3 (s22g / but-91 :ARG1 (s22h / 成功-01 :polarity - :mod (非但) :aspect performance) :ARG2 (s22i / 击-01 :ARG0 (s22j / 闪电) :ARG1 s22b :result (s22k / 昏倒-01 :ARG1 s22b) :aspect performance)))

# ::snt 23
# sentence level graph:
(and
    :op1 (s23a / 派出-01 :ARG0 (s23b / 戴立克) :ARG1 (s23c / 猪 :ARG0-of (s23d / 奴隶-01? ) ) :aspect performance)
    :op2 (s23e / 杀掉-01 :ARG0 (s23f / 猪 :mod (奴隶)) :ARG1 (s23g / individual-person :name (s23gn / name :op1 "博士")) :aspect performance)
    :op3 (s23h / 相救-01 :ARG0 (s23i / individual-person :name (s23in / name :op1 "琼斯")) :ARG1 s23g :aspect performance)
    :op4 (s23j / 幸免于难-01 :ARG0 s23g :aspect performance))

# ::snt 24
# sentence level graph:
(and
    :op1 (s24a / 醒来-01 :ARG0 (s24b / individual-person :name (s24bn / name :op1 "博士")) :temporal (s24c / 后 :op1 (s24d / 不久)) :aspect performance)
    :op2 (s24e / 意识-01 :ARG0 s24b :ARG1 (s24f / 改造-01 :ARG0 (s24g / 戴立克) :ARG1 (s24h / 人 :quant (所有)) :ARG2 (戴立克人) :aspect performance) :aspect performance))

# ::snt 25
# sentence level graph:
(consecutive
    :op1 (s25a / 深信-01 :ARG0 (s25b / individual-person :name (s25bn / name :op1 "博士")) :ARG1 (s25c / 改造-01 :ARG0 戴立克 :ARG1 (s25d / 人类 :quant (很多) :mod (更))) :aspect state)
    :op2 (s25e / 诱使-01 :ARG0 s25b :ARG1 (s25f / 戴立克) :ARG2 (s25g / 来到-01 :ARG0 s25f :ARG1 (s25h / 剧院 :poss (s25i / 工作 :ARG0 (s25j / individual-person :name (s25jn / name :op1 "塔罗" :op2 "拉"))))) :aspect performance))

# ::snt 26
# sentence level graph:
(and
    :op1 (s26a / 发现-01 :ARG0 (s26b / 戴立克) :ARG1 (s26c / 踪影 :poss (s26d / individual-person :name (s26dn / name :op1 "博士"))) :aspect performance)
    :op2 (s26e / 杀死-01 :ARG0 s26b :ARG1 s26d :aspect performance)
    :op3 (s26f / 舍身取命-01 :ARG0 (s26g / individual-person :name (s26gn / name :op1 "格拉斯")) :ARG1 s26d :aspect performance))

# ::snt 27
# sentence level graph:
(and
    :op1 (s27a / 见-01 :ARG0 (s27b / 戴立克) :ARG1 (s27c / 此令) :aspect performance)
    :op2 (s27d / 攻击-01 :ARG0 (s27e / 戴立克 :mod (刚) :ARG1-of (s27f / 改造-01 :ARG1 s27e)) :ARG1 (s27g / individual-person :name (s27gn / name :op1 "博士")) :aspect performance)
    :op3 (but-91 :ARG1 (s27h / 服从-01 :polarity - :ARG0 (s27i / 他们) :ARG1 (s27j / 指令 :mod (指令))) :ARG2 (s27k / 开火-01 :ARG0 s27i :ARG1 (s27l / 戴立克) :mod (反向)) ))

# ::snt 28
# sentence level graph:
(and
    :op1 (s28a / 加入-01 :ARG0 (s28b / individual-person :name (s28bn / name :op1 "博士")) :ARG1 (s28c / 基因 :poss (s28d / 时间领主)) :temporal (s28e / 时 :op1 (s28f / 协助-02 :ARG0 s28b :ARG1 (s28g / individual-person :name (s28gn / name :op1 "格拉斯")) :ARG2 (s28h / 进入-01 :ARG1 (s28i / 基因工程)))) :mod (悄悄地) :aspect performance)
    :op2 (s28j / 使得-01 :ARG0 s28a :ARG1 (s28k / 有-01 :ARG0 (s28l / 戴立克 :ARG1-of (s28m / 改造-01)) :ARG1 (s28n / 意识 :mod (反抗))) :aspect performance))

# ::snt 29
# sentence level graph:
(and
    :op1 (s29a / 不敌-01 :ARG0 (s29b / 戴立克) :ARG1 (s29c / 火力 :mod (强劲) :ARG1-of? ) :aspect performance)
    :op2 (s29d / 覆没-01 :ARG1 (s29e / 戴立克 :quant (全军)) :degree intensifier :aspect performance)
    :op3 (s29f / 决定-01 :ARG0 (s29g / 一台 :quant 1 :unit (台) :mod (硕果仅存) :ARG1-of (s29h / 戴立克)) :ARG1 (s29i / 逃到-01 :ARG0 s29g :ARG1 (s29j / 时空 :mod (别) :quant 1 :unit (个))) :aspect performance))

# ::snt 30
# sentence level graph:
(and
    :op1 (s30a / 道别-01 :ARG0 (s30b / individual-person :name (s30bn / name :op1 "博士")) :ARG1 (s30c / individual-person :name (s30cn / name :op1 "培" :op2 "罗拉") :mod (等) :mod (人))  :aspect performance)
    :op2 (s30d / 回到-01 :ARG0 (and :op1 s30b :op2 (s30e / individual-person :name (s30en / name :op1 "钟斯"))) :ARG1 (s30f / 底部 :part-of (s30g / 神像 :name (s30gn / name :op1 "自由" :op2 "神像"))) :aspect performance)
    :op3 (s30h / 乘坐-01 :ARG0 s30b :ARG1 (s30i / TARDIS) :ARG2 (s30j / 离开-01 :ARG0 s30b) :aspect performance))

# ::snt 31
# sentence level graph:
(and
    :op1 (s31a / 并非-01 :ARG1 (s31b / 首次-01 :ARG0 (s31c / 戴立克) :ARG1 (s31d / 改造-01 :ARG0 s31c :ARG1 (s31e / 人类) :ARG2 (s31f / 同类 :possessor s31c)) :aspect state))
    :op2 (s31g / 有-01 :ARG0? (s31h / 计划-01 :ARG0 (s31i / 戴立克) :ARG1 (s31j / 此) :ARG1-of? ) :location (s31k / 背水一战 :name (s31kn / name :op1 "《" :op2 "背水" :op3 "一战" :op4 "》")) :aspect state))

# ::snt 32
# sentence level graph:
(and
    :op1 (s32a / 目睹-01 :ARG0 (s32b / individual-person :name (s32bn / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德")) :ARG1 (s32c / 成为-01 :ARG1 s32b :ARG2 (戴立克)) :mod (亲眼) :aspect performance)
    :op2 (s32d / 在 :op1 (系列 :quant 8)))

# ::snt 33
# sentence level graph:
(and
    :op1 (s33a / 首部 :mod (不是) :ARG1-of (s33b / 以-01 :ARG1 (s33c / 背景 :ARG2-of (s33d / 帝国大厦))) :aspect state)
    :op2 (s33e / 到-01 :ARG0 (s33f / individual-person :name (s33fn / name :op1 "博士")) :ARG1 (s33g / 这儿) :temporal (s33h / 早 :op1 (s33i / 1966 :year 1966)) :aspect performance)
    :op3 (s33j / 对手 :ARG1-of (s33k / 是-01 :ARG1 (s33l / 戴立克)) :possessor (s33m / individual-person :name (s33mn / name :op1 "博士")) :aspect state))

# ::snt 34
# sentence level graph:
(and
    :op1 (s34a / 闲聊-01 :ARG0 (s34b / individual-person :name (s34bn / name :op1 "塔罗" :op2 "拉")) :ARG1 (s34c / 认识-01 :ARG0 (s34d / individual-person :name (s34dn / name :op1 "琼斯")) :ARG1 (s34e / individual-person :name (s34en / name :op1 "博士")) :manner (s34f / 如何) ) :aspect performance)
    :op2 (s34g / 指-01 :ARG0 (s34h / individual-person :name (s34hn / name :op1 "琼斯")) :ARG1 (s34i / 相识-01 :ARG0 (and :op1 s34e :op2 s34d) :place (s34j / 医院)) :aspect performance))

# ::snt 35
# sentence level graph:
(and
    :op1 (s35a / 编写-01 :ARG0 (s35b / individual-person :name (s35bn / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特")) :ARG1 (s35c / 剧本 :topic (s35d / 集 :mod (这))) :originally? :aspect performance)
    :op2 (s35e / 出任-01 :ARG0 s35b :ARG1 (s35f / 编剧 :topic (s35g / 眨眼 :name (s35gn / name :op1 "《" :op2 "眨眼" :op3 "》"))) :aspect performance)
    :op3 (s35h / 交由-01 :ARG0? :ARG1 (s35i / 剧本 :mod (这) :poss? ) :ARG2 (s35j / 负责-01 :ARG0 (s35k / 人)) :aspect performance))

# ::snt 36
# sentence level graph:
(and
    :op1 (s36a / 设-01 :ARG1 (s36b / 背景 :mod (这) :poss (s36c / 集 :mod (这))) :temporal (s36d / date-entity :year 1930) :aspect performance)
    :op2 (s36e / 认为-01 :ARG0 (s36f / individual-person :name (s36fn / name :op1 "戴维斯")) :ARG1 (s36g / 侧重-01 :ARG0 (s36h / 系列 :quant 2 :mod (过去)) :ARG1 (s36i / 当代 :op1 (s36j / 未来))) :aspect state)
    :op3 (s36k / 吸引-01 :ARG0 (s36l / 制作-01 :ARG1 (s36m / 剧集 :topic (s36n / 过 :op1 (凡)))) :ARG1 (s36o / 观众 :poss? ) :aspect performance))

# ::snt 37
# sentence level graph:
(and
    :op1 (s37a / 观看-01 :ARG0 (s37b / individual-person :name (s37bn / name :op1 "雷娜")) :ARG1 (s37c / 电影 :mod (怪兽) :temporal (s37d / 旧时) :quant (一些)) :aspect performance)
    :op2 (s37e / 包括-01 :ARG0 s37c :ARG1 (s37f / 科学 :mod (怪人) :temporal (s37g / date-entity :year 1931) :ARG1-of (s37h / 上映-01 :ARG1 (s37i / 科学 :mod (怪人)))) :aspect state)
    :op3 (s37j / 使-01 :ARG0 s37c :ARG1 (s37k / individual-person :name (s37kn / name :op1 "雷娜")) :ARG2 (s37l / 把-01 :ARG1 (s37m / 这集 :mod (这)) :ARG2 (s37n / 大萧条 :mod (时代背景))) :mod (也) :temporal (s37o / 最终) :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / 有-01 :ARG0 (s38b / 集 :mod (这)) :ARG1 (s38c / 出入-01 :ARG1 (s38d / 初稿) :ARG2 (s38e / 剧本 :mod (最终)) :quant (不少)) :aspect state)

# ::snt 39
# sentence level graph:
(and
    :op1 (s39a / 打算-01 :ARG0 (s39b / individual-person :name (s39bn / name :op1 "雷娜")) :ARG1 (s39c / 设-01 :ARG1 (s39d / 背景 :location (s39e / 酒吧)) :aspect performance) :temporal (s39f / 起初) :aspect state)
    :op2 (但-91 :ARG1 (s39g / 认为-01 :ARG0 (s39h / 人 :mod (执行) :ARG1-of? ) :ARG1 (s39i / 爵士乐 :ARG1-of (s39j / 相符-01 :polarity - :ARG2 (s39k / 剧情)) :mod (风格))) :aspect state)
    :op3 (s39l / 改-01 :ARG0 s39b :ARG1 (s39m / 背景) :ARG2 (s39n / 村 :name (s39nn / name :op1 "胡佛" :op2 "村")) :temporal (s39o / 最终) :aspect performance))

# ::snt 40
# sentence level graph:
(and
    :op1 (s40a / 发现-01 :ARG0 (s40b / individual-person :name (s40bn / name :op1 "塔罗" :op2 "拉")) :ARG1 (s40c / 笼子 :mod (一个) :ARG1-of (s40d / 装满-01 :ARG1 (s40e / 失败-01 :ARG1 (s40f / 实验 :mod (改造 :ARG1 戴立克人))))) :place (s40g / 大厦 :name (s40gn / name :op1 "帝国" :op2 "大厦")) :aspect performance)
    :op2 (s40h / 删除-01 :ARG1 (s40i / 情节 :mod (此外) :ARG1-of s40a) :mod (也) :aspect performance))

# ::snt 41
# sentence level graph:
(and
    :op1 (s41a / 取景-01 :ARG0 (s41b / 镜头 :mod (大部份) :quant (很多)) :ARG1 (s41c / 纽约) :aspect performance)
    :op2 (s41d / 包括-01 :ARG0 (s41e / 镜头) :ARG1 (and :op1 (s41f / 中央公园) :op2 (s41g / 帝国大厦) :op3 (s41h / 自由 :op1 (神像))) :aspect state))

# ::snt 42
# sentence level graph:
(and
    :op1 (s42a / 尽管-01 :ARG1 (s42b / 地点 :quant (很多) :ARG1-of (s42c / 拍摄-01 :ARG1? ))) 
    :op2 (s42d / 只用-01 :ARG0 (s42e / individual-person :name (s42en / name :op1 "占士" :op2 "·" :op3 "史唐")) :ARG1 (s42f / 完成-01 :ARG0 s42e :ARG1 (s42g / 外景 :quant (所有)) :duration (s42h / temporal-quantity :quant 3 :unit (天))) :aspect performance))

# ::snt 43
# sentence level graph:
(and
    :op1 (s43a / 取景-01 :ARG0 (s43b / 镜头 :mod (其余)) :ARG1 (s43c / 英国) :aspect performance)
    :op2 (s43d / 位于-01 :ARG1 (s43e / 布特 :name (s43en / name :op1 "布特" :op2 "公园")) :place (s43f / city :name (s43fn / name :op1 "卡迪夫")) :ARG2-of? )
    :op3 (s43g / 充当-01 :ARG0 s43e :ARG1 (s43h / 村 :name (s43hn / name :op1 "胡佛" :op2 "村")) :aspect state)
    :op4 (s43i / 拍摄-01 :ARG1 (s43j / 剧院 :place (s43k / city :name (s43kn / name :op1 "朗" :op2 "达喀尔" :op3 "嫩" :op4 "塔夫"))) :aspect performance))

# ::snt 44
# sentence level graph:
(and
    :op1 (s44a / 实景拍摄-01 :ARG0? :ARG1 (s44b / 这集) :place (s44c / country :name (s44cn / name :op1 "美国")) :aspect performance)
    :op2 (s44d / 考虑-01 :ARG1 (s44e / 需要-02 :ARG0 (s44f / 剧情))) 
    :op3 (s44g / 修改-01 :ARG1 (s44h / 距离 :ARG1-of (s44i / 地标 :quant (一些)))) :aspect performance)

# ::snt 45
# sentence level graph:
(and
    :op1 (s45a / 看到-01 :ARG0 (s45b / individual-person :name? ) ) )

# ::snt 46
# sentence level graph:
(s46a / 相当-01 :ARG1 (s46b / 距离 :poss (s46c / 自由神像 :name (s46cn / name :op1 "自由" :op2 "神像")) :poss? ) :degree (有限) :aspect state)

# ::snt 47
# sentence level graph:
(s47a / 遇到-01 :ARG0 (s47b / 拍摄过程 :mod (这集)) :ARG1 (s47c / 障碍 :quant (一些)) :aspect performance)

# ::snt 48
# sentence level graph:
(but-91
    :ARG1 (s48a / 打算-01 :ARG0 (s48b / individual-person :name (s48bn / name :op1 "雷娜")) :ARG1 (s48c / 停泊-01 :ARG0 s48b :ARG1 (s48d / 屋顶 :part-of (s48e / 剧院 :name (s48en / name :op1 "百老汇" :op2 "剧院"))) :temporal (s48f / 首先)) :aspect state)
    :ARG2 (s48g / 考虑-01 :ARG1 (s48h / 资金 :mod (有限)) :ARG2 (s48i / 改-01 :ARG0 s48b :ARG1 (s48j / 地点) :ARG2 (s48k / 神像 :name (s48kn / name :op1 "自由" :op2 "神像"))) :aspect performance))

# ::snt 49
# sentence level graph:
(and
    :op1 (s49a / 发现-01 :ARG0 (s49b / 剧组) :ARG1 (s49c / 准备-01 :polarity - :ARG1 (s49d / 手套 :mod (特制)) :ARG2 (s49e / individual-person :name (s49en / name :op1 "格拉斯"))) :temporal (s49f / 前 :op1 (s49g / 拍摄-01 :aspect performance)) :aspect performance)
    :op2 (s49h / 道具 :mod (然后) :topic? ) )

# ::snt 50
# sentence level graph:
(and
    :op1 (s50a / 解决-01 :ARG0 (s50b / 剧组) :ARG1 (s50c / 问题 :mod (这)) :purpose? :aspect performance)
    :op2 (s50d / 要求-02 :ARG0 s50b :ARG1 (s50e / 戴上-01 :ARG0 (s50f / 演员) :ARG1 (s50g / 手套 :mod (皮制) :mod (烧焊) :mod (专用))) :aspect performance))

# ::snt 51
# sentence level graph:
(and
    :op1 (s51a / 拍摄-01 :ARG0 (s51b / 剧组) :ARG1 (s51c / 幕 :quant 1 :unit (幕) :location (s51d / 中央公园))) 
    :op2 (s51e / 延迟-01 :ARG1 s51a :ARG2 (s51f / 光线 :quant (不足)) :aspect performance))

# ::snt 52
# sentence level graph:
(and
    :op1 (s52a / 首播-01 :ARG0 (s52b / company :name (s52bn / name :op1 "BBC" :op2 "One")) :ARG1 (s52c / 戴立克的进化 :name (s52cn / name :op1 "《" :op2 "戴" :op3 "立克" :op4 "的" :op5 "进化" :op6 "》")) :temporal (s52d / date-entity :year 2007 :month 4 :day 28) :aspect performance)
    :op2 (s52e / 吸引-01 :ARG0 s52c :ARG1 (s52f / 人 :quant 6970000 :ARG0-of (s52g / 收看-01 :ARG1 s52c))) 
    :op3 (s52h / 排行-01 :ARG0 s52c :ARG1 (s52i / 第 :ord (ordinal-entity :value 7)) :temporal (s52j / 星期 :mod (该))) )

# ::snt 53
# sentence level graph:
(and
    :op1 (s53a / 得分-01 :ARG0 (s53b / 集 :mod (这)) :ARG1 (s53c / 85 :quant 85 :unit (分)) :aspect state)
    :op2 (s53d / 满意-01 :ARG0 (s53e / 影评人) :ARG1 (s53f / 集 :mod (这)) :degree (大致)) )

# ::snt 54
# sentence level graph:
(and
    :op1 (s54a / 给-01 :ARG0 (s54b / individual-person :name (s54bn / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")) :ARG1 (s54c / 集 :mod (这)) :ARG2 (s54d / 不失 :mod (不过)) :quant? :aspect performance)
    :op2 (s54e / 欣赏-01 :ARG0 s54b :ARG1 (and :op1 (s54f / 化学 :mod (反应)) :op2 (s54g / 化妆 :mod (猪 :mod (奴隶))) :op3 (s54h / 化 :ARG1 (戴立克 :mod (人性))))) 
    :op3 (but-91 :ARG1 (s54i / 直言-01 :ARG0 s54b :ARG1 (s54j / 地方 :quant (多) :ARG1-of (s54k / 合理-01 :polarity -))) :ARG2 (s54l / 打-01 :ARG0 s54b :ARG1 (s54m / 折扣 :mod (大)) :aspect performance)))

# ::snt 55
# sentence level graph:
(and
    :op1 (s55a / 给-01 :ARG0 (s55b / 报纸 :name (s55bn / name :op1 "《" :op2 "影音" :op3 "俱乐部" :op4 "》")) :ARG1 (s55c / 集 :mod (这)) :ARG2 (s55d / 评分 :mod (B)) :aspect performance)
    :op2 (s55e / 赞扬-01 :ARG0 (s55f / individual-person :name (s55fn / name :op1 "阿拉斯代尔")) :ARG1 (and :op1 (s55g / 作用 :place (s55h / individual-person :name (s55hn / name :op1 "琼斯"))) :op2 (s55i / 演出 :poss (s55j / 配角 :quant (多)))) :aspect performance)
    :op3 (but-91 :ARG1 (s55k / 表示-01 :ARG0 s55f :ARG1 (s55l / 不解-01 :ARG0 s55f :ARG1 (s55m / 变成-01 :ARG1 (s55n / 人们) :ARG2 (猪 :mod (奴隶))))) :ARG2 (s55o / 认为-01 :ARG0 s55f :ARG1 (s55p / 种族歧视-01 :ARG1 (s55q / 纽约 :temporal (s55r / 1930年代))) :ARG2 (s55s / 故 :reason? ) :aspect state)))

# ::snt 56
# sentence level graph:
(and
    :op1 (s56a / 喜欢-01 :ARG0 (s56b / individual-person :name (s56bn / name :op1 "尼克" :op2 "·" :op3 "里昂斯")) :ARG1 (s56c / 人 :ARG0-of? ) :aspect state)
    :op2 (but-91 :ARG1 (s56d / 指-01 :ARG0 s56b :ARG1 (s56e / 集 :mod (这) :ARG1-of (s56f / 以-01 :ARG2 (s56g / 杀戮 :mod (逃跑)))) :mod (也) :aspect performance) :ARG2 (s56h / 沉闷-01 :ARG1 (s56i / 人) :aspect state)))

# ::snt 57
# sentence level graph:
(and
    :op1 (s57a / 认为-01 :ARG0 (s57b / 作者) :ARG1 (s57c / 有趣-01 :ARG1 (s57d / 事 :ARG1-of (s57e / 加入-01 :ARG1 (s57f / 演员 :mod (美国) :example (and :op1 (s57g / individual-person :name (s57gn / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲")) :op2 (s57h / individual-person :name (s57hn / name :op1 "赖安" :op2 "·" :op3 "卡恩斯")) :op3 (等))))) :aspect state)
    :op2 (s57i / 赞许-01 :ARG0 s57b :aspect performance)
    :op3 (s57j / 书 :name (s57jn / name :op1 "《" :op2 "谁" :op3 "是" :op4 "博士" :op5 "》")))

# ::snt 58
# sentence level graph:
(but-91
    :ARG1 (s58a / 欣赏-01 :ARG0 (s58b / 作者) :ARG1 (and :op1 (s58c / 企图-01 :ARG0 戴立克 :ARG1 (s58d / 改造-01 :ARG0 戴立克 :ARG1 (s58e / 人类))) :op2 (s58f / 设-01 :ARG1 (s58g / 背景 :topic (s58h / 大萧条 :mod (纽约市)))) ) :aspect state)
    :ARG2 (s58i / 认为-01 :ARG0 s58b :ARG1 (s58j / 发挥-01 :ARG0 (s58k / individual-person :name (s58kn / name :op1 "雷娜")) :ARG1 (s58l / 两点 :mod (这)) :polarity - :degree (好好)) :result? (s58m / 故事 :poss? :mod (深度) :polarity -) ) )

# ::snt 59
# sentence level graph:
(s59a / 满意-01 :ARG0 (s59b / 他) :ARG1 (s59c / 集 :mod (这)) :polarity - :degree (太) :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1p)
               (document-creation-time :before s5v)
               (s5v :before s6v)
               (s6v :before s7h)
               (s7h :before s8g)
               (s8g :before s9c)
               (s9c :before s10s)
               (s10s :before s11m)
               (s11m :before s12a)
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
               (s34a :before s35a)
               (s35a :before s36a)
               (s36a :before s37a)
               (s37a :before s38a)
               (s38a :before s39a)
               (s39a :before s40a)
               (s40a :before s41a)
               (s41a :before s42a)
               (s42a :before s43a)
               (s43a :before s44a)
               (s44a :before s45a)
               (s45a :before s46a)
               (s46a :before s47a)
               (s47a :before s48a)
               (s48a :before s49a)
               (s49a :before s50a)
               (s50a :before s51a)
               (s51a :before s52a)
               (s52a :overlap s53a)
               (s53a :overlap s54a)
               (s54a :overlap s55a)
               (s55a :overlap s56a)
               (s56a :overlap s57a)
               (s57a :overlap s58a)
               (s58a :overlap s59a))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s2h)
            (author :full-affirmative s3j)
            (author :full-affirmative s3t)
            (author :full-affirmative s3z)
            (author :full-affirmative s4a)
            (author :full-affirmative s4r)
            (author :full-affirmative s5p)
            (author :full-affirmative s5v)
            (author :full-affirmative s6v)
            (author :full-affirmative s7h)
            (author :full-affirmative s7e)
            (author :full-affirmative s8g)
            (author :full-affirmative s8c)
            (author :full-affirmative s9c)
            (author :full-affirmative s9p)
            (author :full-affirmative s10s)
            (author :full-affirmative s11m)
            (author :full-affirmative s12a)
            (author :full-affirmative s12c)
            (author :full-affirmative s13a)
            (author :full-affirmative s13b)
            (author :neutral-affirmative s13j)
            (author :full-affirmative s14a)
            (author :full-affirmative s14b)
            (author :full-affirmative s15a)
            (author :full-affirmative s15g)
            (author :full-affirmative s16a)
            (author :full-affirmative s16c)
            (author :full-affirmative s17a)
            (author :full-affirmative s17b)
            (author :full-affirmative s18a)
            (author :full-affirmative s18d)
            (author :full-affirmative s18h)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20a)
            (author :full-affirmative s21a)
            (author :full-affirmative s21i)
            (author :full-affirmative s22a)
            (author :full-affirmative s23a)
            (author :full-affirmative s24a)
            (author :full-affirmative s25e)
            (author :full-affirmative s26a)
            (author :full-affirmative s27d)
            (author :full-affirmative s28a)
            (author :full-affirmative s29a)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (author :full-affirmative s32a)
            (author :full-affirmative s33e)
            (author :full-affirmative s34a)
            (author :full-affirmative s35a)
            (author :full-affirmative s36a)
            (author :full-affirmative s37a)
            (author :full-affirmative s38a)
            (author :full-affirmative s39a)
            (author :full-affirmative s40a)
            (author :full-affirmative s41a)
            (author :full-affirmative s42a)
            (author :full-affirmative s43a)
            (author :full-affirmative s44a)
            (author :full-affirmative s46a)
            (author :full-affirmative s47a)
            (author :full-affirmative s48a)
            (author :full-affirmative s49a)
            (author :full-affirmative s50a)
            (author :full-affirmative s51a)
            (author :full-affirmative s52a)
            (author :full-affirmative s53a)
            (author :full-affirmative s54a)
            (author :full-affirmative s55a)
            (author :full-affirmative s56a)
            (author :full-affirmative s57a)
            (author :full-affirmative s58a)
            (author :full-affirmative s59a))
    :coref ((s1e :same-entity s5j)
            (s3d :same-entity s7d)
            (s3q :same-entity s5q)
            (s5d :same-entity s7d)
            (s5q :same-entity s13d)
            (s7d :same-entity s13c)
            (s7f :same-entity s13c)
            (s9h :same-entity s10g)
            (s10g :same-entity s11h)
            (s11h :same-entity s12b)
            (s12b :same-entity s13c)
            (s13c :same-entity s14p)
            (s14d :same-entity s15c)
            (s15b :same-entity s16b)
            (s16b :same-entity s17b)
            (s17b :same-entity s18i)
            (s19c :same-entity s20c)
            (s20c :same-entity s27g)
            (s21b :same-entity s23i)
            (s22b :same-entity s23g)
            (s23g :same-entity s24b)
            (s24b :same-entity s26d)
            (s26d :same-entity s27g)
            (s27g :same-entity s30b)
            (s30b :same-entity s33f)
            (s33f :same-entity s34e)
            (s34d :same-entity s36f)
            (s39b :same-entity s40b)
            (s42e :same-entity s48b)
            (s49e :same-entity s50f)
            (s55f :same-entity s56b)
            (s58b :same-entity s59b))
)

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
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 show; name :op1 "戴"; name :op2 "立克"; name :op3 "的"; name :op4 "进化"; identity-91 :ARG2 集; 集 :part 系列; 系列 :part show; name :op1 "异世"; name :op2 "奇人"; identity-91 :ARG1 show; identity-91 ... (13 more)
  you have, the gold does not: None; None :op1 identity-91; identity-91 :ARG1 集; 集 :ord None; None; None :value 5; 集 :mod show; name :op1 "《"; name :op2 "戴"; name :op3 "立克"; name :op4 "的"; name :op5 "进化"; name :op6 "》"; 系列 :part 集 ... (12 more)
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; 出演-00; 出演-00 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 人; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; identity-91 :aspect state; individual-person :subtraction and ... (22 more)
  you have, the gold does not: None; None :ARG1 have-91; have-91 :ARG1 individual-person; 演-01 :ARG0 individual-person; 演-01; 演-01 :ARG1 人; 人 :mod None; None; have-91 :ARG2 戏份; 重-01 :ARG1 戏份; 重-01; 重-01 :ARG1 戏份; 重-01 :degree intensifier; have-91 :mod None ... (7 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: and; and :op1 继承-01; 集 :mod 这; 这; name :op1 "戴"; name :op2 "立克"; name :op3 "在"; name :op4 "曼哈顿"; and :op2 讲述-01; 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 试图-01 :ARG0 ethnic-group; ethnic-group ... (25 more)
  you have, the gold does not: None; None :op1 继承-01; 集 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; name :op1 "《"; name :op2 "戴"; name :op3 "立克"; name :op4 "在"; name :op5 "曼哈顿"; name :op6 "》"; None :op2 讲述-01; 讲述-01 :ARG1 试图-01 ... (31 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: and; and :op1 吸引-02; 吸引-02; 吸引-02 :ARG0 集; 集 :mod 这; 这; 吸引-02 :ARG1 人; 人 :mod 共; 共; 吸引-02 :ARG2 收看-01; 收看-01; 收看-01 :aspect performance; 吸引-02 :temporal 最终; 最终 ... (7 more)
  you have, the gold does not: None; None :op1 吸引-01; 吸引-01; 吸引-01 :ARG0 集; 集 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 吸引-01 :ARG1 人; 观看-01 :ARG0 人; 观看-01; 观看-01 :ARG1 集; 吸引-01 :mod None; None ... (6 more)
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: and :op2 博士; 博士; 到-01 :ARG1 city; 落成-01 :ARG0 building; name :op1 "帝国大厦"
  you have, the gold does not: name :op1 "博士"; and :op2 individual-person; individual-person; individual-person :name name; 到-01 :goal city; 落成-01 :ARG1 building; name; name :op1 "帝国"; name :op2 "大厦"
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91; but-91 :ARG2 出现-01; name :op1 "中央公园"; 失踪-01 :ARG0 人口; 失踪-01; 失踪-01 :aspect state; 人口 :quant 大量; 大量
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 出现-01; name :op1 "中央"; name :op2 "公园"; 人口 :mod None; None; 人口 :quant None; None
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG0 博士; 博士; 发现-01 :ARG1 and; and; and :op1 余下-01; 余下-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; person ... (15 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 发现-01 :ARG1 余下-01; 人 :refer-person 3rd; 人 :refer-number plural; 人 :mod None; None; 余下-01 :temporal None; None; None :op1 show ... (12 more)
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: consecutive; consecutive :op1 掳走-01; 掳走-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 势力 :mod person; 壮大-01 :aspect process; consecutive :op2 合成-01; 合成-01 :ARG0 person; 具-01 :aspect state; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name ... (3 more)
  you have, the gold does not: None; None :op1 掳走-01; 掳走-01 :ARG0 他们; 他们; 势力 :possessor 他们; None :op2 合成-01; 合成-01 :ARG0 他们; 人 :mod None; None; 合成-01 :mod None; None
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: consecutive; consecutive :op1 改造-01; 改造-01 :ARG0 person; person; person :refer-number plural; person :refer-person 3rd; 改造-01 :ARG1 人类; 人类; 人类 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 名; 名; identity-91 :ARG1 人类 ... (20 more)
  you have, the gold does not: None; None :op1 改造-01; 改造-01 :ARG0 他们; 他们; 改造-01 :ARG1 individual-person; individual-person :mod None; None; individual-person :ord None; None; None :value 1; 人类-00? :ARG1 individual-person; 人类-00?; 改造-01 :result 人; 人 :mod None ... (8 more)
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: and; and :op1 称-02; 称-02 :ARG1 感觉-01; 感觉-01; 感觉-01 :ARG0 individual-person; 感觉-01 :ARG1 体验; 体验; 体验 :mod 前所未有; 前所未有; identity-91 :ARG1 体验; identity-91; identity-91 :ARG0 感情; identity-91 :aspect state; 体验 :possessor ethnic-group ... (48 more)
  you have, the gold does not: None; None :op1 称-02; 称-02 :ARG1 成为-01; 成为-01; 成为-01 :ARG0 individual-person; 成为-01 :ARG1 人; 人 :mod None; None; 成为-01 :temporal None; None; None :op1 成为-01; 成为-01 :aspect performance; None :op2 None; None ... (20 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 打算-01 :ARG0 person; 人 :example and; and; and :op1 individual-person; and :op2 等; 等; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 合成-01 :aspect process; 打算-01 :purpose thing; thing ... (3 more)
  you have, the gold does not: 打算-01 :ARG0 individual-person; name :op1 "他"; None :ARG2 人; None; None :ARG1 None; None; None :op1 individual-person; individual-person; individual-person :name name; None :op2 None; None; 人 :mod None; None; 合成-01 :aspect performance ... (5 more)
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01 :aspect performance; and :op2 协助-02; 人 :quant 众; 众
  you have, the gold does not: None; None :op1 同意-01; 同意-01 :aspect state; None :op2 利用-01; 利用-01; 利用-01 :ARG0 博士; 利用-01 :ARG1 协助-02; 人 :refer-number plural; 人 :mod None; None; 利用-01 :aspect performance
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; 回到-01 :ARG1 city-district; city-district; city-district :name name; consecutive :op2 告诉-01; and :op1 博士; 博士; 发动-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 发动-01 :ARG1 袭击 ... (21 more)
  you have, the gold does not: None; None :ARG1 告诉-01; and :op1 individual-person; name :op1 "博士"; 发动-01 :ARG0 戴立克; 戴立克; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :quant 1; 袭击-01 :unit None; None; 发动-01 :aspect performance; individual-person; individual-person :name name ... (14 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; 杀害-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; and :op2 带到-01; 带到-01 :ARG0 ethnic-group; 带到-01 :ARG1 博士; 博士; 带到-01 :ARG2 实验室; 实验室 :unit 个; 个 ... (4 more)
  you have, the gold does not: None; None :op1 杀害-01; 杀害-01 :ARG0 戴立克; 戴立克; 杀害-01 :mod None; None; None :op2 带到-01; 带到-01 :ARG0 戴立克; 戴立克; 戴立克 :mod None; None; 带到-01 :ARG1 individual-person; name :op1 "博士"; 带到-01 :goal 实验室 ... (9 more)
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and; and :op1 继续-01; 继续-01; 继续-01 :ARG0 individual-person; 继续-01 :ARG1 游说-01; 游说-01 :ARG1 博士; 博士; 计划 :mod 合成-01; 合成-01; 合成-01 :aspect process; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01 ... (43 more)
  you have, the gold does not: None; None :op1 游说-01; 游说-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 计划 :topic None; None; None :ARG1 人; 人; 游说-01 :aspect activity; None :op2 指-01; 指-01; 指-01 :ARG0 individual-person ... (26 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01 :ARG0 博士; 博士; 同意-01 :aspect state; and :op2 协助-02; 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 individual-person; name :op1 "格拉斯"; 协助-02 :ARG2 注入-01; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna ... (22 more)
  you have, the gold does not: None; None :op1 同意-01; 同意-01 :ARG0 individual-person; name :op1 "博士"; 同意-01 :aspect performance; None :op2 协助-01; 协助-01; 协助-01 :ARG0 individual-person; 协助-01 :ARG1 注入-01; 注入-01 :ARG0 individual-person; 注入-01 :ARG1 地球人; 地球人; 地球人 :mod None; None ... (16 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and; and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and; and ... (56 more)
  you have, the gold does not: None; None :op1 解释-01; 解释-01 :ARG1 工程; 工程 :mod None; None; 工程 :needs? 需要-02; 需要-02; 需要-02 :ARG0 工程; 需要-02 :ARG2 能源; 能源; 能源 :quant None; None; 解释-01 :aspect state; None :op2 建立-01 ... (29 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: and; and :op1 完成-01; 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :mod 已; 已; 完成-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 等待-01; 等待-01 :ARG0 人; 人 ... (10 more)
  you have, the gold does not: None; None :op1 完成-01; 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 完成-01 :mod None; None; 完成-01 :aspect performance; None :op2 等待-01; 等待-01 :ARG0 众人; 众人; 来临-01 :ARG1 耀斑; 等待-01 :aspect activity ... (7 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01; 变成-01 :ARG0 人类; 变成-01 :aspect process ... (33 more)
  you have, the gold does not: None; None :ARG1 动-01; 动-01; 动-01 :ARG0 其余; 其余 :mod None; None; 动-01 :ARG1 手脚; 手脚; 手脚 :mod None; None; 动-01 :mod None; None; 动-01 :aspect performance; None :ARG2 怀疑-01 ... (15 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; person; person :refer-number plural; person :refer-person 3rd; 制伏-00 :ARG1 individual-person; 制伏-00 :temporal 同时; 同时; 制伏-00 :mod 还; 还; 制伏-00 :aspect performance
  you have, the gold does not: None; None :op1 制伏-01; 制伏-01; 制伏-01 :ARG0 他们; 他们; 制伏-01 :ARG1 individual-person; 制伏-01 :mod None; None; 制伏-01 :mod None; None; 制伏-01 :aspect performance
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; consecutive; consecutive :op1 明白-01; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 博士; 指示-02 :aspect performance; 指示-02 :place city-district; city-district; city-district :name name; 明白-01 :aspect state; 明白-01 :temporal 终于 ... (10 more)
  you have, the gold does not: None; None :op1 明白-01; 明白-01 :ARG1 指示-01; 指示-01; 指示-01 :ARG0 individual-person; name :op1 "博士"; 指示-01 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "琼斯"; 指示-01 :location 村; 村; 村 :name name; 明白-01 :mod None ... (17 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01; 赶到-01 :ARG0 博士; 博士; 赶到-01 :ARG1 天台; 天台; 赶到-01 :temporal 时; 时; 时 :mod 这; 这; 赶到-01 :mod 也; 也; 赶到-01 :aspect performance ... (20 more)
  you have, the gold does not: None; None :op1 拆-01; 拆-01; 拆-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 拆-01 :ARG1 接收器; 接收器 :mod None; None; 拆-01 :mod None; None; 拆-01 :mod None ... (7 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01; 派出-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 派出-01 :ARG1 奴隶; 奴隶 :mod 猪; 派出-01 :ARG1 试图-01; 试图-01; 试图-01 :ARG0 奴隶; 试图-01 :ARG1 杀掉-01 ... (16 more)
  you have, the gold does not: None; None :op1 杀掉-01; 杀掉-01 :ARG0 猪; 猪 :ARG0-of? 奴隶; 杀掉-01 :ARG1 individual-person; name :op1 "博士"; 杀掉-01 :aspect performance; None :op2 相救-00; individual-person; individual-person :name name; 相救-00 :ARG1 individual-person; 相救-00 :temporal 下; 下; 下 :op1 出手-01 ... (3 more)
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: consecutive; consecutive :op1 醒来-01; 醒来-01 :ARG0 博士; 博士; 醒来-01 :temporal 后; 后; 后 :ARG0 不久; 醒来-01 :aspect state; consecutive :op2 意识-01; 意识-01 :ARG0 博士; 改造-01 :ARG1 人们; 人们; 改造-01 :ARG2 ethnic-group; ethnic-group ... (5 more)
  you have, the gold does not: None; None :op1 醒来-01; 醒来-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 醒来-01 :temporal None; None; None :op1 不久; 醒来-01 :aspect performance; None :op2 意识-01; 意识-01 :ARG0 individual-person; 改造-01 :ARG0 戴立克; 戴立克 ... (8 more)
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 深信-01 :ARG0 博士; 博士; 深信-01 :ARG1 改造-01; 改造-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 改造-01 :ARG1 人类; 人类; 人类 :quant 更多; 更多 ... (17 more)
  you have, the gold does not: None; None :ARG1 诱使-01; 诱使-01; 诱使-01 :ARG0 individual-person; name :op1 "博士"; 诱使-01 :ARG1 戴立克; 戴立克; 诱使-01 :ARG2 来到-01; 剧院 :place village; village; village :name name; 诱使-01 :aspect performance; None :ARG2 深信-01; 深信-01 :ARG0 individual-person ... (14 more)
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 试图-01 :ARG1 杀死-01; 杀死-01 :ARG0 ethnic-group; 杀死-01 :ARG1 博士; 博士; 试图-01 :temporal 后; 后 ... (14 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG0 戴立克; 戴立克; 踪影 :possessor None; None; None :name name; name :op1 "博士"; 发现-01 :temporal None; None; None :op1 发现-01; 发现-01 :aspect performance; None :op2 杀死-01; 杀死-01 :ARG0 戴立克 ... (21 more)
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91; but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01; 见-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01 ... (23 more)
  you have, the gold does not: None; None :op1 攻击-01; 攻击-01 :ARG0 戴立克; 戴立克; 戴立克 :mod None; None; 改造-01 :ARG1 戴立克; 攻击-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 攻击-01 :mod None; None; 攻击-01 :aspect performance ... (14 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG2 加入-02; 加入-02 :ARG0 博士; 博士; 加入-02 :ARG2 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :causer have-91; have-91; have-91 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name ... (20 more)
  you have, the gold does not: None; None :ARG1 有-01; 有-01; 有-01 :ARG0 戴立克; 戴立克; 改造-01 :ARG1 戴立克; 有-01 :ARG1 意识; 意识 :mod None; None; 有-01 :aspect state; None :ARG2 加入-02; 加入-02 :ARG0 individual-person; name :op1 "博士"; 加入-02 :ARG1 基因 ... (11 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01; 不敌-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 强劲 ... (19 more)
  you have, the gold does not: None; None :op1 敌-01; 敌-01; 敌-01 :ARG0 戴立克; 戴立克; 敌-01 :ARG1 火力; 火力 :mod None; None; 敌-01 :polarity -; 敌-01 :aspect performance; None :op2 袭击-01; 袭击-01; 袭击-01 :ARG0 戴立克; 袭击-01 :ARG1 覆没-01 ... (21 more)
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive; consecutive :op1 道别-01; 道别-01 :ARG0 and; and; and :op1 博士; 博士; and :op2 individual-person; 人 :example and; and; and :op1 individual-person; and :op2 等; 等; consecutive :op2 回到-01; 回到-01 :ARG0 and ... (13 more)
  you have, the gold does not: None; None :op1 道别-01; 道别-01 :ARG0 individual-person; name :op1 "博士"; None :ARG2 人; None; None :ARG1 None; None :op1 individual-person; None :op2 None; None; None :op2 回到-01; 回到-01 :ARG0 s30and; s30and; s30and :op1 individual-person ... (15 more)
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 改造-01; 改造-01; 改造-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴" ... (29 more)
  you have, the gold does not: empty
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 成为-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女子; 女子; 女子 :mod 神秘; 神秘; identity-91 :aspect state; 成为-01 :ARG1 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克" ... (3 more)
  you have, the gold does not: None; None :op1 目睹-01; 目睹-01 :ARG0 individual-person; 成为-01 :ARG1 戴立克; 戴立克; 目睹-01 :mod None; None; 目睹-01 :temporal None; None; None :op1 集; 集; 集 :quant 1; 系列 :part 集; 系列 ... (4 more)
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 剧集; 剧集; show :part 剧集; show; show :name name; name; name :op1 异世 ... (52 more)
  you have, the gold does not: empty
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 问-01; 问-01 :ARG0 individual-person; 问-01 :ARG1 认识-01; 认识-01 :ARG1 博士; 博士; 认识-01 :manner umr-unknown; umr-unknown; 认识-01 :aspect state; 问-01 :ARG2 individual-person; 问-01 :temporal 时; 时; 时 :op1 闲聊-01 ... (41 more)
  you have, the gold does not: None; None :op1 闲聊-01; 闲聊-01 :ARG0 individual-person; name :op1 "塔罗"; name :op2 "拉"; 闲聊-01 :ARG1 认识-01; 认识-01 :ARG1 individual-person; name :op1 "博士"; 闲聊-01 :aspect performance; None :op2 指-01; 指-01; 指-01 :ARG0 individual-person; individual-person; individual-person :name name ... (7 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91; but-91 :ARG1 编写-01; show :part 剧本; name :op1 "戴"; name :op2 "立克"; name :op3 "的"; name :op4 "进化"; 编写-01 :mod 原本; 原本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 出任-01 :ARG1 编剧-00; 编剧-00 ... (21 more)
  you have, the gold does not: None; None :ARG1 编写-01; 剧本 :topic show; name :op1 "《"; name :op2 "戴"; name :op3 "立克"; name :op4 "的"; name :op5 "进化"; name :op6 "》"; None :ARG2 出任-01; 出任-01 :ARG1 编剧; 编剧; 编剧 :topic show; name :op1 "《" ... (5 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and; and :op1 安排-01; 安排-01; 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 背景; 背景 :possessor 集; 集; 集 :mod 这; 这; 设在-01 :ARG2 date-entity; date-entity; date-entity :year 1930 ... (44 more)
  you have, the gold does not: empty
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :mod 怪兽; 怪兽; 电影 :temporal 旧时; 旧时; 电影 :quant 一些; 一些; 包括-01 :ARG0 电影; 包括-01; 包括-01 :ARG1 work-of-art; work-of-art; work-of-art :name name; name; name :op1 "科学"; name :op2 "怪人" ... (29 more)
  you have, the gold does not: None; None :op1 观看-01; 电影 :mod None; None; 电影 :mod None; None; 电影 :quant None; None; 观看-01 :mod None; None; 观看-01 :aspect performance; None :op2 上映-01; 上映-01 :ARG1 科学; 科学 ... (18 more)
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91; have-91 :ARG0 and; and; and :op1 稿; 稿; 集 :part 稿; 集 :mod 这; 这; 稿 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; and :op2 剧本; 剧本; 剧本 :mod 最终 ... (5 more)
  you have, the gold does not: 有-01; 有-01 :ARG0 初稿; 初稿; 集 :part 初稿; 集 :mod None; None; 初稿 :mod None; None; 初稿 :mod None; None; 有-01 :ARG1 出入; 出入 :quant None; None; 有-01 :aspect state
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; but-91; but-91 :ARG1 打算-01; 打算-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG0 individual-person; 设在-01 :ARG1 背景; 设在-01 :ARG2 内; 内 :op1 酒吧; 酒吧; 设在-01 :aspect state ... (43 more)
  you have, the gold does not: None; None :ARG1 打算-01; 打算-01 :ARG1 设-01; 设-01; 设-01 :ARG1 背景; 设-01 :ARG3 s39x酒吧; s39x酒吧; s39x酒吧 :place 内; 打算-01 :mod None; None; None :ARG2 认为-01; 认为-01 :ARG1 不相符-01; 不相符-01; 不相符-01 :ARG1 风格 ... (6 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 删除-01; 删除-01 :ARG1 情节; 情节; 发现-01 :ARG0 情节; 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "塔罗拉" ... (30 more)
  you have, the gold does not: empty
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: and; and :op1 取景-01; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 镜头 :quant 大部份; 大部份; 集 :part 镜头; 集; 集 :mod 这; 这; 包括-01 :ARG1 and; and ... (11 more)
  you have, the gold does not: None; None :op1 取景-01; 取景-01 :ARG0 镜头; 镜头 :quant None; None; 镜头 :mod None; None; 取景-01 :aspect performance; None :op2 包括-01; 包括-01 :ARG1 None; 包括-01 :aspect performance; None :op1 park; name :op1 "中央"; name :op2 "公园" ... (7 more)
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 众多-01; 众多-01 :ARG0 地点; 地点; 拍摄-01 :place 地点; 拍摄-01; 拍摄-01 :aspect habitual; 众多-01 :aspect state; but-91 :ARG1 完成-01; 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name ... (24 more)
  you have, the gold does not: empty
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 取景-01; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 其余; 其余 :part 镜头; and :op2 充当-01; 充当-01 :ARG1 park; 位于-01 :ARG0 park; 位于-01 ... (12 more)
  you have, the gold does not: None; None :op1 取景-01; 取景-01 :ARG0 镜头; 镜头 :mod None; None; 取景-01 :aspect performance; None :op2 充当-01; 充当-01 :ARG0 park; park :place city; 充当-01 :ARG1 村; 村; 村 :name name; None :op3 拍摄-01; 剧院 :place 朗 ... (6 more)
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01 :ARG1 实景; 实景; 集 :part 实景; 集; 集 :mod 这; 这; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; 修改-01; 修改-01 :ARG1 距离; identity-91 :ARG0 距离; identity-91 ... (14 more)
  you have, the gold does not: None; None :ARG1 拍摄-01; 拍摄-01 :ARG1 这集; 这集; 拍摄-01 :aspect performance; None :ARG2 修改-02; 修改-02; 修改-02 :ARG0 一些; 修改-02 :ARG1 距离; 地标 :part 距离; 修改-02 :mod None; None; 修改-02 :aspect performance
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and; and :op1 看到-01; name :op1 "帝国大厦"; 看到-01 :place city-district; city-district; city-district :name name; name; name :op1 "胡佛" ... (30 more)
  you have, the gold does not: None; None :op1 看到-01; 看到-01 :ARG0 村; 村; 村 :mod None; None; name :op1 "帝国"; name :op2 "大厦"; 看到-01 :place 剧中; 剧中; 看到-01 :mod None; None; 看到-01 :aspect performance; None :op2 距离-01 ... (9 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; but-91; but-91 :ARG1 有限-01; 有限-01; 有限-01 :ARG1 距离-01; 距离-01 :ARG0 and; and; and :op1 work-of-art; work-of-art; work-of-art :name name; name ... (22 more)
  you have, the gold does not: None; None :ARG1 相当-01; 相当-01; 相当-01 :ARG1 距离; 距离; 神像 :part 距离; 神像; 距离 :mod None; None; 距离 :mod None; None; 相当-01 :place None; None; 相当-01 :aspect state ... (10 more)
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 障碍 :quant 一些; 一些; 遇到-01 :duration 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 集; 集 :mod 这; 这; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 拍摄过程; 拍摄过程; 集 :part 拍摄过程; 集 :mod None; None; 障碍 :quant None; None; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 but-91; but-91; but-91 :ARG1 打算-01; 停泊-01 :ARG0 ship; ship; ship :name name; name :op1 "TARDIS"; name ... (22 more)
  you have, the gold does not: None; None :op1 问题; 问题 :mod None; None; None :op2 None; None; None :ARG1 打算-01; 停泊-01 :ARG0 TARDIS; TARDIS; None :ARG2 考虑到-01; 考虑到-01; 考虑到-01 :ARG1 资金; 资金 :mod None; None ... (9 more)
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 发现-01; 手套 :possessor individual-person; 手套 :mod 特制; 特制; 准备-01 :aspect performance; 发现-01 :aspect state ... (14 more)
  you have, the gold does not: None; None :op1 问题; 问题 :mod None; None; None :op2 发现-01; 准备-01 :polarity -; 手套 :mod None; None; 手套 :topic individual-person; 发现-01 :temporal None; None; None :op1 拍摄-01; 拍摄-01 :ARG1 手套; 发现-01 :aspect performance
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 要求-01 :ARG1 演员; 要求-01 :ARG2 戴上-01; 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01; 专用-01 :ARG2 烧焊; 烧焊; 专用-01 :aspect state; 戴上-01 :aspect process; 要求-01 :purpose 解决-01; 问题 :mod 这 ... (5 more)
  you have, the gold does not: 要求-02; 要求-02 :ARG0 剧组; 要求-02 :ARG1 戴上-01; 手套 :mod None; None; 手套 :mod None; None; 手套 :mod None; None; 要求-02 :mod None; None; 要求-02 :purpose 解决-01; 问题 :mod None; None ... (1 more)
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and; and :op1 难题; 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 幕; 幕; 幕 :quant 1 ... (15 more)
  you have, the gold does not: None; None :op1 难题; 难题 :topic 拍摄; 拍摄; None :op2 延迟-01; 延迟-01 :ARG0 s51x幕; s51x幕; 中央公园 :part s51x幕; 中央公园; s51x幕 :quant 1; s51x幕 :unit None; None; 延迟-01 :ARG1 拍摄-01; 拍摄-01 :ARG1 s51x幕 ... (6 more)
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: and; and :op1 首播-01; 首播-01 :ARG0 company; company; company :name name; 首播-01 :ARG1 show; show; show :name name; name :op1 "戴"; name :op2 "立克"; name :op3 "的"; name :op4 "进化"; and :op2 吸引-02; 吸引-02 ... (20 more)
  you have, the gold does not: None; None :op1 首播-01; 首播-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《"; name :op2 "戴"; name :op3 "立克"; name :op4 "的"; name :op5 "进化"; name :op6 "》"; 首播-01 :ARG1 country; country; country :name name ... (21 more)
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 得分-00; 得分-00; 得分-00 :ARG0 集; 集 :mod 这; 这; 得分-00 :aspect performance; identity-91 :ARG2 score-entity; score-entity :value 85; score-entity :unit 分; 分; identity-91 :aspect state ... (7 more)
  you have, the gold does not: None; None :op1 得分-01; 得分-01; 得分-01 :ARG0 集; 集 :mod None; None; 得分-01 :ARG1 score-entity; score-entity :quant 85; 得分-01 :topic 指数; 指数 :mod None; None; 得分-01 :aspect state; None :op2 满意-01; 集 ... (3 more)
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: and; and :op1 给-01; name :op1 "特"; name :op2 "拉维斯"; name :op3 "·"; name :op4 "费科"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 company; company; company :name name; name; name :op1 "IGN"; 给-01 :ARG1 集 ... (64 more)
  you have, the gold does not: None; None :op1 给-01; name :op1 "《"; name :op2 "IGN"; name :op3 "》"; name :op4 "的"; name :op5 "特"; name :op6 "·"; name :op7 "拉维斯"; name :op8 "·"; name :op9 "费科"; 给-01 :ARG1 评分; 评分; 评分 :ARG1 集 ... (37 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: and; and :op1 给-01; 给-01 :ARG0 individual-person; name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 newspaper; newspaper; newspaper :name name; name :op1 "影音"; name :op2 "俱乐部"; newspaper :ARG1 identity-91; identity-91 ... (95 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 给-01; 给-01 :ARG0 报纸; 报纸 :name name; name :op1 "《"; name :op2 "影音"; name :op3 "俱乐部"; name :op4 "》"; 给-01 :ARG1 评分; 评分; 评分 :ARG1 集; 集 :mod None ... (26 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and; and :op1 喜欢-01; name :op1 "尼克"; name :op2 "·"; name :op3 "里昂斯"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 magazine; magazine; magazine :name name; name; name :op1 "DVD"; name :op2 "Talk"; 人 :mod ethnic-group ... (32 more)
  you have, the gold does not: None; None :ARG1 喜欢-01; name :op1 "《"; name :op2 "DVD"; name :op3 "Talk"; name :op4 "》"; name :op5 "的"; name :op6 "尼克"; name :op7 "·"; name :op8 "里昂斯"; 人 :mod None; None; None :ARG2 指-01; 指-01 ... (9 more)
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and; and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; book; book :name name; name :op1 "谁"; name :op2 "是"; name :op3 "博士"; identity-91 :ARG1 book; identity-91 ... (37 more)
  you have, the gold does not: None; None :op1 认为-01; 认为-01; 认为-01 :ARG0 作者; 认为-01 :ARG1 是-01; 是-01; 是-01 :ARG1 加入-01; 加入-01; 加入-01 :ARG0 演员; 演员 :mod None; None; 加入-01 :ARG1 individual-person; 是-01 :ARG2 事; 事 :mod None ... (5 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: but-91; but-91 :ARG1 欣赏-01; 欣赏-01 :ARG1 and; and; and :op1 企图-01; 企图-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 改造-01 :aspect process; 企图-01 :aspect state; and :op2 设在-01; 设在-01 ... (25 more)
  you have, the gold does not: None; None :ARG1 欣赏-01; 欣赏-01 :ARG1 企图-01; 企图-01 :ARG0 戴立克; 戴立克; 企图-01 :mod None; None; 企图-01 :aspect performance; None :ARG2 认为-01; 发挥-01 :polarity -; 发挥-01 :mod None; None; 发挥-01 :ARG1 两点; 两点 ... (1 more)
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 集 :mod 这; 这; 满意-01 :mod 总括而言; 总括而言
  you have, the gold does not: 满意-01 :ARG0 他; 他; 集 :mod None; None; 满意-01 :polarity -; 满意-01 :mod None; None; 满意-01 :mod None; None
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (author :full-affirmative identity-91(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 扮演-01(s2)); (author :full-affirmative 重-02(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (author :full-affirmative 改造-01(s3)); (author :full-affirmative 试图-01(s3)); (author :full-affirmative 合作-01(s3)); (author :full-affirmative 阻止-02(s3)); (author :full-affirmative 讲述-01(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (individual-person(s2) :same-entity individual-person(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (吸引-02(s4) :overlap 为主-01(s4)) ... (660 more)
  you have, the gold does not: (date-entity(s1) :overlap 播放-01(s1)); (播放-01(s1) :after date-entity(s1)); (date-entity(s1) :same-entity date-entity(s1)); (individual-person(s2) :same-entity individual-person(s2)); (继承-01(s3) :after 播放-01(s1)); (show(s3) :same-entity show(s3)); (吸引-01(s4) :after 继承-01(s3)); (author :full-affirmative 吸引-01(s4)); (提到-01(s5) :after 吸引-01(s4)); (发现-01(s7) :after 提到-01(s5)); (改造-01(s9) :after 发现-01(s7)); (打算-01(s11) :after 改造-01(s9)); (author :neutral-affirmative 化解-01(s13)); (author :neutral-affirmative 需要-02(s17)); (author :full-affirmative 完成-01(s18))

### Differences between run 2 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 show; show; show :name name; name :op1 "戴"; name :op2 "立克"; name :op3 "的"; name :op4 "进化"; identity-91 :ARG2 集; 集 :part 系列; 系列 :part show; show; show :name name ... (12 more)
  you have, the gold does not: identity-91 :ARG1 集; 集 :name name; name :op1 "《"; name :op2 "戴"; name :op3 "立克"; name :op4 "的"; name :op5 "进化"; name :op6 "》"; 系列 :part 集; 系列 :quant 3; 系列 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《" ... (6 more)
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; 出演-00; 出演-00 :ARG1 individual-person; individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 人; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克" ... (42 more)
  you have, the gold does not: have-91 :ARG1 individual-person; individual-person :mod 人; 人 :mod None; None; have-91 :ARG2 戏份
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 集 :mod 这; 这; 继承-01 :ARG1 show; show; show :name name; name :op1 "戴"; name :op2 "立克"; name :op3 "在"; name :op4 "曼哈顿"; 继承-01 :aspect performance; 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 试图-01 :ARG0 ethnic-group ... (27 more)
  you have, the gold does not: 集 :mod None; None; 继承-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《"; name :op2 "戴"; name :op3 "立克"; name :op4 "在"; name :op5 "曼哈顿"; name :op6 "》"; 继承-01 :aspect state; 讲述-01 :ARG1 试图-01; 试图-01 :ARG0 戴立克 ... (21 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: and; and :op1 吸引-02; 吸引-02; 吸引-02 :ARG0 集; 集 :mod 这; 这; 吸引-02 :ARG1 人; 人 :mod 共; 共; 吸引-02 :ARG2 收看-01; 收看-01 :aspect performance; 吸引-02 :temporal 最终; 最终; 吸引-02 :aspect performance ... (7 more)
  you have, the gold does not: None; None :op1 吸引-01; 吸引-01; 吸引-01 :ARG0 集; 集 :mod None; None; 吸引-01 :ARG1 人; 收看-01 :ARG0 人; 收看-01 :ARG1 集; 吸引-01 :mod None; None; 吸引-01 :aspect performance; None :op2 评价-01; 评价-01 ... (7 more)
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 集 :mod 上; 上; 提到-01 :ARG1 到-01; 到-01; 到-01 :ARG0 and; and :op2 博士; 博士; 到-01 :ARG1 city; city; city :name name; name :op1 "纽约"; city :temporal date-entity; 到-01 :purpose 见证-01; 落成-01 :ARG0 building ... (7 more)
  you have, the gold does not: 集 :mod None; None; 提到-01 :ARG1 见证-01; name :op1 "博士"; and :op2 individual-person; individual-person; individual-person :name name; 落成-01 :ARG1 帝国大厦; 帝国大厦; 见证-01 :temporal 纽约; 纽约; 纽约 :temporal date-entity
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91; but-91 :ARG2 出现-01; 出现-01 :ARG0 park; park; park :name name; name; name :op1 "中央公园"; 失踪-01 :ARG0 人口; 失踪-01 :aspect state; 人口 :quant 大量; 大量
  you have, the gold does not: None; None :ARG2 出现-01; 出现-01 :ARG0 中央公园; 中央公园; 人口 :quant None; None; 失踪-01 :ARG1 人口
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG0 博士; 博士; 发现-01 :ARG1 and; and; and :op1 余下-01; 余下-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; identity-91 :aspect state ... (13 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 发现-01 :ARG1 余下-01; 人 :possessor person; 余下-01 :location 背水一战; 背水一战; None :op2 逃亡-01; 逃亡-01 :ARG0 戴立克; 戴立克; 时代 :mod None ... (1 more)
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: consecutive; consecutive :op1 掳走-01; 掳走-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 势力 :mod person; 壮大-01 :aspect process; consecutive :op2 合成-01; 合成-01 :ARG0 person; 具-01 :ARG0 人; 具-01; 具-01 :ARG1 智慧; 智慧 ... (9 more)
  you have, the gold does not: None; None :op1 掳走-01; 掳走-01 :ARG0 他们; 他们; 壮大-01 :ARG0 他们; 他们; None :op2 合成-01; 合成-01 :ARG0 他们; 他们; 具 :ARG1 人; 具; 具 :ARG0-of? None; 人 :mod None; None ... (2 more)
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: consecutive; consecutive :op1 改造-01; 改造-01 :ARG0 person; person; person :refer-number plural; person :refer-person 3rd; 人类 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 名; 名; identity-91 :ARG1 人类; identity-91; identity-91 :ARG0 individual-person ... (18 more)
  you have, the gold does not: None; None :op1 改造-01; 改造-01 :ARG0 他们; 他们; 人类 :quant 1; 人类 :unit None; None; 人类 :mod None; None; 人类 :mod None; None; None :name individual-person; 改造-01 :ARG2 戴立克人; 戴立克人 ... (7 more)
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: and; and :op1 称-02; 称-02; 称-02 :ARG0 individual-person; 称-02 :ARG1 感觉-01; 体验 :mod 前所未有; 前所未有; identity-91 :ARG1 体验; identity-91; identity-91 :ARG0 感情; 感情; identity-91 :aspect state; 体验 :possessor ethnic-group; ethnic-group ... (49 more)
  you have, the gold does not: None; None :op1 称-01; 称-01; 称-01 :ARG0 individual-person; 称-01 :ARG1 当上-01; 当上-01 :ARG1 individual-person; 当上-01 :ARG2 None; None; 称-01 :aspect performance; None :op2 感觉-01; 体验 :mod None; None; 体验 :mod None; None ... (12 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 打算-01; 打算-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 打算-01 :ARG1 合成-01; 合成-01 :ARG0 person; 合成-01 :ARG1 人; 人; 人 :example and; and; and :op1 individual-person; and :op2 等; 等 ... (13 more)
  you have, the gold does not: 合成-01 :ARG0 individual-person; name :op1 "格拉斯"; 合成-01 :ARG1 individual-person; individual-person; individual-person :name name; individual-person :mod None; None; 合成-01 :ARG2 戴立克人; 戴立克人; 合成-01 :purpose? None; 合成-01 :aspect performance
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01; 同意-01 :ARG0 博士; 博士; 同意-01 :aspect performance; 同意-01 :polarity -; and :op2 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 人; 人; 人 :quant 众; 众; 逃走-01 :ARG0 人 ... (1 more)
  you have, the gold does not: None; None :op1 同意-02; 同意-02; 同意-02 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 同意-02 :polarity -; 同意-02 :aspect performance; None :op2 协助-02; 协助-02 :ARG0 individual-person; individual-person; individual-person :name name ... (5 more)
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; 回到-01 :ARG1 city-district; city-district; city-district :name name; consecutive :op2 告诉-01; 告诉-01 :ARG0 and; and; and :op1 博士; 博士; and :op2 individual-person; 发动-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name ... (21 more)
  you have, the gold does not: None; None :op1 回到-01; 回到-01 :ARG1 村; 村; 村 :name name; None :op2 告诉-01; 告诉-01 :ARG0 None; 发动-01 :ARG0 戴立克; 袭击 :unit None; None; 发动-01 :temporal? None; None :op1 individual-person; name :op1 "博士"; None :op2 individual-person ... (13 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; 杀害-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 杀害-01 :ARG1 person; person; person :refer-number singular; person :refer-person 3rd; and :op2 带到-01; 带到-01 :ARG0 ethnic-group; 带到-01 :ARG1 博士 ... (13 more)
  you have, the gold does not: None; None :op1 杀害-01; 杀害-01 :ARG0 戴立克; 杀害-01 :ARG1 individual-person; name :op1 "所罗门"; 杀害-01 :mod None; None; None :op2 带到-01; 带到-01 :ARG0 戴立克; 带到-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 实验室 :mod None ... (5 more)
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and; and :op1 继续-01; 继续-01; 继续-01 :ARG0 individual-person; 继续-01 :ARG1 游说-01; 游说-01 :ARG1 博士; 博士; 游说-01 :ARG2 计划; 计划 :mod 合成-01; 合成-01 :aspect process; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01 ... (43 more)
  you have, the gold does not: None; None :op1 游说-01; 游说-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 游说-01 :ARG2 合成-01; 合成-01 :ARG1 计划; 计划 :poss individual-person; individual-person; individual-person :name name; name; name :op1 "格拉斯"; 游说-01 :aspect performance ... (23 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01; 同意-01 :ARG0 博士; 博士; 同意-01 :aspect state; and :op2 协助-02; 协助-02 :ARG0 博士; 协助-02 :ARG1 individual-person; name :op1 "格拉斯"; 协助-02 :ARG2 注入-01; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna ... (22 more)
  you have, the gold does not: None; None :op1 同意-02; 同意-02; 同意-02 :ARG0 individual-person; name :op1 "博士"; 同意-02 :aspect performance; None :op2 协助-02; 协助-02 :ARG0 individual-person; 协助-02 :ARG1 注入-01; 注入-01 :ARG0 individual-person; 注入-01 :ARG1 DNA; DNA; DNA :poss None; None ... (14 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and; and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and ... (61 more)
  you have, the gold does not: None; None :op1 解释-01; 解释-01 :ARG1 需要-02; 需要-02; 需要-02 :ARG0 基因工程; 基因工程; 需要-02 :ARG2 能源; 能源; 能源 :quant None; None; 解释-01 :aspect state; None :op2 建立-01; 建立-01 :ARG0 他们; 他们 ... (31 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: and; and :op1 完成-01; 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :mod 已; 已; 完成-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 等待-01; 等待-01 :ARG0 人; 人 ... (9 more)
  you have, the gold does not: None; None :op1 完成-01; 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 完成-01 :aspect performance; None :op2 等待-01; 等待-01 :ARG0 众人; 众人; 等待-01 :aspect activity; None :op3 发现-01; 发现-01 :ARG1 出现异常-01; 出现异常-01 ... (3 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; 变成-01 :aspect process; have-reason-91 :ARG2 and ... (29 more)
  you have, the gold does not: None; None :op1 怀疑-01; 怀疑-01 :ARG0 s19x戴立克; s19x戴立克; s19x戴立克 :quant None; None; 怀疑-01 :aspect performance; None :op2 认为-01; 认为-01 :ARG0 s19x戴立克; 认为-01 :ARG1 偏软-01; 偏软-01; 偏软-01 :ARG1 态度; 态度 :poss individual-person; None :op3 动-01 ... (21 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; person; person :refer-number plural; person :refer-person 3rd; 制伏-00 :ARG1 individual-person; 制伏-00 :temporal 同时; 同时; 制伏-00 :mod 还; 还; 制伏-00 :aspect performance
  you have, the gold does not: None; None :op1 制伏-01; 制伏-01; 制伏-01 :ARG0 他们; 他们; 制伏-01 :ARG1 individual-person; 制伏-01 :mod None; None; 制伏-01 :aspect performance; None :mod None; None
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; consecutive; consecutive :op1 明白-01; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 博士; 指示-02 :aspect performance; 指示-02 :place city-district; city-district; city-district :name name; 明白-01 :aspect state; 明白-01 :temporal 终于 ... (9 more)
  you have, the gold does not: None; None :op1 明白-01; 明白-01 :ARG1 指示-01; 指示-01; 指示-01 :ARG0 individual-person; name :op1 "博士"; 指示-01 :ARG1 指示; 指示; 指示 :recipient 她; 她; 指示-01 :place 村; 村; 村 :name name; 指示-01 :temporal 此前 ... (15 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01 :ARG0 博士; 博士; 赶到-01 :temporal 时; 时; 时 :mod 这; 这; 赶到-01 :mod 也; 也; and :op2 试图-01; 试图-01; 试图-01 :ARG0 博士; 试图-01 :ARG1 拆走 ... (13 more)
  you have, the gold does not: None; None :op1 赶到-01; 赶到-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 赶到-01 :temporal 这时; 这时; 赶到-01 :mod None; None; None :op2 拆走-01; 拆走-01; 拆走-01 :ARG0 individual-person ... (12 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 派出-01 :ARG1 奴隶; 奴隶; 奴隶 :mod 猪; 派出-01 :ARG1 试图-01; 试图-01; 试图-01 :ARG0 奴隶; 试图-01 :ARG1 杀掉-01 ... (20 more)
  you have, the gold does not: None; None :op1 派出-01; 派出-01 :ARG0 戴立克; 戴立克; 派出-01 :ARG1 猪; 奴隶-01? :ARG0 猪; 奴隶-01?; None :op2 杀掉-01; 杀掉-01 :ARG0 猪; 猪; 猪 :mod None; None; 杀掉-01 :ARG1 individual-person; name :op1 "博士" ... (11 more)
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: consecutive; consecutive :op1 醒来-01; 醒来-01 :ARG0 博士; 博士; 后 :ARG0 不久; 醒来-01 :aspect state; consecutive :op2 意识-01; 意识-01 :ARG0 博士; 改造-01 :ARG1 人们; 人们; 改造-01 :ARG2 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴" ... (3 more)
  you have, the gold does not: None; None :op1 醒来-01; 醒来-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 后 :op1 不久; 醒来-01 :aspect performance; None :op2 意识-01; 意识-01 :ARG0 individual-person; 改造-01 :ARG0 戴立克; 戴立克; 改造-01 :ARG1 人; 人 ... (6 more)
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 深信-01 :ARG0 博士; 博士; 改造-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 人类 :quant 更多; 更多; 改造-01 :aspect process; have-reason-91 :ARG1 诱使-00; 诱使-00 ... (15 more)
  you have, the gold does not: None; None :op1 深信-01; 深信-01 :ARG0 individual-person; name :op1 "博士"; 改造-01 :ARG0 戴立克; 人类 :quant None; None; 人类 :mod None; None; None :op2 诱使-01; 诱使-01; 诱使-01 :ARG0 individual-person; 诱使-01 :ARG1 戴立克; 戴立克 ... (8 more)
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 试图-01 :ARG1 杀死-01; 杀死-01 :ARG0 ethnic-group; 杀死-01 :ARG1 博士; 博士; 试图-01 :temporal 后; 后 ... (13 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG0 戴立克; 戴立克; 踪影 :poss individual-person; name :op1 "博士"; 发现-01 :aspect performance; None :op2 杀死-01; 杀死-01 :ARG0 戴立克; 杀死-01 :ARG1 individual-person; 杀死-01 :aspect performance; None :op3 舍身取命-01; 舍身取命-01; 舍身取命-01 :ARG0 individual-person ... (4 more)
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91; but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 令-01 ... (26 more)
  you have, the gold does not: None; None :op1 见-01; 见-01 :ARG0 戴立克; 戴立克; 见-01 :ARG1 此令; 此令; 见-01 :aspect performance; None :op2 攻击-01; 攻击-01 :ARG0 戴立克; 戴立克; 戴立克 :mod None; None; 改造-01 :ARG1 戴立克; 改造-01 :ARG1 戴立克 ... (20 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG2 加入-02; 加入-02; 加入-02 :ARG0 博士; 博士; 加入-02 :ARG2 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :aspect performance; 加入-02 :causer have-91; have-91; have-91 :ARG0 ethnic-group ... (17 more)
  you have, the gold does not: None; None :op1 加入-01; 加入-01; 加入-01 :ARG0 individual-person; name :op1 "博士"; 加入-01 :ARG1 基因; 基因 :poss 时间领主; 时间领主; 加入-01 :temporal 时; 时; 时 :op1 协助-02; 协助-02 :ARG0 individual-person; individual-person; individual-person :name name ... (17 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 强劲; 不敌-01 :aspect state ... (18 more)
  you have, the gold does not: None; None :op1 不敌-01; 不敌-01 :ARG0 戴立克; 戴立克; 不敌-01 :ARG1 火力; 火力 :mod None; None; 火力 :ARG1-of? None; 不敌-01 :aspect performance; None :op2 覆没-01; 覆没-01; 覆没-01 :ARG1 戴立克; 戴立克; 戴立克 :quant None ... (19 more)
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive; consecutive :op1 道别-01; 道别-01 :ARG0 and; and; and :op1 博士; 博士; and :op2 individual-person; 道别-01 :ARG1 人; 人; 人 :example and; and; and :op1 individual-person; and :op2 等; 等 ... (15 more)
  you have, the gold does not: None; None :op1 道别-01; 道别-01 :ARG0 individual-person; name :op1 "博士"; 道别-01 :ARG1 individual-person; individual-person :mod None; None; individual-person :mod None; None; None :op2 回到-01; 回到-01 :ARG0 None; 神像 :part 底部; 神像; 神像 :name name ... (11 more)
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 改造-01; 改造-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 同类 :possessor ethnic-group ... (22 more)
  you have, the gold does not: None; None :op1 并非-01; 并非-01; 并非-01 :ARG1 首次-01; 首次-01; 首次-01 :ARG0 戴立克; 戴立克; 首次-01 :ARG1 改造-01; 改造-01 :ARG0 戴立克; 同类 :possessor 戴立克; 首次-01 :aspect state; None :op2 有-01; 有-01; 有-01 :ARG0? 计划-01 ... (13 more)
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 成为-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女子; 女子; 女子 :mod 神秘; 神秘; identity-91 :aspect state; 成为-01 :ARG1 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克" ... (4 more)
  you have, the gold does not: None; None :op1 目睹-01; 目睹-01 :ARG0 individual-person; 成为-01 :ARG1 individual-person; 成为-01 :ARG2 None; None; 目睹-01 :mod None; None; 目睹-01 :aspect performance; None :op2 在; 在; 在 :op1 None; None; None :quant 8
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 集; 集; 集 :mod 这; 这; identity-91 :ARG2 剧集; 剧集; show :part 剧集; show; show :name name; name :op1 异世; 异世 ... (43 more)
  you have, the gold does not: None; None :op1 首部; 首部; 首部 :mod None; None; 以-01 :ARG1 首部; 以-01; 以-01 :ARG1 背景; 帝国大厦 :ARG2 背景; 帝国大厦; 首部 :aspect state; None :op2 到-01; 到-01 :ARG0 individual-person; individual-person ... (16 more)
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 问-01; 问-01 :ARG0 individual-person; 问-01 :ARG1 认识-01; 认识-01 :ARG1 博士; 博士; 认识-01 :manner umr-unknown; umr-unknown; 认识-01 :aspect state; 问-01 :ARG2 individual-person; 问-01 :temporal 时; 时; 时 :op1 闲聊-01 ... (40 more)
  you have, the gold does not: None; None :op1 闲聊-01; 闲聊-01 :ARG0 individual-person; name :op1 "塔罗"; name :op2 "拉"; 闲聊-01 :ARG1 认识-01; 认识-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 认识-01 :manner 如何; 如何; 闲聊-01 :aspect performance; None :op2 指-01 ... (11 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91; but-91 :ARG1 编写-01; show :part 剧本; show; show :name name; name :op1 "戴"; name :op2 "立克"; name :op3 "的"; name :op4 "进化"; 编写-01 :mod 原本; 原本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01 ... (20 more)
  you have, the gold does not: None; None :op1 编写-01; 剧本 :topic 集; 集 :mod None; None; 编写-01 :originally? None; None :op2 出任-01; 出任-01 :ARG1 编剧; 编剧; 编剧 :topic 眨眼; 眨眼; 眨眼 :name name; name :op1 "《"; name :op2 "眨眼" ... (9 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and; and :op1 安排-01; 安排-01; 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 背景 :possessor 集; 集 :mod 这; 这; 设在-01 :ARG2 date-entity; 设在-01 :aspect state; 安排-01 :manner 特意; 特意; 安排-01 :aspect performance ... (24 more)
  you have, the gold does not: None; None :op1 设-01; 设-01; 设-01 :ARG1 背景; 背景 :mod None; None; 背景 :poss 集; 集 :mod None; 设-01 :temporal date-entity; 设-01 :aspect performance; None :op2 认为-01; 侧重-01 :ARG0 系列; 系列 :mod None; None ... (13 more)
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :mod 怪兽; 怪兽; 电影 :quant 一些; 一些; 包括-01 :ARG1 work-of-art; work-of-art; work-of-art :name name; name :op1 "科学"; name :op2 "怪人"; 上映-01 :ARG1 work-of-art; 上映-01 :temporal date-entity; 上映-01 :aspect performance; 观看-01 :reason thing; thing ... (21 more)
  you have, the gold does not: None; None :op1 观看-01; 电影 :mod None; None; 电影 :quant None; None; 观看-01 :aspect performance; None :op2 包括-01; 包括-01 :ARG1 科学; 科学; 科学 :mod None; None; 科学 :temporal date-entity; 上映-01 :ARG1 科学 ... (23 more)
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91; have-91 :ARG0 and; and; and :op1 稿; 稿; 集 :part 稿; 集 :mod 这; 这; 稿 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; and :op2 剧本; 剧本 :mod 最终; 最终 ... (5 more)
  you have, the gold does not: 有-01; 有-01 :ARG0 集; 集 :mod None; None; 有-01 :ARG1 出入-01; 出入-01; 出入-01 :ARG1 初稿; 初稿; 出入-01 :ARG2 剧本; 剧本 :mod None; None; 出入-01 :quant None; None; 有-01 :aspect state
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; but-91; but-91 :ARG1 打算-01; 打算-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG0 individual-person; 设在-01 :ARG1 背景; 设在-01 :ARG2 内; 内; 内 :op1 酒吧; 设在-01 :aspect state ... (48 more)
  you have, the gold does not: None; None :op1 打算-01; 打算-01 :ARG1 设-01; 设-01; 设-01 :ARG1 背景; 背景 :location 酒吧; 设-01 :aspect performance; 打算-01 :temporal 起初; 起初; None :op2 None; None; None :ARG1 认为-01; 认为-01 :ARG0 人; 人 ... (20 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 发现-01 :place building; building; building :name name; name :op1 "帝国大厦"; 装满-01 :ARG2 building; 装满-01 :ARG1 失败品; 失败品; 实验-01 :ARG1 失败品 ... (16 more)
  you have, the gold does not: None; None :op1 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :mod None; None; 装满-01 :ARG1 笼子; 装满-01 :ARG1 失败-01; 失败-01; 失败-01 :ARG1 实验; 实验; 实验 :mod None; None; None :ARG1 戴立克人 ... (11 more)
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: and; and :op1 取景-01; 取景-01 :ARG1 city; city; city :name name; name; name :op1 "纽约"; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 镜头 :quant 大部份; 大部份; 集 :part 镜头 ... (21 more)
  you have, the gold does not: None; None :op1 取景-01; 取景-01 :ARG0 镜头; 镜头 :mod None; None; 镜头 :quant None; None; 取景-01 :ARG1 纽约; 纽约; 取景-01 :aspect performance; None :op2 包括-01; 镜头; 包括-01 :ARG1 None; None :op1 中央公园 ... (7 more)
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 众多-01; 众多-01 :ARG0 地点; 拍摄-01 :place 地点; 拍摄-01 :aspect habitual; 众多-01 :aspect state; but-91 :ARG1 完成-01; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 导演; 导演; identity-91 :aspect state; 完成-01 :ARG1 拍摄-01 ... (10 more)
  you have, the gold does not: None; None :op1 尽管-01; 尽管-01; 尽管-01 :ARG1 地点; 地点 :quant None; None; 拍摄-01 :ARG1 地点; 拍摄-01 :ARG1? None; None :op2 只用-01; 只用-01; 只用-01 :ARG0 individual-person; 只用-01 :ARG1 完成-01; 完成-01 :ARG1 外景; 外景 :quant None ... (4 more)
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 取景-01; 取景-01 :ARG1 country; country; country :name name; name :op1 "英国"; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 其余; 其余 :part 镜头 ... (15 more)
  you have, the gold does not: None; None :op1 取景-01; 取景-01 :ARG0 镜头; 镜头 :mod None; None; 取景-01 :ARG1 英国; 英国; 取景-01 :aspect performance; None :op2 位于-01; 位于-01 :ARG1 布特; 布特; 布特 :name name; 位于-01 :place city; 位于-01 :ARG2-of? None ... (12 more)
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 实景; 实景; 集 :part 实景; 集; 集 :mod 这; 这; 拍摄-01 :place country; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; identity-91 :ARG0 距离; identity-91 ... (13 more)
  you have, the gold does not: None; None :op1 实景拍摄-01; 实景拍摄-01; 实景拍摄-01 :ARG0? None; 实景拍摄-01 :ARG1 这集; 这集; 实景拍摄-01 :place country; 实景拍摄-01 :aspect performance; None :op2 考虑-01; 考虑-01 :ARG1 需要-02; 需要-02; 需要-02 :ARG0 剧情; None :op3 修改-01; 地标 :ARG1 距离 ... (3 more)
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and; and :op1 看到-01; 看到-01 :ARG1 正面; 正面; building :part 正面; building; building :name name; name ... (42 more)
  you have, the gold does not: None; None :op1 看到-01; 看到-01 :ARG0 individual-person; individual-person; individual-person :name? None
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; but-91; but-91 :ARG1 有限-01; 有限-01; 有限-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 and; and; and :op1 work-of-art; work-of-art; work-of-art :name name ... (23 more)
  you have, the gold does not: 相当-01; 相当-01 :ARG1 距离; 距离; 距离 :poss 自由神像; 自由神像; 自由神像 :name name; 距离 :poss? None; 相当-01 :degree None; None; 相当-01 :aspect state
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 障碍 :quant 一些; 一些; 遇到-01 :duration 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 集; 集; 集 :mod 这; 这; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 拍摄过程; 拍摄过程; 拍摄过程 :mod None; None; 障碍 :quant None; None; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 but-91; but-91; but-91 :ARG1 打算-01; 停泊-01 :ARG0 ship; ship; ship :name name; name :op1 "TARDIS" ... (24 more)
  you have, the gold does not: None; None :ARG1 打算-01; 停泊-01 :ARG0 individual-person; 剧院 :part 屋顶; 剧院; 剧院 :name name; 停泊-01 :temporal 首先; 首先; None :ARG2 考虑-01; 考虑-01 :ARG1 资金; 资金 :mod None; None; 考虑-01 :ARG2 改-01; 改-01 :ARG0 individual-person ... (4 more)
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; exist-91; exist-91 :ARG1 问题; 问题; identity-91 :ARG1 问题; identity-91; identity-91 :ARG2 发现-01; 手套 :possessor individual-person; 手套 :mod 特制; 特制; 准备-01 :aspect performance ... (14 more)
  you have, the gold does not: None; None :op1 发现-01; 准备-01 :polarity -; 手套 :mod None; None; 准备-01 :ARG2 individual-person; 发现-01 :temporal 前; 拍摄-01 :aspect performance; 发现-01 :aspect performance; None :op2 道具; 道具 :mod None; None; 道具 :topic? None
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 要求-01 :ARG1 演员; 要求-01 :ARG2 戴上-01; 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01; 专用-01 :ARG2 烧焊; 烧焊; 专用-01 :aspect state; 戴上-01 :aspect process; 要求-01 :purpose 解决-01; 问题 :mod 这 ... (5 more)
  you have, the gold does not: None; None :op1 解决-01; 解决-01 :ARG0 剧组; 问题 :mod None; None; 解决-01 :purpose? None; 解决-01 :aspect performance; None :op2 要求-02; 要求-02; 要求-02 :ARG0 剧组; 要求-02 :ARG1 戴上-01; 手套 :mod None; None; 手套 :mod None ... (4 more)
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and; and :op1 难题; 难题; 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 幕; 幕 ... (16 more)
  you have, the gold does not: None; None :op1 拍摄-01; 拍摄-01 :ARG0 剧组; 剧组; 拍摄-01 :ARG1 s51x幕; s51x幕; s51x幕 :quant 1; s51x幕 :unit None; None; s51x幕 :location 中央公园; 中央公园; None :op2 延迟-01; 延迟-01 :ARG1 拍摄-01; 延迟-01 :ARG2 光线 ... (3 more)
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: and; and :op1 首播-01; 首播-01 :ARG1 show; show; show :name name; name :op1 "戴"; name :op2 "立克"; name :op3 "的"; name :op4 "进化"; and :op2 吸引-02; 吸引-02; 吸引-02 :ARG0 show; 吸引-02 :ARG1 人; 吸引-02 :ARG2 收看-01 ... (18 more)
  you have, the gold does not: None; None :op1 首播-01; 首播-01 :ARG1 戴立克的进化; 戴立克的进化; 戴立克的进化 :name name; name :op1 "《"; name :op2 "戴"; name :op3 "立克"; name :op4 "的"; name :op5 "进化"; name :op6 "》"; None :op2 吸引-01; 吸引-01; 吸引-01 :ARG0 戴立克的进化 ... (14 more)
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 得分-00; 得分-00; 得分-00 :ARG0 集; 集 :mod 这; 这; 得分-00 :aspect performance; identity-91 :ARG2 score-entity; score-entity; score-entity :value 85; score-entity :unit 分; 分 ... (10 more)
  you have, the gold does not: None; None :op1 得分-01; 得分-01; 得分-01 :ARG0 集; 集 :mod None; None; 得分-01 :ARG1 85; 85; 85 :quant 85; 85 :unit None; None; 得分-01 :aspect state; None :op2 满意-01; 集 ... (3 more)
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: and; and :op1 给-01; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 company; company; company :name name; name; name :op1 "IGN"; 集 :mod 这; 这; 给-01 :ARG2 score-on-scale-91; score-on-scale-91; score-on-scale-91 :ARG1 6.7 ... (61 more)
  you have, the gold does not: None; None :op1 给-01; 集 :mod None; None; 给-01 :ARG2 不失; 不失; 不失 :mod None; None; 给-01 :quant? None; None :op2 欣赏-01; 欣赏-01 :ARG1 None; None :op1 化学; 化学 :mod None; None ... (29 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: and; and :op1 给-01; 给-01 :ARG0 individual-person; name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91; have-org-role-91 :ARG1 newspaper; newspaper; newspaper :name name; name :op1 "影音"; name :op2 "俱乐部"; newspaper :ARG1 identity-91; identity-91 ... (92 more)
  you have, the gold does not: None; None :op1 给-01; 给-01 :ARG0 报纸; 报纸 :name name; name :op1 "《"; name :op2 "影音"; name :op3 "俱乐部"; name :op4 "》"; 集 :mod None; None; 给-01 :ARG2 评分; 评分; 评分 :mod None; None ... (37 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and; and :op1 喜欢-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 magazine; magazine; magazine :name name; name; name :op1 "DVD"; name :op2 "Talk"; 人 :mod ethnic-group; ethnic-group; ethnic-group :name name; name ... (28 more)
  you have, the gold does not: None; None :op1 喜欢-01; 人 :ARG0-of? None; None :op2 None; None; None :ARG1 指-01; 指-01; 指-01 :ARG0 individual-person; 指-01 :ARG1 集; 集 :mod None; None; 以-01 :ARG1 集; 以-01; 以-01 :ARG2 杀戮 ... (10 more)
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and; and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; book; book :name name; name :op1 "谁"; name :op2 "是"; name :op3 "博士"; identity-91 :ARG1 book; identity-91 ... (29 more)
  you have, the gold does not: None; None :op1 认为-01; 认为-01; 认为-01 :ARG0 作者; 认为-01 :ARG1 有趣-01; 有趣-01 :ARG1 事; 加入-01 :ARG1 事; 加入-01; 加入-01 :ARG1 演员; 演员 :mod None; None; 演员 :example None; 有趣-01 :aspect state; 认为-01 :op2 赞许-01 ... (14 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: but-91; but-91 :ARG1 欣赏-01; 欣赏-01 :ARG1 and; and; and :op1 企图-01; 企图-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 改造-01 :aspect process; 企图-01 :aspect state; and :op2 设在-01; 设在-01 ... (23 more)
  you have, the gold does not: None; None :ARG1 欣赏-01; 欣赏-01 :ARG1 None; None; None :op1 企图-01; 企图-01 :ARG0 戴立克; 改造-01 :ARG0 戴立克; None :op2 设-01; 设-01; 设-01 :ARG1 背景; 背景 :topic 大萧条; 大萧条 :mod None; None; None :ARG2 认为-01 ... (12 more)
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 集 :mod 这; 这; 满意-01 :mod 总括而言; 总括而言
  you have, the gold does not: 满意-01 :ARG0 他; 他; 集 :mod None; None; 满意-01 :polarity -; 满意-01 :degree None; None
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (author :full-affirmative identity-91(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 扮演-01(s2)); (author :full-affirmative 重-02(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (author :full-affirmative 改造-01(s3)); (author :full-affirmative 试图-01(s3)); (author :full-affirmative 合作-01(s3)); (author :full-affirmative 阻止-02(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (individual-person(s2) :same-entity individual-person(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (吸引-02(s4) :overlap 为主-01(s4)); (document-creation-time :before 吸引-02(s4)) ... (577 more)
  you have, the gold does not: (date-entity(s1) :overlap 播放-01(s1)); (author :full-affirmative 阻止-01(s3)); (author :full-affirmative 吸引-01(s4)); (author :full-affirmative 评价-01(s4)); (document-creation-time :before 见证-01(s5)); (集(s1) :same-entity 集(s5)); (见证-01(s5) :before 出现-01(s6)); (出现-01(s6) :before 发现-01(s7)); (individual-person(s3) :same-entity individual-person(s7)); (individual-person(s5) :same-entity individual-person(s7)); (发现-01(s7) :before 掳走-01(s8)); (掳走-01(s8) :before 改造-01(s9)); (改造-01(s9) :before 称-01(s10)); (author :full-affirmative 称-01(s10)); (称-01(s10) :before 合成-01(s11)); (individual-person(s10) :same-entity individual-person(s11)); (合成-01(s11) :before 同意-02(s12)); (author :full-affirmative 同意-02(s12)); (individual-person(s11) :same-entity individual-person(s12)); (同意-02(s12) :before 回到-01(s13)); (author :neutral-affirmative 化解-01(s13)); (individual-person(s5) :same-entity individual-person(s13)); (individual-person(s7) :same-entity individual-person(s13)); (戴立克(s7) :same-entity individual-person(s13)); (individual-person(s12) :same-entity individual-person(s13)); (回到-01(s13) :before 杀害-01(s14)); (individual-person(s13) :same-entity individual-person(s14)); (杀害-01(s14) :before 游说-01(s15)) ... (81 more)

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
