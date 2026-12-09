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
- Prices: 定价 X 美元 / 价格 为 X on a product → `(product … :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant X :unit (美元))))`, not a separate 定价 clause or identity-91 with 价格. 苹果 推出 装置 X ， 定价 3,499 美元 → one 推出-01 graph.
- A coin or stamp named by its value: 3 美元 金币 → `(金币 :quant 3 :unit (美元))`; 3 美分 邮票 → `(邮票 :quant 3 :unit (美分))`. Never `:mod (monetary-quantity …)`.
- Government bodies are named entities even when written as common nouns: 国会 → `(government-organization :name (name :op1 "国会"))`; 联邦 国会 → `"联邦" "国会"`; 中国 政府 → `(government-organization :name (name :op1 "政府") :mod (country :name (name :op1 "中国")))`.
- 维基 新闻 → `(newspaper :name (name :op1 "维基" :op2 "新闻"))`, never company or organization. Holidays 圣诞, 元旦 → `(festival :name …)`.
- A generic head right after a product name is part of the name: Mac 电脑 → `(product :name (name :op1 "Mac" :op2 "电脑"))`; M2 处理器 → `"M2" "处理器"`.
- 在 + event or meeting + 上/中 (在 活动 上, 在 开发商 大会 上) → `:place (活动)` directly, with no 上 node. Keep `(上 :op1 X)` for physical places.
- Part of an object 有 Y: 硬币 周围 有 花环 / 头盔 的 正面 有 荧幕 → `(have-91 :ARG1 (硬币) :ARG2 (花环) :place (周围))`, not exist-91 with the part as ARG1. 这种 硬币 存在 多种 版本 → `(have-91 :ARG1 硬币 :ARG2 版本)`.
- In wiki and news descriptions of an object, a custom or a current fact (coin design, device features, regional customs, rarity), the gold anchors the state as `(present-reference :overlap X)`, not `(document-creation-time :overlap X)`.
- Light appositions take `:mod`: 阿耀 （ 化名 ） → `(… :mod (化名))`; 考生 兼 维基人 → `(考生 :mod (维基人))`. The single token 首款 → `:mod (首款)`, not an ordinal.

## Edits so far (most recent last)

- applied add: Both runs added an and-clause for 定价 and used identity-91 for 价格 为; gold used have-value-91 in doc 2, s1 and s6
- applied add: Run 2 wrapped coin values in monetary-quantity; gold put quant and unit on the noun
- applied add: Both runs wrote plain 国会/政府; gold made them government-organization with a name in doc 1 and doc 3
- applied add: Runs wrote company or organization for Wikinews; gold used newspaper
- applied add: Runs split off 电脑/处理器 as a head with the product as :mod
- applied add: Gold wrote :place 活动 and :place 大会 directly in doc 2, s2 and s9
- applied add: Gold used have-91/有-03 with the object as ARG1 in doc 1 (s2, s10) and doc 2 (s3)
- applied add: Gold used present-reference repeatedly in docs 1, 2 and 3; both runs used the document creation time
- applied add: Runs used identity-91 for 化名/兼 and an ordinal for 首款; gold used :mod

The practice material is given to you in 11 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 5 (zh-t0013)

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
(s1b / 发生-01
    :ARG0 (s1d / 地震
        :mod (s1e / 逆冲))
    :place (s1j / 近海
        :op1 (s1x / county
            :name (s1n / name :op1 "花莲" :op2 "县")
            :place (s1c / country
                :name (s1n3 / name :op1 "台湾"))))
    :temporal (s1t / date-entity :year 2024 :month 4 :day 3
        :dayperiod (s1u / 上午)
        :time (s1h / h7m58s9))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2a / 资料
        :mod (s2b / 观测-01
            :ARG0 (s2c / government-organization
                :name (s2d / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2e / and
        :op1 (s2f / 位于-01
            :ARG0 (s2g / 震中)
            :ARG1 (s2h / and
                :op1 (s2i / 北纬 :quant 23.77 :unit (s2j / 度))
                :op2 (s2k / 东经 :quant 121.66 :unit (s2l / 度)))
            :aspect state)
        :op2 (s2m / 达到-01
            :ARG0 (s2n / 震级
                :mod (s2n2 / 里氏)
                :possessor (s2o / thing :refer-person 3rd :refer-number singular))
            :ARG1 (s2p / 级 :quant 7.2
                :mod (s2q / ML))
            :aspect state)
        :op3 (s2r / identity-91
            :ARG1 (s2s / 深度
                :mod (s2t / 震源))
            :ARG2 (s2u / distance-quantity :quant 15.5 :unit (s2v / 千米))
            :aspect state)
        :op4 (s2w / 观测-01
            :ARG1 (s2y / and
                :op1 (s2z / 烈度 :quant 6
                    :mod (s2z1 / 强)
                    :ARG1-of (s2z2 / have-degree-91 :ARG2 (s2z3 / 大) :ARG3 (s2z4 / 最)))
                :op2 (s2z5 / 烈度 :quant 8
                    :source (s2z6 / 表
                        :topic (s2z7 / 烈度))))
            :place (s2z8 / village
                :name (s2z9 / name :op1 "花莲" :op2 "县" :op3 "秀林" :op4 "乡" :op5 "和平" :op6 "村"))
            :mod (s2z10 / 并)
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x / and
    :op1 (s3a / 发布-01
        :ARG1 (s3b / 警报 :quant 2 :unit (s3c / 则)
            :mod (s3d / 级
                :mod (s3e / 国家)))
        :place (s3f / 台
            :mod (s3g / 全))
        :temporal (s3h / 期间
            :op1 (s3i / 地震))
        :mod (s3j / 共)
        :aspect performance)
    :op2 (s3k / identity-91
        :ARG1 s3b
        :ARG2 (s3l / and
            :op1 (s3m / date-entity
                :dayperiod (s3n / 上午)
                :time (s3o / h7m58s18))
            :op2 (s3p / date-entity
                :time (s3q / s24)))
        :mod (s3r / 分别)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4x / and
    :op1 (s4a / 造成-01
        :ARG0 (s4b / 地震
            :mod (s4c / 此))
        :ARG1 (s4d / and
            :op1 (s4e / 罹难-01
                :ARG0 (s4f / 人 :quant 17)
                :aspect performance)
            :op2 (s4g / 受伤-01
                :ARG0 (s4h / 人 :quant 1155)
                :aspect performance)
            :op3 (s4i / 留置-01
                :ARG1 (s4j / 人 :quant 37)
                :aspect performance)
            :op4 (s4k / 失联-00
                :ARG0 (s4l / 人 :quant 2)
                :aspect performance))
        :place (s4m / 台
            :mod (s4n / 全))
        :temporal (s4o / 截至
            :op1 (s4p / date-entity :year 2024 :month 4 :day 13
                :time (s4q / h11m45)))
        :aspect performance)
    :op2 (s4r / or
        :op1 (s4s / 倒塌-01
            :ARG0 (s4t / 房屋 :quant (s4u / 多) :unit (s4v / 栋))
            :aspect performance)
        :op2 (s4w / 半倒-00
            :ARG0 s4t
            :aspect performance))
    :op3 (s4y / 受到-02
        :ARG0 (s4z / and
            :op1 (s4z1 / 道路 :quant (s4z2 / 许多))
            :op2 (s4z3 / 桥梁)
            :op3 (s4z4 / 流水线 :mod (s4z5 / 维生))
            :op4 (s4z6 / 学校)
            :example (s4z7 / 等))
        :ARG1 (s4z8 / 损毁-01
            :ARG1 s4z
            :extent (s4z9 / 程度 :ARG0-of (s4za / 不同-01)))
        :aspect performance)
    :op4 (s4zb / 严重-01
        :ARG0 (s4zc / 灾情
            :possessor (s4zd / 东部
                :part-of (s4ze / country
                    :name (s4zf / name :op1 "台湾"))))
        :ARG1-of (s4zg / have-degree-91 :ARG2 (s4zh / 严重) :ARG3 (s4zi / 最))
        :mod (s4zj / 又)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / and
    :op1 (s5y / implicit-predicate)
    :op2 (s5a / have-reason-91
        :ARG1 (s5b / and
            :op1 (s5c / 停驶-00
                :ARG0 (s5d / and
                    :op1 (s5e / 线 :name (s5f / name :op1 "台铁" :op2 "北回线"))
                    :op2 (s5g / 高铁)
                    :op3 (s5h / 系统 :mod (s5i / 捷运) :mod (s5j / 各)))
                :manner (s5k / 全面)
                :temporal (s5l / 一度)
                :aspect performance)
            :op2 (s5m / 启动-01
                :ARG0 (s5n / 业者 :mod (s5o / 客运) :quant (s5p / 多) :unit (s5q / 家))
                :ARG1 (s5r / 接驳 :mod (s5s / 临时)
                    :purpose (s5t / 疏运-00
                        :ARG1 (s5u / 人潮 :mod (s5v / 通勤))))
                :temporal (s5w / 后续)
                :aspect performance))
        :ARG2 (s5z / 适逢-01
            :ARG0 (s5za / 发生-01
                :ARG0 (s5zb / 地震)
                :aspect performance)
            :ARG1 (s5zc / 时段 :mod (s5zd / 高峰) :mod (s5ze / 通勤))
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6x / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6b / road :name (s6c / name :op1 "中横公路"))
        :op2 (s6d / road :name (s6e / name :op1 "苏花公路"))
        :op3 (s6f / road :name (s6g / name :op1 "苏花改")))
    :reason (s6h / 影响-01
        :ARG0 (s6i / 地震)
        :ARG1 s6a
        :aspect performance)
    :mod (s6j / 均)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7x / and
    :op1 (s7a / 发生-01
        :ARG0 (s7b / 地震 :quant 7 :unit (s7c / 次)
            :mod (s7d / 规模
                :ARG0-of (s7e / 达-01
                    :ARG1 (s7f / 以上 :op1 7.0)
                    :aspect state)))
        :ARG1 (s7g / country-region :name (s7h / name :op1 "台湾"))
        :temporal (s7i / 间
            :op1 (s7j / temporal-quantity :quant 50 :unit (s7k / 年)
                :mod (s7l / 过去)))
        :mod (s7m / 共)
        :aspect performance)
    :op2 (s7n / identity-91
        :ARG1 (s7o / 地震 :quant 1 :unit (s7p / 次)
            :mod (s7q / 最近)
            :mod (s7r / 震级 :mod (s7s / 以上 :op1 7.0)))
        :ARG2 (s7t / earthquake
            :name (s7u / name :op1 "恒春" :op2 "地震")
            :temporal (s7v / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8x / 争议)

# ::snt 9
# sentence level graph:
(s9x / and
    :op1 (s9a / 贴-01
        :ARG0 (s9b / individual-person
            :name (s9c / name :op1 "傅崐萁")
            :ARG1-of (s9d / identity-91
                :ARG2 (s9e / 委员 :mod (s9f / 立法)
                    :place (s9g / county :name (s9h / name :op1 "花莲" :op2 "县"))
                    :mod (s9i / political-party :name (s9j / name :op1 "中国" :op2 "国民党")))))
        :ARG1 (s9k / 状况 :mod (s9l / 灾情) :possessor (s9m / 自家))
        :ARG2 (s9n / 上
            :op1 (s9o / cultural-artifact :name (s9p / name :op1 "Facebook")))
        :temporal (s9q / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9r / 散落-01
        :ARG0 (s9s / 物品 :place (s9t / 屋中))
        :ARG1 (s9u / 一地)
        :aspect performance)
    :op3 (s9v / 外宿-00
        :ARG0 (s9w / and
            :op1 (s9y / person :refer-person 3rd :refer-number singular)
            :op2 (s9z / individual-person
                :name (s9za / name :op1 "徐榛蔚")
                :ARG1-of (s9zb / have-rel-role-91 :ARG2 s9y :ARG3 (s9zc / 妻子))
                :ARG1-of (s9zd / have-org-role-91 :ARG2 (s9ze / county :name (s9zf / name :op1 "花莲" :op2 "县")) :ARG3 (s9zg / 县长))))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10x / consecutive
    :op1 (s10a / 批评-01
        :ARG0 (s10b / 网友 :quant (s10c / 大批))
        :ARG1 (s10d / 视频
            :ARG1-of (s10e / 发布-01 :aspect performance))
        :ARG2 (s10f / and
            :op1 (s10g / 收-01
                :ARG1 (s10h / 礼)
                :extent (s10i / 手软)
                :aspect state)
            :op2 (s10j / identity-91
                :ARG1 (s10k / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s10l / 民脂民膏)
                :mod (s10m / 都)
                :aspect state)
            :example (s10n / 等))
        :aspect performance)
    :op2 (s10o / 移除-00
        :ARG0 (s10p / individual-person :name (s10q / name :op1 "傅崐萁"))
        :ARG1 s10d
        :temporal (s10r / 随后)
        :aspect performance)
    :op3 (s10s / 接受-01
        :ARG0 s10p
        :ARG1 (s10t / 访问-01
            :ARG0 (s10u / 媒体)
            :aspect performance)
        :temporal (s10v / date-entity :day 6)
        :aspect performance)
    :op4 (s10w / 表示-01
        :ARG0 s10p
        :ARG1 (s10x1 / and
            :op1 (s10y / 要-01
                :ARG0 (s10z / person :refer-person 1st :refer-number plural)
                :ARG1 (s10z1 / 惜福-00 :ARG0 s10z :quote s10w :aspect performance)
                :temporal (s10z2 / 自古以来)
                :quote s10w
                :aspect state)
            :op2 (s10z3 / 息灾-00 :ARG0 s10z :quote s10w :aspect performance)
            :op3 (s10z4 / 祸延-00
                :ARG0 (s10z5 / 造-01 :ARG1 (s10z6 / 口业 :mod (s10z7 / 任何)) :quote s10w :aspect performance)
                :ARG1 (s10z8 / 子孙)
                :quote s10w
                :aspect performance))
        :temporal (s10z9 / date-entity :day 6)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11a / 议员 :quant 28 :unit (s11b / 位)
        :ARG2-of (s11c / include-91
            :ARG1 (s11d / and
                :op1 (s11e / individual-person
                    :name (s11f / name :op1 "张维倩")
                    :ARG1-of (s11g / have-org-role-91
                        :ARG2 (s11h / 党团
                            :part-of (s11i / political-party :name (s11j / name :op1 "民主" :op2 "进步" :op3 "党"))
                            :place (s11k / 议会 :place (s11l / city :name (s11m / name :op1 "新北市"))))
                        :ARG3 (s11n / 总召)))
                :op2 (s11o / 等))))
    :ARG1 (s11p / 捐-01
        :ARG0 (s11q / 人 :mod (s11r / 每))
        :ARG1 (s11s / 薪资 :quant 2000 :unit (s11t / 元))
        :extent (s11u / monetary-quantity :quant 56000 :unit (s11v / 元))
        :mod (s11w / 共)
        :quote s11x
        :aspect performance)
    :temporal (s11y / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12a / 称-02
        :ARG0 (s12b / individual-person
            :name (s12c / name :op1 "王如意")
            :ARG1-of (s12d / have-org-role-91
                :ARG2 (s12e / 办公室 :mod (s12f / 国会)
                    :possessor (s12g / individual-person :name (s12h / name :op1 "张启楷")))
                :ARG3 (s12i / 主任)))
        :ARG1 (s12j / 离谱-01
            :ARG0 (s12k / 金额 :mod (s12l / monetary-quantity :quant 56000 :unit (s12m / 元)))
            :mod (s12n / 真的) :mod (s12o / 太)
            :quote s12a
            :aspect state)
        :manner (s12p / 进行-01
            :ARG0 s12b
            :ARG1 (s12q / 对比-01
                :ARG1 s12k
                :ARG2 (s12r / 捐-01
                    :ARG0 (s12s / 职员 :mod (s12t / 全体)
                        :place (s12u / 议会 :place (s12v / county :name (s12w / name :op1 "金门县"))))
                    :ARG1 (s12y / 所得 :mod (s12z / 薪资) :quant 1 :unit (s12za / 日))
                    :example (s12zb / 等)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :mod (s12zc / 则)
        :aspect performance)
    :op2 (s12zd / 质疑-01
        :ARG0 (s12ze / 公众)
        :ARG1 (s12zf / identity-91
            :ARG1 (s12zg / 发言 :possessor (s12zh / thing :refer-person 3rd :refer-number singular))
            :ARG2 (s12zi / 勒索-01 :mod (s12zj / 道德)))
        :temporal (s12zk / 其后)
        :aspect performance)
    :op3 (s12zl / 引用-01
        :ARG0 (s12zm / 网民)
        :ARG1 (s12zn / 言论
            :possessor (s12zo / individual-person
                :name (s12zp / name :op1 "柯文哲")
                :ARG1-of (s12zq / have-org-role-91 :ARG2 (s12zr / political-party :name (s12zs / name :op1 "台湾" :op2 "民众" :op3 "党")) :ARG3 (s12zt / 主席)))
            :temporal (s12zu / 任内 :op1 (s12zv / 台北市长)))
        :purpose (s12zw / 批评-01
            :ARG0 s12zm
            :ARG1 (s12zx / 讨厌-01
                :ARG0 s12zo
                :ARG1 (s12zy / 捐-01
                    :ARG0 (s12zz / person :refer-person 1st :refer-number singular)
                    :ARG1 (s12zz1 / 薪水 :quant 1 :unit (s12zz2 / 个月))
                    :temporal (s12zz3 / 遇到-01 :ARG1 (s12zz4 / 灾难 :example (s12zz5 / 地震)))
                    :aspect habitual)
                :ARG1-of (s12zz6 / have-degree-91 :ARG2 (s12zz7 / 讨厌) :ARG3 (s12zz8 / 最))
                :aspect state)
            :aspect performance)
        :mod (s12zz9 / 更)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 称-02
    :ARG0 (s13a / individual-person
        :name (s13b / name :op1 "张启楷")
        :mod (s13c / 本人))
    :ARG1 (s13d / and
        :op1 (s13e / identity-91
            :ARG1 (s13f / 捐-01
                :ARG0 (s13g / 人 :mod (s13h / 每个))
                :ARG1 (s13i / 多少)
                :quote s13x
                :aspect habitual)
            :ARG2 (s13j / 心意 :quant 1 :unit (s13k / 份))
            :mod (s13l / 都)
            :place (s13m / 节骨眼 :mod (s13n / 这) :topic (s13o / 救灾))
            :quote s13x
            :aspect state)
        :op2 (s13p / exist-91
            :ARG2 (s13q / 问题 :mod (s13r / 多少))
            :polarity -
            :quote s13x
            :aspect state)
        :op3 (s13s / 一心-01
            :ARG0 (s13t / 人 :mod (s13u / country-region :name (s13v / name :op1 "台湾")) :mod (s13w / 大家) :refer-number plural)
            :quote s13x
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1b)
               (document-creation-time :before s1b)
               (s1b :after s2x)
               (s2x :after s3a)
               (s3a :after s4a)
               (s4a :after s5a)
               (s5a :after s6x)
               (document-creation-time :overlap s7a)
               (document-creation-time :before s9a)
               (s9a :after s9v)
               (s9q :overlap s9a)
               (s9a :after s10a)
               (s10a :after s10o)
               (s10o :after s10s)
               (s10s :after s10w)
               (s10w :after s11x)
               (s11x :after s12a)
               (s12a :after s13x))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s2x)
            (author :full-affirmative s3a)
            (author :full-affirmative s4a)
            (author :full-affirmative s5a)
            (author :full-affirmative s6x)
            (author :full-affirmative s7a)
            (author :full-affirmative s9a)
            (author :full-affirmative s10a)
            (author :full-affirmative s10o)
            (author :full-affirmative s10w)
            (author :full-affirmative s11x)
            (author :full-affirmative s12a)
            (author :full-affirmative s12zd)
            (author :full-affirmative s13x)
            (s10p :full-affirmative s10y)
            (s11x :full-affirmative s11p)
            (s12a :full-affirmative s12j)
            (s13x :full-affirmative s13f))
    :coref ((s1d :same-event s2g)
            (s1d :same-entity s3i)
            (s3i :same-entity s4b)
            (s4b :same-entity s5zb)
            (s5zb :same-entity s6i)
            (s9b :same-entity s10p)
            (s11e :same-entity s12g)
            (s12g :same-entity s13a)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1e / 地震
        :mod (s1m / 逆冲))
    :ARG1 (s1j / 近海
        :part-of (s1c / county
            :name (s1n / name :op1 "花莲" :op2 "县")
            :place (s1t / country-region
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod (s1a / 上午)
        :time (s1h / h7m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :ARG1-of (s2o / 观测-01
            :aspect performance)
        :possessor (s2g / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2c / 震中)
            :ARG1 (s2b / and
                :op1 (s2r / 北纬
                    :quant 23.77
                    :unit (s2u / 度))
                :op2 (s2r2 / 东经
                    :quant 121.66
                    :unit (s2u2 / 度)))
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2e / 震级
                :mod (s2m / 里氏)
                :possessor (s2t / thing
                    :refer-person 3rd
                    :refer-number singular))
            :ARG1 (s2j / 级
                :quant 7.2
                :mod (s2ml / ML))
            :aspect state)
        :op3 (s2s / identity-91
            :ARG1 (s2k / 深度
                :part-of (s2y / 震源))
            :ARG2 (s2dq / distance-quantity
                :quant 15.5
                :unit (s2qq / 千米))
            :aspect state)
        :op4 (s2v / 观测-01
            :ARG0 (s2im / implicit-argument)
            :ARG1 (s2i / and
                :op1 (s2l1 / 烈度
                    :quant 6
                    :mod (s2q6 / 强)
                    :ARG1-of (s2hd / have-degree-91
                        :ARG2 (s2da / 大)
                        :ARG3 (s2zu / 最))
                    :place (s2zh / 中
                        :op1 (s2fj / 分级
                            :mod (s2dz / 地震)
                            :possessor s2g)))
                :op2 (s2l2 / 烈度
                    :quant 8
                    :unit (s2u3 / 度)
                    :place (s2zh2 / 中
                        :op1 (s2bi / 表
                            :topic (s2ld / 烈度
                                :mod (s2dz2 / 地震))
                            :mod (s2mj / 麦加利)))))
            :place (s2v2 / human-settlement
                :name (s2n3 / name :op1 "和平" :op2 "村")
                :place (s2v3 / human-settlement
                    :name (s2n4 / name :op1 "秀林" :op2 "乡")
                    :place (s2c2 / county
                        :name (s2n5 / name :op1 "花莲" :op2 "县"))))
            :mod (s2bg / 并)
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3f / 发布-01
        :ARG1 (s3j / 警报
            :quant 2
            :unit (s3u / 则)
            :mod (s3ji / 级
                :mod (s3gj / 国家)))
        :place (s3t / 台
            :mod (s3q / 全))
        :temporal (s3qj / 期间
            :op1 (s3d / 地震))
        :mod (s3g / 共)
        :aspect performance)
    :op2 (s3i / identity-91
        :ARG1 s3j
        :ARG2 (s3b / and
            :op1 (s3d1 / date-entity
                :dayperiod (s3a1 / 上午)
                :time (s3h1 / h7m58s18))
            :op2 (s3d2 / date-entity
                :time (s3h2 / h7m58s24)))
        :mod (s3fb / 分别)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4d / 地震
            :mod (s4c / 该)
            :quant 1
            :unit (s4ci / 次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01
                :ARG0 (s4r1 / 人
                    :quant 17)
                :aspect performance)
            :op2 (s4s / 受伤-01
                :ARG0 (s4r2 / 人
                    :quant 1155)
                :aspect performance)
            :op3 (s4y / 留置-01
                :ARG1 (s4r3 / 人
                    :quant 37)
                :aspect performance)
            :op4 (s4m / 失联-00
                :ARG0 (s4r4 / 人
                    :quant 2)
                :aspect state))
        :place (s4t / 台
            :mod (s4q / 全))
        :temporal (s4jz / 截至
            :op1 (s4de / date-entity
                :year 2024
                :month 4
                :day 13
                :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4dt / 倒塌-01
            :ARG0 (s4f / 房屋
                :quant (s4du / 多)
                :unit (s4dz / 栋))
            :aspect performance)
        :op2 (s4dt2 / 倒塌-01
            :ARG0 s4f
            :mod (s4ban / 半)
            :aspect performance))
    :op3 (s4sh / 损毁-01
        :ARG1 (s4jc / and
            :op1 (s4dl / 道路)
            :op2 (s4qli / 桥梁)
            :op3 (s4lsx / 流水线
                :mod (s4ww / 维生))
            :op4 (s4xx / 学校)
            :example (s4dn / 等))
        :extent (s4cd / 程度
            :ARG0-of (s4bt / 不同-01
                :aspect state))
        :aspect performance)
    :op4 (s4yz / 严重-01
        :ARG0 (s4zq / 灾情
            :possessor (s4db / 东部
                :part-of (s4tw / country-region
                    :name (s4n2 / name :op1 "台湾")))
            :ARG1-of (s4hd / have-degree-91
                :ARG2 (s4yz2 / 严重)
                :ARG3 (s4zw / 最为)))
        :mod (s4y2 / 又)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5ip / implicit-predicate)
    :op2 (s5r / have-reason-91
        :ARG1 (s5c / consecutive
            :op1 (s5t / 停驶-00
                :ARG0 (s5b / and
                    :op1 (s5xl / railway-line
                        :name (s5n / name :op1 "台铁" :op2 "北回线"))
                    :op2 (s5gt / 高铁)
                    :op3 (s5xt / 系统
                        :mod (s5jy / 捷运)
                        :mod (s5g / 各)))
                :mod (s5qm / 全面)
                :temporal (s5yd / 一度)
                :aspect performance)
            :op2 (s5q / 启动-01
                :ARG0 (s5y / 业者
                    :mod (s5ky / 客运)
                    :quant (s5du / 多)
                    :unit (s5jia / 家))
                :ARG1 (s5jb / 接驳
                    :mod (s5ls / 临时))
                :purpose (s5sy / 疏运-00
                    :ARG1 (s5rc / 人潮
                        :mod (s5tq / 通勤)))
                :temporal (s5hx / 后续)
                :aspect performance))
        :ARG2 (s5s / 适逢-01
            :ARG0 (s5fs / 发生-01
                :ARG0 (s5dz / 地震)
                :aspect performance)
            :ARG1 (s5sd / 时段
                :mod (s5gf / 高峰
                    :mod s5tq))
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6z / road
            :name (s6n / name :op1 "中横公路"))
        :op2 (s6s / road
            :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6g / road
            :name (s6n3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :reason (s6y / 影响-01
        :ARG0 (s6d / 地震)
        :ARG1 s6a
        :aspect performance)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7d / 地震
            :quant 7
            :unit (s7ci / 次)
            :ARG0-of (s7da / 达-01
                :ARG1 (s7yi / 以上
                    :op1 7.0)
                :aspect state)
            :ARG1-of (s7gm / 规模))
        :ARG1 (s7t / country-region
            :name (s7n / name :op1 "台湾"))
        :temporal (s7jian / 间
            :op1 (s7tq / temporal-quantity
                :quant 50
                :unit (s7nian / 年)
                :mod (s7gq / 过去)))
        :mod (s7g / 共)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7d2 / 地震
            :mod (s7zj / 最近)
            :quant 1
            :unit (s7ci2 / 次)
            :ARG1-of (s7zd / 震级)
            :ARG0-of (s7da2 / 达-01
                :ARG1 (s7yi2 / 以上
                    :op1 7.0)
                :aspect state))
        :ARG2 (s7e / earthquake
            :name (s7n2 / name :op1 "2006" :op2 "年" :op3 "恒春" :op4 "地震"))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议-01
    :aspect state)

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9t / 贴-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9i / identity-91
                :ARG2 (s9w / 委员
                    :mod (s9lf / 立法)
                    :place (s9x / county
                        :name (s9n2 / name :op1 "花莲" :op2 "县"))
                    :mod (s9gm / political-party
                        :name (s9n3 / name :op1 "中国" :op2 "国民党")))))
        :ARG1 (s9z / 状况
            :mod (s9zq / 灾情)
            :possessor (s9zj / 自家))
        :ARG2 (s9s / 上
            :op1 (s9f / cultural-artifact
                :name (s9n4 / name :op1 "Facebook")))
        :temporal (s9d / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9sl / 散落-01
        :ARG0 (s9wp / 物品
            :place (s9zw / 中
                :op1 (s9wz / 屋)))
        :ARG1 (s9yd / 地
            :quant 1)
        :aspect state)
    :op3 (s9w2 / 外宿-00
        :ARG0 (s9b / and
            :op1 s9p
            :op2 (s9q / individual-person
                :name (s9n5 / name :op1 "徐榛蔚")
                :ARG1-of (s9r / have-rel-role-91
                    :ARG2 s9p
                    :ARG3 (s9qz / 妻子))
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9xz / 县长
                        :place (s9x2 / county
                            :name (s9n6 / name :op1 "花莲" :op2 "县"))))))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10p / 批评-01
        :ARG0 (s10w / 网友
            :quant (s10db / 大批))
        :ARG1 (s10v / 视频)
        :topic (s10a / and
            :op1 (s10s / 收-01
                :ARG1 (s10l / 礼)
                :extent (s10r / 软-01
                    :ARG0 (s10sh / 手)
                    :aspect state)
                :aspect habitual)
            :op2 (s10i / identity-91
                :ARG1 (s10th / thing)
                :ARG2 (s10m / 民脂民膏)
                :aspect state)
            :example (s10dn / 等))
        :temporal (s10h / 后
            :op1 (s10fb / 发布-01
                :ARG1 s10v
                :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-00
        :ARG0 (s10f / individual-person
            :name (s10n / name :op1 "傅崐萁"))
        :ARG1 s10v
        :temporal (s10sh2 / 随后)
        :aspect performance)
    :op3 (s10b / 表示-01
        :ARG0 s10f
        :ARG1 (s10x / and
            :op1 (s10xf / 惜福-00
                :ARG0 (s10wm / person
                    :refer-person 1st
                    :refer-number plural)
                :purpose (s10xz / 息灾-00
                    :ARG0 s10wm
                    :quote s10b
                    :aspect performance)
                :temporal (s10zg / 以来
                    :op1 (s10zg2 / 自古))
                :topic (s10zn / 灾难
                    :mod (s10d / 大))
                :quote s10b
                :aspect state)
            :op2 (s10hc / have-condition-91
                :ARG1 (s10hy / 祸延-00
                    :ARG0 (s10ky / 口业
                        :quant (s10rh / 任何))
                    :ARG1 (s10zs / 子孙)
                    :mod (s10d2 / 都)
                    :quote s10b
                    :aspect state)
                :ARG2 (s10z / 造-01
                    :ARG1 s10ky
                    :quote s10b
                    :aspect habitual)))
        :temporal (s10sj / 时
            :op1 (s10j / 接受-01
                :ARG0 s10f
                :ARG1 (s10fw / 访问-01
                    :ARG0 (s10mt / 媒体)
                    :aspect performance)
                :temporal (s10d3 / date-entity
                    :day 6)
                :aspect performance))
        :mod (s10bg / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11y / 议员
        :quant 28
        :unit (s11w / 位)
        :example (s11a / and
            :op1 (s11z / individual-person
                :name (s11n / name :op1 "张维倩")
                :ARG1-of (s11i / identity-91
                    :ARG2 (s11zz / 总召
                        :mod (s11dt / 党团
                            :mod (s11dj / political-party
                                :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党"))))))
            :op2 (s11dn / 等))
        :ARG3-of (s11r / have-org-role-91
            :ARG2 (s11yh / organization
                :name (s11n3 / name :op1 "新北市" :op2 "议会"))))
    :ARG1 (s11b / and
        :op1 (s11j / 捐-01
            :ARG0 s11y
            :ARG1 (s11xz / 薪资
                :quant 2000
                :unit (s11yu / 元))
            :mod (s11mr / 每人)
            :quote s11x
            :aspect performance)
        :op2 (s11h / identity-91
            :ARG1 (s11th / thing
                :ARG1-of (s11j2 / 捐-01
                    :ARG0 s11y))
            :ARG2 (s11mq / monetary-quantity
                :quant 56000
                :unit (s11yu2 / 元))
            :mod (s11g / 共)
            :quote s11x
            :aspect state))
    :temporal (s11d / date-entity
        :month 4
        :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 对比-01
        :ARG0 (s12w / individual-person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12r / have-org-role-91
                :ARG2 (s12b / 办公室
                    :mod (s12gh / 国会)
                    :possessor (s12z / individual-person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12i / identity-91
                            :ARG2 (s12wy / 委员
                                :mod (s12lf / 立法)
                                :mod (s12dj / political-party
                                    :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12c / and
            :op1 (s12je / 金额
                :mod (s12m / monetary-quantity
                    :quant 56000
                    :unit (s12yu / 元)))
            :op2 (s12j / 捐-01
                :ARG0 (s12zy / 职员
                    :mod (s12qt / 全体)
                    :part-of (s12yh / organization
                        :name (s12n4 / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12xs / 薪资所得
                    :quant 1
                    :unit (s12ri / 日))
                :aspect performance)
            :op3 (s12dn / 等))
        :mod (s12ze / 则)
        :aspect performance)
    :op2 (s12ch / 称-02
        :ARG0 s12w
        :ARG1 (s12lp / 离谱-01
            :ARG0 s12je
            :degree (s12t / 太)
            :aspect state)
        :quote s12ch
        :aspect performance)
    :op3 (s12zy2 / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言
            :possessor s12w)
        :ARG2 (s12ls / 勒索
            :mod (s12dd / 道德))
        :temporal (s12qh / 其后)
        :aspect performance)
    :op4 (s12yy / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12k / individual-person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12zx / 主席
                        :part-of s12dj)))
            :temporal (s12rn / 任内
                :op1 (s12sz / 市长
                    :place (s12tb / city
                        :name (s12n6 / name :op1 "台北市")))))
        :purpose (s12pp / 批评-01
            :ARG0 s12wm
            :ARG1 (s12td / 讨厌-01
                :ARG0 s12k
                :ARG1 (s12jy / 遇到-01
                    :ARG0 (s12rw / person
                        :refer-person 1st
                        :refer-number singular)
                    :ARG1 (s12zn / 灾难
                        :example (s12dz / 地震))
                    :aspect performance)
                :ARG1-of (s12zu / have-degree-91
                    :ARG2 (s12td2 / 讨厌)
                    :ARG3 (s12zui / 最))
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person
        :name (s13n / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13th / thing
                :ARG1-of (s13j / 捐-01
                    :ARG0 (s13r / 人
                        :mod (s13mg / 每个))
                    :ARG1 (s13dsh / umr-unknown)
                    :quote s13c
                    :aspect performance))
            :ARG2 (s13xy / 心意
                :quant 1
                :unit (s13f / 份))
            :temporal (s13jg / 节骨眼
                :mod (s13jz / 救灾-01
                    :aspect process))
            :mod (s13d / 都)
            :quote s13c
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13w / 问题
                :topic (s13ds / 多少))
            :polarity -
            :quote s13c
            :aspect state)
        :op3 (s13y / 一心-00
            :ARG0 (s13tr / 人
                :place (s13tw / country-region
                    :name (s13n2 / name :op1 "台湾"))
                :mod (s13zan / 咱)
                :quant (s13dj / 大家))
            :concession (s13b / and
                :op1 (s13wz / 物质)
                :op2 (s13js / 精神))
            :quote s13c
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s1f)
               (s1f :overlap s2x)
               (s1f :overlap s3f)
               (s3f :after s3i)
               (document-creation-time :before s3f)
               (s1f :before s4z)
               (document-creation-time :before s4z)
               (s4jz :overlap s4z)
               (s4z :overlap s4dt)
               (s4z :overlap s4sh)
               (s4z :overlap s4yz)
               (s1f :before s5t)
               (s5t :after s5q)
               (document-creation-time :before s5t)
               (s5t :overlap s6f)
               (document-creation-time :before s6f)
               (document-creation-time :before s7f)
               (document-creation-time :before s7i)
               (document-creation-time :overlap s8z)
               (document-creation-time :before s9t)
               (s9d :overlap s9t)
               (s9t :after s9sl)
               (s9sl :after s9w2)
               (s9t :before s10p)
               (s10p :after s10y)
               (s10y :after s10j)
               (s10j :overlap s10b)
               (document-creation-time :before s10b)
               (s9t :overlap s11x)
               (s11d :overlap s11x)
               (document-creation-time :before s11x)
               (s11x :after s12d)
               (document-creation-time :before s12d)
               (s12d :overlap s12ch)
               (s12ch :after s12zy2)
               (s12zy2 :after s12yy)
               (document-creation-time :before s12yy)
               (s12ch :after s13c)
               (document-creation-time :before s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2s)
            (author :full-affirmative s2v)
            (author :full-affirmative s3f)
            (author :full-affirmative s3i)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4y)
            (author :full-affirmative s4m)
            (author :full-affirmative s4dt)
            (author :full-affirmative s4dt2)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4yz)
            (author :full-affirmative s5t)
            (author :full-affirmative s5q)
            (author :full-affirmative s5s)
            (author :full-affirmative s5fs)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7da)
            (author :full-affirmative s7i)
            (author :full-affirmative s7da2)
            (author :full-affirmative s8z)
            (author :full-affirmative s9t)
            (author :full-affirmative s9sl)
            (author :full-affirmative s9w2)
            (author :full-affirmative s10p)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10j)
            (author :full-affirmative s10fw)
            (author :full-affirmative s10f)
            (s10f :full-affirmative s10xf)
            (s10f :full-affirmative s10xz)
            (s10f :full-affirmative s10hy)
            (s10f :full-affirmative s10z)
            (author :full-affirmative s11x)
            (author :full-affirmative s11y)
            (s11y :full-affirmative s11j)
            (s11y :full-affirmative s11h)
            (author :full-affirmative s12d)
            (author :full-affirmative s12j)
            (author :full-affirmative s12ch)
            (author :full-affirmative s12w)
            (s12w :full-affirmative s12lp)
            (author :full-affirmative s12zy2)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12pp)
            (author :full-affirmative s12k)
            (s12k :full-affirmative s12td)
            (s12k :full-affirmative s12jy)
            (author :full-affirmative s13c)
            (author :full-affirmative s13z)
            (s13z :full-affirmative s13i)
            (s13z :full-affirmative s13j)
            (s13z :full-negative s13e)
            (s13z :full-affirmative s13y))
    :coref ((s1e :same-entity s3d)
            (s3d :same-entity s4d)
            (s4d :same-entity s5dz)
            (s5dz :same-entity s6d)
            (s1fs :same-event s5fs)
            (s9p :same-entity s10f)
            (s9z :same-entity s10v)
            (s11mq :same-entity s12m)
            (s12z :same-entity s13z)
            (s12tb :same-entity s12tb)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 近海 :op1 county; name :op1 "花莲"; name :op2 "县"; county :place country; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h7m58s9; h7m58s9
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (50 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect performance; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经 ... (36 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: and :op1 发布-01; 警报 :mod 级; 级; 级 :mod 国家; 国家; 发布-01 :place 台; 台; 台 :mod 全; 全; 发布-01 :mod 共; 共; and :op2 identity-91; identity-91; identity-91 :ARG1 警报 ... (9 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋 ... (23 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 此; 此; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op4 失联-00; 失联-00; 失联-00 :ARG0 人; 失联-00 :aspect performance; 造成-01 :place 台; 台; 台 :mod 全; 全; date-entity :time h11m45 ... (40 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and :op1 接驳-01; 接驳-01 ... (15 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op1 线; 线; 线 :name name; 停驶-00 :manner 全面; 停驶-00 :temporal 一度; 停驶-00 :aspect performance ... (16 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :cause 影响-01
  you have, the gold does not: 封闭-01 :reason 影响-01; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (5 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :mod 规模; 规模; 达-01 :ARG0 规模; 达-01; 达-01 :ARG1 以上; 以上 :op1 7.0; 达-01 :aspect state; 发生-01 :ARG1 country-region; country-region; country-region :name name; 发生-01 :temporal 间; 间 ... (14 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; have-org-role-91 :aspect state; 贴出-01 :ARG1 状况; 贴出-01 :place platform; platform; platform :name name; 贴出-01 :time date-entity ... (20 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 委员; name :op2 "县"; 委员 :mod political-party; name :op1 "中国"; name :op2 "国民党"; 贴-01 :ARG1 状况; 状况 :possessor 自家; 自家; 贴-01 :ARG2 上 ... (33 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 收礼-01 :aspect performance; 批评-01 :temporal 后; 后; 后 :op1 发布-01 ... (47 more)
  you have, the gold does not: 网友 :quant 大批; 大批; 批评-01 :ARG1 视频; 批评-01 :ARG2 and; and :op1 收-01; 收-01; 收-01 :ARG1 礼; 礼; 收-01 :extent 手软; 收-01 :aspect state; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular ... (43 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; name ... (12 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 党团; political-party :part 党团; 党团 :place 议会 ... (24 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and; and :op1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "国会"; name :op2 "办公室" ... (85 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-91 :ARG3 主任; 主任; 金额 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 56000; monetary-quantity :unit 元; 元; 离谱-01 :mod 真的 ... (75 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾 ... (15 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :quote 称-02; 捐-01 :aspect habitual; identity-91 :ARG2 心意 ... (28 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 达到-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 倒塌-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)) ... (85 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (发生-01(s1) :after 显示-01(s2)); (地震(s1) :same-event 震中(s2)); (显示-01(s2) :after 发布-01(s3)); (地震(s1) :same-entity 地震(s3)); (发布-01(s3) :after 造成-01(s4)); (地震(s3) :same-entity 地震(s4)); (造成-01(s4) :after have-reason-91(s5)); (author :full-affirmative have-reason-91(s5)); (地震(s4) :same-entity 地震(s5)); (have-reason-91(s5) :after 封闭-01(s6)); (地震(s5) :same-entity 地震(s6)); (document-creation-time :overlap 发生-01(s7)); (document-creation-time :before 贴-01(s9)); (贴-01(s9) :after 外宿-00(s9)); (date-entity(s9) :overlap 贴-01(s9)); (author :full-affirmative 贴-01(s9)); (贴-01(s9) :after 批评-01(s10)); (批评-01(s10) :after 移除-00(s10)); (移除-00(s10) :after 接受-01(s10)); (author :full-affirmative 移除-00(s10)); (individual-person(s10) :full-affirmative 要-01(s10)); (individual-person(s9) :same-entity individual-person(s10)); (表示-01(s10) :after 宣布-01(s11)); (宣布-01(s11) :full-affirmative 捐-01(s11)); (宣布-01(s11) :after 称-02(s12)); (称-02(s12) :full-affirmative 离谱-01(s12)); (individual-person(s11) :same-entity individual-person(s12)) ... (3 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :ARG1 近海; name :op1 "花莲"; name :op2 "县"; county :place country-region; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h7m58s09; h7m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (48 more)
  you have, the gold does not: 观测-01 :ARG1 资料; 观测-01; 观测-01 :aspect performance; 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经 ... (59 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and
  you have, the gold does not: and :op1 发布-01; 警报 :mod 级; 级; 级 :mod 国家; 国家; 发布-01 :place 台; 台; 台 :mod 全; 全; 发布-01 :mod 共; 共; and :op2 identity-91; identity-91; identity-91 :ARG1 警报 ... (7 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋 ... (20 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :quant 1; 地震 :unit 次; 次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op4 失联-00; 失联-00; 失联-00 :ARG0 人; 失联-00 :aspect state; 造成-01 :place 台; 台 ... (38 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮 ... (14 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; 停驶-00 :mod 全面; 停驶-00 :temporal 一度; 停驶-00 :aspect performance; consecutive :op2 启动-01; 业者 :quant 多 ... (14 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :cause 影响-01; 封闭-01 :aspect performance
  you have, the gold does not: 封闭-01 :reason 影响-01; 影响-01 :ARG1 and; 封闭-01 :aspect state
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (10 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达-01 :ARG0 地震; 达-01; 达-01 :ARG1 以上; 以上 :op1 7.0; 达-01 :aspect state; 规模 :ARG1 地震; 规模; 发生-01 :ARG1 country-region; country-region; country-region :name name; 发生-01 :temporal 间; 间 ... (21 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; have-org-role-91 :aspect state; 贴出-01 :ARG1 状况; 贴出-01 :place platform; platform ... (20 more)
  you have, the gold does not: consecutive; consecutive :op1 贴-01; 贴-01; 贴-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 委员; name :op2 "县"; 委员 :mod political-party; name :op1 "中国"; name :op2 "国民党"; 贴-01 :ARG1 状况; 状况 :possessor 自家; 自家 ... (33 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; identity-91 :mod 都; consecutive :op2 移除-01 ... (38 more)
  you have, the gold does not: 网友 :quant 大批; 大批; 批评-01 :ARG1 视频; 批评-01 :topic and; and :op1 收-01; 收-01; 收-01 :ARG1 礼; 礼; 收-01 :extent 软-01; 软-01; 软-01 :ARG0 手; 手; 软-01 :aspect state; 收-01 :aspect habitual ... (43 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name ... (10 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example and; and; and :op1 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 :ARG2 总召; 总召 :mod 党团; 党团 :mod political-party; and :op2 等; 等; have-org-role-91 :ARG3 议员 ... (31 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name ... (90 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 委员; 委员; 委员 :mod 立法; 立法; 委员 :mod political-party ... (72 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼 ... (16 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 thing; thing; 捐-01 :ARG1 thing; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 umr-unknown ... (37 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)) ... (64 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (发生-01(s1) :overlap 显示-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (发生-01(s1) :overlap 发布-01(s3)); (发布-01(s3) :after identity-91(s3)); (document-creation-time :before 发布-01(s3)); (author :full-affirmative identity-91(s3)); (地震(s1) :same-entity 地震(s3)); (发生-01(s1) :before 造成-01(s4)); (截至(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 倒塌-01(s4)); (author :full-affirmative 严重-01(s4)); (地震(s3) :same-entity 地震(s4)); (发生-01(s1) :before 停驶-00(s5)); (停驶-00(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-00(s5)); (author :full-affirmative 停驶-00(s5)); (地震(s4) :same-entity 地震(s5)); (停驶-00(s5) :overlap 封闭-01(s6)); (地震(s5) :same-entity 地震(s6)); (document-creation-time :before identity-91(s7)); (author :full-affirmative 达-01(s7)) ... (50 more)

## Practice document 6 (zh-t0014)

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
(s1a / and
    :op1 (s1p1 / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1j / 教宗
                    :mod (s1t / 天主教))))
        :ARG1 (s1z / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1b / 结合-02
                :ARG0 (s1q / 伴侣
                    :mod (s1m / 同性)))
            :aspect performance)
        :aspect performance)
    :op2 (s1r / 认为-01
        :ARG0 s1p
        :ARG1 (s1e / 受到-02
            :ARG0 (s1x / implicit-argument)
            :ARG1 (s1k / 考究
                :mod (s1c / 道德))
            :polarity -
            :temporal (s1w / 时
                :op1 (s1g / 获得-01
                    :ARG0 s1x
                    :ARG1 (s1a2 / and
                        :op1 (s1d / 恩典
                            :possessor (s1h / 上帝))
                        :op2 (s1l / 慈爱
                            :possessor s1h))
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG1 (s2r / 重申-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2a / and
            :op1 (s2i / identity-91
                :ARG1 (s2h / 婚姻)
                :ARG2 (s2c / 之间
                    :op1 (s2a2 / and
                        :op1 (s2m / 男
                            :quant 1)
                        :op2 (s2w / 女
                            :quant 1)))
                :mod (s2o / 只)
                :quote s2r
                :aspect state)
            :op2 (s2j / 进行-04
                :ARG0 (s2k / 仪式
                    :mod (s2l / 祝福))
                :polarity -
                :temporal (s2t / 同时
                    :op1 (s2u / 结合-02
                        :mod (s2v / 民事)))
                :quote s2r
                :aspect state)
            :op3 (s2e / 出现-01
                :ARG1 (s2f / and
                    :op1 (s2f1 / 服饰
                        :possessor (s2g / 婚礼))
                    :op2 (s2f2 / 手势
                        :possessor s2g))
                :polarity -
                :mod (s2y / 亦)
                :quote s2r
                :aspect state))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / 宣布-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3i / identity-91
            :ARG2 (s3j / 教宗)))
    :ARG1 (s3a / and
        :op1 (s3y / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3z / 祝福-01
                :ARG0 s3s
                :ARG1 (s3q / 伴侣
                    :mod (s3m / 同性))
                :place (s3d / 下
                    :op1 (s3k / 情况
                        :mod (s3l / 某些)))
                :aspect performance)
            :quote s3x
            :aspect state)
        :op2 (s3v / 具有-01
            :ARG0 (s3t / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s3e / 意义
                :mod (s3f / 重要)
                :topic (s3c / 社区
                    :mod (s3h / 同性恋)
                    :part-of (s3o / religious-organization
                        :name (s3n2 / name :op1 "罗马" :op2 "天主教会"))))
            :quote s3x
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4v / government-organization
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4z / 祝福-01
                :ARG0 s4s
                :ARG1 (s4a / and
                    :op1 (s4q / 伴侣
                        :mod (s4m / 同性))
                    :op2 (s4q2 / 伴侣
                        :mod (s4t / 传统
                            :polarity -)))
                :place (s4d / 下
                    :op1 (s4k / 情况
                        :mod (s4l / 某些)))
                :aspect performance)
            :quote s4x
            :aspect state)
        :ARG2 (s4c / and
            :op1 (s4e / 成为-01
                :ARG0 (s4r / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s4f / 一部分
                    :part-of (s4g / 仪式
                        :mod (s4h / 教堂)
                        :mod (s4i / 正式)))
                :polarity -
                :quote s4x
                :aspect state)
            :op2 (s4j / 联系-02
                :ARG0 s4r
                :ARG1 (s4o / or
                    :op1 (s4u / 结合-02
                        :mod (s4w / 民事))
                    :op2 (s4w2 / 婚礼))
                :polarity -
                :mod (s4y2 / 也)
                :quote s4x
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5c / and
    :op1 (s5x / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5i / identity-91
                :ARG2 (s5j0 / 教宗)))
        :ARG1 (s5d / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5v / government-organization
                    :name (s5n2 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5t / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5y / 宣布-01
        :ARG0 s5d
        :ARG1 (s5a / and
            :op1 (s5v2 / 变化
                :mod (s5z / 这)
                :quant 1)
            :op2 (s5o / or
                :op1 (s5b / 阻止-02
                    :ARG0 (s5h / 人
                        :refer-number plural)
                    :ARG1 (s5j / 教会)
                    :ARG2 (s5k / 接触-01
                        :ARG0 (s5a2 / and
                            :op1 s5j
                            :op2 (s5r / 人
                                :ARG0-of (s5s / 寻求-01
                                    :ARG1 (s5e / 帮助-01
                                        :ARG0 (s5g / 上帝))
                                    :instrument (s5q / 祝福
                                        :mod (s5m / 简单))
                                    :place (s5w / 下
                                        :op1 (s5l / 情况
                                            :quant (s5l2 / 各种)))))))
                    :polarity -
                    :quote s5y
                    :aspect state)
                :op2 (s5b2 / 禁止-01
                    :ARG0 s5h
                    :ARG1 s5k
                    :polarity -
                    :quote s5y
                    :aspect state)))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6x / 表示-01
        :ARG0 (s6v / government-organization
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6t / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s6m / 标志
                :ARG1-of (s6i / identity-91
                    :ARG2 (s6a / and
                        :op1 (s6e / 欢迎-01
                            :ARG0 (s6g / 上帝)
                            :ARG1 (s6h / 人
                                :quant (s6q / 所有)))
                        :op2 (s6f / 接纳-01
                            :ARG0 (s6j / 天主)
                            :ARG1 (s6h2 / 人
                                :quant (s6q2 / 所有))))))
            :quote s6x
            :aspect state)
        :aspect performance)
    :ARG2 (s6y / 指出-01
        :ARG0 (s6d / 文件
            :mod (s6k / 该))
        :ARG1 (s6z / 做出-01
            :ARG0 (s6s / 神父)
            :ARG1 (s6u / 决定)
            :place (s6w / 上
                :op1 (s6o / 基础
                    :mod (s6p / 逐案)))
            :quote s6y
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7v / government-organization
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7y / 视为-01
        :ARG0 s7v
        :ARG1 (s7h / 婚姻)
        :ARG2 (s7c / 之间
            :op1 (s7a / and
                :op1 (s7m / 男
                    :quant 1)
                :op2 (s7w / 女
                    :quant 1)))
        :mod (s7r / 仍然)
        :quote s7x
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯" :op2 "（" :op3 "Víctor" :op4 "Manuel" :op5 "Fernández" :op6 "）")
        :ARG1-of (s8r / have-org-role-91
            :ARG2 (s8b / 部
                :mod (s8j / 教义))
            :ARG3 (s8z / 部长))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8g / 主教
                :mod (s8t / 总))))
    :ARG1 (s8y / 坚定-01
        :ARG1 (s8s / 声明
            :mod (s8x2 / 新))
        :mod (s8q / 仍然)
        :topic (s8d / 教义
            :mod (s8c / 传统)
            :topic (s8h / 婚姻)
            :possessor (s8e / 教会))
        :quote s8x
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 要求-02
    :ARG0 (s9i / implicit-argument)
    :ARG1 (s9p / 人
        :mod (s9t / 那些)
        :ARG0-of (s9r / 接受-01
            :ARG1 (s9f / 祝福)))
    :ARG2 (s9y / 达到-01
        :ARG0 s9p
        :ARG1 (s9a / and
            :op1 (s9w / 完美
                :mod (s9d / 道德))
            :op2 (s9z / 分析-01
                :ARG1 (s9d2 / 道德)
                :mod (s9c / 彻底)))
        :aspect performance)
    :polarity -
    :temporal (s9e / 事先)
    :source (s9s / 声明
        :mod (s9m / 这)
        :quant 1
        :unit (s9u / 份))
    :aspect state)

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10x / 表示-01
        :ARG0 (s10v / government-organization
            :name (s10n / name :op1 "梵蒂冈"))
        :ARG1 (s10y / 祝福-01
            :ARG0 (s10s / 神父)
            :ARG1 (s10h / 婚姻
                :mod (s10m / 同性))
            :polarity -
            :quote s10x
            :aspect performance)
        :temporal (s10t / date-entity
            :year 2021)
        :aspect performance)
    :ARG2 (s10z / 祝福-01
        :ARG0 (s10g / 上帝)
        :ARG1 (s10e / 罪恶)
        :polarity -
        :quote s10x
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11f / 祝福)
        :ARG2 (s11y / 仪式
            :quant 1
            :unit (s11u / 种)
            :mod (s11l / 礼拜)
            :mod (s11o / or
                :op1 (s11q / 祈祷-01)
                :op2 (s11q2 / 祈求-01)))
        :place (s11c / 天主教堂)
        :frequency (s11k / 通常)
        :ARG1-of (s11x / 执行-01
            :ARG0 (s11s / 神父)
            :aspect habitual)
        :ARG0-of (s11r / 请求-01
            :ARG0 s11s
            :ARG1 (s11g / 上帝)
            :ARG2 (s11b / 表示-01
                :ARG0 s11g
                :ARG1 (s11e / 仁慈)
                :ARG2 (s11o2 / or
                    :op1 (s11p / 人
                        :ARG1-of (s11z / 祝福-01))
                    :op2 (s11m / 人民)))
            :aspect habitual)
        :aspect state)
    :op2 (s11b2 / but-91
        :ARG1 (s11h / 改变-01
            :ARG0 (s11c2 / 天主教堂)
            :ARG1 (s11l2 / 立场
                :mod (s11j / 基本)
                :possessor s11c2)
            :polarity -
            :aspect performance)
        :ARG2 (s11w / 表明-01
            :ARG0 (s11t / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s11d / 缓和-01
                :ARG1 (s11l3 / 立场
                    :possessor (s11c3 / 天主教堂)
                    :topic (s11n / 问题
                        :mod (s11n2 / 这个)))
                :mod (s11v / 一定)
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12t / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12y / 试图-01
        :ARG0 s12p
        :ARG1 (s12z / 吸引-02
            :ARG0 s12p
            :ARG1 (s12q / 群体
                :mod (s12s / 少数
                    :mod (s12m / 性)))
            :ARG2 (s12e / 进入-01
                :ARG0 s12q
                :ARG1 (s12c / 教会))
            :medium (s12g / 改变-01
                :ARG0 s12p
                :ARG1 (s12d / 教义
                    :mod (s12o / 道德)
                    :quant (s12k / 某些))))
        :mod (s12r / 一直)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13e / implicit-argument
    :example (s13b / but-91
        :ARG1 (s13x / 教导-01
            :ARG0 (s13c / 教会)
            :ARG1 (s13h / 者
                :mod (s13g / 同性恋))
            :ARG2 (s13i / identity-91
                :ARG1 (s13a / 吸引-01
                    :mod (s13m / 同性))
                :ARG2 (s13z / 罪)
                :polarity -
                :quote s13x
                :aspect state)
            :aspect habitual)
        :ARG2 (s13i2 / identity-91
            :ARG1 (s13k / 行为
                :mod (s13s / 性)
                :mod (s13m2 / 同性))
            :ARG2 (s13z2 / 罪)
            :mod (s13r / 却)
            :quote s13x
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p1)
               (s1p1 :overlap s1r)
               (s1g :before s1e)
               (document-creation-time :before s2r)
               (document-creation-time :before s3x)
               (document-creation-time :before s4x)
               (document-creation-time :before s5t)
               (s5t :overlap s5x)
               (s5x :overlap s5y)
               (s5f :before s5x)
               (document-creation-time :before s6x)
               (document-creation-time :before s7x)
               (document-creation-time :before s8x)
               (document-creation-time :overlap s9x)
               (document-creation-time :before s10t)
               (s10t :overlap s10x)
               (document-creation-time :overlap s11i)
               (document-creation-time :overlap s11b2)
               (document-creation-time :before s12t)
               (s12t :overlap s12x)
               (s12x :overlap s12y)
               (document-creation-time :overlap s13x))
    :modal ((root :modal author)
            (author :full-affirmative s1p1)
            (author :full-affirmative s1r)
            (s1p :neutral-affirmative s1z)
            (s1p :full-negative s1e)
            (s1p :unspecified s1g)
            (author :full-affirmative s2r)
            (s2p :full-affirmative s2i)
            (s2p :full-negative s2j)
            (s2p :full-negative s2e)
            (author :full-affirmative s3x)
            (s3p :full-affirmative s3y)
            (s3p :neutral-affirmative s3z)
            (s3p :full-affirmative s3v)
            (author :full-affirmative s4x)
            (s4v :full-affirmative s4y)
            (s4v :neutral-affirmative s4z)
            (s4v :full-negative s4e)
            (s4v :full-negative s4j)
            (author :full-affirmative s5x)
            (author :full-affirmative s5y)
            (s5d :full-negative s5b)
            (s5d :full-negative s5b2)
            (author :full-affirmative s6x)
            (s6v :full-affirmative s6c)
            (author :full-affirmative s6y)
            (s6d :unspecified s6z)
            (author :full-affirmative s7x)
            (s7v :full-affirmative s7y)
            (author :full-affirmative s8x)
            (s8p :full-affirmative s8y)
            (author :full-negative s9x)
            (author :full-affirmative s10x)
            (s10v :full-negative s10y)
            (s10v :full-negative s10z)
            (author :full-affirmative s11i)
            (author :full-affirmative s11x)
            (author :full-affirmative s11r)
            (author :full-negative s11h)
            (author :full-affirmative s11w)
            (author :full-affirmative s12x)
            (author :full-affirmative s12y)
            (s12p :unspecified s12z)
            (author :full-affirmative s13x)
            (s13c :full-negative s13i)
            (s13c :full-affirmative s13i2))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s4s :same-entity s6s)
            (s6s :same-entity s10s)
            (s1q :same-entity s3q)
            (s3q :same-entity s4q)
            (s1z :same-event s3z)
            (s3z :same-event s4z)
            (s1h :same-entity s5g)
            (s5g :same-entity s6g)
            (s6g :same-entity s10g)
            (s10g :same-entity s11g)
            (s2h :same-entity s7h)
            (s7h :same-entity s8h)
            (s5d :same-entity s6d)
            (s8s :same-entity s9s)
            (s5j :same-entity s12c)
            (s12c :same-entity s13c)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1j / 教宗
                    :mod (s1k / 天主教))))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1d / 神父)
            :ARG1 (s1e / 结合-01
                :ARG1 (s1f / 伴侣
                    :mod (s1g / 同性)))
            :aspect state)
        :aspect performance)
    :op2 (s1h / 认为-01
        :ARG0 s1p
        :ARG1 (s1l / 受到-01
            :polarity -
            :ARG0 (s1m / implicit-argument)
            :ARG1 (s1o / 考究-01
                :mod (s1q / 道德))
            :temporal (s1r / 时
                :op1 (s1s / 获得-01
                    :ARG0 s1m
                    :ARG1 (s1t / and
                        :op1 (s1u / 恩典
                            :possessor (s1v / 上帝))
                        :op2 (s1w / 慈爱
                            :possessor s1v))
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / but-91
    :ARG1 (s2b / 重申-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2c / and
            :op1 (s2d / identity-91
                :ARG1 (s2e / 婚姻)
                :ARG2 (s2f / 之间
                    :op1 (s2g / and
                        :op1 (s2h / 男
                            :quant 1)
                        :op2 (s2i / 女
                            :quant 1)))
                :mod (s2j / 只)
                :aspect state)
            :op2 (s2k / 进行-01
                :polarity -
                :ARG1 (s2l / 仪式
                    :mod (s2m / 祝福-01))
                :manner (s2o / 同时
                    :op1 (s2q / 结合-01
                        :mod (s2r / 民事)))
                :aspect state)
            :op3 (s2s / 出现-01
                :polarity -
                :ARG1 (s2t / and
                    :op1 (s2u / 服饰
                        :possessor (s2v / 婚礼))
                    :op2 (s2w / 手势
                        :possessor s2v))
                :mod (s2x / 亦)
                :aspect state))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3i / identity-91
                :ARG2 (s3j / 教宗)))
        :ARG1 (s3c / 允许-01
            :ARG1 (s3d / 神父)
            :ARG2 (s3e / 祝福-01
                :ARG0 s3d
                :ARG1 (s3f / 伴侣
                    :mod (s3g / 同性))
                :temporal (s3h / 下
                    :op1 (s3k / 情况
                        :mod (s3l / 某些)))
                :quote s3b
                :aspect performance)
            :quote s3b
            :aspect state)
        :aspect performance)
    :op2 (s3m / 具有-01
        :ARG0 (s3o / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s3q / 意义
            :mod (s3r / 重要))
        :topic (s3s / 社区
            :mod (s3t / 同性恋)
            :part-of (s3u / religious-organization
                :name (s3v / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4p / government-organization
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4c / 允许-01
            :ARG1 (s4d / 神父)
            :ARG2 (s4e / 祝福-01
                :ARG0 s4d
                :ARG1 (s4f / and
                    :op1 (s4g / 伴侣
                        :mod (s4h / 同性))
                    :op2 (s4i / 伴侣
                        :mod (s4j / 传统
                            :polarity -)))
                :temporal (s4k / 下
                    :op1 (s4l / 情况
                        :mod (s4m / 某些)))
                :quote s4a
                :aspect performance)
            :quote s4a
            :aspect state)
        :ARG2 (s4o / and
            :op1 (s4q / 成为-01
                :polarity -
                :ARG0 (s4r / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s4s / 一部分
                    :part-of (s4t / 仪式
                        :mod (s4u / 教堂)
                        :mod (s4v / 正式)))
                :quote s4a
                :aspect state)
            :op2 (s4w / 联系-02
                :polarity -
                :ARG1 (s4x / or
                    :op1 (s4y / 结合-01
                        :mod (s4z / 民事))
                    :op2 (s4z2 / 婚礼))
                :mod (s4z3 / 也)
                :quote s4a
                :aspect state))
        :quote s4a)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 批准-01
    :ARG0 (s5p / individual-person
        :name (s5n / name :op1 "方济各")
        :ARG1-of (s5i / identity-91
            :ARG2 (s5j / 教宗)))
    :ARG1 (s5b / 文件
        :quant 1
        :unit (s5c / 份)
        :ARG1-of (s5d / 发布-01
            :ARG0 (s5e / government-organization
                :name (s5f / name :op1 "梵蒂冈")))
        :ARG0-of (s5g / 宣布-01
            :ARG1 (s5h / 变化
                :mod (s5k / 这)
                :quant 1)
            :ARG1 (s5l / and
                :op1 (s5m / 阻止-02
                    :polarity -
                    :ARG1 (s5o / 人
                        :refer-number plural)
                    :ARG2 (s5q / 接触-01
                        :ARG0 (s5r / 教会)
                        :ARG1 (s5s / 人
                            :ARG0-of (s5t / 寻求-01
                                :ARG1 (s5u / 帮助
                                    :possessor (s5v / 上帝))
                                :manner (s5w / 祝福-01
                                    :mod (s5x / 简单))
                                :temporal (s5y / 下
                                    :op1 (s5z / 情况
                                        :mod (s5z2 / 各种)))))
                        :quote s5g)
                    :quote s5g
                    :aspect state)
                :op2 (s5z3 / 禁止-01
                    :polarity -
                    :ARG0 s5o
                    :ARG1 s5q
                    :quote s5g
                    :aspect state))
            :aspect performance))
    :temporal (s5z4 / date-entity
        :month 12
        :day 18)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6p / government-organization
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6d / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s6e / 标志
                :topic (s6f / and
                    :op1 (s6g / 欢迎-01
                        :ARG0 (s6h / 上帝)
                        :ARG1 (s6i / 人
                            :quant (s6j / 所有)))
                    :op2 (s6k / 接纳-01
                        :ARG0 (s6l / 天主)
                        :ARG1 (s6m / 人
                            :quant (s6o / 所有)))))
            :quote s6b
            :aspect state)
        :aspect performance)
    :ARG2 (s6q / 指出-01
        :ARG0 (s6r / 文件
            :mod (s6s / 该))
        :ARG1 (s6t / 做出-01
            :ARG0 (s6u / 神父)
            :ARG1 (s6v / 决定)
            :place (s6w / 上
                :op1 (s6x / 基础
                    :mod (s6y / 逐案)))
            :quote s6q
            :aspect state)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7p / government-organization
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG0 (s7c / implicit-argument)
        :ARG1 (s7d / 婚姻)
        :ARG2 (s7e / 之间
            :op1 (s7f / and
                :op1 (s7g / 男
                    :quant 1)
                :op2 (s7h / 女
                    :quant 1)))
        :mod (s7i / 仍然)
        :quote s7a
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8i / identity-91
            :ARG2 (s8j / and
                :op1 (s8k / 部长
                    :mod (s8l / 部
                        :mod (s8m / 教义)))
                :op2 (s8o / 主教
                    :mod (s8q / 总)))))
    :ARG1 (s8r / 坚定-01
        :ARG1 (s8s / 声明
            :mod (s8t / 新))
        :topic (s8u / 教义
            :mod (s8v / 传统)
            :possessor (s8w / 教会)
            :topic (s8x / 婚姻))
        :mod (s8y / 仍然)
        :quote s8a
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :polarity -
    :ARG1 (s9b / 人
        :ARG1-of (s9c / 接受-01
            :ARG0 s9b
            :ARG1 (s9d / 祝福-01)))
    :ARG2 (s9e / 达到-01
        :ARG0 s9b
        :ARG1 (s9f / and
            :op1 (s9g / 完美
                :mod (s9h / 道德))
            :op2 (s9i / 分析
                :mod (s9j / 道德)
                :mod (s9k / 彻底)))
        :temporal (s9l / 事先)
        :aspect performance)
    :source (s9m / 声明
        :mod (s9o / 这份))
    :aspect state)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10p / government-organization
        :name (s10n / name :op1 "梵蒂冈"))
    :ARG1 (s10b / have-reason-91
        :ARG1 (s10c / 祝福-01
            :polarity -
            :ARG0 (s10d / 神父)
            :ARG1 (s10e / 婚姻
                :mod (s10f / 同性))
            :quote s10a
            :aspect state)
        :ARG2 (s10g / 祝福-01
            :polarity -
            :ARG0 (s10h / 上帝)
            :ARG1 (s10i / 罪恶)
            :quote s10a
            :aspect state))
    :temporal (s10j / date-entity
        :year 2021)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / identity-91
        :ARG1 (s11c / 祝福-01)
        :ARG2 (s11d / 仪式
            :mod (s11e / 礼拜)
            :mod (s11f / or
                :op1 (s11g / 祈祷)
                :op2 (s11h / 祈求))
            :ARG1-of (s11i / 执行-01
                :ARG0 (s11j / 神父)
                :ARG2 (s11k / 请求-01
                    :ARG0 s11j
                    :ARG1 (s11l / 上帝)
                    :ARG2 (s11m / 表示-01
                        :ARG0 s11l
                        :ARG1 (s11n / 仁慈)
                        :ARG2 (s11o / or
                            :op1 (s11p / 人
                                :ARG1-of (s11q / 祝福-01))
                            :op2 (s11r / 人民)))))
            :frequency (s11s / 通常))
        :place (s11t / 天主教堂)
        :aspect state)
    :op2 (s11u / but-91
        :ARG1 (s11v / 改变-01
            :polarity -
            :ARG0 (s11w / 天主教堂)
            :ARG1 (s11x / 立场
                :mod (s11y / 基本)
                :possessor s11w)
            :aspect performance)
        :ARG2 (s11z / 表明-01
            :ARG0 (s11z2 / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s11z3 / 有-01
                :ARG0 (s11z4 / 立场
                    :possessor s11w
                    :topic (s11z5 / 问题
                        :mod (s11z6 / 这个)))
                :ARG1 (s11z7 / 缓和-01
                    :ARG1 s11z4
                    :mod (s11z8 / 一定))
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12c / 教宗)
        :temporal (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12e / 试图-01
        :ARG0 (s12f / person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s12g / 吸引-02
            :ARG0 s12f
            :ARG1 (s12h / 群体
                :mod (s12i / 性)
                :mod (s12j / 少数))
            :ARG2 (s12k / 进入-01
                :ARG0 s12h
                :ARG1 (s12l / 教会))
            :manner (s12m / 改变-01
                :ARG0 s12f
                :ARG1 (s12o / 教义
                    :mod (s12q / 道德)
                    :quant (s12r / 某些))
                :aspect performance)
            :aspect activity)
        :mod (s12s / 一直)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / 教导-01
        :ARG0 (s13c / 教会)
        :ARG1 (s13d / identity-91
            :polarity -
            :ARG1 (s13e / 吸引
                :mod (s13f / 同性)
                :ARG1-of (s13g / have-mod-91
                    :ARG2 (s13h / 同性恋者)))
            :ARG2 (s13i / 罪)
            :aspect state)
        :example-of (s13j / implicit-argument)
        :aspect habitual)
    :ARG2 (s13k / identity-91
        :ARG1 (s13l / 性行为
            :mod (s13m / 同性))
        :ARG2 (s13i2 / 罪)
        :mod (s13o / 却)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1h)
               (s1b :after s2b)
               (s2b :after s3b)
               (s3b :after s4a)
               (s4a :after s5a)
               (s5a :after s6b)
               (s6b :after s7a)
               (s7a :after s8a)
               (s8a :after s9a)
               (document-creation-time :before s10a)
               (s10a :before s5a)
               (document-creation-time :overlap s11b)
               (document-creation-time :before s12b)
               (s12b :before s12e)
               (document-creation-time :overlap s13b))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1h)
            (s1b :unspecified s1c)
            (s1h :full-negative s1l)
            (author :full-affirmative s2b)
            (s2b :full-affirmative s2d)
            (s2b :full-negative s2k)
            (s2b :full-negative s2s)
            (author :full-affirmative s3b)
            (s3b :unspecified s3c)
            (s3b :unspecified s3e)
            (author :full-affirmative s3m)
            (author :full-affirmative s4a)
            (s4a :full-affirmative s4c)
            (s4a :neutral-affirmative s4e)
            (s4a :full-negative s4q)
            (s4a :full-negative s4w)
            (author :full-affirmative s5a)
            (author :full-affirmative s5g)
            (s5g :full-negative s5m)
            (s5g :full-negative s5z3)
            (author :full-affirmative s6b)
            (s6b :full-affirmative s6c)
            (author :full-affirmative s6q)
            (s6q :unspecified s6t)
            (author :full-affirmative s7a)
            (s7a :full-affirmative s7b)
            (author :full-affirmative s8a)
            (s8a :full-affirmative s8r)
            (author :full-negative s9a)
            (s9a :unspecified s9e)
            (author :full-affirmative s10a)
            (s10a :full-negative s10c)
            (s10a :full-negative s10g)
            (author :full-affirmative s11b)
            (author :full-negative s11v)
            (author :full-affirmative s11z)
            (s11z :full-affirmative s11z3)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (s12e :unspecified s12g)
            (author :full-affirmative s13b)
            (s13b :full-negative s13d)
            (author :full-affirmative s13k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s10p)
            (s5e :same-entity s6p)
            (s1d :same-entity s3d)
            (s3d :same-entity s4d)
            (s1f :same-entity s3f)
            (s3f :same-entity s4g)
            (s5b :same-entity s6r)
            (s11t :same-entity s11w)))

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
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣 ... (11 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 教宗; 教宗 :mod 天主教; 祝福-01 :ARG1 结合-02; 结合-02; 结合-02 :ARG0 伴侣; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 受到-02; 受到-02; 受到-02 :ARG0 implicit-argument ... (11 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻 ... (17 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :quote 重申-01 ... (17 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马 ... (1 more)
  you have, the gold does not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 教宗; 宣布-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 下; 下; 下 :op1 情况 ... (14 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual ... (18 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 下; 下; 下 :op1 情况; 祝福-01 :aspect performance ... (30 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 发布-01 :ARG0 country; country; country :name name; 批准-02 :aspect performance; 批准-02 :temporal date-entity ... (28 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 教宗; 批准-01 :ARG1 文件; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; 发布-01 :aspect performance; 批准-01 :temporal date-entity ... (21 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance ... (2 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG1 标志; identity-91; identity-91 :ARG2 and; 人; 人 :quant 所有; 所有 ... (13 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一 ... (5 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 表示-01 :ARG1 视为-01; 视为-01; 视为-01 :ARG0 government-organization; 视为-01 :ARG1 婚姻; 视为-01 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视为-01 :mod 仍然; 视为-01 :quote 表示-01; 视为-01 :aspect state ... (1 more)
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (13 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "（"; name :op3 "Víctor"; name :op4 "Manuel"; name :op5 "Fernández"; name :op6 "）"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 部; 部; 部 :mod 教义; have-org-role-91 :ARG3 部长; identity-91 :ARG1 individual-person ... (8 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :temporal 事先; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 分析 :mod 彻底; implicit-predicate :aspect performance; 要求-02 :place 声明 ... (3 more)
  you have, the gold does not: 要求-02 :ARG0 implicit-argument; implicit-argument; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :ARG1 道德; 分析-01 :mod 彻底; 要求-02 :temporal 事先; 要求-02 :source 声明; 声明 :mod 这; 这 ... (4 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :cause 祝福-01; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 表示-01; 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 祝福-01 :quote 表示-01; 表示-01 :aspect performance; have-reason-91 :ARG2 祝福-01; 祝福-01 :quote 表示-01
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; and :op2 执行-01; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; and :op3 请求-01 ... (23 more)
  you have, the gold does not: 仪式 :quant 1; 仪式 :unit 种; 种; or :op1 祈祷-01; 祈祷-01; or :op2 祈求-01; 祈求-01; identity-91 :place 天主教堂; 天主教堂; identity-91 :frequency 通常; 执行-01 :ARG1 identity-91; 执行-01 :aspect habitual; 请求-01 :ARG0 identity-91; 请求-01 :ARG0 神父 ... (19 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 教义 :mod 某些; 改变-01 :aspect performance ... (3 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01; 吸引-02 :medium 改变-01; 改变-01 :ARG0 individual-person ... (3 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; and :op2 吸引; 吸引; 吸引 :mod 同性; contrast-91 :ARG2 identity-91; identity-91 :ARG1 性行为; 性行为 ... (2 more)
  you have, the gold does not: implicit-argument; implicit-argument :example but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引-01; 吸引-01; 吸引-01 :mod 同性; identity-91 :quote 教导-01; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :ARG1 行为; 行为 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1)); (author :full-affirmative 获得-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (获得-01(s1) :before 受到-02(s1)); (individual-person(s1) :neutral-affirmative 祝福-01(s1)); (individual-person(s1) :full-negative 受到-02(s1)); (individual-person(s1) :unspecified 获得-01(s1)); (document-creation-time :before 重申-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (individual-person(s2) :full-affirmative identity-91(s2)); (individual-person(s2) :full-negative 进行-04(s2)); (individual-person(s2) :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (individual-person(s3) :full-affirmative 允许-01(s3)); (individual-person(s3) :neutral-affirmative 祝福-01(s3)); (individual-person(s3) :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (伴侣(s1) :same-entity 伴侣(s3)); (祝福-01(s1) :same-event 祝福-01(s3)); (document-creation-time :before 表示-01(s4)); (root :modal author); (author :full-affirmative 表示-01(s4)); (government-organization(s4) :full-affirmative 允许-01(s4)); (government-organization(s4) :neutral-affirmative 祝福-01(s4)) ... (75 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :aspect performance; 认为-01 :ARG0 person; 受到-01 :ARG1 考究 ... (6 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 教宗; 教宗 :mod 天主教; 祝福-01 :aspect state; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 implicit-argument; implicit-argument; 受到-01 :ARG1 考究-01; 考究-01; 考究-01 :mod 道德 ... (6 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻 ... (16 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state ... (13 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :temporal 下; 下; 下 :op1 情况; 祝福-01 :quote 宣布-01 ... (13 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual ... (16 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :temporal 下; 下; 下 :op1 情况; 祝福-01 :quote 表示-01 ... (29 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 发布-01 :ARG0 country; country; country :name name; 批准-02 :aspect performance; 批准-02 :temporal date-entity ... (38 more)
  you have, the gold does not: 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 教宗; 批准-01 :ARG1 文件; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; 宣布-01 :ARG0 文件; 宣布-01 :ARG1 变化; and :op1 阻止-02 ... (23 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance ... (2 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 标志 :topic and; 人; 人 :quant 所有; 所有; 成为-01 :quote 表示-01; 表示-01 :aspect performance ... (11 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一 ... (5 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 implicit-argument; implicit-argument; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :quote 表示-01 ... (2 more)
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and :op2 总-主教; 总-主教 ... (12 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 :ARG2 and; 部长 :mod 部; 部; 部 :mod 教义; and :op2 主教; 主教; 主教 :mod 总; 总; 教义; 教义 :possessor 教会 ... (2 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 接受-01 :aspect performance; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance; 要求-02 :place 声明 ... (1 more)
  you have, the gold does not: 接受-01 :ARG1 人; 接受-01 :ARG1 祝福-01; 祝福-01; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 要求-02 :source 声明; 要求-02 :aspect state
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :quote 表示-01; 祝福-01 :aspect state; have-reason-91 :ARG2 祝福-01; 祝福-01 :quote 表示-01; 祝福-01 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; and :op2 执行-01; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; and :op3 请求-01; 请求-01 :ARG0 s11x8; s11x8 ... (21 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 执行-01 :ARG1 仪式; 执行-01 :ARG2 请求-01; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01; 仪式 :frequency 通常; identity-91 :place 天主教堂; 天主教堂; and :op2 but-91; 改变-01 :ARG0 天主教堂; 天主教堂; 立场 :possessor 天主教堂; 改变-01 :aspect performance ... (14 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 教义 :mod 某些; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; person :refer-person 3rd; person :refer-number singular; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 吸引-02 :manner 改变-01; 改变-01 :ARG0 person ... (4 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; contrast-91 :ARG2 identity-91; 教导-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 identity-91; identity-91 :ARG1 吸引; have-mod-91 :ARG1 吸引; have-mod-91; have-mod-91 :ARG2 同性恋者; 同性恋者; implicit-argument :example 教导-01; implicit-argument; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1)); (author :full-affirmative 获得-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :unspecified 祝福-01(s1)); (认为-01(s1) :full-negative 受到-01(s1)); (批准-01(s1) :after 重申-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (重申-01(s2) :full-affirmative identity-91(s2)); (重申-01(s2) :full-negative 进行-01(s2)); (重申-01(s2) :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (重申-01(s2) :after 宣布-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (宣布-01(s3) :unspecified 允许-01(s3)); (宣布-01(s3) :unspecified 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (伴侣(s1) :same-entity 伴侣(s3)); (宣布-01(s3) :after 表示-01(s4)); (root :modal author); (author :full-affirmative 表示-01(s4)); (表示-01(s4) :full-affirmative 允许-01(s4)); (表示-01(s4) :neutral-affirmative 祝福-01(s4)); (表示-01(s4) :full-negative 成为-01(s4)); (表示-01(s4) :full-negative 联系-02(s4)); (神父(s3) :same-entity 神父(s4)) ... (56 more)

## Practice document 7 (zh-t0015)

The document, one sentence per line: the sentence number, a tab, its words.

1	随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。
2	面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。
3	随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。
4	面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。
5	部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。
6	有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。
7	冬至 广州 温 3.3 °C 至 12 °C 。
8	广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。
9	面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。
10	教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。
11	强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。
12	广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 宜 提供 学生 热饮 以 避寒 ，
13	宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。
14	专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。
15	而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。
16	教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。
17	泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。
18	专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1x / 袭击-01
        :ARG0 (s1c / 寒潮
            :mod (s1r / 罕见)
            :ARG1-of (s1d / 带来-01
                :ARG0 (s1e / 当日
                    :mod (s1f / 冬至))
                :aspect performance))
        :ARG1 (s1g / province
            :name (s1n / name :op1 "广东"))
        :aspect performance)
    :op2 (s1j / 下降-02
        :ARG0 (s1q / 气温
            :place (s1k / city
                :name (s1n2 / name :op1 "广州")))
        :ARG1 (s1t / temperature-quantity
            :quant 3.3
            :unit (s1u / 度))
        :manner (s1v / 急骤)
        :aspect performance)
    :op3 (s1w / 打破-01
        :ARG0 s1j
        :ARG1 (s1y / 纪录
            :temporal (s1z / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 面对-01
        :ARG1 (s2c / 学生
            :ARG0-of (s2d / 返校-01
                :ord (s2e / ordinal-entity :value 1)
                :place (s2f / 环境
                    :mod (s2g / 严寒))
                :aspect performance))
        :aspect state)
    :op2 (s2h / 强制-01
        :ARG0 (s2i / 学校)
        :ARG1 (s2j / 学生)
        :ARG2 (s2k / 穿-01
            :ARG0 s2j
            :ARG1 (s2l / 校服)
            :place (s2m / 下
                :op1 (s2n / 寒潮))
            :aspect performance)
        :aspect performance)
    :op3 (s2o / 引发-01
        :ARG0 s2h
        :ARG1 (s2p / 关注-01
            :mod (s2q / 广泛)
            :aspect state)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3b / 地
        :example (s3c / and
            :op1 (s3d / city
                :name (s3e / name :op1 "广州")
                :place (s3f / province
                    :name (s3g / name :op1 "广东")))
            :op2 (s3h / 等)))
    :ARG1 (s3i / 温
        :ARG1-of (s3j / have-degree-91
            :ARG2 (s3k / 低)
            :ARG3 (s3l / 最))
        :temporal (s3m / 今年))
    :reason (s3n / 寒潮
        :mod (s3o / 南方)
        :ARG1-of (s3p / 带来-01
            :ARG0 (s3q / 积雪)
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 发出-01
        :ARG0 (s4c / 部门
            :mod (s4d / 教育)
            :place (s4e / 地
                :quant (s4f / 多)))
        :ARG1 (s4g / 提醒-01
            :ARG0 s4c
            :aspect performance)
        :temporal (s4h / 面对-01
            :ARG0 s4c
            :ARG1 (s4i / 学生
                :ARG0-of (s4j / 返校-01
                    :ord (s4k / ordinal-entity :value 1)
                    :place (s4l / 天气
                        :mod (s4m / 寒冷))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op2 (s4n / 要求-02
        :ARG0 s4c
        :ARG1 (s4o / 学校)
        :ARG2 (s4p / 强迫-01
            :ARG0 s4o
            :ARG1 s4i
            :ARG2 (s4q / 穿-01
                :ARG0 s4i
                :ARG1 (s4r / 校服)
                :aspect performance)
            :polarity -
            :aspect performance)
        :aspect performance)
    :op3 (s4s / 重视-01
        :ARG0 s4c
        :ARG1 (s4t / 安全
            :possessor s4i)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :ARG0 (s5d / 小学
                :quant (s5e / 部分))
            :ARG2 (s5f / 穿-01
                :ARG1 (s5g / 校服)
                :manner (s5h / 外))
            :polarity -
            :aspect state)
        :op2 (s5i / 提供-01
            :ARG0 (s5j / 校)
            :ARG1 (s5k / 保暖服)
            :aspect performance))
    :ARG2 (s5l / 投诉-01
        :ARG0 (s5m / 家长
            :mod (s5n / 中学生))
        :ARG1 (s5o / and
            :op1 (s5p / 强制-01
                :ARG0 (s5q / 初中)
                :ARG1 (s5r / 外套)
                :ARG2 (s5s / 穿-01
                    :ARG1 (s5t / 校服)
                    :aspect performance)
                :aspect state)
            :op2 (s5u / 保暖-01
                :manner (s5v / 难)
                :aspect state))
        :mod (s5w / 也)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6b / 学生)
    :ARG1 (s6c / and
        :op1 (s6d / 要求-02
            :ARG0 (s6e / 学校)
            :ARG2 (s6f / 着-01
                :ARG1 (s6g / 外套
                    :mod (s6h / 校服))
                :place (s6i / 外)
                :quote s6a
                :aspect performance)
            :quote s6a
            :aspect state)
        :op2 (s6j / 酷似-01
            :ARG0 (s6k / 学生
                :quant (s6l / 许多))
            :ARG1 (s6m / 人
                :mod (s6n / 轮胎))
            :quote s6a
            :aspect state))
    :manner (s6o / 发-01
        :ARG0 s6b
        :ARG1 (s6p / 视频)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7b / 温
        :place (s7c / city
            :name (s7d / name :op1 "广州"))
        :temporal (s7e / 冬至))
    :ARG2 (s7f / value-interval
        :op1 (s7g / temperature-quantity
            :quant 3.3
            :unit (s7h / °C))
        :op2 (s7i / temperature-quantity
            :quant 12
            :unit (s7j / °C)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8b / 教育局
        :place (s8c / city
            :name (s8d / name :op1 "广州" :op2 "市")))
    :ARG1 (s8e / 强制-01
        :ARG1 (s8f / 学生)
        :ARG2 (s8g / 穿-01
            :ARG0 s8f
            :ARG1 (s8h / 校服)
            :manner (s8i / 统一)
            :purpose (s8j / 返校-01
                :ARG0 s8f
                :aspect performance)
            :aspect performance)
        :polarity -
        :quote s8a
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 回应-01
    :ARG0 (s9b / 教育局
        :place (s9c / city
            :name (s9d / name :op1 "广州" :op2 "市")))
    :ARG2 (s9e / and
        :op1 (s9f / 提醒-01
            :ARG0 s9b
            :ARG1 (s9g / 学校)
            :ARG2 (s9h / 重视-01
                :ARG0 s9g
                :ARG1 (s9i / 安全)
                :quote s9a
                :aspect state)
            :mod (s9j / 已)
            :quote s9a
            :aspect performance)
        :op2 (s9k / and-but
            :op1 (s9l / 强制-01
                :ARG0 s9b
                :ARG2 (s9m / 校服)
                :polarity -
                :quote s9a
                :aspect state)
            :op2 (s9n / 促进-01
                :ARG0 s9b
                :ARG1 (s9o / 做好-01
                    :ARG0 (s9p / 学生)
                    :ARG1 (s9q / and
                        :op1 (s9r / 防-01
                            :ARG1 (s9s / 寒))
                        :op2 (s9t / 保暖-01)))
                :quote s9a
                :aspect performance)))
    :temporal (s9u / 面对-01
        :ARG0 s9b
        :ARG1 (s9v / 情况
            :mod (s9w / 此))
        :aspect state)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 专家
        :mod (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / have-mod-91
            :ARG1 (s10f / 幅度
                :mod (s10g / 下跌-01
                    :ARG0 (s10h / 气温
                        :place (s10i / 地区
                            :mod (s10j / 南方))
                        :temporal (s10k / 今年))
                    :aspect process))
            :ARG2 (s10l / 壮观)
            :quote s10a
            :aspect state)
        :op2 (s10m / 感冒-01
            :ARG0 (s10n / 生
                :ARG0-of (s10o / 返校-01
                    :aspect performance)
                :ord (s10p / ordinal-entity :value 1)
                :unit (s10q / 批))
            :mod (s10r / 易)
            :quote s10a
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG2 (s11d / 校服)
            :aspect state)
        :ARG1 (s11e / 安全)
        :aspect state)
    :op2 (s11f / 指引-01
        :ARG0 (s11g / 部门
            :mod (s11h / 教育))
        :ARG1 (s11i / 学校)
        :ARG2 (s11j / have-mod-91
            :ARG1 (s11k / 生命)
            :ARG2 (s11l / 至上))
        :aspect performance)
    :op3 (s11m / 着重-01
        :ARG0 s11g
        :ARG1 (s11n / 体验-01
            :ARG0 (s11o / 学生)
            :ARG1 (s11p / 安全)
            :aspect state)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / 教育局
        :place (s12c / city
            :name (s12d / name :op1 "广州")))
    :temporal (s12e / date-entity :day 22)
    :ARG1 (s12f / and
        :op1 (s12g / and-but
            :op1 (s12h / 提醒-01
                :ARG0 s12b
                :ARG1 (s12i / 学校
                    :mod (s12j / 各))
                :ARG2 (s12k / 提醒-01
                    :ARG0 s12i
                    :ARG1 (s12l / 学生)
                    :ARG2 (s12m / 注意-01
                        :ARG0 s12l
                        :ARG1 (s12n / 保暖-01))
                    :temporal (s12o / 时
                        :op1 (s12p / 通知-02
                            :ARG0 s12i
                            :ARG1 s12l
                            :ARG2 (s12q / 返校-01)))
                    :quote s12a
                    :aspect performance)
                :quote s12a
                :aspect performance)
            :op2 (s12r / 强制-01
                :ARG0 s12i
                :ARG1 s12l
                :ARG2 (s12s / 穿-01
                    :ARG0 s12l
                    :ARG1 (s12t / 校服)
                    :aspect performance)
                :polarity -
                :quote s12a
                :aspect performance))
        :op2 (s12u / 提供-01
            :ARG0 s12i
            :ARG1 (s12v / 热饮)
            :ARG2 s12l
            :purpose (s12w / 避寒-01)
            :mod (s12x / 也)
            :quote s12a
            :aspect performance))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :ARG0 (s13b / 学校
        :quant (s13c / 多)
        :unit (s13d / 所)
        :place (s13e / city
            :name (s13f / name :op1 "宁波")))
    :ARG1 (s13g / 穿-01
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :polarity -
        :temporal (s13j / 近期)
        :purpose (s13k / and
            :op1 (s13l / 上课-01)
            :op2 (s13m / 下课-01))
        :quote s13a
        :aspect habitual)
    :mod (s13n / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / have-mod-91
            :ARG1 (s14e / 速度
                :mod (s14f / 降温-01
                    :ARG1 (s14g / 地区
                        :mod (s14h / 南方))
                    :temporal (s14i / 今年)
                    :aspect process))
            :ARG2 (s14j / 异常)
            :quote s14a
            :aspect state)
        :op2 (s14k / 感冒-01
            :ARG0 (s14l / 学生
                :ARG0-of (s14m / 体验-01
                    :ARG1 (s14n / 寒冬)
                    :ord (s14o / ordinal-entity :value 1)
                    :unit (s14p / 批)
                    :aspect performance))
            :mod (s14q / 容易)
            :quote s14a
            :aspect state))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 习惯-01
        :ARG0 (s15c / 中学
            :quant (s15d / 部分))
        :ARG1 (s15e / 强制-01
            :ARG0 s15c
            :ARG2 (s15f / 校服)
            :aspect habitual)
        :temporal (s15g / 过去)
        :aspect state)
    :op2 (s15h / 令-01
        :ARG0 s15e
        :ARG1 (s15i / 学生)
        :ARG2 (s15j / 保暖-01
            :ARG0 s15i
            :mod (s15k / 难以)
            :place (s15l / 天气
                :mod (s15m / 严寒))
            :aspect state)
        :aspect state))

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16b / 部门
        :mod (s16c / 教育))
    :ARG2 (s16d / 为-02
        :ARG0 (s16e / 安全
            :possessor (s16f / 学生))
        :ARG1 (s16g / 任务
            :mod (s16h / 首要))
        :cause (s16i / 安排-01
            :ARG1 (s16j / 学校)
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / 教育局
            :place (s17d / city
                :name (s17e / name :op1 "泉州")))
        :ARG1 (s17f / 通知)
        :mod (s17g / 也)
        :aspect performance)
    :op2 (s17h / 禁止-01
        :ARG0 s17c
        :ARG1 (s17i / 强迫-01
            :ARG0 (s17j / 校方)
            :ARG1 (s17k / 学生)
            :ARG2 (s17l / 穿-01
                :ARG0 s17k
                :ARG1 (s17m / 校服)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s17n / 保障-01
        :ARG0 (s17o / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17p / 防护-01
            :ARG0 s17k
            :manner (s17q / 足)
            :temporal (s17r / 及时)
            :place (s17s / 下
                :op1 (s17t / 情况
                    :ARG1-of (s17u / 经历-01
                        :ARG0 s17k
                        :ARG1 (s17v / 寒潮)
                        :polarity -
                        :mod (s17w / 久)
                        :aspect state)))
            :aspect performance)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / 有利于-00
        :ARG0 (s18d / or
            :op1 (s18e / 延后-01
                :ARG0 (s18f / 学校)
                :ARG1 (s18g / 日期
                    :mod (s18h / 返校-01))
                :manner (s18i / 适度)
                :aspect performance)
            :op2 (s18j / 安排-02
                :ARG0 s18f
                :ARG2 (s18k / 返校-01
                    :manner (s18l / 分批)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s18m / 适应-01
            :ARG0 (s18n / 学生)
            :aspect process)
        :mod (s18o / 均)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :overlap s1j)
               (s1j :overlap s1w)
               (s1x :after s2h)
               (s2h :after s2o)
               (document-creation-time :before s3a)
               (s3a :after s4b)
               (s4b :after s4n)
               (s4n :after s4s)
               (s4b :after s5c)
               (s5c :after s5l)
               (s5l :after s6a)
               (document-creation-time :overlap s7a)
               (s6a :after s8a)
               (s8a :after s9a)
               (s9a :after s10a)
               (document-creation-time :overlap s10e)
               (document-creation-time :overlap s10m)
               (s10a :after s11f)
               (document-creation-time :overlap s11b)
               (s11f :after s12a)
               (s12a :after s13a)
               (s13a :after s14a)
               (document-creation-time :overlap s14k)
               (document-creation-time :before s15b)
               (document-creation-time :overlap s15h)
               (s14a :after s16a)
               (s16a :after s17b)
               (s17b :after s17h)
               (s17h :after s17n)
               (s17n :after s18a))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1j)
            (author :full-affirmative s1w)
            (author :full-affirmative s2b)
            (author :full-affirmative s2h)
            (author :full-affirmative s2o)
            (author :full-affirmative s3a)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4h)
            (author :full-affirmative s4n)
            (s4n :unspecified s4p)
            (author :full-affirmative s4s)
            (author :full-affirmative s5c)
            (author :full-affirmative s5i)
            (author :full-affirmative s5l)
            (author :full-affirmative s5p)
            (author :partial-negative s5u)
            (author :full-affirmative s6a)
            (s6a :full-affirmative s6d)
            (s6a :full-affirmative s6j)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (s8a :full-negative s8e)
            (author :full-affirmative s9a)
            (s9a :full-affirmative s9f)
            (s9a :full-negative s9l)
            (s9a :full-affirmative s9n)
            (author :full-affirmative s10a)
            (s10a :full-affirmative s10e)
            (s10a :partial-affirmative s10m)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11f)
            (author :full-affirmative s11m)
            (author :full-affirmative s12a)
            (s12a :full-affirmative s12h)
            (s12h :unspecified s12k)
            (s12a :full-negative s12r)
            (s12a :full-affirmative s12u)
            (author :full-affirmative s13a)
            (author :neutral-negative s13g)
            (author :full-affirmative s14a)
            (s14a :full-affirmative s14d)
            (s14a :partial-affirmative s14k)
            (author :full-affirmative s15b)
            (author :neutral-affirmative s15h)
            (author :full-affirmative s16a)
            (s16a :unspecified s16d)
            (author :full-affirmative s17b)
            (author :full-affirmative s17h)
            (author :full-affirmative s17n)
            (author :full-affirmative s18a)
            (s18a :neutral-affirmative s18c))
    :coref ((s2c :same-entity s4i)
            (s4i :same-entity s8f)
            (s8f :same-entity s9p)
            (s2l :same-entity s4r)
            (s4r :same-entity s5g)
            (s8b :same-entity s9b)
            (s9b :same-entity s12b)
            (s10b :same-entity s14b)
            (s14b :same-entity s18b)
            (s10n :same-entity s14l)
            (s4c :same-entity s11g)
            (s4c :same-entity s16b)
            (s4o :same-entity s9g)
            (s9g :same-entity s12i)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1x / 袭击-01
        :ARG0 (s1h / 寒潮
            :mod (s1r / 罕见)
            :ARG1-of (s1d / 带来-01
                :temporal (s1j / 当日
                    :mod (s1e / 冬至))
                :aspect performance))
        :ARG1 (s1g / province
            :name (s1n / name :op1 "广东"))
        :aspect performance)
    :op2 (s1y / 下跌-02
        :ARG0 (s1q / 气温
            :possessor (s1c / city
                :name (s1n2 / name :op1 "广州" :op2 "市")))
        :ARG1 (s1u / temperature-quantity
            :quant 3.3
            :unit (s1v / 度))
        :manner (s1m / 急骤)
        :aspect performance)
    :op3 (s1z / 打破-01
        :ARG1 (s1k / 纪录
            :temporal (s1t / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2c / 引发-01
    :ARG0 (s2q / 强制-01
        :ARG0 (s2s / 学校
            :quant (s2y / 有))
        :ARG1 (s2t / 学生)
        :ARG2 (s2w / 穿-01
            :ARG0 s2t
            :ARG1 (s2f / 校服)
            :place (s2d / 下
                :op1 (s2h / 寒潮))
            :aspect performance)
        :temporal (s2m / 面对-01
            :ARG0 s2s
            :ARG1 (s2x / 学生
                :ARG0-of (s2r / 返校-01
                    :ord (s2o / ordinal-entity :value 1)
                    :place (s2p / 中
                        :op1 (s2e / 环境
                            :mod (s2n / 严寒)))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :ARG1 (s2g / 关注
        :mod (s2k / 广泛))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3p / 地
        :example (s3x / and
            :op1 (s3g / province
                :name (s3n / name :op1 "广东"))
            :op2 (s3c / city
                :name (s3n2 / name :op1 "广州"))
            :op3 (s3e / 等)))
    :ARG1 (s3w / 温
        :ARG1-of (s3v / have-degree-91
            :ARG2 (s3l / 低)
            :ARG3 (s3z / 最))
        :temporal (s3y / 今年))
    :reason (s3h / 寒潮
        :mod (s3m / 南方)
        :ARG1-of (s3d / 带来-01
            :ARG0 (s3j / 积雪)
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / 发出-01
        :ARG0 (s4b / 部门
            :mod (s4j / 教育)
            :place (s4d / 地
                :quant (s4q / 多)))
        :ARG1 (s4k / 提醒-01
            :aspect performance)
        :temporal (s4m / 面对-01
            :ARG0 s4b
            :ARG1 (s4x / 学生
                :ARG0-of (s4r / 返校-01
                    :ord (s4o / ordinal-entity :value 1)
                    :place (s4p / 中
                        :op1 (s4w / 天气
                            :mod (s4c / 寒冷)))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op2 (s4y / 要求-02
        :ARG0 s4b
        :ARG1 (s4s / 学校)
        :ARG2 (s4z / and
            :op1 (s4f / 强迫-01
                :polarity -
                :ARG0 s4s
                :ARG1 (s4t / 学生)
                :ARG2 (s4u / 穿-01
                    :ARG0 s4t
                    :ARG1 (s4g / 校服)
                    :aspect performance)
                :aspect performance)
            :op2 (s4h / 重视-01
                :ARG0 s4s
                :ARG1 (s4i / 安全
                    :possessor s4t)
                :aspect state))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5c / 强制-01
            :polarity -
            :ARG0 (s5s / 小学
                :quant (s5q / 部分))
            :ARG2 (s5w / 穿-01
                :ARG1 (s5f / 校服)
                :manner (s5m / 外)
                :aspect performance)
            :aspect state)
        :op2 (s5d / 提供-01
            :ARG0 (s5x / 校
                :quant (s5y / 有))
            :ARG1 (s5z / 保暖服)
            :aspect performance))
    :ARG2 (s5e / 投诉-01
        :mod (s5k / 也)
        :ARG0 (s5g / 家长
            :ARG3-of (s5r / have-rel-role-91
                :ARG2 (s5h / 中学生)))
        :ARG1 (s5i / and
            :op1 (s5j / 强制-01
                :ARG0 (s5n / 初中)
                :ARG1 (s5o / 外套)
                :ARG2 (s5p / 穿-01
                    :ARG1 (s5f2 / 校服)
                    :aspect performance)
                :aspect state)
            :op2 (s5t / 保暖-01
                :mod (s5u / 难)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6s / 学生
        :quant (s6y / 有))
    :manner (s6b / 发-01
        :ARG0 s6s
        :ARG1 (s6v / 视频)
        :aspect performance)
    :ARG1 (s6c / and
        :op1 (s6d / 要求-02
            :ARG0 (s6x / 学校)
            :ARG2 (s6e / 着-01
                :ARG1 (s6f / 外套
                    :mod (s6g / 校服))
                :manner (s6h / 外)
                :quote s6a
                :aspect performance)
            :quote s6a
            :aspect state)
        :op2 (s6i / 酷似-01
            :ARG0 (s6j / 学生
                :quant (s6k / 许多))
            :ARG1 (s6l / 人
                :mod (s6m / 轮胎))
            :quote s6a
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7w / 温
        :place (s7c / city
            :name (s7n / name :op1 "广州"))
        :temporal (s7d / 冬至))
    :ARG2 (s7v / value-interval
        :op1 (s7a / temperature-quantity
            :quant 3.3
            :unit (s7u / °C))
        :op2 (s7b / temperature-quantity
            :quant 12
            :unit (s7u2 / °C)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8o / government-organization
        :name (s8n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8b / 要求-02
        :polarity -
        :mode imperative
        :ARG1 (s8s / 学生)
        :ARG2 (s8w / 穿-01
            :ARG0 s8s
            :ARG1 (s8f / 校服)
            :manner (s8u / 统一)
            :purpose (s8r / 返校-01
                :ARG0 s8s
                :quote s8a
                :aspect performance)
            :quote s8a
            :aspect performance)
        :manner (s8m / 强制)
        :quote s8a
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 回应-01
    :ARG0 (s9o / government-organization
        :name (s9n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :temporal (s9m / 面对-01
        :ARG1 (s9q / 情况
            :mod (s9t / 此))
        :aspect state)
    :ARG2 (s9b / and
        :op1 (s9c / 提醒-01
            :mod (s9d / 已)
            :ARG0 s9o
            :ARG1 (s9s / 学校)
            :ARG2 (s9e / 重视-01
                :ARG0 s9s
                :ARG1 (s9f / 安全)
                :quote s9a
                :aspect state)
            :quote s9a
            :aspect performance)
        :op2 (s9g / and-but
            :op1 (s9h / 要求-02
                :polarity -
                :ARG0 s9o
                :ARG1 (s9i / 校服)
                :manner (s9j / 强制)
                :quote s9a
                :aspect state)
            :op2 (s9k / 促进-01
                :ARG0 s9o
                :ARG1 (s9l / 做好-01
                    :ARG0 (s9p / 学生)
                    :ARG1 (s9r / and
                        :op1 (s9u / 防寒-01
                            :aspect state)
                        :op2 (s9v / 保暖-01
                            :aspect state))
                    :quote s9a
                    :aspect performance)
                :quote s9a
                :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10e / 专家
        :mod (s10j / 教育))
    :ARG1 (s10b / and
        :op1 (s10c / 壮观-01
            :ARG0 (s10d / 幅度
                :mod (s10f / 下跌-01
                    :ARG0 (s10g / 气温
                        :place (s10h / 地区
                            :mod (s10i / 南方)))
                    :temporal (s10k / 今年)
                    :quote s10a
                    :aspect process))
            :quote s10a
            :aspect state)
        :op2 (s10l / 感冒-01
            :ARG0 (s10m / 学生
                :ARG0-of (s10n / 返校-01
                    :quote s10a
                    :aspect performance)
                :ord (s10o / ordinal-entity :value 1)
                :unit (s10p / 批))
            :mod (s10q / 易)
            :quote s10a
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG1 (s11d / 校服)
            :aspect state)
        :ARG1 (s11e / 安全)
        :aspect state)
    :op2 (s11f / 指引-01
        :ARG0 (s11g / 部门
            :mod (s11h / 教育))
        :ARG1 (s11i / 学校)
        :ARG2 (s11j / 着重-01
            :ARG0 s11i
            :ARG1 (s11k / 体验-01
                :ARG0 (s11l / 学生)
                :ARG1 (s11m / 安全))
            :manner (s11n / 至上-01
                :ARG0 (s11o / 生命))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12o / government-organization
        :name (s12n / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12b / and
        :op1 (s12c / 提醒-01
            :ARG0 s12o
            :ARG1 (s12s / 学校
                :mod (s12e / 各))
            :ARG2 (s12f / and-but
                :op1 (s12g / 提醒-01
                    :ARG0 s12s
                    :ARG1 (s12t / 学生)
                    :ARG2 (s12h / 注意-01
                        :ARG0 s12t
                        :ARG1 (s12i / 保暖-01
                            :aspect state)
                        :quote s12a
                        :aspect performance)
                    :mod (s12v / 应)
                    :quote s12a
                    :aspect performance)
                :op2 (s12j / 要求-02
                    :polarity -
                    :ARG0 s12s
                    :ARG1 s12t
                    :ARG2 (s12k / 穿-01
                        :ARG0 s12t
                        :ARG1 (s12l / 校服)
                        :mod (s12w / 必须)
                        :quote s12a
                        :aspect performance)
                    :quote s12a
                    :aspect state))
            :temporal (s12m / 时
                :op1 (s12p / 通知-02
                    :ARG0 s12s
                    :ARG2 (s12r / 返校-01
                        :aspect performance)
                    :aspect performance))
            :quote s12a
            :aspect performance)
        :op2 (s12u / 提供-01
            :mod (s12x / 也)
            :mod (s12y / 宜)
            :ARG0 s12s
            :ARG1 (s12z / 热饮)
            :ARG2 s12t
            :purpose (s12q / 避寒-01
                :ARG0 s12t
                :aspect performance)
            :quote s12a
            :aspect performance))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :ARG0 (s13s / 学校
        :quant (s13q / 多)
        :unit (s13u / 所)
        :place (s13c / city
            :name (s13n / name :op1 "宁波")))
    :mod (s13m / 同样)
    :ARG1 (s13b / 穿-01
        :polarity -
        :ARG0 (s13t / 学生)
        :ARG1 (s13f / 校服)
        :purpose (s13g / and
            :op1 (s13h / 上课-01
                :aspect performance)
            :op2 (s13i / 下课-01
                :aspect performance))
        :temporal (s13j / 近期)
        :quote s13a
        :aspect performance)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14e / 专家)
    :ARG1 (s14b / and
        :op1 (s14c / 异常-01
            :ARG0 (s14d / 速度
                :mod (s14f / 降温-01
                    :ARG0 (s14g / 地区
                        :mod (s14h / 南方))
                    :temporal (s14i / 今年)
                    :quote s14a
                    :aspect process))
            :quote s14a
            :aspect state)
        :op2 (s14j / 感冒-01
            :ARG0 (s14k / 学生
                :ARG0-of (s14l / 体验-01
                    :ARG1 (s14m / 寒冬)
                    :quote s14a
                    :aspect performance)
                :ord (s14n / ordinal-entity :value 1)
                :unit (s14o / 批))
            :mod (s14p / 容易)
            :quote s14a
            :aspect state))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 令-01
    :ARG0 (s15b / 习惯-01
        :ARG0 (s15c / 中学
            :quant (s15d / 部分))
        :ARG1 (s15e / 强制-01
            :ARG1 (s15f / 校服)
            :aspect habitual)
        :temporal (s15g / 过去)
        :aspect habitual)
    :ARG1 (s15h / 学生)
    :ARG2 (s15i / 保暖-01
        :ARG0 s15h
        :place (s15j / 中
            :op1 (s15k / 天气
                :mod (s15l / 严寒)))
        :mod (s15m / 难以)
        :aspect state)
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16o / 部门
        :mod (s16j / 教育))
    :ARG1 (s16s / 学校)
    :ARG2 (s16b / 为-02
        :ARG0 (s16c / 安全
            :possessor (s16t / 学生))
        :ARG1 (s16d / 任务
            :mod (s16e / 首要))
        :cause (s16f / 安排-01
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17o / government-organization
            :name (s17n / name :op1 "泉州" :op2 "教育局"))
        :mod (s17m / 也)
        :ARG1 (s17c / 通知)
        :aspect performance)
    :op2 (s17d / 禁止-01
        :ARG0 s17o
        :ARG1 (s17e / 强迫-01
            :ARG0 (s17f / 校方)
            :ARG1 (s17g / 学生)
            :ARG2 (s17h / 穿-01
                :ARG0 s17g
                :ARG1 (s17i / 校服)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s17j / 保障-01
        :ARG0 (s17k / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17l / 做足-00
            :ARG0 (s17p / 学生)
            :ARG1 (s17q / 防护-01
                :aspect performance)
            :manner (s17r / 及时)
            :place (s17s / 下
                :op1 (s17t / 情况
                    :mod (s17u / 经历-01
                        :polarity -
                        :ARG0 s17p
                        :ARG1 (s17v / 寒潮)
                        :duration (s17w / 久)
                        :aspect performance)))
            :aspect performance)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 建议-01
        :ARG0 (s18e / 专家)
        :ARG1 (s18c / or
            :op1 (s18d / 延后-01
                :ARG0 (s18s / 学校)
                :ARG1 (s18f / 日期
                    :mod (s18g / 返校-01
                        :aspect performance))
                :manner (s18h / 适度)
                :quote s18b
                :aspect performance)
            :op2 (s18i / 安排-02
                :ARG0 s18s
                :ARG2 (s18j / 返校-01
                    :manner (s18k / 分批)
                    :quote s18b
                    :aspect performance)
                :quote s18b
                :aspect performance))
        :aspect performance)
    :op2 (s18l / 有利于-01
        :mod (s18m / 均)
        :ARG0 (s18n / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s18o / 适应-01
            :ARG0 (s18p / 学生)
            :aspect state)
        :quote s18b
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :overlap s1y)
               (s1y :overlap s1z)
               (s1x :after s2q)
               (s2q :after s3a)
               (s3a :after s4e)
               (s4e :after s5e)
               (s5e :after s6a)
               (s6a :after s8a)
               (s8a :after s9a)
               (s9a :after s10a)
               (s10a :after s12a)
               (s12a :after s13a)
               (s13a :after s14a)
               (s14a :after s16a)
               (s16a :after s17b)
               (s17b :after s18b)
               (document-creation-time :before s12d)
               (s12d :overlap s12a)
               (document-creation-time :before s1t)
               (document-creation-time :overlap s3y)
               (document-creation-time :overlap s10k)
               (document-creation-time :overlap s14i)
               (document-creation-time :before s15g)
               (document-creation-time :overlap s7i)
               (s2m :overlap s2q)
               (s4m :overlap s4e)
               (s9m :overlap s9a))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1y)
            (author :full-affirmative s1z)
            (author :full-affirmative s2q)
            (s2q :unspecified s2w)
            (author :full-affirmative s2c)
            (author :full-affirmative s3a)
            (author :full-affirmative s4e)
            (author :full-affirmative s4b)
            (s4b :full-affirmative s4y)
            (s4y :unspecified s4f)
            (s4y :unspecified s4h)
            (author :full-negative s5c)
            (author :full-affirmative s5d)
            (author :full-affirmative s5g)
            (s5g :full-affirmative s5e)
            (author :full-affirmative s5j)
            (author :full-affirmative s5t)
            (author :full-affirmative s6s)
            (s6s :full-affirmative s6a)
            (s6s :full-affirmative s6d)
            (s6s :full-affirmative s6i)
            (author :full-affirmative s7i)
            (author :full-affirmative s8o)
            (s8o :full-affirmative s8a)
            (s8o :full-negative s8b)
            (author :full-affirmative s9o)
            (s9o :full-affirmative s9a)
            (s9o :full-affirmative s9c)
            (s9c :unspecified s9e)
            (s9o :full-negative s9h)
            (s9o :full-affirmative s9k)
            (s9k :unspecified s9l)
            (author :full-affirmative s10e)
            (s10e :full-affirmative s10a)
            (s10e :full-affirmative s10c)
            (s10e :full-affirmative s10l)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11f)
            (s11f :unspecified s11j)
            (author :full-affirmative s12o)
            (s12o :full-affirmative s12a)
            (s12o :full-affirmative s12c)
            (s12c :unspecified s12g)
            (s12g :unspecified s12h)
            (s12o :full-negative s12j)
            (s12o :full-affirmative s12u)
            (author :full-affirmative s13s)
            (s13s :full-affirmative s13a)
            (s13a :neutral-negative s13b)
            (author :full-affirmative s14e)
            (s14e :full-affirmative s14a)
            (s14e :full-affirmative s14c)
            (s14e :full-affirmative s14j)
            (author :neutral-affirmative s15a)
            (author :full-affirmative s15b)
            (s15a :partial-negative s15i)
            (author :full-affirmative s16o)
            (s16o :full-affirmative s16a)
            (s16a :unspecified s16b)
            (author :full-affirmative s17b)
            (author :full-affirmative s17o)
            (s17o :full-affirmative s17d)
            (s17d :unspecified s17e)
            (author :full-affirmative s17j)
            (s17j :unspecified s17l)
            (author :full-affirmative s18e)
            (s18e :full-affirmative s18b)
            (s18b :unspecified s18d)
            (s18b :unspecified s18i)
            (s18e :full-affirmative s18l))
    :coref ((s1c :same-entity s3c)
            (s3c :same-entity s7c)
            (s1g :same-entity s3g)
            (s1h :same-entity s2h)
            (s2h :same-entity s3h)
            (s2f :same-entity s4g)
            (s4g :same-entity s5f)
            (s5f :same-entity s6g)
            (s6g :same-entity s8f)
            (s8f :same-entity s9i)
            (s9i :same-entity s11d)
            (s11d :same-entity s12l)
            (s12l :same-entity s13f)
            (s13f :same-entity s15f)
            (s15f :same-entity s17i)
            (s2s :same-entity s4s)
            (s4s :same-entity s9s)
            (s9s :same-entity s11i)
            (s11i :same-entity s12s)
            (s12s :same-entity s16s)
            (s16s :same-entity s18s)
            (s2t :same-entity s4t)
            (s4t :same-entity s8s)
            (s8s :same-entity s9p)
            (s9p :same-entity s11l)
            (s11l :same-entity s12t)
            (s12t :same-entity s13t)
            (s13t :same-entity s15h)
            (s15h :same-entity s17g)
            (s17g :same-entity s18p)
            (s2x :same-entity s4x)
            (s4b :same-entity s11g)
            (s11g :same-entity s16o)
            (s8o :same-entity s9o)
            (s9o :same-entity s12o)
            (s10e :same-entity s14e)
            (s14e :same-entity s18e)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 急骤-01
    :ARG1 (s1x3 / 气温
        :ARG1-of (s1x4 / 至-02
            :ARG2 (s1x5 / 度
                :quant 3.3
                :cause-of (s1x6 / 打破-01
                    :ARG1 (s1x7 / 纪录
                        :mod (s1x8 / 近年))
                    :aspect performance))
            :aspect state)
        :place (s1c / city
            :name (s1n2 / name
                :op1 "广州市")))
    :aspect performance
    :temporal (s1x2 / 随着
        :op1 (s1x10 / 袭击-01
            :ARG1 (s1x11 / 寒潮
                :ARG1-of (s1x12 / 带来-01
                    :ARG0 (s1x14 / 冬至
                        :temporal (s1x15 / 当日))
                    :aspect performance)
                :mod (s1x16 / 罕见))
            :ARG2 (s1p / province
                :name (s1n / name
                    :op1 "广东"))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x21 / 强制-01
        :ARG0 (s2x4 / 学校
            :quant (s2x2 / 有))
        :ARG1 s2x20
        :ARG2 (s2x8 / 穿-01
            :ARG1 (s2x9 / 校服)
            :aspect state)
        :aspect performance
        :force (s2x7 / 寒潮))
    :op2 (s2x15 / 引发-01
        :ARG1 (s2x10 / 关注-01
            :extent (s2x3 / 广泛)
            :aspect performance)
        :aspect performance)
    :condition (s2x / 面对-01
        :ARG1 (s2x20 / 学生
            :ARG0-of (s2x14 / 返校-01
                :place (s2x17 / 环境
                    :mod (s2x18 / 寒
                        :extent (s2x19 / 严)))
                :aspect performance)
            :unit (s2x12 / 次
                :ord (s2x13 / 首)))
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 迎来-01
    :ARG0 (s3h / have-li-91
        :op1 (s3c / city
            :name (s3n / name
                :op1 "广州")
            :part (s3p / province
                :name (s3n2 / name
                    :op1 "广东"))))
    :ARG1 (s3x2 / 温
        :temporal (s3x4 / 今年)
        :mod (s3x10 / 低
            :degree (s3x11 / 最)))
    :temporal (s3x5 / 随着
        :op1 (s3x6 / 带来-01
            :ARG0 (s3x7 / 积雪)
            :ARG1 (s3x8 / 寒潮
                :source (s3x9 / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 发出-01
    :ARG0 (s4x2 / 部门
        :unit (s4x3 / 地
            :quant (s4x4 / 多))
        :mod (s4x5 / 教育))
    :ARG1 (s4x6 / 提醒)
    :temporal (s4x16 / 面对-01
        :ARG1 (s4x8 / 学生
            :ARG0-of (s4x19 / 返校-01
                :mod (s4x10 / 天气
                    :mod (s4x11 / 寒冷))
                :unit (s4x17 / 次
                    :ord (s4x18 / 首))
                :aspect process))
        :aspect activity)
    :purpose (s4x7 / 要求-02
        :ARG1 (s4x21 / 学校)
        :ARG2 (s4a / and
            :op1 (s4x14 / 强迫-01
                :ARG1 s4x8
                :ARG2 (s4x15 / 穿-01
                    :ARG1 (s4x20 / 校服))
                :polarity -
                :aspect habitual)
            :op2 (s4x12 / 重视-01
                :ARG2 (s4x13 / 安全
                    :possessor s4x8)
                :aspect habitual))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5x18 / 强制-01
            :ARG0 (s5x4 / 小学
                :mod (s5x5 / 部分))
            :ARG1 (s5x19 / 穿-01
                :ARG1 (s5x2 / 校服))
            :polarity -
            :aspect habitual)
        :op2 (s5x6 / 提供-01
            :ARG0 (s5x7 / 学校
                :quant (s5x21 / 有))
            :ARG1 (s5x / 服
                :mod (s5x3 / 保暖))
            :aspect process))
    :ARG2 (s5x14 / 投诉-01
        :ARG0 (s5x16 / 家长
            :mod (s5x17 / 中学生)
            :quant (s5x20 / 有))
        :ARG1 (s5x9 / 强制-01
            :ARG0 (s5x8 / 初中)
            :ARG1 (s5x10 / 穿-01
                :ARG1 (s5x11 / 外套
                    :ARG0-of (s5x12 / 保暖-01
                        :aspect state
                        :polarity -)
                    :ARG0-of (s5i2 / identity-91
                        :ARG1 (s5x22 / 校服)))
                :aspect process))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x14 / 发-01
    :ARG0 (s6x2 / 学生
        :quant (s6x8 / 有))
    :ARG1 (s6x16 / 视频)
    :purpose (s6x17 / 表示-01
        :ARG1 (s6x9 / 要求-01
            :ARG0 (s6x13 / 学校)
            :ARG1 (s6x / 着-01
                :ARG1 (s6x11 / 外套
                    :mod (s6x12 / 校服))
                :manner (s6x10 / 外)
                :aspect state)
            :cause-of (s6x18 / 酷似-01
                :ARG0 (s6x6 / 学生
                    :quant (s6x7 / 许多))
                :ARG1 (s6x4 / 人
                    :mod (s6x5 / 轮胎))
                :aspect state)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 温
        :place (s7c / city
            :name (s7n / name
                :op1 "广州"))
        :temporal (s7x3 / 冬至))
    :ARG2 (s7r / range-entity
        :op1 (s7d2 / degree-entity
            :unit "°C"
            :value 3.3)
        :op2 (s7d3 / degree-entity
            :unit "°C"
            :value 12))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 强调-01
    :ARG0 (s8x2 / 教育局
        :place (s8x3 / 市
            :name (s8n / name
                :op1 "广州")))
    :ARG1 (s8x4 / 要求-01
        :ARG1 (s8x6 / 穿-01
            :ARG0 (s8x7 / 学生)
            :ARG1 (s8x8 / 校服)
            :mod (s8x5 / 统一)
            :purpose (s8x9 / 返校-01
                :aspect process)
            :aspect state)
        :mod (s8x11 / 强制))
    :aspect performance
    :ARG0 (s8g / government-organization
        :name (s8n2 / name
            :op1 "广州市"
            :op2 "教育局")))

# ::snt 9
# sentence level graph:
(s9x / 回应-01
    :ARG0 (s9x2 / 教育局
        :place (s9c2 / city
            :name (s9n2 / name
                :op1 "广州"
                :op2 "市")))
    :ARG2 (s9x19 / 提醒-01
        :ARG0 s9x2
        :ARG1 (s9x4 / 学校)
        :ARG2 (s9a3 / and
            :op1 (s9x20 / 重视-01
                :ARG0 s9x4
                :ARG1 (s9x22 / 安全)
                :aspect habitual)
            :op2 (s9a4 / and-but
                :op1 (s9x7 / 要求-02
                    :ARG1 (s9x6 / 校服)
                    :aspect habitual
                    :manner (s9x3 / 强制)
                    :polarity -)
                :op2 (s9x8 / 促进-01
                    :ARG0 s9x2
                    :ARG1 (s9x5 / 做好-01
                        :ARG0 (s9x14 / 学生)
                        :ARG1 (s9a2 / and
                            :op1 (s9x13 / 防寒)
                            :op2 (s9x12 / 保暖))
                        :aspect habitual))))
        :mod (s9x10 / 已)
        :aspect performance)
    :condition (s9x16 / 面对-01
        :ARG1 (s9x17 / 情况
            :quant (s9x18 / 此)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 专家
        :mod (s10x3 / 教育))
    :ARG1 (s10x15 / 下跌-01
        :ARG1 (s10x5 / 气温
            :place (s10x7 / 地区
                :direction (s10x8 / 南方))
            :temporal (s10x14 / 今年))
        :ARG2 (s10x9 / 幅度
            :extent (s10x10 / 壮观))
        :aspect performance
        :cause-of (s10x4 / 感冒-01
            :ARG0 (s10x12 / 返校生
                :unit (s10x6 / 批
                    :ord (s10x17 / 首)))
            :ARG0-of (s10x13 / 易-01
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a3 / and
    :op1 (s11o / or
        :op1 (s11x20 / 强制-01
            :ARG1 (s11x / 校服)
            :aspect habitual)
        :op2 (s11x21 / 影响-01
            :ARG1 (s11x23 / 安全)
            :aspect process)
        :mode interrogative)
    :op2 (s11x24 / 指引-01
        :ARG0 (s11x6 / 部门
            :mod (s11x7 / 教育))
        :ARG1 (s11x8 / 学校)
        :ARG2 (s11a2 / and
            :op1 (s11h / have-manner-91
                :ARG1 (s11x19 / 生命-至上)
                :aspect habitual)
            :op2 (s11x15 / 着重-01
                :ARG0 (s11i2 / implicit-argument)
                :ARG2 (s11x16 / 安全
                    :mod (s11x17 / 体验-01
                        :ARG0 (s11x18 / 学生)
                        :aspect process))
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 表示-01
        :ARG0 (s12x2 / 教育局
            :place (s12l / city
                :name (s12n / name
                    :op1 "广州")))
        :ARG1 (s12a1 / and
            :op1 (s12x3 / 提醒-01
                :ARG0 s12x2
                :ARG1 (s12x4 / 学校
                    :quant (s12x5 / 各))
                :ARG2 (s12x8 / 提醒-01
                    :ARG0 s12x2
                    :ARG1 (s12x9 / 学生
                        :ARG0-of (s12x10 / 注意-01
                            :ARG1 (s12x11 / 保暖-01
                                :aspect state)
                            :aspect activity))
                    :temporal (s12x17 / 通知-01
                        :ARG0 s12x4
                        :ARG1 (s12x7 / 返校-01
                            :ARG0 (s12i2 / implicit-argument))
                        :aspect activity)
                    :aspect habitual)
                :aspect performance)
            :op2 (s12x13 / 要求-01
                :ARG0 s12x2
                :ARG1 (s12x14 / 穿-01
                    :ARG0 s12x9
                    :ARG1 (s12x15 / 校服)
                    :aspect state)
                :manner (s12x16 / 强制)
                :polarity -
                :aspect habitual)
            :degree intensifier)
        :temporal (s12d / date-entity
            :day 22)
        :aspect performance)
    :op2 (s12x6 / 宜-01
        :ARG1 (s12x12 / 提供-01
            :ARG0 (s12i3 / implicit-argument)
            :ARG1 (s12x18 / 饮
                :mod (s12x20 / 热))
            :ARG2 (s12x19 / 学生)
            :purpose (s12x22 / 避寒-01
                :ARG0 (s12i4 / implicit-argument)
                :aspect state)
            :aspect habitual)
        :aspect state)
    :degree (s12e / equal))

# ::snt 13
# sentence level graph:
(s13x9 / 呼吁-01
    :ARG0 (s13x / 学校
        :unit (s13x10 / 所)
        :quant (s13x3 / 多)
        :place (s13c / city
            :name (s13n / name
                :op1 "宁波")))
    :ARG1 (s13x4 / 可以-01
        :ARG0 (s13x6 / 必-01
            :ARG1 (s13x7 / 穿-01
                :ARG0 (s13x13 / 学生)
                :ARG1 (s13x11 / 校服)
                :aspect habitual
                :temporal (s13x8 / 上下课
                    :aspect habitual))
            :polarity -)
        :temporal (s13x5 / 近期))
    :mod (s13x20 / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x / 指出-01
    :ARG0 (s14x2 / 专家)
    :ARG1 (s14x16 / 异常-01
        :ARG1 (s14x4 / 速度
            :mod (s14x5 / 降温-01
                :ARG0 (s14x7 / 地区
                    :mod (s14x8 / 南方))
                :aspect performance))
        :aspect state
        :cause-of (s14x17 / 容易-01
            :ARG0 (s14x9 / 学生
                :unit (s14x11 / 批
                    :ord (s14x12 / 第一))
                :ARG1-of (s14x13 / 体验-01
                    :ARG1 (s14x14 / 寒冬)))
            :ARG1 (s14x10 / 感冒-01
                :aspect state)
            :aspect habitual)
        :temporal (s14x3 / 年
            :quant (s14x6 / 今))))

# ::snt 15
# sentence level graph:
(s15c / or-91
    :op1 (s15x / 习惯-01
        :ARG0 (s15x2 / 中学
            :quant (s15x13 / 部分))
        :ARG1 (s15x4 / 强制-01
            :ARG1 (s15i2 / implicit-predicate
                :ARG1 (s15x3 / 校服))
            :aspect habitual)
        :temporal (s15x6 / 过去)
        :aspect habitual)
    :op2 (s15x7 / 令-01
        :ARG0 s15x2
        :ARG1 (s15x5 / 学生)
        :ARG2 (s15x8 / 保暖-01
            :place (s15x11 / 天气
                :mod (s15x12 / 寒
                    :extent (s15x9 / 严)))
            :polarity -
            :aspect performance)
        :aspect habitual))

# ::snt 16
# sentence level graph:
(s16x / 提醒-01
    :ARG0 (s16x2 / 部门
        :mod (s16x3 / 教育))
    :ARG1 (s16x12 / 安排-01
        :ARG0 (s16x5 / 学校)
        :mod (s16h / have-manner-91
            :op1 (s16i2 / identity-91
                :ARG1 (s16x9 / 安全-01
                    :ARG0-of (s16x13 / 学生)
                    :aspect state)
                :ARG2 (s16x14 / 任务
                    :extent (s16x15 / 首要))
                :aspect state)
            :aspect habitual)
        :aspect activity)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 下达-01
    :ARG0 (s17x2 / 教育局
        :place (s17l / 泉州))
    :ARG1 (s17x3 / 通知
        :content (s17x4 / 禁止-01
            :ARG1 (s17x5 / 强迫-01
                :ARG0 (s17x6 / 校方)
                :ARG1 (s17x7 / 学生
                    :ARG0-of (s17x8 / 穿-01
                        :ARG1 (s17x9 / 校服)
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :mod (s17x10 / 也)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 建议-01
    :ARG0 (s18x2 / 专家)
    :ARG1 (s18a / and
        :op1 (s18x3 / 延后-01
            :ARG0 (s18x7 / 学校)
            :ARG1 (s18x4 / 日期
                :mod (s18x5 / 返校))
            :manner (s18x6 / 适度)
            :aspect performance)
        :op2 (s18x8 / 安排-01
            :ARG0 s18x7
            :ARG1 (s18x9 / 返校
                :mod (s18x10 / 分批))
            :aspect performance))
    :purpose (s18x11 / 适应-01
        :ARG0 (s18x12 / 学生)
        :beneficiary s18x12
        :aspect habitual)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1x :before s1x10)
        (document-creation-time :before s1x)
        (s1x :overlap s1x6)
        (s2x21 :after s2x15)
        (s2x :depends-on s2x14)
        (s2x15 :depends-on s2x10)
        (s1x :depends-on s3x)
        (s3x :overlap s3x6)
        (document-creation-time :before s4x)
        (s4x :after s4x19)
        (s4x :overlap s4x16)
        (s4x7 :after s4x14)
        (s4x7 :after s4x12)
        (s4x14 :after s4x15)
        (s2a :depends-on s5b)
        (s5b :depends-on s5x18)
        (s5x18 :depends-on s5x19)
        (s5b :depends-on s5x6)
        (s5x6 :overlap s5x8)
        (s5x14 :before s5x9)
        (s5x9 :depends-on s5x10)
        (s5x10 :contained s5x12)
        (s2a :depends-on s6x14)
        (s6x14 :depends-on s6x17)
        (s6x14 :before s6x9)
        (s6x9 :depends-on s6x)
        (s6x :depends-on s6x18)
        (s2a :after s8x)
        (s8x :depends-on s8x4)
        (s8x4 :depends-on s8x6)
        (s2a :after s9x)
        (document-creation-time :before s9x)
        (s9x19 :depends-on s9x20)
        (s9x20 :overlap s9a4)
        (s9a4 :depends-on s9x7)
        (s9a4 :depends-on s9x8)
        (s1x :after s10x)
        (s10x :before s10x15)
        (s10x15 :after s10x4)
        (s10x4 :depends-on s10x13)
        (document-creation-time :before s12a)
        (s12x :depends-on s12x13)
        (s12x8 :overlap s12x17)
        (s12x :depends-on s12x3)
        (s12x3 :after s12x8)
        (s12x8 :depends-on s12x10)
        (s12x10 :depends-on s12x11)
        (s12x3 :after s12x17)
        (s12x17 :after s12x7)
        (s12a :overlap s13x9)
        (s13x9 :depends-on s13x4)
        (s13x4 :depends-on s13x6)
        (s13x6 :depends-on s13x7)
        (document-creation-time :before s14x)
        (s14x :overlap s14x16)
        (s14x16 :before s14x5)
        (s14x16 :after s14x17)
        (s14x17 :depends-on s14x10)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x7)
        (s15x7 :depends-on s15x8)
        (document-creation-time :before s16x)
        (s16x :after s16x12)
        (s16x12 :depends-on s16h)
        (document-creation-time :before s17x)
        (s17x :depends-on s17x4)
        (s17x4 :depends-on s17x5)
        (s17x5 :depends-on s17x8)
        (s16x :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :depends-on s18x3)
        (s18x :depends-on s18x8)
        (s18x :after s18x11))
    :modal ((author :full-affirmative s1x6)
        (author :full-affirmative s1x4)
        (root :modal author)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x10)
        (author :full-affirmative s2x15)
        (root :modal author)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x14)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x19)
        (author :full-affirmative s4x16)
        (author :full-negative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x21)
        (author :full-negative s5x18)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (author :full-affirmative s5x12)
        (author :full-affirmative s5x10)
        (author :full-affirmative s5x14)
        (author :full-negative s5x18)
        (root :modal author)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x14)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x18)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x9)
        (root :modal author)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-negative s8x4)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s9x19)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s9x20)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x5)
        (author :full-affirmative s9x20)
        (root :modal author)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x20)
        (author :full-affirmative s11x21)
        (author :full-affirmative s11h)
        (author :full-affirmative s11x17)
        (author :full-affirmative s11x15)
        (author :full-affirmative s11x24)
        (author :full-affirmative s11x24)
        (root :modal author)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x14)
        (author :full-negative s12x13)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x22)
        (author :full-affirmative s12x12)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x6)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (author :full-negative s13x6)
        (root :modal author)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x5)
        (author :full-negative s13x8)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x4)
        (author :full-affirmative s14x17)
        (root :modal author)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x16)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x10)
        (root :modal author)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x7)
        (root :modal author)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16i2)
        (author :full-affirmative s16h)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x8)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x))
    :coref ((s1x :same-entity s3x8)
        (s6x6 :subset-of s6x2)
        (s11x8 :same-entity s11i2)
        (s12x9 :same-entity s12x19)))

### Differences between run 1 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着; 随着 :op1 袭击-01 ... (4 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :ARG0 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; and :op2 下降-02; 下降-02; 下降-02 :ARG0 气温; name :op1 "广州"; 下降-02 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度 ... (6 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 学生 :unit 次 ... (4 more)
  you have, the gold does not: and :op1 面对-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 环境 :mod 严寒; 严寒; 面对-01 :aspect state; and :op2 强制-01; 学生; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :op1 寒潮; 穿-01 :aspect performance ... (4 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 city; city :place province; and :op2 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 迎来-01 :reason 寒潮; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and; and :op1 强迫-01; 强迫-01 :aspect habitual ... (3 more)
  you have, the gold does not: and :op1 发出-01; 部门 :place 地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :aspect performance; 面对-01 :ARG0 部门; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-01 :aspect state; and :op2 要求-02 ... (10 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有; 有 ... (9 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :manner 外; 外; 强制-01 :aspect state; 提供-01 :ARG0 校; 校; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance; 投诉-01 :ARG1 and; and; and :op1 强制-01; 强制-01 :ARG1 外套 ... (9 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 着-01; 着-01 :place 外; 着-01 :quote 表示-01; 着-01 :aspect performance; 要求-02 :quote 表示-01; 要求-02 :aspect state; and :op2 酷似-01; 酷似-01 :quote 表示-01 ... (2 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12
  you have, the gold does not: identity-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; 强调-01 :ARG0 government-organization; government-organization; government-organization :name name ... (3 more)
  you have, the gold does not: 教育局 :place city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect performance; 强制-01 :polarity -; 强制-01 :quote 强调-01 ... (1 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制; 要求-02 :polarity -; and :op1 防寒; 防寒; and :op2 保暖 ... (4 more)
  you have, the gold does not: 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :quote 回应-01; 重视-01 :aspect state; 提醒-01 :quote 回应-01; and-but :op1 强制-01; 强制-01; 强制-01 :ARG0 教育局; 强制-01 :ARG2 校服; 强制-01 :polarity -; 强制-01 :quote 回应-01; 强制-01 :aspect state; and :op1 防-01 ... (11 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 感冒-01 :ARG0 返校生; 返校生; 返校生 :unit 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (1 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 幅度; 幅度 :mod 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 下跌-01 :aspect process; have-mod-91 :ARG2 壮观; have-mod-91 :quote 指出-01; have-mod-91 :aspect state; and :op2 感冒-01; 感冒-01 :ARG0 生 ... (11 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :ARG1 校服; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上 ... (8 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :ARG2 校服; 强制-01 :aspect state; 影响-01 :aspect state; 指引-01 :ARG2 have-mod-91; have-mod-91; have-mod-91 :ARG1 生命; 生命; have-mod-91 :ARG2 至上; 至上; and :op3 着重-01; 着重-01 :ARG0 部门; 着重-01 :ARG1 体验-01 ... (3 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; and; and :op1 提醒-01; 学校 :quant 各; 提醒-01 :ARG0 教育局; 保暖-01 :aspect state; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 通知-01; 通知-01 :ARG0 学校; 通知-01 :ARG1 返校-01; 返校-01 :ARG0 implicit-argument; implicit-argument; 通知-01 :aspect activity ... (28 more)
  you have, the gold does not: and :op1 and-but; and-but; and-but :op1 提醒-01; 学校 :mod 各; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 提醒-01 :temporal 时; 时; 时 :op1 通知-02; 通知-02; 通知-02 :ARG0 学校; 通知-02 :ARG1 学生; 通知-02 :ARG2 返校-01; 提醒-01 :quote 表示-01 ... (19 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期; 呼吁-01 :mod 同样; 呼吁-01 :aspect performance
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :temporal 近期; 穿-01 :purpose and; and; and :op1 上课-01; 上课-01; and :op2 下课-01; 下课-01; 穿-01 :quote 呼吁-02; 呼吁-02 :mod 同样; 呼吁-02 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01 ... (5 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 速度; 降温-01 :ARG1 地区; 降温-01 :temporal 今年; 今年; 降温-01 :aspect process; have-mod-91 :ARG2 异常; 异常; have-mod-91 :quote 指出-01; have-mod-91 :aspect state; and :op2 感冒-01 ... (11 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 天气 :mod 寒; 寒; 寒 :extent 严; 严; 保暖-01 :polarity -; 保暖-01 :aspect performance ... (1 more)
  you have, the gold does not: and; and :op1 习惯-01; 强制-01 :ARG0 中学; 强制-01 :ARG2 校服; 习惯-01 :aspect state; and :op2 令-01; 令-01 :ARG0 强制-01; 保暖-01 :ARG0 学生; 保暖-01 :mod 难以; 难以; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; 令-01 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual ... (1 more)
  you have, the gold does not: 提醒-01 :ARG2 为-02; 为-02; 为-02 :ARG0 安全; 安全; 安全 :possessor 学生; 为-02 :ARG1 任务; 任务 :mod 首要; 为-02 :cause 安排-01; 安排-01 :ARG1 学校; 安排-01 :aspect state; 为-02 :aspect state
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state
  you have, the gold does not: and; and :op1 下达-01; 教育局 :place city; city; city :name name; name; name :op1 "泉州"; and :op2 禁止-01; 禁止-01 :ARG0 教育局; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; and :op3 保障-01; 保障-01; 保障-01 :ARG0 thing ... (25 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; and :op2 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生 ... (1 more)
  you have, the gold does not: 建议-01 :ARG1 有利于-00; 有利于-00; 有利于-00 :ARG0 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; or :op2 安排-02; 安排-02; 安排-02 :ARG0 学校; 安排-02 :ARG2 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect performance ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 带来-01(s1)); (author :full-affirmative 急骤-01(s1)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 穿-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 返校-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)); (author :full-negative 强迫-01(s4)); (author :full-affirmative 学校(s4)) ... (132 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 下降-02(s1)); (下降-02(s1) :overlap 打破-01(s1)); (author :full-affirmative 下降-02(s1)); (袭击-01(s1) :after 强制-01(s2)); (document-creation-time :before 迎来-01(s3)); (迎来-01(s3) :after 发出-01(s4)); (发出-01(s4) :after 要求-02(s4)); (author :full-affirmative 提醒-01(s4)); (要求-02(s4) :unspecified 强迫-01(s4)); (学生(s2) :same-entity 学生(s4)); (校服(s2) :same-entity 校服(s4)); (发出-01(s4) :after 强制-01(s5)); (强制-01(s5) :after 投诉-01(s5)); (author :full-affirmative 强制-01(s5)); (author :full-affirmative 强制-01(s5)); (author :partial-negative 保暖-01(s5)); (校服(s4) :same-entity 校服(s5)); (投诉-01(s5) :after 表示-01(s6)); (表示-01(s6) :full-affirmative 要求-02(s6)); (表示-01(s6) :full-affirmative 酷似-01(s6)); (document-creation-time :overlap identity-91(s7)); (表示-01(s6) :after 强调-01(s8)); (强调-01(s8) :full-negative 强制-01(s8)); (学生(s4) :same-entity 学生(s8)); (强调-01(s8) :after 回应-01(s9)); (回应-01(s9) :full-affirmative 提醒-01(s9)); (回应-01(s9) :full-negative 强制-01(s9)) ... (42 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 ... (5 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :temporal 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; and :op2 下跌-02; 下跌-02; 下跌-02 :ARG0 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市"; 下跌-02 :ARG1 temperature-quantity; temperature-quantity ... (7 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 返校-01 :place 环境; 环境 :mod 寒; 寒; 寒 :extent 严 ... (6 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :op1 寒潮; 穿-01 :aspect performance; 强制-01 :temporal 面对-01; 面对-01 :ARG0 学校; 学生; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 返校-01 :place 中; 中 ... (7 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 province; and :op2 city; and :op3 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 迎来-01 :reason 寒潮; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 强迫-01 :aspect habitual; 重视-01 :ARG2 安全; 重视-01 :aspect habitual
  you have, the gold does not: and :op1 发出-01; 部门 :place 地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :aspect performance; 面对-01 :ARG0 部门; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 返校-01 :place 中; 中; 中 :op1 天气; 返校-01 :aspect performance; 面对-01 :aspect state ... (11 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :mod 中学生; 家长 :quant 有; 有 ... (9 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :manner 外; 外; 穿-01 :aspect performance; 强制-01 :aspect state; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance; 投诉-01 :mod 也; 也 ... (14 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :manner 发-01; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 着-01; 着-01 :quote 表示-01; 着-01 :aspect performance; 要求-02 :quote 表示-01; 要求-02 :aspect state; and :op2 酷似-01; 酷似-01 :quote 表示-01 ... (1 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12
  you have, the gold does not: identity-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; name; name :op1 "广州市" ... (1 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :mode imperative; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 返校-01 :quote 强调-01; 返校-01 :aspect performance; 穿-01 :quote 强调-01; 穿-01 :aspect performance ... (3 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; 要求-02 :aspect habitual; 促进-01 :ARG0 教育局; and :op1 防寒; 防寒 ... (5 more)
  you have, the gold does not: 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :temporal 面对-01; 情况 :mod 此; 面对-01 :aspect state; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :quote 回应-01; 重视-01 :aspect state; 提醒-01 :quote 回应-01 ... (14 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 感冒-01 :ARG0 返校生; 返校生; 返校生 :unit 批; 批 :ord 首; 首 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-01; 壮观-01; 壮观-01 :ARG0 幅度; 幅度 :mod 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 下跌-01 :temporal 今年; 下跌-01 :quote 指出-01; 下跌-01 :aspect process; 壮观-01 :quote 指出-01; 壮观-01 :aspect state; and :op2 感冒-01 ... (13 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (7 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :aspect state; 影响-01 :aspect state; 指引-01 :ARG2 着重-01; 着重-01 :ARG0 学校; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 着重-01 :manner 至上-01; 至上-01; 至上-01 :ARG0 生命; 生命; 着重-01 :aspect state
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 通知-01 ... (33 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :ARG2 and-but; and-but; and-but :op1 提醒-01; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 注意-01 :quote 表示-01; 注意-01 :aspect performance; 提醒-01 :mod 应 ... (36 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期; 呼吁-01 :mod 同样 ... (1 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :mod 同样; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :purpose and; and; and :op1 上课-01; 上课-01; 上课-01 :aspect performance; and :op2 下课-01; 下课-01; 下课-01 :aspect performance; 穿-01 :temporal 近期 ... (3 more)
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01 :ARG1 速度; 降温-01 :aspect performance; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 容易-01 :aspect habitual; 异常-01 :temporal 年; 年; 年 :quant 今 ... (1 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 异常-01 :ARG0 速度; 降温-01 :temporal 今年; 今年; 降温-01 :quote 指出-01; 降温-01 :aspect process; 异常-01 :quote 指出-01; and :op2 感冒-01; 感冒-01 :ARG0 学生; 体验-01 :ARG0 学生; 体验-01 :quote 指出-01; 体验-01 :aspect performance ... (7 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; or-91 :op2 令-01; 令-01 :ARG0 中学; 保暖-01 :place 天气; 天气 :mod 寒; 寒; 寒 :extent 严; 严; 保暖-01 :polarity -; 保暖-01 :aspect performance ... (1 more)
  you have, the gold does not: 令-01 :ARG0 习惯-01; 强制-01 :ARG1 校服; 保暖-01 :ARG0 学生; 保暖-01 :place 中; 中; 中 :op1 天气; 天气 :mod 严寒; 严寒; 保暖-01 :mod 难以; 难以; 保暖-01 :aspect state; 令-01 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual ... (1 more)
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 为-02; 为-02; 为-02 :ARG0 安全; 安全; 安全 :possessor 学生; 为-02 :ARG1 任务; 任务 :mod 首要; 为-02 :cause 安排-01; 安排-01 :aspect performance; 为-02 :aspect state
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; and :op3 保障-01; 保障-01 ... (28 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and :op1 延后-01; 日期 :mod 返校; 返校; and :op2 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; 延后-01 :quote 建议-01; or :op2 安排-02; 安排-02; 安排-02 :ARG0 学校; 安排-02 :ARG2 返校-01; 返校-01; 返校-01 :manner 分批 ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 带来-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 穿-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 返校-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)) ... (147 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 下跌-02(s1)); (下跌-02(s1) :overlap 打破-01(s1)); (document-creation-time :before 近年(s1)); (author :full-affirmative 下跌-02(s1)); (袭击-01(s1) :after 强制-01(s2)); (面对-01(s2) :overlap 强制-01(s2)); (强制-01(s2) :unspecified 穿-01(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (强制-01(s2) :after 迎来-01(s3)); (document-creation-time :overlap 今年(s3)); (city(s1) :same-entity city(s3)); (province(s1) :same-entity province(s3)); (寒潮(s2) :same-entity 寒潮(s3)); (迎来-01(s3) :after 发出-01(s4)); (面对-01(s4) :overlap 发出-01(s4)); (author :full-affirmative 部门(s4)); (部门(s4) :full-affirmative 要求-02(s4)); (要求-02(s4) :unspecified 强迫-01(s4)); (要求-02(s4) :unspecified 重视-01(s4)); (校服(s2) :same-entity 校服(s4)); (学校(s2) :same-entity 学校(s4)); (学生(s2) :same-entity 学生(s4)); (学生(s2) :same-entity 学生(s4)); (发出-01(s4) :after 投诉-01(s5)); (author :full-affirmative 家长(s5)); (家长(s5) :full-affirmative 投诉-01(s5)); (author :full-affirmative 强制-01(s5)) ... (95 more)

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
