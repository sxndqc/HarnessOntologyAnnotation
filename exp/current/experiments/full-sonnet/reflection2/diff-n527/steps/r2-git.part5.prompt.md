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
- Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-rel-role-92`, `have-part-91`.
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
- **A descriptive title in apposition (真凶, 刑事, 记者, 歌手, 领袖) goes through identity-91**, never `:mod`. Office titles are different: 教宗, 委员, 县长, 部长, 主任, 主席 and 总统 take have-org-role-91 (see Organization roles), not identity-91.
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
- **Agent compounds in 者/人/员 are split into the head plus a predicate in stories and plot summaries.** Both runs kept 掌权者, 死者, 抄袭者, 生还者 and 指使者 whole. In news, the gold (doc 10) kept common one-token nouns whole: 工作者, 幸存者, 遇难者, 援助者, 狙击手, 操作员.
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
- **Reported speech:** in stories and plot summaries, every event inside the content of 称/表示/声称/告诉/写道/宣布 carries `:quote <the reporting event's variable>`. In news and wiki text (指, 表示, 写道, 估计, 说 by officials or agencies) write no `:quote` on the content events, and attach them to `author` (gold docs 8 and 9).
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
- 可 as a predicate → `可-02`. 不太可能 → `neutral-negative`. 难以/无法 + V → the V with `:polarity -` and `(author :full-negative V)` (gold doc 8 s12, s13). 可能/似乎/或许 + V → `(author :neutral-affirmative V)`, never partial-affirmative, never the speaker as conceiver.
- Content of a quoted speaker: in news text (docs 5, 6 and 7 of the practice) the gold attaches the content events directly to the author: `(author :full-affirmative content-event)`, `(author :full-negative negated-content)`. This holds even under 表示, 称, 提醒, 要求 and 禁止. Do not make speakers, documents or reporting events conceivers there.
  - Hearsay from a cited news source → `(paper :partial-affirmative content-event)`.
  - 将会/会 for scheduled or rule-governed outcomes (game rules) stays `full-affirmative`.
- **Discourse connectives:**
  - **但/但是/可是/然而 opening a sentence → `(but-91 :ARG1 clause)`.** The latest gold used ARG1 (s5, s9, s13, s37, s43, s46; once ARG2 in s28). Earlier gold also used ARG2.
  - **X ， 但 Y inside one sentence → `(but-91 :ARG1 X :ARG2 Y)`.** Both runs wrote `and-but` in s20, s22, s25 and s32. Never use and-but, and-contrast or have-concession-91 for 但.
  - 虽然/尽管 X，但 Y → `(but-91 :ARG1 X :ARG2 Y)`. 即使 → `:concession`. 不是 X 而是 Y → `and-but`, the one exception.
  - 却 / 则 / 便 / 更 / 还 / 亦 / 也 → `:mod (word)` on the event.
- **因/因为/由于 X ，Y and 受 X 影响 (而) Y → `(Y … :cause X)` on the result event**, never `:reason` and not have-reason-91 (gold doc 5 s5 and s6, doc 6 s10, doc 8 s2: 受 风暴 影响 ， 降 暴雨 → `(降-01 … :cause (影响-01 …))`). 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.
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
- NASA, 国务院, 白厅 → `government-organization`; armies, militias and rebel forces (缅军, X 国防军, 若开军, 人民 防卫军) → `military`, never armed-organization; an agency such as 天文台 → `organization`; parties → `political-party`; bands → `social-group`; a named concert or tour → `event`; a named final or cup → `game`.
  - Stadiums → `sports-facility`; clubs → `sports-organization`; a mosque → `religious-organization`; a university → `school`; 白宫/帝国大厦 → `building`; 中央公园 and squares → `park`.
- 地球/火星 → `planet`; 中东 → `world-region`; 欧洲/亚洲 → `continent`; 香港 and 深圳 → `city` (gold doc 8); 大 曼彻斯特 → `local-region`; districts → `city-district`; 伊斯兰国 → `country`; Twitter → `cultural-artifact`.
  - An alien race (戴 立克) → `ethnic-group`. A character known only by a title (博士) → plain `(博士)`.
  - Places: `(city "日照" :place (province "山东"))`. A nationality before a noun → `:place`: `(电视剧 :place (country "英国"))`. Never write a bare 英国.
- **Organization roles and office titles: `have-org-role-91` written as `:ARG1-of` on the holder, the title as `:ARG3`.** 天主教 教宗 方济各 → `(… :ARG1-of (have-org-role-91 :ARG2 (religious-organization :name …) :ARG3 (教宗)))`. Leave out :ARG2 when no organization is written.
  - Example: `(individual-person … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (总统 :mod (前))))`.
  - A role noun without a named holder: `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`.
  - Positions of power in a place (掌权者 of an island) are not org roles; use 掌权-01 as above.
- **TV, film and game texts:**
  - 第 5 集 of 系列 3 → `(集 :ord (ordinal-entity :value 5) :part-of (系列 :ord (ordinal-entity :value 3) :part-of (show …)))`.
- Firsts → `:ord (ordinal-entity :value 1)`, with `:unit (次/名/部/个)` when written; 首次 V → `(V :ord (ordinal-entity :value 1 :unit (次)))`, never `:temporal (首次)`.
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
- X 致使/造成 Y as the main verb → `(have-cause-91 :ARG1 Y-event :ARG2 X)` at the root, never 致使-01 (gold doc 10 s2: 这场 袭击 致使 … 身亡 → `(have-cause-91 :ARG1 (身亡-01 …) :ARG2 (袭击-01 :mod (这场)))`).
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
- 比如 X → `(implicit-argument :example X)`. A sentence-initial 例如 ，clause → `(have-example-91 :ARG2 clause)`.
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
- 梵蒂冈 → `(country :name (name :op1 "梵蒂冈"))`, never government-organization.
- 随着 X ，Y → `(Y :temporal (随着 :op1 X))`, not and and not :reason. 在 某些/各种 情况 下 → `:condition (情况 :mod (某些))`, not `(下 :op1 情况)`.
- 有 + noun meaning 'some' (有 学校 强制…, 有 学生 发 视频, 有 家长 投诉) → `(学校 :quant (有))`. Never drop it and never make it exist-91.
- 强制 要求 X → `(要求-0N … :manner (强制))`; 不 强制 要求 → the same with `:polarity -`. Use 强制-01 only when 强制 stands alone as the verb (学校 强制 学生 穿 校服).
- Aspect of rules and policies: what a school, church or authority requires, allows, forbids or should do as a standing practice (要求 不 强迫, 重视 安全, 允许 神父 祝福, 习惯 强制) → `habitual`, not performance or state. The act of announcing or issuing it (表示, 发出 提醒, 宣布) stays performance.
- Senses from the news gold: 发生-01 takes the event as :ARG1 (地震 发生 → `(发生-01 :ARG1 地震)`). The victims of 罹难-01 and 受伤-01 are :ARG1. Also 贴出-01 (one token, 贴 出), 呼吁-01, 批准-02 and 视-01 (视 X 为 Y). 失联 has no entry → 失联-00.
- Earthquake magnitude → `(seismic-quantity :quant 7.2 :unit (级))`; 7.0 以上 的 地震 → `(地震 :mod (seismic-quantity :quant 7.0 :scale (以上)))`. A one-word heading such as 争议 ： is the bare noun `(争议)`, not an event.
- 尽管 X standing alone, with no 但 after it (Y ， 尽管 X) → `(Y :concession X)` or `(have-concession-91 :ARG1 Y :ARG2 X)`, not but-91 (gold doc 9 s10, s11).
- Recorded words from news gold: 水浸 → `(浸-01 :ARG2 (水))`; 超过 N → `(超过-01 :ARG1 N)`, not 逾-01; 无需 上班 → `(上班-01 :polarity -)`; 不战而降 → `不战而降-01` (one predicate); 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 开始 + V → `(V :ARG1-of (开始-01))`, with V as the main event.
- Weekday and part of day go into one date-entity: 星期五 下午 → `(date-entity :weekday (星期五) :dayperiod (下午))`; 清晨 五时半 → `(date-entity :dayperiod (清晨) :time (05h30m))`. Gold doc 8 wrote clock times as `23h44m`, `00h15m`, `07h00m`.
- An unnamed role noun of an organization (法官, 观察员, 成员) → `(法官 :ARG3-of (have-org-role-92 :ARG2 (international-organization :name …)))` (gold doc 10 s8, s10). 哈马斯 成员 → `(成员 :ARG1-of (have-org-role-92 :ARG2 (哈马斯)))`.
- UN bodies and NGOs working across countries (世界 中央 厨房, 联合国, 联合国 国际法院, UNRWA, OCHA) → `international-organization`. 加沙 and 加沙 地带 → `local-region`, never `location`. Hospitals → `facility`. Drop 市 from a city name: 代尔 拜莱赫 市 → `(city :name (name :op1 "代尔拜莱赫"))`; 拉法 市 → `"拉法"`.
- 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country :name (name :op1 "以色列")))`. 以军 → `(军队 :possessor-of (country "以色列"))`. Never name "以军".
- X 籍 / 国籍 (nationality of a person) → `(nationality :name …)`: 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality :name (name :op1 "澳大利亚")))`.
- Event 前/后 + a quantity: 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`; 空袭 发生 前 一 小时 → the same with `(小时)`. 此后 → `:temporal (后 :op1 (此))`.
- Event nouns with an entry are events with aspect, not bare nouns: 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01, 裁决-01, 分析-01. Drop the light verb 进行 (对 X 进行 空袭 / 进行 影像 分析) and make the noun the predicate, with X as ARG1. Keep 予以 (予以 反击 → `(予以-01 :ARG0 … :ARG1 (反击-01))`) and 发动 (发动-01 :ARG1 (袭击-01)).
- X 是 指 Y → `(identity-91 :ARG1 X :ARG2 Y)`, with no 指-01 node.
- A region part of a place (X 南部/北部/中部 的 Y) → `(Y :part (南部 :part (local-region X)))`: 加沙 南部 的 医院 → `(医院 :part (南部 :part (local-region "加沙")))`.
- 是否 V (an embedded yes/no question) → `(truth-value :polarity-of V)`, never `:polarity umr-unknown` on V.
- 据 X 报告 ，clause → `(报告-01 :ARG0 X :ARG1 clause)` as the root. 根据 X (an agency) ，clause → `:ARG1-of (have-source-91 :ARG2 X)` on the root.
- In news, complements of 要求, 计划 and 致力于 are also `(author :full-affirmative …)` (gold doc 10 s8, s12, s28, s29), not `:unspecified`. Never make 指出, 写道, 报导 or 称 a conceiver.
- Senses from news gold doc 10: 长达-01 (ARG0 thing, ARG1 length); 印有-01 (ARG0 the thing printed, ARG1 the surface); 离-02 (ARG0 entity, ARG1 measured from, ARG2 distance); 位于-01 (ARG0 thing, ARG1 place); 用以-01 (ARG0 thing used, ARG1 use); 致力于-01 (one predicate); 运-02 (ARG2 destination); 不治身亡-01; 获 + V (passive) → `(获-01 :ARG0 the undergoer :ARG1 (V-01 …))`.
- 而 X 则 Y, contrasting what two parties did (遗体 运回 …，而 雇员 则 葬 …) → `(contrast-91 :op1 X :op2 Y)` (gold doc 10 s26). Do not use `and` for it.

## Edits so far (most recent last)

- applied add: Both runs missed each of these in docs 8 and 9
- applied modify: Both runs again wrote :reason for 受…影响 in doc 8 s2
- applied add: Run 1 nested :temporal nodes; gold doc 8 used date-entity with weekday, dayperiod and time
- applied modify: Run 1 wrote :temporal 首次 in doc 8 s6
- applied modify: Gold doc 10 used have-cause-91 for 致使; both runs wrote 致使-01
- applied modify: Gold doc 10 used have-org-role-92 for role nouns without a named holder
- applied add: Gold doc 10 s4, s8, s10; the runs used :mod or :part-of
- applied add: Gold doc 10 typed these entities in every sentence; both runs used organization or location
- applied add: Gold doc 10 s1, s12, s15, s19, s20
- applied add: Gold doc 10 s27, s28; the runs used country, :place or a 籍 node
- applied add: Gold doc 10 s6, s8, s12, s13; the runs used :duration or put :quant on 前
- applied add: Run 1 wrote bare nouns and 进行-01 throughout doc 10
- applied add: Gold doc 10 s1
- applied add: Gold doc 10 s1, s13, s25, s27, s29; the runs used :place / :part-of
- applied add: Gold doc 10 s28; matches the guidelines on embedded interrogatives
- applied add: Gold doc 10 s10, s23; the runs used :source
- applied modify: Gold doc 10 kept these whole; the runs split them
- applied add: Gold doc 10 attached every event to author; the runs used unspecified and speaker conceivers
- applied add: Both runs used 达-01, 印-01, 运-01, 致力-01 and identity-91 for distances
- applied add: Gold doc 10 s26 (and s17, s19); the runs wrote and or but-91

The practice material is given to you in 11 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

## Practice document 11 (zh-t0011)

The document, one sentence per line: the sentence number, a tab, its words.

1	贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。
2	贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。
3	由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。
4	因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊 。
5	虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代 年间 得到 法制 保证 。
6	贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。
7	在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。
8	清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。
9	中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。
10	但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。
11	国民政府 执政 后 ， 废除 贞节 旌表 。
12	2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。
13	这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。
14	牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。
15	建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。
16	上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。
17	贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。
18	建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。
19	北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。
20	如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。
21	台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。
22	其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。
23	根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。
24	现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。
25	有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1m / 贞孝节烈))
        :ARG2 (s1k / 牌坊
            :quant 1
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :temporal (s1g / 古代)
            :place (s1o / country
                :name (s1n / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m / 贞孝节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2j / 贞节旌表)
                :place (s2s / 社会
                    :mod (s2f / 封建)
                    :place (s2o / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m / 贞孝节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3a / and
                        :op1 (s3s / 守节-01
                            :ARG0 (s3w / 女性)
                            :aspect habitual)
                        :op2 (s3h / 守孝-00
                            :ARG0 s3w
                            :aspect habitual)))
                :aspect state))
        :mod (s3t / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3e / 社会
            :place (s3o / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3d / and
            :op1 (s3z / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3y / 孝义
                :possessor s3f))
        :temporal (s3q / 时代
            :mod (s3v / 封建))
        :mod (s3u / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG2 (s4k / 牌坊
            :mod (s4a / and
                :op1 (s4b1 / 贞节)
                :op2 (s4b2 / 贞寿)
                :op3 (s4b3 / 贞烈)
                :op4 (s4b4 / 节孝)
                :op5 (s4b5 / 节烈)
                :op6 (s4b6 / 等)))
        :mod (s4e / 亦)
        :aspect state)
    :ARG2 (s4y / 不同-01
        :ARG0 (s4s / 事迹
            :mod (s4t / 生平)
            :possessor (s4h / 人士
                :mod (s4v / 每个)
                :ARG1-of (s4w / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5j / 旌表)
            :mod (s5t / 贞节))
        :temporal (s5q / 早于
            :op1 (s5r / 秦代))
        :mod (s5m / 就)
        :mod (s5n / 已经)
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5g1 / 追溯-02
            :ARG0 (s5k / 记载
                :ARG0-of (s5y / 有关-01
                    :ARG1 (s5p / 牌坊
                        :mod (s5c / 贞孝节烈)))
                :ARG1-of (s5d / have-degree-91
                    :ARG2 (s5f / 早)
                    :ARG3 (s5h / 最)))
            :ARG1 (s5x / 明代)
            :mod (s5o / 则)
            :aspect state)
        :op2 (s5g / 得到-01
            :ARG0 s5p
            :ARG1 (s5u / 保证
                :mod (s5v / 法制))
            :temporal (s5w / 年间
                :op1 s5x)
            :mod (s5i / 亦)
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 代
        :quant 2
        :mod (s6q / 明清))
    :place (s6l / 地
        :mod (s6e / 各)
        :part-of (s6o / country
            :name (s6n / name :op1 "中国")))
    :mod (s6d / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m / 贞孝节烈))
            :aspect performance)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7f / 方法
        :quant 1
        :unit (s7u / 种)
        :ARG1-of (s7n / include-91
            :ARG2 (s7h / 方法
                :quant 3
                :unit (s7u2 / 种)
                :instrument-of (s7e / 表扬-01
                    :ARG0 (s7c / 朝廷)
                    :ARG1 (s7j / 旌表
                        :mod (s7t / 贞节))
                    :aspect state))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8r / have-reason-91
    :ARG1 (s8d / 设立-01
        :ARG0 (s8c / 当局
            :mod (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8l / 地
            :mod (s8e / 各)
            :part-of (s8o / country
                :name (s8n / name :op1 "中国")))
        :temporal (s8z / 最后)
        :aspect performance)
    :ARG2 (s8s / have-reason-91
        :ARG1 (s8h / 达不到-00
            :ARG0 s8c
            :ARG1 (s8x / 效果
                :ARG1-of (s8w / 彰显-01
                    :ARG0 (s8a / and
                        :op1 (s8b1 / 守节-01
                            :aspect habitual)
                        :op2 (s8b2 / 守孝-00
                            :aspect habitual))
                    :aspect performance))
            :aspect performance)
        :ARG2 (s8y / 有限-01
            :ARG0 (s8m / 数目
                :mod (s8t / 银两
                    :ARG1-of (s8g / 拨发-01
                        :purpose (s8k / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9x / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9j / 旌表
        :mod (s9t / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9k / 建立-01
            :ARG1 (s9c / country
                :name (s9n2 / name :op1 "中华民国"))
            :aspect performance))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10c / 冲击-01
        :ARG0 (s10q / 倡议-01
            :ARG1 (s10a / and
                :op1 (s10j / 解放-01
                    :ARG1 (s10w / 女性)
                    :aspect performance)
                :op2 (s10p / 平等-01
                    :ARG0 (s10d / 男女)
                    :aspect state))
            :ARG1-of (s10y / 引发-01
                :ARG0 (s10x / 运动
                    :mod (s10m / 新文化))
                :aspect performance)
            :aspect performance)
        :ARG1 (s10f / 风俗习惯
            :ARG0-of (s10r / 要求-02
                :ARG1 s10w
                :ARG2 (s10h / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10t / 贞节)
                    :aspect state)
                :aspect state))
        :temporal (s10u / 不久)
        :mod (s10k / 即)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11j / 旌表
        :mod (s11t / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect process))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12c / and
    :op1 (s12k / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "文物局")
            :place (s12y / county
                :name (s12n2 / name :op1 "衡阳县")
                :place (s12v / province
                    :name (s12n3 / name :op1 "湖南省")
                    :place (s12w / country
                        :name (s12n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
        :temporal (s12d / date-entity :year 2015)
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 (s12p / 牌坊
            :quant 1
            :unit (s12u / 座)
            :mod (s12m / 贞孝节烈)
            :ARG1-of (s12h / have-degree-91
                :ARG2 (s12z / 后)
                :ARG3 (s12q / 最))
            :ARG1-of (s12a / and
                :op1 (s12x / 现存-01
                    :ARG0 (s12g / country
                        :name (s12n5 / name :op1 "中国"))
                    :aspect state)
                :op2 (s12e / 可-02
                    :ARG1 (s12r / 考证-01
                        :ARG1 (s12t / 时间)
                        :aspect state)
                    :aspect state)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :mod (s13d / 这)
            :unit (s13q / 座))
        :ARG1 (s13c / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :place (s13t / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :place (s13x / 县
                    :mod (s13m / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13v / 村民
            :mod (s13g / 当地))
        :ARG1 s13p
        :affectee (s13i / individual-person
            :name (s13n3 / name :op1 "廖黄氏")
            :ARG1-of (s13y / identity-91
                :ARG2 (s13k / 寡妇
                    :ARG0-of (s13s / 守节-01
                        :aspect habitual))))
        :temporal (s13e / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14c / and
    :op1 (s14a / 放-01
        :ARG1 (s14h / 石匾)
        :ARG2 (s14u / 上
            :op1 (s14p / 牌坊))
        :aspect performance)
    :op2 (s14b / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :mod (s14y / 节励松筠)
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14i / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-91
                        :ARG2 (s14g / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14m / 大)
                            :ord (s14r / ordinal-entity :value 2))))
                :aspect performance))
        :ARG2 (s14v / 上
            :op1 s14h)
        :mod (s14e / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15n / 不同-01
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :reason (s15d / 地区
            :mod (s15e / 各))
        :mod (s15l / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 (s15g / 形式
                :mod (s15h / 建筑))
            :ARG2 (s15k / 形式
                :mod (s15m / 牌楼))
            :mod (s15o / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15q / 少数)
            :ARG2 (s15r / 形式
                :mod (s15s / 墓碑))
            :mod (s15t / 则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :place (s16u / 上面)
            :ARG1-of (s16y / 用-01
                :frequency (s16f / 常)
                :aspect habitual))
        :ARG2 (s16e / and
            :op1 (s16c / 钦旌节孝)
            :op2 (s16g / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16r / and
                :op1 (s16s / 资料
                    :mod (s16w / 节妇))
                :op2 (s16t / 事迹
                    :mod s16w))
            :place (s16q / 其下)
            :aspect state)
        :op2 (s16k / 附-01
            :ARG1 (s16m / and
                :op1 (s16n / 对联)
                :op2 (s16p / 诗句))
            :ARG2 (s16v / 两侧)
            :mod (s16x / 相关)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17d / 得到-01
    :ARG0 (s17p / 牌坊
        :mod (s17m / 贞孝节烈))
    :ARG1 (s17q / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1 s17p
        :ARG2 (s17b / 兴建-01
            :ARG1 s17p
            :aspect performance)
        :aspect state)
    :mod (s17r / 必须)
    :mod (s17c / 才)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18g / 掌控-01
        :ARG0 (s18o / 官
            :mod (s18d / 地方))
        :ARG1 (s18h / 程序
            :mod (s18j / 建造-01
                :aspect performance))
        :aspect state)
    :op2 (s18r / 报告-01
        :ARG0 s18o
        :ARG2 (s18t / 督抚
            :mod (s18u / 直省))
        :temporal (s18x / 后
            :op1 (s18y / 查访-01
                :ARG0 s18o
                :aspect performance))
        :aspect performance)
    :op3 (s18z / 奏请-00
        :ARG0 s18o
        :ARG1 (s18i / 旌表)
        :temporal (s18w / 上报-01
            :ARG0 s18o
            :ARG2 (s18l / 礼部)
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19b / and
            :op1 (s19h / 人
                :mod (s19j / 旌表
                    :mod (s19t / 贞节))
                :ARG1-of (s19e / 表扬-01
                    :aspect performance))
            :op2 (s19f / 家属
                :possessor s19h)
            :op3 (s19x / 同乡))
        :ARG2 (s19c / and
            :op1 (s19k / 建-01
                :ARG0 s19b
                :ARG1 (s19w / 坊)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19b
                :ARG1 (s19p / 碑)
                :aspect performance))
        :temporal (s19q / 时期
            :op1 (s19r / government-organization
                :name (s19n / name :op1 "北洋" :op2 "政府")))
        :aspect state)
    :op2 (s19z / 撰-00
        :ARG0 (s19o / 官员
            :mod (s19d / 地方))
        :ARG1 (s19u / 碑文)
        :mod (s19i / 亦)
        :manner (s19m / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20x / implicit-argument
    :example (s20w / 撰写-01
        :ARG0 (s20i / individual-person
            :name (s20n / name :op1 "黄绶")
            :ARG1-of (s20o / have-org-role-91
                :ARG2 (s20g / organization
                    :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20j / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20p / individual-person
            :name (s20n3 / name :op1 "牛萧福贞")
            :ARG1-of (s20y / identity-91
                :ARG2 (s20k / 寡妇
                    :ARG0-of (s20s / 惨死-01
                        :place (s20c / city
                            :name (s20n4 / name :op1 "成都"))
                        :aspect performance))))
        :temporal (s20d / date-entity
            :year 13
            :era (s20e / 民国)
            :month 11)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21l / 内
            :op1 (s21d / 地区
                :mod (s21t / 台金)))
        :ARG2 (s21p / 牌坊
            :quant (s21q / 至少
                :op1 10)
            :unit (s21u / 座)
            :mod (s21m / 贞孝节烈))
        :aspect state)
    :op2 (s21f / 列为-01
        :ARG1 (s21b / building
            :name (s21n / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n2 / name :op1 "金门县"))
                :aspect state)
            :ARG1-of (s21i / include-91
                :ARG2 s21p))
        :ARG2 (s21g / 古迹
            :mod (s21h / 国定))
        :mod (s21k / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22o / 其他)
        :mod (s22m / 贞孝节烈)
        :ARG0-of (s22y / 有名-01
            :aspect state))
    :ARG1 (s22a / and
        :op1 (s22c / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG1-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22n2 / name :op1 "大甲区")
                    :place (s22e / city
                        :name (s22n3 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22f / building
            :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG1-of (s22x / 位于-01
                :ARG1 (s22l / 内
                    :op1 (s22g / park
                        :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :place (s22h / city
                            :name (s22n6 / name :op1 "台北市"))))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e / exist-91
        :ARG1 (s23l / 内
            :op1 (s23c / city
                :name (s23n / name :op1 "厦门市")
                :place (s23v / province
                    :name (s23n2 / name :op1 "福建省"))))
        :ARG2 (s23p / 牌坊
            :quant 11
            :unit (s23u / 座)
            :mod (s23m / 贞孝节烈)
            :mod (s23t / 总共))
        :temporal (s23x / 现在)
        :mod (s23s / 还)
        :source (s23r / 报道-01
            :ARG0 (s23w / newspaper
                :name (s23n3 / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity :year 2013)
            :aspect performance)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23h / province
            :name (s23n4 / name :op1 "湖南省"))
        :ARG2 (s23p2 / 牌坊
            :quant (s23q / 至少
                :op1 1)
            :unit (s23u2 / 座))
        :mod (s23z / 则)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24m / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24t / 贞节))
            :ARG1 (s24f / 自由
                :possessor (s24w / 女子))
            :quote s24r
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24d / 社会
                    :mod (s24e / 封建)))
            :quote s24r
            :aspect state))
    :mod (s24g / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25t / 工具
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25d / 大户)
                        :ARG0-of (s25f / 富有-01
                            :aspect state))
                    :ARG1 (s25c / 地位
                        :possessor s25h
                        :ARG0-of (s25e / 显赫-01
                            :aspect state))
                    :quote s25r
                    :aspect state))
            :mod (s25q / 其实)
            :quote s25r
            :aspect state)
        :op2 (s25g / 关怀-01
            :ARG0 s25p
            :ARG1 (s25w / 妇女
                :ARG0-of (s25s / 守节-01
                    :aspect habitual))
            :polarity -
            :mod (s25z / 真正)
            :mod (s25b / 并)
            :quote s25r
            :aspect state))
    :mod (s25k / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3k)
               (document-creation-time :overlap s4q)
               (document-creation-time :overlap s4y)
               (document-creation-time :before s5e)
               (document-creation-time :before s5g1)
               (document-creation-time :before s5g)
               (document-creation-time :before s6x)
               (document-creation-time :before s7b)
               (document-creation-time :before s7i)
               (document-creation-time :before s8d)
               (s8d :overlap s8h)
               (document-creation-time :before s9x)
               (s9x :before s9k)
               (document-creation-time :before s10c)
               (document-creation-time :before s11f)
               (s11f :before s11z)
               (s9x :after s10c)
               (document-creation-time :before s12d)
               (s12d :overlap s12k)
               (s12k :after s12f)
               (document-creation-time :before s13j)
               (s13j :overlap s13e)
               (document-creation-time :overlap s13w)
               (document-creation-time :overlap s14a)
               (document-creation-time :overlap s14b)
               (document-creation-time :overlap s15n)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16k)
               (document-creation-time :overlap s17d)
               (document-creation-time :overlap s17b)
               (document-creation-time :overlap s18g)
               (s18g :overlap s18r)
               (s18r :after s18z)
               (s18r :after s18y)
               (document-creation-time :before s19y)
               (s19y :overlap s19z)
               (document-creation-time :before s20d)
               (s20d :overlap s20w)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21f)
               (document-creation-time :overlap s22b)
               (document-creation-time :overlap s23x)
               (s23x :overlap s23e)
               (document-creation-time :before s23d)
               (s23d :overlap s23r)
               (document-creation-time :overlap s23e2)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s25r))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s4q)
            (author :full-affirmative s4y)
            (author :full-affirmative s5e)
            (author :full-affirmative s5g1)
            (author :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s8d)
            (author :full-affirmative s8h)
            (author :full-affirmative s8y)
            (author :full-affirmative s9x)
            (author :full-affirmative s9k)
            (author :full-affirmative s10c)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14a)
            (author :full-affirmative s14b)
            (author :full-affirmative s15n)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16k)
            (author :full-affirmative s17d)
            (s17d :unspecified s17q)
            (s17q :unspecified s17b)
            (author :full-affirmative s18g)
            (author :full-affirmative s18r)
            (author :full-affirmative s18z)
            (author :full-affirmative s19y)
            (s19y :unspecified s19k)
            (s19y :unspecified s19l)
            (author :full-affirmative s19z)
            (author :full-affirmative s20w)
            (author :full-affirmative s21e)
            (author :full-affirmative s21f)
            (author :full-affirmative s22b)
            (author :full-affirmative s23e)
            (author :full-affirmative s23e2)
            (author :full-affirmative s24r)
            (s24r :full-affirmative s24b)
            (s24r :full-affirmative s24i)
            (author :full-affirmative s25r)
            (s25r :full-affirmative s25i)
            (s25r :full-negative s25g))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s17p)
            (s17p :same-entity s24p)
            (s24p :same-entity s25p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s9j :same-entity s11j)
            (s2z :same-entity s5z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1m / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1k / 种
            :quant 1
            :part-of (s1p2 / 牌坊))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :place (s1g / country
                :name (s1n / name :op1 "中国"))
            :temporal (s1o / 古代))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2y / 衍生-01
            :reason (s2z / 制度
                :mod (s2j / 旌表)
                :mod (s2t / 贞节)
                :part-of (s2s / 社会
                    :mod (s2f / 封建)
                    :place (s2g / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :ARG1-of (s3i2 / identity-91
                        :ARG2 (s3a / and
                            :op1 (s3s / 守节-01
                                :ARG0 (s3f / 女性)
                                :aspect habitual)
                            :op2 (s3s2 / 守孝-00
                                :ARG0 s3f
                                :aspect habitual))
                        :aspect state))
                :aspect habitual))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3c / 社会
            :place (s3g / country
                :name (s3n / name :op1 "中国"))
            :temporal (s3t / 时代
                :mod (s3fe / 封建)))
        :ARG1 (s3a2 / and
            :op1 (s3g2 / 贞操
                :possessor (s3w / 妇女))
            :op2 (s3x2 / 孝义
                :possessor s3w))
        :mod (s3v / 非常)
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG2 (s4a / and
            :op1 (s4p1 / 牌坊 :mod (s4t1 / 贞节))
            :op2 (s4p2 / 牌坊 :mod (s4t2 / 贞寿))
            :op3 (s4p3 / 牌坊 :mod (s4t3 / 贞烈))
            :op4 (s4p4 / 牌坊 :mod (s4t4 / 节孝))
            :op5 (s4p5 / 牌坊 :mod (s4t5 / 节烈))
            :op6 (s4e / 等))
        :mod (s4y / 亦)
        :aspect performance)
    :ARG2 (s4d / 不同-01
        :ARG0 (s4s / 事迹
            :mod (s4l / 生平)
            :possessor (s4r / 人士
                :mod (s4v / 每个)
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5j / 旌表)
            :mod (s5t / 贞节))
        :temporal (s5y / 早于
            :op1 (s5q / 秦代))
        :mod (s5jiu / 就)
        :mod (s5yi / 已经)
        :aspect state)
    :ARG2 (s5a2 / and
        :op1 (s5a / 追溯-02
            :ARG0 (s5r / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5m / 贞孝)
                    :mod (s5m2 / 节烈))
                :ARG1-of (s5d2 / have-degree-91
                    :ARG2 (s5zao / 早)
                    :ARG3 (s5zui / 最))
                :aspect performance)
            :ARG1 (s5ming / 明代)
            :mod (s5ze / 则)
            :aspect state)
        :op2 (s5d / 得到-01
            :ARG0 s5p
            :ARG1 (s5bz / 保证
                :mod (s5fz / 法制))
            :temporal (s5n / 年间
                :op1 (s5ming2 / 明代))
            :mod (s5yi2 / 亦)
            :aspect performance))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6d / 代
        :quant 2
        :mod (s6a / and
            :op1 (s6ming / 明)
            :op2 (s6qing / 清)))
    :place (s6e / 地
        :mod (s6g / 各)
        :part-of (s6c / country
            :name (s6n / name :op1 "中国")))
    :manner (s6da / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7z / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect performance)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7k / 种
        :quant 1
        :part-of (s7f / 方法
            :quant 3
            :unit (s7u / 种)
            :purpose (s7t / 表扬-01
                :ARG0 (s7c / 朝廷)
                :ARG1 (s7j / 旌表
                    :mod (s7zj / 贞节))
                :aspect habitual)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-reason-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :mod (s8q / 清代))
        :ARG1 (s8c / 节孝祠)
        :place (s8e / 地
            :mod (s8g / 各)
            :part-of (s8z / country
                :name (s8n / name :op1 "中国")))
        :temporal (s8t / 最后)
        :aspect performance)
    :ARG2 (s8a / 达-01
        :polarity -
        :ARG0 (s8sh / 数目
            :possessor (s8y / 银两
                :ARG1-of (s8b / 拨发-01
                    :purpose (s8j / 建-01
                        :ARG1 (s8p / 牌坊)
                        :aspect performance)
                    :aspect performance)))
        :ARG1 (s8x / 效果
            :ARG1-of (s8w / 彰显-01
                :ARG1 (s8sj / and
                    :op1 (s8j1 / 守节-01 :aspect habitual)
                    :op2 (s8j2 / 守孝-00 :aspect habitual))
                :aspect state))
        :reason (s8yx / 有限-01
            :ARG0 s8sh
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9x / 实行-01
    :ARG0 (s9z / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9j / 旌表
        :mod (s9t / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9k / 建立-01
            :ARG1 (s9g / country
                :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10c / 冲击-01
        :ARG0 (s10q / 倡议
            :topic (s10a / and
                :op1 (s10j / 解放
                    :mod (s10f / 女性))
                :op2 (s10p / 平等
                    :mod (s10nn / 男女)))
            :ARG1-of (s10y / 引发-01
                :ARG0 (s10yd / 运动
                    :mod (s10xw / 新文化))
                :aspect performance))
        :ARG1 (s10x / 习惯
            :mod (s10fs / 风俗)
            :ARG0-of (s10r / 要求-02
                :ARG1 s10f
                :ARG2 (s10k / 恪守-00
                    :ARG0 s10f
                    :ARG1 (s10zj / 贞节)
                    :aspect state)
                :aspect state))
        :temporal (s10bj / 不久)
        :mod (s10ji / 即)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11j / 旌表
        :mod (s11t / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect process))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12k / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
        :aspect performance)
    :op2 (s12d / 发现-01
        :ARG0 s12o
        :ARG1 (s12p / 牌坊
            :quant 1
            :unit (s12u / 座)
            :mod (s12m / 贞孝)
            :mod (s12m2 / 节烈)
            :ARG1-of (s12h / have-degree-91
                :ARG2 (s12ho / 后)
                :ARG3 (s12zu / 最))
            :ARG1-of (s12x / 现存-01
                :ARG0 (s12g / country
                    :name (s12gn / name :op1 "中国"))
                :aspect state)
            :ARG1-of (s12kz / 考证-01
                :ARG1 (s12sj / 时间)
                :aspect state))
        :aspect performance)
    :temporal (s12t / date-entity
        :year 2015))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :mod (s13z / 这座))
        :ARG1 (s13c / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :place (s13t / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :place (s13x / 县
                    :mod (s13g / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13m / 村民
            :mod (s13d / 当地)
            :affectee (s13l / individual-person
                :name (s13n3 / name :op1 "廖黄氏")
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13h / 寡妇
                        :ARG0-of (s13s / 守节-01
                            :aspect state)))))
        :ARG1 s13p
        :temporal (s13y / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14sh / 上
            :op1 (s14p / 牌坊))
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :mod (s14j / 节励松筠)
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-91
                        :ARG2 (s14g / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14da / 大)
                            :ord (s14r / ordinal-entity :value 2))))
                :aspect performance))
        :ARG2 (s14sh2 / 上
            :op1 s14s)
        :mod (s14ze / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01
        :ARG0 (s15x / 形式
            :mod (s15j / 建筑))
        :mod (s15l / 略)
        :reason (s15y / 因应-01
            :ARG1 (s15q / 地区
                :mod (s15g / 各))
            :aspect state)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 (s15yb / 一般)
            :ARG2 (s15p / 形式
                :mod (s15pl / 牌楼))
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15m / 形式
                :mod (s15mb / 墓碑))
            :mod (s15ze / 则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :mod (s16c / 常用)
            :place (s16sm / 上面))
        :ARG2 (s16e / and
            :op1 (s16q / 钦旌节孝)
            :op2 (s16dg / 等))
        :aspect state)
    :op2 (s16o / and
        :op1 (s16j / 记载-01
            :ARG2 (s16qx / 其下)
            :ARG1 (s16sj / 事迹
                :mod (s16zl / 资料)
                :possessor (s16f / 节妇))
            :aspect state)
        :op2 (s16fu / 附-01
            :ARG2 (s16lc / 两侧)
            :ARG1 (s16ds / and
                :op1 (s16dl / 对联)
                :op2 (s16sju / 诗句)
                :mod (s16xg / 相关))
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17d / 得到-01
    :ARG0 (s17p / 牌坊
        :mod (s17m / 贞孝节烈))
    :ARG1 (s17z / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1 s17p
        :ARG2 (s17x / 兴建-01
            :ARG1 s17p
            :aspect performance)
        :aspect performance)
    :mod (s17b / 必须)
    :mod (s17c / 才)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18g / 掌控-01
        :ARG0 (s18d / 官
            :mod (s18di / 地方))
        :ARG1 (s18x / 程序
            :mod (s18j / 建造))
        :aspect state)
    :op2 (s18b / 报告-01
        :ARG0 s18d
        :ARG2 (s18z / 督抚
            :mod (s18zs / 直省))
        :temporal (s18h / 后
            :op1 (s18cf / 查访-01
                :ARG0 s18d
                :aspect performance))
        :aspect performance)
    :op3 (s18q / 奏请-00
        :ARG0 s18d
        :ARG1 (s18jb / 旌表)
        :temporal (s18sb / 上报-01
            :ARG0 s18d
            :ARG2 (s18lb / government-organization
                :name (s18n / name :op1 "礼部"))
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19z / 政府)
        :ARG1 (s19r / and
            :op1 (s19ry / 人
                :ARG1-of (s19b / 褒扬-01
                    :aspect performance)
                :mod (s19jb / 旌表
                    :mod (s19zj / 贞节)))
            :op2 (s19jq / 家属)
            :op3 (s19tx / 同乡))
        :ARG2 (s19c / and
            :op1 (s19j / 建-01
                :ARG0 s19r
                :ARG1 (s19f / 坊)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19r
                :ARG1 (s19bei / 碑)
                :aspect performance))
        :temporal (s19t / 时期
            :op1 (s19zf / 政府
                :mod (s19bf / 北洋)))
        :aspect performance)
    :op2 (s19w / 撰-00
        :ARG0 (s19g / 官员
            :mod (s19d / 地方))
        :ARG1 (s19bw / 碑文)
        :mod (s19yi / 亦)
        :manner (s19qin / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20e / implicit-argument
    :example (s20x / 撰写-01
        :ARG0 (s20h / individual-person
            :name (s20n / name :op1 "黄绶")
            :ARG1-of (s20o / have-org-role-91
                :ARG2 (s20g / government-organization
                    :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20jc / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20p / individual-person
            :name (s20n3 / name :op1 "牛萧福贞")
            :ARG1-of (s20i / identity-91
                :ARG2 (s20gf / 寡妇
                    :ARG1-of (s20s / 死-01
                        :manner (s20c / 惨)
                        :place (s20cd / city
                            :name (s20n4 / name :op1 "成都"))
                        :aspect performance))))
        :temporal (s20d / date-entity
            :year 1924
            :month 11)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21r / local-region
            :name (s21n / name :op1 "台金" :op2 "地区"))
        :ARG2 (s21p / 牌坊
            :quant (s21l2 / 至少
                :op1 10)
            :unit (s21u / 座)
            :mod (s21m / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21f / building
            :name (s21n2 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :part-of s21p
            :ARG1-of (s21w / 位于-01
                :ARG1 (s21j / county
                    :name (s21n3 / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21gd / 国定))
        :mod (s21z / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22q / 其他)
        :ARG0-of (s22y / 有名-01
            :aspect state)
        :mod (s22m / 贞孝)
        :mod (s22m2 / 节烈))
    :ARG1 (s22a / and
        :op1 (s22l / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG1-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22n2 / name :op1 "大甲区")
                    :place (s22t / city
                        :name (s22n3 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22h / building
            :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG1-of (s22w2 / 位于-01
                :ARG1 (s22k / park
                    :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :place (s22tb / city
                        :name (s22n6 / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e1 / exist-91
        :ARG1 (s23x / city
            :name (s23n / name :op1 "厦门市")
            :place (s23f / province
                :name (s23n2 / name :op1 "福建省")))
        :ARG2 (s23p / 牌坊
            :quant 11
            :unit (s23u / 座)
            :mod (s23zg / 总共)
            :mod (s23m / 贞孝)
            :mod (s23m2 / 节烈))
        :temporal (s23t / 现在)
        :mod (s23h / 还)
        :source (s23r / 报道-01
            :ARG0 (s23w / newspaper
                :name (s23n3 / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity
                :year 2013)
            :aspect performance)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23hn / province
            :name (s23n4 / name :op1 "湖南省"))
        :ARG2 (s23p2 / 牌坊
            :quant (s23l / 至少
                :op1 1)
            :unit (s23u2 / 座))
        :mod (s23ze / 则)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24z / 贞节))
            :ARG1 (s24zy / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24zp / 糟粕
                :part-of (s24fj / 社会
                    :mod (s24f / 封建)))
            :aspect state))
    :manner (s24pb / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25d / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 牌坊
                :mod (s25z / 贞节))
            :ARG2 (s25g / 工具
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25dh / 大户)
                        :ARG1-of (s25f / 富有-01
                            :aspect state))
                    :ARG1 (s25dw / 地位
                        :mod (s25xh / 显赫)
                        :possessor s25h)
                    :aspect habitual))
            :mod (s25qs / 其实)
            :aspect state)
        :op2 (s25j / 进行-01
            :polarity -
            :ARG0 s25h
            :ARG1 (s25gh / 关怀-01
                :ARG0 s25h
                :ARG1 (s25fn / 妇女
                    :ARG0-of (s25sj / 守节-01
                        :aspect state))
                :aspect activity)
            :mod (s25zz / 真正)
            :mod (s25bing / 并)
            :aspect activity))
    :mod (s25yi / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s4h)
               (document-creation-time :before s5b)
               (document-creation-time :before s6x)
               (document-creation-time :before s7i)
               (document-creation-time :before s8h)
               (document-creation-time :before s9x)
               (document-creation-time :before s10c)
               (document-creation-time :before s11f)
               (s6x :after s7b)
               (s7b :after s8s)
               (s9k :before s9x)
               (s9x :after s10c)
               (s10c :after s11f)
               (s11z :before s11f)
               (document-creation-time :before s12t)
               (s12t :overlap s12d)
               (s12k :before s12d)
               (s13y :before s12d)
               (document-creation-time :before s13w)
               (document-creation-time :before s13j)
               (document-creation-time :before s14f)
               (s14f :overlap s14k)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s17d)
               (document-creation-time :overlap s18g)
               (s18g :after s18b)
               (s18b :after s18q)
               (document-creation-time :before s19y)
               (s19y :overlap s19w)
               (document-creation-time :before s20d)
               (s20d :overlap s20x)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21l)
               (document-creation-time :overlap s22b)
               (document-creation-time :before s23d)
               (s23d :overlap s23r)
               (document-creation-time :overlap s23e1)
               (document-creation-time :overlap s23e2)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s25r))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s3h)
            (author :full-affirmative s4h)
            (author :full-affirmative s5b)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s8h)
            (author :full-affirmative s9x)
            (author :full-affirmative s10c)
            (author :full-affirmative s11f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12d)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s15b)
            (author :full-affirmative s16i)
            (author :partial-affirmative s16j)
            (author :partial-affirmative s16fu)
            (author :full-affirmative s17d)
            (s17d :unspecified s17x)
            (author :full-affirmative s18g)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s19y)
            (author :full-affirmative s19w)
            (author :full-affirmative s20x)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s22b)
            (author :full-affirmative s23e1)
            (author :full-affirmative s23e2)
            (s23w :partial-affirmative s23e1)
            (author :full-affirmative s24r)
            (s24r :full-affirmative s24b)
            (s24r :full-affirmative s24i)
            (author :full-affirmative s25r)
            (s25r :full-affirmative s25i)
            (s25r :full-affirmative s25j))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s17p)
            (s17p :same-entity s21p)
            (s21p :same-entity s23p)
            (s7j :same-entity s9j)
            (s9j :same-entity s11j)
            (s9z :same-entity s19zf)
            (s7z :same-entity s19z)
            (s5jb :same-entity s7j)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1x / 牌坊
            :mod (s1x4 / 贞孝)
            :mod (s1x8 / 节烈))
        :ARG2 (s1x5 / 牌坊
            :quant (s1x6 / 一)
            :unit (s1x7 / 种)))
    :ARG2 (s1x2 / 产物
        :mod (s1x3 / 文化)
        :era (s1x9 / 古代
            :place (s1c / country
                :name (s1n / name
                    :op1 "中国")))))

# ::snt 2
# sentence level graph:
(s2i2 / identity-91
    :ARG1 (s2x / 牌坊
        :mod (s2x11 / 贞孝)
        :mod (s2x12 / 节烈))
    :ARG2 (s2x5 / 产物)
    :cause (s2x6 / 制度
        :mod (s2x2 / 旌表
            :mod (s2x8 / 贞节))
        :place (s2x9 / 社会
            :mod (s2x10 / 封建)
            :place (s2c / country
                :name (s2n2 / name
                    :op1 "中国")))))

# ::snt 3
# sentence level graph:
(s3h3 / have-cause-91
    :ARG1 (s3x / 看重-01
        :ARG0 (s3x2 / 社会
            :place (s3c2 / country
                :name (s3n / name
                    :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3x3 / 贞操)
            :op2 (s3x5 / 孝义)
            :possessor-of (s3x6 / 妇女))
        :degree (s3x7 / 非常)
        :aspect state
        :era (s3x17 / 时代
            :mod (s3x16 / 封建)))
    :ARG2 (s3i / identity-91
        :ARG1 (s3x8 / 牌坊
            :mod (s3x9 / 贞孝节烈))
        :ARG2 (s3x10 / 奖励
            :purpose (s3x11 / 表扬-01
                :ARG1 (s3x12 / 行为
                    :mod (s3a2 / and
                        :op1 (s3x13 / 守节)
                        :op2 (s3x14 / 守孝)))
                :ARG2 (s3x15 / 女性)
                :aspect performance))))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-01
        :ARG0 (s4a / 牌坊
            :mod (s4x9 / 贞孝节烈))
        :ARG1 (s4x7 / 牌坊
            :mod (s4a2 / and
                :op1 (s4x10 / 贞节)
                :op2 (s4x / 贞寿)
                :op3 (s4x11 / 贞烈)
                :op4 (s4x12 / 节孝)
                :op5 (s4x13 / 节烈)))
        :mod (s4i / 亦)
        :aspect performance)
    :ARG2 (s4x2 / 同-00
        :ARG0 (s4j / 事迹
            :possessor-of (s4p / 人士
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)
                :quant (s4x4 / 每)
                :unit (s4x3 / 个))
            :mod (s4x6 / 生平))
        :polarity -
        :mod (s4x5 / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :op1 (s5x / 存在-01
        :ARG0 (s5x2 / 制度
            :mod (s5x10 / 贞节
                :mod (s5x18 / 旌表)))
        :temporal (s5x4 / 秦代)
        :aspect state
        :mod (s5x5 / 已经)
        :mod (s5x13 / 早))
    :op2 (s5c / consecutive
        :ARG1 (s5x6 / 追溯-02
            :ARG1 (s5x7 / 记载
                :topic (s5x8 / 牌坊
                    :mod (s5x9 / 贞孝节烈))
                :mod (s5x14 / 早
                    :degree-of (s5x15 / 最)))
            :ARG2 (s5x3 / 明代)
            :aspect performance)
        :ARG2 (s5x11 / 得到-01
            :ARG0 s5x8
            :ARG1 (s5x12 / 保证
                :mod (s5x17 / 法制))
            :aspect performance
            :temporal (s5x20 / 年間
                :op1 (s5x16 / 明代)))))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6x2 / 牌坊
        :mod (s6x3 / 贞孝节烈))
    :temporal (s6x4 / 明清
        :quant (s6x7 / 二)
        :unit (s6x8 / 代))
    :place (s6x5 / 各地
        :part (s6c / country
            :name (s6n / name
                :op1 "中国")))
    :manner (s6x6 / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 拨发-01
        :ARG0 (s7g / government-organization
            :name (s7n / name
                :op1 "政府")
            :mod (s7x4 / 当局))
        :ARG1 (s7x5 / 银两)
        :purpose (s7x6 / 兴建-01
            :ARG1 (s7x7 / 牌坊
                :mod (s7x8 / 贞孝节烈))
            :aspect performance))
    :ARG2 (s7x9 / 一种
        :mod (s7x10 / 其中
            :refer-number non-singular)
        :domain (s7x11 / 方法
            :quant "三"
            :purpose (s7x12 / 表扬-01
                :ARG0 (s7x13 / 朝廷)
                :ARG1 (s7x3 / 旌表
                    :mod (s7x14 / 贞节))
                :aspect performance)))
    :era (s7x / 清代))

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8x / 设立-01
        :ARG0 (s8x11 / 当局
            :era (s8x12 / 清代))
        :ARG1 (s8x9 / 节孝祠)
        :place (s8c2 / country
            :name (s8n / name
                :op1 "中国")
            :quant (s8x19 / 各)
            :unit (s8x20 / 地))
        :aspect performance)
    :ARG2 (s8c / consecutive
        :ARG1 (s8x13 / 有限-01
            :ARG0 (s8x18 / 数目
                :mod (s8x5 / 银两
                    :ARG1-of (s8x2 / 拨发-01
                        :purpose (s8x3 / 建-01
                            :ARG1 (s8x4 / 牌坊)
                            :aspect process)
                        :aspect performance)))
            :temporal (s8x6 / 最后)
            :aspect state)
        :ARG2 (s8x14 / 达到-01
            :ARG1 (s8x17 / 效果)
            :polarity -
            :mod (s8x8 / 彰显-01
                :ARG1 (s8a / and
                    :op1 (s8x15 / 守节)
                    :op2 (s8x16 / 守孝))
                :aspect performance)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9x / 实行-01
    :ARG0 (s9x2 / government
        :mod (s9x3 / 北洋))
    :ARG1 (s9x4 / 旌表
        :mod (s9x5 / 贞节))
    :mod (s9x6 / 仍)
    :temporal (s9x7 / 建立-01
        :ARG0 (s9c / country
            :name (s9n / name
                :op1 "中华民国"))
        :aspect performance
        :mod (s9x8 / 后))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10x17 / 遭到-01
        :ARG0 (s10x32 / 习惯
            :mod (s10x / 风俗)
            :mod (s10x2 / 要求-02
                :ARG1 (s10x4 / 女性)
                :ARG2 (s10x5 / 恪守-01
                    :ARG1 (s10x3 / 贞节)
                    :aspect state)
                :aspect performance))
        :ARG1 (s10x27 / 冲击-01
            :ARG1 s10x32
            :aspect performance)
        :cause (s10a3 / and
            :op1 (s10x22 / 解放-01
                :ARG1 (s10x26 / 女性)
                :ARG1-of (s10x23 / 引发-01
                    :ARG0 (s10x6 / 运动
                        :mod (s10x25 / 新文化))
                    :aspect performance)
                :aspect performance)
            :op2 (s10x19 / 倡议-01
                :ARG1 (s10a4 / and
                    :op1 (s10x20 / 平等-01
                        :ARG1 (s10x21 / 男女)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :temporal (s10x18 / 不久))

# ::snt 11
# sentence level graph:
(s11x / 废除-01
    :ARG1 (s11x4 / 旌表
        :mod (s11x5 / 贞节))
    :temporal (s11x2 / 执政-01
        :ARG0 (s11x3 / 国民政府)
        :aspect performance
        :mod (s11x6 / 后))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 考查-00
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "湖南省"
                :op5 "衡阳县"
                :op6 "文物局")))
    :op2 (s12x2 / 发现-01
        :ARG0 s12g
        :ARG1 (s12x3 / 牌坊
            :mod (s12x4 / 贞孝节烈)
            :quant (s12x5 / 一)
            :unit (s12x6 / 座)
            :mod (s12x7 / 最后)
            :mod (s12a2 / and
                :op1 (s12x8 / 现存-01
                    :place (s12x10 / 中国)
                    :aspect state)
                :op2 (s12x9 / 考证-01
                    :ARG1 (s12x11 / 时间)
                    :mod (s12x12 / 可)
                    :aspect process))))
    :year 2015)

# ::snt 13
# sentence level graph:
(s13a / and
    :ARG1 (s13x / 位于-01
        :ARG0 (s13x13 / 牌坊
            :quant (s13x14 / 这)
            :unit (s13x15 / 座))
        :ARG1 (s13x7 / 村
            :name (s13x16 / 柳树)
            :part-of (s13x17 / 镇
                :name (s13x18 / 台源)
                :part-of (s13c / county
                    :name (s13n2 / name
                        :op1 "县")
                    :quant (s13x19 / 该))))
        :aspect state)
    :ARG2 (s13x2 / 建-01
        :ARG0 (s13x3 / 村民
            :mod (s13x4 / 当地))
        :aspect performance
        :degree intensifier
        :affectee (s13i2 / individual-person
            :name (s13n3 / name
                :op1 "廖黄氏")
            :mod (s13x8 / 寡妇
                :mod (s13x9 / 守节)))
        :year 1921))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14x / 放上-01
        :ARG1 (s14x3 / 石匾)
        :aspect performance
        :place (s14x2 / 牌坊
            :direction (s14x6 / 上)))
    :op2 (s14x4 / 刻-01
        :ARG0 (s14i / individual-person
            :name (s14n / name
                :op1 "徐世昌")
            :ARG1-of (s14h / have-rel-role-91
                :ARG2 (s14x10 / 总统)
                :ARG3 (s14c / country
                    :name (s14n3 / name
                        :op1 "中华民国"))
                :unit (s14u / 任)
                :quant (s14x8 / 第二)
                :aspect state))
        :ARG1 (s14x5 / 四字
            :mod "节励松筠"
            :ARG1-of (s14x9 / 题写-01
                :ARG0 s14i
                :aspect performance))
        :aspect performance
        :place (s14x7 / 石匾)))

# ::snt 15
# sentence level graph:
(s15c / contrast-01
    :ARG1 (s15x / 同-01
        :ARG0 (s15x2 / 形式
            :mod (s15x3 / 建筑))
        :reason (s15x4 / 因应-01
            :ARG1 (s15x5 / 地区
                :quant (s15x6 / 各))
            :aspect state)
        :aspect state
        :polarity -
        :mod (s15x15 / 略有))
    :ARG2 (s15a / and-contrast
        :ARG1 (s15i2 / identity-91
            :ARG1 (s15x16 / 一般
                :mod-of s15x2)
            :ARG2 (s15x8 / 形式
                :mod (s15x9 / 牌楼))
            :aspect state)
        :ARG2 (s15i3 / identity-91
            :ARG1 (s15x17 / 少数
                :mod-of s15x2)
            :ARG2 (s15x12 / 形式
                :mod (s15x13 / 墓碑))
            :aspect state))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / and
    :ARG1 (s16i2 / identity-91
        :ARG1 (s16x11 / 字
            :mod (s16x12 / 大)
            :quant (s16x13 / 四)
            :ARG1-of (s16x8 / 常用-01
                :aspect habitual))
        :ARG2 (s16h / have-example-91
            :ARG1 s16x11
            :ARG2 (s16x16 / 钦旌节孝))
        :place (s16i4 / implicit-argument
            :part (s16x15 / 上面))
        :aspect state)
    :ARG2 (s16o / or
        :ARG1 (s16x6 / 记载-01
            :ARG1 (s16a2 / and
                :op1 (s16x18 / 事迹)
                :op2 (s16x19 / 资料
                    :topic (s16x9 / 节妇)))
            :aspect performance
            :place (s16i3 / implicit-argument
                :part (s16x7 / 其下)))
        :ARG2 (s16x / 附-01
            :ARG1 (s16x3 / 诗句
                :mod (s16x4 / 对联))
            :aspect performance
            :ARG0-of (s16x5 / 相关-01
                :aspect state)
            :place (s16i5 / implicit-argument
                :part (s16x2 / 两侧)))))

# ::snt 17
# sentence level graph:
(s17x / 兴建-01
    :ARG1 (s17x2 / 牌坊
        :mod (s17x3 / 贞孝节烈))
    :condition (s17x4 / 准许-01
        :ARG0 (s17g / government-organization
            :name (s17n / name
                :op1 "官方"))
        :ARG1-of (s17x6 / 得到-01
            :aspect performance
            :mod (s17x7 / 必须))
        :aspect performance)
    :mod (s17x8 / 才能)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 掌控-01
    :ARG0 (s18x2 / 官
        :mod (s18x3 / 地方))
    :ARG1 (s18x4 / 程序
        :mod (s18x5 / 建造))
    :aspect state
    :consecutive (s18c / consecutive
        :ARG1 (s18x6 / 报告-01
            :ARG0 s18x2
            :ARG2 (s18x7 / 督抚
                :mod (s18x8 / 直省)
                :ARG1-of (s18h / have-rel-role-91))
            :temporal (s18x9 / 查访-01
                :ARG0 s18x2
                :ARG1 s18x4
                :mod (s18x13 / 后)
                :aspect performance)
            :aspect performance)
        :ARG2 (s18x14 / 上报-01
            :ARG2 (s18g / government-organization
                :name (s18n / name
                    :op1 "礼部"))
            :purpose (s18x10 / 奏请-00
                :ARG1 (s18x15 / 旌表)
                :aspect performance)
            :aspect performance
            :mod (s18x11 / 在))))

# ::snt 19
# sentence level graph:
(s19x / 允许-01
    :ARG0 (s19x2 / 政府)
    :ARG1 (s19a / and
        :ARG1 (s19a2 / and
            :ARG1 (s19x3 / 建坊-00
                :ARG0 (s19a3 / and
                    :op1 (s19x13 / 人
                        :ARG1-of (s19x16 / 褒扬-01
                            :source (s19x17 / 旌表
                                :mod (s19x18 / 贞节))
                            :aspect performance))
                    :op2 (s19x14 / 家属
                        :ARG4-of (s19h2 / have-rel-role-91
                            :ARG1 s19x13
                            :aspect state))
                    :op3 (s19x15 / 同乡
                        :ARG4-of (s19h3 / have-rel-role-91
                            :ARG1 s19x13)))
                :ARG2 (s19x4 / 立-01)
                :affectee s19x13
                :aspect performance))
        :ARG2 (s19x7 / 撰-00
            :ARG0 (s19x9 / 官员
                :mod (s19x10 / 地方)
                :ARG1-of (s19h / have-rel-role-91
                    :aspect state))
            :ARG2 (s19x19 / 碑文)
            :manner (s19x8 / 亲)
            :mod (s19x20 / 亦)
            :aspect performance))
    :temporal (s19g / government-organization
        :name (s19n / name
            :op1 "北洋"
            :op2 "政府"
            :op3 "时期"))
    :aspect state)

# ::snt 20
# sentence level graph:
(s20h / have-example-91
    :ARG1 (s20i2 / implicit-predicate)
    :ARG2 (s20x / 撰写-01
        :ARG0 (s20i4 / individual-person
            :name (s20n4 / name
                :op1 "黄绶")
            :ARG1-of (s20h2 / have-rel-role-91
                :ARG2 (s20o / organization
                    :name (s20n3 / name
                        :op1 "四川"
                        :op2 "高等"
                        :op3 "检察厅"))
                :ARG3 (s20x6 / 检察长)
                :aspect state))
        :ARG1 (s20x5 / 碑文)
        :affectee (s20i3 / individual-person
            :name (s20n2 / name
                :op1 "牛萧福贞"
                :ARG0-of (s20x3 / 惨死-01))
            :mod (s20x4 / 寡妇)
            :place (s20c / city
                :name (s20n5 / name
                    :op1 "成都")))
        :aspect performance)
    :aspect state
    :era (s20x7 / 民国
        :year (s20x8 / 十三)
        :month (s20x9 / 十一)))

# ::snt 21
# sentence level graph:
(s21a / and
    :ARG1 (s21e / exist-91
        :ARG0 (s21x24 / 地区
            :direction (s21x25 / 内)
            :mod (s21x26 / 台金))
        :ARG1 (s21x19 / 牌坊
            :mod (s21x20 / 至少)
            :mod (s21x21 / 节烈)
            :mod (s21x22 / 贞孝)
            :unit (s21x23 / 座)
            :quant 10)
        :aspect state)
    :ARG2 (s21x / 列为-01
        :ARG1 (s21x2 / 牌坊
            :name (s21n / name
                :op1 "邱良功"
                :op2 "母"
                :op3 "节孝坊")
            :ARG0-of (s21x5 / 位于-01
                :ARG1 (s21c / county
                    :name (s21n2 / name
                        :op1 "金门"))
                :aspect state))
        :ARG2 (s21x3 / 古迹
            :mod (s21x4 / 国定))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22h / have-example-91
    :ARG1 (s22i2 / implicit-predicate)
    :ARG2 (s22x / 包括-01
        :ARG0 (s22x5 / 牌坊
            :mod (s22x6 / 其他)
            :mod (s22x7 / 有名)
            :mod (s22x8 / 节烈)
            :mod (s22x9 / 贞孝))
        :ARG1 (s22a / and
            :op1 (s22x4 / 贞孝坊
                :mod (s22i3 / individual-person
                    :name (s22n5 / name
                        :op1 "林氏"))
                :place (s22d / district
                    :name (s22n4 / name
                        :op1 "大甲区")
                    :part-of (s22c2 / city
                        :name (s22n3 / name
                            :op1 "台中市"))))
            :op2 (s22x2 / 节孝坊
                :mod (s22i4 / individual-person
                    :name (s22n6 / name
                        :op1 "黄氏"))
                :place (s22p / park
                    :name (s22n2 / name
                        :op1 "二二八和平纪念公园")
                    :direction (s22x3 / 内)
                    :part-of (s22c / city
                        :name (s22n / name
                            :op1 "台北市")))))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and-contrast
    :op1 (s23x / 有-03
        :ARG1 (s23p2 / place
            :name (s23n / name
                :op1 (s23p / province
                    :name (s23n4 / name
                        :op1 "福建省"))
                :op2 (s23c / city
                    :name (s23n5 / name
                        :op1 "厦门市"))))
        :ARG2 (s23x2 / 牌坊
            :mod (s23x3 / 贞孝)
            :mod (s23x4 / 节烈)
            :quant 11
            :unit (s23x5 / 座)
            :mod (s23x6 / 总共))
        :temporal (s23x7 / 现在)
        :mod (s23x8 / 还)
        :aspect state)
    :op2 (s23x9 / 有-03
        :ARG1 (s23p3 / province
            :name (s23n6 / name
                :op1 "湖南省"))
        :ARG2 (s23x10 / 牌坊
            :quant 1
            :unit (s23x11 / 座)
            :mod (s23x12 / 至少))
        :aspect state)
    :source (s23x13 / 报道
        :source (s23n2 / newspaper
            :name (s23n7 / name
                :op1 "厦门"
                :op2 "晚报")))
    :year 2013)

# ::snt 24
# sentence level graph:
(s24x / 认为-01
    :ARG0 (s24x2 / 社会
        :mod (s24x3 / 现代))
    :ARG1 (s24a / and
        :ARG1 (s24a2 / and
            :ARG1 (s24x5 / 束缚-01
                :ARG0 (s24x15 / 牌坊
                    :mod (s24x16 / 贞节))
                :ARG1 (s24x13 / 自由
                    :possessor-of (s24x14 / 女子))
                :aspect performance))
        :ARG2 (s24i2 / identity-91
            :ARG1 s24x15
            :ARG2 (s24x10 / 糟粕
                :mod (s24x11 / 社会
                    :era (s24x12 / 封建)))
            :aspect state))
    :mod (s24x17 / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25x / 认为-01
    :ARG0 (s25x2 / 学者
        :mod (s25x3 / 现代))
    :ARG1 (s25a / and-contrast
        :ARG1 (s25i2 / identity-91
            :ARG1 s25x20
            :ARG2 (s25x10 / 工具
                :instrument-of (s25x17 / 炫耀-01
                    :ARG0 (s25x21 / 人家
                        :mod (s25x22 / 大户)
                        :mod (s25x23 / 富有))
                    :ARG1 (s25x24 / 地位
                        :mod (s25x16 / 显赫))
                    :aspect performance))
            :mod (s25x19 / 其实))
        :ARG2 (s25x9 / 关怀-01
            :ARG1 (s25x6 / 妇女
                :mod (s25x7 / 守节))
            :mod (s25x18 / 并未)
            :mod (s25x8 / 真正)
            :ARG1-of (s25x11 / 进行-01)
            :aspect process
            :polarity -)
        :topic (s25x20 / 贞节牌坊))
    :mod (s25x4 / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1i2)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (document-creation-time :before s3i)
        (past-reference :depends-on s3x11)
        (document-creation-time :overlap s4q)
        (document-creation-time :overlap s4x2)
        (document-creation-time :before s4b)
        (document-creation-time :overlap s5x)
        (document-creation-time :overlap s5x6)
        (document-creation-time :before s5x11)
        (document-creation-time :before s6x)
        (document-creation-time :overlap s7i2)
        (document-creation-time :before s7x2)
        (s7x2 :after s7x6)
        (document-creation-time :before s7x6)
        (document-creation-time :before s7x3)
        (document-creation-time :before s7x12)
        (document-creation-time :before s8x2)
        (s8x2 :after s8x13)
        (s8x2 :after s8x3)
        (s8x2 :after s8x14)
        (s8x14 :depends-on s8x8)
        (s8x13 :after s8x)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x4)
        (s9x7 :after s9x)
        (document-creation-time :before s10x27)
        (document-creation-time :before s10x22)
        (document-creation-time :before s10x23)
        (document-creation-time :before s10x19)
        (document-creation-time :before s10x20)
        (s10x22 :after s10x23)
        (s10x19 :after s10x20)
        (s10x22 :overlap s10x19)
        (s10x2 :depends-on s10x5)
        (s11x :after s10b)
        (document-creation-time :before s11x)
        (document-creation-time :before s11x2)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x2)
        (document-creation-time :overlap s13x)
        (document-creation-time :before s13x2)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x4)
        (document-creation-time :before s14x9)
        (s14x9 :before s14x4)
        (s14x4 :before s14x)
        (document-creation-time :overlap s15x)
        (document-creation-time :overlap s15i2)
        (document-creation-time :overlap s15i3)
        (past-reference :depends-on s15x4)
        (document-creation-time :before s16x8)
        (document-creation-time :overlap s16x6)
        (document-creation-time :overlap s16x)
        (document-creation-time :overlap s16x5)
        (document-creation-time :before s17x)
        (s17x :before s17x6)
        (document-creation-time :before s17x6)
        (document-creation-time :depends-on s17x4)
        (past-reference :depends-on s19h3)
        (s19x :after s19x4)
        (s19x3 :overlap s19x16)
        (s19a2 :overlap s19x7)
        (document-creation-time :before s19x)
        (document-creation-time :before s19x3)
        (document-creation-time :before s19x16)
        (document-creation-time :before s19x7)
        (document-creation-time :before s20x)
        (document-creation-time :before s20x3)
        (s20x :before s20x3)
        (past-reference :depends-on s20h)
        (document-creation-time :overlap s21x)
        (document-creation-time :overlap s21x5)
        (document-creation-time :overlap s22x)
        (document-creation-time :overlap s23x)
        (document-creation-time :overlap s23x9)
        (document-creation-time :overlap s24x)
        (document-creation-time :overlap s24x5)
        (document-creation-time :overlap s24i2)
        (document-creation-time :overlap s25x)
        (document-creation-time :overlap s25i2)
        (document-creation-time :before s25i2)
        (document-creation-time :before s25x9))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1i)
        (root :modal author)
        (author :full-affirmative s2i2)
        (author :full-affirmative s2x2)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x11)
        (root :modal author)
        (author :full-affirmative s4q)
        (author :full-affirmative s4x2)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x13)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x14)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s10x27)
        (author :full-affirmative s10x23)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x20)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x7)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x2)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14h)
        (author :full-affirmative s14x9)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x4)
        (root :modal author)
        (author :partial-affirmative s15x)
        (author :full-affirmative s15i2)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15i3)
        (author :full-affirmative s15c)
        (author :full-affirmative s15i3)
        (root :modal author)
        (author :full-affirmative s16x8)
        (author :full-affirmative s16i2)
        (author :neutral-affirmative s16x6)
        (author :neutral-affirmative s16x)
        (author :full-affirmative s16x5)
        (root :modal author)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x9)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x14)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19h2)
        (author :full-affirmative s19h3)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20h2)
        (author :full-affirmative s20x)
        (author :full-affirmative s20h)
        (author :full-affirmative s20h)
        (root :modal author)
        (author :full-affirmative s21x)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x17)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x))
    :coref ((s1x2 :subset-of s1i2)
        (s1x :same-entity s2x)
        (s1x :same-entity s3x8)
        (s1x :same-entity s4a)
        (s2x6 :same-entity s5x2)
        (s1x :same-entity s5x8)
        (s1x :same-entity s6x2)
        (s1x :same-entity s7x7)
        (s2x6 :same-entity s9x4)
        (s1x :subset-of s12x4)
        (s12x4 :same-entity s13x13)
        (s13x7 :same-entity s13x4)
        (s13x13 :same-entity s14x2)
        (s15x2 :subset-of s15x8)
        (s14x2 :same-entity s16i4)
        (s14x2 :same-entity s16i3)
        (s14x2 :same-entity s16i5)
        (s1x :same-entity s17x2)
        (s19x7 :same-event s20i2)
        (s1x :same-entity s21x19)
        (s21x19 :same-entity s22i2)
        (s22x5 :subset-of s22x4)
        (s22x5 :subset-of s22x2)
        (s1x :subset-of s23x2)
        (s1x :subset-of s23x10)
        (s1x :same-entity s24x15)))

### Differences between run 1 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :quant 一; 一; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; identity-91 :cause 制度; 制度 :mod 旌表; 旌表; 旌表 :mod 贞节; 贞节
  you have, the gold does not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节旌表; 贞节旌表; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; and :op1 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect habitual; and :op2 守孝-00; 守孝-00; 守孝-00 :ARG0 女性; 守孝-00 :aspect habitual; 表扬-01 :aspect state; identity-91 :mod 则; 则; identity-91 :aspect state ... (5 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个 ... (4 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; and :op6 等; 等; 区分-02 :mod 亦; 区分-02 :aspect state; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :mod 每个 ... (3 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载 :topic 牌坊; 记载 :mod 早; 早; 最 :degree 早; 追溯-02 :ARG2 明代 ... (7 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 有关-01 :ARG0 记载; 有关-01 ... (16 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 2; 代 :mod 明清; 兴建-01 :place 地; 地; 地 :mod 各; 各; country :part 地; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"; 方法 :purpose 表扬-01 ... (2 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 1; 方法 :unit 种; 种; include-91 :ARG1 方法; include-91; include-91 :ARG2 方法; 方法; 方法 :quant 3 ... (5 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01; 达到-01 :ARG1 效果 ... (8 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :place 地; 地 :mod 各; country :part 地; 设立-01 :temporal 最后; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 达不到-00; 达不到-00; 达不到-00 :ARG0 当局; 达不到-00 :ARG1 效果; 彰显-01 :ARG1 效果 ... (10 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect process
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯; 习惯 :mod 风俗; 风俗; 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; 女性; 引发-01 :ARG1 解放-01; and :op2 倡议-01 ... (5 more)
  you have, the gold does not: but-91 :ARG1 冲击-01; 冲击-01 :ARG0 倡议-01; and :op2 平等-01; 平等-01 :ARG0 男女; 引发-01 :ARG1 倡议-01; 冲击-01 :ARG1 风俗习惯; 风俗习惯; 要求-02 :ARG0 风俗习惯; 恪守-01 :ARG0 女性; 要求-02 :aspect state; 冲击-01 :temporal 不久; 冲击-01 :mod 即; 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect process
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; 牌坊 :quant 一; 一; 牌坊 :mod 最后; 最后; 牌坊 :mod and; 现存-01 :place 中国; 中国; and :op2 考证-01 ... (4 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; name :op1 "文物局"; government-organization :place county; county; county :name name; name; name :op1 "衡阳县"; county :place province; province; province :name name; name; name :op1 "湖南省" ... (27 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县" ... (7 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :place human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; human-settlement :place 县; 县 ... (13 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二 ... (8 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 上; 上 :op1 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :mod 节励松筠; 节励松筠; 题写-01 :ARG1 字; have-org-role-91 :ARG1 individual-person; have-org-role-91 ... (12 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (7 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :reason 地区; 地区 :mod 各; 不同-01 :mod 略; 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; 形式 :mod 建筑 ... (6 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or ... (18 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; 用-01 :ARG1 字; 用-01; 用-01 :frequency 常; 常; 用-01 :aspect habitual; identity-91 :ARG2 and; and :op1 钦旌节孝; and :op2 等; 等; and :op2 or; or :op1 记载-01 ... (16 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :aspect performance; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01; 准许-01 :aspect state; 得到-01 :mod 才; 才; 得到-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name ... (4 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect performance; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :temporal 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 礼部; 礼部
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (12 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 旌表; 表扬-01 :ARG1 人; 表扬-01; 表扬-01 :aspect performance; 家属 :possessor 人; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :aspect performance; and :op2 立-01 ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; individual-person :mod 寡妇; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国 ... (4 more)
  you have, the gold does not: implicit-argument; implicit-argument :example 撰写-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; have-org-role-91 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 惨死-01 :ARG0 寡妇; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal date-entity; date-entity ... (3 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name ... (2 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 内; 内 :op1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant 至少; 至少 :op1 10; 牌坊 :mod 贞孝节烈; 贞孝节烈; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG1 building; name :op1 "金门县" ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person ... (14 more)
  you have, the gold does not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 有名-01 :ARG0 牌坊; 有名-01; 有名-01 :aspect state; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name ... (16 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 有-03 :temporal 现在 ... (14 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 内; 内; 内 :op1 city; city :place province; exist-91 :ARG2 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :source 报道-01; 报道-01 ... (15 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :quote 认为-01; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建; identity-91 :quote 认为-01
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; 地位 :mod 显赫; 显赫; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未 ... (4 more)
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 富有-01 :ARG0 人家; 富有-01; 富有-01 :aspect state; 地位 :possessor 人家; 显赫-01 :ARG0 地位; 显赫-01; 显赫-01 :aspect state; 炫耀-01 :quote 认为-01; 炫耀-01 :aspect state; identity-91 :quote 认为-01 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (116 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (document-creation-time :overlap 不同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (设立-01(s8) :overlap 达不到-00(s8)); (author :full-affirmative 达不到-00(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (实行-01(s9) :before 建立-01(s9)); (实行-01(s9) :after 冲击-01(s10)); (废除-01(s11) :before 执政-01(s11)); (旌表(s9) :same-entity 旌表(s11)); (document-creation-time :before date-entity(s12)); (date-entity(s12) :overlap 考查-01(s12)); (考查-01(s12) :after 发现-01(s12)); (author :full-affirmative 考查-01(s12)) ... (38 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; 产物 :temporal 古代; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :reason 制度; 制度 :mod 贞节; 社会 :part 制度; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性 ... (1 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect habitual; and :op2 守孝-00 ... (14 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00 ... (10 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈; and :op4 牌坊 ... (18 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (8 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊 ... (20 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 2; 代 :mod and; and; and :op1 明; 明; and :op2 清; 清; 兴建-01 :place 地; 地; 地 :mod 各; 各; country :part 地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种; 方法 :quant 3 ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 ... (9 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :place 地; 地 :mod 各; country :part 地; 设立-01 :temporal 最后; have-reason-91 :ARG2 达-01; 达-01; 达-01 :polarity -; 达-01 :ARG0 数目; 数目 :possessor 银两; 建-01 :aspect performance; 达-01 :ARG1 效果 ... (11 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect process
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性 ... (14 more)
  you have, the gold does not: but-91 :ARG1 冲击-01; 冲击-01 :ARG0 倡议; 倡议; 倡议 :topic and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议; 要求-02 :ARG0 习惯; 要求-02 :ARG2 恪守-00; 恪守-00 ... (7 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect process
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod 最后; 最后; 牌坊 :mod and; and; and :op1 现存-01 ... (7 more)
  you have, the gold does not: consecutive; consecutive :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; 考查-01 :aspect performance; consecutive :op2 发现-01; 牌坊 :quant 1; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; have-degree-91 :ARG1 牌坊; have-degree-91; have-degree-91 :ARG2 后 ... (15 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇 ... (11 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这座; 这座; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :place human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; human-settlement :place 县 ... (15 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二 ... (8 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 上; 上 :op1 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :mod 节励松筠; 节励松筠; 题写-01 :ARG1 字; have-org-role-91 :ARG1 individual-person; have-org-role-91 ... (12 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 地区 :quant 各; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 形式 :mod 一般 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :mod 略; 略; 不同-01 :reason 因应-01; 地区 :mod 各; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; and :op2 identity-91; identity-91 :mod 则 ... (1 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or ... (20 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 and; and :op1 钦旌节孝; and :op2 等; 等; and :op2 and; and; and :op1 记载-01; 记载-01 :ARG2 其下; 记载-01 :ARG1 事迹 ... (12 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01; 得到-01 :mod 才; 才; 得到-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 上报-01 :mod 在; 在
  you have, the gold does not: consecutive :op1 掌控-01; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :temporal 上报-01; 上报-01 :ARG0 官
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 建坊-00 :affectee 人 ... (15 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :aspect performance; and :op2 立-01; 立-01 :ARG0 and; 立-01 :ARG1 碑; 碑; 立-01 :aspect performance ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇 ... (8 more)
  you have, the gold does not: implicit-argument; implicit-argument :example 撰写-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 死-01 :ARG1 寡妇; 死-01; 死-01 :manner 惨 ... (7 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name ... (1 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; 牌坊 :quant 至少; 至少 :op1 10; 牌坊 :part building; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name ... (11 more)
  you have, the gold does not: 有名-01 :ARG0 牌坊; 有名-01; 有名-01 :aspect state; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city-district :place city; 位于-01 :aspect state ... (13 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (10 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; city :place province; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013 ... (11 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 社会 :part 糟粕; 社会 :mod 封建; 认为-01 :manner 普遍
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 关怀-01 :mod 真正 ... (4 more)
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 富有-01 :ARG1 人家; 富有-01; 富有-01 :aspect state; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 看重-01(s3)); (author :full-affirmative 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (author :full-affirmative 存在-01(s5)); (author :full-affirmative 追溯-02(s5)); (author :full-affirmative 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)) ... (136 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :overlap have-reason-91(s3)); (author :full-affirmative have-reason-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap have-reason-91(s4)); (author :full-affirmative have-reason-91(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before but-91(s5)); (author :full-affirmative but-91(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (兴建-01(s6) :after 拨发-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before have-reason-91(s8)); (拨发-01(s7) :after 设立-01(s8)); (author :full-affirmative have-reason-91(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (建立-01(s9) :before 实行-01(s9)); (旌表(s7) :same-entity 旌表(s9)); (实行-01(s9) :after 冲击-01(s10)); (冲击-01(s10) :after 废除-01(s11)); (执政-01(s11) :before 废除-01(s11)); (旌表(s9) :same-entity 旌表(s11)); (document-creation-time :before date-entity(s12)); (date-entity(s12) :overlap 发现-01(s12)); (考查-01(s12) :before 发现-01(s12)); (author :full-affirmative 考查-01(s12)) ... (38 more)

## Practice document 12 (zh-t0003)

The document, one sentence per line: the sentence number, a tab, its words.

1	城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。
2	该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 地区 的 列治文山 设有 分部 。
3	该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以 有线 电视 、 宽带 电视 和 卫星 电视 接收 ， 后者 于 启播 初期 则 在 贝尔 公司 的 宽带 电视 系统 播放 。
4	与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。
5	城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。
6	该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。
7	世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 。
8	该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。
9	世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙 之父 ） 于 多伦多 创办 的 加拿大 中文 电视 有限 公司 （ 简称 「 中文 电视 」 ） 。
10	而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 中文 电视 的 牌照 上 加入 条款 ， 限制 该台 于 启播 两年 内 不能 于卑诗省 落地 ， 令 世界 电视 得以 维持 其 省内 唯一 中文 电视台 的 地位 。
11	温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 资产 ， 并 同时 以 380 万元 收购 国泰 电视 。
12	两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌照 改组 为 城市 电视 ， 而 原属 中文 电视 的 全国性 电视 牌照 则 改组 为 新 时代 电视 。
13	改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 制作 一些 本地 节目 。
14	新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。
15	罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。
16	然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。
17	有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 普通话 频道 ， 对象 由 讲 粤语 的 香港 移民 转移 为 讲 普通话 的 中国 移民 和 台湾 移民 ， 并 改为 播放 中国 大陆 和 台湾 电视台 制作 的 节目 。
18	粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。
19	城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。
20	申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。
21	该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时代坊 商场 ， 全面 采用 了 数码制式 的 摄影 用具 。
22	城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放 普通话 节目 。
23	申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。
24	新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 5 月 23 日以 「 城市 2 高清 台 」 的 名义 启播 。
25	城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。
26	为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。
27	除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。
28	城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并 于 当晚 11 : 30 （ 星期六 11 : 40 、 星期日 11 : 50 ） 回放 。
29	节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。
30	此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 种类 的 节目 ， 包括 《 在 加 学 英语 》 、 《 城市 大 视界 》 、 《 专家 来 开讲 》 、 《 枫华 博览 》 、 《 都市 有约 》 、 《 新 枫采 》 、 《 家国 纵横 》 和 《 两岸 三地 加国 情 》 。
31	城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1s / 收费)
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1m / 普通话)
        :temporal (s1d / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1e / 设有-01
        :ARG0 s1c
        :ARG1 (s1j / 时段
            :topic (s1r / 节目
                :mod (s1g / and
                    :op1 (s1h / 韩语)
                    :op2 (s1v / 越南语))))
        :mod (s1x / 并)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :possessor (s2t / 台
                :mod (s2d / 该))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2z / 大)
                :ARG3 (s2y / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2j / identity-91
                :ARG2 (s2k / 子公司
                    :possessor (s2l / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2s / 设-01
        :ARG1 (s2p / 总部
            :possessor s2t)
        :place (s2r / city
            :name (s2n3 / name :op1 "列治文")
            :place (s2q / 地区
                :name (s2n4 / name :op1 "大" :op2 "温哥华")
                :place (s2o / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2e / 设有-01
        :ARG0 s2t
        :ARG1 (s2f / 分部)
        :ARG2 (s2w / city
            :name (s2n6 / name :op1 "列治文山")
            :place (s2m / 地区
                :name (s2n7 / name :op1 "大" :op2 "多伦多")
                :place (s2v / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :mod (s2x / 并)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 设有-01
        :ARG0 (s3t / 台
            :mod (s3d / 该))
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3u / 条)
            :ARG1-of (s3i / identity-91
                :ARG2 (s3b / and
                    :op1 (s3m / 频道
                        :mod (s3z / 主)
                        :ARG1-of (s3p / 播放-01
                            :manner (s3q / 标清))
                        :ARG1-of (s3i2 / identity-91
                            :ARG2 (s3r / 台
                                :ord (ordinal-entity :value 1))))
                    :op2 (s3h / show
                        :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG1-of (s3p2 / 播放-01
                            :manner (s3q2 / 高清))))
                :mod (s3f / 分别)))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3y / and
        :op1 (s3j / 接收-01
            :ARG1 s3m
            :place (s3k / 全国)
            :medium (s3l / and
                :op1 (s3l1 / 有线电视)
                :op2 (s3l2 / 宽带电视)
                :op3 (s3l3 / 卫星电视))
            :aspect state)
        :op2 (s3o / 播放-01
            :ARG1 s3h
            :place (s3v / 系统
                :mod (s3w / 宽带电视)
                :possessor (s3cc / company
                    :name (s3n2 / name :op1 "贝尔" :op2 "公司")))
            :temporal (s3g / 初期
                :part-of (s3g2 / 启播-00))
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4c / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4t / company
                :name (s4n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s4m / 频道
            :mod (s4z / 主)
            :possessor (s4s / company
                :name (s4n2 / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4r / have-rel-role-91
                    :ARG2 s4t
                    :ARG3 (s4q / 姊妹台))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4c
        :place (s4w / 全国)
        :manner (s4x / 各自)
        :instrument (s4v / 讯号
            :mod (s4y / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :polarity -
        :ARG1 (s4f / and
            :op1 (s4g / 版
                :mod (s4h / 加东))
            :op2 (s4i / 版
                :mod (s4j / 加西)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / 世界电视
        :place (s5v / city
            :name (s5n2 / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6d / 该))
        :aspect performance)
    :op2 (s6g / 发放-01
        :ARG0 (s6o / government-organization
            :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "(" :op5 "CRTC" :op6 ")"))
        :ARG1 (s6l / 牌照
            :mod (s6m / 地区性)
            :mod (s6s / 收费电视))
        :ARG2 s6t
        :temporal (s6y / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启播-00
        :ARG0 s6t
        :mod (s6z / 并)
        :temporal (s6u / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7f / 范围
            :mod (s7g / 广播)
            :possessor (s7t / company
                :name (s7n / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7t
        :ARG1 (s7c / 社群
            :mod (s7e / 族裔
                :mod (s7m / 少数))
            :place (s7i / 省内))
        :medium (s7x / and
            :op1 (s7y / 粤语)
            :op2 (s7z / 国语)
            :op3 (s7w / 旁遮普语)
            :example (s7v / 等))
        :aspect habitual)
    :op3 (s7h / 设-01
        :ARG1 (s7q / 总部
            :possessor s7t)
        :place (s7r / 市甘比街
            :place (s7u / city
                :name (s7n3 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8t / 台
            :mod (s8d / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告))
        :temporal (s8y / 当年)
        :mod (s8m / 并)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8f / 收费
            :mod (s8h / 定义户))
        :aspect state)
    :op3 (s8c / 取消-01
        :ARG1 (s8x / 限制
            :mod (s8z / 此))
        :temporal (s8w / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9t / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9m / 全国性)
            :mod (s9o / 中文)
            :mod (s9q / 收费电视))
        :ARG2 (s9c / government-organization
            :name (s9n2 / name :op1 "CRTC"))
        :temporal (s9y / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9b / 批-01
        :ARG0 (s9d / 当局)
        :ARG1 (s9l2 / 牌照
            :mod (s9z / 此))
        :ARG2 (s9k / company
            :name (s9n3 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司" :op6 "(" :op7 "简称" :op8 "「" :op9 "中文" :op10 "电视" :op11 "」" :op12 ")")
            :ARG1-of (s9e / 创办-01
                :ARG0 (s9p / individual-person
                    :name (s9n4 / name :op1 "章建国")
                    :ARG1-of (s9i / identity-91
                        :ARG2 (s9f / 父
                            :ARG3-of (s9r / have-rel-role-91
                                :ARG2 (s9p2 / individual-person
                                    :name (s9n5 / name :op1 "章小蕙"))))))
                :place (s9u / city
                    :name (s9n6 / name :op1 "多伦多"))))
        :temporal (s9x / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / have-reason-91
    :ARG1 (s10b / and
        :op1 (s10j / 加入-01
            :ARG0 (s10d / 当局)
            :ARG1 (s10t / 条款)
            :place (s10p / 上
                :op1 (s10l / 牌照
                    :possessor (s10c / company
                        :name (s10n / name :op1 "中文" :op2 "电视"))))
            :purpose (s10x / 限制-01
                :ARG0 s10t
                :ARG1 (s10y / 台
                    :mod (s10z / 该))
                :ARG2 (s10q / 落地-01
                    :polarity -
                    :ARG0 s10y
                    :place (s10r / province
                        :name (s10n2 / name :op1 "卑诗省"))
                    :temporal (s10w / 内
                        :op1 (s10v / temporal-quantity :quant 2 :unit (s10u / 年)
                            :ARG1-of (s10k / 启播-00)))))
            :aspect performance)
        :op2 (s10m / 令-01
            :ARG1 (s10s / company
                :name (s10n3 / name :op1 "世界" :op2 "电视"))
            :ARG2 (s10h / 维持-01
                :ARG0 s10s
                :ARG1 (s10g / 地位
                    :possessor s10s
                    :mod (s10e / 唯一)
                    :ARG1-of (s10i / identity-91
                        :ARG2 (s10f / 电视台
                            :mod (s10o / 中文)
                            :place (s10pp / 省内)))))
            :aspect performance))
    :ARG2 (s10r2 / 见-01
        :ARG0 s10d
        :ARG1 (s10st / 处于-01
            :ARG0 (s10bz / 业
                :mod (s10gg / 中文电视广播)
                :place (s10ca / country
                    :name (s10n4 / name :op1 "加拿大")))
            :ARG1 (s10jd / 阶段
                :mod (s10qb / 起步)))
        :temporal (s10dn / 当年)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11s / 宣布-01
        :ARG0 (s11c / company
            :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor-of (s11b / 旗下)
            :ARG1-of (s11m / 联同-01
                :ARG2 (s11t / company
                    :name (s11n2 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司"))))
        :ARG1 (s11g / 收购-01
            :ARG0 s11c
            :ARG1 (s11z / 资产
                :possessor (s11d / company
                    :name (s11n3 / name :op1 "中文" :op2 "电视")))
            :ARG2 (s11q / monetary-quantity :quant 9250000 :unit (s11u / 加元)))
        :temporal (s11y / date-entity :year 1992)
        :aspect performance)
    :op2 (s11h / 收购-01
        :ARG0 s11c
        :ARG1 (s11k / company
            :name (s11n4 / name :op1 "国泰" :op2 "电视"))
        :ARG2 (s11r / monetary-quantity :quant 3800000 :unit (s11v / 元))
        :mod (s11x / 并)
        :temporal (s11w / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12c / government-organization
            :name (s12n / name :op1 "CRTC"))
        :ARG1 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :temporal (s12d / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12m / 分别)
        :aspect performance)
    :op2 (s12g / 改组-01
        :ARG1 (s12t / 台
            :quant 2)
        :temporal (s12r / 随后)
        :mod (s12y / 亦)
        :aspect performance)
    :op3 (s12h / 改组-01
        :ARG1 (s12l / 牌照
            :mod (s12m1 / 地区性)
            :mod (s12o / 原属-01
                :ARG1 (s12q / company
                    :name (s12n2 / name :op1 "国泰" :op2 "电视"))))
        :ARG2 (s12s / company
            :name (s12n3 / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12i / 改组-01
        :ARG1 (s12l2 / 牌照
            :mod (s12m2 / 全国性)
            :mod (s12o2 / 原属-01
                :ARG1 (s12q2 / company
                    :name (s12n4 / name :op1 "中文" :op2 "电视"))))
        :ARG2 (s12s2 / company
            :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :mod (s12z / 则)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13l / 限于-01
            :ARG0 (s13c / company
                :name (s13n / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13p / 以内
                :op1 (s13q / province
                    :name (s13n2 / name :op1 "卑诗省")))
            :ARG2 (s13g / 广播-01
                :ARG0 s13c)
            :temporal (s13h / 后
                :op1 (s13r / 改组-01))
            :mod (s13j / 继续)
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13y / 语言
                :ARG1-of (s13s / 服务-01)
                :mod (s13z / 主要))
            :ARG2 (s13k / and
                :op1 (s13k1 / 粤语)
                :op2 (s13k2 / 普通话))
            :aspect state)
        :op3 (s13o / 开始-01
            :ARG0 s13c
            :ARG1 (s13t / 播放-01
                :ARG0 s13c
                :ARG1 (s13d / 节目
                    :possessor (s13e / company
                        :name (s13n3 / name :op1 "亚洲" :op2 "电视"))))
            :mod (s13x / 并)
            :aspect performance))
    :ARG2 (s13u / 制作-01
        :ARG0 s13c
        :ARG1 (s13v / 节目
            :quant (s13w / 一些)
            :mod (s13m / 本地))
        :mod (s13a2 / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14c / company
        :name (s14n / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售予-01
        :ARG0 s14c
        :ARG1 (s14t / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14j / 集中-01
            :ARG0 s14c
            :ARG1 (s14f / 发展-02
                :ARG1 (s14d / company
                    :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视")))))
    :temporal (s14y / date-entity :year 1995)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15r / company
            :name (s15n / name :op1 "罗渣士"))
        :ARG1 (s15z / 转型-03
            :ARG0 s15r
            :ARG1 (s15t / thing :refer-person 3rd :refer-number singular)
            :ARG3 (s15y / 台
                :mod (s15u / 有线电视))
            :ARG2 (s15w / 频道
                :mod (s15v / 地面广播)))
        :temporal (s15d / 当时)
        :aspect performance)
    :op2 (s15j / 加入-01
        :ARG0 s15r
        :ARG1 (s15e / 电视节目
            :mod (s15l / 语言
                :quant 11
                :unit (s15q / 种)))
        :mod (s15x / 并)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG1 (s16h / have-reason-91
        :ARG1 (s16g / 告吹-01
            :ARG0 (s16k / 计划)
            :aspect performance)
        :ARG2 (s16c / and
            :op1 (s16d / 改变-01
                :ARG0 (s16n / company
                    :name (s16n1 / name :op1 "新" :op2 "时代"))
                :ARG1 (s16e / 初衷)
                :temporal (s16f / 后来)
                :aspect performance)
            :op2 (s16b / 表示-01
                :ARG0 s16n
                :ARG1 (s16i / 放弃-01
                    :polarity -
                    :ARG0 s16n
                    :ARG1 (s16l / 牌照
                        :possessor (s16t / company
                            :name (s16n2 / name :op1 "城市" :op2 "电视")))
                    :quote s16b)
                :place (s16p / 上
                    :op1 (s16q / 听证会
                        :mod (s16r / government-organization
                            :name (s16n3 / name :op1 "CRTC"))))
                :aspect performance))))

# ::snt 17
# sentence level graph:
(s17a / have-reason-91
    :ARG1 (s17b / and
        :op1 (s17r / 进行-01
            :ARG0 (s17t / company
                :name (s17n / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17g / 改革)
            :mod (s17z / 再度)
            :aspect performance)
        :op2 (s17c / 转型-03
            :ARG0 s17t
            :ARG1 s17t
            :ARG2 (s17f / 频道
                :quant 1
                :unit (s17u / 个)
                :mod (s17p / 普通话)
                :mod (s17q / 全))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17m / 转移-01
            :ARG1 (s17o / 对象)
            :ARG3 (s17h / 移民
                :mod (s17h2 / 香港)
                :ARG0-of (s17i / 讲-01
                    :ARG1 (s17j / 粤语)))
            :ARG2 (s17k / and
                :op1 (s17k1 / 移民
                    :mod (s17k5 / 中国)
                    :ARG0-of (s17l / 讲-01
                        :ARG1 (s17l1 / 普通话)))
                :op2 (s17k2 / 移民
                    :mod (s17k6 / 台湾)))
            :aspect performance)
        :op4 (s17x / 改为-01
            :ARG0 s17t
            :ARG1 (s17y / 播放-01
                :ARG0 s17t
                :ARG1 (s17v / 节目
                    :ARG1-of (s17w / 制作-01
                        :ARG0 (s17e / and
                            :op1 (s17e1 / 电视台
                                :mod (s17e3 / 中国大陆))
                            :op2 (s17e2 / 电视台
                                :mod (s17e4 / 台湾))))))
            :mod (s17s / 并)
            :aspect performance))
    :ARG2 (s17j2 / 有见于-01
        :ARG1 (s17zz / 增加-01
            :ARG1 (s17ya / 移民
                :ARG0-of (s17yb / 操-01
                    :ARG1 (s17yc / 普通话))
                :source (s17yd / and
                    :op1 (s17ye / country
                        :name (s17n2 / name :op1 "中国"))
                    :op2 (s17yf / country
                        :name (s17n3 / name :op1 "台湾"))))
            :manner (s17yg / 逐渐)
            :aspect process)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG0 (s18n / company
            :name (s18n1 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18m / 市场
            :mod (s18t / 电视)
            :possessor (s18i / 移民
                :mod (s18c / 粤语)
                :mod (s18h / 香港)))
        :mod (s18z / 则)
        :aspect performance)
    :op2 (s18p / 掉往-01
        :ARG1 (s18j / 节目
            :quant (s18q / 小部分)
            :possessor (s18y / company
                :name (s18n2 / name :op1 "香港" :op2 "亚洲" :op3 "电视")))
        :ARG2 s18n
        :purpose (s18b / 播放-01
            :ARG0 s18n
            :ARG1 s18j)
        :mod (s18x / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :ARG2 (s19q / 电视
            :mod (s19r / 全国性)
            :mod (s19s / 收费))
        :ARG3 (s19p / 电视
            :mod (s19o / 地区性)
            :mod (s19t / 收费)))
    :ARG2 (s19k / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19y / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请)
        :temporal (s20y / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20b / 播放-01
            :ARG0 s20c
            :place (s20q / 全国))
        :temporal (s20t / 秋季
            :part-of (s20d / 同年))
        :mod (s20m / 亦)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21h / 总部
            :mod (s21j / 加西温哥华)
            :possessor (s21t / 台
                :mod (s21d / 该)))
        :ARG2 (s21l / 商场
            :name (s21n / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21p / 同属-01
                :ARG2 (s21g / company
                    :name (s21n2 / name :op1 "新" :op2 "时代" :op3 "集团"))))
        :source (s21z / 旧址
            :place (s21y / street
                :name (s21n3 / name :op1 "温哥华" :op2 "市" :op3 "百老汇" :op4 "西街")))
        :companion (s21c / company
            :name (s21n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21x / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21u / 采用-01
        :ARG0 s21h
        :ARG1 (s21v / 用具
            :mod (s21w / 摄影)
            :mod (s21q / 数码制式))
        :mod (s21r / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22s / 申请-01
        :ARG0 (s22c / company
            :name (s22n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22b / 创办-01
            :ARG0 s22c
            :ARG1 (s22f / 频道
                :quant 1
                :mod (s22o / 另)
                :mod (s22p / 全国性)
                :mod (s22q / 收费电视)))
        :ARG2 (s22k / government-organization
            :name (s22n2 / name :op1 "CRTC"))
        :manner (s22m / 名义
            :ARG1-of (s22i / identity-91
                :ARG2 (s22g / show
                    :name (s22n3 / name :op1 "Talentvision" :op2 "II"))))
        :temporal (s22y / date-entity :year 2008)
        :aspect performance)
    :op2 (s22d / 播放-01
        :ARG0 s22f
        :ARG1 (s22e / 节目
            :mod (s22h / 普通话))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请)
        :temporal (s23y / date-entity :year 2009)
        :mod (s23c / 曾)
        :aspect performance)
    :ARG2 (s23q / 启播-00
        :polarity -
        :ARG0 (s23t / 台
            :mod (s23d / 该))
        :temporal (s23z / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24c / company
            :name (s24n / name :op1 "新" :op2 "时代"))
        :ARG1 (s24b / 创办-01
            :ARG0 s24c
            :ARG1 (s24g / show
                :name (s24n2 / name :op1 "Talentvision" :op2 "II")))
        :temporal (s24y / date-entity :year 2012 :month 6)
        :mod (s24r / 重新)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 (s24t / thing :refer-person 3rd :refer-number singular)
        :temporal (s24z / date-entity :year 2013 :month 2)
        :mod (s24q / 再次)
        :aspect performance)
    :op3 (s24k / 启播-00
        :ARG0 s24g
        :manner (s24m / 名义
            :ARG1-of (s24i / identity-91
                :ARG2 (s24h / show
                    :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))))
        :temporal (s24x / date-entity :year 2013 :month 5 :day 23)
        :mod (s24w / 再)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25f / 频道
            :mod (s25m / 主)
            :possessor (s25c / company
                :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25d / 电视剧
            :quant 3
            :unit (s25u / 套))
        :temporal (s25x / 现时)
        :frequency (s25y / 每天)
        :manner (s25z / 重点)
        :aspect habitual)
    :op2 (s25b / 购自-01
        :ARG1 s25d
        :ARG2 (s25e / and
            :op1 (s25e1 / 中国大陆)
            :op2 (s25e2 / 台湾))
        :mod (s25q / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / 播放-01
    :ARG1 (s26d / 电视剧
        :quant 3
        :unit (s26u / 文件)
        :mod (s26t / 该))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26q / temporal-quantity :quant 1 :unit (s26v / 天)))
    :mod (s26y / 亦)
    :purpose (s26h / 迎合-01
        :ARG0 s26d
        :ARG1 (s26g / 观众
            :mod (s26i / 时区
                :ARG1-of (s26j / 不同-01))))
    :reason (s26p / 配合-01
        :ARG1 (s26c / 台
            :mod (s26k / 该)
            :ARG0-of (s26m / 覆盖-01
                :ARG1 (s26n / 两岸
                    :mod (s26o / 东西))
                :instrument (s26s / 讯号
                    :mod (s26z / 单一)))))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27p / 购入-01
        :ARG0 (s27c / company
            :name (s27n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27d / 节目
            :mod (s27e / 电视))
        :source (s27h / 海外)
        :aspect habitual)
    :op2 (s27i / exist-91
        :ARG1 s27c
        :ARG2 (s27j / 节目
            :mod (s27k / 电视)
            :mod (s27l / 自制))
        :purpose (s27m / 满足-01
            :ARG0 s27j
            :ARG1 (s27o / 条款
                :mod (s27q / 制作
                    :mod (s27r / 本地))
                :ARG1-of (s27s / 定下-01
                    :ARG0 (s27t / government-organization
                        :name (s27n2 / name :op1 "CRTC")))))
        :mod (s27x / 亦)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28n / 节目
            :mod (s28m / 新闻)
            :mod (s28z / 自制)
            :possessor (s28c / company
                :name (s28n1 / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28i / identity-91
                :ARG2 (s28w / show
                    :name (s28n2 / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》"))))
        :temporal (s28t / h19m30)
        :frequency (s28f / 每晚)
        :aspect habitual)
    :op2 (s28b / and
        :op1 (s28d / identity-91
            :ARG1 (s28e / 长度
                :part-of s28n
                :temporal (s28g / 工作日))
            :ARG2 (s28h / temporal-quantity :quant 1 :unit (s28u / 小时))
            :aspect state)
        :op2 (s28j / identity-91
            :ARG1 (s28k / 长度
                :part-of s28n
                :temporal (s28l / 周末))
            :ARG2 (s28o / temporal-quantity :quant 0.5 :unit (s28v / 小时))
            :mod (s28q / 则)
            :aspect state))
    :op3 (s28r / 回放-01
        :ARG1 s28n
        :temporal (s28x / 当晚
            :time (s28y / h23m30))
        :mod (s28s / 并)
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29d / 节目)
        :place (s29l / 直播室
            :part-of (s29m / 商场
                :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect performance)
    :op2 (s29t / 担任-01
        :ARG0 (s29c / and
            :op1 (s29c1 / individual-person
                :name (s29n1 / name :op1 "邱荣"))
            :op2 (s29c2 / individual-person
                :name (s29n2 / name :op1 "叶一滔"))
            :op3 (s29c3 / individual-person
                :name (s29n3 / name :op1 "成松子")))
        :ARG1 (s29z / 主播
            :part-of s29d)
        :manner (s29y / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30e / 引入-01
        :ARG0 (s30c / company
            :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30d / 新闻节目
            :possessor (s30f / and
                :op1 (s30g / company
                    :name (s30n2 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30h / company
                    :name (s30n3 / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30t / 技术
            :mod (s30u / 卫星))
        :mod (s30x / 亦)
        :aspect habitual)
    :op2 (s30p / 播出-01
        :ARG0 s30c
        :ARG1 s30d
        :temporal (s30v / 时间
            :mod (s30w / 下列))
        :aspect habitual)
    :op3 (s30m / 制作-01
        :ARG0 s30c
        :ARG1 (s30k / 节目
            :mod (s30l / 种类
                :mod (s30q / 其它))
            :ARG0-of (s30b / 包括-01
                :ARG1 (s30i / and
                    :op1 (s30i1 / book
                        :name (s30n4 / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"))
                    :op2 (s30i2 / book
                        :name (s30n5 / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》"))
                    :op3 (s30i3 / book
                        :name (s30n6 / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》"))
                    :op4 (s30i4 / book
                        :name (s30n7 / name :op1 "《" :op2 "枫华" :op3 "博览" :op4 "》"))
                    :op5 (s30i5 / book
                        :name (s30n8 / name :op1 "《" :op2 "都市" :op3 "有约" :op4 "》"))
                    :op6 (s30i6 / book
                        :name (s30n9 / name :op1 "《" :op2 "新" :op3 "枫采" :op4 "》"))
                    :op7 (s30i7 / book
                        :name (s30n10 / name :op1 "《" :op2 "家国" :op3 "纵横" :op4 "》"))
                    :op8 (s30i8 / book
                        :name (s30n11 / name :op1 "《" :op2 "两岸" :op3 "三地" :op4 "加国" :op5 "情" :op6 "》")))))
        :mod (s30y / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 介乎-01
        :ARG0 (s31t / 时段
            :topic (s31k / 节目
                :mod (s31h / 韩语))
            :possessor (s31c / company
                :name (s31n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31x / between
            :op1 (s31x1 / h10m00)
            :op2 (s31x2 / h12m00))
        :aspect state)
    :op2 (s31d / 介乎-01
        :ARG0 (s31u / 时段
            :topic (s31l / 节目
                :mod (s31v / 越南语)))
        :ARG1 (s31y / between
            :op1 (s31y1 / h01m30)
            :op2 (s31y2 / h04m00))
        :mod (s31z / 则)
        :purpose (s31p / 播放-01
            :ARG1 s31l)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1e)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s5a)
               (document-creation-time :before s6c)
               (s6c :after s6g)
               (s6g :after s6q)
               (s6y :contained s6g)
               (document-creation-time :before s7l)
               (document-creation-time :before s8p)
               (document-creation-time :before s8c)
               (s8w :contained s8c)
               (document-creation-time :before s9s)
               (s9y :contained s9s)
               (s9s :after s9b)
               (s9x :contained s9b)
               (document-creation-time :before s10j)
               (document-creation-time :before s11s)
               (s11y :contained s11s)
               (s11s :after s11h)
               (document-creation-time :before s12p)
               (s12p :after s12g)
               (s12g :after s12h)
               (s12h :overlap s12i)
               (document-creation-time :before s13l)
               (s13l :after s13o)
               (document-creation-time :before s14a)
               (s14y :contained s14a)
               (document-creation-time :before s15p)
               (s15p :overlap s15j)
               (document-creation-time :before s16g)
               (s16d :before s16g)
               (document-creation-time :before s17c)
               (s17d :contained s17c)
               (s17c :overlap s17m)
               (s17c :overlap s17x)
               (document-creation-time :before s18d)
               (document-creation-time :before s19a)
               (s19y :contained s19a)
               (document-creation-time :before s20p)
               (s20y :contained s20p)
               (s20p :after s20k)
               (document-creation-time :before s21m)
               (s21x :contained s21m)
               (s21m :overlap s21u)
               (document-creation-time :before s22s)
               (s22y :contained s22s)
               (document-creation-time :overlap s22d)
               (document-creation-time :before s23p)
               (s23y :contained s23p)
               (document-creation-time :overlap s23q)
               (document-creation-time :before s24s)
               (s24y :contained s24s)
               (s24s :after s24p)
               (s24p :after s24k)
               (document-creation-time :overlap s25p)
               (document-creation-time :before s25b)
               (document-creation-time :overlap s26a)
               (document-creation-time :overlap s27p)
               (document-creation-time :overlap s27i)
               (document-creation-time :overlap s28p)
               (s28p :before s28r)
               (document-creation-time :overlap s28d)
               (document-creation-time :overlap s28j)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29t)
               (document-creation-time :overlap s30e)
               (document-creation-time :overlap s30p)
               (document-creation-time :overlap s30m)
               (document-creation-time :overlap s31b)
               (document-creation-time :overlap s31d))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2s)
            (author :full-affirmative s2e)
            (author :full-affirmative s3e)
            (author :full-affirmative s3j)
            (author :full-affirmative s3o)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4e)
            (author :full-affirmative s5a)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7h)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8c)
            (author :full-affirmative s9s)
            (author :full-affirmative s9b)
            (author :full-affirmative s10j)
            (author :full-affirmative s10m)
            (author :full-affirmative s10r2)
            (author :full-affirmative s11s)
            (s11s :full-affirmative s11g)
            (author :full-affirmative s11h)
            (author :full-affirmative s12p)
            (author :full-affirmative s12g)
            (author :full-affirmative s12h)
            (author :full-affirmative s12i)
            (author :full-affirmative s13l)
            (author :full-affirmative s13i)
            (author :full-affirmative s13o)
            (author :full-affirmative s13u)
            (author :full-affirmative s14a)
            (s14a :unspecified s14s)
            (author :full-affirmative s15p)
            (s15p :unspecified s15z)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16d)
            (author :full-affirmative s16b)
            (s16b :full-negative s16i)
            (author :full-affirmative s17r)
            (author :full-affirmative s17c)
            (author :full-affirmative s17m)
            (author :full-affirmative s17x)
            (author :full-affirmative s17zz)
            (author :full-affirmative s18d)
            (author :full-affirmative s18p)
            (author :full-affirmative s19a)
            (author :full-affirmative s20p)
            (author :full-affirmative s20k)
            (author :full-affirmative s21m)
            (author :full-affirmative s21u)
            (author :full-affirmative s22s)
            (author :full-affirmative s22d)
            (author :full-affirmative s23p)
            (author :full-negative s23q)
            (author :full-affirmative s24s)
            (author :full-affirmative s24p)
            (author :full-affirmative s24k)
            (author :full-affirmative s25p)
            (author :full-affirmative s25b)
            (author :full-affirmative s26a)
            (author :full-affirmative s27p)
            (author :full-affirmative s27i)
            (author :full-affirmative s28p)
            (author :full-affirmative s28d)
            (author :full-affirmative s28j)
            (author :full-affirmative s28r)
            (author :full-affirmative s29p)
            (author :full-affirmative s29t)
            (author :full-affirmative s30e)
            (author :full-affirmative s30p)
            (author :full-affirmative s30m)
            (author :full-affirmative s31b)
            (author :full-affirmative s31d))
    :coref ((s1c :same-entity s4t)
            (s4t :same-entity s5h)
            (s1c :same-entity s13c)
            (s13c :same-entity s17t)
            (s17t :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s25c)
            (s25c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s2t :same-entity s6t)
            (s6t :same-entity s8t)
            (s7t :same-entity s9t)
            (s9t :same-entity s10s)
            (s9l :same-entity s9l2)
            (s9s :same-event s20s)
            (s22f :same-entity s24g)
            (s23s :same-event s24p)
            (s12s2 :same-entity s18n)
            (s4s :same-entity s12s2)
            (s14d :same-entity s4s)
            (s28n :same-entity s29d)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大"))
            :mod (s1m / 收费))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :temporal (s1s / 时段
            :quant (s1q / 大部分))
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1e / 设有-01
        :ARG0 s1c
        :ARG1 (s1s2 / 时段
            :mod (s1j / 节目
                :mod (s1d / and
                    :op1 (s1l2 / language
                        :name (s1n4 / name :op1 "韩语"))
                    :op2 (s1l3 / language
                        :name (s1n5 / name :op1 "越南语")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :possessor (s2t / 台
                :mod (s2d / 该))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2z / 大)
                :ARG3 (s2y / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2j / identity-91
                :ARG2 (s2s / 子公司
                    :part-of (s2c2 / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2e / 设有-01
        :ARG1 (s2h2 / 总部
            :possessor s2c)
        :ARG2 (s2k / city
            :name (s2n3 / name :op1 "列治文")
            :place (s2r / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :place (s2p / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设有-01
        :ARG0 s2c
        :ARG1 (s2b / 分部)
        :ARG2 (s2k2 / city
            :name (s2n6 / name :op1 "列治文山")
            :place (s2r2 / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :place (s2p2 / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :mod (s2m / 并)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 设有-01
        :ARG0 (s3t / 台
            :mod (s3d / 该))
        :temporal (s3x / 现时)
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3u / 条)
            :ARG1-of (s3i / identity-91
                :mod (s3f / 分别)
                :ARG2 (s3b / and
                    :op1 (s3m / 频道
                        :mod (s3z / 主)
                        :ARG1-of (s3p / 播放-01
                            :manner (s3q / 标清))
                        :ARG1-of (s3i2 / identity-91
                            :ARG2 (s3r / 台
                                :quant 1)))
                    :op2 (s3h / company
                        :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG1-of (s3p2 / 播放-01
                            :manner (s3q2 / 高清))))))
        :aspect state)
    :op2 (s3j / 接收-01
        :ARG1 s3m
        :place (s3w / 全国)
        :medium (s3o / and
            :op1 (s3o1 / 有线电视)
            :op2 (s3o2 / 宽带电视)
            :op3 (s3o3 / 卫星电视))
        :aspect state)
    :op3 (s3k / 播放-01
        :ARG1 s3h
        :mod (s3v / 则)
        :temporal (s3g / 初期
            :op1 (s3s / 启播-00
                :ARG0 s3h))
        :place (s3y / 系统
            :mod (s3y2 / 宽带电视)
            :possessor (s3k2 / company
                :name (s3n2 / name :op1 "贝尔" :op2 "公司")))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4c / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4o / company
                :name (s4n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s4m / 频道
            :mod (s4z / 主)
            :possessor (s4v / company
                :name (s4n2 / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4r / have-rel-role-91
                    :ARG2 s4o
                    :ARG3 (s4s / 姊妹台))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG1 s4c
        :place (s4q / 全国)
        :manner (s4g / 各自)
        :instrument (s4x / 讯号
            :mod (s4t / 同一))
        :aspect state)
    :op3 (s4e / 设有-01
        :polarity -
        :ARG1 (s4b / and
            :op1 (s4b1 / 版
                :mod (s4k1 / 加东))
            :op2 (s4b2 / 版
                :mod (s4k2 / 加西)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5k / city
            :name (s5n3 / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6d / 该))
        :aspect performance)
    :op2 (s6g / 发放-01
        :ARG0 (s6k / government-organization
            :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "（" :op5 "CRTC" :op6 "）"))
        :ARG1 (s6l / 牌照
            :mod (s6m / 地区性)
            :topic (s6e / 电视
                :mod (s6s / 收费)))
        :ARG2 s6t
        :temporal (s6y1 / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启播-00
        :ARG0 s6t
        :mod (s6b / 并)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7f / 范围
            :topic (s7b / 广播-01)
            :possessor (s7c / company
                :name (s7n / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7c
        :ARG1 (s7g / 社群
            :mod (s7z / 族裔
                :mod (s7y / 少数))
            :place (s7x / 省内))
        :medium (s7o / and
            :op1 (s7l1 / language
                :name (s7n3 / name :op1 "粤语"))
            :op2 (s7l2 / language
                :name (s7n4 / name :op1 "国语"))
            :op3 (s7l3 / language
                :name (s7n5 / name :op1 "旁遮普语"))
            :op4 (s7d / 等))
        :aspect habitual)
    :op3 (s7e / 设有-01
        :ARG0 s7c
        :ARG1 (s7h / 总部)
        :ARG2 (s7r / road
            :name (s7n6 / name :op1 "市甘比街")
            :place (s7k / city
                :name (s7n7 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8t / 台
            :mod (s8d / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告))
        :temporal (s8y / 当年)
        :mod (s8m / 并)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8i / 收入)
        :ARG1 (s8f / 收费
            :source (s8h / 户
                :mod (s8x / 定义)))
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8r / 限制
            :mod (s8c / 此))
        :temporal (s8d2 / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9m / 全国性)
            :topic (s9e / 电视
                :mod (s9z / 中文)
                :mod (s9x / 收费)))
        :ARG2 (s9k / government-organization
            :name (s9n2 / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批予-00
        :ARG0 (s9g / 当局)
        :ARG1 (s9l2 / 牌照
            :mod (s9c / 此))
        :ARG2 (s9o / company
            :name (s9n3 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
            :ARG1-of (s9h / 创办-01
                :ARG0 (s9r / individual-person
                    :name (s9n4 / name :op1 "章建国")
                    :ARG1-of (s9v / have-rel-role-91
                        :ARG2 (s9r2 / individual-person
                            :name (s9n5 / name :op1 "章小蕙"))
                        :ARG3 (s9f / 父)))
                :place (s9y / city
                    :name (s9n6 / name :op1 "多伦多")))
            :ARG1-of (s9j / 简称-01
                :ARG2 (s9o2 / company
                    :name (s9n7 / name :op1 "中文" :op2 "电视"))))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10c / consecutive
        :op1 (s10j / 加入-02
            :ARG0 (s10g / 当局)
            :ARG1 (s10t / 条款
                :ARG0-of (s10x / 限制-02
                    :ARG1 (s10w2 / 台
                        :mod (s10d / 该))
                    :ARG2 (s10l / 落地-01
                        :polarity -
                        :ARG0 s10w2
                        :place (s10p / province
                            :name (s10n / name :op1 "卑诗省"))
                        :temporal (s10i / 内
                            :op1 (s10q / temporal-quantity
                                :quant 2
                                :unit (s10u / 年))
                            :temporal (s10b / 启播-00
                                :ARG0 s10w2)))))
            :place (s10m / 上
                :op1 (s10pm / 牌照
                    :possessor (s10z / company
                        :name (s10n2 / name :op1 "中文" :op2 "电视"))))
            :aspect performance)
        :op2 (s10k / 令-01
            :ARG0 s10t
            :ARG1 (s10wc / company
                :name (s10n3 / name :op1 "世界" :op2 "电视"))
            :ARG2 (s10v / 维持-01
                :ARG0 s10wc
                :ARG1 (s10s / 地位
                    :possessor s10wc
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10e / 电视台
                            :mod (s10z2 / 中文)
                            :mod (s10o / 唯一)
                            :place (s10h / 省内))))
                :mod (s10y / 得以)
                :aspect state)
            :aspect state))
    :ARG2 (s10a / and
        :op1 (s10e1 / 见-01
            :ARG0 s10g
            :ARG1 (s10h2 / 处于-01
                :ARG0 (s10y2 / 业
                    :mod (s10b2 / 广播-01)
                    :mod (s10z3 / 加拿大 中文 电视))
                :ARG1 (s10st / 阶段
                    :mod (s10qs / 起步))
                :temporal (s10dy / 当年)
                :aspect state)
            :aspect state)
        :op2 (s10k2 / 认为-01
            :ARG0 s10g
            :ARG1 (s10sp / 支持-01
                :ARG0 (s10dq / 地区
                    :mod (s10wh / city
                        :name (s10n4 / name :op1 "温哥华")))
                :ARG1 (s10tv / 电视台
                    :quant 2
                    :unit (s10u2 / 间)
                    :mod (s10zw / 中文)
                    :ARG0-of (s10jz / 竞争-01
                        :manner (s10xh / 相互))))
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11d / 宣布-01
    :ARG0 (s11g / and
        :op1 (s11c / company
            :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11p / individual-person
                :name (s11n2 / name :op1 "冯永发")
                :ARG1-of (s11i / identity-91
                    :ARG2 (s11s / 商人
                        :mod (s11h / 华裔)
                        :place (s11k / city
                            :name (s11n3 / name :op1 "温哥华"))))))
        :op2 (s11c2 / company
            :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11a / and
        :op1 (s11x / 斥资-01
            :ARG0 s11g
            :ARG1 (s11b / 收购-01
                :ARG0 s11g
                :ARG1 (s11z / 资产
                    :possessor (s11z2 / company
                        :name (s11n5 / name :op1 "中文" :op2 "电视")))
                :quote s11d
                :aspect performance)
            :ARG2 (s11m / monetary-quantity
                :quant 9250000
                :unit (s11u / 加元))
            :quote s11d
            :aspect performance)
        :op2 (s11b2 / 收购-01
            :ARG0 s11g
            :ARG1 (s11g2 / company
                :name (s11n6 / name :op1 "国泰" :op2 "电视"))
            :instrument (s11m2 / monetary-quantity
                :quant 3800000
                :unit (s11u2 / 元))
            :mod (s11o / 并)
            :temporal (s11t / 同时)
            :quote s11d
            :aspect performance))
    :temporal (s11y / date-entity :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12p / 批准-01
        :ARG0 (s12k / government-organization
            :name (s12n / name :op1 "CRTC"))
        :ARG1 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :mod (s12f / 分别)
        :temporal (s12d / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12g / 进行-01
        :ARG0 (s12t / 台
            :quant 2)
        :ARG1 (s12r / and
            :op1 (s12b1 / 改为-01
                :ARG1 (s12l1 / 牌照
                    :mod (s12m1 / 地区性)
                    :mod (s12e1 / 电视)
                    :ARG1-of (s12s1 / 属-02
                        :ARG0 (s12c1 / company
                            :name (s12n2 / name :op1 "国泰" :op2 "电视"))
                        :temporal (s12y1 / 原)))
                :ARG2 (s12cc / company
                    :name (s12n3 / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :op2 (s12b2 / 改为-01
                :ARG1 (s12l2 / 牌照
                    :mod (s12m2 / 全国性)
                    :mod (s12e2 / 电视)
                    :ARG1-of (s12s2 / 属-02
                        :ARG0 (s12c2 / company
                            :name (s12n4 / name :op1 "中文" :op2 "电视"))
                        :temporal (s12y2 / 原)))
                :ARG2 (s12nt / company
                    :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
                :mod (s12z / 则)
                :aspect performance))
        :temporal (s12w / 随后)
        :mod (s12y / 亦)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13c / 继续-01
            :ARG1 (s13l / 限于-01
                :ARG0 (s13t / company
                    :name (s13n / name :op1 "城市" :op2 "电视"))
                :ARG1 (s13i / 以内
                    :op1 (s13p / province
                        :name (s13n2 / name :op1 "卑诗省")))
                :purpose (s13g / 广播-01
                    :ARG0 s13t))
            :temporal (s13h / 后
                :op1 (s13r / 改组-01))
            :aspect state)
        :op2 (s13s / identity-91
            :ARG1 (s13y / 语言
                :mod (s13f / 服务-01)
                :mod (s13z / 主要))
            :ARG2 (s13d / and
                :op1 (s13l1 / language
                    :name (s13n3 / name :op1 "粤语"))
                :op2 (s13l2 / language
                    :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13o / 开始-01
            :ARG0 s13t
            :ARG1 (s13b2 / 播放-01
                :ARG0 s13t
                :ARG1 (s13j / 节目
                    :possessor (s13c2 / company
                        :name (s13n5 / name :op1 "亚洲" :op2 "电视"))))
            :mod (s13x / 并)
            :aspect performance))
    :ARG2 (s13m / 制作-01
        :ARG0 s13t
        :ARG1 (s13j2 / 节目
            :quant (s13q / 一些)
            :mod (s13k / 本地))
        :mod (s13e / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14g / company
        :name (s14n / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14s / 售予-00
        :ARG0 s14g
        :ARG1 (s14c / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14z / 集中-01
            :ARG0 s14g
            :ARG2 (s14f / 发展-01
                :ARG1 (s14v / company
                    :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))))
        :aspect performance)
    :temporal (s14d / date-entity :year 1995)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15n / name :op1 "罗渣士"))
    :temporal (s15t / 当时)
    :ARG1 (s15a / and
        :op1 (s15z / 转型-03
            :ARG0 s15r
            :ARG1 (s15h / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG3 (s15y / 电视台
                :mod (s15m / 有线))
            :ARG2 (s15c / 频道
                :mod (s15g / 广播
                    :mod (s15d / 地面)))
            :aspect performance)
        :op2 (s15j / 加入-02
            :ARG0 s15r
            :ARG1 (s15b / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15u / 种)))
            :mod (s15x / 并)
            :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG1 (s16r / have-reason-91
        :ARG1 (s16g / 告吹-01
            :ARG0 (s16p / 计划)
            :aspect performance)
        :ARG2 (s16a / and
            :op1 (s16c / 改变-01
                :ARG0 (s16n / company
                    :name (s16n1 / name :op1 "新" :op2 "时代"))
                :ARG1 (s16i / 初衷)
                :temporal (s16h / 后来)
                :aspect performance)
            :op2 (s16s / 表示-01
                :ARG0 s16n
                :ARG1 (s16f / 放弃-01
                    :polarity -
                    :ARG0 s16n
                    :ARG1 (s16l / 牌照
                        :possessor (s16t / company
                            :name (s16n2 / name :op1 "城市" :op2 "电视")))
                    :quote s16s)
                :place (s16u / 上
                    :op1 (s16z / 听证会
                        :mod (s16k / government-organization
                            :name (s16n3 / name :op1 "CRTC"))))
                :mod (s16x / 并)
                :aspect performance))))

# ::snt 17
# sentence level graph:
(s17a / have-reason-91
    :ARG1 (s17c / and
        :op1 (s17g / 进行-01
            :ARG0 (s17t / company
                :name (s17n / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17f / 改革-01
                :ARG0 s17t)
            :mod (s17z / 再度)
            :aspect performance)
        :op2 (s17x / 转型-03
            :ARG0 s17t
            :ARG2 (s17p / 频道
                :quant 1
                :unit (s17u / 个)
                :mod (s17m / 普通话
                    :mod (s17q / 全)))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17y / 转移-01
            :ARG1 (s17o / 对象)
            :ARG3 (s17i / 移民
                :place (s17k / country-region
                    :name (s17n2 / name :op1 "香港"))
                :ARG0-of (s17j / 讲-01
                    :ARG1 (s17l / language
                        :name (s17n3 / name :op1 "粤语"))))
            :ARG2 (s17h / and
                :op1 (s17i2 / 移民
                    :place (s17k2 / country
                        :name (s17n4 / name :op1 "中国"))
                    :ARG0-of (s17j2 / 讲-01
                        :ARG1 (s17l2 / language
                            :name (s17n5 / name :op1 "普通话"))))
                :op2 (s17i3 / 移民
                    :place (s17k3 / country
                        :name (s17n6 / name :op1 "台湾"))
                    :ARG0-of (s17j3 / 讲-01
                        :ARG1 s17l2)))
            :aspect performance)
        :op4 (s17w / 改为-01
            :ARG0 s17t
            :ARG2 (s17b / 播放-01
                :ARG0 s17t
                :ARG1 (s17e / 节目
                    :ARG1-of (s17r / 制作-01
                        :ARG0 (s17v / 电视台
                            :place (s17aa / and
                                :op1 (s17k4 / country-region
                                    :name (s17n7 / name :op1 "中国" :op2 "大陆"))
                                :op2 (s17k5 / country
                                    :name (s17n8 / name :op1 "台湾")))))))
            :mod (s17ab / 并)
            :aspect performance))
    :ARG2 (s17z2 / 增加-01
        :ARG1 (s17i4 / 移民
            :ARG1-of (s17r2 / 来自-01
                :ARG1 (s17aa2 / and
                    :op1 s17k2
                    :op2 s17k3))
            :ARG0-of (s17c2 / 操-01
                :ARG1 s17l2))
        :manner (s17z3 / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18v / company
            :name (s18n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :topic (s18e / 电视)
            :possessor (s18i / 移民
                :mod (s18k / country-region
                    :name (s18n2 / name :op1 "香港"))
                :mod (s18y / language
                    :name (s18n3 / name :op1 "粤语"))))
        :mod (s18z / 则)
        :aspect performance)
    :op2 (s18o / 掉-01
        :ARG1 (s18j / 节目
            :quant (s18q / 部分
                :mod (s18x / 小))
            :possessor (s18c / company
                :name (s18n4 / name :op1 "亚洲" :op2 "电视")
                :place (s18k2 / country-region
                    :name (s18n5 / name :op1 "香港"))))
        :ARG2 (s18b / 播放-01
            :ARG0 s18v
            :ARG1 s18j)
        :mod (s18w / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19s / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG2 (s19k / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :ARG1 (s19g / 改为-01
        :ARG0 s19c
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :source (s19e1 / 电视
            :mod (s19m1 / 地区性)
            :mod (s19s1 / 收费))
        :ARG2 (s19e2 / 电视
            :mod (s19m2 / 全国性)
            :mod (s19s2 / 收费)))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20q / 批-01
        :ARG1 (s20s / 申请-01)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20p / 播放-01
            :ARG0 s20c
            :place (s20w / 全国))
        :mod (s20y / 亦)
        :temporal (s20t / 秋季
            :part-of (s20z / 同年))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21b / and
            :op1 (s21h / 总部
                :mod (s21m / 加西 温哥华)
                :possessor (s21t / 台
                    :mod (s21d / 该)))
            :op2 (s21v / company
                :name (s21n / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG2 (s21s / 商场
            :name (s21n2 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21j / 属-02
                :ARG0 (s21g / company
                    :name (s21n3 / name :op1 "新" :op2 "时代" :op3 "集团"))))
        :source (s21x / 旧址
            :place (s21r / road
                :name (s21n4 / name :op1 "百老汇" :op2 "西街")
                :place (s21k / city
                    :name (s21n5 / name :op1 "温哥华"))))
        :temporal (s21y / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21c / 采用-01
        :ARG0 s21h
        :ARG1 (s21u / 用具
            :mod (s21z / 摄影)
            :mod (s21e / 数码制式))
        :manner (s21f / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22s / 申请-01
        :ARG0 (s22c / company
            :name (s22n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s22k / government-organization
            :name (s22n2 / name :op1 "CRTC"))
        :ARG1 (s22g / 创办-01
            :ARG0 s22c
            :ARG1 (s22p / 频道
                :mod (s22m / 另)
                :quant 1
                :unit (s22u / 条)
                :mod (s22q / 全国性)
                :mod (s22e / 电视
                    :mod (s22s2 / 收费))))
        :manner (s22i / 名义
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22t / company
                    :name (s22n3 / name :op1 "Talentvision" :op2 "II"))))
        :temporal (s22d / date-entity :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22p
        :ARG1 (s22j / 节目
            :mod (s22l / language
                :name (s22n4 / name :op1 "普通话")))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23q / 批-01
        :ARG1 (s23s / 申请-01)
        :temporal (s23d / date-entity :year 2009)
        :mod (s23z / 曾)
        :aspect performance)
    :ARG2 (s23k / 启播-00
        :polarity -
        :ARG0 (s23t / 台
            :mod (s23m / 该))
        :mod (s23y / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24n / company
            :name (s24n1 / name :op1 "新" :op2 "时代"))
        :ARG1 (s24g / 创办-01
            :ARG0 s24n
            :ARG1 (s24t / company
                :name (s24n2 / name :op1 "Talentvision" :op2 "II")))
        :mod (s24z / 重新)
        :mod (s24y / 遂)
        :temporal (s24d1 / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24q / 批-01
        :ARG1 (s24s2 / 申请-01)
        :mod (s24x / 再次)
        :mod (s24w / 并)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24k / 启播-00
        :ARG0 (s24h / company
            :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :manner (s24i / 名义
            :ARG1-of (s24i2 / identity-91
                :ARG2 s24h))
        :mod (s24v / 再)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25p / 播放-01
    :ARG0 (s25f / 频道
        :mod (s25z / 主)
        :possessor (s25c / company
            :name (s25n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s25d / 电视剧
        :quant 3
        :unit (s25u / 套)
        :ARG1-of (s25g / 购自-01
            :ARG2 (s25a / and
                :op1 (s25k1 / country-region
                    :name (s25n2 / name :op1 "中国" :op2 "大陆"))
                :op2 (s25k2 / country
                    :name (s25n3 / name :op1 "台湾")))
            :mod (s25m / 主要)))
    :temporal (s25x / 现时)
    :frequency (s25q / 每天)
    :manner (s25y / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧
        :mod (s26m / 该)
        :quant 3
        :unit (s26u / 文件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26y / 天)))
    :mod (s26z / 亦)
    :purpose (s26a / and
        :op1 (s26c / 配合-02
            :ARG1 (s26f / 覆盖-01
                :ARG0 (s26t2 / 台
                    :mod (s26d2 / 该))
                :ARG1 (s26l / 两岸
                    :mod (s26e / 东西))
                :instrument (s26x / 讯号
                    :mod (s26s / 单一))))
        :op2 (s26g / 迎合-01
            :ARG1 (s26o / 观众
                :place (s26h / 时区
                    :ARG0-of (s26b / 不同-01)))))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / 自制-01
    :ARG0 (s27c / company
        :name (s27n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s27j / 节目
        :mod (s27e / 电视))
    :ARG1-of (s27x / subtract-91
        :ARG2 (s27g / 购入-01
            :ARG0 s27c
            :ARG1 (s27j2 / 节目
                :mod (s27e2 / 电视))
            :source (s27h / 海外)
            :aspect habitual))
    :mod (s27y / 亦)
    :purpose (s27m / 满足-01
        :ARG0 s27c
        :ARG2 (s27t / 条款
            :mod (s27z / 制作-01
                :mod (s27l / 本地))
            :ARG1-of (s27d / 定下-01
                :ARG0 (s27k / government-organization
                    :name (s27n2 / name :op1 "CRTC")))))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28s / show
            :name (s28n / name :op1 "晚间" :op2 "新闻")
            :ARG1-of (s28i / identity-91
                :ARG2 (s28j / 节目
                    :mod (s28x / 新闻)
                    :ARG1-of (s28z / 自制-01
                        :ARG0 (s28c / company
                            :name (s28n2 / name :op1 "城市" :op2 "电视"))))))
        :temporal (s28y / 现时)
        :temporal (s28t / h19m30)
        :frequency (s28q / 每晚)
        :aspect habitual)
    :op2 (s28b / identity-91
        :ARG1 (s28l / 长度
            :possessor s28j
            :temporal (s28w / 工作日))
        :ARG2 (s28m / temporal-quantity
            :quant 1
            :unit (s28u / 小时))
        :aspect state)
    :op3 (s28e / identity-91
        :ARG1 (s28l2 / 长度
            :possessor s28j
            :temporal (s28w2 / 周末))
        :ARG2 (s28m2 / temporal-quantity
            :quant 0.5
            :unit (s28u2 / 小时))
        :mod (s28v / 则)
        :aspect state)
    :op4 (s28r / 回放-00
        :ARG1 s28s
        :mod (s28o / 并)
        :temporal (s28d / 当晚)
        :temporal (s28h1 / h11m30)
        :temporal (s28h2 / and
            :op1 (s28h3 / h11m40
                :temporal (s28d1 / 星期六))
            :op2 (s28h4 / h11m50
                :temporal (s28d2 / 星期日)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29z / 直播室
            :place (s29b / building
                :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29c / and
            :op1 (s29r1 / individual-person
                :name (s29n1 / name :op1 "邱荣"))
            :op2 (s29r2 / individual-person
                :name (s29n2 / name :op1 "叶一滔"))
            :op3 (s29r3 / individual-person
                :name (s29n3 / name :op1 "成松子")))
        :ARG1 (s29h / 主播)
        :manner (s29l / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / implicit-predicate)
    :op2 (s30e / 引入-01
        :ARG0 (s30c / company
            :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 新闻节目
            :possessor (s30o / and
                :op1 (s30c2 / company
                    :name (s30n2 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30c3 / company
                    :name (s30n3 / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30t / 技术
            :mod (s30w / 卫星))
        :mod (s30y / 亦)
        :aspect habitual)
    :op3 (s30b / 播出-01
        :ARG1 s30j
        :temporal (s30s / 时间
            :mod (s30x / 下列))
        :aspect habitual)
    :op4 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30k / 节目
            :mod (s30l / 种类
                :mod (s30q / 其它))
            :ARG0-of (s30m / 包括-01
                :ARG1 (s30h / and
                    :op1 (s30s1 / show
                        :name (s30n4 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30s2 / show
                        :name (s30n5 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30s3 / show
                        :name (s30n6 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30s4 / show
                        :name (s30n7 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30s5 / show
                        :name (s30n8 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30s6 / show
                        :name (s30n9 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30s7 / show
                        :name (s30n10 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30s8 / show
                        :name (s30n11 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30r / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31p / 介乎-01
        :ARG0 (s31s / 时段
            :mod (s31j / 节目
                :mod (s31l / language
                    :name (s31n / name :op1 "韩语")))
            :possessor (s31c / company
                :name (s31n2 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31t / and
            :op1 (s31h1 / h10m00)
            :op2 (s31h2 / h12m00))
        :aspect state)
    :op2 (s31q / 播放-01
        :ARG1 (s31j2 / 节目
            :mod (s31l2 / language
                :name (s31n3 / name :op1 "越南语")))
        :mod (s31z / 则)
        :temporal (s31s2 / 时段
            :ARG0-of (s31p2 / 介乎-01
                :ARG1 (s31t2 / and
                    :op1 (s31h3 / h01m30)
                    :op2 (s31h4 / h04m00))))
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1e)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2f)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s3j)
               (document-creation-time :overlap s3k)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4p)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6y1)
               (s6y1 :overlap s6g)
               (document-creation-time :before s6c)
               (s6c :after s6g)
               (s6g :after s6q)
               (document-creation-time :overlap s7l)
               (document-creation-time :overlap s7s)
               (document-creation-time :overlap s7e)
               (document-creation-time :before s8p)
               (document-creation-time :before s8l)
               (document-creation-time :before s8d2)
               (s8d2 :overlap s8q)
               (document-creation-time :before s8q)
               (document-creation-time :before s9d1)
               (s9d1 :overlap s9s)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9p)
               (s9s :after s9p)
               (document-creation-time :before s10j)
               (s10j :after s10k)
               (s9p :after s10j)
               (document-creation-time :before s11y)
               (s11y :overlap s11d)
               (s11d :overlap s11x)
               (s11d :overlap s11b2)
               (document-creation-time :before s12d1)
               (document-creation-time :before s12d2)
               (s12d1 :overlap s12p)
               (s12d2 :overlap s12p)
               (s11d :after s12p)
               (s12p :after s12g)
               (s12g :after s13c)
               (s13c :overlap s13s)
               (s13c :overlap s13o)
               (s13c :overlap s13m)
               (document-creation-time :before s14d)
               (s14d :overlap s14p)
               (s14p :overlap s15p)
               (s15p :after s16c)
               (s16c :after s16s)
               (s16s :after s16g)
               (document-creation-time :before s17d)
               (s17d :overlap s17x)
               (s17x :overlap s17g)
               (s17x :overlap s17y)
               (s17x :overlap s17w)
               (s17z2 :before s17g)
               (s17x :after s18d)
               (s18d :overlap s18o)
               (document-creation-time :before s19d)
               (s19d :overlap s19s)
               (document-creation-time :before s20d)
               (s20d :overlap s20q)
               (s20q :after s20k)
               (document-creation-time :before s21y)
               (s21y :overlap s21q)
               (s21q :overlap s21c)
               (document-creation-time :before s22d)
               (s22d :overlap s22s)
               (s22s :overlap s22b)
               (document-creation-time :before s23d)
               (s23d :overlap s23q)
               (s23q :overlap s23k)
               (document-creation-time :before s24d1)
               (s24d1 :overlap s24s)
               (document-creation-time :before s24d2)
               (s24d2 :overlap s24q)
               (document-creation-time :before s24d3)
               (s24d3 :overlap s24k)
               (s24s :after s24q)
               (s24q :after s24k)
               (document-creation-time :overlap s25p)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s26a)
               (document-creation-time :overlap s27s)
               (document-creation-time :overlap s27g)
               (document-creation-time :overlap s28p)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30e)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31p)
               (document-creation-time :overlap s31q))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3e)
            (author :neutral-affirmative s3j)
            (author :full-affirmative s3k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4e)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8q)
            (author :full-affirmative s9s)
            (author :full-affirmative s9p)
            (author :full-affirmative s10j)
            (s10x :unspecified s10l)
            (author :full-affirmative s10k)
            (author :full-affirmative s10v)
            (author :full-affirmative s10e1)
            (author :full-affirmative s10k2)
            (s10k2 :partial-negative s10sp)
            (author :full-affirmative s11d)
            (s11d :full-affirmative s11x)
            (s11d :full-affirmative s11b)
            (s11d :full-affirmative s11b2)
            (author :full-affirmative s12p)
            (author :full-affirmative s12g)
            (author :full-affirmative s12b1)
            (author :full-affirmative s12b2)
            (author :full-affirmative s13c)
            (author :full-affirmative s13s)
            (author :full-affirmative s13o)
            (author :full-affirmative s13m)
            (author :full-affirmative s14p)
            (s14p :unspecified s14s)
            (s14s :unspecified s14z)
            (author :full-affirmative s15p)
            (s15p :unspecified s15z)
            (s15p :unspecified s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16c)
            (author :full-affirmative s16s)
            (s16s :full-negative s16f)
            (author :full-affirmative s17g)
            (author :full-affirmative s17x)
            (author :full-affirmative s17y)
            (author :full-affirmative s17w)
            (author :full-affirmative s17z2)
            (author :full-affirmative s18d)
            (author :full-affirmative s18o)
            (author :full-affirmative s19s)
            (s19s :unspecified s19g)
            (author :full-affirmative s20q)
            (author :full-affirmative s20k)
            (author :full-affirmative s22s)
            (s22s :unspecified s22g)
            (author :full-affirmative s22b)
            (author :full-affirmative s23q)
            (author :full-negative s23k)
            (author :full-affirmative s21q)
            (author :full-affirmative s21c)
            (author :full-affirmative s24s)
            (author :full-affirmative s24q)
            (author :full-affirmative s24k)
            (author :full-affirmative s25p)
            (author :full-affirmative s26p)
            (s26p :unspecified s26c)
            (s26p :unspecified s26g)
            (author :full-affirmative s27s)
            (author :full-affirmative s27g)
            (s27s :unspecified s27m)
            (author :full-affirmative s28p)
            (author :full-affirmative s28b)
            (author :full-affirmative s28e)
            (author :full-affirmative s28r)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30e)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s31p)
            (author :full-affirmative s31q))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4o)
            (s4o :same-entity s5c)
            (s5c :same-entity s12cc)
            (s12cc :same-entity s13t)
            (s13t :same-entity s14c)
            (s14c :same-entity s16t)
            (s16t :same-entity s17t)
            (s17t :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s22c)
            (s22c :same-entity s23t)
            (s23t :same-entity s25c)
            (s25c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s5w :same-entity s6t)
            (s6t :same-entity s7c)
            (s7c :same-entity s8t)
            (s8t :same-entity s9w)
            (s9w :same-entity s10wc)
            (s9o :same-entity s10z)
            (s10z :same-entity s11z2)
            (s11z2 :same-entity s12c2)
            (s11g2 :same-entity s12c1)
            (s2c :same-entity s4v)
            (s4v :same-entity s12nt)
            (s12nt :same-entity s14v)
            (s14v :same-entity s18v)
            (s18v :same-entity s21v)
            (s2c2 :same-entity s11c)
            (s11c :same-entity s14g)
            (s14g :same-entity s16n)
            (s16n :same-entity s21g)
            (s21g :same-entity s24n)
            (s14r :same-entity s15r)
            (s6k :same-entity s9k)
            (s9k :same-entity s12k)
            (s12k :same-entity s16k)
            (s16k :same-entity s19k)
            (s19k :same-entity s22k)
            (s22k :same-entity s27k)
            (s22t :same-entity s24t)
            (s3h :same-entity s24h)
            (s19s :same-event s20s)
            (s22s :same-event s23s)
            (s28j :same-entity s29j)
            (s17k2 :same-entity s17aa2)
            (s25k1 :same-entity s17k4)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i2 / identity-91
        :ARG1 (s1c / company
            :name (s1n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s1x / 电视台
            :mod (s1x2 / 收费-01
                :aspect state)
            :quant 1
            :unit (s1x3 / 间)
            :place (s1c2 / country
                :name (s1n2 / name
                    :op1 "加拿大")))
        :aspect state)
    :op2 (s1x4 / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name
                :op1 "普通话"))
        :temporal (s1x10 / 时段
            :mod (s1x11 / 大部分))
        :aspect habitual)
    :op3 (s1x5 / 设-01
        :ARG1 (s1a2 / and
            :op1 (s1x6 / 时段
                :mod (s1x7 / 节目)
                :medium (s1l2 / language
                    :name (s1n4 / name
                        :op1 "韩语")))
            :op2 (s1x8 / 时段
                :mod (s1x9 / 节目)
                :medium (s1l3 / language
                    :name (s1n5 / name
                        :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i2 / identity-91
        :ARG1 (s2x / 股东
            :ARG2-of (s2h2 / have-org-role-91
                :ARG1 (s2x3 / 台
                    :mod (s2x4 / 该)))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2x2 / 大)
                :ARG3 (s2x9 / 最)))
        :ARG2 (s2c / company
            :name (s2n / name
                :op1 "新"
                :op2 "时代"
                :op3 "传媒"
                :op4 "集团")
            :ARG1-of (s2i3 / identity-91
                :ARG2 (s2x10 / 公司
                    :mod (s2x11 / 子)
                    :part (s2c5 / company
                        :name (s2n9 / name
                            :op1 "新"
                            :op2 "时代"
                            :op3 "集团")))))
        :aspect state)
    :op2 (s2x5 / 设-01
        :ARG1 (s2x6 / 总部)
        :ARG3 (s2c3 / city
            :name (s2n3 / name
                :op1 "列治文")
            :part-of (s2l / local-region
                :name (s2n4 / name
                    :op1 "大"
                    :op2 "温哥华"
                    :op3 "地区")
                :part-of (s2p / province
                    :name (s2n7 / name
                        :op1 "卑诗省"))))
        :aspect performance)
    :op3 (s2x7 / 设-01
        :ARG1 (s2x8 / 分部)
        :ARG3 (s2c4 / city
            :name (s2n5 / name
                :op1 "列治文山")
            :part-of (s2l2 / local-region
                :name (s2n6 / name
                    :op1 "大"
                    :op2 "多伦多"
                    :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name
                        :op1 "安大略省"))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 设有-01
        :ARG0 (s3x3 / 台
            :mod (s3x4 / 该))
        :ARG1 (s3x5 / 频道
            :quant 2
            :unit (s3x6 / 条)
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3a2 / and
                    :op1 (s3x12 / 频道
                        :mod (s3x13 / 主)
                        :ARG1-of (s3i5 / identity-91
                            :ARG2 (s3x11 / 台
                                :ord (s3o2 / ordinal-entity
                                    :value 1)))
                        :ARG0-of (s3x9 / 播放-01
                            :manner (s3x10 / 标清)
                            :aspect habitual))
                    :op2 (s3b2 / broadcast-program
                        :name (s3n / name
                            :op1 "城市"
                            :op2 "2"
                            :op3 "高清"
                            :op4 "台")
                        :ARG0-of (s3x7 / 播放-01
                            :aspect habitual
                            :manner (s3x8 / 高清))))
                :aspect state))
        :temporal (s3x2 / 现时)
        :aspect state)
    :op2 (s3x14 / 接收-01
        :ARG1 s3x12
        :place (s3x15 / 全国)
        :medium (s3o / or
            :op1 (s3x16 / 电视
                :mod (s3x17 / 有线))
            :op2 (s3x18 / 电视
                :mod (s3x19 / 宽带))
            :op3 (s3x20 / 电视
                :mod (s3x21 / 卫星)))
        :aspect habitual)
    :op3 (s3x22 / 播放-01
        :ARG1 s3b2
        :temporal (s3x23 / 初期
            :op1 (s3x24 / 启-01
                :ARG1 (s3x29 / 播-01
                    :aspect habitual)
                :aspect performance))
        :medium (s3x25 / 系统
            :mod (s3x26 / 电视
                :mod (s3x27 / 宽带))
            :possessor (s3x28 / 公司
                :name (s3n2 / name
                    :op1 "贝尔")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 不同-01
        :ARG0 (s4a2 / and
            :op1 (s4x5 / 频道
                :part (s4c / company
                    :name (s4n / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "电视"))
                :mod (s4x6 / 主)
                :ARG1-of (s4i3 / identity-91
                    :ARG2 (s4x4 / 姊妹台
                        :possessor s4c2)))
            :op2 (s4x7 / 频道
                :quant 2
                :unit (s4x8 / 条)
                :part-of (s4c2 / company
                    :name (s4n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :aspect state)
    :op2 (s4x2 / 播放-01
        :ARG0 s4x7
        :place (s4x9 / 全国)
        :medium (s4x10 / 讯号
            :mod (s4x11 / 同一))
        :aspect habitual)
    :op3 (s4x3 / 设-01
        :ARG0 s4x7
        :ARG1 (s4a3 / and
            :op1 (s4x12 / 版
                :mod (s4c3 / country-region
                    :name (s4n3 / name
                        :op1 "加东")))
            :op2 (s4x13 / 版
                :mod (s4c4 / country-region
                    :name (s4n4 / name
                        :op1 "加西"))))
        :aspect state
        :polarity -))

# ::snt 5
# sentence level graph:
(s5x / 追溯-02
    :ARG0 (s5x2 / 历史
        :mod (s5c / company
            :name (s5n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s5c2 / company
        :name (s5n3 / name
            :op1 "世界"
            :op2 "电视")
        :mod (s5c3 / city
            :name (s5n2 / name
                :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 创办-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "刘天均"))
        :ARG1 (s6x2 / 台
            :mod (s6x3 / 该))
        :aspect performance)
    :op2 (s6x4 / 获-01
        :ARG0 s6x2
        :ARG1 (s6x5 / 牌照
            :mod (s6x6 / 电视
                :mod (s6x7 / 收费))
            :mod (s6x8 / 地区性)
            :ARG1-of (s6x9 / 发放-01
                :ARG0 (s6g / government-organization
                    :name (s6n2 / name
                        :op1 "加拿大"
                        :op2 "视讯"
                        :op3 "委员会")
                    :ARG1-of (s6i3 / identity-91
                        :ARG2 (s6o2 / organization
                            :name (s6n3 / name
                                :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6x10 / 启-02
        :ARG0 s6x2
        :ARG1 (s6x11 / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7x4 / 广播-01
            :ARG0 (s7c / company
                :name (s7n / name
                    :op1 "世界"
                    :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province
            :name (s7n2 / name
                :op1 "卑诗省"))
        :aspect state)
    :op2 (s7x2 / 服务-01
        :ARG0 s7c
        :ARG1 (s7x5 / 社群
            :part (s7x6 / 族裔
                :mod (s7x7 / 少数))
            :place (s7x8 / 省内))
        :medium (s7x9 / 语言
            :ARG2-of (s7i2 / include-91
                :ARG1 (s7a2 / and
                    :op1 (s7l / language
                        :name (s7n3 / name
                            :op1 "粤语"))
                    :op2 (s7l2 / language
                        :name (s7n4 / name
                            :op1 "国语"))
                    :op3 (s7l3 / language
                        :name (s7n5 / name
                            :op1 "旁遮普语"))
                    :op4 (s7x10 / 等))))
        :aspect habitual)
    :op3 (s7x3 / 设-01
        :ARG1 (s7x11 / 总部)
        :ARG3 (s7r / road
            :name (s7n6 / name
                :op1 "甘比街")
            :place (s7c2 / city
                :name (s7n7 / name
                    :op1 "温哥华"
                    :op2 "市")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 允许-01
        :ARG1 (s8x2 / 台
            :mod (s8x3 / 该))
        :ARG2 (s8x4 / 播放-01
            :ARG0 s8x2
            :ARG1 (s8x5 / 广告)
            :aspect process)
        :polarity -
        :temporal (s8x6 / 当年)
        :aspect state)
    :op2 (s8x7 / 来自-01
        :ARG0 (s8x8 / 收入)
        :ARG1 (s8x9 / 收费-01
            :ARG3 (s8x10 / 定义户))
        :aspect state)
    :op3 (s8x11 / 取消-01
        :ARG1 (s8x12 / 限制
            :mod (s8x13 / 此))
        :temporal (s8d / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 申请-01
        :ARG0 (s9c / company
            :name (s9n / name
                :op1 "世界"
                :op2 "电视"))
        :ARG1 (s9x2 / 牌照
            :mod (s9x3 / 电视
                :medium (s9l2 / language
                    :name (s9n2 / name
                        :op1 "中文"))
                :ARG0-of (s9x16 / 收费-01))
            :mod (s9x8 / 全国性))
        :ARG2 (s9g / government-organization
            :name (s9n3 / name
                :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9x6 / 批-01
        :ARG0 (s9x7 / 当局)
        :ARG1 (s9x4 / 予-01
            :ARG0 s9x7
            :ARG1 (s9x5 / 牌照
                :mod (s9x9 / 此))
            :ARG2 (s9c2 / company
                :name (s9n4 / name
                    :op1 "加拿大"
                    :op2 "中文"
                    :op3 "电视"
                    :op4 "有限"
                    :op5 "公司")
                :ARG1-of (s9x10 / 创办-01
                    :ARG0 (s9i2 / individual-person
                        :name (s9n6 / name
                            :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-91
                            :ARG2 (s9i3 / individual-person
                                :name (s9n7 / name
                                    :op1 "章小蕙"))
                            :ARG3 (s9x11 / 父)))
                    :place (s9p / province
                        :name (s9n5 / name
                            :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9x13 / 简称-01
                    :ARG2 (s9n8 / name
                        :op1 (s9x14 / 中文)
                        :op2 (s9x15 / 电视))
                    :aspect state))
            :temporal (s9d2 / date-entity
                :year (s9x12 / 1984))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10a2 / and
        :op1 (s10x13 / 加入-02
            :ARG0 s10x12
            :ARG1 (s10x14 / 条款)
            :ARG2 (s10x15 / 牌照
                :mod (s10x16 / 电视
                    :medium (s10l4 / language
                        :name (s10n5 / name
                            :op1 "中文"))))
            :aspect performance)
        :op2 (s10x18 / 限制-02
            :ARG0 s10x12
            :ARG1 s10c
            :ARG2 (s10x20 / 落地-01
                :ARG0 s10c
                :place (s10p / province
                    :name (s10n6 / name
                        :op1 "卑诗省"))
                :aspect performance
                :range (s10x24 / 内
                    :op1 (s10t / temporal-quantity
                        :quant 2
                        :unit (s10x25 / 年))))
            :aspect state)
        :ARG2-of (s10h2 / have-reason-91
            :ARG1 (s10x7 / 维持-01
                :ARG1 (s10c2 / company
                    :name (s10n7 / name
                        :op1 "世界"
                        :op2 "电视"))
                :ARG2 (s10x10 / 地位
                    :mod (s10x11 / 电视台
                        :medium (s10l3 / language
                            :name (s10n4 / name
                                :op1 "中文"))
                        :mod (s10x17 / 唯一)
                        :place (s10x21 / 省内))
                    :possessor s10c)
                :aspect activity)))
    :ARG2 (s10a / and
        :op1 (s10x8 / 见-01
            :ARG0 (s10x12 / 当局)
            :ARG1 (s10x9 / 处于-01
                :ARG0 (s10c / company
                    :name (s10n3 / name
                        :op1 "加拿大"
                        :op2 "中文"
                        :op3 "电视"
                        :op4 "广播"))
                :ARG1 (s10x22 / 阶段
                    :temporal-of (s10x23 / 起步-01
                        :ARG0 s10c
                        :aspect state))
                :aspect state)
            :aspect state)
        :op2 (s10x / 认为-01
            :ARG0 s10x12
            :ARG1 (s10x2 / 支持-01
                :ARG0 (s10l / local-region
                    :name (s10n2 / name
                        :op1 "温哥华"
                        :op2 "地区"))
                :ARG1 (s10x3 / 电视台
                    :ARG0-of (s10x4 / 竞争-01
                        :mod (s10x5 / 相互)
                        :aspect endeavor)
                    :unit (s10x6 / 间)
                    :quant 2
                    :medium (s10l2 / language
                        :name (s10n / name
                            :op1 "中文")))
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11a2 / and
        :op1 (s11c / company
            :name (s11n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "集团")
            :mod (s11x2 / 旗下)
            :possessor (s11i2 / individual-person
                :name (s11n2 / name
                    :op1 "冯永发")
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11x3 / 商人
                        :mod (s11x4 / 华裔)
                        :place (s11c2 / city
                            :name (s11n / name
                                :op1 "温哥华"))))))
        :op2 (s11c5 / company
            :name (s11n6 / name
                :op1 "电视"
                :op2 "广播"
                :op3 "国际"
                :op4 "有限"
                :op5 "公司")))
    :ARG1 (s11a / and
        :op1 (s11x5 / 斥资-01
            :ARG1 (s11x7 / 收购-01
                :ARG1 (s11x8 / 资产
                    :possessor (s11c3 / company
                        :name (s11n4 / name
                            :op1 "中文"
                            :op2 "电视")))
                :aspect process)
            :ARG2 (s11m / monetary-quantity
                :unit (s11x6 / 加元)
                :quant 9250000)
            :aspect performance)
        :op2 (s11x9 / 收购-01
            :ARG1 (s11c4 / company
                :name (s11n5 / name
                    :op1 "国泰"
                    :op2 "电视"))
            :aspect performance
            :temporal (s11x10 / 同时)
            :instrument (s11m2 / monetary-quantity
                :quant 3800000)))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x5 / 批准-01
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "CRTC"))
        :ARG1 (s12x2 / 交易
            :unit (s12x3 / 项)
            :quant 2)
        :mod (s12x4 / 分别)
        :temporal (s12a2 / and
            :op1 (s12d2 / date-entity
                :month 10
                :year 1993)
            :op2 (s12d / date-entity
                :month 12
                :year 1993))
        :aspect performance)
    :op2 (s12x6 / 改组-01
        :ARG0 (s12x9 / 台
            :quant 2)
        :temporal (s12x7 / 随后)
        :mod (s12x8 / 亦)
        :aspect performance)
    :op3 (s12x10 / 改组-01
        :ARG1 (s12x11 / 牌照
            :mod (s12x12 / 电视)
            :mod (s12x13 / 地区性)
            :ARG0-of (s12x14 / 属-02
                :ARG1 (s12c / company
                    :name (s12n2 / name
                        :op1 "国泰"
                        :op2 "电视"))
                :mod (s12x15 / 原)
                :aspect state))
        :aspect performance
        :end-state (s12c3 / company
            :name (s12n4 / name
                :op1 "城市"
                :op2 "电视")))
    :op4 (s12x16 / 改组-01
        :ARG1 (s12x17 / 牌照
            :mod (s12x18 / 电视)
            :mod (s12x19 / 全国性)
            :ARG0-of (s12x20 / 属-02
                :ARG1 (s12c2 / company
                    :name (s12n3 / name
                        :op1 "中文"
                        :op2 "电视"))
                :mod (s12x21 / 原)
                :aspect state))
        :end-state (s12c4 / company
            :name (s12n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x19 / 继续-01
        :ARG1 (s13x20 / 限于-02
            :ARG0 (s13c3 / company
                :name (s13n5 / name
                    :op1 "城市"
                    :op2 "电视"))
            :ARG1 (s13x5 / 以内
                :op1 (s13p / province
                    :name (s13n2 / name
                        :op1 "卑诗省")))
            :ARG2 (s13x21 / 广播-01
                :ARG0 s13c3
                :aspect habitual)
            :aspect state)
        :aspect state
        :temporal (s13x17 / 后
            :op1 (s13x18 / 改组-01
                :aspect performance)))
    :op2 (s13i2 / identity-91
        :ARG1 (s13x2 / 语言
            :medium-of (s13x6 / 服务-01
                :aspect habitual)
            :mod (s13x7 / 主要))
        :ARG2 (s13a2 / and
            :op1 (s13l / language
                :name (s13n3 / name
                    :op1 "粤语"))
            :op2 (s13l2 / language
                :name (s13n / name
                    :op1 "普通话")))
        :aspect state)
    :op3 (s13x9 / 开始-01
        :ARG0 (s13c / company)
        :ARG1 (s13x10 / 播放-01
            :ARG0 s13c
            :ARG1 (s13x11 / 节目
                :possessor (s13c2 / company
                    :name (s13n4 / name
                        :op1 "亚洲"
                        :op2 "电视")))
            :aspect habitual)
        :aspect state)
    :op4 (s13b / but-91
        :ARG1 (s13x12 / 制作-01
            :ARG0 s13c
            :ARG1 (s13x14 / 节目
                :place (s13x15 / 本地)
                :quant (s13x16 / 一些))
            :mod (s13x13 / 也)
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 计划-01
    :ARG0 (s14c3 / company
        :name (s14n3 / name
            :op1 "新"
            :op2 "时代集团"))
    :ARG1 (s14x2 / 售-01
        :ARG0 s14c3
        :ARG1 (s14c / company
            :name (s14n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s14c2 / company
            :name (s14n2 / name
                :op1 "罗渣士"
                :op2 "通讯"
                :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor
    :purpose (s14x5 / 发展-05
        :ARG0 s14c3
        :ARG1 (s14c4 / company
            :name (s14n4 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect process
        :manner (s14x4 / 集中)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 计划-01
        :ARG0 (s15c / company
            :name (s15n / name
                :op1 "罗渣士"))
        :ARG1 (s15a2 / and
            :op1 (s15x7 / 转型-01
                :ARG0 (s15t / thing
                    :refer-person 3rd
                    :refer-number singular)
                :source (s15x11 / 电视台
                    :mod (s15x12 / 有线))
                :end-state (s15x8 / 频道
                    :mod (s15x9 / 广播
                        :mod (s15x10 / 地面)))
                :aspect process)
            :op2 (s15x2 / 加入-02
                :ARG0 s15c
                :ARG2 (s15x3 / 节目
                    :medium (s15x4 / 语言
                        :unit (s15x5 / 种)
                        :quant 11)
                    :mod (s15x6 / 电视))
                :aspect process))
        :aspect endeavor
        :temporal (s15x13 / 当时)))

# ::snt 16
# sentence level graph:
(s16h / have-reason-91
    :ARG1 (s16x9 / 告吹-00
        :ARG0 (s16x10 / 计划)
        :aspect state)
    :ARG2 (s16a / and
        :op1 (s16x / 改变-01
            :ARG0 (s16c / company
                :name (s16n / name
                    :op1 "新"
                    :op2 "时代"))
            :ARG1 (s16x2 / 初衷)
            :temporal (s16x3 / 后来)
            :aspect performance)
        :op2 (s16x4 / 表示-01
            :ARG0 s16c
            :ARG1 (s16x5 / 无意-01
                :ARG0 s16c
                :ARG1 (s16x6 / 放弃-01
                    :ARG0 s16c
                    :ARG1 (s16x7 / 牌照
                        :possessor (s16c2 / company
                            :name (s16n2 / name
                                :op1 "城市"
                                :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16x8 / 听证会
                :place (s16g / government-organization
                    :name (s16n3 / name
                        :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17x6 / 改革-01
            :ARG1 (s17c3 / company
                :name (s17n4 / name
                    :op1 "城市"
                    :op2 "电视"))
            :mod (s17x10 / 再度)
            :aspect performance)
        :op2 (s17x7 / 转型-01
            :ARG0 s17c3
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :end-state (s17x11 / 频道
                :quant 1
                :unit (s17x12 / 个)
                :mod (s17x13 / 全)
                :medium (s17l2 / language
                    :name (s17n5 / name
                        :op1 "普通话")))
            :aspect performance)
        :op3 (s17x8 / 转移-01
            :ARG1 (s17x14 / 对象)
            :ARG2 (s17x15 / 移民
                :mod (s17c4 / country-region
                    :name (s17n6 / name
                        :op1 "香港"))
                :ARG0-of (s17x16 / 讲-01
                    :ARG1 (s17l3 / language
                        :name (s17n7 / name
                            :op1 "粤语"))
                    :aspect state))
            :ARG3 (s17a4 / and
                :op1 (s17x17 / 移民
                    :mod (s17c5 / country
                        :name (s17n8 / name
                            :op1 "中国")))
                :op2 (s17x18 / 移民
                    :mod (s17c6 / country-region
                        :name (s17n9 / name
                            :op1 "台湾")))
                :ARG0-of (s17x19 / 讲-01
                    :ARG1 (s17l4 / language
                        :name (s17n10 / name
                            :op1 "普通话"))
                    :aspect state))
            :aspect performance)
        :op4 (s17x9 / 改为-01
            :ARG2 (s17x20 / 播放-01
                :ARG1 (s17x21 / 节目
                    :ARG1-of (s17x22 / 制作-01
                        :ARG0 (s17a5 / and
                            :op1 (s17x23 / 电视台
                                :place (s17c7 / country-region
                                    :name (s17n11 / name
                                        :op1 "中国"
                                        :op2 "大陆")))
                            :op2 (s17x24 / 电视台
                                :place (s17c8 / country-region
                                    :name (s17n12 / name
                                        :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17x / 增加-01
        :ARG1 (s17x3 / 移民
            :ARG0-of (s17a2 / and)
            :ARG0-of (s17x5 / 操-01
                :ARG1 (s17l / language
                    :name (s17n / name
                        :op1 "普通话"))
                :reason (s17x4 / 来自-01
                    :ARG0 s17x3
                    :ARG1 (s17a3 / and
                        :op1 (s17c / country
                            :name (s17n2 / name
                                :op1 "中国"))
                        :op2 (s17c2 / country-region
                            :name (s17n3 / name
                                :op1 "台湾")))
                    :aspect state)
                :aspect state))
        :manner (s17x2 / 逐渐)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 顶替-01
        :ARG1 (s18c / company
            :name (s18n / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :ARG2 (s18x3 / 市场
            :mod (s18x4 / 电视)
            :mod (s18x5 / 移民
                :mod (s18c2 / city
                    :name (s18n2 / name
                        :op1 "香港"))
                :medium (s18l / language
                    :name (s18n3 / name
                        :op1 "粤语"))))
        :aspect performance)
    :op2 (s18x2 / 调往-01
        :ARG1 (s18x6 / 节目
            :quant (s18x7 / 部分
                :mod (s18x8 / 小))
            :possessor (s18c3 / company
                :name (s18n4 / name
                    :op1 "香港"
                    :op2 "亚洲"
                    :op3 "电视")))
        :ARG2 (s18c4 / company
            :name (s18n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG0-of (s18x10 / 播放-01
                :ARG1 s18x6
                :aspect habitual))
        :mod (s18x9 / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19x / 申请-01
    :ARG0 (s19c / company
        :name (s19n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s19x2 / 改为-01
        :ARG1 (s19x9 / 牌照
            :possessor s19c)
        :ARG2 (s19x4 / 牌照
            :mod (s19x5 / 电视
                :place (s19x6 / 全国性)
                :mod (s19x7 / 收费)))
        :aspect process
        :source (s19x8 / 电视
            :place (s19x10 / 地区性)
            :mod (s19x11 / 收费)))
    :ARG2 (s19g / government-organization
        :name (s19n2 / name
            :op1 "CRTC")
        :ARG2 (s19x3 / 牌照))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x2 / 批-01
        :ARG1 (s20x3 / 申请)
        :aspect performance
        :temporal (s20d / date-entity
            :month 5
            :year 2001))
    :op2 (s20x4 / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s20x5 / 播放-01
            :ARG0 s20c
            :place (s20x6 / 全国)
            :aspect habitual)
        :mod (s20x7 / 亦)
        :temporal (s20d2 / date-entity
            :year 2001
            :season (s20x8 / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 迁至-01
        :ARG1 (s21x2 / 总部
            :place (s21c / city
                :name (s21n / name
                    :op1 "温哥华")
                :place (s21c2 / country-region
                    :name (s21n2 / name
                        :op1 "加西")))
            :possessor (s21x3 / 该台))
        :ARG2 (s21b / building
            :name (s21n4 / name
                :op1 "列治文"
                :op2 "时代坊"
                :op3 "商场"))
        :companion (s21c3 / company
            :name (s21n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG1-of (s21x4 / 属-02
                :ARG0 (s21c4 / company
                    :name (s21n5 / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "集团"))
                :aspect state
                :mod (s21x5 / 同)))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :source (s21x6 / 旧址
            :place (s21r / road
                :name (s21n6 / name
                    :op1 "百老汇"
                    :op2 "西街")
                :place (s21c5 / city
                    :name (s21n7 / name
                        :op1 "温哥华"
                        :op2 "市"))))
        :aspect performance)
    :op2 (s21x7 / 采用-01
        :ARG1 (s21x8 / 用具
            :instrument-of (s21x9 / 摄影)
            :mod (s21x10 / 数码制式))
        :mod (s21x11 / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 申请-01
    :ARG0 (s22c / company
        :name (s22n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s22x4 / 创办-01
        :ARG1 (s22x5 / 频道
            :mod (s22x6 / 电视
                :mod (s22x7 / 收费))
            :mod (s22x8 / 全国性)
            :mod (s22x9 / 另一条)
            :ARG0-of (s22x2 / 播放-01
                :ARG1 (s22x11 / 节目
                    :medium (s22l / language
                        :name (s22n4 / name
                            :op1 "普通话")))
                :aspect habitual
                :mod (s22x10 / 主要)))
        :aspect process)
    :ARG2 (s22g / government-organization
        :name (s22n2 / name
            :op1 "CRTC"))
    :aspect performance
    :mod (s22x3 / 名义
        :name (s22n / name
            :op1 (s22t / talentvision-ii)))
    :temporal (s22d / date-entity
        :year 2008))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23x2 / 批-01
        :ARG1 (s23x3 / 申请)
        :aspect performance
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23x / 曾))
    :ARG2 (s23x4 / 启-01
        :ARG0 (s23x6 / 该台)
        :ARG1 (s23x5 / 播-01
            :aspect process)
        :mod (s23x7 / 一直)
        :aspect performance
        :polarity -))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 申请-01
        :ARG0 (s24c / company
            :name (s24n2 / name
                :op1 "新"
                :op2 "时代"))
        :ARG1 (s24x2 / 创办-01
            :ARG0 s24c
            :ARG1 (s24b / broadcast-program
                :name (s24n / name
                    :op1 "Talentvision"
                    :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :mod (s24x3 / 重新)
        :aspect performance
        :mod (s24x12 / 遂))
    :op2 (s24x13 / 批-01
        :aspect performance
        :mod (s24x6 / 再次)
        :temporal (s24d2 / date-entity
            :month 2
            :year 2013))
    :op3 (s24x7 / 启-01
        :ARG1 (s24x8 / 播-01
            :aspect habitual)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :mod (s24x9 / 名义
            :name (s24n3 / name
                :op1 (s24x10 / 城市2)
                :op2 (s24x11 / 高清台)))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 播放-01
    :ARG0 (s25x2 / 频道
        :mod (s25x3 / 主)
        :possessor (s25c / company
            :name (s25n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s25x6 / 电视剧
        :quant 3
        :unit (s25x7 / 套)
        :ARG1-of (s25x9 / 购自-01
            :ARG2 (s25a / and
                :op1 (s25c3 / country-region
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "大陆"))
                :op2 (s25c2 / country-region
                    :name (s25n2 / name
                        :op1 "台湾")))
            :aspect performance
            :mod (s25x10 / 主要)))
    :temporal (s25x4 / 现时)
    :frequency (s25x5 / 每天)
    :mod (s25x8 / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26x / 播放-01
    :ARG2 (s26x11 / 电视剧
        :quant 3
        :unit (s26x12 / 件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26x2 / 天)))
    :purpose (s26x3 / 配合-01
        :ARG1 (s26x4 / 该台
            :ARG0-of (s26x5 / 覆盖-01
                :ARG1 (s26x6 / 岸
                    :quant 2
                    :example (s26a / and
                        :op1 (s26x7 / 东)
                        :op2 (s26x8 / 西)))
                :medium (s26x9 / 讯号
                    :mod (s26x10 / 单一))
                :aspect state))
        :aspect performance)
    :mod (s26x13 / 亦)
    :purpose (s26x14 / 迎合-01
        :ARG1 (s26x15 / 观众
            :place (s26x16 / 时区
                :mod (s26x17 / 不同)))
        :aspect performance)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27x / 自制-01
        :ARG0 (s27c / company
            :name (s27n2 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s27x8 / 节目
            :mod (s27x9 / 电视))
        :purpose (s27x2 / 满足-01
            :ARG2 (s27x3 / 条款
                :ARG1-of (s27x4 / 定下-01
                    :ARG0 (s27g / government-organization
                        :name (s27n / name
                            :op1 "CRTC"))
                    :aspect performance)
                :mod (s27x5 / 制作-01
                    :place (s27x6 / 本地)
                    :aspect performance))
            :aspect performance)
        :mod (s27x7 / 亦)
        :aspect performance)
    :ARG2 (s27x10 / 购入-01
        :ARG1 (s27x12 / 节目
            :mod (s27x13 / 电视))
        :place (s27x11 / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 播放-01
        :ARG1 (s28s / show
            :name (s28n / name
                :op1 "晚间"
                :op2 "新闻")
            :ARG1-of (s28i4 / identity-91
                :ARG2 (s28x3 / 节目
                    :mod (s28x4 / 新闻)
                    :ARG1-of (s28x5 / 自制-01
                        :ARG0 (s28c / company
                            :name (s28n2 / name
                                :op1 "城市"
                                :op2 "电视"))
                        :aspect performance))))
        :temporal (s28x6 / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d / date-entity
                :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28i2 / identity-91
        :ARG1 (s28x7 / 长度
            :duration-of (s28x8 / 节目))
        :ARG2 (s28t / temporal-quantity
            :quant 1
            :unit (s28x10 / 小时))
        :temporal (s28x9 / 工作日)
        :aspect state)
    :op3 (s28i3 / identity-91
        :ARG1 s28x7
        :ARG2 (s28t2 / temporal-quantity
            :quant 0.5
            :unit (s28x11 / 小时))
        :temporal (s28x12 / 周末)
        :aspect state)
    :op4 (s28x2 / 回放-00
        :ARG1 s28s
        :temporal (s28a2 / and
            :op1 (s28d2 / date-entity
                :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity
                :weekday (s28x13 / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity
                :weekday (s28x14 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29x / 制作-01
        :ARG0 (s29x2 / 直播室
            :place (s29b / building
                :name (s29n / name
                    :op1 "时代坊")
                :place (s29c / city
                    :name (s29n2 / name
                        :op1 "列治文"))))
        :ARG1 (s29x3 / 节目)
        :aspect performance)
    :op2 (s29x4 / 担任-01
        :ARG0 (s29a2 / and
            :op1 (s29i2 / individual-person
                :name (s29n3 / name
                    :op1 "邱荣"))
            :op2 (s29i3 / individual-person
                :name (s29n4 / name
                    :op1 "叶一滔"))
            :op3 (s29i4 / individual-person
                :name (s29n5 / name
                    :op1 "成松子")))
        :ARG1 (s29x6 / 主播)
        :manner (s29x5 / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30x / 引入-01
        :ARG0 (s30c5 / company
            :name (s30n5 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s30a2 / and
            :op1 (s30x2 / 节目
                :mod (s30x3 / 新闻)
                :possessor (s30c / company
                    :name (s30n / name
                        :op1 "中央"
                        :op2 "电视台")
                    :place (s30c2 / country
                        :name (s30n2 / name
                            :op1 "中国"))))
            :op2 (s30x4 / 节目
                :mod (s30x5 / 新闻)
                :possessor (s30c3 / company
                    :name (s30n3 / name
                        :op1 "TVBS")
                    :place (s30c4 / country-region
                        :name (s30n4 / name
                            :op1 "台湾")))))
        :instrument (s30x6 / 技术
            :mod (s30x7 / 卫星))
        :mod (s30x8 / 亦)
        :aspect performance)
    :op2 (s30x9 / 自制-01
        :ARG0 s30c5
        :ARG1 (s30x10 / 节目
            :mod (s30x11 / 种类
                :mod (s30x12 / 其它))
            :ARG0-of (s30x14 / 包括-01
                :ARG1 (s30a3 / and
                    :op1 (s30b8 / broadcast-program
                        :name (s30n13 / name
                            :op1 "《"
                            :op2 "在"
                            :op3 "加"
                            :op4 "学"
                            :op5 "英语"
                            :op6 "》"))
                    :op2 (s30b7 / broadcast-program
                        :name (s30n12 / name
                            :op1 "《"
                            :op2 "城市"
                            :op3 "大"
                            :op4 "视界"
                            :op5 "》"))
                    :op3 (s30b6 / broadcast-program
                        :name (s30n11 / name
                            :op1 "《"
                            :op2 "专家"
                            :op3 "来"
                            :op4 "开讲"
                            :op5 "》"))
                    :op4 (s30b5 / broadcast-program
                        :name (s30n10 / name
                            :op1 "《"
                            :op2 "枫华"
                            :op3 "博览"
                            :op4 "》"))
                    :op5 (s30b4 / broadcast-program
                        :name (s30n9 / name
                            :op1 "《"
                            :op2 "都市"
                            :op3 "有约"
                            :op4 "》"))
                    :op6 (s30b3 / broadcast-program
                        :name (s30n8 / name
                            :op1 "《"
                            :op2 "新"
                            :op3 "枫采"
                            :op4 "》"))
                    :op7 (s30b2 / broadcast-program
                        :name (s30n7 / name
                            :op1 "《"
                            :op2 "家国"
                            :op3 "纵横"
                            :op4 "》"))
                    :op8 (s30b / broadcast-program
                        :name (s30n6 / name
                            :op1 "《"
                            :op2 "两岸"
                            :op3 "三地"
                            :op4 "加国"
                            :op5 "情"
                            :op6 "》")))
                :aspect state))
        :mod (s30x13 / 亦)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 介乎-01
        :ARG0 (s31x2 / 时段
            :temporal-of (s31x3 / 节目
                :medium (s31l / language
                    :name (s31n / name
                        :op1 "韩语"))
                :possessor (s31c / company
                    :name (s31n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :ARG1 (s31r / range
            :op1 (s31d / date-entity
                :time (s31h / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31x4 / 介乎-01
        :ARG0 (s31x5 / 节目
            :ARG1-of (s31x6 / 播放-01
                :aspect habitual)
            :medium (s31l2 / language
                :name (s31n3 / name
                    :op1 "越南语")))
        :ARG1 (s31r2 / range
            :op1 (s31d4 / date-entity
                :time (s31h3 / h01m30))
            :op2 (s31d3 / date-entity
                :time (s31h4 / h04m00))))
    :aspect state)

# document level relations:
(d / document
    :temporal ((s1i2 :overlap s1x2)
        (s1x2 :overlap s1x4)
        (s1x4 :overlap s1x5)
        (document-creation-time :overlap s1i2)
        (s1i2 :overlap s2i2)
        (s2i2 :overlap s2x5)
        (s2x5 :overlap s2x7)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (s3x :overlap s3x9)
        (s3x :overlap s3x7)
        (s3x :overlap s3x14)
        (s3x14 :before s3x22)
        (s3x22 :overlap s3x24)
        (s3x24 :overlap s3x29)
        (document-creation-time :overlap s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x3)
        (document-creation-time :overlap s5x)
        (document-creation-time :before s6x)
        (s6x :after s6x4)
        (s6d :overlap s6x4)
        (s6x4 :overlap s6x10)
        (s6d :overlap s6x10)
        (s6x10 :overlap s6x11)
        (document-creation-time :overlap s6d)
        (document-creation-time :before s7x)
        (s7x :overlap s7x4)
        (s7x :overlap s7x2)
        (s7x2 :overlap s7x3)
        (s8x6 :after s8d)
        (s6d :overlap s8x6)
        (document-creation-time :before s8x6)
        (s8x6 :overlap s8x)
        (s8x :overlap s8x4)
        (s8x :overlap s8x7)
        (s8d :overlap s8x11)
        (document-creation-time :before s8d)
        (s9d :overlap s9x)
        (s9d2 :overlap s9x6)
        (s9x6 :overlap s9x4)
        (s9x4 :before s9x10)
        (s9x4 :overlap s9x13)
        (document-creation-time :before s9d)
        (document-creation-time :before s10x13)
        (s10x13 :overlap s10x18)
        (s10x18 :overlap s10x20)
        (s10x20 :overlap s10x7)
        (s10x13 :before s10x8)
        (s10x8 :overlap s10x9)
        (s10x9 :overlap s10x23)
        (s10x8 :overlap s10x)
        (s10x :overlap s10x2)
        (s10x2 :overlap s10x4)
        (s11x :overlap s11x5)
        (s11x5 :overlap s11x7)
        (s11x :overlap s11x9)
        (s12a2 :overlap s12x5)
        (s12x5 :after s12x6)
        (s12x6 :overlap s12x10)
        (s12x6 :overlap s12x16)
        (document-creation-time :before s12d)
        (document-creation-time :before s12d2)
        (s13x19 :overlap s13x20)
        (s13x19 :before s13x18)
        (s13x19 :overlap s13i2)
        (s13i2 :overlap s13x6)
        (s13i2 :overlap s13x9)
        (s13x9 :overlap s13x10)
        (s13x9 :overlap s13x12)
        (s14d :overlap s14x)
        (s14x :overlap s14x2)
        (s14x2 :overlap s14x5)
        (document-creation-time :before s14d)
        (s14x :overlap s15x)
        (s15x :overlap s15x7)
        (s15x :overlap s15x2)
        (s14d :overlap s15x13)
        (s15x :after s16x9)
        (s16x9 :before s16x)
        (s16x :overlap s16x4)
        (s16x4 :overlap s16x5)
        (s16x5 :overlap s16x6)
        (document-creation-time :before s17d)
        (s17x6 :overlap s17x7)
        (s17x7 :overlap s17d)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x16)
        (s17x8 :overlap s17x19)
        (s17x8 :overlap s17x9)
        (s17x9 :overlap s17x20)
        (s17x20 :before s17x22)
        (s17x9 :before s17x)
        (s17x :overlap s17x5)
        (s17x :overlap s17x4)
        (s18x :overlap s18x2)
        (s18x2 :overlap s18x10)
        (s19d :overlap s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s19d)
        (s20d :overlap s20x2)
        (s20d2 :overlap s20x4)
        (s20x4 :overlap s20x5)
        (document-creation-time :before s20d)
        (s21d :overlap s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (document-creation-time :before s21d)
        (s22d :overlap s22x)
        (s22x :overlap s22x2)
        (document-creation-time :overlap s22d)
        (s23d :overlap s23x2)
        (s23x2 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (document-creation-time :overlap s23d)
        (s24d :overlap s24x)
        (s24x :overlap s24x2)
        (s24d2 :overlap s24x13)
        (s24d3 :overlap s24x7)
        (s24x7 :overlap s24x8)
        (document-creation-time :overlap s24d)
        (document-creation-time :depends-on s25x4)
        (s25x5 :overlap s25x)
        (s25x :before s25x9)
        (s25x :overlap s26x)
        (s26x :overlap s26x3)
        (s26x3 :overlap s26x5)
        (s26x :overlap s26x14)
        (document-creation-time :before s27x)
        (s27x :overlap s27x2)
        (s27x :overlap s27x5)
        (s27x :overlap s27x10)
        (document-creation-time :before s28x)
        (s28x :before s28x5)
        (s28x :overlap s28i2)
        (s28x :overlap s28i3)
        (s28x :overlap s28x2)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x9)
        (s30x9 :overlap s30x14)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2h)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2i2)
        (root :modal author)
        (author :full-affirmative s3x10)
        (author :full-affirmative s3x12)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x14)
        (author :full-affirmative s3x29)
        (author :full-affirmative s3x24)
        (author :full-affirmative s3x22)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x7)
        (author :full-affirmative s3i4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x2)
        (author :full-negative s4x3)
        (root :modal author)
        (author :neutral-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x10)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x11)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-negative s8x)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x11)
        (s8x2 :full-affirmative s8x)
        (s8x :unspecified s8x4)
        (author :full-negative s8x2)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x8)
        (author :full-affirmative s10x4)
        (author :partial-negative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x13)
        (author :full-negative s10x20)
        (author :partial-negative s10x7)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x9)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x5)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x16)
        (root :modal author)
        (author :full-affirmative s13x21)
        (author :full-affirmative s13x20)
        (author :full-affirmative s13x19)
        (author :full-affirmative s13x18)
        (author :full-affirmative s13x6)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x12)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (root :modal author)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x5)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (s16x10 :full-affirmative s16x5)
        (s16x5 :unspecified s16x6)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (root :modal author)
        (author :full-affirmative s17c3)
        (s17c3 :full-affirmative s17x9)
        (s17x9 :unspecified s17x20)
        (author :full-affirmative s17c3)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x2)
        (root :modal author)
        (author :full-affirmative s19x2)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x4)
        (root :modal author)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x7)
        (root :modal author)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x6)
        (s23x6 :full-affirmative s23x4)
        (s23x4 :unspecified s23x5)
        (author :full-negative s23x6)
        (root :modal author)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (s24c :full-affirmative s24x7)
        (s24x7 :unspecified s24x8)
        (author :full-affirmative s24c)
        (root :modal author)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x10)
        (root :modal author)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x)
        (author :full-affirmative s28i2)
        (author :full-affirmative s28i3)
        (author :full-affirmative s28x2)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x14)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x6)
        (author :full-affirmative s31a))
    :coref ((s1c :same-entity s2x3)
        (s2x3 :same-entity s3x3)
        (s3x3 :same-entity s4c2)
        (s4c2 :same-entity s5c)
        (s5c :same-entity s6x2)
        (s6x2 :same-entity s7c)
        (s2p :same-entity s7p)
        (s5c3 :same-entity s7c2)
        (s8x :same-event s8x12)
        (s7c :same-entity s8x2)
        (s5c2 :same-entity s9c)
        (s9x2 :same-entity s9x5)
        (s6o2 :same-entity s9g)
        (s9g :same-entity s9x7)
        (s9c2 :same-entity s10c)
        (s9c :same-entity s10c2)
        (s9g :same-entity s10x12)
        (s5c3 :same-entity s11c2)
        (s10c :same-entity s11c3)
        (s11x4 :subset-of s12x2)
        (s11x9 :subset-of s12x2)
        (s11c2 :subset-of s12x9)
        (s11c4 :subset-of s12x9)
        (s6o2 :same-entity s12g)
        (s12x10 :same-event s13x18)
        (s12c3 :same-entity s13c3)
        (s10p :same-entity s13p)
        (s12c4 :same-entity s14c4)
        (s11c :same-entity s14c3)
        (s12c3 :same-entity s14c)
        (s14c2 :same-entity s15c)
        (s14c :same-entity s15t)
        (s14c3 :same-entity s16c)
        (s15t :same-entity s16c2)
        (s9g :same-entity s16g)
        (s16c2 :same-entity s17c3)
        (s12c4 :same-entity s18c)
        (s18c :same-entity s18c4)
        (s13c2 :same-entity s18c3)
        (s16g :same-entity s19g)
        (s16c2 :same-entity s19c)
        (s19x :same-event s20x3)
        (s19c :same-entity s20c)
        (s20c :same-entity s21x3)
        (s16c :same-entity s21c4)
        (s18c4 :same-entity s21c3)
        (s21x3 :same-entity s22c)
        (s19g :same-entity s22g)
        (s22x :same-event s23x3)
        (s22c :same-entity s23x6)
        (s21c4 :same-entity s24c)
        (s23x6 :same-entity s25c)
        (s25c :same-entity s26x4)
        (s26x4 :same-entity s27c)
        (s19g :same-entity s27g)
        (s27c :same-entity s28c)
        (s27c :same-entity s30c5)
        (s30c5 :same-entity s31c)))

### Differences between run 1 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 广播-01 :medium language; language; language :name name; name; name :op1 "普通话"; 时段 :mod 大部分; and :op3 设-01; 设-01; 设-01 :ARG1 and; and :op1 时段; 时段 :mod 节目 ... (15 more)
  you have, the gold does not: 电视台 :mod 收费; 收费; 广播-01 :medium 普通话; 普通话; 时段 :quant 大部分; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 时段; 时段 :topic 节目; 节目 :mod and; and :op1 韩语; 韩语; and :op2 越南语 ... (4 more)
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :ARG3 city; local-region :part city; local-region; local-region :name name; name :op3 "地区"; province :part local-region ... (11 more)
  you have, the gold does not: 股东 :possessor 台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; 总部 :possessor 台; 设-01 :place city; city :place 地区; 地区; 地区 :name name; 地区 :place province; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 台 ... (9 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :aspect habitual; and :op2 broadcast-program; broadcast-program; broadcast-program :name name; 播放-01 :ARG0 broadcast-program; 播放-01 :aspect habitual; identity-91 :aspect state; and :op2 接收-01; 接收-01 :medium or; or ... (30 more)
  you have, the gold does not: 播放-01 :ARG1 频道; 台 :ord None; None; None :value 1; and :op2 show; show; show :name name; 播放-01 :ARG1 show; identity-91 :mod 分别; 分别; and :op2 and; and; and :op1 接收-01; 接收-01 :medium and ... (20 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region ... (8 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 频道 :possessor company; 不同-01 :ARG1 频道; 频道 :possessor company; have-rel-role-91 :ARG1 company; have-rel-role-91; have-rel-role-91 :ARG2 company; have-rel-role-91 :ARG3 姊妹台; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号; 版 :mod 加东; 加东; 版 :mod 加西 ... (1 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; 追溯-02 :ARG1 company; company; company :name name; name :op1 "世界"; name :op2 "电视"; company :mod city; name
  you have, the gold does not: 历史 :possessor company; 追溯-02 :ARG1 世界电视; 世界电视; 世界电视 :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 牌照 :mod 电视; 电视; 电视 :mod 收费; 收费; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization ... (13 more)
  you have, the gold does not: consecutive; consecutive :op1 创办-01; consecutive :op2 发放-01; name :op4 "("; name :op5 "CRTC"; name :op6 ")"; 牌照 :mod 收费电视; 收费电视; 发放-01 :ARG2 台; 发放-01 :temporal date-entity; consecutive :op3 启播-00; 启播-00; 启播-00 :ARG0 台; 启播-00 :mod 并 ... (4 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op1 language; language; language :name name; name :op1 "粤语" ... (19 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 社群 :mod 族裔; 服务-01 :medium and; and :op1 粤语; 粤语; and :op2 国语; 国语; and :op3 旁遮普语; 旁遮普语; and :example 等 ... (4 more)
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户
  you have, the gold does not: 允许-01 :mod 并; 并; 来自-01 :ARG1 收费; 收费; 收费 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 批-01 :ARG1 予-01; 予-01; 予-01 :ARG0 当局; 予-01 :ARG1 牌照; 予-01 :ARG2 company; have-rel-role-91 :ARG1 individual-person ... (16 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费电视; 收费电视; 批-01 :ARG1 牌照; 批-01 :ARG2 company; name :op6 "("; name :op7 "简称"; name :op8 "「"; name :op9 "中文"; name :op10 "电视"; name :op11 "」"; name :op12 ")"; identity-91 :ARG1 individual-person; identity-91 ... (5 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: and :op1 加入-02; 加入-02; 加入-02 :ARG0 当局; 加入-02 :ARG1 条款; 加入-02 :ARG2 牌照; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; 加入-02 :aspect performance; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局 ... (59 more)
  you have, the gold does not: and :op1 加入-01; 加入-01; 加入-01 :ARG0 当局; 加入-01 :ARG1 条款; 加入-01 :place 上; 上; 上 :op1 牌照; 牌照 :possessor company; 加入-01 :purpose 限制-01; 限制-01; 限制-01 :ARG0 条款; 限制-01 :ARG1 台; 台; 台 :mod 该 ... (34 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; company :possessor individual-person; individual-person; individual-person :name name; name :op1 "冯永发"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔; 商人 :place city ... (15 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; 旗下 :possessor company; 联同-01 :ARG1 company; 联同-01; 联同-01 :ARG2 company; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 收购-01 :ARG2 monetary-quantity; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; 收购-01 :ARG2 monetary-quantity ... (4 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 改组-01 :ARG0 台; 牌照 :mod 电视; 电视; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company; 属-02 :mod 原; 原; 属-02 :aspect state; 改组-01 :end-state company; 牌照 :mod 电视; 电视; 属-02 :ARG0 牌照; 属-02 ... (5 more)
  you have, the gold does not: 改组-01 :ARG1 台; 牌照 :mod 原属-01; 原属-01; 原属-01 :ARG1 company; 改组-01 :ARG2 company; 牌照 :mod 原属-01; 原属-01; 原属-01 :ARG1 company; 改组-01 :ARG2 company; 改组-01 :mod 则; 则
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 广播-01 :aspect habitual; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 改组-01 :aspect performance; 服务-01 :medium 语言; 服务-01 :aspect habitual ... (17 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 以内; 限于-01 :ARG2 广播-01; 限于-01 :temporal 后; 限于-01 :mod 继续; 继续; 限于-01 :aspect state; 服务-01 :ARG1 语言; and :op1 粤语; 粤语; and :op2 普通话 ... (7 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; 售-01 :ARG2 company; 售-01 :aspect process; 计划-01 :aspect endeavor; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: 计划-01 :ARG1 售予-01; 售予-01; 售予-01 :ARG0 company; 售予-01 :ARG1 company; 售予-01 :ARG2 company; 售予-01 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG1 发展-02; 发展-02; 发展-02 :ARG1 company; 计划-01 :aspect performance
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 有线; 转型-01 :end-state 频道; 频道 :mod 广播; 广播; 广播 :mod 地面; 地面 ... (11 more)
  you have, the gold does not: 计划-01 :ARG1 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG1 thing; 转型-03 :ARG3 台; 台; 台 :mod 有线电视; 有线电视; 转型-03 :ARG2 频道; 频道 :mod 地面广播; 地面广播; 计划-01 :aspect performance; and :op2 加入-01; 加入-01 ... (7 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process; 无意-01 :aspect state; 表示-01 :place 听证会; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; 告吹-01 :aspect performance; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :quote 表示-01; 表示-01 :place 上; 上; 上 :op1 听证会; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01; 改革-01 :ARG1 company; 改革-01 :mod 再度; 改革-01 :aspect performance; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :medium language; language; language :name name; name :op1 "普通话" ... (62 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革; 改革; 进行-01 :mod 再度; 进行-01 :aspect performance; and :op2 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 频道 :mod 普通话; 普通话 ... (33 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; language; language :name name; name; name :op1 "粤语"; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目 ... (16 more)
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 移民 :mod 粤语; 粤语; 移民 :mod 香港; 香港; 顶替-01 :mod 则; 则; and :op2 掉往-01; 掉往-01; 掉往-01 :ARG1 节目; 节目 :quant 小部分; 小部分 ... (4 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG2 电视; 电视 :mod 全国性; 改为-01 :ARG3 电视; 电视 :mod 地区性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 播放-01 :aspect habitual; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 开始-01 :temporal 秋季; 同年 :part 秋季; 同年
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city; city :name name; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; 属-02 :ARG1 company; 属-02 ... (17 more)
  you have, the gold does not: 总部 :mod 加西温哥华; 加西温哥华; 总部 :possessor 台; 台; 台 :mod 该; 该; 迁至-01 :ARG2 商场; 商场; 商场 :name name; 同属-01 :ARG1 商场; 同属-01; 同属-01 :ARG2 company; 旧址 :place street; street ... (5 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; 节目 :medium language; language; language :name name; name :op1 "普通话"; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name ... (2 more)
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :mod 另; 另; 频道 :mod 收费电视; 收费电视; 申请-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 show; show; show :name name ... (5 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: but-91 :ARG2 启-01; 启-01; 启-01 :ARG0 该台; 该台; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect process; 启-01 :mod 一直; 启-01 :aspect performance; 启-01 :polarity -
  you have, the gold does not: but-91 :ARG2 启播-00; 启播-00; 启播-00 :polarity -; 启播-00 :ARG0 台; 台; 台 :mod 该; 该; 启播-00 :temporal 一直; 启播-00 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; 申请-01 :mod 遂; 遂; and :op2 批-01; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect habitual ... (8 more)
  you have, the gold does not: consecutive; consecutive :op1 申请-01; 创办-01 :ARG1 show; show; show :name name; consecutive :op2 批-01; 批-01 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; consecutive :op3 启播-00; 启播-00; 启播-00 :ARG0 show; 启播-00 :manner 名义 ... (13 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: and :op1 country-region; country-region; country-region :name name; name; name :op1 "中国"; name :op2 "大陆"; and :op2 country-region; country-region; country-region :name name; name; name :op1 "台湾"; 播放-01 :mod 重点
  you have, the gold does not: and :op1 播放-01; 播放-01 :manner 重点; and :op2 购自-01; and; and :op1 中国大陆; 中国大陆; and :op2 台湾; 台湾
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东 ... (9 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :unit 文件; 文件; 电视剧 :mod 该; 该; 迎合-01 :ARG0 电视剧; 观众 :mod 时区; 不同-01 :ARG1 时区; 不同-01; 播放-01 :reason 配合-01; 配合-01 :ARG1 台; 台; 台 :mod 该; 该 ... (6 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :mod 亦 ... (4 more)
  you have, the gold does not: and; and :op1 购入-01; 购入-01 :ARG0 company; 购入-01 :source 海外; 购入-01 :aspect habitual; and :op2 exist-91; exist-91; exist-91 :ARG1 company; exist-91 :ARG2 节目; 节目 :mod 自制; 自制; exist-91 :purpose 满足-01; 满足-01 :ARG0 节目; 满足-01 :ARG1 条款 ... (5 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :temporal 现时; 现时; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity ... (27 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :possessor company; identity-91 :ARG1 节目; identity-91 :ARG2 show; name :op1 "《"; name :op2 "晚间"; name :op3 "新闻"; name :op4 "》"; 播放-01 :temporal h19m30; 播放-01 :frequency 每晚; 每晚; and :op2 and ... (17 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; name
  you have, the gold does not: 制作-01 :place 直播室; 商场 :part 直播室; 商场; 商场 :name name; name :op2 "时代坊"; 节目 :part 主播
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (40 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG0 company; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间 ... (34 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; language; language :name name; name :op1 "韩语"; 节目 :possessor company; name; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity; date-entity :time h10m00; range :op2 date-entity; date-entity ... (17 more)
  you have, the gold does not: 时段 :topic 节目; 节目 :mod 韩语; 韩语; 时段 :possessor company; 介乎-01 :ARG1 between; between; between :op1 h10m00; between :op2 h12m00; 介乎-01 :ARG0 时段; 时段; 时段 :topic 节目; 节目 :mod 越南语; 越南语; 介乎-01 :ARG1 between ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :neutral-affirmative 接收-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (台(s2) :same-entity 台(s3)); (不同-01(s4) :overlap 播放-01(s4)) ... (252 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设有-01(s1)); (author :full-affirmative 设有-01(s1)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (author :full-affirmative 接收-01(s3)); (company(s1) :same-entity company(s4)); (author :full-affirmative 追溯-02(s5)); (company(s4) :same-entity 历史(s5)); (创办-01(s6) :after 发放-01(s6)); (发放-01(s6) :after 启播-00(s6)); (date-entity(s6) :contained 发放-01(s6)); (author :full-affirmative 启播-00(s6)); (台(s2) :same-entity 台(s6)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 取消-01(s8)); (date-entity(s8) :contained 取消-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (date-entity(s9) :contained 申请-01(s9)); (申请-01(s9) :after 批-01(s9)); (date-entity(s9) :contained 批-01(s9)); (company(s7) :same-entity company(s9)); (document-creation-time :before 加入-01(s10)); (author :full-affirmative 加入-01(s10)); (author :full-affirmative 令-01(s10)); (document-creation-time :before 宣布-01(s11)) ... (85 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; and :op3 设-01; 设-01; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language ... (1 more)
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 时段; 节目 :mod and; and :op1 language; and :op2 language; 设有-01 :aspect state
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; and :op2 设-01; 设-01; 设-01 :ARG1 总部; 设-01 :ARG3 city; local-region :part city; province :part local-region ... (8 more)
  you have, the gold does not: 股东 :possessor 台; identity-91 :ARG2 子公司; 子公司; company :part 子公司; and :op2 设有-01; 设有-01; 设有-01 :ARG1 总部; 总部 :possessor company; 设有-01 :ARG2 city; city :place local-region; local-region :place province; 设有-01 :aspect state; and :op3 设有-01; 设有-01 ... (8 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :aspect habitual; and :op2 broadcast-program; broadcast-program; broadcast-program :name name; 播放-01 :ARG0 broadcast-program; 播放-01 :aspect habitual; identity-91 :aspect state; 接收-01 :medium or; or; or :op1 电视 ... (28 more)
  you have, the gold does not: identity-91 :mod 分别; 分别; 播放-01 :ARG1 频道; 台 :quant 1; and :op2 company; company; company :name name; 播放-01 :ARG1 company; 接收-01 :medium and; and; and :op1 有线电视; 有线电视; and :op2 宽带电视; 宽带电视 ... (17 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 播放-01 :ARG0 频道; 播放-01 :medium 讯号; 播放-01 :aspect habitual; and :op3 设-01; 设-01 ... (15 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 频道 :possessor company; 不同-01 :ARG1 频道; 频道 :possessor company; have-rel-role-91 :ARG1 company; have-rel-role-91; have-rel-role-91 :ARG2 company; have-rel-role-91 :ARG3 姊妹台; 播放-01 :ARG1 频道; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号; 播放-01 :aspect state; and :op3 设有-01 ... (8 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 牌照 :mod 电视; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC" ... (10 more)
  you have, the gold does not: consecutive; consecutive :op1 创办-01; consecutive :op2 发放-01; name :op4 "（"; name :op5 "CRTC"; name :op6 "）"; 牌照 :topic 电视; 发放-01 :ARG2 台; 发放-01 :temporal date-entity; consecutive :op3 启播-00; 启播-00; 启播-00 :ARG0 台; 启播-00 :mod 并; 并 ... (3 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op3 设-01; 设-01; 设-01 :ARG1 总部; 设-01 :ARG3 road; name :op1 "甘比街" ... (2 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :topic 广播-01; 范围 :possessor company; 社群 :mod 族裔; 服务-01 :medium and; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 总部; 设有-01 :ARG2 road; name :op1 "市甘比街"; 设有-01 :aspect state
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 允许-01 :mod 并; 并; 来自-01 :ARG1 收费; 收费; 收费 :source 户; 户; 户 :mod 定义; 定义
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; but-91 :ARG2 批-01; 批-01; 批-01 :ARG0 当局; 批-01 :ARG1 予-01; 予-01; 予-01 :ARG0 当局; 予-01 :ARG1 牌照; 予-01 :ARG2 company ... (14 more)
  you have, the gold does not: 牌照 :topic 电视; 电视 :mod 中文; 电视 :mod 收费; 收费; but-91 :ARG2 批予-00; 批予-00; 批予-00 :ARG0 当局; 批予-00 :ARG1 牌照; 批予-00 :ARG2 company; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 company; company ... (4 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 加入-02; 加入-02; 加入-02 :ARG0 当局; 加入-02 :ARG1 条款; 条款; 加入-02 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视; 电视 :medium language; language ... (102 more)
  you have, the gold does not: empty
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :mod 旗下; 旗下; 收购-01 :aspect process
  you have, the gold does not: 斥资-01 :ARG0 and; 收购-01 :ARG0 and; 收购-01 :quote 宣布-01; 斥资-01 :quote 宣布-01; 收购-01 :ARG0 and; monetary-quantity :unit 元; 元; 收购-01 :mod 并; 并; 收购-01 :quote 宣布-01; 收购-01 :aspect performance; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; and :op2 改组-01; 改组-01; 改组-01 :ARG0 台; 改组-01 :temporal 随后; 改组-01 :mod 亦; 改组-01 :aspect performance; and :op3 改组-01; 改组-01; 改组-01 :ARG1 牌照; 属-02 :ARG0 牌照; 属-02 :ARG1 company; 属-02 :mod 原; 属-02 :aspect state ... (11 more)
  you have, the gold does not: consecutive; consecutive :op1 批准-01; consecutive :op2 进行-01; 进行-01; 进行-01 :ARG0 台; 进行-01 :ARG1 and; and :op1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 属-02 :ARG1 牌照; 属-02 :ARG0 company; 属-02 :temporal 原; 改为-01 :ARG2 company; 改为-01 :aspect performance ... (13 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 广播-01 :aspect habitual; 限于-02 :aspect state; 改组-01 :aspect performance; 服务-01 :medium 语言; 服务-01 :aspect habitual; company; 播放-01 :aspect habitual; 开始-01 :aspect state; and :op4 but-91 ... (3 more)
  you have, the gold does not: but-91 :ARG1 and; 继续-01 :ARG1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 以内; 限于-01 :purpose 广播-01; 语言 :mod 服务-01; 开始-01 :mod 并; 并; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; 售-01 :ARG2 company; 售-01 :aspect process; 计划-01 :aspect endeavor; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中 ... (1 more)
  you have, the gold does not: 计划-01 :ARG1 售予-00; 售予-00; 售予-00 :ARG0 company; 售予-00 :ARG1 company; 售予-00 :ARG2 company; name :op3 "集团"; 售予-00 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG2 发展-01; 发展-01; 发展-01 :ARG1 company; name :op2 "时代"; 售予-00 :aspect performance ... (1 more)
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 转型-01 :end-state 频道; 转型-01 :aspect process; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 电视; 加入-02 :aspect process ... (1 more)
  you have, the gold does not: and :op1 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG1 thing; 转型-03 :ARG3 电视台; 转型-03 :ARG2 频道; 转型-03 :aspect performance; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言; 加入-02 :mod 并; 并; 加入-02 :aspect performance; 计划-01 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process; 无意-01 :aspect state; 表示-01 :place 听证会; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; 告吹-01 :aspect performance; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :quote 表示-01; 表示-01 :place 上; 上; 上 :op1 听证会; 听证会 :mod government-organization; 表示-01 :mod 并 ... (1 more)
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01 :ARG1 company; 改革-01 :mod 再度; 改革-01 :aspect performance; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :mod 全; 频道 :medium language; 转型-01 :aspect performance; 转移-01 :ARG2 移民; 移民 :mod country-region ... (40 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革-01; 改革-01 :ARG0 company; 进行-01 :mod 再度; 进行-01 :aspect performance; and :op2 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG2 频道; 频道 :mod 普通话; 普通话; 普通话 :mod 全 ... (24 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 电视; 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; name :op2 "亚洲"; name :op3 "电视"; 调往-01 :ARG2 company; company; company :name name ... (6 more)
  you have, the gold does not: 市场 :topic 电视; 市场 :possessor 移民; 移民 :mod country-region; country-region; country-region :name name; 移民 :mod language; 顶替-01 :mod 则; 则; and :op2 掉-01; 掉-01; 掉-01 :ARG1 节目; name :op1 "亚洲"; name :op2 "电视"; company :place country-region ... (5 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 改为-01 :aspect process; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG0 company; 电视 :mod 地区性; 改为-01 :ARG2 电视; 电视 :mod 全国性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and; and :op1 批-01; 批-01 :ARG1 申请; 申请; and :op2 开始-01; 播放-01 :aspect habitual; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: consecutive; consecutive :op1 批-01; 批-01 :ARG1 申请-01; 申请-01; consecutive :op2 开始-01; 开始-01 :temporal 秋季; 同年 :part 秋季; 同年
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: and; and :op1 迁至-01; 迁至-01; 迁至-01 :ARG1 总部; 总部; 总部 :place city; city; city :name name; name; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name ... (59 more)
  you have, the gold does not: empty
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 另一条; 另一条; 节目 :medium language; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :mod 另; 另; 频道 :quant 1; 频道 :unit 条; 条; 申请-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 company; company; company :name name ... (4 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; but-91 :ARG2 启-01; 启-01; 启-01 :ARG0 该台; 该台; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect process; 启-01 :mod 一直; 启-01 :aspect performance; 启-01 :polarity -
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; but-91 :ARG2 启播-00; 启播-00; 启播-00 :polarity -; 启播-00 :ARG0 台; 台; 台 :mod 该; 该; 启播-00 :mod 一直; 启播-00 :aspect performance
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; and :op2 批-01; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect habitual; 启-01 :temporal date-entity; 启-01 :mod 名义 ... (6 more)
  you have, the gold does not: consecutive; consecutive :op1 申请-01; 创办-01 :ARG1 company; company; company :name name; consecutive :op2 批-01; 批-01 :ARG1 申请-01; 申请-01; 批-01 :mod 并; 并; consecutive :op3 启播-00; 启播-00; 启播-00 :ARG0 company; company ... (13 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: and :op2 country-region; country-region; country-region :name name; 购自-01 :aspect performance; 播放-01 :mod 重点
  you have, the gold does not: and :op2 country; country; country :name name; 播放-01 :manner 重点
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东 ... (9 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-02; 配合-02; 配合-02 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸 ... (7 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 定下-01 :aspect performance; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 购入-01 :ARG0 company; 购入-01 :source 海外; 购入-01 :aspect habitual; 满足-01 :ARG0 company; 制作-01 :mod 本地; 自制-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; date-entity; date-entity :time h19m30; 节目 :duration 长度; 节目; identity-91 :temporal 工作日; identity-91 :temporal 周末; and :op1 date-entity; date-entity; date-entity :time h23m30; h23m30 ... (10 more)
  you have, the gold does not: 播放-01 :temporal h19m30; 播放-01 :frequency 每晚; 每晚; 长度 :possessor 节目; 长度 :temporal 工作日; 长度; 长度 :possessor 节目; 长度 :temporal 周末; identity-91 :mod 则; 则; 回放-00 :mod 并; 并; 回放-00 :temporal 当晚; 当晚 ... (8 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: and :op1 引入-01; 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻 ... (75 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 引入-01; 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 引入-01 :aspect habitual; and :op3 播出-01; 播出-01 ... (54 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity; date-entity :time h10m00; range :op2 date-entity; date-entity; date-entity :time h12m00; and :op2 介乎-01; 介乎-01 :ARG0 节目; 节目 :medium language ... (9 more)
  you have, the gold does not: 时段 :mod 节目; 节目 :mod language; 时段 :possessor company; 介乎-01 :ARG1 and; and; and :op1 h10m00; and :op2 h12m00; and :op2 播放-01; 节目 :mod language; 播放-01 :mod 则; 则; 播放-01 :temporal 时段; 时段; 介乎-01 :ARG0 时段 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (author :full-negative 设-01(s4)) ... (229 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设有-01(s1)); (author :full-affirmative 设有-01(s1)); (document-creation-time :overlap 设有-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设有-01(s4)); (author :full-negative 设有-01(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 发放-01(s6)); (创办-01(s6) :after 发放-01(s6)); (发放-01(s6) :after 启播-00(s6)); (author :full-affirmative 启播-00(s6)); (document-creation-time :overlap 限于-01(s7)); (document-creation-time :overlap 服务-01(s7)); (document-creation-time :overlap 设有-01(s7)); (author :full-affirmative 设有-01(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 来自-01(s8)); (document-creation-time :before 取消-01(s8)); (document-creation-time :before date-entity(s9)); (date-entity(s9) :overlap 批予-00(s9)) ... (100 more)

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
