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

- These notes come from Chinese (zh) news, wiki, biography, video-game and TV-show text, including plot summaries of TV dramas and games. The gold follows the Chinese wording closely and stays shallow. Annotate what the words say, and do not add implied structure.
- **Hard format rules. Every practice run broke several of them, including the latest:**
  - Write exactly one rooted graph per sentence, even when the sentence has two clauses or a 。 inside it. Never write `multi-sentence` and never write a second graph. Join clauses with `and`, `consecutive`, `but-91` or `have-reason-91`.
  - **Never write `:modal-strength` inside a graph.** Run 1 again put it on every event. Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:time`, `:participant`, `:goal` (for numbered destinations), `:cause` (for 因此/reason).
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-org-role-92`, `have-rel-role-92`, `have-part-91`.
  - Use `have-role-91` only for "X 是 Y 的 成员": `(have-role-91 :ARG1 X :ARG2 (成员 :part-of Y))`.
  - Never invent a role name or an entity type. Use only the roles and named-entity types of the specification. Never write `broadcast-program`, `television-network`, `film`, `village`, `statue`, `team` or `place` as an entity type.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`, `:ARG3 (s5x / 女儿)`.
    - Both runs again wrote bare `:mod 等人`, `:quant 均`, `:temporal 随即`, `:ARG3 掌权者` and quoted strings such as `:ARG3 "女儿"`. That is wrong.
    - Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write numbers in digits: 697 万 → `6970000`; 24 , 470 → `24470`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(美元)`; never `year`, `night`, `most` or `before`.
  - **A named person is ALWAYS `individual-person`, never `person`.** Both runs again wrote `person` for every named character, in 80+ sentences. Check every `:name` node before you finish. `person` is only for pronouns (`:refer-person`).
  - Clock times are nodes: 22 : 33 → `:time (s2h / h22m33)`. 当晚 → `:temporal (当晚)`. 当地 时间 → `:timezone (时间 :mod (当地))`.
  - Never relate a node to itself in `:coref`.
- **Senses: call `propbank_lookup` for every predicate before you write it. Never guess `-00`.**
  - Run 1 guessed `-00` for 来到, 遇上, 找出, 带到, 掳走, 逃走, 炸毁, 包围, 揭露, 表明, 困, 救出, 杀掉, 说出, 遇到, 侦破, 让, 包含, 附设, 分为, 重组, 填写, 拆除 and 显示. All of them have `-01` (or other) entries.
  - Use `-00` only when the lookup says "Not in PropBank" (例: 神隐-00, 通信-00, 扣减-00, 得分-00).
- **Names:** every token of the name, and every punctuation mark in it, is its own `:opN`. Never merge tokens.
  - 日暮 岛 → `"日暮" "岛"`; 箍 山彻 → `"箍" "山彻"`; 「 另 一个 夕闇岛 」 → `"另" "一个" "夕闇岛"`; 自由 神像 → `"自由" "神像"`; 大纪元 时报 → `"大纪元" "时报"`; 《 戴 立克 的 进化 》 → `"戴" "立克" "的" "进化"`.
  - The middle dot is its own op: 亚莉安娜 · 格兰德 → `"亚莉安娜" "·" "格兰德"`.
  - A title written right after a surname and used as the character's name is part of the name: 三井 镇长 → `(individual-person :name (name :op1 "三井" :op2 "镇长"))`; 熊田 巡警 → `"熊田" "巡警"`.
  - A place word written right before a facility can be part of its name: 英国 曼彻斯特 竞技场 → `(sports-facility :name (name "英国" "曼彻斯特" "竞技场"))`.
  - Book-title marks 《 》 are ops in newspaper names and video-game titles: `(game :name (name :op1 "《" :op2 "名" … :op15 "》"))`. They are not ops in titles of TV episodes or shows.
  - Quotation marks inside a show name are ops: `"“" "危险" "女人" "”" "巡回" "演唱会"`.
  - A quoted headline 「…」 that names an article → `publication`, with every token as an op.
  - **A quoted term for a command, stage, mode or phenomenon is not a name.** Never put `:name` on 指令, 阶段, 形式 or 系统:
    - 「 对话 」 指令 → `(指令 :purpose (对话-01))`; 「 检查 关键词 」 指令 → `(指令 :purpose (检查-01 :ARG1 (词 :mod (关键))))`; 「 特别 指令 」 → `(指令 :mod (特别))`.
    - 「 解决 」 阶段 → `(阶段 :temporal-of (解决-01))`; 以 「 侦查 」 的 形式 → `:manner (形式 :ARG1-of (identity-91 :ARG2 (侦查-01)))`.
    - 「 关键词 系统 」 → `(系统 :part (词 :mod (关键)))`; 现象 「 神隐 」 → `(神隐 :ARG1-of (identity-91 :ARG2 (现象 …)))`; 「 不过 不失 」 → `(不过不失)`.
- **Persons and pronouns:**
  - **A title or description in apposition always goes through identity-91**, never `:mod`. Both runs again wrote `:mod 真凶`, `:mod 掌权者`, `:mod 记者`, `:mod 刑事`.
    - 真凶 滨田 凉子 → `(真凶 :ARG1-of (identity-91 :ARG2 (individual-person "滨田" "凉子")))` or `(individual-person … :ARG1-of (identity-91 :ARG2 (真凶)))`.
    - 刑事 剑持勇 → `(individual-person … :ARG1-of (identity-91 :ARG2 (刑事)))`.
    - 矿工 领袖 X → `(individual-person … :ARG1-of (identity-91 :ARG2 (领袖 :mod (矿工))))`.
    - 美国 歌手 X → `(individual-person … :ARG1-of (identity-91 :ARG2 (歌手 :place (country "美国"))))`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`; 他们/我们 → `(person :refer-person 3rd/1st :refer-number plural)`.
    - Non-human 它/之/此/其 → `(thing :refer-person 3rd :refer-number singular)`.
    - 因此 → `:reason (thing :refer-person 3rd :refer-number singular)`.
  - Group nouns and numbers of people:
    - **二人 / 两人 → `(人 :quant 2)`**, never `person`. 23 人 → `(人 :quant 23)`. 众人 → `(人 :quant (众))`. 人们 → `(人 :refer-number plural)`.
    - **X 等人 / X 等 一行人 (the group as a participant)** → `(人 :ARG2-of (include-91 :ARG1 (and :op1 (individual-person X) :op2 (等))))`; with 一行人 → `(一行人 :ARG2-of (include-91 :ARG1 (and … :opN (等))))`.
    - When X 等 lists examples of a following head noun → `(head :example (and X (等)))`: 日冲 龙一 等 人 日暮 岛 掌权者 → `(者 :ARG0-of (掌权-01 :place island) :example (and (individual-person …) (等)))`.
  - A subject that is left out → `(implicit-argument)`.
  - **Agent compounds in 者/人/员 are always split into the head plus a predicate.** Both runs kept 掌权者, 死者, 抄袭者, 生还者 and 指使者 whole.
    - 掌权者 → `(者 :ARG0-of (掌权-01 :place X))`; 夕闇岛 最高 掌权者 → `(者 :ARG0-of (掌权-01 :place (island …)) :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最)))`.
    - 死者 → `(者 :ARG0-of (死-01))`; 抄袭者 → `(者 :ARG0-of (抄袭-01))`; 生还者 → `(者 :ARG0-of (生还-01 :place …))`; 指使者 → `(者 :ARG0-of (指使-01 :ARG1 the one directed))`.
    - 袭击者 → `(者 :ARG0-of (袭击-01))`; 伤者 → `(者 :ARG0-of (伤-01))`; 受害者 → `(者 :ARG1-of (受害-01))`; 目击者 → `(者 :ARG0-of (目击-01))`; 读者 → `(者 :ARG0-of (读-01))`.
    - 负责人 → `(人 :ARG0-of (负责-01))`; 工作人员 → `(人员 :ARG0-of (工作-01))`; 伤员 → `(员 :ARG0-of (伤-01))`; 创始人 → `(人 :ARG0-of (创始-00))`.
    - 英国人 → `(人 :refer-number plural :place (country "英国"))`; 犹太人 → `(人 :mod (ethnic-group :name "犹太"))`.
- **Kinship and personal relations: `have-rel-role-91` (never -92).** This covers 女儿, 儿子, 母亲, 姊姊, 同学, 导师, 秘书 (secretary of a person) and 共犯.
  - A named relative: `(individual-person "土田" "幸惠" :ARG1-of (have-rel-role-91 :ARG2 (individual-person "土田" "文子") :ARG3 (女儿)))`.
  - 金田一 的 中学 同学 X → `:ARG1-of (have-rel-role-91 :ARG2 金田一 :ARG3 (同学 :temporal (中学)))`.
  - A relative noun with no name: `(父亲 :ARG3-of (have-rel-role-91 :ARG2 X))`. 即 X 的 母亲 → `:ARG1-of (identity-91 :ARG2 (母亲 :ARG3-of (have-rel-role-91 :ARG2 X)))`.
  - A plain 他 的 弟兄 → `(弟兄 :possessor X)`.
  - An age N 岁 → bare `:age N`.
- **Compound tokens of modifier + head are split, even when written as one token:**
  - 关键词 → `(词 :mod (关键))`; 视觉小说 → `(小说 :mod (视觉))`; 小游戏 → `(游戏 :mod (小))`; 旅游胜地 → `(胜地 :place-of (旅游-01))`.
  - 乡土 数据 馆 → `(馆 :topic (数据 :mod (乡土)))`; 海上 餐厅 → `(餐厅 :place (海上))`; 地下 矿坑 → `(矿坑 :place (地下))`.
  - 炸弹 袭击 → `(袭击-01 :instrument (炸弹))`; 炸弹 袭击 真凶 → `(真凶 :mod (袭击-01 :instrument (炸弹)))`; 杀人 事件 → `(事件 :ARG1-of (identity-91 :ARG2 (杀人-01)))`.
  - Game types: 足球 游戏 → `(游戏 :topic (足球))`; 定时炸弹 拆除 游戏 → `(游戏 :topic (拆除-01 :ARG1 (炸弹 :mod (定时))))`; 俯视图 调查 → `(调查 :instrument (俯视图))`.
  - 恐怖袭击 → `(袭击-01 :mod (恐怖))`; 恐怖分子 → `(分子 :mod (恐怖))`; 情报部门 → `(部门 :mod (情报))`; 反恐 → `(反-01 :ARG1 (恐))`.
  - 失踪人口 → `(人口 :ARG0-of (失踪-01))`; 拍摄地点 → `(地点 :place-of (拍摄-01))`; 初稿 → `(稿 :ord (ordinal-entity :value 1))`.
  - Do not split 生命条, 名侦探, 本季, 本集, 每队, 时装周 or 妻儿. Never translate.
- **Stative adjectives with an entry are events with their subject as `:ARG0`:** 奇怪-01, 真实-01, 废弃-01, 可疑-01, 不同-01, 特殊-01, 特别-01, 接着-01, 不错-01, 荒唐-01, 显著-01, 严重-01, 众多-01, 有限-01.
  - Example: `(事件 :ARG0-of (奇怪-01))`.
  - 此 游戏 的 销量 不错 → `(不错-01 :ARG0 (销量 :mod (游戏 …)))`, not have-mod-91.
  - Use `have-mod-91` only for words without an entry.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
  - 销量 第六 高 → `(销量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6)))`.
- **Reported speech:** every event inside the content of 称/表示/声称/告诉/写道/宣布 carries `:quote <the reporting event's variable>`.
  - "X 称 A 是 B" → `(称-01 :ARG1 A :ARG2 B)`, with no identity-91.
  - 声称 自己 是 X → `(声称-01 :ARG0 p :ARG1 (individual-person X))`.
  - 报称 → `(报-01 :ARG1 (称-02 …))`; 补充 道 → `(道-01 :mod (补充-01))`.
- **Senses recorded from gold, with their roles:**
  - 让-02 (ARG0 the causer or enabler, **ARG1 the person**, ARG2 the action): 指令 能 让 玩家 移动 → `(让-02 :ARG0 (指令 …) :ARG1 (玩家) :ARG2 (移动-01 :ARG0 玩家))`.
  - 需要-02 (ARG0 the needer, ARG2 the action); 作为-02 (ARG0 the persons, ARG1 the role, ARG2 where); 协助-02 (ARG1 the person helped, ARG2 the action).
  - 进行-04 (ARG0 the thing that proceeds; 游戏 以 X 形式 进行); 发展-05 (ARG0).
  - 下降-02 (ARG0 the thing, ARG1 the level reached); 下跌-02 (ARG0, ARG1 the level); 排行-01 (ARG0, ARG1 the rank).
  - 结合-02 (ARG2 the result); 组织-02; 通过-02 (ARG0, ARG1 path); 抢-04; 所在-01 (ARG0 the entity, ARG1 the place: 柯南 所在 的 岛 → `(island :ARG1-of (所在-01 :ARG0 柯南))`).
  - 逾-01 (ARG1 the quantity): 售出 逾 80000 套 → `(售出-01 :ARG1 (逾-01 :ARG1 (游戏 :quant 80000 :unit (套))))`.
  - 纪念-01; 捡回-01; 破解-01; 得-01 (所得 的 X → `(X :ARG1-of (得-01 :ARG0 player))`).
  - 来到-01/回到-01 (ARG1 the destination); 带到-01 (ARG2 the destination); 即-02 (ARG2 what it is).
  - 认定-02, 确认-02 (ARG1 the one identified, ARG2 what it is identified as); 认为-02 (ARG1, ARG2); 要求-02 (ARG1 person, ARG2 action); 提供-02 (ARG2 receiver, ARG3 thing given).
  - 令-01 (ARG1 the person, ARG2 the action); 成为-01 (ARG0, ARG1 result); 变成-01 (ARG2 result); 继续-01 (ARG1 the event); 包括-01 (ARG0 whole, ARG1 part); 为主-01 (ARG0 whole, ARG1 main part).
  - 刊登-01 and 贴到-01 (ARG1 the place, ARG2 the item); 称为-01 (ARG1 the one named, ARG2 the name); 评为-01 and 誉为-01 (ARG1, ARG2 title); 达-01; 照常-01 (ARG0 the event).
  - 给-01: ARG1 the recipient, ARG2 the score.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 接触, 尽显, 遇袭, 葬, 撰, 送院.
  - When a compound has no entry, use its verb part: 获批 → `批-01`; 跌至 → `跌-01`; 轻触 → `(触-01 :manner (轻))`.
  - Negation: 不/未/没 + word → the word plus `:polarity -`. Exceptions with their own entries: 不同-01, 不再-01, 不足-01, 不敌-01, 不知-01, 不错-01.
  - Passives keep the active numbered roles. 神隐 has the person taken as `:ARG0`: `(神隐-00 :ARG0 X)`.
- **Modal verbs and modal triples:**
  - Write `(root :modal author)` and `(author :full-affirmative X)` for every plain asserted event. A negated event takes `:full-negative`.
  - **Complements of 决定, 协助, 需要, 让 and 须/必须, and purpose clauses (为了 X), take `:unspecified` from their governing event:** `(决定-01 :unspecified 协助-02)`, `(协助-02 :unspecified 寻找-01)`, `(来到-01 :unspecified 调查-01)`, `(让-02 :unspecified 移动-01)`.
    - The governing event itself is `(agent-entity :full-affirmative governing-event)`, with `(author :full-affirmative agent-entity)`.
    - Never write `partial-affirmative` for these.
  - Any other event as conceiver is wrong.
  - 能/可以 → `(author :neutral-affirmative …)` on the enabling predicate (让-02). Write no possible-01 node.
  - 可 as a predicate → `可-02`. 不太可能 → `neutral-negative`. 难以/无法 → `partial-negative`.
  - Content of a quoted speaker: `(author :full-affirmative speaker)` plus `(speaker :full-affirmative content-event)`.
  - Hearsay from a cited news source → `(paper :partial-affirmative content-event)`.
  - 将会/会 for scheduled or rule-governed outcomes (game rules) stays `full-affirmative`.
- **Discourse connectives:**
  - **但/但是/可是/然而 opening a sentence → `(but-91 :ARG1 clause)`.** The latest gold used ARG1 (s5, s9, s13, s37, s43, s46; once ARG2 in s28). Earlier gold also used ARG2.
  - **X ， 但 Y inside one sentence → `(but-91 :ARG1 X :ARG2 Y)`.** Both runs wrote `and-but` in s20, s22, s25 and s32. Never use and-but, and-contrast or have-concession-91 for 但.
  - 虽然/尽管 X，但 Y → `(but-91 :ARG1 X :ARG2 Y)`. 即使 → `:concession`. 不是 X 而是 Y → `and-but`, the one exception.
  - 却 / 则 / 便 / 更 / 还 / 亦 / 也 → `:mod (word)` on the event.
  - **因/因为/由于/因此 as a link between two clauses → `(have-reason-91 :ARG1 result :ARG2 reason)` at the top.** 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.
  - 原因 是 因 X 而 来 → `(来到-01 … :reason (邀请-01 …))`, not identity-91 with 原因.
  - **若/如果 X，Y → `(have-condition-91 :ARG1 Y :ARG2 X)` at the top.** 当 X 时/后 → `:temporal (时/后 :op1 X)`, not `:condition`.
  - 为/为了 X, Y → `:purpose X` on Y.
  - 除了 X 外 Y / 除此以外 → `subtract-91` (`:ARG1-of (subtract-91 :ARG2 (thing …))`).
  - **Narrated sequences → `consecutive`.** In plot summaries, news narratives and biographies, successive actions joined by ， / 并 / 而 are consecutive.
    - Examples: 遇上 … 并 决定 …; 男子 被 杀 ， 人 都 声称 …; 发现 尸体 ， 而 X 则 声称 …; 困 在 … ， 幸好 X 把 他们 救出.
    - Both runs used and. Use and only for simultaneous states or listed facts.
  - 与 X 连手 破案 → `(破案-01 :ARG0 (and :op1 they :op2 X) :manner (连手))`.
  - 二人 合作 侦破 案件 ， 发现 A ， 而 他 就是 B → `(and :op1 (合作-01 :ARG0 (人 :quant 2) :ARG1 (侦破-01 …)) :op2 (发现-01 …) :op3 (identity-91 …))`.
  - 并/且/和/及/、 between nouns → `and`. 如/例如/等 after a noun → `:example (and … (等))`.
- **Role words:**
  - **Write these as `:mod (word)` on the event:** 也, 亦, 已/已经, 曾, 均, 都, 仍, 又, 还, 才, 就, 便, 却, 则, 更, 共, 并, 甚至, 不仅, 分别, 成功, 幸好, 重新, 再次, 主要, 只, 原本, 正好, 事实上.
    - Both runs dropped 亦, 还, 共, 已 and 都 in most sentences.
    - 都 on a subject ("岛民 都 声称") is `:mod (都)` on the event, not `:quant`.
  - 最终, 最后, 之后, 随即, 曾经, 同时, 立刻, 终于, 后来, 起初, 当时 → `:temporal (word)`. 尽快 → `:temporal (尽快)`.
  - 接连, 亲自, 一同, 纷纷, 公开, 秘密, 忽然 → `:manner` or `:mod`. 经常/有时 → `:frequency`.
  - Locatives:
    - 在 X 上/中/下/内 → `:place (上/中/下/内 :op1 X)`: 在 资料馆 下 → `:place (下 :op1 (馆 …))`; 在 海滩 上 → `:place (上 :op1 (海滩))`; 困 在 小屋 中 → `:ARG2 (中 :op1 (小屋 …))`.
    - In time: 在 一定 时间 内 → `:temporal (内 :op1 (时间 :mod (一定)))`.
    - 在 X 结局 中 / 在 「侦查」 中 / 在 X 方面 → `:topic X`.
    - 尸体 附近 有 炸弹 → `(exist-91 :ARG1 (附近 :op1 尸体) :ARG2 (炸弹))`.
  - Language or channel, and 透过/通过 X as a means → `:medium X`. 根据/据 X → `:source X`. 任天堂 DS 游戏 → `(游戏 :medium (product :name (name "任天堂" "DS")))`.
  - 如何/为何 → `umr-unknown`.
- **Temporal words:** keep the Chinese word as a concept.
  - X 后 → `:temporal (后 :op1 X)`; X 前 → `(前 :op1 X)`; X 期间 → `(期间 :op1 X)`; X 时 → `(时 :op1 X)`; 直到 X → `(直到 :op1 X)`; 截至 date → `:temporal (截至 :op1 (date-entity …))`.
  - **25 年前 → `(前 :op1 (temporal-quantity :quant 25 :unit (年)))`.** Never use relative-position.
  - 发布 后 的 一个 星期 → `(星期 :quant 1 :unit (个) :duration-of (后 :op1 (发布-01)))`. 2009 年 2 月 第二个 星期 → `(星期 :ord (ordinal-entity :value 2) :temporal (date-entity :year 2009 :month 2))`.
  - Dates: `(date-entity :year 2023 :month 10 :day 7)`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `:decade 30 :century 20`. 1968 年 底 → `(底 :part-of (date-entity :year 1968))`.
  - Keep 今日, 当时, 当年, 当晚, 目前, 之后, 其后 and 早前 as word nodes.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
- **Non-verbal clauses:**
  - "A 是/为 B", apposition and 即 X → `identity-91` (ARG1 A, ARG2 B). 发现 真凶 为 X → `(发现-01 :ARG1 (identity-91 :ARG1 (真凶) :ARG2 X))`.
  - 并非/不是 B → identity-91 with `:polarity -`.
  - **"X 有 N 个 Y" (features, parts or members of X) and thetic "Loc 有 X" → `exist-91` (ARG1 X or the location, ARG2 Y).**
    - 此 游戏 有 两个 结局 ， 分别 是 A 和 B → `(exist-91 :ARG1 (游戏 :mod (此)) :ARG2 (结局 :quant 2 :unit (个) :ARG1-of (identity-91 :ARG2 (and A B) :mod (分别-01))))`.
    - 事件 有 两个 犯人 → exist-91.
    - Only real ownership is have-91. 拥有 → 拥有-01.
  - 分别 是 A、B → `identity-91 … :mod (分别)`, never `:example`.
  - 分为 N 部分 ： A 和 B → `(分为-01 :ARG1 X :ARG2 (部分 :quant 2 :ARG1-of (identity-91 :ARG2 (and A B))))`.
  - 他们 所在 的 岛屿 → `(岛屿 :ARG2-of (have-location-91 :ARG1 they))`. A relative clause on a noun is a predicate on that noun: `(剧院 :place-of (工作-01 …))`.
- **Quantities and classifiers:** put `:quant` and `:unit` on the counted noun; the measure word is never the head.
  - 24 , 470 套 游戏 → `(游戏 :quant 24470 :unit (套))`, never `(套 :quant 24470 :mod 游戏)`.
  - 一款 游戏 → `:quant 1 :unit (款)`; 一具 尸体 → `(具)`; 三种 形式 → `(形式 :quant 3 :unit (种))`; 一名 男子 → `(名)`; 一个 X → `(个)`.
  - Both runs dropped them in nearly every sentence.
  - 约/左右 N → `(左右 :op1 …)`. 零 (on a life bar) → `(energy-quantity :quant 0)`.
- **Named-entity types:**
  - A video game title → `game`; a console (任天堂 DS, NDS) → `product`; islands → `island`; game developers and broadcasters → `company`.
  - Newspapers → `newspaper`; magazines → `magazine`; books → `book`; a TV show or episode → `show`; a film or statue → `work-of-art`; a ship or TARDIS → `ship`.
  - NASA, 国务院, 白厅 → `government-organization`; armies → `armed-organization`; parties → `political-party`; bands → `social-group`; a named concert or tour → `event`; a named final or cup → `game`.
  - Stadiums → `sports-facility`; clubs → `sports-organization`; a mosque → `religious-organization`; a university → `school`; 白宫/帝国大厦 → `building`; 中央公园 and squares → `park`.
  - 地球/火星 → `planet`; 中东 → `world-region`; 欧洲/亚洲 → `continent`; 香港 → `country-region`; 大 曼彻斯特 → `local-region`; districts → `city-district`; 伊斯兰国 → `country`; Twitter → `cultural-artifact`.
  - An alien race (戴 立克) → `ethnic-group`. A character known only by a title (博士) → plain `(博士)`.
  - Places: `(city "日照" :place (province "山东"))`. A nationality before a noun → `:place`: `(电视剧 :place (country "英国"))`. Never write a bare 英国.
- **Organization roles: `have-org-role-91` written as `:ARG1-of` on the holder.**
  - Example: `(individual-person … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (总统 :mod (前))))`.
  - A role noun without a named holder: `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`.
  - Positions of power in a place (掌权者 of an island) are not org roles; use 掌权-01 as above.
- **TV, film and game texts:**
  - 第 5 集 of 系列 3 → `(集 :ord (ordinal-entity :value 5) :part-of (系列 :ord (ordinal-entity :value 3) :part-of (show …)))`.
  - Firsts → `:ord (ordinal-entity :value 1)`, with `:unit (次/名/部/个)` when written.
  - 首次 携手 合作 的 游戏 → `(游戏 :place-of (合作-01 :ARG0 … :ord (ordinal-entity :value 1)))`.
  - X 播放 于 date 在 BBC One → `(播放-01 :ARG0 (company …) :ARG1 show :temporal date)`.
  - Scores:
    - 得分 是 85 分 → `(identity-91 :ARG1 (得分-00 …) :ARG2 (score-entity :value 85 :unit (分)))`.
    - 10 分 满分 下 给 6.7 分 → `(score-on-scale-91 :ARG1 6.7 :ARG3 10)`.
  - Game-mechanic definitions "X 即 [action]" → `(identity-91 :ARG1 X :ARG2 action-event)`.
    - With the result "以 立体 形式 显示 证物 ， 让 玩家 检查 …" → `:ARG2 (have-reason-91 :ARG1 (让-02 …) :ARG2 (显示-01 …))`.
    - 重组 轨道 ， 使 球 通过 轨道 到达 终点 以 解除 锁 → `(重组-01 :cause-of (consecutive :op1 (通过-02 …) :op2 (到达-01 …)) :purpose (解除-01 …))`.
  - 控制 柯南 踢 球 / 避过 障碍物 → `(控制-01 :ARG1 (individual-person "柯南" :ARG0-of (踢-01 …)))`.
- **News of attacks and events:**
  - 发生爆炸 → `爆炸-01`.
  - 致使/造成 a result → `(爆炸-01 :cause-of (and …))`. This is the only place to use `:cause-of` besides 使 in game mechanics.
  - 在 爆炸 中 身亡 → `(身亡-01 :ARG0 (人 :quant 23) :reason (爆炸-01))`.
  - 包括 儿童 在内 59 人 → `(人 :quant 59 :ARG0-of (包括-01 :ARG1 (儿童)))`. A trailing "，包括 A、B" is a second clause, `(and :op1 … :op2 (包括-01 …))`.
  - 伤者 中 有 12 人 是 儿童 → `(identity-91 :ARG1 (人 :quant 12 :ARG1-of (include-91 :ARG2 (者 …))) :ARG2 (儿童))`.
- **Recorded constructions:**
  - 以 X 为 Y:
    - 以 纽约 为 灵感 设计 … → `(为-02 :ARG0 X :ARG1 (灵感) :purpose (设计-01 …))`.
    - 以 胶带 作为 材料 → `(作为-01 :ARG1 (胶带) :ARG2 (材料))`.
    - 以 重现 X 的 方式 → `:manner (方式 :ARG1-of (identity-91 :ARG2 (重现-01 …)))`.
  - 提出 … 的 提案 → `(提出-01 :ARG1 (提案-01 …))`. 为 X 设计 → `:affectee X`.
  - 凭借 X → `:reason (凭借-01 …)`. 在 X 的 指令 下 → `:cause (指令 :possessor X)`.
  - 不但 没有 X, 反 Y → `(Y :substitute (X :polarity -))`.
  - Content nouns: `(机会 :ARG1-of (identity-91 :ARG2 (销售-01 …)))`.
  - Sentence-initial linkers:
    - 此外/另外/然后 → `(and :op1 (implicit-predicate) :op2 clause)`.
    - 原来 → `(have-reason-91 :ARG1 (implicit-predicate) :ARG2 …)`.
    - 比如 X → `(implicit-argument :example X)`.
- **Demonstratives, quantifiers and possession:**
  - 此/这/该 X → `(X :mod (此))`. Keep `:mod (此)` on every 此 游戏; both runs dropped it.
  - 每个 X → `(X :mod (每个))`; 所有/许多/大量/不少/大部分/全部 X → `(X :quant (word))`; 其余 的 X → `(其余 :part X)`.
  - X 的 Y → `(Y :possessor X)`. Parts → `:part-of`, or `:part` from the whole (`(部分 :part (证物))` as in the gold, `(位置 :part (概念图))`).
  - Typifying modifiers → `:mod`; subject matter → `:topic`; material → `:material`.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`.
  - Ongoing → `process` or `activity`.
  - States, identity, exist-91, possession, holding a post, 让-02/需要-02 in rule descriptions, 知道 and 揭露 (in the gold) → `state`.
  - Regular acts → `habitual`. Game mechanics: the outer 让-02/需要-02 is `state`, the actions inside are `performance`.
- **Temporal triples. `(A :before B)` means B is earlier than A; `(A :after B)` means B is later than A. The reference always comes first.**
  - A past event → `(document-creation-time :before X)`. Never write `(document-creation-time :after X)`; run 1 did again.
  - A date → `(document-creation-time :before date)` plus `(date :overlap X)`.
  - Present states and game mechanics → `(document-creation-time :overlap X)`.
  - **Narrative progress: link each sentence's main event to the previous sentence's main event as `(previous :after current)`.**
    - Example: `(s3x :after s4x)` = s4 happened after s3.
    - Run 1 reversed it, and run 2 linked almost nothing but DCT.
  - Inside a sentence: "X 后 Y" → `(Y :before X)`; 开发 then 发布 → `(发布-01 :before 开发-01)`; simultaneous → `(e1 :overlap e2)`.
- **Coref:**
  - Link each later mention of the same person, group, place, game, show or episode to its previous mention in another sentence, as a chain: (s3 :same-entity s4), (s4 :same-entity s5).
  - Link the same event too (`:same-event`), including repeated 25 年前 的 惨剧 and an earlier 侦破 案件 referred to by a later 后.
  - A pronoun group that contains a named person → `(they :subset-of …)` or `(二人 :subset-of each member)`.
  - No links inside one sentence. Never link name nodes.

The practice material is given to you in 11 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0008)

The document, one sentence per line: the sentence number, a tab, its words.

1	3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 1853 年 2 月 21 日 获得 授权 ， 于 1854 至 1889 年 间 生产 的 一种 金币 。
2	硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草 组成 的 花环 。
3	1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 分币 。
4	两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。
5	部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。
6	朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 是 别具一格 。
7	金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。
8	虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷入 动荡 后 ， 3 美元 金币 基本上 在 东部 的 商品 交易 中 难得 一见 ， 并且 此后 再也 没有 出现 过 大范围 流通 。
9	3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。
10	这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1870-S 版 ， 确认 存在 的 仅有 一枚 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1u / 美元))
    :ARG2 (s1k / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1h / have-org-role-91
                    :ARG2 (s1m / government-organization
                        :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1x / 雕刻师
                        :mod (s1s / 首席))))
            :aspect performance)
        :ARG0-of (s1a / 获得-01
            :ARG1 (s1a2 / 授权-01
                :aspect performance)
            :temporal (s1d2 / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1g / 生产-01
            :temporal (s1j / 间
                :op1 (s1y / and
                    :op1 (s1d3 / date-entity :year 1854)
                    :op2 (s1d4 / date-entity :year 1889)))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻-01
        :ARG2 (s2z / 正面
            :part-of (s2b / 硬币))
        :ARG1 (s2t / 头像
            :part-of (s2n / 女神
                :mod (s2f / 自由))
            :ARG0-of (s2d / 头戴-00
                :ARG1 (s2h / 头饰
                    :mod (s2g / 公主)
                    :mod (s2y / 原住民
                        :mod (s2m / 美洲)))
                :aspect state))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2j / 中间
            :part-of (s2e / 背面))
        :ARG2 (s2a2 / and
            :op1 (s2v / 面值)
            :op2 (s2r / 年份))
        :aspect state)
    :op3 (s2x / exist-91
        :ARG1 (s2w / 周围)
        :ARG2 (s2q / 花环
            :ARG0-of (s2c / 组成-01
                :ARG1 (s2a3 / and
                    :op1 (s2o / 玉米)
                    :op2 (s2o2 / 小麦)
                    :op3 (s2o3 / 棉花)
                    :op4 (s2o4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-02
    :ARG0 (s3g / 国会
        :mod (s3l / 联邦))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3y / 银质)
            :quant 3
            :unit (s3u / 美分))
        :purpose (s3n / 需要-02
            :ARG0 (s3p / 人
                :refer-number plural)
            :ARG2 (s3s / 使用-01
                :ARG0 s3p
                :ARG1 (s3b / 分币
                    :mod (s3t / 铜质)
                    :ARG0-of (s3h / 不得人心-00
                        :mod (s3v / 很)
                        :aspect state))
                :aspect state)
            :polarity -
            :mod (s3z / 再)
            :temporal (s3j / 今后)
            :temporal (s3k / 时
                :op1 (s3m / 购买-01
                    :ARG0 s3p
                    :ARG1 (s3e / 邮票
                        :quant 3
                        :unit (s3u2 / 美分))
                    :aspect activity))
            :aspect state)
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4d / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4n / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :quant (s5q / 部分))
    :ARG1 (s5f / 方便-02
        :ARG0 (s5c / 金币
            :mod (s5z / 这种))
        :ARG1 (s5b / 购买-01
            :ARG0 (s5p / 人
                :refer-number plural)
            :ARG1 (s5e / 邮票)
            :manner (s5d / 大量)
            :aspect activity)
        :quote s5r
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 想-04
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6b / 办法
            :quant (s6q / 多种)
            :purpose (s6g / 确保-01
                :ARG0 s6p
                :ARG1 (s6x / 显著-01
                    :ARG0 (s6d / 区别-01
                        :ARG0 (s6a2 / and
                            :op1 (s6c / 币
                                :mod (s6w / 新))
                            :op2 (s6j / 金币
                                :quant 2.5
                                :unit (s6u / 美元)))
                        :aspect state)
                    :aspect state)
                :aspect performance))
        :temporal (s6s / 时
            :op1 (s6e / 设计-01
                :ARG0 s6p
                :ARG1 (s6k / 金币)
                :aspect activity))
        :aspect performance)
    :op2 (s6a3 / and
        :op1 (s6o / 薄-01
            :ARG0 (s6y / 坯饼
                :ARG1-of (s6c2 / 采用-01
                    :aspect performance))
            :mod (s6m / 更)
            :aspect state)
        :op2 (s6v / 别具一格-00
            :ARG0 (s6h / 图案
                :ARG1-of (s6i / 设计-01
                    :aspect performance))
            :mod (s6z / 也)
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c / 出产-01
        :ARG1 (s7o / 逾-01
            :ARG1 (s7j / 金币
                :quant 100000
                :unit (s7u / 枚)))
        :temporal (s7y / 年
            :ord (s7r / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 (s7k / 金币)
                    :aspect performance)))
        :mod (s7z / 就)
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7d / 程度
            :topic (s7f / 流通-01
                :ARG0 (s7p / thing :refer-person 3rd :refer-number singular)
                :aspect state))
        :mod (s7v / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / but-91
        :ARG1 (s8c / and
            :op1 (s8d / 接受-01
                :ARG0 (s8e / 地区
                    :quant (s8q / 部分)
                    :part-of (s8f / 西岸
                        :place (s8g / country
                            :name (s8n / name :op1 "美国"))))
                :ARG1 (s8h / 纸币)
                :polarity -
                :aspect state)
            :op2 (s8i / 使用-01
                :ARG0 s8e
                :ARG1 (s8j / and
                    :op1 (s8k / 金币)
                    :op2 (s8l / 银币))
                :mod (s8m / 只)
                :aspect state))
        :ARG2 (s8o / 不同-01
            :ARG0 (s8p / 情况
                :place (s8r / 东部))
            :mod (s8s / 截然)
            :aspect state))
    :op2 (s8t / 难得一见-00
        :ARG1 (s8u / 金币
            :quant 3
            :unit (s8v / 美元))
        :place (s8w / 中
            :op1 (s8x / 交易
                :mod (s8y / 商品)
                :place (s8z / 东部)))
        :mod (s8aa / 基本上)
        :mod (s8ab / 特别)
        :temporal (s8ac / 后
            :op1 (s8ad / 陷入-01
                :ARG0 (s8ae / 经济)
                :ARG1 (s8af / 动荡)
                :reason (s8ag / 爆发-01
                    :ARG1 (s8ah / 内战)
                    :aspect performance)
                :aspect performance))
        :aspect state)
    :op3 (s8ai / 出现-01
        :ARG1 (s8aj / 流通-01
            :ARG0 s8u
            :mod (s8ak / 大范围)
            :aspect process)
        :polarity -
        :temporal (s8al / 此后)
        :mod (s8am / 再也)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9t / 停产-01
        :ARG0 (s9j / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9a / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 (s9p / thing :refer-person 3rd :refer-number singular)
                :aspect performance)
            :aspect performance)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / but-91
        :ARG1 (s10c / and
            :op1 (s10d / 存在-01
                :ARG0 (s10e / 硬币
                    :mod (s10f / 这种))
                :ARG1 (s10g / 版本
                    :quant (s10q / 多种)
                    :mod (s10h / 年份))
                :aspect state)
            :op2 (s10i / 少-01
                :ARG1 (s10j / 铸造量
                    :possessor (s10k / 版本
                        :quant (s10l / 许多)
                        :ARG1-of (s10m / include-91
                            :ARG2 s10g)))
                :mod (s10n / 都)
                :degree (s10o / 很)
                :aspect state))
        :ARG2 (s10p / identity-91
            :ARG1 (s10r / 品种
                :ARG1-of (s10s / have-degree-91
                    :ARG2 (s10t / 罕见-01
                        :aspect state)
                    :ARG3 (s10u / 最)))
            :ARG2 (s10v / 版
                :name (s10w / name :op1 "1870-S")
                :ARG1-of (s10x / 打造-01
                    :ARG0 (s10y / government-organization
                        :name (s10z / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10aa / date-entity :year 1870)
                    :aspect performance))
            :mod (s10ab / 还是)
            :aspect state))
    :op2 (s10ac / 确认-01
        :ARG1 (s10ad / 存在-01
            :ARG1 (s10ae / 枚
                :quant 1)
            :aspect state)
        :mod (s10af / 仅)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1i)
               (s1i :overlap s1d)
               (s1d :overlap s1a)
               (s1d :overlap s1g)
               (s1i :after s2i)
               (s2i :overlap s2k)
               (s2i :overlap s2x)
               (document-creation-time :before s3a)
               (s1i :after s3a)
               (s3a :overlap s3f)
               (s3f :after s3n)
               (s3a :after s4t)
               (s4t :overlap s4a)
               (s4a :overlap s4d)
               (document-creation-time :before s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6e)
               (s6t :overlap s6g)
               (s6t :overlap s6o)
               (s6t :overlap s6v)
               (document-creation-time :before s7c)
               (s7c :before s7t)
               (s7c :overlap s7l)
               (document-creation-time :before s8b)
               (s8b :overlap s8d)
               (s8b :overlap s8i)
               (s8b :overlap s8o)
               (s8b :after s8t)
               (s8t :before s8ad)
               (s8ad :before s8ag)
               (s8t :after s8ai)
               (document-creation-time :before s9t)
               (s9t :after s9z)
               (document-creation-time :before s10b)
               (s10b :overlap s10d)
               (s10b :overlap s10i)
               (s10b :overlap s10p)
               (s10p :before s10x)
               (s10b :overlap s10ac))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1a)
            (author :full-affirmative s1g)
            (author :full-affirmative s2k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2x)
            (author :full-affirmative s3a)
            (s3a :full-affirmative s3f)
            (s3f :unspecified s3n)
            (s3n :unspecified s3s)
            (s3n :unspecified s3m)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4d)
            (author :full-affirmative s5r)
            (s5r :full-affirmative s5f)
            (s5r :full-affirmative s5b)
            (author :full-affirmative s6t)
            (s6t :unspecified s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s6d)
            (author :full-affirmative s6e)
            (author :full-affirmative s6o)
            (author :full-affirmative s6v)
            (author :full-affirmative s6c2)
            (author :full-affirmative s6i)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-negative s8d)
            (author :full-affirmative s8i)
            (author :full-affirmative s8o)
            (author :full-affirmative s8t)
            (author :full-affirmative s8ad)
            (author :full-affirmative s8ag)
            (author :full-negative s8ai)
            (author :full-affirmative s8aj)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9a)
            (author :full-affirmative s9f)
            (author :full-affirmative s10d)
            (author :full-affirmative s10i)
            (author :full-affirmative s10p)
            (author :full-affirmative s10t)
            (author :full-affirmative s10x)
            (author :full-affirmative s10ac)
            (author :full-affirmative s10ad))
    :coref ((s1k :same-entity s2b)
            (s2b :same-entity s3c)
            (s1p :same-entity s6p)
            (s1k :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6k)
            (s6k :same-entity s7k)
            (s7k :same-entity s8u)
            (s8u :same-entity s9j)
            (s9j :same-entity s10e)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s3f :same-event s4d)
            (s4d :same-event s9f)
            (s3p :same-entity s5p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1u / 美元)))
    :ARG2 (s1k / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1h / have-org-role-91
                    :ARG2 (s1o / government-organization
                        :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1g / 雕刻师
                        :mod (s1g2 / 首席))))
            :aspect performance)
        :ARG1-of (s1a / 获得-01
            :ARG0 s1k
            :ARG1 (s1z / 授权-01
                :aspect performance)
            :temporal (s1t / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1r / 生产-01
            :temporal (s1j / 间
                :op1 (s1sl / slash
                    :op1 (s1y1 / date-entity :year 1854)
                    :op2 (s1y2 / date-entity :year 1889)))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2t / 头像
            :part-of (s2n / 女神
                :mod (s2m / 自由)
                :ARG0-of (s2h / 头戴-01
                    :ARG1 (s2d / 头饰
                        :mod (s2g / 公主
                            :mod (s2y / 原住民
                                :mod (s2z / 美洲)))))))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2b / 中间
            :part-of (s2e / 背面
                :part-of s2c))
        :ARG2 (s2o / and
            :op1 (s2p / 面值)
            :op2 (s2q / 年份))
        :aspect state)
    :op3 (s2x / exist-91
        :ARG1 (s2r / 周围)
        :ARG2 (s2w / 花环
            :ARG0-of (s2u / 组成-01
                :ARG1 (s2v / and
                    :op1 (s2j / 玉米)
                    :op2 (s2l / 小麦)
                    :op3 (s2l2 / 棉花)
                    :op4 (s2l3 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-02
    :ARG0 (s3g / 国会
        :mod (s3l / 联邦))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3s / 银)
            :mod (s3m / monetary-quantity
                :quant 3
                :unit (s3u / 美分)))
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n / 需要-02
        :polarity -
        :ARG0 (s3p / 人
            :refer-number plural)
        :ARG2 (s3e / 使用-01
            :ARG0 s3p
            :ARG1 (s3b / 分币
                :material (s3t / 铜)
                :ARG1-of (s3h / 不得人心-00
                    :mod (s3v / 很)
                    :aspect state))
            :aspect state)
        :mod (s3z / 再)
        :temporal (s3j / 今后)
        :temporal (s3w / 时
            :op1 (s3q / 购买-01
                :ARG0 s3p
                :ARG1 (s3y / 邮票
                    :mod (s3m2 / monetary-quantity
                        :quant 3
                        :unit (s3u2 / 美分)))
                :aspect performance))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4i / 发行-01
                :ARG1 (s4c / 金币
                    :mod (s4m / monetary-quantity
                        :quant 3
                        :unit (s4u / 美元)))
                :aspect performance)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4n / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :quant (s5b / 部分))
    :ARG1 (s5f / 方便-02
        :ARG0 (s5c / 金币
            :mod (s5z / 这种))
        :ARG1 (s5g / 购买-01
            :ARG0 (s5p / 人
                :refer-number plural)
            :ARG1 (s5y / 邮票)
            :manner (s5d / 大量)
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 想-04
        :ARG0 (s6p / individual-person
            :name (s6n2 / name :op1 "朗埃克"))
        :ARG1 (s6o / 办法
            :quant (s6q / 多种)
            :ARG1-of (s6i / identity-91
                :ARG2 (s6e / 确保-01
                    :ARG0 s6p
                    :ARG1 (s6d / 区别-01
                        :ARG0 (s6n / 币
                            :mod (s6x / 新))
                        :ARG1 (s6c / 金币
                            :mod (s6m / monetary-quantity
                                :quant 2.5
                                :unit (s6u / 美元)))
                        :ARG0-of (s6k / 显著-01
                            :aspect state))
                    :aspect performance)
                :aspect state))
        :temporal (s6w / 时
            :op1 (s6s / 设计-01
                :ARG0 s6p
                :ARG1 (s6g / 金币)
                :aspect performance))
        :aspect performance)
    :op2 (s6b / and
        :op1 (s6h / 薄-01
            :ARG0 (s6z / 坯饼
                :ARG1-of (s6j / 采用-01
                    :aspect performance))
            :mod (s6y / 更)
            :aspect state)
        :op2 (s6l / 别具一格-01
            :ARG0 (s6r / 图案
                :ARG1-of (s6v / 设计-01
                    :aspect performance))
            :mod (s6w2 / 也)
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7v / 逾-01
            :ARG1 (s7c / 金币
                :quant 100000
                :unit (s7u / 枚)))
        :temporal (s7y / 年
            :ord (s7d / ordinal-entity :value 1)
            :duration-of (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 s7c
                    :aspect performance)))
        :mod (s7j / 就)
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7e / 程度
            :mod (s7f / 流通-01
                :ARG0 s7c
                :aspect process))
        :mod (s7k / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8d / 地区
                :quant (s8q / 部分)
                :place (s8w / 岸
                    :mod (s8x / 西)
                    :place (s8c / country
                        :name (s8n / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :aspect state)
        :op2 (s8u / 使用-01
            :ARG0 s8d
            :ARG1 (s8m / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :mod (s8o / 只能)
            :aspect state))
    :ARG2 (s8e / and
        :op1 (s8f / 不同-01
            :ARG0 (s8h / 情况
                :possessor (s8i / 东部))
            :mod (s8k / 截然)
            :aspect state)
        :op2 (s8l / 难得-01
            :ARG0 (s8r / 见-01
                :ARG1 (s8t / 金币
                    :mod (s8p / monetary-quantity
                        :quant 3
                        :unit (s8s / 美元)))
                :place (s8v / 中
                    :op1 (s8aa / 交易-01
                        :ARG1 (s8ab / 商品)
                        :place s8i))
                :aspect performance)
            :temporal (s8ac / 后
                :op1 (s8ad / 陷入-01
                    :ARG0 (s8ae / 经济)
                    :ARG1 (s8af / 动荡-01
                        :ARG0 s8ae
                        :aspect state)
                    :reason (s8ag / 爆发-01
                        :ARG1 (s8ah / 内战)
                        :aspect performance)
                    :aspect performance))
            :mod (s8ai / 基本上)
            :mod (s8aj / 特别)
            :aspect state)
        :op3 (s8ak / 出现-01
            :polarity -
            :ARG1 (s8al / 流通-01
                :ARG0 s8t
                :mod (s8am / 大范围)
                :aspect process)
            :temporal (s8an / 此后)
            :mod (s8ao / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9t / 停产-01
        :ARG0 (s9g / 金币
            :mod (s9m / monetary-quantity
                :quant 3
                :unit (s9u / 美元)))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9h / 国会)
        :ARG1 (s9a / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9g
                :aspect performance)
            :aspect performance)
        :temporal (s9n / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG0 (s10c / 硬币
                :mod (s10z / 这种))
            :ARG1 (s10v / 版本
                :quant (s10q / 多种)
                :mod (s10y / 年份))
            :aspect state)
        :op2 (s10h / have-mod-91
            :ARG1 (s10l / 量
                :mod (s10m / 铸造-01
                    :ARG1 (s10w / 版本
                        :quant (s10x / 许多)
                        :part-of s10v)
                    :aspect performance))
            :ARG2 (s10s / 少)
            :mod (s10d / 都)
            :mod (s10k2 / 很)
            :aspect state))
    :ARG2 (s10i / and
        :op1 (s10j / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (s10k / have-degree-91
                    :ARG2 (s10r / 罕见)
                    :ARG3 (s10t / 最)))
            :ARG2 (s10n / product
                :name (s10na / name :op1 "1870-S" :op2 "版")
                :ARG1-of (s10o2 / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10gn / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10dt / date-entity :year 1870)
                    :aspect performance))
            :mod (s10o / 还是)
            :aspect state)
        :op2 (s10f / 确认-01
            :ARG1 (s10u / 存在-01
                :ARG1 (s10g2 / 硬币
                    :quant 1
                    :unit (s10ua / 枚)
                    :mod (s10ub / 仅有))
                :aspect state)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1a)
               (document-creation-time :before s1r)
               (s1t :overlap s1a)
               (document-creation-time :overlap s2k)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2x)
               (document-creation-time :before s3a)
               (s3d :overlap s3a)
               (s3a :after s4t)
               (document-creation-time :before s4t)
               (document-creation-time :overlap s5r)
               (document-creation-time :before s6t)
               (s6t :overlap s6s)
               (document-creation-time :before s7o)
               (document-creation-time :before s7l)
               (s7o :before s7t)
               (document-creation-time :before s8j)
               (document-creation-time :before s8f)
               (document-creation-time :before s8l)
               (document-creation-time :before s8ak)
               (s8l :before s8ad)
               (s8ad :before s8ag)
               (document-creation-time :before s9t)
               (document-creation-time :before s9z)
               (s9t :after s9z)
               (s9d :overlap s9t)
               (document-creation-time :overlap s10e)
               (document-creation-time :overlap s10h)
               (document-creation-time :overlap s10j)
               (document-creation-time :overlap s10f))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1a)
            (author :full-affirmative s1r)
            (author :full-affirmative s2k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2x)
            (author :full-affirmative s3a)
            (s3a :unspecified s3n)
            (author :full-negative s3n)
            (author :full-affirmative s4t)
            (author :full-affirmative s5s)
            (s5s :partial-affirmative s5f)
            (author :full-affirmative s6t)
            (author :full-affirmative s6h)
            (author :full-affirmative s6l)
            (s6t :unspecified s6e)
            (author :full-affirmative s7o)
            (author :full-affirmative s7l)
            (author :full-negative s8j)
            (author :full-affirmative s8u)
            (author :full-affirmative s8f)
            (author :full-affirmative s8l)
            (author :full-negative s8ak)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s10e)
            (author :full-affirmative s10h)
            (author :full-affirmative s10j)
            (author :full-affirmative s10f))
    :coref ((s1k :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6g)
            (s6g :same-entity s7c)
            (s7c :same-entity s8t)
            (s8t :same-entity s9g)
            (s9g :same-entity s10c)
            (s1p :same-entity s6p)
            (s3g :same-entity s4g)
            (s4g :same-entity s9h)
            (s3y :same-entity s5y)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 设计-01
    :ARG0 (s1x2 / 雕刻师
        :name (s1n / name
            :op1 "詹姆斯"
            :op2 "巴顿"
            :op3 "朗埃克")
        :ARG1-of (s1h / have-rel-role-91
            :ARG2 (s1x7 / 首席
                :possessor (s1g / government-organization
                    :name (s1n3 / name
                        :op1 "铸币局")
                    :possessor (s1c / country
                        :name (s1n2 / name
                            :op1 "美国"))))))
    :ARG1 (s1x4 / 金币
        :name (s1t / three-dollar-piece)
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1x3 / 美元))
        :ARG0-of (s1x8 / 获得-01
            :ARG1 (s1x9 / 授权)
            :time (s1d / date-entity
                :year 1853
                :month 2
                :day 21)
            :aspect performance)
        :ARG1-of (s1x6 / 生产-01
            :year2 (s1d2 / date-interval
                :op1 1853
                :op2 1889)
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2x2 / 头像
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2x3 / 女神
                    :mod (s2x4 / 自由)
                    :ARG0-of (s2x13 / 头戴-01
                        :ARG1 (s2x14 / 头饰
                            :possessor (s2x6 / 公主
                                :ARG1-of (s2h / have-rel-role-91
                                    :ARG2 (s2x8 / 原住民
                                        :place (s2x5 / 美洲)))))))))
        :aspect state
        :place (s2x7 / 正面))
    :op2 (s2i4 / identity-91
        :ARG1 s2c
        :ARG2 (s2a3 / and
            :op1 (s2x12 / 年份)
            :op2 (s2x9 / 面值))
        :place (s2x10 / 背面
            :part (s2x11 / 中间))
        :aspect state)
    :op3 (s2x15 / 有-03
        :ARG1 (s2s2 / s2c)
        :ARG2 (s2w / 花环
            :ARG0-of (s2x17 / 组成-01
                :ARG1 (s2a2 / and
                    :op1 (s2x21 / 玉米)
                    :op2 (s2x20 / 小麦)
                    :op3 (s2x19 / 棉花)
                    :op4 (s2x18 / 烟草))))
        :aspect state
        :place (s2x16 / 周围)))

# ::snt 3
# sentence level graph:
(s3x / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name
            :op1 "联邦"
            :op2 "国会"))
    :ARG1 (s3x2 / 发行-01
        :ARG1 (s3x3 / 硬币
            :unit (s3x4 / 美分)
            :quant 3
            :material (s3x15 / 银质))
        :aspect performance)
    :aspect performance
    :time (s3d / date-entity
        :year 1851)
    :purpose (s3x10 / 需要-01
        :ARG0 (s3x5 / 人们)
        :ARG1 (s3x14 / 使用-01
            :ARG1 (s3x7 / 分币
                :material (s3x12 / 铜质)
                :mod (s3x13 / 不得人心))
            :aspect endeavor
            :temporal (s3x6 / 时
                :op1 (s3x9 / 购买-01
                    :ARG0 s3x5
                    :ARG1 (s3x19 / 邮票
                        :quant 3
                        :unit (s3x20 / 美分))
                    :temporal (s3x16 / 今后)
                    :aspect activity)))))

# ::snt 4
# sentence level graph:
(s4x / 发行-01
    :ARG0 (s4g / government-organization
        :name (s4n / name
            :op1 "国会"))
    :ARG1 (s4x7 / 金币
        :quant 3
        :unit (s4x8 / 美元))
    :temporal (s4x2 / 后
        :op1 (s4x3 / 两年))
    :aspect performance
    :manner (s4x5 / 授权-01
        :ARG0 (s4x6 / 法案)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5x / 认为-01
    :ARG0 (s5x2 / 来源
        :mod (s5x3 / 部分))
    :ARG1 (s5i2 / identity-91
        :ARG1 (s5x4 / 金币
            :mod (s5x5 / 这)
            :unit (s5x11 / 种))
        :purpose (s5x6 / 方便-01
            :ARG0 (s5x7 / 人们)
            :ARG1 (s5x8 / 购买-01
                :ARG1 (s5x9 / 邮票)
                :mod (s5x10 / 大量)
                :aspect process)
            :aspect habitual))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-01
    :ARG0 (s6p / person
        :name (s6n / name
            :op1 "朗埃克"))
    :ARG1 (s6x11 / 办法
        :purpose (s6e / 确保-01
            :ARG1 (s6e2 / exist-91
                :ARG1 (s6a2 / and
                    :op1 (s6x8 / 新币)
                    :op2 (s6x9 / 金币
                        :quant 2.5
                        :unit (s6x10 / 美元)))
                :ARG2 (s6x6 / 区别
                    :mod (s6x7 / 显著)))
            :aspect state)
        :quant (s6x3 / 多)
        :unit (s6x4 / 种)
        :ARG1-of (s6i2 / identity-91
            :ARG2 (s6a / and
                :op1 (s6x12 / 薄-01
                    :ARG0 (s6x13 / 坯饼)
                    :aspect state)
                :op2 (s6x14 / 别具一格-01
                    :ARG0 (s6x15 / 图案
                        :part-of (s6x16 / 设计))
                    :aspect state))))
    :aspect performance
    :temporal (s6t / 时
        :op1 (s6d2 / 设计-01
            :ARG0 s6p
            :ARG1 (s6x2 / 金币))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7x / 出产-01
        :ARG1 (s7x1 / 金币
            :ARG1-of (s7x9 / 超过
                :unit (s7x10 / 枚)
                :quant "10万"
                :aspect performance))
        :aspect performance
        :temporal (s7x3 / 后
            :op1 (s7x4 / 投产-01
                :ARG1 s7x1
                :temporal (s7t2 / temporal-quantity
                    :unit (s7x6 / 年)
                    :ord (s7o / ordinal-entity
                        :value (s7x5 / 1)))
                :aspect performance)))
    :op2 (s7x7 / 有限-01
        :ARG0 (s7x11 / 流通-01
            :part (s7x2 / 程度))
        :degree (s7x8 / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b2 / but-91
    :op1 (s8a / and
        :op1 (s8x4 / 接受-01
            :ARG0 (s8x3 / 地区
                :mod (s8x8 / 部分)
                :place (s8x5 / 西岸
                    :part-of (s8c / country
                        :name (s8n / name
                            :op1 "美国"))))
            :ARG1 (s8x10 / 纸币)
            :aspect state)
        :op2 (s8x2 / 使用-01
            :ARG1 (s8a2 / and
                :op1 (s8x11 / 金币)
                :op2 (s8x12 / 银币))
            :mod (s8x6 / 只能)
            :aspect state))
    :op2 (s8j / 不同
        :ARG0 (s8k / 情况
            :place (s8c2 / country-region
                :name (s8n4 / name
                    :op1 "东部")))
        :aspect state
        :example (s8a3 / and
            :op1 (s8x17 / 一见
                :ARG1 (s8x18 / 金币
                    :quant 3
                    :unit (s8x19 / 美元))
                :place (s8c3 / country-region
                    :name (s8n3 / name
                        :op1 "东部")
                    :part-of (s8s / s8c))
                :aspect habitual
                :mod (s8x23 / 难得))
            :op2 (s8x24 / 出现-01
                :ARG1 (s8x15 / 流通
                    :ARG0 s8x18
                    :mod (s8x16 / 大范围))
                :aspect performance
                :mod (s8x14 / 再也))
            :temporal (s8x9 / 后
                :op1 (s8x13 / 陷入-01
                    :ARG0 (s8x21 / 经济)
                    :ARG1 (s8x7 / 动荡)
                    :reason (s8x20 / 爆发-01
                        :ARG0 (s8x22 / 内战))
                    :aspect performance)
                :mod (s8x / 特别)))))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 停产-01
        :ARG0 (s9x2 / 金币
            :quant 3
            :unit (s9x3 / 美元))
        :temporal (s9x4 / date-entity
            :year 1889)
        :aspect performance)
    :op2 (s9x5 / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name
                :op1 "国会"))
        :ARG1 (s9x9 / 授权-01
            :ARG1-of (s9x10 / 发行-01
                :ARG1 s9x2)
            :aspect performance)
        :aspect performance
        :temporal (s9x8 / 次年)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10x8 / 硬币
                :unit (s10x9 / 种)
                :mod (s10x10 / 这))
            :ARG2 (s10x2 / 版本
                :mod (s10x3 / 年份
                    :mod (s10x4 / 多种)))
            :aspect state)
        :op2 (s10x5 / 少-01
            :ARG1 (s10x6 / 铸造量
                :possessor (s10x7 / 版本
                    :quant (s10x16 / 许多)
                    :mod (s10x17 / 其中)))
            :aspect state))
    :op2 (s10a2 / and
        :op1 (s10i3 / identity-91
            :ARG1 (s10x11 / 品种
                :mod (s10x12 / 罕见
                    :degree intensifier))
            :ARG2 (s10p / product
                :name (s10n2 / name
                    :op1 "1870-S"
                    :op2 "版")
                :ARG1-of (s10x13 / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n / name
                            :op1 "铸币局")
                        :possessor (s10x14 / 旧金山))
                    :aspect performance)
                :ARG1-of (s10x18 / 存在-01
                    :aspect activity)))
        :op2 (s10h3 / have-quant-91
            :ARG1 s10p
            :ARG2 (s10x15 / 一枚
                :quant 1
                :unit (s10x / 枚))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1x)
        (s1x :after s1x6)
        (document-creation-time :before s2x)
        (document-creation-time :before s2i4)
        (present-reference :overlap s2x)
        (present-reference :overlap s2i4)
        (present-reference :overlap s2x15)
        (s3x :after s3x14)
        (document-creation-time :after s3x)
        (s3x6 :overlap s3x14)
        (s3x :after s3x2)
        (s3x :after s3x9)
        (s3x9 :overlap s3x14)
        (s3d :after s4x3)
        (s4x :after s4x2)
        (s4x :after s4x5)
        (document-creation-time :before s5x)
        (s5x6 :overlap s5x8)
        (s5x :after s5x6)
        (document-creation-time :before s6x)
        (s6x :after s6i2)
        (s6x :after s6e)
        (s6d2 :overlap s6x)
        (s6x12 :overlap s6x14)
        (document-creation-time :before s7x)
        (s7x :after s7x7)
        (s8x4 :contained s8x2)
        (s8x20 :after s8x13)
        (s8x13 :overlap s8x23)
        (s8x13 :after s8x24)
        (document-creation-time :before s8x4)
        (s8x20 :after s8x15)
        (s8x13 :after s8x17)
        (s9x :after s9x5)
        (document-creation-time :before s9x)
        (s9x5 :after s9x9)
        (s9x9 :after s9x10)
        (s10h :contained s10i3)
        (s10h :contained s10x13)
        (s10x13 :overlap s10x18)
        (present-reference :overlap s10x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x15)
        (author :full-affirmative s2i4)
        (author :full-affirmative s3x)
        (author :full-negative s3x14)
        (root :modal author)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x9)
        (author :partial-affirmative s3x9)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x)
        (root :partial-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x)
        (root :partial-affirmative s5x8)
        (author :full-affirmative s6x)
        (author :full-affirmative s6e2)
        (root :modal author)
        (author :full-affirmative s6e)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6x14)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x12)
        (root :modal author)
        (author :full-affirmative s7x9)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-negative s8x4)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8j)
        (author :partial-negative s8x17)
        (author :full-negative s8x24)
        (author :full-affirmative s8x13)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x9)
        (author :full-affirmative s9x5)
        (root :modal author)
        (author :full-affirmative s10a)
        (root :modal author)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h3)
        (author :full-affirmative s10x16))
    :coref ((s1x4 :same-entity s2c)
        (s4x7 :same-entity s5x4)
        (s9x2 :same-entity s10x8)))

### Differences between run 1 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (12 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿" ... (23 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: and :op1 刻有-01; 刻有-01; 刻有-01 :ARG1 硬币; 刻有-01 :ARG2 头像; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲 ... (14 more)
  you have, the gold does not: and :op1 刻-01; 刻-01; 刻-01 :ARG2 正面; 硬币 :part 正面; 刻-01 :ARG1 头像; 女神 :part 头像; 头戴-00 :ARG0 头像; 头戴-00; 头戴-00 :ARG1 头饰; 头饰 :mod 公主; 头饰 :mod 原住民; 原住民 :mod 美洲; 头戴-00 :aspect state; 刻-01 :aspect state ... (9 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 授权-01 :ARG1 发行-01; 硬币 :material 银质; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们 ... (9 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 授权-02 :ARG2 发行-01; 硬币 :mod 银质; 发行-01 :purpose 需要-02; 需要-02; 需要-02 :ARG0 人; 人; 人 :refer-number plural; 需要-02 :ARG2 使用-01; 使用-01 :ARG0 人 ... (16 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量 ... (2 more)
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 人 :refer-number plural; 购买-01 :manner 大量; 购买-01 :aspect activity; 方便-02 :quote 认为-01; 方便-02 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; exist-91 :ARG2 区别; 区别; 区别 :mod 显著; 显著 ... (17 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :ARG0 individual-person; 确保-01 :ARG1 显著-01; 显著-01; 显著-01 :ARG0 区别-01; 区别-01; 区别-01 :ARG0 and ... (27 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG1 逾-01; 逾-01; 逾-01 :ARG1 金币; 金币 :quant 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度 ... (7 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; country :part 西岸; 使用-01 :mod 只能; 只能; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部" ... (23 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 and; 地区 :quant 部分; 西岸 :part 地区; 西岸 :place country; 接受-01 :polarity -; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; but-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :place 东部; 东部 ... (30 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01; 发行-01 :ARG1 金币
  you have, the gold does not: 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; 版本 :mod 其中; 其中; but-91 :op2 and ... (22 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; 存在-01 :aspect state; include-91 :ARG1 版本; include-91; include-91 :ARG2 版本; 少-01 :mod 都; 都 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 发行-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (方便-01(s5) :overlap 购买-01(s5)) ... (40 more)
  you have, the gold does not: (document-creation-time :before identity-91(s1)); (identity-91(s1) :overlap 设计-01(s1)); (设计-01(s1) :overlap 获得-01(s1)); (设计-01(s1) :overlap 生产-01(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s1) :after identity-91(s2)); (identity-91(s2) :overlap 刻-01(s2)); (identity-91(s2) :overlap exist-91(s2)); (author :full-affirmative 刻-01(s2)); (author :full-affirmative exist-91(s2)); (document-creation-time :before 授权-02(s3)); (identity-91(s1) :after 授权-02(s3)); (授权-02(s3) :overlap 发行-01(s3)); (发行-01(s3) :after 需要-02(s3)); (author :full-affirmative 授权-02(s3)); (授权-02(s3) :full-affirmative 发行-01(s3)); (发行-01(s3) :unspecified 需要-02(s3)); (需要-02(s3) :unspecified 使用-01(s3)); (需要-02(s3) :unspecified 购买-01(s3)); (硬币(s2) :same-entity 硬币(s3)); (授权-02(s3) :after 通过-01(s4)); (通过-01(s4) :overlap 授权-01(s4)); (授权-01(s4) :overlap 发行-01(s4)); (author :full-affirmative 通过-01(s4)); (金币(s1) :same-entity 金币(s4)); (国会(s3) :same-entity 国会(s4)); (发行-01(s3) :same-event 发行-01(s4)); (认为-01(s5) :overlap 方便-02(s5)) ... (51 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (8 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克" ... (22 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面 ... (7 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 女神 :part 头像; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91; exist-91 :ARG1 周围; exist-91 :ARG2 花环 ... (2 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 授权-01 :ARG1 发行-01; 硬币 :unit 美分; 硬币 :quant 3; 硬币 :material 银质; 银质; 授权-01 :aspect performance; 授权-01 :time date-entity ... (16 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 授权-02 :ARG2 发行-01; 硬币 :material 银; 银; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 授权-02 :temporal date-entity; 授权-02 :purpose 需要-02 ... (27 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量 ... (2 more)
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 人 :refer-number plural; 购买-01 :manner 大量; 购买-01 :aspect performance; 方便-02 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; and :op2 金币; 金币 :quant 2.5; 金币 :unit 美元 ... (15 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; identity-91 :ARG2 确保-01; 确保-01 :ARG0 individual-person; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG0 币; 币 ... (27 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG1 逾-01; 逾-01; 逾-01 :ARG1 金币; 金币 :quant 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 后 :duration 年; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通-01 ... (3 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; 西岸; country :part 西岸; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state ... (26 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :quant 部分; 地区 :place 岸; 岸; 岸 :mod 西; 西; 岸 :place country; 使用-01 :ARG0 地区; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :possessor 东部 ... (41 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 金币 :quant 3; 金币 :unit 美元; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01
  you have, the gold does not: 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量 ... (21 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; 版本 :part 版本; 存在-01 :aspect state; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 量; 量; 量 :mod 铸造-01 ... (36 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 发行-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (author :full-affirmative 授权-01(s4)); (author :full-affirmative 发行-01(s4)) ... (45 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before 获得-01(s1)); (document-creation-time :before 生产-01(s1)); (date-entity(s1) :overlap 获得-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :overlap exist-91(s2)); (author :full-affirmative exist-91(s2)); (document-creation-time :before 授权-02(s3)); (date-entity(s3) :overlap 授权-02(s3)); (author :full-affirmative 授权-02(s3)); (授权-02(s3) :unspecified 需要-02(s3)); (author :full-negative 需要-02(s3)); (授权-02(s3) :after 通过-01(s4)); (document-creation-time :before 通过-01(s4)); (author :full-affirmative 通过-01(s4)); (硬币(s2) :same-entity 金币(s4)); (国会(s3) :same-entity 国会(s4)); (document-creation-time :overlap 认为-01(s5)); (author :full-affirmative 来源(s5)); (来源(s5) :partial-affirmative 方便-02(s5)); (邮票(s3) :same-entity 邮票(s5)); (document-creation-time :before 想-04(s6)); (想-04(s6) :overlap 设计-01(s6)); (author :full-affirmative 想-04(s6)); (想-04(s6) :unspecified 确保-01(s6)); (金币(s5) :same-entity 金币(s6)); (individual-person(s1) :same-entity individual-person(s6)) ... (22 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1d / 装置
            :ord (s1o / ordinal-entity :value 1)
            :unit (s1u / 款)
            :possessor (s1c2 / 公司)
            :mod (s1x / 现实
                :ARG1-of (s1e / 增强-01))
            :ARG1-of (s1i / identity-91
                :ARG2 (s1p2 / product
                    :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))))
        :aspect performance)
    :op2 (s1p / 定价-01
        :ARG0 s1d
        :ARG1 (s1m / monetary-quantity
            :quant 3499
            :unit (s1u2 / 美元))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2s / 上
        :op1 (s2h / 活动
            :temporal (s2d / date-entity
                :weekday (s2w / 星期一)
                :timezone (s2t / 时间
                    :mod (s2x / 西岸
                        :part-of (s2g / country
                            :name (s2n3 / name :op1 "美国")))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3d / 搭载-01
        :ARG0 (s3m / 显示器
            :mod (s3m2 / 头戴))
        :ARG1 (s3b / and
            :op1 (s3c / 传感器
                :quant 5
                :unit (s3u / 个))
            :op2 (s3j / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3p / 配置-01
        :ARG1 (s3r / 荧幕
            :quant 1
            :unit (s3u3 / 面)
            :mod (s3k / 4K))
        :ARG2 (s3e / 眼睛
            :quant 2
            :unit (s3u4 / 个)
            :mod (s3g / 各))
        :mod (s3b2 / 并)
        :aspect performance)
    :op3 (s3x / exist-91
        :ARG1 (s3z / 正面
            :part-of (s3h / 头盔))
        :ARG2 (s3r2 / 荧幕
            :quant 1
            :unit (s3u5 / 面)
            :ARG0-of (s3y / 展示-01
                :ARG1 (s3q / 眼部
                    :part-of (s3v / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 相同-01
        :ARG0 (s4c / 控制-01
            :ARG1 (s4h / 头盔)
            :medium (s4b / and
                :op1 (s4e / 眼球)
                :op2 (s4g / 手部)
                :op3 (s4y / 语音))
            :aspect state)
        :ARG1 (s4w / 传闻
            :temporal (s4z / 早前))
        :aspect state)
    :op2 (s4d / and
        :op1 (s4l / 连线-01
            :ARG0 s4h
            :aspect performance)
        :op2 (s4o / 操作-01
            :ARG0 s4h
            :ARG1 (s4m / 电脑
                :mod (s4p / product
                    :name (s4n / name :op1 "Mac"))
                :possessor (s4c2 / company
                    :name (s4n2 / name :op1 "苹果")))
            :aspect performance)
        :mod (s4x / 并且)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5c / 处理器
            :mod (s5m / product
                :name (s5n / name :op1 "M2"))
            :possessor (s5k / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 (s5g / 公司)
        :ARG1 (s5r / 减少-01
            :ARG0 (s5q / 处理器
                :mod (s5r1 / product
                    :name (s5n3 / name :op1 "R1"))
                :mod (s5x / 新)
                :ARG1-of (s5y / 研发-01
                    :mod (s5z / 专门)))
            :ARG1 (s5u / 不适
                :possessor (s5v / 用家)
                :temporal (s5t / 时
                    :op1 (s5w / 操作-01
                        :ARG0 s5v)))
            :quote s5b
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6a / and
        :op1 (s6l / 上市-01
            :ARG0 (s6h / 显示器
                :mod (s6m / 头戴))
            :temporal (s6t / 初
                :part-of (s6y / 明年))
            :place (s6g / country
                :name (s6n2 / name :op1 "美国"))
            :quote s6z
            :aspect performance)
        :op2 (s6i / identity-91
            :ARG1 (s6p / 价格)
            :ARG2 (s6q / monetary-quantity
                :quant 3499
                :unit (s6u / 美元))
            :quote s6z
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7m / 主导-01
        :ARG0 (s7f / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7g / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7d / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7b / and
                    :op1 (s7x / 现实
                        :mod (s7v / 虚拟)
                        :mod (s7vr / VR))
                    :op2 (s7y / 现实
                        :mod (s7e / 增强)
                        :mod (s7ar / AR)))))
        :temporal (s7t / 目前)
        :aspect state)
    :op2 (s7c / and
        :op1 (s7s / 售卖-01
            :ARG1 (s7q / 头盔
                :mod (s7w / 级
                    :mod (s7z / 高端))
                :possessor s7f
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7p / product
                        :name (s7n3 / name :op1 "Quest" :op2 "Pro"))))
            :extent (s7r / monetary-quantity
                :quant 1500
                :unit (s7u / 美元))
            :place (s7l / country
                :name (s7n4 / name :op1 "美国"))
            :temporal (s7j / 时
                :op1 (s7pp / 推出-01
                    :ARG1 s7q
                    :mod (s7aa / 刚)
                    :aspect performance))
            :aspect habitual)
        :op2 (s7d2 / 降价-01
            :ARG1 s7q
            :extent (s7r2 / monetary-quantity
                :quant 999
                :unit (s7u2 / 美元))
            :temporal (s7qh / 其后)
            :aspect performance))
    :op3 (s7dd / 定价-01
        :ARG0 (s7pr / 产品
            :mod (s7kk / 款
                :mod (s7zz / 最新))
            :ARG0-of (s7nn / 针对-01
                :ARG1 (s7sc / 市场
                    :mod (s7pj / 普及))
                :aspect state)
            :ARG1-of (s7i2 / identity-91
                :ARG2 (s7p2 / product
                    :name (s7n5 / name :op1 "Quest" :op2 "3"))))
        :ARG1 (s7r3 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :mod (s7ze / 则)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8f / 下跌-02
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :mod (s8m / monetary-quantity
                :quant 184
                :unit (s8u / 美元))
            :temporal (s8d / 当日))
        :temporal (s8af / 后
            :op1 (s8t / 推出-01
                :ARG1 (s8p / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG1 (s8q / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8s / 收市
            :temporal (s8w / 星期一))
        :aspect performance)
    :op3 (s8v / 跌-01
        :ARG0 s8g
        :ARG1 (s8pe / percentage-entity :value 0.8)
        :ARG2 (s8y / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9t / 投入-01
        :ARG0 (s9g / 巨擎
            :mod (s9k / 科技)
            :example (s9a / and
                :op1 (s9w / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9x / company
                    :name (s9n2 / name :op1 "Google"))
                :op3 (s9d / 等)))
        :ARG2 (s9j / 竞逐-01
            :ARG0 s9g
            :ARG1 (s9p / 平台
                :mod (s9o / 对话)
                :mod (s9z / 智能
                    :mod (s9r / 人工))))
        :manner (s9l / 陆续)
        :aspect process)
    :ARG2 (s9f / 发布-01
        :ARG0 (s9c / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9v / 产品
            :mod (s9y / 新)
            :mod (s9q / 相关))
        :place (s9s / 上
            :op1 (s9h / 大会
                :mod (s9m / 开发商)))
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10t / 推出-01
        :ARG0 (s10c / company
            :name (s10n / name :op1 "苹果"))
        :ARG1 (s10v / 版本
            :mod (s10d / distance-quantity
                :quant 15
                :unit (s10u / 吋))
            :part-of (s10m / 电脑
                :mod (s10q / 轻薄)
                :mod (s10g / 个人)
                :mod (s10b / 笔记本)
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10p / product
                        :name (s10n2 / name :op1 "MacBook" :op2 "Air")))))
        :ARG1-of (s10s / subtract-91
            :ARG2 (s10x / thing
                :ARG1-of (s10gx / 更新-01
                    :ARG1 (s10o / 操作系统
                        :mod (s10pl / 平台
                            :mod (s10gg / 各个)))
                    :mod (s10ye / 年度)
                    :aspect performance)))
        :mod (s10h / 还)
        :ord (s10r / ordinal-entity :value 1)
        :aspect performance)
    :op2 (s10aa / and
        :op1 (s10y / 研发-01
            :ARG0 s10c
            :ARG1 (s10cl / 处理器
                :quant (s10al / 全部)
                :part-of (s10pa / and
                    :op1 (s10nw / 版本
                        :mod (s10nv / 新版)
                        :ARG1-of (s10i2 / identity-91
                            :ARG2 (s10p2 / product
                                :name (s10n3 / name :op1 "MacBook" :op2 "Air"))))
                    :op2 (s10pm / 产品
                        :mod (s10ot / 其他)
                        :mod (s10mc / product
                            :name (s10n4 / name :op1 "Mac"))
                        :ARG1-of (s10fb / 发布-01
                            :temporal (s10wd / 星期一)
                            :mod (s10nn / 新)
                            :aspect performance))))
            :manner (s10zz / 自主)
            :substitute (s10pr / 提供-01
                :ARG0 (s10i3 / company
                    :name (s10n5 / name :op1 "英特尔")
                    :ARG0-of (s10mk / 制造-01
                        :ARG1 (s10px / 处理器)))
                :ARG1 s10cl
                :polarity -
                :aspect performance)
            :aspect performance)
        :op2 (s10k / 下挫-01
            :ARG0 (s10gj / 股价
                :possessor s10i3)
            :ARG1 (s10pe / percentage-entity :value 4.6)
            :temporal (s10dd / 当日)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (document-creation-time :before s1p)
               (document-creation-time :before s2f)
               (document-creation-time :overlap s3d)
               (document-creation-time :overlap s3x)
               (document-creation-time :overlap s4c)
               (document-creation-time :overlap s5p)
               (document-creation-time :before s5b)
               (document-creation-time :before s6z)
               (document-creation-time :after s6l)
               (document-creation-time :overlap s7m)
               (document-creation-time :before s7s)
               (s7s :after s7d2)
               (document-creation-time :before s7dd)
               (document-creation-time :before s8f)
               (s8f :before s8t)
               (document-creation-time :before s8b)
               (document-creation-time :before s8v)
               (document-creation-time :before s9t)
               (document-creation-time :before s9f)
               (document-creation-time :before s10t)
               (document-creation-time :before s10y)
               (document-creation-time :before s10k)
               (s1t :after s2f))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1p)
            (author :full-affirmative s2f)
            (author :full-affirmative s3d)
            (author :full-affirmative s3p)
            (author :neutral-affirmative s3y)
            (author :full-affirmative s3x)
            (author :full-affirmative s4s)
            (author :neutral-affirmative s4c)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5p)
            (author :full-affirmative s5g)
            (s5g :full-affirmative s5b)
            (s5b :neutral-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s6c)
            (s6c :full-affirmative s6z)
            (s6z :full-affirmative s6l)
            (s6z :full-affirmative s6i)
            (author :full-affirmative s7m)
            (author :full-affirmative s7g)
            (author :full-affirmative s7s)
            (author :full-affirmative s7pp)
            (author :full-affirmative s7d2)
            (author :full-affirmative s7dd)
            (author :full-affirmative s7nn)
            (author :full-affirmative s8f)
            (author :full-affirmative s8t)
            (author :full-affirmative s8b)
            (author :full-affirmative s8v)
            (author :full-affirmative s9t)
            (author :full-affirmative s9j)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10gx)
            (author :full-affirmative s10y)
            (author :full-negative s10pr)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10k))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c2)
            (s4c2 :same-entity s5k)
            (s5k :same-entity s5g)
            (s5g :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10c)
            (s1d :same-entity s2p)
            (s2p :same-entity s3m)
            (s3m :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6h)
            (s2p :same-entity s8p)
            (s7f :same-entity s7f)
            (s10p :same-entity s10nw)))

Correction to the coref group above: the entries `(s7f :same-entity s7f)`, `(s9c :same-entity s10c)` and `(s10p :same-entity s10nw)` use variables that are wrong or don't exist. The coref group should read:

:coref ((s1c :same-entity s2c)
        (s2c :same-entity s4c2)
        (s4c2 :same-entity s5k)
        (s5k :same-entity s5g)
        (s5g :same-entity s6c)
        (s6c :same-entity s8c)
        (s8c :same-entity s9c)
        (s9c :same-entity s10c)
        (s1d :same-entity s2p)
        (s2p :same-entity s3m)
        (s3m :same-entity s4h)
        (s4h :same-entity s5h)
        (s5h :same-entity s6h)
        (s2p :same-entity s8p)
        (s10p :same-entity s10nw))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1d / 装置
            :ord (s1o / ordinal-entity :value 1)
            :unit (s1u / 款)
            :possessor (s1g / 公司)
            :mod (s1x / 现实
                :ARG1-of (s1e / 增强-01
                    :aspect state))
            :ARG1-of (s1i / identity-91
                :ARG2 (s1p / product
                    :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect state))
        :aspect performance)
    :op2 (s1q / 定价-02
        :ARG0 s1c
        :ARG1 s1d
        :ARG2 (s1m / monetary-quantity :quant 3499 :unit (s1u2 / 美元))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2h / 上
        :op1 (s2g / 活动
            :temporal (s2d / date-entity
                :weekday (s2w / 星期一)
                :timezone (s2t / 时间
                    :mod (s2x / 西岸
                        :part-of (s2y / country
                            :name (s2n3 / name :op1 "美国")))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3t / 搭载-01
        :ARG0 (s3d / 显示器
            :ARG1-of (s3x / 头戴-01
                :aspect state))
        :ARG1 (s3b / and
            :op1 (s3k / 传感器 :quant 5 :unit (s3u / 个))
            :op2 (s3l / 镜头 :quant 12 :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3c / 配置-01
        :ARG0 s3d
        :ARG1 (s3r / 荧幕
            :quant 1
            :unit (s3u3 / 面)
            :mod (s3g / 4K))
        :ARG2 (s3e / 眼睛
            :quant 2
            :unit (s3u4 / 个)
            :mod (s3m2 / 各))
        :mod (s3m / 并)
        :aspect state)
    :op3 (s3y / exist-91
        :ARG1 (s3z / 正面
            :part-of (s3h / 头盔))
        :ARG2 (s3r2 / 荧幕
            :quant 1
            :unit (s3u5 / 面)
            :ARG0-of (s3s / 展示-01
                :ARG1 (s3o / 眼部
                    :part-of (s3v / 用家))
                :aspect process))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 相同-01
        :ARG0 (s4n / and
            :op1 (s4c / 控制-01
                :ARG1 (s4h / 头盔)
                :medium (s4b / and
                    :op1 (s4e / 眼球)
                    :op2 (s4d / 手部)
                    :op3 (s4y / 语音))
                :aspect state)
            :op2 (s4w / 传闻
                :temporal (s4z / 早前)))
        :aspect state)
    :op2 (s4l / 连线-01
        :ARG0 s4h
        :companion (s4m / 电脑
            :mod (s4p / product
                :name (s4n2 / name :op1 "Mac"))
            :possessor (s4q / company
                :name (s4n3 / name :op1 "苹果")))
        :mod (s4x / 并且)
        :aspect process)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 s4m
        :aspect process))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5p / 处理器
            :mod (s5m / product
                :name (s5n / name :op1 "M2"))
            :possessor (s5c / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 (s5g / 公司)
        :ARG1 (s5j / 减少-01
            :quote s5b
            :ARG0 (s5r / 处理器
                :mod (s5m2 / product
                    :name (s5n3 / name :op1 "R1"))
                :ARG1-of (s5y / 研发-01
                    :manner (s5z / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5u / 不适
                :temporal (s5s / 时
                    :op1 (s5o / 操作-01
                        :ARG0 (s5v / 用家)
                        :aspect process)))
            :aspect process)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6a / and
        :op1 (s6u / 上市-01
            :quote s6z
            :ARG0 (s6d / 显示器
                :ARG1-of (s6x / 头戴-01
                    :aspect state))
            :temporal (s6t / 初
                :part-of (s6y / 明年))
            :place (s6k / country
                :name (s6n2 / name :op1 "美国"))
            :aspect performance)
        :op2 (s6i / identity-91
            :quote s6z
            :ARG1 (s6j / 价格)
            :ARG2 (s6m / monetary-quantity :quant 3499 :unit (s6u2 / 美元))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7b / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7d / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7e / and
                    :op1 (s7x / 现实
                        :mod (s7w / 虚拟)
                        :mod (s7v / VR))
                    :op2 (s7x2 / 现实
                        :ARG1-of (s7g / 增强-01
                            :aspect state)
                        :mod (s7v2 / AR)))))
        :temporal (s7t / 目前)
        :aspect state)
    :op2 (s7c / consecutive
        :op1 (s7s / 售卖-01
            :ARG0 s7m
            :ARG1 (s7q / 头盔
                :possessor s7m
                :mod (s7j / 级
                    :mod (s7i / 高端))
                :ARG1-of (s7r / identity-91
                    :ARG2 (s7p / product
                        :name (s7n3 / name :op1 "Quest" :op2 "Pro"))
                    :aspect state))
            :extent (s7y / monetary-quantity :quant 1500 :unit (s7u / 美元))
            :place (s7l / country
                :name (s7n4 / name :op1 "美国"))
            :temporal (s7f / 时
                :op1 (s7e2 / 推出-01
                    :ARG1 s7q
                    :mod (s7g2 / 刚)
                    :aspect performance))
            :aspect performance)
        :op2 (s7j2 / 降价-01
            :ARG1 s7q
            :temporal (s7t2 / 其后)
            :extent (s7y2 / monetary-quantity :quant 999 :unit (s7u2 / 美元))
            :aspect performance))
    :op3 (s7d2 / 定价-02
        :ARG1 (s7pr / 产品
            :mod (s7ko / 款
                :ARG1-of (s7hd / have-degree-91 :ARG2 (s7nw / 新) :ARG3 (s7zu / 最)))
            :ARG0-of (s7zh / 针对-01
                :ARG1 (s7sc / 市场
                    :mod (s7pj / 普及))
                :aspect state)
            :ARG1-of (s7id / identity-91
                :ARG2 (s7p2 / product
                    :name (s7n5 / name :op1 "Quest" :op2 "3"))
                :aspect state))
        :ARG2 (s7y3 / monetary-quantity :quant 500 :unit (s7u3 / 美元))
        :mod (s7ze / 则)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-02
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :start (s8h / 高位
            :mod (s8m / monetary-quantity :quant 184 :unit (s8u / 美元))
            :temporal (s8x / 当日))
        :temporal (s8t / 后
            :op1 (s8p / 推出-01
                :ARG1 (s8r / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect process)
    :op2 (s8b / 报-01
        :ARG1 (s8m2 / monetary-quantity :quant 179.58 :unit (s8u2 / 元))
        :temporal (s8s / 收市-00
            :temporal (s8w / 星期一)
            :aspect performance)
        :aspect performance)
    :op3 (s8f / 跌-01
        :ARG0 s8g
        :ARG1 (s8e / percentage-entity :value 0.8)
        :ARG2 (s8q / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (s9k / 科技)
            :example (s9e / and
                :op1 (s9m / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))
                :op3 (s9d / 等)))
        :ARG2 (s9z / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9h / 对话)
                :topic (s9i / 智能
                    :mod (s9r / 人工)))
            :aspect process)
        :manner (s9l / 陆续)
        :aspect process)
    :op2 (s9f / 发布-01
        :ARG0 (s9c / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9x / 产品
            :mod (s9w / 新)
            :mod (s9y / 相关)
            :polarity -)
        :place (s9s / 上
            :op1 (s9v / 大会
                :mod (s9u / 开发商)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10t / 推出-01
        :ARG0 (s10c / company
            :name (s10n / name :op1 "苹果"))
        :ARG1 (s10v / 版本
            :mod (s10q / distance-quantity :quant 15 :unit (s10u / 吋))
            :part-of (s10p / product
                :name (s10n2 / name :op1 "MacBook" :op2 "Air")
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10e / 电脑
                        :mod (s10b / 笔记本)
                        :mod (s10g / 个人)
                        :mod (s10x / 型
                            :mod (s10y / 轻薄)))
                    :aspect state)))
        :ARG1-of (s10s / subtract-91
            :ARG2 (s10k / 更新-01
                :ARG1 (s10o / 操作系统
                    :mod (s10m / 平台
                        :mod (s10h / 各个)))
                :mod (s10z / 年度)
                :aspect performance)
            :aspect state)
        :mod (s10r / 还)
        :ord (s10d / ordinal-entity :value 1)
        :aspect performance)
    :op2 (s10w / resemble-91
        :ARG1 (s10nv / 新版
            :part-of (s10p2 / product
                :name (s10n3 / name :op1 "MacBook" :op2 "Air")))
        :ARG2 (s10pr / 产品
            :mod (s10mc / product
                :name (s10n4 / name :op1 "Mac"))
            :mod (s10ot / 其他)
            :ARG1-of (s10pb / 发布-01
                :temporal (s10wd / 星期一)
                :mod (s10nw / 新)
                :aspect performance))
        :aspect state)
    :op3 (s10ab / and-but
        :op1 (s10rd / 研发-01
            :ARG0 s10c
            :ARG1 (s10pc / 处理器
                :quant (s10al / 全部))
            :manner (s10zz / 自主)
            :aspect performance)
        :op2 (s10pv / 提供-01
            :ARG0 (s10mf / 制造商
                :mod (s10pm / 处理器)
                :ARG1-of (s10id / identity-91
                    :ARG2 (s10in / company
                        :name (s10n5 / name :op1 "英特尔"))
                    :aspect state))
            :ARG1 s10pc
            :polarity -
            :aspect performance))
    :op4 (s10f / 下挫-01
        :ARG0 (s10gj / 股价
            :possessor s10in)
        :ARG1 (s10pe / percentage-entity :value 4.6)
        :temporal (s10dd / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1q)
               (s1t :overlap s2f)
               (document-creation-time :overlap s3t)
               (document-creation-time :overlap s3c)
               (document-creation-time :overlap s3y)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s4s)
               (document-creation-time :overlap s4l)
               (document-creation-time :overlap s4o)
               (document-creation-time :overlap s5t)
               (document-creation-time :overlap s5j)
               (document-creation-time :before s5b)
               (document-creation-time :before s5y)
               (document-creation-time :after s6u)
               (document-creation-time :overlap s6i)
               (document-creation-time :before s6z)
               (document-creation-time :overlap s7z)
               (document-creation-time :before s7b)
               (document-creation-time :before s7s)
               (s7s :after s7j2)
               (document-creation-time :overlap s7d2)
               (s7s :overlap s7e2)
               (document-creation-time :before s8d)
               (s8d :before s8p)
               (s8d :overlap s8b)
               (s8d :overlap s8f)
               (document-creation-time :overlap s9t)
               (document-creation-time :before s9f)
               (document-creation-time :before s10t)
               (document-creation-time :before s10pb)
               (document-creation-time :before s10rd)
               (document-creation-time :before s10pv)
               (document-creation-time :before s10f)
               (s10t :overlap s10rd)
               (s10rd :overlap s10f))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1q)
            (author :full-affirmative s2f)
            (author :full-affirmative s3t)
            (author :full-affirmative s3c)
            (author :full-affirmative s3y)
            (author :neutral-affirmative s3s)
            (author :full-affirmative s4s)
            (author :neutral-affirmative s4c)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5t)
            (author :full-affirmative s5b)
            (author :full-affirmative s5y)
            (s5g :neutral-affirmative s5j)
            (s5j :full-affirmative s5o)
            (author :full-affirmative s6z)
            (author :full-affirmative s6c)
            (s6c :full-affirmative s6u)
            (s6c :full-affirmative s6i)
            (author :full-affirmative s7z)
            (author :full-affirmative s7b)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e2)
            (author :full-affirmative s7j2)
            (author :full-affirmative s7d2)
            (author :full-affirmative s7zh)
            (author :full-affirmative s8d)
            (author :full-affirmative s8p)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10k)
            (author :full-affirmative s10w)
            (author :full-affirmative s10pb)
            (author :full-affirmative s10rd)
            (author :full-negative s10pv)
            (author :full-affirmative s10f))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4q)
            (s4q :same-entity s5c)
            (s5c :same-entity s5g)
            (s5g :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10c)
            (s1p :same-entity s2p)
            (s2p :same-entity s3d)
            (s3d :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6d)
            (s6d :same-entity s8r)
            (s1t :same-event s2f)
            (s4m :same-entity s10pr)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 装置 :unit 款; 款; 装置 :possessor 公司; 公司; 装置 :mod 现实; 增强-01 :ARG1 现实; 增强-01; and :op2 定价-01; 定价-01 ... (3 more)
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 发布-01 :place 活动; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 发布-01 :place 上; 上; 上 :op1 活动; date-entity :timezone 时间; 时间; 时间 :mod 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :aspect state; 配置-01 :mod 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; 配置-01 :mod 并; 并; 配置-01 :aspect performance; and :op3 exist-91; exist-91; exist-91 :ARG1 正面; 头盔 :part 正面; exist-91 :ARG2 荧幕; 展示-01 :ARG0 荧幕; 用家 :part 眼部 ... (2 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 传闻 :mod 早前; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; 连线-01 :ARG1 product; name :op2 "电脑"; product :possessor company; 连线-01 :aspect state; 操作-01 :ARG1 product; 操作-01 :instrument s4x17; s4x17; 操作-01 :aspect state
  you have, the gold does not: 相同-01 :ARG0 控制-01; 控制-01 :medium and; 传闻 :temporal 早前; and :op2 and; 连线-01 :ARG0 头盔; 连线-01 :aspect performance; 操作-01 :ARG0 头盔; 操作-01 :ARG1 电脑; 电脑; 电脑 :mod product; 电脑 :possessor company; 操作-01 :aspect performance; and :mod 并且; 并且
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; name :op2 "处理器"; company :possessor product; 减少-01 :ARG0 product; name :op2 "处理器"; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 表示-01 :aspect state
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :mod product; 处理器 :possessor company; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod product; 处理器 :mod 新; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :mod 专门; 不适 :possessor 用家; 减少-01 :quote 表示-01 ... (1 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 明年 :part 初; 上市-01 :quote 指-02; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :quote 指-02; identity-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 售卖-01 :ARG0 company; 头盔 :mod name; 头盔 :mod 高端; name; 售卖-01 :value money-quantity ... (26 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 主导-01 :aspect state; and :op2 and; and; and :op1 售卖-01; 级 :mod 高端; 头盔 :possessor company; identity-91 :ARG1 头盔 ... (31 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01; 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (5 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :ARG0 股价; 股价 :possessor company; 下跌-02 :source 高位; 高位 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 下跌-02 :temporal 后; 推出-01 :aspect performance; 下跌-02 :aspect performance; and :op2 报-01 ... (9 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :ARG1 竞逐-01; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :place 大会; 发布-01 :temporal 就; 就
  you have, the gold does not: but-91; but-91 :ARG1 投入-01; and :op3 等; 等; 投入-01 :ARG2 竞逐-01; 竞逐-01 :ARG0 巨擎; 投入-01 :manner 陆续; 投入-01 :aspect process; but-91 :ARG2 发布-01; 发布-01 :place 上; 上; 上 :op1 大会
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统 ... (29 more)
  you have, the gold does not: 推出-01 :ARG1 版本; 版本 :mod distance-quantity; distance-quantity; distance-quantity :quant 15; distance-quantity :unit 吋; 电脑 :part 版本; 电脑 :mod 轻薄; 轻薄; 电脑 :mod 个人; identity-91 :ARG1 电脑; identity-91; identity-91 :ARG2 product; subtract-91 :ARG1 推出-01; subtract-91 ... (44 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap 配置-01(s3)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 表示-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 上市-01(s6)); (author :full-affirmative 指-02(s6)); (author :full-affirmative 指-02(s6)) ... (27 more)
  you have, the gold does not: (document-creation-time :before 定价-01(s1)); (author :full-affirmative 定价-01(s1)); (推出-01(s1) :after 发布-01(s2)); (company(s1) :same-entity company(s2)); (装置(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (document-creation-time :overlap exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (author :full-affirmative exist-91(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 控制-01(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (author :full-affirmative 公司(s5)); (公司(s5) :full-affirmative 表示-01(s5)); (表示-01(s5) :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (company(s4) :same-entity company(s5)); (company(s5) :same-entity 公司(s5)); (头盔(s4) :same-entity 头盔(s5)); (document-creation-time :after 上市-01(s6)); (author :full-affirmative company(s6)); (company(s6) :full-affirmative 指-02(s6)); (指-02(s6) :full-affirmative 上市-01(s6)); (指-02(s6) :full-affirmative identity-91(s6)) ... (23 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 装置 :unit 款; 款; 装置 :possessor 公司; 公司; 装置 :mod 现实; 增强-01 :ARG1 现实; 增强-01; 增强-01 :aspect state; identity-91 :aspect state ... (6 more)
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 发布-01 :place 活动; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 发布-01 :place 上; 上; 上 :op1 活动; date-entity :timezone 时间; 时间; 时间 :mod 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 显示器 :mod 头戴; 头戴; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :mod 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: 搭载-01 :ARG0 显示器; 头戴-01 :ARG1 显示器; 头戴-01; 头戴-01 :aspect state; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; 配置-01 :mod 并; 并; and :op3 exist-91; exist-91; exist-91 :ARG1 正面; 头盔 :part 正面 ... (5 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 传闻 :mod 早前; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and :op1 连线-01; 连线-01 :ARG1 product; name :op2 "电脑"; product :possessor company; 连线-01 :aspect state; and :op2 操作-01; 操作-01 :ARG1 product ... (3 more)
  you have, the gold does not: 相同-01 :ARG0 and; and :op1 控制-01; 控制-01 :medium and; and :op2 传闻; 传闻 :temporal 早前; and :op2 连线-01; 连线-01 :ARG0 头盔; 连线-01 :companion 电脑; 电脑; 电脑 :mod product; 电脑 :possessor company; 连线-01 :mod 并且; 并且; 连线-01 :aspect process ... (4 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; name :op2 "处理器"; company :possessor product; 减少-01 :ARG0 product; name :op2 "处理器"; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 减少-01 :aspect state; 表示-01 :aspect state
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :mod product; 处理器 :possessor company; 减少-01 :quote 表示-01; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod product; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :manner 专门; 研发-01 :mod 新; 研发-01 :aspect performance ... (3 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 显示器 :mod 头戴; 头戴; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 上市-01 :quote 指-02; 头戴-01 :ARG1 显示器; 头戴-01; 头戴-01 :aspect state; 明年 :part 初; and :op2 identity-91; identity-91; identity-91 :quote 指-02; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity ... (2 more)
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; 现实 :mod 增强; 增强; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 头盔 :mod name; 头盔 :mod 高端; name ... (28 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 增强-01 :ARG1 现实; 增强-01; 增强-01 :aspect state; 现实 :mod AR; AR; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01 ... (41 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01; 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (7 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :ARG0 股价; 股价 :possessor company; 下跌-02 :start 高位; 高位 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 下跌-02 :temporal 后; 推出-01 :aspect performance; 下跌-02 :aspect process; and :op2 报-01 ... (12 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :ARG1 竞逐-01; 平台 :mod 智能; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :place 大会; 发布-01 :temporal 就; 就; 发布-01 :polarity -
  you have, the gold does not: and :op1 投入-01; and; and :op3 等; 等; 投入-01 :ARG2 竞逐-01; 平台 :topic 智能; 竞逐-01 :aspect process; 投入-01 :manner 陆续; 投入-01 :aspect process; and :op2 发布-01; 产品 :polarity -; 发布-01 :place 上; 上; 上 :op1 大会
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统 ... (25 more)
  you have, the gold does not: 推出-01 :ARG1 版本; 版本 :mod distance-quantity; distance-quantity; distance-quantity :quant 15; distance-quantity :unit 吋; product :part 版本; identity-91 :ARG1 product; identity-91; identity-91 :ARG2 电脑; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄 ... (42 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap 配置-01(s3)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)) ... (27 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-02(s1)); (author :full-affirmative 定价-02(s1)); (推出-01(s1) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (document-creation-time :overlap 搭载-01(s3)); (document-creation-time :overlap 配置-01(s3)); (document-creation-time :overlap exist-91(s3)); (document-creation-time :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 相同-01(s4)); (document-creation-time :overlap 连线-01(s4)); (document-creation-time :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :overlap 减少-01(s5)); (document-creation-time :before 表示-01(s5)); (document-creation-time :before 研发-01(s5)); (author :full-affirmative 研发-01(s5)); (公司(s5) :neutral-affirmative 减少-01(s5)); (减少-01(s5) :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)); (company(s5) :same-entity 公司(s5)) ... (36 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1p / 发布-01
        :ARG0 (s1g / 政府
            :place (s1c / country
                :name (s1n / name :op1 "中国")))
        :ARG1 (s1w / 文件
            :ord (s1o / ordinal-entity :value 1)
            :mod (s1z / 中央)
            :mod (s1y / date-entity :year 2023)
            :ARG0-of (s1q / 强调-01
                :ARG1 (s1r / 任务
                    :ARG1-of (s1v / 振兴-01
                        :ARG1 (s1x / 乡村))
                    )
                :aspect performance))
        :temporal (s1d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op2 (s1t / 提及-01
        :ARG0 s1w
        :ARG1 (s1u / 整治-01
            :ARG1 (s1k / 问题
                :topic (s1l / 彩礼
                    :mod (s1m / 天价)
                    :place (s1e / 农村)))
            :aspect process)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2p / 发布-01
        :ARG0 (s2g / 政府
            :mod (s2l / 地方)
            :quant (s2q / 部分))
        :ARG1 (s2w / 文件)
        :temporal (s2b / 此前)
        :mod (s2m / 也)
        :aspect performance)
    :op2 (s2f / 禁止-01
        :ARG0 s2g
        :ARG1 (s2s / 收取-01
            :ARG1 (s2r / 彩礼
                :mod (s2t / 天价))
            :aspect process)
        :aspect performance)
    :op3 (s2y / 要求-02
        :ARG0 s2g
        :ARG2 (s2d / 摒弃-01
            :ARG1 (s2x / 习俗
                :mod (s2z / 这种)
                :mod (s2o / 落后))
            :aspect process)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3j / 记者
        :ARG3-of (s3h / have-org-role-91
            :ARG2 (s3o / organization
                :name (s3n / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3y / person :refer-person 2nd :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG0 s3y
        :ARG1 (s3q / 情况
            :mod (s3s / 实际)
            :topic (s3p / 彩礼
                :place (s3c / country
                    :name (s3cn / name :op1 "中国"))))
        :aspect performance)
    :medium (s3z / 专题
        :mod (s3x / 新闻)
        :mod (s3b / 本期))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4m / 民间
            :place (s4c / country
                :name (s4cn / name :op1 "中国")))
        :ARG2 (s4s / 习俗
            :quant 1
            :unit (s4u / 种)
            :ARG1-of (s4i / identity-91
                :ARG2 (s4g / 给予-01
                    :ARG0 (s4x / 新郎)
                    :ARG2 (s4y / 新娘)
                    :ARG1 (s4or / or
                        :op1 (s4p / 财产
                            :quant (s4qq / 一部分))
                        :op2 (s4h / 首饰))
                    :purpose (s4z / 作为-01
                        :ARG2 (s4l / 聘礼
                            :mod (s4k / 结婚-01)))
                    :temporal (s4t / 时
                        :op1 (s4j / 结婚-01
                            :ARG0 (s4an / and
                                :op1 (s4nn / 男)
                                :op2 (s4nv / 女))
                            :aspect performance))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :op2 (s4r / 称为-01
        :ARG1 s4s
        :ARG2 (s4b / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5b / 彩礼)
    :ARG2 (s5f / 夫妻
        :quant 2
        :unit (s5n / 人))
    :frequency (s5r / 通常)
    :temporal (s5h / 后
        :op1 (s5m / 结婚-01))
    :purpose (s5g / 购置-01
        :ARG1 (s5or / or
            :op1 (s5v / 家具)
            :op2 (s5y / 用品
                :mod (s5s / 生活)))
        :aspect performance)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :polarity -
        :ARG0 (s6b / 彩礼
            :place (s6d / 地区
                :ARG0-of (s6u / 不同-01
                    :aspect state)))
        :frequency (s6f / 通常)
        :aspect state)
    :op2 (s6e / 决定-01
        :ARG0 (s6n / 女方)
        :ARG1 (s6j / 金额)
        :manner (s6s / 视-01
            :ARG0 s6n
            :ARG1 (s6t / 条件
                :possessor (s6o / 男方))
            :aspect process)
        :temporal (s6h / 前
            :op1 (s6k / 结婚-01))
        :mod (s6m / 也)
        :aspect habitual)
    :op3 (s6c / 出现-01
        :ARG0 (s6g / 地区
            :quant (s6q / 大部分)
            :place (s6cc / country
                :name (s6cn / name :op1 "中国")))
        :ARG1 (s6x / 习俗
            :mod (s6z / 这种))
        :mod (s6v / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7d / 导致-01
        :ARG0 (s7a / and
            :op1 (s7c / 出现-01
                :ARG1 (s7x / 现象
                    :ARG1-of (s7i / identity-91
                        :ARG2 (s7w / 萎缩-01
                            :ARG0 (s7p / 人口)
                            :aspect process)
                        :aspect state))
                :place (s7ct / country
                    :name (s7cn / name :op1 "中国"))
                :aspect performance)
            :op2 (s7e / 均匀-01
                :polarity -
                :ARG0 (s7r / 比例
                    :topic (s7an / and
                        :op1 (s7nn / 男)
                        :op2 (s7nv / 女)))
                :aspect state))
        :ARG1 (s7h / have-mod-91
            :ARG1 (s7k / 结婚-01
                :place (s7ct2 / country
                    :name (s7cn2 / name :op1 "中国"))
                :aspect state)
            :ARG2 (s7d2 / 困难
                :mod (s7j / 极为))
            :aspect state)
        :temporal (s7t / 来
            :op1 (s7n / 近年))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8z / 这些))
        :ARG1 (s8y / 费用
            :mod (s8b / 彩礼))
        :ARG2 (s8f / 飙升-01
            :ARG0 s8y
            :aspect process)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8pj / 平均)
            :place (s8g / 地区
                :quant (s8bu / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 140000
            :unit (s8u / 元)
            :mod (s8j / 惊人))
        :aspect performance)
    :op3 (s8e / 出现-01
        :ARG1 (s8i / 情况
            :ARG1-of (s8id / identity-91
                :ARG2 (s8x / and
                    :op1 (s8r / 要求-02
                        :ARG0 (s8jj / 家属
                            :possessor (s8n / 女方))
                        :ARG1 (s8o / 男方)
                        :ARG2 (s8gy / 给予-01
                            :ARG0 s8o
                            :ARG2 s8jj
                            :ARG1 (s8qq / 钱
                                :mod (s8cl / 彩礼)
                                :quant (s8zl / 至少
                                    :op1 (s8m2 / monetary-quantity
                                        :quant 500000
                                        :unit (s8u2 / 元))))
                            :aspect performance)
                        :aspect performance)
                    :op2 (s8jy / 拒绝-01
                        :ARG0 s8jj
                        :ARG1 (s8k / 结婚-01
                            :ARG0 (s8sf / 双方
                                :mod (s8an / and
                                    :op1 (s8nn / 男)
                                    :op2 (s8nv / 女)))
                            :aspect performance)
                        :aspect performance))
                :aspect state))
        :mod (s8sz / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府
            :place (s9c / country
                :name (s9n / name :op1 "中国")))
        :ARG1 (s9b / 彩礼)
        :ARG2 (s9l / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9z / 治理-02
            :ARG0 s9g
            :ARG1 s9b
            :manner (s9x / 逐步)
            :aspect process)
        :temporal (s9h / 后
            :op1 (s9j / 进入-01
                :ARG1 (s9y / date-entity :year 2000)
                :aspect performance))
        :mod (s9m / 便)
        :aspect performance)
    :op3 (s9p / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :ord (s9o / ordinal-entity :value 1)
            :mod (s9e / 中央)
            :mod (s9y2 / date-entity :year 2023))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op4 (s9t / 提及-01
        :ARG0 s9w
        :ARG1 (s9u / 整治-01
            :ARG1 (s9q / 问题
                :topic (s9r / 彩礼
                    :mod (s9tj / 天价)
                    :place (s9nc / 农村)))
            :aspect process)
        :mod (s9jj / 就)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / and
    :op1 (s10a / 健全-01
        :ARG1 (s10b / 体系
            :mod (s10d / 治理-01
                :ARG1 (s10e / 乡村)
                :aspect process)
            :ARG1-of (s10f / 领导-01
                :ARG0 (s10g / 组织
                    :mod (s10h / 党))
                :aspect state))
        :aspect performance)
    :op2 (s10i / 加强-01
        :ARG1 (s10j / 建设-01
            :ARG1 (s10k / 文明
                :mod (s10l / 精神)
                :place (s10m / 农村))
            :aspect process)
        :aspect performance)
    :op3 (s10n / 带头-01
        :ARG0 (s10o / and
            :op1 (s10p / 党员)
            :op2 (s10q / 干部))
        :ARG1 (s10r / 示范-01
            :ARG0 s10o
            :aspect performance)
        :aspect performance)
    :op4 (s10s / 开展-01
        :ARG0 s10o
        :ARG1 (s10t / 治理-02
            :ARG1 (s10u / 问题
                :mod (s10v / 突出)
                :place (s10w / 领域
                    :mod (s10x / 重点)
                    :example (s10y / and
                        :op1 (s10z / 彩礼
                            :mod (s10aa / 高价))
                        :op2 (s10ab / 大操大办)
                        :op3 (s10ac / 等))))
            :aspect process)
        :manner (s10ad / 扎实)
        :aspect performance)
    :op5 (s10ae / 推进-01
        :ARG1 (s10af / 改革-01
            :ARG1 (s10ag / 习俗
                :mod (s10ah / 丧葬)
                :place (s10ai / 农村))
            :aspect process)
        :aspect performance)
    :source (s10aj / 意见
        :ARG0 (s10ak / government-organization
            :name (s10al / name :op1 "中共" :op2 "中央" :op3 "国务院"))
        :topic (s10am / 做好-01
            :ARG1 (s10an / 工作
                :mod (s10ao / 重点)
                :topic (s10ap / 推进-01
                    :ARG1 (s10aq / 振兴-01
                        :ARG1 (s10ar / 乡村))
                    :manner (s10as / 全面)
                    :temporal (s10at / date-entity :year 2023)
                    :aspect process))
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11p / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11l / 地方))
        :ARG1 (s11w / 文件)
        :temporal (s11b / 此前)
        :mod (s11m / 也)
        :aspect performance)
    :op2 (s11h / 举行-01
        :ARG0 s11g
        :ARG1 (s11k / 活动
            :mod (s11x / 相关))
        :aspect performance)
    :op3 (s11f / 禁止-01
        :ARG0 s11g
        :ARG1 (s11s / 收取-01
            :ARG0 (s11n / 女方)
            :ARG1 (s11r / 彩礼
                :mod (s11t / 天价))
            :aspect process)
        :aspect performance)
    :op4 (s11d / 举办-01
        :ARG0 s11g
        :ARG1 (s11e / 婚礼
            :mod (s11j / 集体))
        :place (s11o / 体育馆)
        :mod (s11z / 并)
        :aspect performance)
    :op5 (s11y / 要求-02
        :ARG0 s11g
        :ARG1 s11n
        :ARG2 (s11q / 签署-01
            :ARG0 s11n
            :ARG1 (s11c / 承诺书
                :mod (s11u / 公开))
            :purpose (s11v / 抵制-01
                :ARG1 (s11i / 彩礼
                    :mod (s11ii / 天价))
                :aspect process)
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12d / 得到-01
            :polarity -
            :ARG0 (s12j / 举措
                :mod (s12z / 这)
                :quant 1)
            :ARG1 (s12e / 肯定-01)
            :mod (s12m / 并)
            :aspect performance)
        :op2 (s12r / 回复-03
            :ARG0 (s12w / 网民
                :quant (s12q / 大部分))
            :ARG1 (s12l / 留言
                :mod (s12x / 相关))
            :place (s12h / 下方
                :op1 s12l)
            :aspect performance)
        :op3 (s12i / 认为-01
            :ARG0 s12w
            :ARG1 (s12y / identity-91
                :ARG1 (s12j2 / 举措
                    :mod (s12z2 / 这)
                    :quant 1)
                :ARG2 (s12k / 本末倒置)
                :aspect state)
            :aspect state)
        :op4 (s12g / 管理-01
            :ARG0 s12w
            :ARG1 (s12s / 思想
                :mod (s12c / 重男轻女)
                :ARG1-of (s12u / 存在-01
                    :ARG0 (s12v / 民众)
                    :aspect state))
            :mod (s12f / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (document-creation-time :before s1d)
               (document-creation-time :before s1y)
               (s1d :overlap s1p)
               (s1p :overlap s1t)
               (s1p :before s2p)
               (document-creation-time :overlap s3d)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5j)
               (document-creation-time :overlap s6y)
               (document-creation-time :overlap s7d)
               (s7d :overlap s8c)
               (document-creation-time :overlap s8c)
               (document-creation-time :before s9v)
               (s9v :overlap s9k)
               (s9k :before s9p)
               (s9p :overlap s9t)
               (document-creation-time :before s9d)
               (s9d :overlap s9p)
               (document-creation-time :before s9y)
               (document-creation-time :overlap s10c)
               (document-creation-time :before s11p)
               (document-creation-time :before s12b))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (s1t :unspecified s1u)
            (author :full-affirmative s2p)
            (author :full-affirmative s2f)
            (s2f :unspecified s2s)
            (author :full-affirmative s2y)
            (s2y :unspecified s2d)
            (author :full-affirmative s3d)
            (s3d :unspecified s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4i)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4r)
            (author :full-affirmative s5j)
            (author :full-affirmative s5g)
            (author :full-negative s6y)
            (author :full-affirmative s6u)
            (author :full-affirmative s6e)
            (author :full-affirmative s6s)
            (author :full-affirmative s6c)
            (author :full-affirmative s7d)
            (author :full-affirmative s7c)
            (author :full-affirmative s7i)
            (author :full-affirmative s7w)
            (author :full-negative s7e)
            (author :full-affirmative s7h)
            (author :full-affirmative s8c)
            (author :full-affirmative s8f)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8id)
            (author :full-affirmative s8r)
            (s8r :unspecified s8gy)
            (author :full-affirmative s8jy)
            (s8jy :unspecified s8k)
            (author :full-affirmative s9v)
            (author :full-affirmative s9k)
            (author :full-affirmative s9z)
            (author :full-affirmative s9j)
            (author :full-affirmative s9p)
            (author :full-affirmative s9t)
            (s9t :unspecified s9u)
            (author :full-affirmative s10a)
            (author :full-affirmative s10d)
            (author :full-affirmative s10f)
            (author :full-affirmative s10i)
            (author :full-affirmative s10j)
            (author :full-affirmative s10n)
            (author :full-affirmative s10r)
            (author :full-affirmative s10s)
            (author :full-affirmative s10t)
            (author :full-affirmative s10ae)
            (author :full-affirmative s10af)
            (author :full-affirmative s10am)
            (author :full-affirmative s10ap)
            (author :full-affirmative s11p)
            (author :full-affirmative s11h)
            (author :full-affirmative s11f)
            (s11f :unspecified s11s)
            (author :full-affirmative s11d)
            (author :full-affirmative s11y)
            (s11y :unspecified s11q)
            (s11q :unspecified s11v)
            (author :full-negative s12d)
            (author :full-affirmative s12r)
            (author :full-affirmative s12i)
            (s12i :full-affirmative s12y)
            (s12i :partial-affirmative s12g)
            (author :full-affirmative s12u))
    :coref ((s1p :same-event s9p)
            (s1t :same-event s9t)
            (s1w :same-entity s9w)
            (s1g :same-entity s2g)
            (s2g :same-entity s9g)
            (s9g :same-entity s11g)
            (s1l :same-entity s3p)
            (s3p :same-entity s4b)
            (s4b :same-entity s5b)
            (s5b :same-entity s6b)
            (s6b :same-entity s8p)
            (s8p :same-entity s9b)
            (s4s :same-entity s6x)
            (s2r :same-entity s9r)
            (s9r :same-entity s11r)
            (s11r :same-entity s11i)
            (s11j2 :same-entity s12j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1f / 发布-01
        :ARG0 (s1g / 政府
            :place (s1c / country
                :name (s1n / name :op1 "中国")))
        :ARG1 (s1d / 文件
            :temporal (s1e / date-entity :year 2023)
            :mod (s1h / 中央)
            :mod (s1j / 一号)
            :ARG0-of (s1q / 强调-01
                :ARG1 (s1r / 任务
                    :mod (s1v / 振兴-01
                        :ARG1 (s1x / 乡村)))
                :aspect state))
        :temporal (s1m / date-entity :year 2023 :month 2)
        :aspect performance)
    :op2 (s1t / 提及-01
        :ARG0 s1d
        :ARG1 (s1z / 整治-01
            :ARG1 (s1w / 问题
                :place (s1o / 农村)
                :mod (s1b / 彩礼
                    :mod (s1k / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2f / 发布-01
        :ARG0 (s2g / 政府
            :mod (s2d / 地方)
            :quant (s2q / 部分))
        :ARG1 (s2w / 文件)
        :temporal (s2c / 此前)
        :mod (s2m / 也)
        :aspect performance)
    :op2 (s2j / 禁止-01
        :ARG0 s2g
        :ARG1 (s2s / 收取-01
            :ARG1 (s2b / 彩礼
                :mod (s2k / 天价))
            :aspect performance)
        :aspect performance)
    :op3 (s2y / 要求-02
        :ARG0 s2g
        :ARG1 (s2i / implicit-argument)
        :ARG2 (s2p / 摒弃-01
            :ARG1 (s2x / 习俗
                :mod (s2u / 这种)
                :mod (s2l / 落后))
            :aspect performance)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / 带-03
    :ARG0 (s3j / 记者
        :ARG3-of (s3o / have-org-role-91
            :ARG2 (s3c / company
                :name (s3n / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3p / person :refer-person 2nd :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG0 s3p
        :ARG1 (s3q / 情况
            :mod (s3s / 实际)
            :possessor (s3b / 彩礼
                :place (s3k / country
                    :name (s3m / name :op1 "中国"))))
        :aspect performance)
    :medium (s3z / 专题
        :mod (s3x / 本期)
        :mod (s3w / 新闻))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4m / 民间
            :place (s4k / country
                :name (s4n / name :op1 "中国")))
        :ARG2 (s4x / 习俗
            :quant 1
            :unit (s4y / 种))
        :aspect state)
    :op2 (s4g / 给予-01
        :ARG0 (s4h / 新郎)
        :ARG2 (s4i / 新娘)
        :ARG1 (s4b / 部分
            :quant 1
            :part (s4o / or
                :op1 (s4c / 财产)
                :op2 (s4d / 首饰)))
        :temporal (s4t / 时
            :op1 (s4w / 结婚-01
                :ARG0 (s4r / and
                    :op1 (s4v / 男)
                    :op2 (s4u / 女))
                :aspect performance))
        :purpose (s4z / 作为-01
            :ARG1 s4b
            :ARG2 (s4p / 聘礼
                :mod (s4s / 结婚-01)))
        :aspect performance)
    :op3 (s4f / 称为-01
        :ARG1 s4x
        :ARG2 (s4q / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5j / 交还-01
        :ARG1 (s5b / 彩礼)
        :ARG2 (s5r / 人
            :quant 2
            :mod (s5f / 夫妻))
        :temporal (s5h / 后
            :op1 (s5l / 婚))
        :frequency (s5t / 通常)
        :aspect habitual)
    :op2 (s5g / 购置-01
        :ARG0 s5r
        :ARG1 (s5o / and
            :op1 (s5c / 家具)
            :op2 (s5y / 用品
                :mod (s5s / 生活)))
        :aspect habitual))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6d / 不同-01
        :ARG0 (s6b / 彩礼
            :place (s6r / 地区
                :mod (s6u / 不同)))
        :frequency (s6f / 通常)
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6n / 女方)
        :ARG1 (s6e / 金额)
        :manner (s6s / 视-01
            :ARG0 s6n
            :ARG1 (s6t / 条件
                :possessor (s6m / 男方))
            :aspect performance)
        :temporal (s6q / 前
            :op1 (s6w / 结婚-01))
        :mod (s6y / 也)
        :aspect habitual)
    :op3 (s6c / 出现-01
        :ARG0 (s6l / 地区
            :quant (s6p / 大部分)
            :place (s6k / country
                :name (s6o / name :op1 "中国")))
        :ARG1 (s6x / 习俗
            :mod (s6z / 这种))
        :mod (s6h / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / but-91
    :ARG1 (s7d / 导致-01
        :ARG0 (s7e / and
            :op1 (s7c / 出现-01
                :ARG0 (s7k / country
                    :name (s7n / name :op1 "中国"))
                :ARG1 (s7x / 现象
                    :ARG1-of (s7i / identity-91
                        :ARG2 (s7w / 萎缩-01
                            :ARG0 (s7r / 人口)
                            :aspect process)))
                :aspect performance)
            :op2 (s7h / have-mod-91
                :ARG1 (s7b / 比例
                    :mod (s7m / 男女))
                :ARG2 (s7j / 均匀)
                :polarity -
                :aspect state))
        :ARG1 (s7z / 困难-01
            :ARG0 (s7y / 结婚-01
                :place s7k
                :aspect activity)
            :mod (s7v / 极为)
            :aspect state)
        :temporal (s7t / 近年来)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8z / 这些))
        :ARG1 (s8f / 费用
            :topic (s8b / 彩礼))
        :ARG2 (s8s / 飙升-01
            :ARG0 s8f
            :aspect process)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8v / 平均)
            :place (s8r / 地区
                :quant (s8o / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 140000
            :unit (s8u / 元)
            :mod (s8w / 惊人))
        :aspect performance)
    :op3 (s8e / 出现-01
        :ARG1 (s8y / 情况
            :ARG1-of (s8i / identity-91
                :ARG2 (s8n / and
                    :op1 (s8g / 要求-02
                        :ARG0 (s8h / 家属
                            :possessor (s8l / 女方))
                        :ARG1 (s8k / 男方)
                        :ARG2 (s8j / 给予-01
                            :ARG0 s8k
                            :ARG1 (s8t / 钱
                                :mod (s8x / 彩礼)
                                :quant (s8mq / monetary-quantity
                                    :quant 500000
                                    :unit (s8uu / 元)
                                    :mod (s8at / 至少)))
                            :aspect performance)
                        :aspect performance)
                    :op2 (s8f2 / 拒绝-01
                        :ARG0 s8h
                        :ARG1 (s8w2 / 结婚-01
                            :ARG0 (s8pp / 人
                                :quant 2
                                :mod (s8sd / 双方))
                            :aspect performance)
                        :mod (s8fw / 否则)
                        :aspect performance))))
        :mod (s8gs / 甚至)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9b / 视-02
        :ARG0 (s9g / 政府
            :place (s9c / country
                :name (s9n / name :op1 "中国")))
        :ARG1 (s9x / 彩礼)
        :ARG2 (s9y / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9z / 治理-02
            :ARG0 s9g
            :ARG1 s9x
            :manner (s9s / 逐步)
            :aspect process)
        :temporal (s9d / 后
            :op1 (s9e / 进入-01
                :ARG0 s9g
                :ARG1 (s9dt / date-entity :year 2000)
                :aspect performance))
        :mod (s9bn / 便)
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :temporal (s9wd / date-entity :year 2023)
            :mod (s9h / 中央)
            :mod (s9j / 一号))
        :temporal (s9dd / date-entity :year 2023 :month 2)
        :aspect performance)
    :op4 (s9t / 提及-01
        :ARG0 s9w
        :ARG1 (s9q / 整治-01
            :ARG1 (s9m / 问题
                :place (s9o / 农村)
                :mod (s9p / 彩礼
                    :mod (s9k2 / 天价)))
            :aspect performance)
        :mod (s9ju / 就)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10y / 意见
        :possessor (s10p / and
            :op1 (s10o / political-organization
                :name (s10n / name :op1 "中共" :op2 "中央"))
            :op2 (s10g / government-organization
                :name (s10m / name :op1 "国务院")))
        :topic (s10d / 做-01
            :ARG1 (s10w / 工作
                :mod (s10z / 重点)
                :topic (s10i / 推进-01
                    :ARG1 (s10v / 振兴-01
                        :ARG1 (s10x / 乡村))
                    :mod (s10q / 全面)
                    :temporal (s10dt / date-entity :year 2023)
                    :aspect process))
            :aspect performance)
        :aspect state)
    :op2 (s10j / 健全-01
        :ARG1 (s10b / 体系
            :mod (s10c / 治理-02
                :ARG1 s10x)
            :ARG1-of (s10e / 领导-01
                :ARG0 (s10f / 组织
                    :mod (s10h / 党))))
        :quote s10y
        :aspect performance)
    :op3 (s10l / 加强-01
        :ARG1 (s10r / 建设-01
            :ARG1 (s10s2 / 文明
                :mod (s10t / 精神))
            :place (s10u / 农村))
        :quote s10y
        :aspect performance)
    :op4 (s10s / 示范-01
        :ARG0 (s10aa / and
            :op1 (s10ab / 党员)
            :op2 (s10ac / 干部))
        :manner (s10ad / 带头)
        :quote s10y
        :aspect performance)
    :op5 (s10k / 开展-01
        :ARG0 s10aa
        :ARG1 (s10ae / 治理-02
            :mod (s10af / 专项)
            :ARG1 (s10ag / 问题
                :mod (s10ah / 突出)
                :place (s10ai / 领域
                    :mod (s10aj / 重点)
                    :example (s10ak / and
                        :op1 (s10al / 彩礼
                            :mod (s10am / 高价))
                        :op2 (s10an / 大操大办)
                        :op3 (s10ao / 等)))))
        :manner (s10ap / 扎实)
        :quote s10y
        :aspect performance)
    :op6 (s10t2 / 推进-01
        :ARG1 (s10aq / 改革
            :ARG1 (s10ar / 习俗
                :mod (s10as / 丧葬)
                :place (s10at / 农村)))
        :quote s10y
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11d0 / 地方))
        :ARG1 (s11w / 文件)
        :temporal (s11x / 此前)
        :mod (s11z / 也)
        :aspect performance)
    :op2 (s11h / 举行-01
        :ARG0 s11g
        :ARG1 (s11v / 活动
            :mod (s11r / 相关))
        :aspect performance)
    :op3 (s11j / 禁止-01
        :ARG0 s11g
        :ARG1 (s11s / 收取-01
            :ARG0 (s11n / 女方)
            :ARG1 (s11b / 彩礼
                :mod (s11k / 天价))
            :aspect performance)
        :aspect performance)
    :op4 (s11m / 举办-01
        :ARG0 s11g
        :ARG1 (s11i / 婚礼
            :mod (s11p / 集体))
        :place (s11t / 体育馆)
        :mod (s11u / 并)
        :aspect performance)
    :op5 (s11y / 要求-02
        :ARG0 s11g
        :ARG1 s11n
        :ARG2 (s11q / 签署-01
            :ARG0 s11n
            :ARG1 (s11c / 承诺书
                :mod (s11o / 公开))
            :purpose (s11e / 抵制-01
                :ARG1 (s11l / 彩礼
                    :mod (s11l2 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12b / and
        :op1 (s12d / 得到-01
            :ARG0 (s12c / 举措
                :mod (s12y / 这)
                :quant 1)
            :ARG1 (s12f / 肯定-01)
            :polarity -
            :aspect state)
        :op2 (s12g / 回复-03
            :ARG0 (s12n / 网民
                :quant (s12o / 大部分))
            :place (s12u / 下方
                :op1 (s12l / 留言
                    :mod (s12k / 相关)))
            :aspect performance)
        :op3 (s12r / 认为-02
            :ARG0 s12n
            :ARG1 s12c
            :ARG2 (s12i / identity-91
                :ARG1 s12c
                :ARG2 (s12e / 本末倒置)
                :aspect state)
            :aspect state)
        :op4 (s12m / 管理-01
            :ARG0 (s12p / implicit-argument)
            :ARG1 (s12s / 思想
                :mod (s12w / 重男轻女)
                :ARG1-of (s12z / 存在-01
                    :place (s12h / 中
                        :op1 (s12q / 民众))
                    :aspect state))
            :temporal (s12t / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1m)
               (s1m :overlap s1f)
               (document-creation-time :before s1f)
               (s1f :overlap s1t)
               (document-creation-time :before s2f)
               (s2f :before s1f)
               (document-creation-time :overlap s3a)
               (document-creation-time :overlap s4g)
               (document-creation-time :overlap s5j)
               (document-creation-time :overlap s6j)
               (document-creation-time :overlap s7d)
               (document-creation-time :overlap s8c)
               (document-creation-time :before s9b)
               (s9b :after s9k)
               (s9k :after s9f)
               (document-creation-time :before s9dd)
               (s9dd :overlap s9f)
               (document-creation-time :before s9dt)
               (s9dt :overlap s9e)
               (s9f :overlap s9t)
               (document-creation-time :overlap s10y)
               (document-creation-time :before s11f)
               (s11f :before s9f)
               (s11f :overlap s11h)
               (document-creation-time :before s12d)
               (s11f :after s12d)
               (s12d :overlap s12g))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (s1t :unspecified s1z)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2y)
            (s2y :unspecified s2p)
            (author :full-affirmative s2s)
            (author :full-affirmative s3a)
            (s3a :unspecified s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4w)
            (author :full-affirmative s4z)
            (author :full-affirmative s4f)
            (author :full-affirmative s5j)
            (author :full-affirmative s5g)
            (author :full-affirmative s6d)
            (author :full-affirmative s6j)
            (author :full-affirmative s6s)
            (author :full-affirmative s6c)
            (author :full-affirmative s7d)
            (author :full-affirmative s7c)
            (author :full-negative s7h)
            (author :full-affirmative s7z)
            (author :full-affirmative s8c)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8g)
            (s8g :unspecified s8j)
            (author :full-affirmative s8f2)
            (author :full-affirmative s9b)
            (author :full-affirmative s9k)
            (author :full-affirmative s9z)
            (author :full-affirmative s9e)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (s9t :unspecified s9q)
            (author :full-affirmative s10y)
            (author :full-affirmative s10d)
            (author :full-affirmative s10i)
            (s10y :full-affirmative s10j)
            (s10y :full-affirmative s10l)
            (s10y :full-affirmative s10s)
            (s10y :full-affirmative s10k)
            (s10y :full-affirmative s10t2)
            (author :full-affirmative s11f)
            (author :full-affirmative s11h)
            (author :full-affirmative s11j)
            (author :full-affirmative s11s)
            (author :full-affirmative s11m)
            (author :full-affirmative s11y)
            (s11y :unspecified s11q)
            (s11q :unspecified s11e)
            (author :full-negative s12d)
            (author :full-affirmative s12g)
            (author :full-affirmative s12n)
            (s12n :full-affirmative s12r)
            (s12n :full-affirmative s12i)
            (s12n :partial-affirmative s12m))
    :coref ((s1g :same-entity s2g)
            (s2g :same-entity s9g)
            (s9g :same-entity s11g)
            (s1d :same-entity s9w)
            (s1f :same-event s9f)
            (s1t :same-event s9t)
            (s1z :same-event s9q)
            (s1b :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s4q)
            (s4q :same-entity s5b)
            (s5b :same-entity s6b)
            (s6b :same-entity s8p)
            (s8p :same-entity s9x)
            (s2x :same-entity s4x)
            (s4x :same-entity s6x)
            (s2w :same-entity s11w)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :mod 要; 要 ... (7 more)
  you have, the gold does not: and; and :op1 发布-01; 发布-01 :ARG0 政府; 政府; 政府 :place country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 强调-01 :ARG0 文件; 振兴-01 :ARG1 任务; 强调-01 :aspect performance; 发布-01 :temporal date-entity; and :op2 提及-01; 提及-01 :ARG0 文件 ... (5 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01 ... (5 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :ARG0 政府; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op3 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG2 摒弃-01 ... (2 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 了解-01 :aspect process; 带-01 :ARG2 person; person :name name; name ... (7 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; have-org-role-91 :ARG3 记者; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :place country ... (4 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; and :op2 给予-01; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and ... (7 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; identity-91 :ARG1 习俗; identity-91; identity-91 :ARG2 给予-01; 给予-01 :ARG2 新娘; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; 给予-01 :purpose 作为-01 ... (15 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 交还-01 :purpose 用于-01; 用于-01; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and ... (3 more)
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :frequency 通常; 通常; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 交还-01 :purpose 购置-01; 购置-01 :ARG1 or; or; or :op1 家具 ... (2 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01 ... (4 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 不同-01 :ARG0 地区; 不同-01; 不同-01 :aspect state; 一样-01 :frequency 通常; 一样-01 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 视-01 :aspect process; 前 :op1 结婚-01; 结婚-01 ... (8 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 均匀-01 :ARG1 比例; 比例 :mod 男女; 男女; 导致-01 :effect 困难-01; 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 导致-01; 导致-01 :ARG0 and; identity-91 :ARG1 现象; identity-91; identity-91 :ARG2 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口; 萎缩-01 :aspect process; identity-91 :aspect state; 均匀-01 :polarity -; 均匀-01 :ARG0 比例; 比例 :topic and; and ... (16 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方; 要求-01 :ARG1 男方 ... (16 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect process; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :ARG1 情况; identity-91 :ARG1 情况; identity-91; identity-91 :ARG2 and ... (34 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and; and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01 ... (18 more)
  you have, the gold does not: consecutive; consecutive :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :place country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; consecutive :op2 开始-01; 开始-01; 开始-01 :ARG0 政府; 开始-01 :ARG1 治理-02; 治理-02 :ARG0 政府 ... (31 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 领导-01 :ARG0 党组织; 党组织; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; 加强-01 :aspect process; and :op3 and; and :op1 带头-01; 带头-01 :ARG1 示范 ... (36 more)
  you have, the gold does not: 体系 :mod 治理-01; 治理-01 :ARG1 乡村; 领导-01 :ARG1 体系; 领导-01 :ARG0 组织; 组织; 组织 :mod 党; 党; 健全-01 :aspect performance; 建设-01 :ARG1 文明; 文明 :place 农村; 建设-01 :aspect process; 加强-01 :aspect performance; and :op3 带头-01; 带头-01 :ARG1 示范-01 ... (28 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person ... (6 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府; 举办-01 :mod 并; 并; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方 ... (6 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01 :ARG1 肯定; 肯定; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance; 回复-01 :place 下方; 下方 :part 留言; 回复-01 :aspect performance; and :op2 管理-01 ... (7 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG1 肯定-01; 肯定-01; 得到-01 :mod 并; 并; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :ARG1 留言; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance; and :op3 认为-01 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 收取-01(s2)); (author :full-affirmative 摒弃-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)) ... (74 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (提及-01(s1) :unspecified 整治-01(s1)); (发布-01(s1) :before 发布-01(s2)); (禁止-01(s2) :unspecified 收取-01(s2)); (author :full-affirmative 要求-02(s2)); (要求-02(s2) :unspecified 摒弃-01(s2)); (政府(s1) :same-entity 政府(s2)); (document-creation-time :overlap 带-03(s3)); (author :full-affirmative 带-03(s3)); (带-03(s3) :unspecified 了解-01(s3)); (彩礼(s1) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative identity-91(s4)); (author :full-affirmative 结婚-01(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (document-creation-time :overlap 交还-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (document-creation-time :overlap 一样-01(s6)); (author :full-affirmative 不同-01(s6)); (彩礼(s5) :same-entity 彩礼(s6)); (习俗(s4) :same-entity 习俗(s6)); (document-creation-time :overlap 导致-01(s7)); (author :full-affirmative identity-91(s7)); (author :full-affirmative 萎缩-01(s7)); (author :full-affirmative have-mod-91(s7)) ... (42 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 整治-01 :mod 要; 要; 提及-01 :aspect state; 发布-01 :time date-entity ... (2 more)
  you have, the gold does not: and; and :op1 发布-01; 发布-01 :ARG0 政府; 政府; 政府 :place country; 文件 :temporal date-entity; 强调-01 :ARG0 文件; 发布-01 :temporal date-entity; and :op2 提及-01; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :place 农村; 提及-01 :aspect performance
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01; 要求-01 :place s2d ... (3 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :ARG0 政府; 禁止-01 :aspect performance; and :op3 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 implicit-argument; implicit-argument ... (2 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 情况 :topic 彩礼; 彩礼 :mod country; 了解-01 :aspect process; 带-01 :ARG2 person; person :name name ... (8 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; have-org-role-91 :ARG3 记者; have-org-role-91; have-org-role-91 :ARG2 company; company; company :name name; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 情况 :possessor 彩礼 ... (5 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and :op1 财产 ... (9 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; exist-91 :aspect state; 给予-01 :ARG2 新娘; 给予-01 :ARG1 部分; 部分; 部分 :quant 1; 部分 :part or; or; or :op1 财产; or :op2 首饰 ... (16 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 交还-01 :purpose 用于-01; 用于-01; 购置-01 :ARG1 用于-01; and :ARG1 购置-01
  you have, the gold does not: and :op1 交还-01; 交还-01 :ARG2 人; 人; 人 :quant 2; 人 :mod 夫妻; 交还-01 :temporal 后; 后; 后 :op1 婚; 婚; 交还-01 :frequency 通常; 通常; and :op2 购置-01; 购置-01 :ARG0 人; 购置-01 :ARG1 and ... (1 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01; 一样-01 :ARG1 彩礼; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01; 出现-01 :place 地区 ... (3 more)
  you have, the gold does not: and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 彩礼; 不同-01 :frequency 通常; 不同-01 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 视-01 :aspect performance; 前 :op1 结婚-01; 结婚-01; 决定-01 :aspect habitual; and :op3 出现-01; 出现-01 :ARG0 地区 ... (5 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 近年; 出现-01 :place country; and :op2 均匀-01; 均匀-01; 均匀-01 :ARG1 比例; 均匀-01 :aspect state ... (12 more)
  you have, the gold does not: but-91; but-91 :ARG1 导致-01; 导致-01 :ARG0 and; 出现-01 :ARG0 country; identity-91 :ARG1 现象; identity-91; identity-91 :ARG2 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口; 萎缩-01 :aspect process; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 比例; have-mod-91 :ARG2 均匀 ... (13 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方; 要求-01 :ARG1 男方 ... (17 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :topic 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect process; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :ARG1 情况; identity-91 :ARG1 情况; identity-91; identity-91 :ARG2 and ... (32 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and; and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01 ... (16 more)
  you have, the gold does not: consecutive; consecutive :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :place country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; consecutive :op2 开始-01; 开始-01; 开始-01 :ARG0 政府; 开始-01 :ARG1 治理-02; 治理-02 :ARG0 政府 ... (29 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and :op1 健全-01; 体系 :mod 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; and :op2 加强-01; 建设-01 :mod 文明; 加强-01 :aspect process; and :op3 and ... (45 more)
  you have, the gold does not: and :op1 意见; 意见 :possessor and; and :op1 political-organization; political-organization; political-organization :name name; and :op2 government-organization; name; name :op1 "国务院"; 意见 :topic 做-01; 做-01; 做-01 :ARG1 工作; 工作 :topic 推进-01; 推进-01 :ARG1 振兴-01; 振兴-01 ... (43 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person; person ... (5 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府; 举办-01 :mod 并; 并; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01 ... (4 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01 :ARG1 肯定; 肯定; 得到-01 :aspect performance; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措 ... (9 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG1 肯定-01; 肯定-01; 得到-01 :aspect state; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance; and :op3 认为-02; 认为-02; 认为-02 :ARG0 网民 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 摒弃-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)) ... (80 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (提及-01(s1) :unspecified 整治-01(s1)); (发布-01(s2) :before 发布-01(s1)); (author :full-affirmative 要求-02(s2)); (要求-02(s2) :unspecified 摒弃-01(s2)); (政府(s1) :same-entity 政府(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (author :full-affirmative 带-03(s3)); (带-03(s3) :unspecified 了解-01(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap 给予-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-01(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (document-creation-time :overlap 交还-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (document-creation-time :overlap 决定-01(s6)); (author :full-affirmative 不同-01(s6)); (彩礼(s5) :same-entity 彩礼(s6)); (习俗(s4) :same-entity 习俗(s6)); (document-creation-time :overlap 导致-01(s7)); (author :full-negative have-mod-91(s7)); (document-creation-time :overlap 促使-01(s8)); (author :full-affirmative 出现-01(s8)) ... (43 more)

## Practice document 4 (zh-t0012)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 直言 重考 DSE 对 其 压力 很 大 ， 但 其 考入 香港 中文 大学 的 目标 随着 时间 的 推移 只会 愈发 坚定 。
2	阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一个 他 并 不 感兴趣 的 专业 ， 他 对此 感到 十分 痛苦 ， 最后 在 入学 一个 月 后 下定 决心 退学 重考 DSE 。
3	阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ， 他 重新 加入 了 DSE 考生 的 队伍 。
4	提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ， 但 一些 中学 时代 的 老师 听闻 此事 时 感到 错愕 和 不解 ， 对此 阿耀 表示 ： “ 人生 这场 游戏 要 有 大起大落 才 好玩 。”
5	在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊 的 情况 下 仍然 坚持 温书 ， 并 于 元旦 前 康复 。
6	同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。
7	到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE 分卷 、 2012 至 2022 年 的 所有 英文 DSE 分卷 ， 还 做 了 大量 的 模拟 试题 。
8	阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试"))
        :temporal (s1t / 今日)
        :temporal (s1d / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1f / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 考生
            :quant 1
            :unit (s1u / 位)
            :ARG0-of (s1c / 参加-01
                :ARG1 (s1e2 / event
                    :name (s1en / name :op1 "DSE"))
                :frequency (s1fr / 二度)
                :aspect performance)
            :ARG1-of (s1i / identity-91
                :ARG2 (s1wr / 维基人)
                :aspect state))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1p
        :ARG1 (s1b / but-91
            :ARG1 (s1m / have-mod-91
                :ARG1 (s1ya / 压力
                    :possessor s1p
                    :cause (s1r / 重考-00
                        :ARG0 s1p
                        :ARG1 (s1e3 / event
                            :name (s1en3 / name :op1 "DSE"))
                        :quote s1z
                        :aspect performance))
                :ARG2 (s1g / 大
                    :mod (s1v / 很))
                :quote s1z
                :aspect state)
            :ARG2 (s1j / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1p
                    :topic (s1ko / 考入-01
                        :ARG0 s1p
                        :ARG1 (s1un / university
                            :name (s1un2 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :temporal (s1ts / 随着
                    :op1 (s1ti / 推移
                        :possessor (s1ti2 / 时间)))
                :mod (s1x / 只)
                :mod (s1y2 / 愈发)
                :quote s1z
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2p / individual-person
        :name (s2pn / name :op1 "阿耀")
        :ARG1-of (s2h0 / identity-91
            :ARG2 (s2h / 化名)
            :aspect state))
    :ARG2 (s2w / newspaper
        :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / consecutive
        :op1 (s2f / 发挥-01
            :ARG0 s2p
            :ARG1 (s2k / 科 :quant 1)
            :manner (s2sc / 失常)
            :place (s2zh / 中
                :op1 (s2e / event
                    :name (s2en / name :op1 "DSE")
                    :temporal (s2q / 去年)))
            :quote s2b
            :aspect performance)
        :op2 (s2i / 入读-01
            :ARG0 s2p
            :ARG1 (s2z / school
                :name (s2zn / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2p
                    :aspect state))
            :quote s2b
            :aspect performance)
        :op3 (s2i2 / 入读-01
            :ARG0 s2p
            :ARG1 (s2y / 专业
                :part-of (s2cs / school
                    :name (s2cn / name :op1 "城大"))
                :ARG1-of (s2gi / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :aspect state))
            :mod (s2on / 只)
            :quote s2b
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2p
            :ARG1 (s2t / 痛苦-01
                :ARG0 s2p
                :mod (s2v / 十分)
                :aspect state)
            :reason (s2th / thing :refer-person 3rd :refer-number singular)
            :quote s2b
            :aspect state)
        :op5 (s2d / 下定-01
            :ARG0 s2p
            :ARG1 (s2j / 决心
                :topic (s2q2 / consecutive
                    :op1 (s2tu / 退学-01
                        :ARG0 s2p
                        :aspect performance)
                    :op2 (s2r / 重考-00
                        :ARG0 s2p
                        :ARG1 (s2e2 / event
                            :name (s2en2 / name :op1 "DSE"))
                        :aspect performance)))
            :temporal (s2la / 最后)
            :temporal (s2m / 月
                :quant 1
                :unit (s2u / 个)
                :duration-of (s2h2 / 后
                    :op1 (s2in / 入学-01
                        :ARG0 s2p
                        :aspect performance)))
            :quote s2b
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3p / individual-person
            :name (s3pn / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s3d / 决定
                    :quant 1
                    :unit (s3u / 个)
                    :ARG0-of (s3k / 痛苦-01
                        :aspect state))
                :quote s3z
                :aspect state)
            :ARG2 (s3x / 让-02
                :ARG0 (s3r / 读-01
                    :ARG0 s3p
                    :ARG1 (s3y / 专业
                        :ARG1-of (s3l / 喜欢-01
                            :ARG0 s3p
                            :polarity -
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3l2 / 喜欢-01
                            :ARG0 s3p
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :ARG1 s3p
                :ARG2 (s3k2 / 痛苦-01
                    :ARG0 s3p
                    :aspect state)
                :mod (s3g / 更)
                :quote s3z
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3p
        :ARG1 (s3q / 队伍
            :possessor (s3ks / 考生
                :topic (s3e / event
                    :name (s3en / name :op1 "DSE"))))
        :mod (s3w / 重新)
        :temporal (s3m / date-entity
            :month 10
            :ARG1-of (s3t2 / 退-01
                :ARG1 (s3h / 暑气)
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 表示-01
        :ARG0 (s4p / individual-person
            :name (s4pn / name :op1 "阿耀"))
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4r / 人
                    :quant (s4q / 许多)
                    :example (s4x / and
                        :op1 (s4cl / 同学
                            :ARG3-of (s4rr / have-rel-role-91
                                :ARG2 s4p)
                            :place (s4cd / school
                                :name (s4cn / name :op1 "城大")))
                        :op2 (s4fr / 朋友
                            :ARG3-of (s4rr2 / have-rel-role-91
                                :ARG2 s4p)
                            :place (s4zd / school
                                :name (s4zn / name :op1 "中大")))))
                :ARG1 s4p
                :ARG2 (s4a2 / and
                    :op1 (s4ge / 鼓励-02
                        :ARG0 s4r
                        :ARG1 s4p
                        :aspect performance)
                    :op2 (s4su / 支持-01
                        :ARG0 s4r
                        :ARG1 s4p
                        :aspect performance)
                    :mod (s4mo / 莫大))
                :mod (s4du / 都)
                :quote s4b
                :aspect performance)
            :ARG2 (s4f / 感到-01
                :ARG0 (s4te / 老师
                    :quant (s4so / 一些)
                    :temporal (s4sd / 时代
                        :mod (s4ms / 中学)))
                :ARG1 (s4a3 / and
                    :op1 (s4cu / 错愕-01
                        :ARG0 s4te
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4te
                        :aspect state))
                :temporal (s4ti / 时
                    :op1 (s4ti2 / 听闻-01
                        :ARG0 s4te
                        :ARG1 (s4sh / 事
                            :mod (s4th / 此))
                        :aspect performance))
                :quote s4b
                :aspect state))
        :temporal (s4t / 提到-01
            :ARG0 s4p
            :ARG1 (s4y / 原因
                :reason-of (s4ji / 坚持-01
                    :ARG0 s4p
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4p
        :ARG1 (s4hc / have-condition-91
            :ARG1 (s4hw / 好玩-01
                :ARG0 (s4gm / 游戏
                    :mod (s4zh / 这)
                    :quant 1
                    :unit (s4ch / 场)
                    :topic (s4rs / 人生))
                :mod (s4cai / 才)
                :quote s4b2
                :aspect state)
            :ARG2 (s4ex / exist-91
                :ARG2 (s4ud / 大起大落)
                :quote s4b2
                :aspect state))
        :reason (s4th2 / thing :refer-person 3rd :refer-number singular)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5r / 染疫-00
        :ARG0 (s5p / individual-person
            :name (s5pn / name :op1 "阿耀"))
        :place (s5xa / 下
            :op1 (s5y / 疫情
                :mod (s5cv / COVID-19)
                :mod (s5fu / 反复)
                :mod (s5zd / 震荡)))
        :temporal (s5ye / 底
            :part-of (s5dd / date-entity :year 2022))
        :aspect performance)
    :op2 (s5d / 渡过-01
        :ARG0 s5p
        :ARG1 (s5sd / 圣诞)
        :place (s5cc / building
            :name (s5cn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5k / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温书-01
            :ARG0 s5p
            :aspect activity)
        :mod (s5ra / 仍然)
        :place (s5xb / 下
            :op1 (s5q / 情况
                :ARG1-of (s5id / identity-91
                    :ARG2 (s5ex / exist-91
                        :ARG2 (s5pr / product
                            :name (s5prn / name :op1 "连花清瘟" :op2 "胶囊"))
                        :mod (s5oy / 只有)
                        :aspect state)
                    :aspect state)))
        :aspect activity)
    :op4 (s5h / 康复-01
        :ARG0 s5p
        :temporal (s5bf / 前
            :op1 (s5nd / date-entity :month 1 :day 1))
        :mod (s5bg / 并)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a0 / and
    :op1 (s6l / 落下-01
        :ARG0 (s6w / 工作
            :place (s6co / company
                :name (s6con / name :op1 "维基百科"))
            :possessor (s6p / person
                :refer-person 3rd
                :refer-number singular
                :ARG0-of (s6zw / 作为-02
                    :ARG1 (s6e / 编者
                        :mod s6co)
                    :aspect state)))
        :polarity -
        :mod (s6a / 也)
        :extent (s6o / 一点)
        :temporal (s6t / 同时)
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6y / 压力)
            :aspect performance)
        :aspect performance)
    :op2 (s6f / 完成-01
        :ARG0 s6p
        :ARG1 (s6j / 计划
            :mod (s6mu / 目标)
            :possessor s6p
            :topic (s6zt / 专题
                :topic (s6ct / country
                    :name (s6ctn / name :op1 "美国"))))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7w / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7pn / name :op1 "阿耀"))
        :ARG1 (s7an / and
            :op1 (s7f1 / 分卷
                :quant (s7q1 / 所有)
                :topic (s7m1 / 数学)
                :mod (s7e1 / event
                    :name (s7en1 / name :op1 "DSE"))
                :temporal (s7i1 / value-interval
                    :op1 (s7d1 / date-entity :year 1980)
                    :op2 (s7d2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7q2 / 所有)
                :topic (s7m2 / 化学)
                :mod (s7e2 / event
                    :name (s7en2 / name :op1 "DSE"))
                :temporal (s7i2 / value-interval
                    :op1 (s7d3 / date-entity :year 1984)
                    :op2 (s7d4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7q3 / 所有)
                :topic (s7m3 / 英文)
                :mod (s7e3 / event
                    :name (s7en3 / name :op1 "DSE"))
                :temporal (s7i3 / value-interval
                    :op1 (s7d5 / date-entity :year 2012)
                    :op2 (s7d6 / date-entity :year 2022))))
        :mod (s7ya / 已经)
        :temporal (s7ti / 初
            :part-of (s7mo / date-entity :month 4))
        :aspect performance)
    :op2 (s7d / 做-01
        :ARG0 s7p
        :ARG1 (s7sj / 试题
            :quant (s7dl / 大量)
            :mod (s7mn / 模拟))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8pn / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :quant 1
                :unit (s8u / 件)
                :mod (s8bd / 坏))
            :polarity -
            :frequency (s8f / 有时)
            :quote s8b
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8h / 人
                :quant 1
                :unit (s8u2 / 个))
            :ARG2 (s8a / and
                :op1 (s8v / 发挥-01
                    :ARG0 s8h
                    :ARG1 (s8l / 力
                        :quant (s8q / 所有)
                        :possessor s8h)
                    :aspect performance)
                :op2 (s8e / 爆发-01
                    :ARG0 s8h
                    :ARG1 (s8x / 小宇宙
                        :possessor s8h)
                    :aspect performance))
            :mod (s8o / 只有)
            :mod (s8c / 才)
            :quote s8b
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1t)
               (s1t :overlap s1k)
               (document-creation-time :before s1f)
               (document-creation-time :before s1z)
               (document-creation-time :before s2b)
               (document-creation-time :before s2f)
               (s2f :after s2i)
               (s2i :after s2i2)
               (s2i2 :after s2g)
               (s2g :after s2d)
               (document-creation-time :before s3z)
               (s2d :after s3j)
               (document-creation-time :before s4b)
               (document-creation-time :before s4b2)
               (s4b :after s4b2)
               (document-creation-time :before s5r)
               (document-creation-time :before s5dd)
               (s5dd :overlap s5r)
               (s5r :after s5d)
               (s5d :after s5k)
               (s5k :after s5h)
               (document-creation-time :before s6l)
               (document-creation-time :before s6f)
               (s6l :overlap s6f)
               (document-creation-time :before s7mo)
               (s7mo :overlap s7w)
               (s7w :overlap s7d)
               (document-creation-time :before s7d1)
               (document-creation-time :before s7d3)
               (document-creation-time :before s7d5)
               (document-creation-time :before s8b))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1f)
            (author :full-affirmative s1z)
            (author :full-affirmative s1c)
            (s1z :full-affirmative s1m)
            (s1z :full-affirmative s1r)
            (s1z :full-affirmative s1j)
            (s1z :neutral-affirmative s1ko)
            (author :full-affirmative s2b)
            (s2b :full-affirmative s2f)
            (s2b :full-affirmative s2x)
            (s2b :partial-negative s2i)
            (s2b :full-affirmative s2i2)
            (s2b :full-negative s2gi)
            (s2b :full-affirmative s2g)
            (s2b :full-affirmative s2t)
            (s2b :full-affirmative s2d)
            (s2d :unspecified s2tu)
            (s2d :unspecified s2r)
            (s2b :full-affirmative s2in)
            (author :full-affirmative s3z)
            (s3z :full-affirmative s3i)
            (s3z :full-affirmative s3x)
            (s3x :unspecified s3k2)
            (s3z :full-affirmative s3r)
            (s3z :full-negative s3l)
            (s3z :full-negative s3l2)
            (author :full-affirmative s3j)
            (author :full-negative s3t2)
            (author :full-affirmative s4b)
            (author :full-affirmative s4t)
            (author :full-affirmative s4ji)
            (s4b :full-affirmative s4g)
            (s4b :full-affirmative s4ge)
            (s4b :full-affirmative s4su)
            (s4b :full-affirmative s4f)
            (s4b :full-affirmative s4cu)
            (s4b :full-affirmative s4bj)
            (s4b :full-affirmative s4ti2)
            (author :full-affirmative s4b2)
            (s4b2 :partial-affirmative s4hw)
            (s4b2 :partial-affirmative s4ex)
            (author :full-affirmative s5r)
            (author :full-affirmative s5d)
            (author :full-affirmative s5k)
            (author :full-affirmative s5w)
            (author :full-affirmative s5ex)
            (author :full-affirmative s5h)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6f)
            (author :full-affirmative s7w)
            (author :full-affirmative s7d)
            (author :full-affirmative s8b)
            (s8b :full-negative s8i)
            (s8b :full-affirmative s8t)
            (s8t :unspecified s8v)
            (s8t :unspecified s8e))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s2e2 :same-entity s3e)
            (s1e3 :same-entity s2e2)
            (s2h2 :same-event s2in)
            (s2tu :same-event s3j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试"))
        :temporal (s1j / 今日)
        :temporal (s1d / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / company
            :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1x / and
            :op1 (s1p / 考生
                :quant 1
                :unit (s1u1 / 位)
                :ARG0-of (s1c / 参加-01
                    :ARG1 (s1e2 / event
                        :name (s1e2n / name :op1 "DSE"))
                    :frequency (s1o / 二度)
                    :aspect performance))
            :op2 (s1q / 维基人))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 (s1h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s1b / but-91
            :ARG1 (s1m / have-mod-91
                :ARG1 (s1y / 压力
                    :possessor (s1h2 / person :refer-person 3rd :refer-number singular)
                    :topic (s1r / 重考-00
                        :ARG1 (s1e3 / event
                            :name (s1e3n / name :op1 "DSE"))
                        :aspect performance))
                :ARG2 (s1g / 大
                    :degree intensifier)
                :aspect state)
            :ARG2 (s1u / 坚定-01
                :ARG1 (s1l / 目标
                    :possessor (s1h3 / person :refer-person 3rd :refer-number singular)
                    :ARG1-of (s1i / identity-91
                        :ARG2 (s1ru / 考入-01
                            :ARG0 (s1h4 / person :refer-person 3rd :refer-number singular)
                            :ARG1 (s1s / school
                                :name (s1sn / name :op1 "香港" :op2 "中文" :op3 "大学"))
                            :aspect performance)))
                :temporal (s1t / 推移-01
                    :ARG0 (s1tm / 时间)
                    :aspect process)
                :mod (s1y2 / 愈发)
                :mod (s1o2 / 只)
                :aspect process))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2an / name :op1 "阿耀")
        :ARG1-of (s2z / identity-91
            :ARG2 (s2z1 / 化名)))
    :ARG2 (s2w / company
        :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / consecutive
        :op1 (s2f / 发挥-01
            :ARG0 (s2h / person :refer-person 3rd :refer-number singular)
            :manner (s2s / 失常)
            :topic (s2k / 科
                :quant 1)
            :temporal (s2m0 / 中
                :op1 (s2e / event
                    :name (s2en / name :op1 "DSE")
                    :temporal (s2ty / 去年)))
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 (s2h2 / person :refer-person 3rd :refer-number singular)
            :ARG1 (s2u / school
                :name (s2un / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 (s2h3 / person :refer-person 3rd :refer-number singular)
                    :aspect state))
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 (s2h4 / person :refer-person 3rd :refer-number singular)
            :ARG1 (s2m / 专业
                :quant 1
                :unit (s2u2 / 个)
                :part-of (s2c2 / school
                    :name (s2c2n / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 (s2h5 / person :refer-person 3rd :refer-number singular)
                    :polarity -
                    :aspect state))
            :mod (s2o / 只)
            :aspect performance)
        :op4 (s2l / 感到-01
            :ARG0 (s2h6 / person :refer-person 3rd :refer-number singular)
            :ARG1 (s2p / 痛苦-01
                :ARG0 (s2h7 / person :refer-person 3rd :refer-number singular)
                :mod (s2sf / 十分)
                :aspect state)
            :reason (s2t / thing :refer-person 3rd :refer-number singular)
            :aspect state)
        :op5 (s2d / 下定-01
            :ARG0 (s2h8 / person :refer-person 3rd :refer-number singular)
            :ARG1 (s2j / 决心
                :topic (s2and / and
                    :op1 (s2q / 退学-01
                        :ARG0 (s2h9 / person :refer-person 3rd :refer-number singular)
                        :aspect performance)
                    :op2 (s2z2 / 重考-00
                        :ARG1 (s2e2 / event
                            :name (s2e2n / name :op1 "DSE"))
                        :aspect performance)))
            :temporal (s2zj / 最后)
            :temporal (s2m2 / 月
                :quant 1
                :unit (s2u3 / 个)
                :duration-of (s2af / 后
                    :op1 (s2ru / 入学-01
                        :aspect performance)))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s3d / 决定-01
                    :quant 1
                    :unit (s3u / 个)
                    :ARG0-of (s3p / 痛苦-01
                        :aspect state))
                :aspect state)
            :ARG2 (s3r / 让-02
                :ARG0 (s3du / 读-01
                    :ARG0 (s3h / person :refer-person 3rd :refer-number singular)
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3x / 喜欢-01
                            :ARG0 (s3h4 / person :refer-person 3rd :refer-number singular)
                            :polarity -
                            :aspect state))
                    :place (s3s0 / 中
                        :op1 (s3s / 学校
                            :ARG1-of (s3x2 / 喜欢-01
                                :ARG0 (s3h5 / person :refer-person 3rd :refer-number singular)
                                :polarity -
                                :aspect state)))
                    :aspect activity)
                :ARG1 (s3h2 / person :refer-person 3rd :refer-number singular)
                :ARG2 (s3p2 / 痛苦-01
                    :ARG0 s3h2
                    :aspect state)
                :mod (s3mo / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 (s3h3 / person :refer-person 3rd :refer-number singular)
        :ARG1 (s3q / 队伍
            :possessor (s3k / 考生
                :mod (s3e / event
                    :name (s3en / name :op1 "DSE"))))
        :mod (s3rx / 重新)
        :temporal (s3dt / date-entity
            :month 10
            :mod (s3tu / 退-01
                :ARG0 (s3sq / 暑气)
                :polarity -))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 表示-01
        :ARG0 (s4a1 / individual-person
            :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4p / 人
                    :quant (s4q / 许多)
                    :ARG1-of (s4i / identity-91
                        :ARG2 (s4or / or
                            :op1 (s4t1 / 同学
                                :temporal (s4sh / 时
                                    :op1 (s4c1 / school
                                        :name (s4c1n / name :op1 "城大"))))
                            :op2 (s4f / 朋友
                                :place (s4c2 / school
                                    :name (s4c2n / name :op1 "中大")))))
                    :mod (s4d / 都))
                :ARG1 (s4and / and
                    :op1 (s4e1 / 鼓励-01)
                    :op2 (s4e2 / 支持-01)
                    :mod (s4m / 莫大))
                :ARG2 (s4h / person :refer-person 3rd :refer-number singular)
                :quote s4b
                :aspect performance)
            :ARG2 (s4and2 / and
                :op1 (s4w / 错愕-01
                    :ARG0 (s4l / 老师
                        :quant (s4q2 / 一些)
                        :mod (s4sd / 时代
                            :op1 (s4zx / 中学)))
                    :quote s4b
                    :aspect state)
                :op2 (s4bj / 不解-01
                    :ARG0 s4l
                    :quote s4b
                    :aspect state)
                :temporal (s4sj / 时
                    :op1 (s4tw / 听闻-01
                        :ARG0 s4l
                        :ARG1 (s4sh2 / 事
                            :mod (s4cz / 此))
                        :quote s4b
                        :aspect performance))))
        :temporal (s4t / 提到-01
            :ARG1 (s4y / 原因
                :reason-of (s4jc / 坚持-01
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 (s4a2 / individual-person
            :name (s4an2 / name :op1 "阿耀"))
        :ARG1 (s4hc / have-condition-91
            :ARG1 (s4hw / 好玩-01
                :ARG0 (s4gy / 游戏
                    :mod (s4zc / 这场)
                    :ARG1-of (s4i2 / identity-91
                        :ARG2 (s4rs / 人生)))
                :mod (s4cai / 才)
                :quote s4b2
                :aspect state)
            :ARG2 (s4ex / exist-91
                :ARG1 s4gy
                :ARG2 (s4dl / 大起大落)
                :quote s4b2
                :aspect state))
        :reason (s4t2 / thing :refer-person 3rd :refer-number singular)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5r / 染疫-00
        :ARG0 (s5a / individual-person
            :name (s5an / name :op1 "阿耀"))
        :temporal (s5d / 底
            :part-of (s5dt / date-entity :year 2022))
        :cause (s5z / 震荡-00
            :ARG0 (s5y / 疫情
                :topic (s5v / disease
                    :name (s5vn / name :op1 "COVID-19")))
            :manner (s5f / 反复)
            :aspect process)
        :aspect performance)
    :op2 (s5g / 渡过-01
        :ARG0 (s5h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5s / 圣诞)
        :place (s5b / building
            :name (s5bn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 (s5h2 / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5w / 温书-01
            :ARG0 s5h2
            :aspect activity)
        :mod (s5rr / 仍然)
        :place (s5x / 下
            :op1 (s5q / 情况
                :ARG1-of (s5i / identity-91
                    :ARG2 (s5e / exist-91
                        :ARG1 s5h2
                        :ARG2 (s5jn / 胶囊
                            :mod (s5p / product
                                :name (s5pn / name :op1 "连花清瘟")))
                        :mod (s5o / 只)
                        :aspect state))))
        :aspect activity)
    :op4 (s5k / 康复-01
        :ARG0 (s5h3 / person :refer-person 3rd :refer-number singular)
        :temporal (s5qm / 前
            :op1 (s5yd / 元旦))
        :mod (s5bg / 并)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-03
        :ARG0 (s6h / person :refer-person 3rd :refer-number singular
            :ARG0-of (s6z / 作为-02
                :ARG1 (s6b / 编者
                    :mod (s6w / cultural-artifact
                        :name (s6wn / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6g / 工作
            :place (s6w2 / cultural-artifact
                :name (s6w2n / name :op1 "维基百科")))
        :polarity -
        :extent (s6y / 一点)
        :mod (s6ye / 也)
        :temporal (s6t / 同时)
        :purpose (s6h2 / 缓解-01
            :ARG0 s6h
            :ARG1 (s6p / 压力)
            :aspect process)
        :aspect state)
    :op2 (s6c / 完成-01
        :ARG0 (s6h3 / person :refer-person 3rd :refer-number singular)
        :ARG1 (s6j / 计划
            :mod (s6m / 目标)
            :topic (s6zt / 专题
                :place (s6u / country
                    :name (s6un / name :op1 "美国"))))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 完成-01
        :ARG0 (s7r / individual-person
            :name (s7rn / name :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7f1 / 分卷
                :quant (s7q1 / 所有)
                :topic (s7s1 / 数学)
                :mod (s7e1 / event
                    :name (s7e1n / name :op1 "DSE"))
                :temporal (s7z1 / 至
                    :op1 (s7d1 / date-entity :year 1980)
                    :op2 (s7d2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7q2 / 所有)
                :topic (s7s2 / 化学)
                :mod (s7e2 / event
                    :name (s7e2n / name :op1 "DSE"))
                :temporal (s7z2 / 至
                    :op1 (s7d3 / date-entity :year 1984)
                    :op2 (s7d4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7q3 / 所有)
                :topic (s7s3 / 英文)
                :mod (s7e3 / event
                    :name (s7e3n / name :op1 "DSE"))
                :temporal (s7z3 / 至
                    :op1 (s7d5 / date-entity :year 2012)
                    :op2 (s7d6 / date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7t / 初
            :part-of (s7d / date-entity :month 4))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7r
        :ARG1 (s7sj / 试题
            :quant (s7dl / 大量)
            :mod (s7mn / 模拟))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / company
        :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :quant 1
                :unit (s8u / 件)
                :mod (s8h / 坏))
            :polarity -
            :frequency (s8ys / 有时)
            :quote s8b
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8p / 人
                :quant 1
                :unit (s8u2 / 个))
            :ARG2 (s8and / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8p
                    :ARG1 (s8l / 力
                        :quant (s8q / 所有)
                        :possessor (s8h2 / person :refer-person 3rd :refer-number singular))
                    :quote s8b
                    :aspect performance)
                :op2 (s8bf / 爆发-01
                    :ARG0 s8p
                    :ARG1 (s8x / 小宇宙
                        :possessor (s8h3 / person :refer-person 3rd :refer-number singular))
                    :quote s8b
                    :aspect performance))
            :mod (s8z / 只)
            :mod (s8c / 才)
            :quote s8b
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1k)
               (s1k :overlap s1d)
               (document-creation-time :before s1v)
               (document-creation-time :before s1z)
               (document-creation-time :before s2b)
               (s2f :before s2r)
               (s2r :before s2r2)
               (s2r2 :before s2l)
               (s2l :before s2d)
               (document-creation-time :before s3z)
               (s3z :overlap s3j)
               (document-creation-time :before s4b)
               (document-creation-time :before s4b2)
               (document-creation-time :before s5r)
               (s5r :after s5g)
               (s5g :after s5j)
               (s5j :after s5k)
               (document-creation-time :before s6l)
               (document-creation-time :before s6c)
               (document-creation-time :before s7c)
               (s7c :overlap s7z)
               (document-creation-time :before s8b))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (s1z :full-affirmative s1m)
            (s1z :full-affirmative s1u)
            (s1z :full-affirmative s1r)
            (s1z :unspecified s1ru)
            (author :full-affirmative s1c)
            (author :full-affirmative s2b)
            (s2b :full-affirmative s2f)
            (s2b :partial-negative s2r)
            (s2b :full-affirmative s2x)
            (s2b :full-affirmative s2r2)
            (s2b :full-negative s2g)
            (s2b :full-affirmative s2l)
            (s2b :full-affirmative s2p)
            (s2b :full-affirmative s2d)
            (s2d :unspecified s2q)
            (s2d :unspecified s2z2)
            (s2b :full-affirmative s2ru)
            (author :full-affirmative s3z)
            (s3z :full-affirmative s3i)
            (s3z :full-affirmative s3p)
            (s3z :full-affirmative s3r)
            (s3z :full-affirmative s3du)
            (s3z :full-negative s3x)
            (s3z :full-negative s3x2)
            (s3z :full-affirmative s3p2)
            (s3z :full-negative s3tu)
            (author :full-affirmative s3j)
            (author :full-affirmative s4b)
            (s4b :full-affirmative s4g)
            (s4b :full-affirmative s4w)
            (s4b :full-affirmative s4bj)
            (s4b :full-affirmative s4tw)
            (author :full-affirmative s4t)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4b2)
            (s4b2 :full-affirmative s4hw)
            (s4b2 :full-affirmative s4ex)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5g)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5e)
            (author :full-affirmative s5k)
            (author :full-negative s6l)
            (author :full-affirmative s6z)
            (s6l :unspecified s6h2)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (s8b :full-affirmative s8i)
            (s8b :full-affirmative s8t)
            (s8b :full-affirmative s8f)
            (s8b :full-affirmative s8bf))
    :coref ((s1p :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a1)
            (s4a1 :same-entity s4a2)
            (s4a2 :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7r)
            (s7r :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1e2 :same-entity s2e)
            (s2e :same-entity s3e)
            (s3e :same-entity s7e1)
            (s4c1 :same-entity s2c2)
            (s2u :same-entity s4c2)
            (s6w :same-entity s6w2)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and-91
    :op1 (s1x / 开考-01
        :ARG1 (s1x2 / 考试
            :name (s1n / name
                :op1 "香港"
                :op2 "中学"
                :op3 "文凭"
                :op4 "考试"
                :op5 "（DSE）"))
        :temporal (s1x22 / 今日
            :time (s1d / date-entity
                :month 4
                :day 21))
        :aspect performance)
    :op2 (s1x3 / 访问-01
        :ARG0 (s1n3 / newspaper
            :name (s1n4 / name
                :op1 "维基"
                :op2 "新闻"))
        :ARG1 (s1x6 / 人
            :ARG0-of (s1x7 / 参加-01
                :ARG1 s1x2
                :frequency 2
                :aspect performance)
            :mod (s1x12 / 维基人)
            :quant (s1x4 / 一)
            :unit (s1x5 / 位))
        :aspect performance)
    :op3 (s1x24 / 直言-01
        :ARG0 (s1x25 / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :op1 (s1x8 / 重考-01
                :ARG1 (s1t / test
                    :name (s1n2 / name
                        :op1 "DSE"))
                :cause-of (s1x9 / 压力
                    :degree (s1x10 / 大)
                    :affectee (s1x21 / 其
                        :refer-person 3rd
                        :refer-number singular))
                :aspect habitual)
            :op2 (s1x11 / 坚定-01
                :ARG1 (s1x13 / 目标
                    :temporal (s1x14 / 推移-01
                        :ARG1 (s1x15 / 时间)
                        :aspect process)
                    :mod (s1x17 / 考入-01
                        :ARG1 (s1u / university
                            :name (s1n5 / name
                                :op1 "香港"
                                :op2 "中文"
                                :op3 "大学"))
                        :aspect state)
                    :possessor s1x21)
                :aspect state
                :mod (s1x16 / 只)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / 表示-01
    :ARG0 (s2p / person
        :name (s2n / name
            :op1 "阿耀")
        :mod (s2a / 化名))
    :ARG1 (s2a2 / and
        :op1 (s2x2 / 发挥-01
            :ARG0 s2p
            :manner (s2x5 / 失常)
            :aspect performance
            :place (s2t2 / test
                :name (s2n4 / name
                    :op1 "DSE")
                :temporal (s2x20 / 去年)
                :part-of (s2x3 / 科
                    :quant 1)))
        :op2 (s2x6 / 入读-01
            :op1 (s2h / have-cause-91)
            :ARG0 s2p
            :ARG2 (s2u / university
                :name (s2n5 / name
                    :op1 "中大"))
            :aspect performance
            :mod (s2x11 / 无法))
        :op3 (s2x21 / 入读-01
            :ARG1 (s2x7 / 专业
                :ARG1-of (s2x8 / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :degree (s2f / full-affirmative)
                    :aspect state)
                :part (s2u2 / university
                    :name (s2n6 / name
                        :op1 "城大"))
                :unit (s2x22 / 个)
                :quant (s2x23 / 一))
            :mod (s2x18 / 只能)
            :aspect performance)
        :op4 (s2x12 / 痛苦-01
            :ARG0 s2p
            :ARG1 (s2x9 / 此)
            :degree (s2x13 / 十分)
            :aspect state)
        :op5 (s2x14 / 退学-01
            :ARG0 s2p
            :temporal (s2x15 / 后
                :op1 (s2x16 / 入学-01
                    :ARG0 s2p
                    :temporal (s2x10 / 月
                        :quant 1
                        :unit (s2x17 / 个))
                    :aspect performance))
            :purpose (s2x19 / 重考-01
                :ARG1 (s2x4 / DSE)
                :aspect process)
            :aspect performance
            :temporal (s2x24 / 最后)
            :mod (s2x25 / 下定决心)))
    :ARG2 (s2n2 / newspaper
        :name (s2n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b2 / but-91
        :ARG1 (s3x16 / 直言-01
            :ARG0 (s3p / person
                :name (s3n / name
                    :op1 "阿耀"))
            :ARG1 (s3i2 / identity-91
                :ARG1 (s3x20 / 这
                    :refer-number singular)
                :ARG2 (s3x21 / 决定
                    :quant (s3x23 / 一)
                    :unit (s3x24 / 个)
                    :cause-of (s3x17 / 痛苦-01)))
            :aspect performance)
        :ARG2 (s3x18 / 痛苦-01
            :ARG0 (s3x19 / 他
                :refer-person 3rd
                :refer-number singular)
            :cause (s3x22 / 读-01
                :ARG1 (s3x25 / 专业
                    :ARG1-of (s3x26 / 喜欢-01
                        :polarity -
                        :aspect state))
                :place (s3x27 / 学校
                    :ARG1-of (s3x28 / 喜欢-01
                        :polarity -
                        :aspect state))
                :aspect state)
            :aspect state
            :degree (s3x9 / 更)))
    :op2 (s3x / 加入-01
        :ARG0 s3x19
        :ARG1 (s3x3 / 队伍
            :mod (s3x4 / 考生
                :mod (s3d / DSE)))
        :ARG0-of (s3x2 / 重新-01)
        :aspect performance
        :temporal (s3m / month
            :time (s3x6 / 十月)
            :mod (s3x5 / 暑气
                :ARG1-of (s3x8 / 退-01
                    :aspect performance)))))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 表示-01
        :ARG0 (s4p / person
            :name (s4n3 / name
                :op1 "阿耀"))
        :ARG1 (s4x22 / 给-01
            :ARG0 (s4a3 / and
                :op1 (s4x28 / 同学
                    :place (s4u2 / university
                        :name (s4n2 / name
                            :op1 "城大")))
                :op2 (s4x27 / 朋友
                    :place (s4u / university
                        :name (s4n / name
                            :op1 "中大"))))
            :ARG1 (s4a2 / and
                :op1 (s4x25 / 鼓励
                    :mod (s4x26 / 莫大))
                :op2 (s4x24 / 支持))
            :ARG2 (s4x23 / 他
                :refer-number singular
                :refer-person 3rd))
        :topic (s4x2 / 原因
            :mod (s4x3 / 坚持)
            :ARG1-of (s4x4 / 提到-01
                :aspect performance))
        :aspect performance)
    :ARG2 (s4x5 / 感到-01
        :ARG0 (s4x6 / 中学老师
            :quant "一些")
        :ARG1 (s4a / and
            :op1 (s4x7 / 错愕)
            :op2 (s4x8 / 不解))
        :temporal (s4x9 / 听闻-01
            :ARG1 (s4x10 / 事
                :quant (s4x11 / 此
                    :refer-number singular))
            :aspect performance)
        :aspect performance
        :topic-of (s4x12 / 表示-01
            :ARG0 (s4x13 / 阿耀)
            :ARG1 (s4q / quote
                :content (s4x14 / 好玩-01
                    :ARG0 (s4x15 / 人生
                        :ARG1-of (s4i2 / identity-91
                            :ARG2 (s4x16 / 游戏
                                :quant (s4x17 / 这)
                                :unit (s4x18 / 场))))
                    :aspect performance
                    :condition (s4x19 / 大起大落)))
            :aspect performance)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / consecutive
        :op1 (s5x / 染疫-00
            :ARG0 (s5i2 / individual-person
                :name (s5n / name
                    :op1 "阿耀"))
            :year (s5x2 / 2022
                :part-of (s5x3 / 年底))
            :aspect performance)
        :op2 (s5x7 / 渡过-01
            :ARG1 (s5f / festival
                :name (s5n2 / name
                    :op1 "圣诞"))
            :place (s5g / government-organization
                :name (s5n3 / name
                    :op1 "竹篙湾"
                    :op2 "检疫"
                    :op3 "中心"))
            :aspect performance)
        :temporal (s5x4 / 震荡-01
            :ARG0 (s5x6 / 疫情
                :mod (s5c2 / covid-19))
            :mod (s5x5 / 反复)
            :aspect performance)
        :mod (s5x8 / 不得不))
    :op2 (s5a2 / and
        :op1 (s5h / have-condition-91
            :op1 (s5x9 / 温书-00
                :ARG1-of (s5x12 / 坚持-01
                    :mod (s5x13 / 仍然)
                    :aspect state)
                :aspect performance)
            :op2 (s5h2 / have-91
                :ARG2 (s5p / product
                    :name (s5n5 / name
                        :op1 "连花清瘟"
                        :op2 "胶囊"))
                :mod (s5x14 / 只)))
        :op2 (s5x10 / 康复-01
            :temporal (s5x11 / 前
                :op1 (s5f2 / festival
                    :name (s5n4 / name
                        :op1 "元旦")))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 落下-01
        :ARG0 (s6x6 / 他
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6x7 / 编者
                :mod (s6x8 / 维基百科)))
        :ARG1 (s6w2 / 工作
            :mod (s6w3 / 维基百科))
        :degree (s6x2 / 一点)
        :aspect performance)
    :op2 (s6x3 / 完成-01
        :ARG0 s6x6
        :ARG1 (s6g / 计划
            :mod (s6g2 / 目标)
            :topic (s6t / 专题
                :mod (s6c / country
                    :name (s6n / name
                        :op1 "美国"))))
        :manner (s6x4 / 成功)
        :aspect performance)
    :temporal (s6t2 / 同时)
    :purpose (s6x5 / 缓解-01
        :ARG1 (s6y / 压力)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :ARG1 (s7x / 完成-01
        :ARG0 (s7p / person
            :name (s7n / name
                :op1 "阿耀"))
        :ARG1 (s7a2 / and
            :op1 (s7x2 / 分卷
                :ARG1 (s7d3 / date-interval)
                :mod (s7x3 / 数学)
                :mod (s7x4 / DSE)
                :mod (s7x9 / 至-01
                    :ARG1 (s7x10 / 2022年)
                    :ARG2 (s7x16 / 1980年)
                    :quant (s7x17 / 所有)))
            :op2 (s7x5 / 分卷
                :mod (s7d / DSE)
                :mod (s7x6 / 化学)
                :mod (s7x18 / 至-01
                    :ARG1 (s7x19 / 2022年)
                    :ARG2 1984
                    :quant (s7x20 / 所有)))
            :op3 (s7x7 / 分卷
                :mod (s7d2 / DSE)
                :mod (s7x8 / 英文)
                :mod (s7x21 / 至-01
                    :ARG1 (s7x22 / 2022年)
                    :ARG2 (s7x23 / 2012))))
        :aspect performance)
    :ARG2 (s7x12 / 做-01
        :ARG0 s7p
        :ARG1 (s7x13 / 试题
            :mod (s7x14 / 模拟)
            :quant (s7x15 / 大量)))
    :temporal (s7m / month
        :part (s7x11 / 初)
        :quant 4))

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :quote (s8i3 / identity-91
        :ARG1 (s8x18 / 压力)
        :ARG2 (s8x15 / 坏事
            :unit (s8x16 / 件)
            :quant (s8x17 / 一))
        :cause (s8h / have-condition-91
            :ARG1 (s8x2 / 推动-01
                :ARG0 (s8x3 / 压力)
                :ARG1 (s8x4 / 人
                    :quant (s8x5 / 一)
                    :unit (s8x6 / 个))
                :ARG2 (s8a / and
                    :op1 (s8x7 / 发挥-01
                        :ARG1 (s8x8 / 力
                            :mod (s8x9 / 所有)
                            :possessor-of (s8x10 / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8x11 / 爆发-01
                        :ARG0 (s8x12 / 小宇宙
                            :possessor-of (s8s / s8x16))
                        :aspect performance))
                :aspect process)
            :ARG2 (s8x13 / 压力))
        :temporal (s8x14 / 有时)
        :aspect state
        :degree downtoner)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1x11)
        (document-creation-time :before s1x)
        (present-reference :depends-on s1x17)
        (s2x14 :before s2x16)
        (s2x14 :after s2x19)
        (s2x6 :after s2x12)
        (s2x12 :after s2x14)
        (document-creation-time :before s2x)
        (s2x :before s2x2)
        (document-creation-time :overlap s3x18)
        (document-creation-time :depends-on s3x16)
        (document-creation-time :overlap s3x28)
        (document-creation-time :before s3x)
        (document-creation-time :depends-on s3x8)
        (document-creation-time :depends-on s4x14)
        (s3x16 :depends-on s4x4)
        (s4x4 :depends-on s4x)
        (s4x :before s4x22)
        (s4x22 :overlap s4x5)
        (s4x5 :after s4x12)
        (document-creation-time :overlap s5x2)
        (document-creation-time :overlap s5x)
        (s5x :after s5x3)
        (s5x3 :depends-on s5x6)
        (s5x3 :after s5x8)
        (s5x3 :depends-on s6t2)
        (s6t2 :depends-on s6x)
        (s6t2 :depends-on s6x3)
        (s5x8 :after s7x)
        (s7x :overlap s7x12)
        (s2x :depends-on s8x))
    :modal ((root :modal author)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x14)
        (author :full-affirmative s1x17)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x11)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :partial-negative s2x2)
        (author :full-negative s2x6)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x12)
        (author :full-affirmative s2x16)
        (author :full-affirmative s2x19)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x12)
        (root :modal author)
        (author :full-affirmative s3x16)
        (author :full-affirmative s3x18)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x26)
        (author :full-affirmative s3x28)
        (author :full-affirmative s3x22)
        (author :full-negative s3x8)
        (author :full-negative s3x8)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x9)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x8)
        (root :modal author)
        (author :full-negative s6x)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x5)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x12)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8p)
        (author :full-negative s8i3)
        (author :full-negative s8p)
        (s8p :full-affirmative s8x))
    :coref ((s1x6 :same-entity s1x25)
        (s1x6 :same-entity s2p)
        (s1x6 :same-entity s6x6)
        (s8x4 :same-entity s8x10)))

### Differences between run 1 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (31 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 1; 考生 :unit 位 ... (44 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; and :op2 入读-01 ... (40 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 化名; identity-91 :aspect state; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 发挥-01; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 科; 发挥-01 :place 中; 中 ... (61 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他 ... (18 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 决定 :quant 1; 痛苦-01 :ARG0 决定; identity-91 :quote 直言-01; identity-91 :aspect state ... (29 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; 同学 :place university; university; university :name name; 朋友 :place university; university; university :name name; 给-01 :ARG1 and; and :op1 鼓励 ... (35 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 许多; 人 :example and; have-rel-role-91 :ARG3 同学; have-rel-role-91; have-rel-role-91 :ARG2 individual-person ... (78 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01 ... (28 more)
  you have, the gold does not: 染疫-00 :place 下; 下; 下 :op1 疫情; 疫情 :mod COVID-19; COVID-19; 疫情 :mod 反复; 疫情 :mod 震荡; 震荡; 染疫-00 :temporal 底; 底; date-entity :part 底; date-entity; date-entity :year 2022; 渡过-01 :ARG0 individual-person ... (34 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 完成-01 :ARG0 他; 专题 :mod country; 完成-01 :manner 成功 ... (2 more)
  you have, the gold does not: 落下-01 :ARG0 工作; 工作 :place company; company; company :name name; name :op1 "维基百科"; 工作 :possessor person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG0 person; 作为-02; 作为-02 :ARG1 编者; 编者 :mod company; 作为-02 :aspect state ... (12 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年 ... (26 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :topic 数学; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal value-interval; value-interval; value-interval :op1 date-entity ... (47 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (14 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :polarity -; identity-91 :frequency 有时 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :full-affirmative 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)) ... (38 more)
  you have, the gold does not: (document-creation-time :overlap 今日(s1)); (今日(s1) :overlap 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (author :full-affirmative 开考-00(s1)); (直言-01(s1) :full-affirmative have-mod-91(s1)); (直言-01(s1) :full-affirmative 重考-00(s1)); (直言-01(s1) :full-affirmative 坚定-01(s1)); (直言-01(s1) :neutral-affirmative 考入-01(s1)); (document-creation-time :before 发挥-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 感到-01(s2)); (感到-01(s2) :after 下定-01(s2)); (表示-01(s2) :full-affirmative 发挥-01(s2)); (表示-01(s2) :full-affirmative 希望-01(s2)); (表示-01(s2) :partial-negative 入读-01(s2)); (表示-01(s2) :full-affirmative 入读-01(s2)); (表示-01(s2) :full-negative 感兴趣-01(s2)); (表示-01(s2) :full-affirmative 感到-01(s2)); (表示-01(s2) :full-affirmative 痛苦-01(s2)); (表示-01(s2) :full-affirmative 下定-01(s2)); (下定-01(s2) :unspecified 退学-01(s2)); (下定-01(s2) :unspecified 重考-00(s2)); (表示-01(s2) :full-affirmative 入学-01(s2)); (考生(s1) :same-entity individual-person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (event(s1) :same-entity event(s2)) ... (56 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG0 newspaper; newspaper; newspaper :name name ... (36 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG0 company; company; company :name name; 访问-01 :ARG1 and ... (56 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; person :mod 化名; 表示-01 :ARG1 and; and :op1 发挥-01; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; and :op2 入读-01; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university ... (34 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 化名; 表示-01 :ARG2 company; company; company :name name; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 发挥-01; person :refer-person 3rd; person :refer-number singular ... (77 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 痛苦-01 :cause 决定 ... (22 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 1; 决定-01 :unit 个 ... (47 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; university; university :name name; and :op2 朋友; 朋友 :place university; university; university :name name; and :op1 鼓励 ... (40 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 许多; identity-91 :ARG1 人; identity-91 :ARG2 or; or; or :op1 同学 ... (78 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01 ... (27 more)
  you have, the gold does not: 染疫-00 :temporal 底; 底; date-entity :part 底; date-entity; date-entity :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG0 疫情; 疫情 :topic disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :manner 反复; 震荡-00 :aspect process ... (43 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (6 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG0 person; 作为-02; 作为-02 :ARG1 编者; 编者 :mod cultural-artifact; cultural-artifact; cultural-artifact :name name; name :op1 "维基百科"; 作为-02 :aspect state ... (22 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年 ... (26 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :topic 数学; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal 至; 至; 至 :op1 date-entity ... (47 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; 表示-01 :ARG2 newspaper; newspaper; newspaper :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01 ... (16 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG2 company; company; company :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏 ... (25 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :full-affirmative 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)) ... (41 more)
  you have, the gold does not: (document-creation-time :overlap 开考-00(s1)); (开考-00(s1) :overlap date-entity(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (author :full-affirmative 开考-00(s1)); (直言-01(s1) :full-affirmative have-mod-91(s1)); (直言-01(s1) :full-affirmative 坚定-01(s1)); (直言-01(s1) :full-affirmative 重考-00(s1)); (直言-01(s1) :unspecified 考入-01(s1)); (发挥-01(s2) :before 入读-01(s2)); (入读-01(s2) :before 入读-01(s2)); (入读-01(s2) :before 感到-01(s2)); (感到-01(s2) :before 下定-01(s2)); (表示-01(s2) :full-affirmative 发挥-01(s2)); (表示-01(s2) :partial-negative 入读-01(s2)); (表示-01(s2) :full-affirmative 希望-01(s2)); (表示-01(s2) :full-affirmative 入读-01(s2)); (表示-01(s2) :full-negative 感兴趣-01(s2)); (表示-01(s2) :full-affirmative 感到-01(s2)); (表示-01(s2) :full-affirmative 痛苦-01(s2)); (表示-01(s2) :full-affirmative 下定-01(s2)); (下定-01(s2) :unspecified 退学-01(s2)); (下定-01(s2) :unspecified 重考-00(s2)); (表示-01(s2) :full-affirmative 入学-01(s2)); (考生(s1) :same-entity individual-person(s2)); (company(s1) :same-entity company(s2)); (event(s1) :same-entity event(s2)); (document-creation-time :before 直言-01(s3)) ... (53 more)

In the lists of differences, relations are written with concepts in place of variables: `parent :role child`; a concept alone is a node.

## Tools

You have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated by them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets (senses and numbered roles) of a lemma; language is "zh".

## How to work

1. Go through the differences and summarize the annotator's errors: which mistakes it makes in both runs and in several documents, which are one-off, and, if there are notes, which come from a point of the notes that is wrong or misleading.
2. Call `search_guidelines` for the points you found, one search per point, and `propbank_lookup` where a point is about a sense or its roles. Do this before you write: do not skip this step.
3. Decide what to change in the notes as they stand: what to **modify** (a point that is wrong, unclear or too narrow), what to **add** (a point that is missing), what to **delete** (a point that the gold contradicts, that repeats the specification or another point, or that did not help).

- The notes are a list of bullet points: every line starts with `- ` and makes one point.
- Decide for yourself, point by point, whether a point is best written as a general rule or as a recorded case (particular words or a construction with the correct annotation): whichever will help most on other documents.
- The notes are never rewritten as a whole: whatever your edits do not touch stays exactly as it is. Make the edits the errors call for, each for an error you found.
- The notes come after the specification; do not repeat what the specification already says.
- The annotator reads the notes in full before every annotation. Notes that grow too long may become hard to follow.

## Your answer

First a section `## Errors`: the errors you found, one bullet each. Then a section `## Edits` holding one JSON list in a ```json block and nothing after it. Each edit is an object:

- `{"op": "modify", "old": "<a whole line of the notes, copied exactly>", "new": "- <the line as it should read>", "why": "<one line, like a commit message>"}`
- `{"op": "add", "new": "- <the new line>", "why": "..."}`
- `{"op": "delete", "old": "<a whole line of the notes, copied exactly>", "why": "..."}`

An edit whose `old` is not exactly one line of the notes is not applied. An empty list is a valid answer.
