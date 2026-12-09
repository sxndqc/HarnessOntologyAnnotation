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

## Edits so far (most recent last)

- applied modify: Gold docs 5 and 6 used this for every office title
- applied add: Gold used country in every sentence of doc 6; both runs used government-organization
- applied modify: Gold used :cause three times for 因, 受…影响而 and 因为; the guidelines map causal relations to :cause
- applied add: Gold doc 7 s1 and s3 (随着) and doc 6 s3 and s4 (情况 下)
- applied add: Gold doc 7 s2, s5 and s6
- applied add: Gold doc 7 s8, s9 and s12 made 要求 the predicate; run 1 used 强制-01
- applied add: Gold docs 6 and 7 marked these habitual; the runs used performance or state
- applied modify: In three docs the gold attached every event to author; both runs used speaker and event conceivers
- applied modify: Gold doc 6 s13 used have-example-91; the runs wrote implicit-argument or :example-of
- applied add: Both runs used ARG0 for 发生, 罹难 and 受伤 and guessed other senses in docs 5, 6 and 7
- applied add: Gold doc 5 s2, s7 and s8
- applied modify: Gold doc 8 gave 难以/无法 full-negative, and docs 8 and 9 gave 可能/似乎 neutral-affirmative; the runs followed the old note
- applied modify: Both runs put :quote and speaker conceivers everywhere in news docs 8 and 9; the gold did not
- applied modify: Gold doc 9 used military in every sentence and doc 8 used organization for 天文台
- applied modify: Gold doc 8 typed 香港 as city in every sentence
- applied add: Both runs wrote but-91 for a trailing 尽管 clause
- applied add: Both runs missed each of these in docs 8 and 9
- applied modify: Both runs again wrote :reason for 受…影响 in doc 8 s2
- applied add: Run 1 nested :temporal nodes; gold doc 8 used date-entity with weekday, dayperiod and time
- applied modify: Run 1 wrote :temporal 首次 in doc 8 s6

The practice material is given to you in 11 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

## Practice document 10 (zh-t0018)

The document, one sentence per line: the sentence number, a tab, its words.

1	世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的 3 次 无人机 空袭 事件 ， 当时 该 车队 正在 加沙 地带 中部 城市 代尔拜莱赫 提供 人道 粮食 援助 。
2	这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。
3	事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 人道 援助者 进行 袭击 ” 的 行为 是 不可 饶恕 的 ， 世界 各国 领袖 表示 震惊 并 谴责 空袭 事件 。
4	虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意外 ” 。
5	2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆发 。
6	此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。
7	至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 有 173 名 工作 人员 在 行动 中 身亡 。
8	事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援 物资 能够 不受 任何 阻碍 地 进入 加沙 ， 保证 加沙 地带 的 基本 生活 所需 水电 供应 ， 并 展开 人道主义 救援 。
9	临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”
10	据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。
11	世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲突 影响 的 灾民 和 难民 提供 食品 援助 。
12	事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工作 人员 的 安全 。
13	空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。
14	尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 救援 粮食 的 仓库 。
15	在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆 车 上 逃跑 并 用 无线电 向 上级 呼救 。
16	第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。
17	幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7 名 人道 工作者 全员 身亡 。
18	整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。
19	根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在 仓库 中 ， 而 世界 中央 厨房 的 车队 则 按照 事先 获得 以军 批准 的 路线 离开 仓库 ， 但 负责 确保 世界 中央 厨房 车队 行驶 路线 安全 的 部门 “为了确保交通路线安全”， 还是 向 无人机 操作员 下达 了 攻击 命令 。
20	世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （ deconflicted zone ） ” 对 车队 发动 了 袭击 。
21	调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北纬 31.4118 ° 东经 34.3231 ° [ 坐标 1 ] ， 第二次 是 北纬 31.4168 ° 东经 34.3290 ° [ 坐标 2 ] ， 而 第三次 是 北纬 31.4005 ° 东经 34.3115 ° [ 坐标 3 ] 。
22	第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。
23	根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ accessible road for humanitarian aid ） ” ， 第 三次 遇袭 地点 则 在 这条 公路 的 旁边 。
24	世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 ， 但 最终 全员 不治 身亡 。
25	遗体 被 运 至 加沙 南部 的 医院 。
26	4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。
27	遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大 双重 国籍 ， 另外 3 人 来自 英国 ， 其中 两名 遇难 的 英国 人 道工作者 曾 在 英国 皇家 海军 陆战队 服役 。
28	澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们 要求 展开 独立 调查 并 要求 美国 停止 为 以色列 提供 武器 。
29	世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 加沙 运送 救援 粮食 的 货船 船队 于 4 月 3 日 折返回 塞浦路斯 ， 该 船队 运载 的 约 240 公吨 粮食 即是 援助 粮 中 的 第二 批 ， 而 第一 批次 的 100 公吨 即是 本次 空袭 事件 前 经 加沙 北部 港口 卸下 的 那 一 批 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1b / and
    :op1 (s1z / 指-01
        :ARG1 (s1a / 案
            :ARG1-of (s1y / 遇袭-00
                :ARG0 (s1c / 车队
                    :possessor (s1o / organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :place (s1g / local-region
                    :name (s1n2 / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1e / 事件
            :ARG1-of (s1j / 进行-01
                :ARG0 (s1f / armed-organization
                    :name (s1n3 / name :op1 "以色列" :op2 "国防军"))
                :ARG1 (s1k / 空袭
                    :quant 3
                    :unit (s1u / 次)
                    :instrument (s1w2 / 无人机))
                :affectee s1c
                :mod (s1m / 连续)
                :temporal (s1d / date-entity
                    :year 2024
                    :month 4
                    :day 1
                    :dayperiod (s1w / 晚))
                :aspect performance))
        :aspect state)
    :op2 (s1v / 提供-01
        :ARG0 s1c
        :ARG1 (s1x / 援助
            :mod (s1h / 人道)
            :topic (s1l / 粮食))
        :place (s1ci / city
            :name (s1n4 / name :op1 "代尔拜莱赫")
            :place (s1mi / 中部
                :part-of (s1g2 / local-region
                    :name (s1n5 / name :op1 "加沙" :op2 "地带"))))
        :temporal (s1t / 当时)
        :aspect process))

# ::snt 2
# sentence level graph:
(s2z / 致使-01
    :ARG0 (s2a / 袭击
        :mod (s2d / 这))
    :ARG1 (s2g / 者
        :ARG0-of (s2w / 工作-01)
        :mod (s2h / 人道)
        :quant 7
        :unit (s2u / 名)
        :possessor (s2c / 车队))
    :ARG2 (s2s / 身亡-01
        :ARG0 s2g
        :mod (s2q / 全员)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / consecutive
    :op1 (s3x / 宣布-01
        :ARG0 (s3o / organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3h / 暂停-01
            :ARG0 s3o
            :ARG1 (s3j / 行动
                :mod (s3m / 援助
                    :mod (s3r / 人道))
                :possessor s3o
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3t / 后
            :op1 (s3f / 发生-01
                :ARG0 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3p / 指出-01
        :ARG0 s3o
        :ARG1 (s3k / 饶恕-01
            :polarity -
            :ARG1 (s3b2 / 行为
                :mod (s3u / and
                    :op1 (s3w / 作为-01
                        :ARG1 (s3l / 粮食)
                        :ARG2 (s3d / 武器
                            :mod (s3z2 / 战争))
                        :quote s3p
                        :aspect performance)
                    :op2 (s3v / 袭击-01
                        :ARG1 (s3y / 者
                            :ARG0-of (s3y2 / 援助-01)
                            :mod (s3q2 / 人道))
                        :quote s3p
                        :aspect performance)))
            :quote s3p
            :aspect state)
        :aspect performance)
    :op3 (s3b / 表示-01
        :ARG0 (s3c / 领袖
            :mod (s3i / 国
                :mod (s3i2 / 各))
            :place (s3s / 世界))
        :ARG1 (s3z / 震惊-01
            :ARG1 s3c
            :quote s3b
            :aspect state)
        :aspect performance)
    :op4 (s3q / 谴责-01
        :ARG0 s3c
        :ARG1 (s3e2 / 事件
            :ARG1-of (s3i3 / identity-91
                :ARG2 (s3a2 / 空袭)))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4n / consecutive
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country
                :name (s4n1 / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 (s4f / 以方)
        :ARG1 (s4y / identity-91
            :ARG1 (s4a / 空袭
                :mod (s4z / 这次))
            :ARG2 (s4e / 意外
                :mod (s4u / 不幸)
                :ARG1-of (s4g / 导致-01
                    :ARG0 (s4m / 以为-01
                        :ARG0 s4f
                        :ARG1 (s4h / 混入-01
                            :ARG0 (s4x / 成员
                                :mod (s4w / 武装)
                                :possessor (s4p / armed-organization
                                    :name (s4n2 / name :op1 "哈马斯")))
                            :ARG1 (s4v / 车队)
                            :aspect performance)
                        :manner (s4o / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5b / and
        :op1 (s5r / 反击-01
            :ARG0 (s5i / 方面
                :mod (s5c / country
                    :name (s5n3 / name :op1 "以色列")))
            :ARG1 s5e
            :temporal (s5s / 随即)
            :aspect performance)
        :op2 (s5w / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5z / 爆发-01
        :ARG1 (s5x / war
            :name (s5n4 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6h / have-reason-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6g / local-region
            :name (s6n / name :op1 "加沙" :op2 "地带"))
        :ARG1 (s6e / 饥荒
            :mod (s6d / 大)
            :mod (s6r / 人为))
        :mod (s6z / 正)
        :temporal (s6t / 此后)
        :aspect process)
    :ARG2 (s6a / and
        :op1 (s6f / 封锁-01
            :ARG0 (s6i / country
                :name (s6n2 / name :op1 "以色列"))
            :ARG1 s6g
            :aspect process)
        :op2 (s6k / 等)))

# ::snt 7
# sentence level graph:
(s7y / 身亡-01
    :ARG0 (s7r / 人员
        :quant 173
        :unit (s7u / 名)
        :ARG0-of (s7w / 工作-01)
        :part-of (s7o / organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG0-of (s7p / 提供-01
                :ARG1 (s7a / 援助
                    :mod (s7h / 人道主义))
                :ARG2 (s7c / 平民
                    :mod (s7g / local-region
                        :name (s7n2 / name :op1 "加沙")))
                :aspect process)))
    :mod (s7i / 已)
    :place (s7z / 中
        :op1 (s7x / 行动))
    :temporal (s7t / 至
        :op1 (s7d / date-entity
            :year 2024
            :month 4
            :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 通过-01
    :ARG0 (s8f / 官
        :mod (s8m / 法官)
        :ARG0-of (s8c / 参与-01
            :ARG1 (s8s / 审理-01
                :ARG1 (s8q / 诉-01
                    :ARG0 (s8n / country
                        :name (s8n1 / name :op1 "南非"))
                    :ARG1 (s8i / country
                        :name (s8n2 / name :op1 "以色列"))
                    :ARG2 (s8x / 犯下-01
                        :ARG0 s8i
                        :ARG1 (s8z / 罪
                            :mod (s8k / 灭绝)
                            :mod (s8k2 / 种族))
                        :aspect performance))
                :aspect process)
            :aspect process)
        :part-of (s8o / organization
            :name (s8n3 / name :op1 "联合国" :op2 "国际法院")))
    :ARG1 (s8e / 裁决
        :mod (s8l / 临时)
        :ARG0-of (s8r / 要求-02
            :ARG0 s8f
            :ARG1 s8i
            :ARG2 (s8a / and
                :op1 (s8b / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8j / 进入-01
                        :ARG0 (s8w / 物资
                            :mod (s8w2 / 救援))
                        :ARG1 (s8g / local-region
                            :name (s8n4 / name :op1 "加沙"))
                        :manner (s8v / 受-01
                            :polarity -
                            :ARG1 s8w
                            :ARG2 (s8h / 阻碍
                                :quant (s8y / 任何))
                            :aspect state)
                        :aspect performance)
                    :aspect state)
                :op2 (s8b2 / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8d / 供应-01
                        :ARG1 (s8p / 所需
                            :mod (s8p2 / 基本)
                            :mod (s8p3 / 生活)
                            :topic (s8u / and
                                :op1 (s8u1 / 水)
                                :op2 (s8u2 / 电)))
                        :ARG2 (s8g2 / local-region
                            :name (s8n5 / name :op1 "加沙" :op2 "地带"))
                        :aspect state)
                    :aspect state)
                :op3 (s8b3 / 展开-01
                    :ARG0 s8i
                    :ARG1 (s8j2 / 救援
                        :mod (s8j3 / 人道主义))
                    :aspect performance))
            :aspect state))
    :mod (s8y2 / 一致)
    :temporal (s8d2 / 前
        :op1 (s8s2 / 事发)
        :duration (s8q2 / temporal-quantity
            :quant 3
            :unit (s8u3 / 天)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9r / 裁决
        :mod (s9l / 临时))
    :ARG2 (s9z / 中
        :op1 s9r)
    :ARG1 (s9a / and-but
        :op1 (s9i / identity-91
            :polarity -
            :ARG1 (s9g / local-region
                :name (s9n / name :op1 "加沙"))
            :ARG2 (s9c / 危机
                :topic (s9m / 面临-01
                    :ARG0 s9g
                    :ARG1 (s9e / 大饥荒)
                    :mod (s9h / 正)
                    :aspect process))
            :quote s9w
            :aspect state)
        :op2 (s9f / 发生-01
            :ARG0 (s9e2 / 大饥荒)
            :ARG1 s9g
            :mod (s9y / 正在)
            :quote s9w
            :aspect process))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10d / 死亡-01
        :ARG1 (s10r / 人
            :quant 31)
        :place (s10g / local-region
            :name (s10n / name :op1 "加沙"))
        :mod (s10i / 已经)
        :reason (s10o / or
            :op1 (s10m / 营养不良)
            :op2 (s10t / 脱水))
        :source (s10b / 报告-01
            :ARG0 (s10c / 观察员
                :mod (s10u / organization
                    :name (s10n2 / name :op1 "联合国"))))
        :aspect performance)
    :op2 (s10z / identity-91
        :ARG1 (s10q / 人
            :quant 27
            :ARG1-of (s10x / include-91
                :ARG2 s10r))
        :ARG2 (s10k / 儿童)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11g / 组织
            :mod (s11h / 人道主义)
            :ARG1-of (s11z / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11n2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11i2 / identity-91
                        :ARG2 (s11b / and
                            :op1 (s11c / 厨师
                                :mod (s11w / 著名))
                            :op2 (s11d / 老板
                                :mod (s11r / 餐馆)))))
                :aspect performance))
        :aspect state)
    :op2 (s11l / 致力-01
        :ARG0 s11o
        :ARG1 (s11t / 提供-01
            :ARG0 s11o
            :ARG1 (s11y / 援助
                :mod (s11f / 食品))
            :ARG2 (s11u / and
                :op1 (s11m / 灾民)
                :op2 (s11m2 / 难民)
                :place (s11e / 各地
                    :mod (s11s / 世界))
                :ARG1-of (s11v / 影响-01
                    :ARG0 (s11x / or
                        :op1 (s11x1 / 灾害
                            :mod (s11x3 / 自然))
                        :op2 (s11x2 / 冲突
                            :mod (s11x4 / 武装)))
                    :aspect state))
            :aspect process)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 手
            :ARG0-of (s12s2 / 狙击-01)
            :possessor (s12f / armed-organization
                :name (s12n / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12q / 汽车
            :possessor (s12o / organization
                :name (s12n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12z / 曾)
        :temporal (s12t / 前
            :op1 (s12e / 事发)
            :duration (s12d / temporal-quantity
                :quant 2
                :unit (s12u / 天)))
        :aspect performance)
    :op2 (s12a / and
        :op1 (s12i / 投诉-01
            :ARG0 (s12o2 / organization
                :name (s12n3 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG2 (s12y / country
                :name (s12n4 / name :op1 "以色列"))
            :temporal (s12l / 立刻)
            :aspect performance)
        :op2 (s12r / 要求-02
            :ARG0 s12o2
            :ARG1 s12y
            :ARG2 (s12b / 保障-01
                :ARG1 (s12m / 安全
                    :possessor (s12p / 人员
                        :mod (s12w / 工作)
                        :mod (s12h / 人道)))
                :aspect state)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13o / organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13l / 粮食
        :quant (s13a / 左右
            :op1 100)
        :unit (s13u / 公吨)
        :purpose (s13j / 救援
            :mod (s13h / 人道主义)))
    :source (s13c / 货船
        :place (s13p / 港口
            :place (s13b / 北部
                :part-of (s13g / local-region
                    :name (s13n2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13t / 前
        :op1 (s13f / 发生-01
            :ARG0 (s13k / 空袭)
            :aspect performance)
        :duration (s13d / temporal-quantity
            :quant 1
            :unit (s13u2 / 小时)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14g / 组织
            :mod (s14m / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14w2 / 救援))
            :aspect process))
    :ARG1 (s14c / 仓库
        :place (s14d / city
            :name (s14n / name :op1 "代尔拜莱赫"))
        :purpose (s14z / 存放-01
            :ARG1 (s14l / 粮食
                :mod (s14l2 / 救援))
            :aspect state))
    :manner (s14x / 下
        :op1 (s14v / 车队
            :quant 1
            :unit (s14u2 / 个)
            :ARG1-of (s14a / 组成-01
                :ARG0 (s14i / 汽车
                    :quant 3
                    :unit (s14u3 / 辆))
                :aspect state)
            :ARG0-of (s14b / 护送-01
                :ARG1 s14h
                :aspect process)))
    :temporal (s14t / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15h / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15d2 / 小型)
            :mod (s15d3 / 精确)
            :mod (s15d4 / 制导)
            :possessor (s15w / 无人机
                :possessor (s15y / armed-organization
                    :name (s15n / name :op1 "以军"))))
        :ARG1 (s15c / 汽车
            :ord (s15o / ordinal-entity :value 1)
            :unit (s15u / 辆))
        :mod (s15m / 首先)
        :temporal (s15t / 后
            :op1 (s15e / and
                :op1 (s15u1 / 卸下-01
                    :ARG0 (s15v / 车队)
                    :ARG1 (s15l / 粮食)
                    :aspect performance)
                :op2 (s15l2 / 离开-01
                    :ARG0 s15v
                    :ARG1 (s15k / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15b / and
        :op1 (s15v2 / 移动-01
            :ARG0 (s15r / 人员
                :ARG0-of (s15s / 存活-01))
            :place (s15z / 上
                :op1 (s15c2 / 车
                    :ord (s15o2 / ordinal-entity :value 2)
                    :unit (s15u2 / 辆)))
            :aspect performance)
        :op2 (s15t2 / 逃跑-01
            :ARG0 s15r
            :aspect performance)
        :op3 (s15c3 / 呼救-01
            :ARG0 s15r
            :ARG1 (s15g / 上级)
            :instrument (s15x / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / 命中-01
        :ARG0 (s16d2 / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2)
            :unit (s16u / 辆))
        :mod (s16m / 也)
        :temporal (s16t / 后
            :op1 (s16d / 行驶-01
                :ARG0 s16c
                :duration (s16s / 秒钟
                    :quant (s16q / 数十))
                :aspect performance))
        :aspect performance)
    :op2 (s16i / identity-91
        :ARG1 (s16j / 距离
            :topic (s16p / 位置
                :ARG1-of (s16k / 击毁-01
                    :ARG1 (s16c2 / 汽车
                        :ord (s16o2 / ordinal-entity :value 1)
                        :unit (s16u2 / 辆))
                    :aspect performance)))
        :ARG2 (s16r / distance-quantity
            :quant (s16b / 左右
                :op1 900)
            :unit (s16u3 / 米)
            :mod (s16z / 仅))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17n / consecutive
        :op1 (s17m / 移动-01
            :ARG0 (s17z / 者
                :ARG0-of (s17y / 幸存-01))
            :place (s17q / 上
                :op1 (s17c / 汽车
                    :ord (s17o / ordinal-entity :value 3)
                    :unit (s17u / 辆)))
            :aspect performance)
        :op2 (s17k / 继续-01
            :ARG0 s17z
            :ARG1 (s17e / 逃命-01
                :ARG0 s17z
                :aspect process)
            :aspect process))
    :ARG2 (s17n2 / consecutive
        :op1 (s17a / 袭击-01
            :ARG0 (s17w / 无人机)
            :ARG1 (s17v / 车队)
            :ord (s17o2 / ordinal-entity :value 3)
            :temporal (s17t / 后
                :op1 (s17d / 驶离-01
                    :ARG1 s17v
                    :ARG2 (s17p / 地点
                        :ARG1-of (s17r / 袭击-01
                            :ARG1 (s17c2 / 车
                                :ord (s17o3 / ordinal-entity :value 2)
                                :unit (s17u2 / 辆))
                            :aspect performance))
                    :extent (s17x / distance-quantity
                        :quant (s17l / 左右
                            :op1 1.6)
                        :unit (s17u3 / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17s / 身亡-01
            :ARG0 (s17g / 者
                :ARG0-of (s17g2 / 工作-01)
                :mod (s17h / 人道)
                :quant 7
                :unit (s17u4 / 名)
                :possessor (s17v2 / 车队))
            :mod (s17f / 全员)
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 达-01
        :ARG0 (s18j / 距离
            :mod (s18z / 整个)
            :topic (s18e / 逃离-01
                :ARG1 (s18f / 追杀-01
                    :aspect process)
                :aspect process))
        :ARG1 (s18r / distance-quantity
            :quant 2.43
            :unit (s18u / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18c / 车
            :mod (s18m / 每)
            :quant 1
            :unit (s18u2 / 辆)
            :mod (s18g / 几乎))
        :manner (s18p / 精确)
        :mod (s18t / 都)
        :temporal (s18z2 / 中
            :op1 (s18q / 过程))
        :aspect performance)
    :op3 (s18h2 / 命中-01
        :ARG1 (s18c2 / 车
            :ord (s18o / ordinal-entity :value 2)
            :unit (s18u3 / 辆))
        :mod (s18k / 更)
        :manner (s18i / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19t / 得到-01
        :ARG0 (s19p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s19i / 情报
            :ARG0-of (s19c / 称-01
                :ARG1 (s19a / and
                    :op1 (s19f / 发现-01
                        :ARG1 (s19h / 混入-01
                            :ARG0 (s19m / 人员
                                :quant 1
                                :unit (s19u / 名)
                                :mod (s19w / 武装)
                                :ARG0-of (s19y / 持有-01
                                    :ARG1 (s19q / 枪械)
                                    :aspect state))
                            :ARG1 (s19h2 / 货车
                                :mod (s19g / 该))
                            :quote s19c
                            :aspect state)
                        :temporal (s19d / 当时)
                        :quote s19c
                        :aspect performance)
                    :op2 (s19s / 停留-01
                        :ARG0 (s19e / and
                            :op1 s19m
                            :op2 s19h2)
                        :ARG1 (s19z / 中
                            :op1 (s19k / 仓库))
                        :quote s19c
                        :aspect state)
                    :op3 (s19l / 离开-01
                        :ARG0 (s19v / 车队
                            :possessor (s19o / organization
                                :name (s19n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                        :ARG1 s19k
                        :manner (s19r / 路线
                            :ARG1-of (s19x2 / 批准-01
                                :ARG0 (s19j / armed-organization
                                    :name (s19n2 / name :op1 "以军"))
                                :temporal (s19x3 / 事先)
                                :aspect performance))
                        :mod (s19z2 / 则)
                        :quote s19c
                        :aspect performance)))
            :source (s19s2 / 说法
                :possessor s19j))
        :aspect performance)
    :ARG2 (s19x / 下达-01
        :ARG0 (s19d2 / 部门
            :ARG0-of (s19f2 / 负责-01
                :ARG1 (s19q2 / 确保-01
                    :ARG0 s19d2
                    :ARG1 (s19a2 / 安全
                        :possessor (s19r2 / 路线
                            :mod (s19x4 / 行驶)
                            :possessor (s19v2 / 车队)))
                    :aspect state)
                :aspect state)
            :purpose (s19u2 / 确保-01
                :ARG1 (s19a3 / 安全
                    :topic (s19r3 / 路线
                        :mod (s19t2 / 交通)))
                :aspect state))
        :ARG1 (s19o2 / 命令
            :mod (s19a4 / 攻击))
        :ARG2 (s19o3 / 员
            :ARG0-of (s19o4 / 操作-01
                :ARG1 (s19w2 / 无人机)
                :aspect habitual))
        :mod (s19h3 / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20f / 发动-01
        :ARG0 (s20j / armed-organization
            :name (s20n2 / name :op1 "以军"))
        :ARG1 (s20a / 袭击
            :ARG1 (s20v / 车队))
        :place (s20d / 地带
            :mod (s20d2 / 去冲突)
            :ARG1-of (s20k / 控制-01
                :ARG0 (s20p / person
                    :refer-person 3rd
                    :refer-number plural)
                :quote s20z
                :aspect state))
        :mod (s20h / 还是)
        :concession (s20y / 印-01
            :ARG1 (s20b / 标志
                :possessor (s20t / 团体
                    :mod (s20g / 该)))
            :place (s20c / and
                :op1 (s20c1 / 车顶)
                :op2 (s20c2 / 侧面)
                :part-of (s20q / 汽车
                    :part-of s20v))
            :manner (s20m / 清楚)
            :quote s20z
            :aspect state)
        :quote s20z
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / and
        :op1 (s21j / 进行-01
            :ARG0 (s21o / organization
                :name (s21n / name :op1 "啤令猫")
                :ARG1-of (s21i2 / identity-91
                    :ARG2 (s21g / 组织
                        :mod (s21d / 调查)
                        :mod (s21d2 / 报导))))
            :ARG1 (s21f / 分析
                :mod (s21y / 影像))
            :aspect performance)
        :op2 (s21r / 报导-01
            :ARG0 s21o
            :ARG1 (s21h / 具有-01
                :ARG0 (s21k / 空袭
                    :mod (s21k2 / 这次))
                :ARG1 (s21t / 特征
                    :possessor (s21k3 / 空袭
                        :mod (s21p / 精准)
                        :possessor (s21c / country
                            :name (s21n2 / name :op1 "以色列"))))
                :quote s21r
                :aspect state)
            :aspect performance))
    :op2 (s21i / identity-91
        :ARG1 (s21x / 坐标
            :mod (s21q / 全球定位)
            :possessor (s21k4 / 空袭
                :ord (s21o2 / ordinal-entity :value 1)))
        :ARG2 (s21e / and
            :op1 (s21e1 / 北纬
                :quant 31.4118
                :unit (s21u / °))
            :op2 (s21e2 / 东经
                :quant 34.3231
                :unit (s21u2 / °)))
        :aspect state)
    :op3 (s21i3 / identity-91
        :ARG1 (s21x2 / 坐标
            :possessor (s21k5 / 空袭
                :ord (s21o3 / ordinal-entity :value 2)))
        :ARG2 (s21e3 / and
            :op1 (s21e4 / 北纬
                :quant 31.4168
                :unit (s21u3 / °))
            :op2 (s21e5 / 东经
                :quant 34.3290
                :unit (s21u4 / °)))
        :aspect state)
    :op4 (s21i4 / identity-91
        :ARG1 (s21x3 / 坐标
            :possessor (s21k6 / 空袭
                :ord (s21o4 / ordinal-entity :value 3)))
        :ARG2 (s21e6 / and
            :op1 (s21e7 / 北纬
                :quant 31.4005
                :unit (s21u5 / °))
            :op2 (s21e8 / 东经
                :quant 34.3115
                :unit (s21u6 / °)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-01
        :ARG0 (s22b / and
            :op1 (s22p / 位置
                :place-of (s22f / 发生-01
                    :ARG0 (s22k / 空袭
                        :ord (s22o / ordinal-entity :value 2))
                    :aspect performance))
            :op2 (s22k2 / 空袭
                :ord (s22o2 / ordinal-entity :value 1)))
        :ARG1 (s22r / distance-quantity
            :quant 800
            :unit (s22u / 米))
        :aspect state)
    :op2 (s22x2 / 相隔-01
        :ARG0 (s22c / and
            :op1 (s22k3 / 空袭
                :ord (s22o3 / ordinal-entity :value 3))
            :op2 (s22p2 / 位置
                :possessor (s22k4 / 空袭
                    :ord (s22o4 / ordinal-entity :value 2))))
        :ARG1 (s22r2 / distance-quantity
            :quant 1.6
            :unit (s22u2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23d / 指定-01
        :ARG0 (s23i / country
            :name (s23n / name :op1 "以色列"))
        :ARG1 (s23r / 道路
            :possessor (s23p / 地点
                :ARG1-of (s23y / 遇袭-00
                    :aspect performance)
                :mod (s23h / 头)
                :quant 2
                :unit (s23u / 次)))
        :ARG2 (s23r2 / 道路
            :mod (s23k / 可用
                :topic (s23e / 援助
                    :mod (s23h2 / 人道主义))))
        :source (s23o / organization
            :name (s23n2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
        :aspect performance)
    :op2 (s23x / have-place-91
        :ARG1 (s23p2 / 地点
            :ARG1-of (s23y2 / 遇袭-00
                :aspect performance)
            :ord (s23o2 / ordinal-entity :value 3))
        :ARG2 (s23b / 旁边
            :op1 (s23g / 公路
                :mod (s23z / 这条)))
        :mod (s23m / 则)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24o / association
            :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24g / 者
            :ARG0-of (s24w / 工作-01)
            :mod (s24h / 人道)
            :quant 7
            :unit (s24u / 名)
            :possessor (s24c / organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24y / 穿着-01
                :ARG1 (s24e / 装备
                    :mod (s24p / 保护))
                :aspect state))
        :ARG2 (s24i / building
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24ci / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24f / 抢救-01
            :ARG1 s24g
            :aspect process)
        :aspect performance)
    :ARG2 (s24d / 身亡-01
        :ARG0 s24g
        :mod (s24q / 全员)
        :temporal (s24t / 最终)
        :manner (s24z / 治-01
            :polarity -
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-01
    :ARG1 (s25a / 遗体)
    :ARG2 (s25h / 医院
        :place (s25b / 南部
            :part-of (s25g / local-region
                :name (s25n / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26y / 运回-01
        :ARG1 (s26i / 遗体
            :possessor (s26r / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26w / 外籍)
                :ARG0-of (s26w2 / 工作-01)))
        :ARG2 (s26g / 国
            :mod (s26o / 原居))
        :path (s26e / country
            :name (s26n / name :op1 "埃及"))
        :temporal (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :op2 (s26z / 葬-00
        :ARG1 (s26c / 雇员
            :mod (s26p / country
                :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :mod (s26m / 则)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / identity-91
        :ARG1 (s27r / 人
            :quant 1
            :ARG1-of (s27x / include-91
                :ARG2 (s27z / 者
                    :ARG0-of (s27y / 遇难-01
                        :aspect performance))))
        :ARG2 (s27p / 人
            :refer-number plural
            :place (s27c / country
                :name (s27n / name :op1 "巴勒斯坦"))
            :ARG0-of (s27j / 居-01
                :place (s27ci / city
                    :name (s27n2 / name :op1 "拉法" :op2 "市")
                    :place (s27s / 南部
                        :part-of (s27g / local-region
                            :name (s27n3 / name :op1 "加沙"))))
                :mod (s27o / 原)
                :aspect state))
        :aspect state)
    :op2 (s27b / 来自-01
        :ARG0 (s27r2 / 人
            :quant 1)
        :ARG1 (s27d / country
            :name (s27n4 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27b2 / 来自-01
        :ARG0 (s27r3 / 人
            :quant 1)
        :ARG1 (s27e / country
            :name (s27n5 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27h / 具有-01
        :ARG0 (s27r4 / 人
            :quant 1)
        :ARG1 (s27k / 国籍
            :mod (s27w / 双重)
            :mod (s27t / and
                :op1 (s27u / country
                    :name (s27n6 / name :op1 "美国"))
                :op2 (s27v / country
                    :name (s27n7 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27b3 / 来自-01
        :ARG0 (s27r5 / 人
            :quant 3
            :mod (s27l / 另外))
        :ARG1 (s27f / country
            :name (s27n8 / name :op1 "英国"))
        :aspect state)
    :op6 (s27q / 服役-01
        :ARG0 (s27m / 者
            :quant 2
            :unit (s27u2 / 名)
            :ARG0-of (s27m2 / 遇难-01
                :aspect performance)
            :ARG0-of (s27m3 / 工作-01)
            :mod (s27m4 / 人道)
            :place (s27f2 / country
                :name (s27n9 / name :op1 "英国"))
            :ARG1-of (s27x2 / include-91
                :ARG2 s27r5))
        :place (s27mi / military
            :name (s27n10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27z2 / 曾)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28r / 要求-02
        :ARG0 (s28j / 家属
            :possessor (s28g / 者
                :ARG0-of (s28w / 工作-01)
                :mod (s28h / 人道)
                :place (s28c / country
                    :name (s28n / name :op1 "澳大利亚"))))
        :ARG1 (s28i2 / implicit-argument)
        :ARG2 (s28d / 调查-01
            :ARG1 (s28s / 涉及-01
                :ARG0 (s28e / 事件)
                :ARG1 (s28z / 罪行
                    :mod (s28q / 战争))
                :polarity umr-unknown
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s28j2 / 拒绝-01
        :ARG0 (s28k / 家属
            :possessor (s28g2 / 者
                :ARG0-of (s28w2 / 工作-01)
                :mod (s28h2 / 人道)
                :place (s28c2 / country
                    :name (s28n2 / name :op1 "美国" :op2 "加拿大"))))
        :ARG1 (s28j3 / 接受-01
            :ARG0 s28k
            :ARG1 (s28o / 道歉
                :possessor (s28i / country
                    :name (s28n3 / name :op1 "以色列")))
            :aspect performance)
        :mod (s28m / 则)
        :aspect performance)
    :op3 (s28r2 / 要求-02
        :ARG0 (s28p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG2 (s28x / 展开-01
            :ARG1 (s28d2 / 调查-01
                :mod (s28y / 独立)
                :aspect process)
            :aspect performance)
        :aspect performance)
    :op4 (s28r3 / 要求-02
        :ARG0 s28p
        :ARG1 (s28u / country
            :name (s28n4 / name :op1 "美国"))
        :ARG2 (s28t / 停止-01
            :ARG0 s28u
            :ARG1 (s28f / 提供-01
                :ARG0 s28u
                :ARG1 (s28w3 / 武器)
                :ARG2 (s28i3 / country
                    :name (s28n5 / name :op1 "以色列"))
                :aspect process)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29o / organization
            :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29c / 协调-01
            :ARG0 s29o
            :ARG1 (s29s / 供应-01
                :ARG1 (s29l / 粮食
                    :quant 340
                    :unit (s29u / 公吨))
                :ARG2 (s29m / 平民
                    :mod (s29g / local-region
                        :name (s29n2 / name :op1 "加沙")))
                :aspect performance)
            :aspect performance)
        :mod (s29y / 原本)
        :aspect state)
    :ARG2 (s29a / and
        :op1 (s29t / 折返-01
            :ARG0 (s29d / 船队
                :ord (s29o2 / ordinal-entity :value 2)
                :unit (s29u2 / 队)
                :ARG0-of (s29q / 前往-01
                    :ARG1 (s29g2 / local-region
                        :name (s29n3 / name :op1 "加沙"))
                    :purpose (s29r / 运送-01
                        :ARG1 (s29l2 / 粮食
                            :mod (s29l3 / 救援))
                        :aspect process)
                    :aspect performance)
                :mod (s29h / 货船))
            :ARG1 (s29e / country
                :name (s29n4 / name :op1 "塞浦路斯"))
            :temporal (s29d2 / date-entity
                :month 4
                :day 3)
            :temporal (s29t2 / 后
                :op1 (s29x / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29z / 暂停-01
                        :ARG0 s29o
                        :ARG1 (s29j / 行动
                            :mod (s29h2 / 人道主义)
                            :place s29g2)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29i / 即-02
            :ARG1 (s29k / 粮食
                :quant (s29a2 / 左右
                    :op1 240)
                :unit (s29u3 / 公吨)
                :ARG1-of (s29y2 / 运载-01
                    :ARG0 (s29d3 / 船队
                        :mod (s29m2 / 该))
                    :aspect process))
            :ARG2 (s29e2 / 批
                :ord (s29o3 / ordinal-entity :value 2)
                :part-of (s29f / 粮
                    :mod (s29f2 / 援助)))
            :aspect state)
        :op3 (s29i2 / 即-02
            :ARG1 (s29k2 / 批次
                :ord (s29o4 / ordinal-entity :value 1)
                :part-of (s29l4 / 粮食
                    :quant 100
                    :unit (s29u4 / 公吨)))
            :ARG2 (s29e3 / 批
                :ARG1-of (s29x2 / 卸下-01
                    :path (s29g3 / 港口
                        :place (s29b2 / 北部
                            :part-of (s29g4 / local-region
                                :name (s29n5 / name :op1 "加沙"))))
                    :temporal (s29t3 / 前
                        :op1 (s29k3 / 事件
                            :ARG1-of (s29i3 / identity-91
                                :ARG2 (s29a3 / 空袭)))
                        :mod (s29b3 / 本次))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1z)
               (document-creation-time :before s1j)
               (s1j :overlap s1v)
               (s1j :overlap s2z)
               (s2z :overlap s2s)
               (s2s :after s3x)
               (s3x :before s3f)
               (s3x :overlap s3p)
               (s3p :overlap s3b)
               (s3b :overlap s3q)
               (s3q :after s4c)
               (s4c :overlap s4d)
               (s4d :after s4k)
               (document-creation-time :before s5f)
               (s5f :after s5r)
               (s5r :overlap s5w)
               (s5w :after s5z)
               (s5z :after s6m)
               (s6m :overlap s6f)
               (document-creation-time :before s7d)
               (s7d :overlap s7y)
               (s1j :before s8t)
               (s8t :overlap s8r)
               (s8t :overlap s9w)
               (document-creation-time :before s10d)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11z)
               (s11i :overlap s11l)
               (s1j :before s12k)
               (s12k :after s12i)
               (s12i :overlap s12r)
               (s1j :before s13x)
               (s13x :after s14q)
               (s14q :after s15u1)
               (s15u1 :after s15l2)
               (s15l2 :after s15h)
               (s15h :after s15v2)
               (s15v2 :after s15t2)
               (s15t2 :overlap s15c3)
               (s15h :after s16h)
               (s16h :before s16d)
               (s16h :overlap s16i)
               (s16h :after s17m)
               (s17m :overlap s17k)
               (s17k :after s17a)
               (s17a :before s17d)
               (s17a :overlap s17s)
               (document-creation-time :before s18d)
               (s18d :overlap s18h)
               (s18d :overlap s18h2)
               (document-creation-time :before s19t)
               (s19t :overlap s19c)
               (s19c :overlap s19f)
               (s19f :overlap s19s)
               (s19s :after s19l)
               (s19l :after s19x)
               (document-creation-time :before s20z)
               (s20z :overlap s20f)
               (s20f :overlap s20y)
               (document-creation-time :before s21j)
               (s21j :overlap s21r)
               (document-creation-time :overlap s21i)
               (document-creation-time :overlap s21i3)
               (document-creation-time :overlap s21i4)
               (document-creation-time :overlap s22x)
               (document-creation-time :overlap s22x2)
               (document-creation-time :before s23d)
               (document-creation-time :overlap s23x)
               (s24m :overlap s24f)
               (s24m :after s24d)
               (s24d :after s25y)
               (s25y :after s26y)
               (s26y :overlap s26z)
               (document-creation-time :overlap s27i)
               (document-creation-time :overlap s27b)
               (document-creation-time :overlap s27b2)
               (document-creation-time :overlap s27h)
               (document-creation-time :overlap s27b3)
               (document-creation-time :before s27q)
               (document-creation-time :before s28r)
               (s28r :overlap s28j2)
               (s28j2 :overlap s28r2)
               (s28r2 :overlap s28r3)
               (document-creation-time :before s29p)
               (s29p :after s29x)
               (s29x :before s29t)
               (s29t :overlap s29i)
               (s29t :overlap s29i2)
               (s29i2 :after s29x2))
    :modal ((root :modal author)
            (author :full-affirmative s1z)
            (author :full-affirmative s1j)
            (author :full-affirmative s1v)
            (author :full-affirmative s2z)
            (author :full-affirmative s2s)
            (author :full-affirmative s3x)
            (author :full-affirmative s3f)
            (author :full-affirmative s3p)
            (s3x :full-affirmative s3h)
            (s3p :full-negative s3k)
            (s3p :full-affirmative s3w)
            (s3p :full-affirmative s3v)
            (author :full-affirmative s3b)
            (s3b :full-affirmative s3z)
            (author :full-affirmative s3q)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4k)
            (s4k :full-affirmative s4y)
            (s4k :full-affirmative s4m)
            (s4k :full-affirmative s4h)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5z)
            (author :full-affirmative s6m)
            (author :full-affirmative s6f)
            (author :full-affirmative s7y)
            (author :full-affirmative s7p)
            (author :full-affirmative s8t)
            (author :full-affirmative s8c)
            (author :full-affirmative s8s)
            (author :full-affirmative s8q)
            (author :full-affirmative s8x)
            (author :full-affirmative s8r)
            (s8r :unspecified s8b)
            (s8r :unspecified s8b2)
            (s8r :unspecified s8b3)
            (s8r :unspecified s8j)
            (s8r :unspecified s8d)
            (author :full-negative s8v)
            (author :full-affirmative s9w)
            (s9w :full-negative s9i)
            (s9w :full-affirmative s9m)
            (s9w :full-affirmative s9f)
            (author :full-affirmative s10b)
            (s10b :full-affirmative s10d)
            (s10b :full-affirmative s10z)
            (author :full-affirmative s11i)
            (author :full-affirmative s11i2)
            (author :full-affirmative s11z)
            (author :full-affirmative s11l)
            (s11l :unspecified s11t)
            (author :full-affirmative s11v)
            (author :full-affirmative s12k)
            (author :full-affirmative s12i)
            (author :full-affirmative s12r)
            (s12r :unspecified s12b)
            (author :full-affirmative s13x)
            (author :full-affirmative s13f)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14a)
            (author :full-affirmative s14b)
            (author :full-affirmative s14z)
            (author :full-affirmative s15h)
            (author :full-affirmative s15u1)
            (author :full-affirmative s15l2)
            (author :full-affirmative s15v2)
            (author :full-affirmative s15t2)
            (author :full-affirmative s15c3)
            (author :full-affirmative s15s)
            (author :full-affirmative s16h)
            (author :full-affirmative s16d)
            (author :full-affirmative s16i)
            (author :full-affirmative s16k)
            (author :full-affirmative s17m)
            (author :full-affirmative s17k)
            (author :full-affirmative s17e)
            (author :full-affirmative s17a)
            (author :full-affirmative s17d)
            (author :full-affirmative s17r)
            (author :full-affirmative s17s)
            (author :full-affirmative s17y)
            (author :full-affirmative s18d)
            (author :full-affirmative s18h)
            (author :full-affirmative s18h2)
            (author :full-affirmative s18e)
            (author :full-affirmative s18f)
            (author :full-affirmative s19t)
            (author :full-affirmative s19c)
            (s19c :full-affirmative s19f)
            (s19c :full-affirmative s19h)
            (s19c :full-affirmative s19s)
            (s19c :full-affirmative s19l)
            (s19c :full-affirmative s19y)
            (author :full-affirmative s19x)
            (author :full-affirmative s19f2)
            (author :full-affirmative s19q2)
            (author :full-affirmative s19u2)
            (author :full-affirmative s19o4)
            (author :full-affirmative s19x2)
            (author :full-affirmative s20z)
            (s20z :full-affirmative s20f)
            (s20z :full-affirmative s20y)
            (s20z :full-affirmative s20k)
            (author :full-affirmative s21j)
            (author :full-affirmative s21r)
            (s21r :full-affirmative s21h)
            (author :full-affirmative s21i)
            (author :full-affirmative s21i3)
            (author :full-affirmative s21i4)
            (author :full-affirmative s22x)
            (author :full-affirmative s22x2)
            (author :full-affirmative s22f)
            (author :full-affirmative s23d)
            (author :full-affirmative s23y)
            (author :full-affirmative s23x)
            (author :full-affirmative s23y2)
            (author :full-affirmative s24m)
            (author :full-affirmative s24y)
            (author :full-affirmative s24f)
            (author :full-affirmative s24d)
            (author :full-negative s24z)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26z)
            (author :full-affirmative s27i)
            (author :full-affirmative s27y)
            (author :full-affirmative s27j)
            (author :full-affirmative s27b)
            (author :full-affirmative s27b2)
            (author :full-affirmative s27h)
            (author :full-affirmative s27b3)
            (author :full-affirmative s27q)
            (author :full-affirmative s27m2)
            (author :full-affirmative s28r)
            (s28r :unspecified s28d)
            (s28d :unspecified s28s)
            (author :full-affirmative s28j2)
            (s28j2 :full-affirmative s28j3)
            (author :full-affirmative s28r2)
            (s28r2 :unspecified s28x)
            (author :full-affirmative s28r3)
            (s28r3 :unspecified s28t)
            (s28t :unspecified s28f)
            (author :full-affirmative s29p)
            (s29p :unspecified s29c)
            (s29c :unspecified s29s)
            (author :full-affirmative s29t)
            (author :full-affirmative s29q)
            (author :full-affirmative s29r)
            (author :full-affirmative s29x)
            (s29x :full-affirmative s29z)
            (author :full-affirmative s29i)
            (author :full-affirmative s29i2)
            (author :full-affirmative s29y2)
            (author :full-affirmative s29x2))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14g)
            (s14g :same-entity s19o)
            (s19o :same-entity s20o)
            (s20o :same-entity s24c)
            (s24c :same-entity s29o)
            (s1c :same-entity s2c)
            (s2c :same-entity s4v)
            (s4v :same-entity s14v)
            (s14v :same-entity s15v)
            (s15v :same-entity s17v)
            (s17v :same-entity s19v2)
            (s19v2 :same-entity s20v)
            (s1e :same-entity s3e)
            (s1j :same-event s3f)
            (s3f :same-event s13f)
            (s1k :same-entity s4a)
            (s4a :same-entity s21k)
            (s2g :same-entity s17g)
            (s17g :same-entity s24g)
            (s1f :same-entity s12f)
            (s1f :same-entity s15y)
            (s15y :same-entity s19j)
            (s19j :same-entity s20j)
            (s1g2 :same-entity s3g)
            (s3g :same-entity s6g)
            (s6g :same-entity s8g2)
            (s4i :same-entity s6i)
            (s6i :same-entity s8i)
            (s8i :same-entity s12y)
            (s12y :same-entity s23i)
            (s23i :same-entity s28i)
            (s4p :same-entity s5h)
            (s3x :same-event s29x)
            (s3h :same-event s29z)
            (s1j :same-event s13f)
            (s17s :same-event s24d)
            (s14d :same-entity s1ci)
            (s14c :same-entity s15k)
            (s15k :same-entity s19k)
            (s15c2 :same-entity s16c)
            (s16c :same-entity s17c2)
            (s15c :same-entity s16c2)
            (s18c2 :same-entity s17c2)
            (s15w :same-entity s17w)
            (s21k4 :same-entity s22k2)
            (s21k5 :same-entity s22k)
            (s22k :same-entity s22k4)
            (s21k6 :same-entity s22k3)
            (s13l :same-entity s29l4)
            (s3e2 :same-entity s29k3)
            (s27r :subset-of s27z)
            (s28g :subset-of s27g)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 指-01
        :ARG1 (s1c / 案
            :ARG1-of (s1d / 遇袭-00
                :ARG0 (s1e / 车队
                    :possessor (s1f / organization
                        :name (s1g / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :ARG1-of (s1h / identity-91
                            :ARG2 (s1i / 组织
                                :mod (s1j / 人道主义)))))
                :place (s1k / location
                    :name (s1l / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1m / 事件
            :ARG1-of (s1n / identity-91
                :ARG2 (s1o / 空袭-01
                    :ARG0 (s1p / armed-organization
                        :name (s1q / name :op1 "以色列" :op2 "国防军"))
                    :ARG1 s1e
                    :instrument (s1r / 无人机)
                    :mod (s1s / 连续)
                    :quant 3
                    :unit (s1t / 次)
                    :temporal (s1u / date-entity
                        :year 2024 :month 4 :day 1
                        :dayperiod (s1v / 晚))
                    :aspect performance)))
        :aspect state)
    :op2 (s1w / 提供-01
        :ARG0 (s1x / 车队
            :mod (s1y / 该))
        :ARG1 (s1z / 援助-01
            :ARG1 (s1a2 / 粮食
                :mod (s1b2 / 人道))
            :aspect process)
        :place (s1c2 / 城市
            :name (s1d2 / name :op1 "代尔拜莱赫")
            :part-of (s1e2 / 中部
                :part-of (s1f2 / 地带
                    :name (s1g2 / name :op1 "加沙" :op2 "地带"))))
        :temporal (s1h2 / 当时)
        :mod (s1i2 / 正在)
        :aspect process))

# ::snt 2
# sentence level graph:
(s2a / 致使-01
    :ARG0 (s2b / 袭击-01
        :mod (s2c / 这场)
        :aspect performance)
    :ARG2 (s2d / 身亡-01
        :ARG0 (s2e / 者
            :ARG0-of (s2f / 工作-01
                :mod (s2g / 人道))
            :quant 7
            :unit (s2h / 名)
            :mod (s2i / 全员)
            :part-of (s2j / 车队))
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3c / organization
            :name (s3d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3e / 暂停-01
            :ARG0 s3c
            :ARG1 (s3f / 行动
                :mod (s3g / 人道)
                :place (s3h / location
                    :name (s3i / name :op1 "加沙" :op2 "地带")))
            :quote s3b
            :aspect performance)
        :temporal (s3j / 后
            :op1 (s3k / 发生-01
                :ARG0 (s3l / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3m / 指出-01
        :ARG0 s3c
        :ARG1 (s3n / 饶恕-01
            :polarity -
            :ARG1 (s3o / 行为
                :mod (s3p / and
                    :op1 (s3q / 作为-01
                        :ARG1 (s3r / 粮食)
                        :ARG2 (s3s / 武器
                            :mod (s3t / 战争))
                        :aspect state)
                    :op2 (s3u / 袭击-01
                        :ARG1 (s3v / 援助者
                            :mod (s3w / 人道))
                        :aspect performance)))
            :quote s3m
            :aspect state)
        :aspect performance)
    :op3 (s3x / 表示-01
        :ARG0 (s3y / 领袖
            :mod (s3z / 各国
                :mod (s3a2 / 世界)))
        :ARG1 (s3b2 / 震惊-01
            :ARG0 s3y
            :aspect state)
        :aspect performance)
    :op4 (s3c2 / 谴责-01
        :ARG0 s3y
        :ARG1 (s3d2 / 事件
            :ARG1-of (s3e2 / identity-91
                :ARG2 (s3f2 / 空袭-01
                    :aspect performance)))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / but-91
    :ARG1 (s4b / and
        :op1 (s4c / 承认-01
            :ARG0 (s4d / country
                :name (s4e / name :op1 "以色列"))
            :ARG1 (s4f / 责任)
            :temporal (s4g / 立刻)
            :aspect performance)
        :op2 (s4h / 道歉-01
            :ARG0 s4d
            :aspect performance))
    :ARG2 (s4i / 坚持-01
        :ARG0 (s4j / 以方)
        :ARG1 (s4k / identity-91
            :ARG1 (s4l / 空袭-01
                :mod (s4m / 这次)
                :aspect performance)
            :ARG2 (s4n / 意外
                :mod (s4o / 不幸)
                :ARG1-of (s4p / 导致-01
                    :ARG0 (s4q / 以为-01
                        :ARG0 s4j
                        :ARG1 (s4r / 混入-01
                            :ARG1 (s4s / 成员
                                :mod (s4t / 武装)
                                :possessor (s4u / armed-organization
                                    :name (s4v / name :op1 "哈马斯")))
                            :ARG2 (s4w / 中
                                :op1 (s4x / 车队))
                            :aspect performance)
                        :mod (s4y / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5b / 发动-01
        :ARG0 (s5c / armed-organization
            :name (s5d / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5f / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5g / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5h / and
        :op1 (s5i / 反击-01
            :ARG0 (s5j / 方面
                :mod (s5k / country
                    :name (s5l / name :op1 "以色列")))
            :ARG1 s5c
            :temporal (s5m / 随即)
            :aspect performance)
        :op2 (s5n / 宣战-01
            :ARG0 s5j
            :ARG1 s5c
            :aspect performance))
    :op3 (s5o / 爆发-01
        :ARG1 (s5p / war
            :name (s5q / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / have-reason-91
    :ARG1 (s6b / 面临-01
        :ARG0 (s6c / location
            :name (s6d / name :op1 "加沙" :op2 "地带"))
        :ARG1 (s6e / 饥荒
            :mod (s6f / 大)
            :mod (s6g / 人为))
        :mod (s6h / 正)
        :temporal (s6i / 此后)
        :aspect process)
    :ARG2 (s6j / 缘故
        :example (s6k / and
            :op1 (s6l / 封锁-01
                :ARG0 (s6m / country
                    :name (s6n / name :op1 "以色列"))
                :ARG1 s6c
                :aspect process)
            :op2 (s6o / 等))))

# ::snt 7
# sentence level graph:
(s7a / 身亡-01
    :ARG0 (s7b / 人员
        :ARG0-of (s7c / 工作-01
            :ARG0 (s7d / organization
                :name (s7e / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG0-of (s7f / 提供-01
                    :ARG1 (s7g / 援助
                        :mod (s7h / 人道主义))
                    :ARG2 (s7i / 平民
                        :mod (s7j / location
                            :name (s7k / name :op1 "加沙")))
                    :aspect state))
            :aspect state)
        :quant 173
        :unit (s7l / 名))
    :mod (s7m / 已)
    :place (s7n / 中
        :op1 (s7o / 行动))
    :temporal (s7p / 截至
        :op1 (s7q / date-entity :year 2024 :month 4 :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 通过-01
        :ARG0 (s8c / 法官
            :mod (s8d / organization
                :name (s8e / name :op1 "联合国" :op2 "国际法院"))
            :ARG0-of (s8f / 审理-01
                :ARG1 (s8g / 案
                    :ARG1-of (s8h / 诉-01
                        :ARG0 (s8i / country
                            :name (s8j / name :op1 "南非"))
                        :ARG1 (s8k / country
                            :name (s8l / name :op1 "以色列"))
                        :ARG2 (s8m / 犯下-01
                            :ARG0 s8k
                            :ARG1 (s8n / 罪
                                :mod (s8o / 种族灭绝))
                            :aspect state)
                        :aspect performance))
                :aspect state))
        :ARG1 (s8p / 裁决
            :mod (s8q / 临时))
        :mod (s8r / 一致)
        :temporal (s8s / 前
            :op1 (s8t / 发生-01
                :ARG0 (s8u / 事)
                :aspect performance)
            :quant 3
            :unit (s8v / 天))
        :aspect performance)
    :op2 (s8w / 要求-02
        :ARG0 s8c
        :ARG1 s8k
        :ARG2 (s8x / and
            :op1 (s8y / 保证-01
                :ARG0 s8k
                :ARG1 (s8z / 进入-01
                    :ARG1 (s8a2 / 物资
                        :mod (s8b2 / 救援))
                    :ARG2 (s8c2 / location
                        :name (s8d2 / name :op1 "加沙"))
                    :manner (s8e2 / 受-01
                        :polarity -
                        :ARG1 (s8f2 / 阻碍
                            :quant (s8g2 / 任何)))
                    :aspect performance)
                :aspect performance)
            :op2 (s8h2 / 保证-01
                :ARG0 s8k
                :ARG1 (s8i2 / 供应
                    :mod (s8j2 / 水电)
                    :mod (s8k2 / 所需
                        :mod (s8l2 / 生活
                            :mod (s8m2 / 基本)))
                    :place (s8n2 / location
                        :name (s8o2 / name :op1 "加沙" :op2 "地带")))
                :aspect performance)
            :op3 (s8p2 / 展开-01
                :ARG0 s8k
                :ARG1 (s8q2 / 救援
                    :mod (s8r2 / 人道主义))
                :mod (s8s2 / 并)
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / 写道-01
    :ARG0 (s9b / 裁决
        :mod (s9c / 临时))
    :ARG1 (s9d / and-but
        :op1 (s9e / 面临-01
            :polarity -
            :ARG0 (s9f / location
                :name (s9g / name :op1 "加沙"))
            :ARG1 (s9h / 危机
                :mod (s9i / 大饥荒))
            :mod (s9j / 正)
            :quote s9a
            :aspect state)
        :op2 (s9k / 发生-01
            :ARG0 (s9l / 大饥荒)
            :ARG1 s9f
            :mod (s9m / 正在)
            :quote s9a
            :aspect process))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 死亡-01
        :ARG1 (s10c / 人
            :quant 31)
        :reason (s10d / or
            :op1 (s10e / 营养不良)
            :op2 (s10f / 脱水-01
                :aspect process))
        :place (s10g / location
            :name (s10h / name :op1 "加沙"))
        :mod (s10i / 已经)
        :source (s10j / 报告-01
            :ARG0 (s10k / 观察员
                :mod (s10l / organization
                    :name (s10m / name :op1 "联合国")))
            :aspect performance)
        :aspect performance)
    :op2 (s10n / identity-91
        :ARG1 (s10o / 人
            :quant 27
            :ARG1-of (s10p / include-91
                :ARG2 s10c))
        :ARG2 (s10q / 儿童)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / identity-91
        :ARG1 (s11c / organization
            :name (s11d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11e / 组织
            :mod (s11f / 人道主义)
            :ARG1-of (s11g / 创办-01
                :ARG0 (s11h / individual-person
                    :name (s11i / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11j / identity-91
                        :ARG2 (s11k / and
                            :op1 (s11l / 厨师
                                :mod (s11m / 著名))
                            :op2 (s11n / 老板
                                :mod (s11o / 餐馆)))))
                :aspect performance))
        :aspect state)
    :op2 (s11p / 致力-01
        :ARG0 s11c
        :ARG1 (s11q / 提供-01
            :ARG0 s11c
            :ARG1 (s11r / 援助
                :mod (s11s / 食品))
            :ARG2 (s11t / and
                :op1 (s11u / 灾民
                    :ARG1-of (s11v / 影响-01
                        :ARG0 (s11w / or
                            :op1 (s11x / 灾害
                                :mod (s11y / 自然))
                            :op2 (s11z / 冲突
                                :mod (s11a2 / 武装)))
                        :aspect state))
                :op2 (s11b2 / 难民
                    :ARG1-of (s11c2 / 影响-01
                        :ARG0 s11w
                        :aspect state))
                :place (s11d2 / 各地
                    :part-of (s11e2 / 世界)))
            :aspect habitual)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12b / 开火-01
        :ARG0 (s12c / 手
            :ARG0-of (s12d / 狙击-01)
            :mod (s12e / armed-organization
                :name (s12f / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12g / 汽车
            :possessor (s12h / organization
                :name (s12i / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12j / 曾)
        :temporal (s12k / 前
            :op1 (s12l / 发生-01
                :ARG0 (s12m / 事)
                :aspect performance)
            :quant 2
            :unit (s12n / 天))
        :aspect performance)
    :op2 (s12o / and
        :op1 (s12p / 投诉-01
            :ARG0 s12h
            :ARG2 (s12q / country
                :name (s12r / name :op1 "以色列"))
            :temporal (s12s / 立刻)
            :aspect performance)
        :op2 (s12t / 要求-02
            :ARG0 s12h
            :ARG1 s12q
            :ARG2 (s12u / 保障-01
                :ARG0 s12q
                :ARG1 (s12v / 安全
                    :possessor (s12w / 人员
                        :ARG0-of (s12x / 工作-01)
                        :mod (s12y / 人道)))
                :aspect performance)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / 卸下-01
    :ARG0 (s13b / organization
        :name (s13c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13d / 粮食
        :quant (s13e / 左右 :op1 100)
        :unit (s13f / 公吨)
        :purpose (s13g / 救援-01
            :mod (s13h / 人道主义)))
    :source (s13i / 货船
        :place (s13j / 港口
            :part-of (s13k / 北部
                :part-of (s13l / location
                    :name (s13m / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13n / 前
        :op1 (s13o / 发生-01
            :ARG0 (s13p / 空袭-01
                :aspect performance)
            :aspect performance)
        :quant 1
        :unit (s13q / 小时))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 前往-01
    :ARG0 (s14b / 货车
        :quant 1
        :unit (s14c / 辆)
        :possessor (s14d / 组织
            :mod (s14e / 该))
        :ARG0-of (s14f / 运送-01
            :ARG1 (s14g / 物资
                :mod (s14h / 救援))
            :aspect habitual))
    :ARG1 (s14i / 仓库
        :ARG1-of (s14j / 位于-01
            :ARG2 (s14k / city
                :name (s14l / name :op1 "代尔拜莱赫"))
            :aspect state)
        :place-of (s14m / 存放-01
            :ARG1 (s14n / 粮食
                :mod (s14o / 救援))
            :aspect habitual))
    :manner (s14p / 护送-01
        :ARG0 (s14q / 车队
            :ARG1-of (s14r / 组成-01
                :ARG2 (s14s / 汽车
                    :quant 3
                    :unit (s14t / 辆))
                :aspect state))
        :ARG1 s14b
        :aspect process)
    :temporal (s14u / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / 命中-01
        :ARG0 (s15c / 导弹
            :mod (s15d / 制导
                :mod (s15e / 精确))
            :mod (s15f / 小型)
            :possessor (s15g / 无人机
                :possessor (s15h / 以军)))
        :ARG1 (s15i / 汽车
            :ord (s15j / ordinal-entity :value 1)
            :unit (s15k / 辆))
        :temporal (s15l / 首先)
        :temporal (s15m / 后
            :op1 (s15n / and
                :op1 (s15o / 卸下-01
                    :ARG0 (s15p / 车队)
                    :ARG1 (s15q / 粮食)
                    :aspect performance)
                :op2 (s15r / 离开-01
                    :ARG0 s15p
                    :ARG1 (s15s / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15t / 移动-01
        :ARG1 (s15u / 人员
            :ARG0-of (s15v / 存活-01
                :aspect performance))
        :ARG2 (s15w / 车
            :ord (s15x / ordinal-entity :value 2)
            :unit (s15y / 辆))
        :aspect performance)
    :op3 (s15z / 逃跑-01
        :ARG0 s15u
        :aspect performance)
    :op4 (s15a2 / 呼救-01
        :ARG0 s15u
        :ARG2 (s15b2 / 上级)
        :instrument (s15c2 / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 命中-01
        :ARG0 (s16c / 导弹)
        :ARG1 (s16d / 车
            :ord (s16e / ordinal-entity :value 2)
            :unit (s16f / 辆))
        :mod (s16g / 也)
        :temporal (s16h / 后
            :op1 (s16i / 行驶-01
                :ARG0 s16d
                :duration (s16j / 秒钟
                    :quant (s16k / 数十))
                :aspect performance))
        :aspect performance)
    :op2 (s16l / 相隔-01
        :ARG1 (s16m / 位置
            :place-of (s16n / 命中-01
                :ARG1 s16d
                :aspect performance))
        :ARG2 (s16o / 位置
            :place-of (s16p / 击毁-01
                :ARG1 (s16q / 汽车
                    :ord (s16r / ordinal-entity :value 1)
                    :unit (s16s / 辆))
                :aspect performance))
        :extent (s16t / distance-quantity
            :quant (s16u / 左右 :op1 900)
            :unit (s16v / 米))
        :mod (s16w / 只)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17b / 移动-01
        :ARG1 (s17c / 者
            :ARG0-of (s17d / 幸存-01))
        :ARG2 (s17e / 汽车
            :ord (s17f / ordinal-entity :value 3)
            :unit (s17g / 辆))
        :purpose (s17h / 继续-01
            :ARG1 (s17i / 逃命-01
                :ARG0 s17c
                :aspect process)
            :aspect process)
        :aspect performance)
    :ARG2 (s17j / consecutive
        :op1 (s17k / 袭击-01
            :ARG0 (s17l / 无人机)
            :ARG1 s17c
            :ord (s17m / ordinal-entity :value 3)
            :temporal (s17n / 后
                :op1 (s17o / 驶离-01
                    :ARG0 s17c
                    :ARG1 (s17p / 地点
                        :place-of (s17q / 袭击-01
                            :ARG1 (s17r / 车
                                :ord (s17s / ordinal-entity :value 2)
                                :unit (s17t / 辆))
                            :aspect performance))
                    :aspect performance)
                :quant (s17u / 左右 :op1 1.6)
                :unit (s17v / 公里))
            :aspect performance)
        :op2 (s17w / 身亡-01
            :ARG0 (s17x / 者
                :ARG0-of (s17y / 工作-01
                    :mod (s17z / 人道))
                :quant 7
                :unit (s17a2 / 名)
                :mod (s17b2 / 全员)
                :part-of (s17c2 / 车队))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 达-01
        :ARG0 (s18c / 距离
            :ARG1-of (s18d / 逃离-01
                :ARG1 (s18e / 追杀-01
                    :aspect process)
                :aspect process)
            :mod (s18f / 整个))
        :ARG1 (s18g / distance-quantity
            :quant 2.43
            :unit (s18h / 公里))
        :aspect state)
    :op2 (s18i / 命中-01
        :ARG1 (s18j / 车
            :mod (s18k / 每)
            :quant 1
            :unit (s18l / 辆)
            :mod (s18m / 几乎))
        :manner (s18n / 精确)
        :mod (s18o / 都)
        :place (s18p / 中
            :op1 (s18q / 过程))
        :aspect performance)
    :op3 (s18r / 命中-01
        :ARG1 (s18s / 车
            :ord (s18t / ordinal-entity :value 2)
            :unit (s18u / 辆))
        :manner (s18v / 直接)
        :mod (s18w / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / but-91
    :ARG1 (s19b / and
        :op1 (s19c / 得到-01
            :ARG0 (s19d / person :refer-person 3rd :refer-number plural)
            :ARG1 (s19e / 情报
                :ARG1-of (s19f / 称-01
                    :ARG2 (s19g / 发现-01
                        :ARG1 (s19h / 混-01
                            :ARG1 (s19i / 人员
                                :mod (s19j / 武装)
                                :quant 1
                                :unit (s19k / 名)
                                :ARG0-of (s19l / 持有-01
                                    :ARG1 (s19m / 枪械)))
                            :ARG2 (s19n / 中
                                :op1 (s19o / 货车
                                    :mod (s19p / 该)))
                            :quote s19f
                            :aspect state)
                        :temporal (s19q / 当时)
                        :quote s19f
                        :aspect performance)
                    :aspect performance))
            :source (s19r / 说法
                :possessor (s19s / 以军))
            :aspect performance)
        :op2 (s19t / 停留-01
            :ARG0 (s19u / and
                :op1 (s19v / 人员
                    :mod (s19w / 武装)
                    :mod (s19x / 该名))
                :op2 s19o)
            :place (s19y / 中
                :op1 (s19z / 仓库))
            :aspect state)
        :op3 (s19a2 / 离开-01
            :ARG0 (s19b2 / 车队
                :possessor (s19c2 / organization
                    :name (s19d2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19z
            :manner (s19e2 / 按照-01
                :ARG1 (s19f2 / 路线
                    :ARG1-of (s19g2 / 批准-01
                        :ARG0 s19s
                        :aspect performance))
                :aspect performance)
            :mod (s19h2 / 则)
            :aspect performance))
    :ARG2 (s19i2 / 下达-01
        :ARG0 (s19j2 / 部门
            :ARG0-of (s19k2 / 负责-01
                :ARG1 (s19l2 / 确保-01
                    :ARG1 (s19m2 / 安全
                        :mod (s19n2 / 路线
                            :mod (s19o2 / 行驶)))
                    :aspect state)
                :aspect state))
        :ARG1 (s19p2 / 命令
            :mod (s19q2 / 攻击))
        :ARG2 (s19r2 / 员
            :ARG0-of (s19s2 / 操作-01
                :ARG1 (s19t2 / 无人机)))
        :mod (s19u2 / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 指出-01
    :ARG0 (s20b / organization
        :name (s20c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20d / 发动-01
        :ARG0 (s20e / 以军)
        :ARG1 (s20f / 袭击-01
            :ARG1 (s20g / 车队)
            :aspect performance)
        :place (s20h / 地带
            :ARG1-of (s20i / 控制-01
                :ARG0 s20e
                :aspect state)
            :mod (s20j / 去冲突))
        :concession (s20k / 印-01
            :ARG1 (s20l / 标志
                :possessor (s20m / 团体
                    :mod (s20n / 该)))
            :place (s20o / and
                :op1 (s20p / 车顶)
                :op2 (s20q / 侧面)
                :part-of (s20r / 汽车
                    :part-of s20g))
            :manner (s20s / 清楚)
            :aspect state)
        :mod (s20t / 还是)
        :quote s20a
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 进行-01
        :ARG0 (s21c / organization
            :name (s21d / name :op1 "啤令猫")
            :ARG1-of (s21e / identity-91
                :ARG2 (s21f / 组织
                    :mod (s21g / 报导-01
                        :mod (s21h / 调查)))))
        :ARG1 (s21i / 分析
            :mod (s21j / 影像))
        :aspect performance)
    :op2 (s21k / 报导-01
        :ARG0 s21c
        :ARG1 (s21l / 具有-01
            :ARG0 (s21m / 空袭-01
                :mod (s21n / 这次)
                :aspect performance)
            :ARG1 (s21o / 特征
                :possessor (s21p / 空袭-01
                    :mod (s21q / 精准)
                    :possessor (s21r / country
                        :name (s21s / name :op1 "以色列"))
                    :aspect performance))
            :quote s21k
            :aspect state)
        :aspect performance)
    :op3 (s21t / identity-91
        :ARG1 (s21u / 坐标
            :mod (s21v / 全球 定位)
            :possessor (s21w / 空袭-01
                :ord (s21x / ordinal-entity :value 1)
                :aspect performance))
        :ARG2 (s21y / and
            :op1 (s21z / 北纬
                :quant 31.4118
                :unit (s21a2 / °))
            :op2 (s21b2 / 东经
                :quant 34.3231
                :unit (s21c2 / °)))
        :aspect state)
    :op4 (s21d2 / identity-91
        :ARG1 (s21e2 / 空袭-01
            :ord (s21f2 / ordinal-entity :value 2)
            :aspect performance)
        :ARG2 (s21g2 / and
            :op1 (s21h2 / 北纬
                :quant 31.4168
                :unit (s21i2 / °))
            :op2 (s21j2 / 东经
                :quant 34.3290
                :unit (s21k2 / °)))
        :aspect state)
    :op5 (s21l2 / identity-91
        :ARG1 (s21m2 / 空袭-01
            :ord (s21n2 / ordinal-entity :value 3)
            :aspect performance)
        :ARG2 (s21o2 / and
            :op1 (s21p2 / 北纬
                :quant 31.4005
                :unit (s21q2 / °))
            :op2 (s21r2 / 东经
                :quant 34.3115
                :unit (s21s2 / °)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-01
        :ARG1 (s22c / 位置
            :place-of (s22d / 发生-01
                :ARG0 (s22e / 空袭-01
                    :ord (s22f / ordinal-entity :value 2)
                    :aspect performance)
                :aspect performance))
        :ARG2 (s22g / 空袭-01
            :ord (s22h / ordinal-entity :value 1)
            :aspect performance)
        :extent (s22i / distance-quantity
            :quant 800
            :unit (s22j / 米))
        :aspect state)
    :op2 (s22k / 隔-01
        :ARG1 (s22l / 空袭-01
            :ord (s22m / ordinal-entity :value 3)
            :aspect performance)
        :ARG2 (s22n / 位置
            :possessor (s22o / 空袭-01
                :ord (s22p / ordinal-entity :value 2)
                :aspect performance))
        :extent (s22q / distance-quantity
            :quant 1.6
            :unit (s22r / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 指定-01
        :ARG0 (s23c / country
            :name (s23d / name :op1 "以色列"))
        :ARG1 (s23e / 道路
            :place-of (s23f / 地点
                :ARG1-of (s23g / 遇袭-00
                    :ord (s23h / ordinal-entity :value 2)
                    :aspect performance)))
        :ARG2 (s23i / 道路
            :ARG1-of (s23j / 可-02
                :ARG2 (s23k / 援助
                    :mod (s23l / 人道主义))
                :aspect state))
        :source (s23m / organization
            :name (s23n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
        :aspect performance)
    :op2 (s23o / have-place-91
        :ARG1 (s23p / 地点
            :ARG1-of (s23q / 遇袭-00
                :ord (s23r / ordinal-entity :value 3)
                :aspect performance))
        :ARG2 (s23s / 旁边
            :op1 (s23t / 公路
                :mod (s23u / 这条)))
        :mod (s23v / 则)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 移送-01
        :ARG0 (s24c / organization
            :name (s24d / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月会"))
        :ARG1 (s24e / 者
            :ARG0-of (s24f / 工作-01
                :mod (s24g / 人道))
            :ARG0-of (s24h / 穿着-01
                :ARG1 (s24i / 装备
                    :mod (s24j / 保护)))
            :quant 7
            :unit (s24k / 名)
            :part-of (s24l / organization
                :name (s24m / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :ARG2 (s24n / hospital-placeholder
            :name (s24o / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院"))
        :purpose (s24p / 抢救-01
            :aspect process)
        :aspect performance)
    :ARG2 (s24q / 身亡-01
        :ARG0 s24e
        :mod (s24r / 全员)
        :manner (s24s / 不治)
        :temporal (s24t / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 运-01
    :ARG1 (s25b / 遗体)
    :ARG2 (s25c / 医院
        :place (s25d / 南部
            :part-of (s25e / location
                :name (s25f / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 运-01
        :ARG1 (s26c / 遗体
            :possessor (s26d / 人员
                :ARG0-of (s26e / 工作-01)
                :mod (s26f / 外籍)
                :quant 6
                :unit (s26g / 名)))
        :path (s26h / country
            :name (s26i / name :op1 "埃及"))
        :ARG2 (s26j / 国
            :ARG1-of (s26k / 原居-01
                :ARG0 s26d
                :aspect state))
        :temporal (s26l / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (s26m / 葬-00
        :ARG1 (s26n / 雇员
            :mod (s26o / 巴勒斯坦))
        :place (s26p / location
            :name (s26q / name :op1 "加沙" :op2 "地带"))
        :mod (s26r / 则)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / identity-91
        :ARG1 (s27c / 人
            :quant 1
            :ARG1-of (s27d / include-91
                :ARG2 (s27e / 者
                    :ARG0-of (s27f / 遇难-01))))
        :ARG2 (s27g / 人
            :mod (s27h / 巴勒斯坦)
            :ARG1-of (s27i / 原居-01
                :place (s27j / city
                    :name (s27k / name :op1 "拉法" :op2 "市")
                    :part-of (s27l / 南部
                        :part-of (s27m / location
                            :name (s27n / name :op1 "加沙"))))
                :aspect state))
        :aspect state)
    :op2 (s27o / 来自-01
        :ARG0 (s27p / 人 :quant 1)
        :ARG1 (s27q / country
            :name (s27r / name :op1 "波兰"))
        :aspect state)
    :op3 (s27s / 来自-01
        :ARG0 (s27t / 人 :quant 1)
        :ARG1 (s27u / country
            :name (s27v / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27w / 具有-01
        :ARG0 (s27x / 人 :quant 1)
        :ARG1 (s27y / 国籍
            :mod (s27z / 双重)
            :ARG1-of (s27a2 / identity-91
                :ARG2 (s27b2 / and
                    :op1 (s27c2 / country
                        :name (s27d2 / name :op1 "美国"))
                    :op2 (s27e2 / country
                        :name (s27f2 / name :op1 "加拿大")))))
        :aspect state)
    :op5 (s27g2 / 来自-01
        :ARG0 (s27h2 / 人
            :quant 3
            :mod (s27i2 / 另外))
        :ARG1 (s27j2 / country
            :name (s27k2 / name :op1 "英国"))
        :aspect state)
    :op6 (s27l2 / 服役-01
        :ARG0 (s27m2 / 者
            :ARG0-of (s27n2 / 遇难-01)
            :ARG0-of (s27o2 / 工作-01
                :mod (s27p2 / 人道))
            :quant 2
            :unit (s27q2 / 名)
            :place (s27r2 / country
                :name (s27s2 / name :op1 "英国"))
            :part-of s27h2)
        :place (s27t2 / armed-organization
            :name (s27u2 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27v2 / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 要求-02
        :ARG0 (s28c / 家属
            :possessor (s28d / 者
                :ARG0-of (s28e / 工作-01
                    :mod (s28f / 人道))
                :mod (s28g / 籍
                    :mod (s28h / country
                        :name (s28i / name :op1 "澳大利亚")))))
        :ARG2 (s28j / 调查-01
            :ARG1 (s28k / 涉及-01
                :polarity umr-unknown
                :ARG0 (s28l / 事件)
                :ARG1 (s28m / 罪行
                    :mod (s28n / 战争))
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s28o / 拒绝-01
        :ARG0 (s28p / 家属
            :possessor (s28q / 者
                :ARG0-of (s28r / 工作-01
                    :mod (s28s / 人道))
                :mod (s28t / 籍
                    :mod (s28u / and
                        :op1 (s28v / country
                            :name (s28w / name :op1 "美"))
                        :op2 (s28x / country
                            :name (s28y / name :op1 "加")))))
            :mod (s28z / 则))
        :ARG1 (s28a2 / 接受-01
            :ARG0 s28p
            :ARG1 (s28b2 / 道歉-01
                :ARG0 (s28c2 / country
                    :name (s28d2 / name :op1 "以色列"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s28e2 / and
        :op1 (s28f2 / 要求-02
            :ARG0 (s28g2 / person :refer-person 3rd :refer-number plural)
            :ARG2 (s28h2 / 展开-01
                :ARG1 (s28i2 / 调查-01
                    :mod (s28j2 / 独立))
                :aspect performance)
            :aspect performance)
        :op2 (s28k2 / 要求-02
            :ARG0 s28g2
            :ARG1 (s28l2 / country
                :name (s28m2 / name :op1 "美国"))
            :ARG2 (s28n2 / 停止-01
                :ARG0 s28l2
                :ARG1 (s28o2 / 提供-01
                    :ARG0 s28l2
                    :ARG1 (s28p2 / 武器)
                    :ARG2 s28c2
                    :aspect process)
                :aspect performance)
            :mod (s28q2 / 并)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / but-91
    :ARG1 (s29b / 计划-01
        :ARG0 (s29c / organization
            :name (s29d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29e / 协调-01
            :ARG0 s29c
            :ARG1 (s29f / 供应-01
                :ARG0 s29c
                :ARG1 (s29g / 粮食
                    :quant 340
                    :unit (s29h / 公吨))
                :ARG2 (s29i / 平民
                    :mod (s29j / location
                        :name (s29k / name :op1 "加沙"))))
            :aspect performance)
        :mod (s29l / 原本)
        :aspect state)
    :ARG2 (s29m / and
        :op1 (s29n / 折返-01
            :ARG0 (s29o / 船队
                :ord (s29p / ordinal-entity :value 2)
                :mod (s29q / 货船)
                :ARG0-of (s29r / 前往-01
                    :ARG1 s29j
                    :purpose (s29s / 运送-01
                        :ARG1 (s29t / 粮食
                            :mod (s29u / 救援))
                        :aspect process)
                    :aspect process)
                :ARG0-of (s29v / 运载-01
                    :ARG1 (s29w / 粮食
                        :quant (s29x / 左右 :op1 240)
                        :unit (s29y / 公吨))
                    :aspect process))
            :ARG1 (s29z / country
                :name (s29a2 / name :op1 "塞浦路斯"))
            :temporal (s29b2 / date-entity :month 4 :day 3)
            :temporal (s29c2 / 后
                :op1 (s29d2 / 宣布-01
                    :ARG0 s29c
                    :ARG1 (s29e2 / 暂停-01
                        :ARG0 s29c
                        :ARG1 (s29f2 / 行动
                            :mod (s29g2 / 人道主义)
                            :place s29j)
                        :quote s29d2
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29h2 / identity-91
            :ARG1 s29w
            :ARG2 (s29i2 / 批
                :ord (s29j2 / ordinal-entity :value 2)
                :part-of (s29k2 / 粮
                    :mod (s29l2 / 援助)))
            :aspect state)
        :op3 (s29m2 / identity-91
            :ARG1 (s29n2 / 批次
                :ord (s29o2 / ordinal-entity :value 1)
                :quant 100
                :unit (s29p2 / 公吨))
            :ARG2 (s29q2 / 批
                :mod (s29r2 / 那)
                :ARG1-of (s29s2 / 卸下-01
                    :ARG2 (s29t2 / 港口
                        :part-of (s29u2 / 北部
                            :part-of s29j))
                    :temporal (s29v2 / 前
                        :op1 (s29w2 / 事件
                            :ARG1-of (s29x2 / identity-91
                                :ARG2 (s29y2 / 空袭-01
                                    :mod (s29z2 / 本次)))))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1o)
               (s1o :overlap s1w)
               (s1o :overlap s2a)
               (s2a :after s3b)
               (s3b :overlap s3m)
               (s3b :overlap s3x)
               (s3b :overlap s3c2)
               (s3b :after s4c)
               (s4c :overlap s4h)
               (s4c :overlap s4i)
               (document-creation-time :before s5b)
               (s5b :after s5i)
               (s5i :overlap s5n)
               (s5i :after s5o)
               (document-creation-time :overlap s6b)
               (s6b :overlap s6l)
               (document-creation-time :before s7a)
               (document-creation-time :before s8b)
               (s1o :before s8b)
               (s8b :overlap s8w)
               (s8b :overlap s9a)
               (document-creation-time :before s10b)
               (s10b :overlap s10j)
               (document-creation-time :overlap s11b)
               (document-creation-time :before s11g)
               (document-creation-time :overlap s11p)
               (document-creation-time :before s12b)
               (s1o :before s12b)
               (s12b :after s12o)
               (s12o :overlap s12p)
               (s12o :overlap s12t)
               (document-creation-time :before s13a)
               (s1o :before s13a)
               (s13a :after s14a)
               (s14a :after s15b)
               (s15b :after s15t)
               (s15t :overlap s15z)
               (s15t :overlap s15a2)
               (s15b :after s16b)
               (s16b :overlap s16l)
               (s16b :after s17b)
               (s17b :after s17k)
               (s17k :after s17w)
               (document-creation-time :before s18b)
               (s18b :overlap s18i)
               (s18b :overlap s18r)
               (document-creation-time :before s19c)
               (s19c :overlap s19t)
               (s19c :overlap s19a2)
               (s19a2 :after s19i2)
               (document-creation-time :before s20a)
               (s20a :overlap s20d)
               (document-creation-time :before s21b)
               (s21b :overlap s21k)
               (document-creation-time :overlap s21t)
               (document-creation-time :overlap s21d2)
               (document-creation-time :overlap s21l2)
               (document-creation-time :overlap s22b)
               (document-creation-time :overlap s22k)
               (document-creation-time :before s23b)
               (document-creation-time :overlap s23o)
               (document-creation-time :before s24b)
               (s24b :after s24q)
               (document-creation-time :before s25a)
               (s24q :after s25a)
               (document-creation-time :before s26b)
               (s26l :overlap s26b)
               (s25a :after s26b)
               (s26b :overlap s26m)
               (document-creation-time :before s27b)
               (document-creation-time :before s27l2)
               (document-creation-time :before s28b)
               (s28b :overlap s28o)
               (s28b :overlap s28f2)
               (s28b :overlap s28k2)
               (document-creation-time :before s29b)
               (s29b :before s29n)
               (s29b2 :overlap s29n)
               (document-creation-time :before s29b2)
               (s29d2 :before s29n)
               (document-creation-time :before s29d2)
               (document-creation-time :overlap s29h2)
               (document-creation-time :before s29m2))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1w)
            (author :full-affirmative s2a)
            (author :full-affirmative s3b)
            (s3b :full-affirmative s3e)
            (author :full-affirmative s3m)
            (s3m :full-affirmative s3n)
            (author :full-affirmative s3x)
            (author :full-affirmative s3c2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4h)
            (author :full-affirmative s4i)
            (s4i :full-affirmative s4k)
            (author :full-affirmative s5b)
            (author :full-affirmative s5i)
            (author :full-affirmative s5n)
            (author :full-affirmative s5o)
            (author :full-affirmative s6b)
            (author :full-affirmative s6l)
            (author :full-affirmative s7a)
            (author :full-affirmative s8b)
            (author :full-affirmative s8w)
            (s8w :unspecified s8y)
            (s8w :unspecified s8h2)
            (s8w :unspecified s8p2)
            (author :full-affirmative s9a)
            (s9a :full-negative s9e)
            (s9a :full-affirmative s9k)
            (author :full-affirmative s10j)
            (author :full-affirmative s10b)
            (author :full-affirmative s10n)
            (author :full-affirmative s11b)
            (author :full-affirmative s11p)
            (s11p :unspecified s11q)
            (author :full-affirmative s12b)
            (author :full-affirmative s12p)
            (author :full-affirmative s12t)
            (s12t :unspecified s12u)
            (author :full-affirmative s13a)
            (author :full-affirmative s14a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15t)
            (author :full-affirmative s15z)
            (author :full-affirmative s15a2)
            (author :full-affirmative s16b)
            (author :full-affirmative s16l)
            (author :full-affirmative s17b)
            (author :full-affirmative s17k)
            (author :full-affirmative s17w)
            (author :full-affirmative s18b)
            (author :full-affirmative s18i)
            (author :full-affirmative s18r)
            (author :full-affirmative s19c)
            (s19c :partial-affirmative s19g)
            (author :full-affirmative s19t)
            (author :full-affirmative s19a2)
            (author :full-affirmative s19i2)
            (author :full-affirmative s20a)
            (s20a :full-affirmative s20d)
            (author :full-affirmative s21b)
            (author :full-affirmative s21k)
            (s21k :full-affirmative s21l)
            (author :full-affirmative s21t)
            (author :full-affirmative s21d2)
            (author :full-affirmative s21l2)
            (author :full-affirmative s22b)
            (author :full-affirmative s22k)
            (author :full-affirmative s23b)
            (author :full-affirmative s23o)
            (author :full-affirmative s24b)
            (author :full-affirmative s24q)
            (author :full-affirmative s25a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26m)
            (author :full-affirmative s27b)
            (author :full-affirmative s27o)
            (author :full-affirmative s27s)
            (author :full-affirmative s27w)
            (author :full-affirmative s27g2)
            (author :full-affirmative s27l2)
            (author :full-affirmative s28b)
            (s28b :unspecified s28j)
            (author :full-affirmative s28o)
            (author :full-affirmative s28f2)
            (s28f2 :unspecified s28h2)
            (author :full-affirmative s28k2)
            (s28k2 :unspecified s28n2)
            (author :full-affirmative s29b)
            (s29b :unspecified s29e)
            (author :full-affirmative s29n)
            (author :full-affirmative s29d2)
            (author :full-affirmative s29h2)
            (author :full-affirmative s29m2))
    :coref ((s1f :same-entity s3c)
            (s3c :same-entity s11c)
            (s11c :same-entity s12h)
            (s12h :same-entity s13b)
            (s13b :same-entity s20b)
            (s20b :same-entity s24l)
            (s24l :same-entity s29c)
            (s1o :same-event s3f2)
            (s3f2 :same-event s13p)
            (s13p :same-event s21m)
            (s21m :same-event s29y2)
            (s1e :same-entity s14q)
            (s14q :same-entity s15p)
            (s15p :same-entity s17c2)
            (s1p :same-entity s12c)
            (s12c :same-entity s15h)
            (s2e :same-entity s17x)
            (s17x :same-entity s24e)
            (s1d :same-event s2b)
            (s3m2 :same-entity s4d)
            (s1k :same-entity s3h)
            (s3h :same-entity s6c)
            (s6c :same-entity s7k)
            (s7k :same-entity s8c2)
            (s8c2 :same-entity s9f)
            (s9f :same-entity s10h)
            (s3e :same-event s29e2)
            (s15i :same-entity s16q)
            (s15w :same-entity s16d)
            (s16d :same-entity s17r)
            (s5k :same-entity s6m)
            (s6m :same-entity s8k))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1x14 / 案
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x15 / 遇袭-00
                :ARG0 (s1x16 / 车队
                    :possessor-of (s1i6 / international-organization
                        :name (s1n7 / name
                            :op1 "世界"
                            :op2 "中央"
                            :op3 "厨房")))
                :place (s1l / local-region
                    :name (s1n / name
                        :op1 "加沙"))
                :aspect performance)))
    :ARG2 (s1x4 / 事件
        :mod (s1x / 空袭-01
            :ARG0 (s1a / armed-organization
                :name (s1n3 / name
                    :op1 "国防军")
                :possessor-of (s1c / country
                    :name (s1n2 / name
                        :op1 "以色列")))
            :ARG1 (s1x2 / 车队
                :possessor-of (s1i4 / international-organization
                    :name (s1n4 / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")
                    :ARG1-of (s1i5 / identity-91
                        :ARG2 (s1x6 / 组织
                            :mod (s1x7 / 人道主义)))))
            :instrument (s1x5 / 无人机)
            :frequency 3
            :manner (s1x3 / 连续)
            :temporal (s1t / temporal-quantity
                :year 2024
                :month 4
                :day 1
                :dayperiod (s1x8 / 晚))
            :temporal (s1x9 / 提供-01
                :ARG0 s1i4
                :ARG1 (s1x10 / 援助-01
                    :ARG1 (s1x11 / 粮食)
                    :mod (s1x12 / 人道)
                    :aspect process)
                :place (s1c2 / city
                    :name (s1n5 / name
                        :op1 "代尔拜莱赫")
                    :part (s1x13 / 中部
                        :part (s1l2 / local-region
                            :name (s1n6 / name
                                :op1 "加沙"
                                :op2 "地带"))))
                :aspect activity)
            :aspect performance
            :unit (s1x17 / 次)))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2x4 / 身亡-01
        :ARG0 (s2x6 / 工作者
            :mod (s2x7 / 人道)
            :quant 7
            :unit "名"
            :part (s2x8 / 车队))
        :aspect performance)
    :ARG2 (s2x2 / 袭击-01
        :mod (s2x / 这场)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3i2 / international-organization
            :name (s3n / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房")
            :polarity -)
        :ARG1 (s3x2 / 暂停-01
            :ARG1 (s3x3 / 行动-01
                :mod (s3x4 / 人道)
                :mod (s3x18 / 援助-01)
                :place (s3l / local-region
                    :name (s3n2 / name
                        :op1 "加沙"
                        :op2 "地带"))
                :possessor s3i2)
            :aspect performance)
        :aspect performance)
    :op2 (s3x5 / 指出-01
        :ARG0 s3i2
        :ARG1 (s3x6 / 饶恕-01
            :ARG1 (s3x7 / 行为
                :ARG1-of (s3i3 / identity-91
                    :ARG2 (s3a2 / and
                        :op1 (s3x8 / 作为-02
                            :ARG0 (s3x9 / 粮食)
                            :ARG1 (s3x10 / 武器
                                :mod (s3x20 / 战争))
                            :aspect state)
                        :op2 (s3x21 / 袭击-01
                            :ARG1 (s3x22 / 援助者
                                :mod (s3x23 / 人道))
                            :aspect performance))))
            :aspect state
            :polarity -)
        :aspect performance)
    :op3 (s3a3 / and
        :op1 (s3x11 / 表示-01
            :ARG0 (s3x12 / 领袖
                :possessor-of (s3x13 / 国
                    :mod (s3x14 / 各)
                    :part (s3x26 / 世界)))
            :aspect performance)
        :op2 (s3x15 / 谴责-01
            :ARG0 s3x12
            :ARG1 (s3x24 / 事件
                :ARG1-of (s3i4 / identity-91
                    :ARG2 (s3x25 / 空袭-01
                        :aspect performance)))
            :aspect performance))
    :temporal (s3x16 / 后
        :op1 (s3x17 / 发生-01
            :ARG0 s3x24
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4c / contrast-01
    :op1 (s4a / and
        :op1 (s4x / 承认-01
            :ARG0 (s4c2 / country
                :name (s4n / name
                    :op1 "以色列"))
            :ARG1 (s4x2 / 责任)
            :temporal (s4x3 / 立刻)
            :aspect performance)
        :op2 (s4x4 / 道歉-01
            :ARG0 s4c2
            :aspect performance))
    :op2 (s4x5 / 坚持-01
        :ARG0 s4c2
        :ARG1 (s4i2 / identity-91
            :ARG1 (s4x10 / 空袭-01
                :mod (s4x11 / 这次)
                :aspect performance)
            :ARG2 (s4x6 / 意外
                :mod (s4x12 / 不幸)
                :ARG1-of (s4x13 / 导致-01
                    :ARG0 (s4x14 / 以为-01
                        :ARG0 s4c2
                        :ARG1 (s4x15 / 混入-01
                            :ARG0 (s4x17 / 成员
                                :mod (s4x18 / 武装-01
                                    :aspect performance)
                                :ARG1-of (s4h / have-org-role-92
                                    :ARG2 (s4x19 / 哈马斯)))
                            :ARG1 (s4x20 / 车队)
                            :aspect performance)
                        :manner (s4x16 / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c2 / consecutive
    :op1 (s5x / 发动-01
        :ARG0 (s5a2 / armed-organization
            :name (s5n4 / name
                :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5n3 / name
                :op1 "阿克萨"
                :op2 "洪水"
                :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5x5 / 予以-01
            :ARG0 (s5c / country
                :name (s5n2 / name
                    :op1 "以色列"))
            :ARG1 (s5x6 / 反击-01
                :aspect performance)
            :aspect performance)
        :op2 (s5x4 / 宣战-01
            :ARG0 s5c
            :ARG1 s5a
            :aspect performance))
    :op3 (s5x2 / 爆发-01
        :ARG1 (s5w / war
            :name (s5n / name
                :op1 "以色列"
                :op2 "—"
                :op3 "哈马斯"
                :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 面临-01
    :ARG0 (s6l / local-region
        :name (s6n2 / name
            :op1 "加沙"
            :op2 "地带"))
    :ARG1 (s6x4 / 饥荒
        :mod (s6x5 / 大)
        :mod (s6x6 / 人为))
    :aspect state
    :cause (s6x2 / 缘故
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6x3 / 封锁-01
                :ARG0 (s6c2 / country
                    :name (s6n / name
                        :op1 "以色列"))
                :ARG1 s6l
                :aspect performance)))
    :temporal (s6x7 / 后
        :op1 (s6x8 / 此)))

# ::snt 7
# sentence level graph:
(s7x / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7x4 / 名)
        :ARG0-of (s7x5 / 工作-01
            :aspect habitual
            :place (s7i2 / international-organization
                :name (s7n2 / name
                    :op1 "联合国"
                    :op2 "近东"
                    :op3 "巴勒斯坦"
                    :op4 "难民"
                    :op5 "救济"
                    :op6 "和"
                    :op7 "工程"
                    :op8 "处")
                :ARG1-of (s7x6 / 简称-01
                    :ARG2 (s7u / unrwa)
                    :aspect state)
                :ARG0-of (s7x7 / 提供-01
                    :ARG1 (s7x9 / 援助-01
                        :mod (s7x11 / 人道主义))
                    :ARG2 (s7x8 / 平民
                        :place (s7l / local-region
                            :name (s7n / name
                                :op1 "加沙")))
                    :aspect activity))))
    :mod (s7a / 已)
    :aspect performance
    :temporal (s7x2 / 至
        :op1 (s7d / date-entity
            :year 2024
            :month 4
            :day 2))
    :temporal (s7x3 / 行动-01
        :aspect activity))

# ::snt 8
# sentence level graph:
(s8a2 / and
    :op1 (s8x / 通过-01
        :ARG0 (s8x22 / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8i2 / international-organization
                    :name (s8n5 / name
                        :op1 "联合国"
                        :op2 "国际法院")))
            :ARG0-of (s8x23 / 参与-01
                :ARG1 (s8x24 / 审理-01
                    :ARG1 (s8x25 / 诉-00
                        :ARG0 (s8c / country
                            :name (s8n3 / name
                                :op1 "南非"))
                        :ARG1 (s8c2 / country
                            :name (s8n4 / name
                                :op1 "以色列"))
                        :ARG2 (s8x7 / 犯下-01
                            :ARG0 s8c2
                            :ARG1 (s8x26 / 罪
                                :mod (s8x27 / 灭绝-01
                                    :ARG1 (s8x28 / 种族)
                                    :aspect performance))
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8x21 / 裁决-01
            :aspect performance)
        :mod (s8x31 / 一致)
        :aspect performance)
    :op2 (s8x30 / 要求-02
        :ARG0 s8x22
        :ARG1 s8c2
        :ARG2 (s8a / and
            :op1 (s8x11 / 保证-01
                :ARG1 (s8x12 / 进入-01
                    :ARG0 (s8x16 / 物资
                        :mod (s8x17 / 救援-01
                            :aspect performance))
                    :ARG1 (s8l / local-region
                        :name (s8n2 / name
                            :op1 "加沙"))
                    :ARG1-of (s8x14 / 阻碍-01
                        :mod (s8x15 / 任何)
                        :polarity -
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :op2 (s8x5 / 保证-01
                :ARG1 (s8x6 / 供应-01
                    :ARG1 (s8x8 / 水电
                        :ARG1-of (s8x9 / 需-01
                            :ARG0 (s8x10 / 生活
                                :mod (s8x13 / 基本))
                            :aspect state))
                    :ARG2 s8l
                    :aspect activity)
                :aspect state)
            :op3 (s8x2 / 展开-01
                :ARG1 (s8x3 / 救援-01
                    :mod (s8x4 / 人道主义))
                :aspect activity))
        :aspect performance)
    :temporal (s8t / temporal-quantity
        :quant 3
        :unit (s8x19 / 天)
        :mod (s8x18 / 前
            :op1 (s8x20 / 事发-01)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9x / 写道-01
    :ARG1 (s9a / and-but
        :op1 (s9x7 / 面临-01
            :ARG0 (s9l / local-region
                :name (s9n / name
                    :op1 "加沙"))
            :ARG1 (s9x5 / 危机
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9x6 / 大饥荒)))
            :aspect activity)
        :op2 (s9x4 / 发生-01
            :ARG0 (s9x8 / 大饥荒)
            :ARG1 s9l
            :aspect activity)
        :quote s9x)
    :ARG2 (s9x2 / 裁决-01
        :mod (s9x3 / 临时)
        :aspect performance)
    :aspect state)

# ::snt 10
# sentence level graph:
(s10x11 / 报告-01
    :ARG0 (s10x12 / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10i2 / international-organization
                :name (s10n / name
                    :op1 "联合国"))))
    :ARG1 (s10x / 死亡-01
        :ARG0 (s10o / or
            :op1 (s10x3 / 营养不良-01)
            :op2 (s10x2 / 脱水-01))
        :ARG1 (s10x6 / 人
            :quant 31
            :ARG2-of (s10i3 / include-91
                :ARG1 (s10x4 / 人
                    :quant 27
                    :ARG1-of (s10i4 / identity-91
                        :ARG2 (s10x5 / 儿童)
                        :aspect state))))
        :place (s10l / local-region
            :name (s10n2 / name
                :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a2 / and
    :op1 (s11i2 / identity-91
        :ARG1 (s11i3 / international-organization
            :name (s11n2 / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房"))
        :ARG2 (s11x / 组织
            :ARG1-of (s11x16 / 创办-01
                :ARG0 (s11p / person
                    :name (s11n / name
                        :op1 "何塞"
                        :op2 "·"
                        :op3 "安德烈斯")
                    :ARG1-of (s11h / have-role-91
                        :ARG3 (s11a / and
                            :op1 (s11x17 / 厨师)
                            :op2 (s11x18 / 老板
                                :possessor (s11x21 / 餐馆))
                            :mod (s11x22 / 著名))))
                :aspect performance)
            :mod (s11x20 / 人道主义))
        :aspect state)
    :op2 (s11x2 / 致力于-01
        :ARG0 s11i3
        :ARG1 (s11x3 / 提供-01
            :ARG1 (s11x14 / 援助-01
                :ARG1 (s11x15 / 食品)
                :aspect performance)
            :ARG2 (s11a3 / and
                :op1 (s11x4 / 难民)
                :op2 (s11x6 / 灾民)
                :ARG1-of (s11x5 / 影响-01
                    :ARG0 (s11a4 / and
                        :op1 (s11x9 / 灾害
                            :mod (s11x10 / 自然))
                        :op2 (s11x7 / 冲突
                            :mod (s11x8 / 武装)))
                    :place (s11x11 / 各地
                        :part (s11x12 / 世界))
                    :aspect state))
            :aspect performance)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 开火-01
        :ARG0 (s12x2 / 狙击手
            :part (s12m / armed-organization
                :name (s12n / name
                    :op1 "国防军")
                :possessor-of (s12c2 / country
                    :name (s12n4 / name
                        :op1 "以色列"))))
        :ARG1 (s12x3 / 汽车
            :possessor-of (s12i2 / international-organization
                :name (s12n2 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房")))
        :aspect performance
        :temporal (s12t / temporal-quantity
            :mod (s12x8 / 前
                :op1 (s12x9 / 事发-01
                    :aspect performance))
            :unit (s12x10 / 天)
            :quant (s12x11 / 两)))
    :op2 (s12a2 / and
        :op1 (s12x4 / 投诉-01
            :ARG0 s12i2
            :ARG2 (s12c / country
                :name (s12n3 / name
                    :op1 "以色列"))
            :aspect performance)
        :op2 (s12x5 / 要求-01
            :ARG0 s12i2
            :ARG1 s12c
            :ARG2 (s12x6 / 保障-01
                :ARG1 (s12x7 / 安全
                    :possessor-of (s12x12 / 人员
                        :ARG0-of (s12x13 / 工作-01
                            :mod (s12x14 / 人道)
                            :aspect state)))
                :aspect state)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13i2 / international-organization
        :name (s13n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s13x5 / 粮食
        :quant (s13x2 / 约
            :op1 100)
        :unit (s13x6 / 公吨)
        :ARG1-of (s13x3 / 用于-01
            :ARG2 (s13x4 / 救援-01
                :aspect performance
                :mod (s13x7 / 主义
                    :topic (s13x8 / 人道)))
            :aspect state))
    :source (s13x10 / 货船
        :place (s13x11 / 港口
            :part (s13x9 / 北部
                :part (s13c / country-region
                    :name (s13n2 / name
                        :op1 "加沙"
                        :op2 "地带")))))
    :aspect performance
    :temporal (s13t / temporal-quantity
        :mod (s13x16 / 前
            :op1 (s13x15 / 发生-01
                :ARG0 (s13x12 / 空袭-01
                    :aspect performance)
                :aspect performance))
        :quant (s13x17 / 一)
        :unit (s13x18 / 小时)))

# ::snt 14
# sentence level graph:
(s14c2 / consecutive
    :op1 (s14x / 前往-01
        :ARG0 (s14x15 / 货车
            :unit (s14x16 / 辆)
            :quant 1
            :possessor-of (s14x17 / 组织
                :mod (s14x18 / 该))
            :ARG0-of (s14x19 / 运送-01
                :ARG1 (s14x20 / 物资
                    :mod (s14x21 / 救援-01
                        :aspect process))
                :aspect activity))
        :ARG1 (s14x8 / 仓库
            :ARG0-of (s14x9 / 位于-01
                :ARG1 (s14c / city
                    :name (s14n / name
                        :op1 "代尔拜莱赫"))
                :aspect state)
            :ARG0-of (s14x10 / 用以-01
                :ARG1 (s14x11 / 存放-01
                    :ARG1 (s14x12 / 粮食
                        :mod (s14x13 / 救援-01
                            :aspect process))
                    :aspect activity)
                :aspect state))
        :aspect activity
        :manner (s14x2 / 护送-01
            :ARG0 (s14x3 / 车队
                :quant 1
                :unit (s14x4 / 个)
                :ARG0-of (s14x5 / 组成-01
                    :ARG1 (s14x6 / 汽车
                        :unit (s14x7 / 辆)
                        :quant 3)
                    :aspect state))
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / and
        :op1 (s15x3 / 卸下-01
            :ARG0 (s15x5 / 车队)
            :ARG1 (s15x4 / 粮食)
            :aspect performance)
        :op2 (s15x / 离开-01
            :ARG0 s15x5
            :ARG1 (s15x2 / 仓库)
            :aspect performance))
    :op2 (s15x6 / 命中-01
        :ARG0 (s15x7 / 导弹
            :mod (s15x8 / 无人机)
            :mod (s15x9 / 小型)
            :mod (s15x11 / 制导
                :mod (s15x10 / 精确))
            :possessor-of (s15x20 / 军队
                :possessor-of (s15c2 / country
                    :name (s15n2 / name
                        :op1 "以色列"))))
        :ARG1 (s15x12 / 汽车
            :ord (s15o / ordinal-entity
                :value 1
                :unit (s15x13 / 辆))
            :part s15x5)
        :aspect performance)
    :op3 (s15a2 / and
        :op1 (s15x15 / 移动-01
            :ARG0 (s15x16 / 人员
                :ARG0-of (s15x14 / 存活-01
                    :aspect state))
            :goal (s15x17 / 车
                :ord (s15o2 / ordinal-entity
                    :value 2
                    :unit (s15x18 / 辆))
                :part s15x5)
            :aspect performance
            :purpose (s15x19 / 逃跑-01
                :aspect activity))
        :op2 (s15x21 / 呼救-01
            :ARG0 s15x16
            :ARG1 (s15x23 / 上级)
            :instrument (s15x22 / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 命中-01
        :ARG0 (s16x16 / 导弹)
        :ARG1 (s16x14 / 车
            :ord (s16o / ordinal-entity
                :unit (s16x15 / 辆)
                :value 2))
        :aspect performance
        :temporal (s16x6 / 后
            :op1 (s16x7 / 行驶-01
                :aspect endeavor
                :duration (s16t / temporal-quantity
                    :quant (s16x8 / 数十)
                    :unit (s16x9 / 秒钟)))))
    :op2 (s16x2 / 离-02
        :ARG0 s16x14
        :ARG1 (s16x3 / 位置
            :place-of (s16x10 / 击毁-01
                :ARG1 (s16x17 / 汽车
                    :ord (s16o2 / ordinal-entity
                        :unit (s16x18 / 辆)
                        :value 1))
                :aspect performance))
        :ARG2 (s16d / distance-quantity
            :quant (s16x5 / 约
                :op1 900)
            :unit (s16x4 / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17c / contrast-91
    :op1 (s17m / 移动-01
        :ARG0 (s17x21 / 幸存者)
        :ARG2 (s17c2 / 汽车
            :ord (s17o / ordinal-entity
                :value 3
                :unit (s17x13 / 辆)))
        :purpose (s17x14 / 继续-01
            :ARG1 (s17x15 / 逃命-01
                :aspect endeavor)
            :aspect activity)
        :aspect performance)
    :op2 (s17c4 / consecutive
        :op1 (s17x16 / 遭到-01
            :ARG0 s17c2
            :ARG1 (s17x / 袭击-01
                :ARG0 (s17x12 / 无人机)
                :ord (s17o2 / ordinal-entity
                    :unit (s17x6 / 次)
                    :value 3)
                :aspect performance)
            :temporal (s17x7 / 后
                :op1 (s17x8 / 驶离-01
                    :ARG2 (s17x9 / 地点
                        :place-of (s17x10 / 袭击-01
                            :ARG1 (s17x11 / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2
                                    :unit (s17x17 / 辆)))
                            :aspect performance))
                    :extent (s17d / distance-quantity
                        :unit (s17x18 / 公里)
                        :quant (s17x19 / 约
                            :op1 1.6))
                    :aspect performance))
            :aspect performance)
        :op2 (s17x2 / 身亡-01
            :ARG0 (s17x3 / 工作者
                :quant 7
                :unit (s17x4 / 名)
                :part (s17x5 / 车队)
                :mod (s17x20 / 人道))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 长达-01
        :ARG0 (s18x2 / 距离
            :mod (s18x4 / 整个)
            :extent-of (s18x3 / 逃离-01
                :ARG1 (s18x15 / 追杀-01
                    :aspect activity)
                :aspect performance))
        :ARG1 (s18d / distance-quantity
            :quant 2.43
            :unit (s18x5 / 公里))
        :aspect state)
    :op2 (s18x6 / 命中-01
        :ARG1 (s18x7 / 车
            :mod (s18x8 / 每一辆
                :mod (s18x16 / 几乎)))
        :manner (s18x10 / 精确)
        :aspect performance
        :temporal (s18x13 / 中
            :op1 (s18x17 / 过程)))
    :op3 (s18x11 / 命中-01
        :ARG1 (s18x12 / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18x9 / 辆)))
        :manner (s18x14 / 直接)
        :aspect performance
        :mode expressive))

# ::snt 19
# sentence level graph:
(s19c / contrast-91
    :op1 (s19x5 / 得到-01
        :ARG0 (s19x2 / 军队
            :possessor-of (s19c3 / country
                :name (s19n3 / name
                    :op1 "以色列")))
        :ARG1 (s19x6 / 情报
            :ARG1-of (s19i2 / identity-91
                :ARG2 (s19x7 / 发现-01
                    :ARG1 (s19a / and
                        :op1 (s19x9 / 混-03
                            :ARG0 (s19x12 / 人员
                                :unit (s19x13 / 名)
                                :quant 1
                                :ARG0-of (s19x14 / 持有-01
                                    :ARG1 (s19x15 / 枪械)
                                    :aspect state)
                                :mod (s19x16 / 武装-01
                                    :aspect performance))
                            :place (s19x10 / 货车
                                :mod (s19x11 / 该))
                            :aspect state)
                        :op2 (s19x17 / 停留-01
                            :ARG0 (s19a2 / and
                                :op1 s19x12
                                :op2 s19x10)
                            :ARG1 (s19x18 / 仓库)
                            :aspect state))
                    :temporal (s19x8 / 当时)
                    :aspect performance)
                :aspect state))
        :ARG1-of (s19i3 / identity-91
            :ARG2 (s19x / 说法
                :ARG1-of (s19h / have-source-91
                    :ARG2 s19x2)))
        :aspect performance)
    :op2 (s19b / but-91
        :op1 (s19x3 / 离开-01
            :ARG0 (s19x19 / 车队
                :possessor-of (s19i4 / international-organization
                    :name (s19n / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")))
            :ARG1 s19x18
            :manner (s19x25 / 按照-01
                :ARG1 (s19x20 / 路线
                    :ARG0-of (s19x21 / 获得-01
                        :ARG1 (s19x24 / 批准-01
                            :aspect performance)
                        :ARG2 s19x2
                        :temporal (s19x22 / 事先)
                        :aspect performance))
                :aspect performance)
            :aspect performance)
        :op2 (s19x4 / 下达-01
            :ARG0 (s19x26 / 部门
                :ARG0-of (s19x29 / 负责-01
                    :ARG1 (s19x30 / 确保-01
                        :ARG1 (s19x23 / 安全-01
                            :ARG0 (s19x31 / 路线
                                :path-of (s19x32 / 行驶-01
                                    :ARG1 s19x19
                                    :aspect activity))
                            :aspect state)
                        :aspect performance)
                    :aspect state))
            :ARG1 (s19x27 / 命令
                :mod (s19x28 / 攻击-01
                    :aspect performance))
            :ARG2 (s19x38 / 操作员
                :mod (s19x39 / 无人机))
            :aspect performance
            :purpose (s19x34 / 确保-01
                :ARG1 (s19x35 / 安全-01
                    :ARG0 (s19x36 / 路线
                        :mod (s19x37 / 交通))
                    :aspect state)
                :aspect performance))))

# ::snt 20
# sentence level graph:
(s20x / 指出-01
    :ARG0 (s20i2 / international-organization
        :name (s20n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20x2 / 印有-01
            :ARG0 (s20x12 / 标志
                :possessor-of (s20x13 / 团体
                    :mod (s20x22 / 该)))
            :ARG1 (s20a / and
                :op1 (s20x11 / 车顶)
                :op2 (s20x10 / 侧面)
                :possessor-of (s20x20 / 汽车
                    :part-of (s20x21 / 车队)))
            :manner (s20x23 / 清楚)
            :aspect state)
        :ARG2 (s20x3 / 发动-01
            :ARG0 (s20x19 / 军队
                :possessor-of (s20c / country
                    :name (s20n2 / name
                        :op1 "以色列")))
            :ARG1 (s20x17 / 袭击-01
                :ARG1 (s20x18 / 车队)
                :aspect performance)
            :aspect performance
            :place (s20x14 / 去冲突地带
                :ARG1-of (s20x4 / 控制-01
                    :ARG0 s20x19
                    :aspect state)
                :ARG1-of (s20i3 / identity-91
                    :ARG2 (s20d / deconflicted-zone)))))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x2 / 分析-01
        :ARG0 (s21o2 / organization
            :name (s21n2 / name
                :op1 "啤令猫")
            :ARG1-of (s21i2 / identity-91
                :ARG2 (s21x7 / 组织
                    :mod (s21a2 / and
                        :op1 (s21x8 / 调查-01
                            :aspect process)
                        :op2 (s21x9 / 报导-01
                            :aspect process)))))
        :ARG1 (s21x3 / 影像)
        :aspect performance)
    :op2 (s21x4 / 报导-01
        :ARG0 s21o2
        :ARG1 (s21e / exist-91
            :ARG1 (s21x / 空袭-01
                :mod (s21x5 / 这次)
                :ARG2-of (s21i3 / include-91
                    :ARG1 (s21a3 / and
                        :op1 (s21x12 / 空袭-01
                            :ord (s21o / ordinal-entity
                                :value 1)
                            :place (s21g / geographical-coordinate-entity
                                :lat 31.4118
                                :long 34.3231)
                            :aspect performance)
                        :op2 (s21i5 / implicit-predicate
                            :ord (s21o3 / ordinal-entity
                                :value 2)
                            :place (s21g2 / geographical-coordinate-entity
                                :lat 31.4168
                                :long 34.3290)
                            :aspect performance)
                        :op3 (s21i6 / implicit-predicate
                            :ord (s21o4 / ordinal-entity
                                :value 3)
                            :place (s21g3 / geographical-coordinate-entity
                                :lat 31.4005
                                :long 34.3115)
                            :aspect performance)))
                :aspect performance)
            :ARG2 (s21x6 / 特征
                :possessor-of (s21c2 / country
                    :name (s21n / name
                        :op1 "以色列"))
                :ARG1-of (s21i4 / identity-91
                    :ARG2 (s21x10 / 空袭-01
                        :manner (s21x11 / 精准)
                        :aspect process))))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG0 (s22x6 / 位置
            :place-of (s22x7 / 空袭-01
                :aspect performance
                :ord (s22o / ordinal-entity
                    :value 2)))
        :ARG1 (s22i2 / implicit-argument
            :ord (s22o2 / ordinal-entity
                :value 1))
        :ARG2 (s22d / distance-quantity
            :quant 800
            :unit "米")
        :aspect state)
    :op2 (s22x5 / 隔-00
        :ARG0 (s22i3 / implicit-argument
            :place-of (s22x4 / 空袭-01
                :aspect performance
                :ord (s22o3 / ordinal-entity
                    :value 3)))
        :ARG1 s22x6
        :ARG2 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22x2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a3 / and
    :op1 (s23x4 / 获-01
        :ARG0 (s23x10 / 道路
            :place-of (s23x12 / 地点
                :place-of (s23x13 / 遇袭-00
                    :ARG1-of (s23h / have-frequency-91
                        :ARG2 2
                        :ord (s23o2 / ordinal-entity
                            :value 1))
                    :aspect performance)))
        :ARG1 (s23x5 / 指定-01
            :ARG0 (s23c / country
                :name (s23n / name
                    :op1 "以色列"))
            :ARG1 (s23x11 / 道路)
            :ARG2 (s23x6 / 道路
                :ARG1-of (s23i5 / identity-91
                    :ARG2 (s23a2 / accessible-road-for-humanitarian-aid))
                :ARG0-of (s23x7 / 可用-01
                    :purpose (s23x8 / 援助-01
                        :aspect performance
                        :mod (s23x9 / 人道主义))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s23h2 / have-place-91
        :ARG1 (s23x3 / 地点
            :place-of (s23x14 / 遇袭-00
                :aspect performance
                :ord (s23o3 / ordinal-entity
                    :value 3)))
        :ARG2 (s23x / 旁边
            :possessor-of (s23x2 / 道路))
        :aspect state)
    :ARG1-of (s23h3 / have-source-91
        :ARG2 (s23i3 / international-organization
            :name (s23n2 / name
                :op1 "联合国"
                :op2 "人道"
                :op3 "事务"
                :op4 "协调"
                :op5 "厅")
            :ARG1-of (s23i4 / identity-91
                :ARG2 (s23o / ocha)))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :op1 (s24x / 移送-01
        :ARG0 (s24o / organization
            :name (s24n3 / name
                :op1 "巴勒斯坦"
                :op2 "红"
                :op3 "新月"
                :op4 "会"))
        :ARG1 (s24x6 / 工作者
            :ARG0-of (s24x9 / 穿着-00
                :ARG1 (s24x10 / 装备
                    :purpose (s24x11 / 保护-01)
                    :aspect process)
                :aspect perfective)
            :quant 7
            :part (s24i2 / international-organization
                :name (s24n4 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :unit (s24x12 / 名)
            :mod (s24x7 / 人道))
        :ARG2 (s24f / facility
            :name (s24n2 / name
                :op1 "舒哈达"
                :op2 "阿克萨"
                :op3 "医院")
            :part (s24c / city
                :name (s24n / name
                    :op1 "代尔拜莱赫")))
        :aspect performance
        :purpose (s24x5 / 抢救-01
            :aspect performance))
    :op2 (s24x2 / 不治身亡-01
        :ARG0 s24x6
        :mod (s24x3 / 全员)
        :aspect performance
        :mod (s24x4 / 最终)))

# ::snt 25
# sentence level graph:
(s25x / 运-02
    :ARG1 (s25x2 / 遗体)
    :ARG2 (s25x3 / 医院
        :part (s25x4 / 南部
            :part (s25l / local-region
                :name (s25n / name
                    :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c4 / contrast-91
    :op1 (s26x / 运回-01
        :ARG1 (s26x2 / 遗体
            :possessor-of (s26x4 / 人员
                :ARG0-of (s26x5 / 工作-01
                    :aspect performance)
                :mod (s26x6 / 外籍)
                :quant 6
                :unit (s26x7 / 名)))
        :ARG2 (s26x8 / 原居国)
        :path (s26c / country
            :name (s26n / name
                :op1 "埃及"))
        :time (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :op2 (s26x3 / 葬-00
        :ARG0 (s26x9 / 雇员
            :mod (s26c3 / country
                :name (s26n3 / name
                    :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n4 / name
                :op1 "加沙"
                :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27i2 / include-91
    :ARG1 (s27a2 / and
        :op1 (s27p / person
            :mod (s27c / country
                :name (s27n / name
                    :op1 "巴勒斯坦"))
            :quant 1
            :ARG0-of (s27x2 / 居-02
                :ARG1 (s27c8 / city
                    :name (s27n9 / name
                        :op1 "拉法")
                    :part (s27x3 / 南部
                        :part (s27l / local-region
                            :name (s27n10 / name
                                :op1 "加沙"))))
                :mod (s27x4 / 原)
                :aspect state))
        :op2 (s27p2 / person
            :quant 1
            :ARG0-of (s27x5 / 来自-01
                :ARG1 (s27c3 / country
                    :name (s27n3 / name
                        :op1 "波兰"))
                :aspect state))
        :op3 (s27p3 / person
            :quant 1
            :ARG0-of (s27x6 / 来自-01
                :ARG1 (s27c4 / country
                    :name (s27n4 / name
                        :op1 "澳大利亚"))
                :aspect state))
        :op4 (s27p4 / person
            :quant 1
            :ARG1-of (s27h / have-91
                :ARG2 (s27x7 / 国籍
                    :mod (s27x8 / 双重)
                    :ARG2-of (s27i3 / include-91
                        :ARG1 (s27a3 / and
                            :op1 (s27n8 / nationality
                                :name (s27n6 / name
                                    :op1 "美国"))
                            :op2 (s27n12 / nationality
                                :name (s27n5 / name
                                    :op1 "加拿大")))))
                :aspect state))
        :op5 (s27p5 / person
            :quant 3
            :ARG0-of (s27x9 / 来自-01
                :ARG1 (s27c7 / country
                    :name (s27n7 / name
                        :op1 "英国"))
                :aspect state)
            :mod (s27x10 / 另外)
            :ARG2-of (s27i4 / include-91
                :ARG1 (s27x11 / 工作者
                    :mod (s27x12 / 人道)
                    :quant 2
                    :ARG0-of (s27x13 / 服役-01
                        :place (s27m / armed-organization
                            :name (s27n11 / name
                                :op1 "英国"
                                :op2 "皇家"
                                :op3 "海军"
                                :op4 "陆战队"))
                        :aspect performance)))))
    :ARG2 (s27x / 遇难者))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 要求-01
        :ARG0 (s28f / 家属
            :possessor-of (s28w / 工作者
                :mod (s28h / 人道)
                :mod (s28n6 / nationality
                    :name (s28n / name
                        :op1 "澳大利亚"))))
        :ARG1 (s28i / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28x3 / 涉及-01
                    :ARG0 (s28x4 / 事件)
                    :ARG1 (s28x6 / 罪行
                        :mod (s28x7 / 战争))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s28a5 / and
        :op1 (s28x5 / 拒绝-01
            :ARG0 (s28x10 / 家属
                :possessor-of (s28x11 / 工作者
                    :mod (s28x12 / 人道)
                    :mod (s28a3 / and
                        :op1 (s28n3 / nationality
                            :name (s28n7 / name
                                :op1 "美国"))
                        :op2 (s28n8 / nationality
                            :name (s28n9 / name
                                :op1 "加拿大")))))
            :ARG1 (s28x8 / 接受-01
                :ARG0 (s28x9 / 道歉-01
                    :ARG0 (s28c / country
                        :name (s28n2 / name
                            :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28a2 / and
            :op1 (s28x19 / 要求-02
                :ARG0 s28x10
                :ARG2 (s28x16 / 展开-01
                    :ARG1 (s28x17 / 调查-01
                        :mod (s28x18 / 独立))
                    :aspect activity)
                :aspect performance)
            :op2 (s28x2 / 要求-02
                :ARG0 s28x10
                :ARG1 (s28c2 / country
                    :name (s28n5 / name
                        :op1 "美国"))
                :ARG2 (s28x13 / 停止-01
                    :ARG0 s28c2
                    :ARG1 (s28x14 / 提供-01
                        :ARG1 (s28x15 / 武器)
                        :ARG2 (s28c3 / country
                            :name (s28n4 / name
                                :op1 "以色列"))
                        :aspect habitual)
                    :aspect performance)
                :aspect performance))))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29x / 计划-01
            :ARG0 (s29i2 / international-organization
                :name (s29n / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :ARG1 (s29c3 / consecutive
                :op1 (s29x2 / 协调-01
                    :aspect endeavor)
                :op2 (s29x3 / 供应-01
                    :ARG1 (s29x5 / 粮食
                        :quant 340
                        :unit "公吨")
                    :ARG2 (s29x4 / 平民
                        :ARG2-of (s29e / exist-91
                            :ARG1 (s29l / local-region
                                :name (s29n2 / name
                                    :op1 "加沙"))))
                    :aspect endeavor))
            :mod (s29x15 / 原本)
            :aspect performance)
        :ARG2 (s29x8 / 折返-01
            :ARG0 (s29x10 / 船队
                :mod (s29x12 / 货船)
                :ARG0-of (s29x17 / 运送-01
                    :ARG1 (s29x11 / 粮食
                        :mod (s29x6 / 救援-01
                            :aspect process))
                    :goal (s29l2 / local-region
                        :name (s29n3 / name
                            :op1 "加沙"))
                    :aspect endeavor))
            :ARG1 (s29c2 / country
                :name (s29n4 / name
                    :op1 "塞浦路斯"))
            :temporal (s29d / date-entity
                :month 4
                :day 3)
            :temporal (s29x9 / 后
                :op1 (s29x13 / 宣布-01
                    :ARG0 s29i2
                    :ARG1 (s29x14 / 暂停-01
                        :ARG1 (s29x21 / 行动-01
                            :mod (s29x22 / 人道主义)
                            :place s29l2)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29c / contrast-91
        :ARG1 (s29i3 / identity-91
            :ARG1 (s29x23 / 粮食
                :quant (s29x24 / 约
                    :op1 240)
                :ARG1-of (s29x25 / 运载-01
                    :ARG0 s29x10
                    :aspect performance))
            :ARG2 (s29x26 / 粮
                :ARG1-of (s29x27 / 援助-01
                    :aspect process)
                :ARG2-of (s29i5 / include-91
                    :ARG1 (s29i6 / implicit-argument
                        :ord (s29o / ordinal-entity
                            :value 2
                            :unit (s29x28 / 批)))))
            :aspect state)
        :ARG2 (s29i4 / identity-91
            :ARG1 (s29i7 / implicit-argument
                :ord (s29o2 / ordinal-entity
                    :value 1
                    :unit (s29x29 / 批次))
                :quant 100
                :unit (s29x30 / 公吨)
                :ARG1-of (s29i8 / include-91
                    :ARG2 s29x26))
            :ARG2 (s29i9 / implicit-argument
                :quant 1
                :unit (s29x31 / 批)
                :ARG1-of (s29x32 / 卸下-01
                    :place (s29x33 / 港口
                        :part (s29x34 / 北部
                            :part s29l2))
                    :temporal (s29x35 / 前
                        :op1 (s29x36 / 事件
                            :ARG1-of (s29i10 / identity-91
                                :ARG2 (s29x37 / 空袭-01
                                    :mod (s29x38 / 本次)
                                    :aspect performance))))
                    :aspect performance)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :contained s1x15)
        (s1x15 :overlap s1x)
        (s1x :overlap s1x9)
        (s1x9 :overlap s1x10)
        (s2x2 :after s2x4)
        (document-creation-time :before s2x2)
        (s3x17 :after s3x)
        (s3x17 :after s3x11)
        (document-creation-time :before s3x17)
        (s3x2 :overlap s3x3)
        (s3x :after s3x2)
        (s3x17 :overlap s3x21)
        (s3x17 :overlap s3x8)
        (s3x :overlap s3x5)
        (s3x5 :overlap s3x6)
        (s3x11 :overlap s3x15)
        (document-creation-time :before s4x)
        (s4x15 :overlap s4x18)
        (s4x :overlap s4x4)
        (s4x4 :overlap s4x5)
        (s4x5 :before s4x14)
        (s4x14 :after s4x15)
        (s4x14 :after s4x13)
        (s4x13 :overlap s4x10)
        (s5x :after s5x5)
        (s5x5 :overlap s5x6)
        (s5x6 :overlap s5x4)
        (s5x4 :overlap s5x2)
        (document-creation-time :before s5d)
        (s5d :contained s5x)
        (document-creation-time :before s6x8)
        (s6x8 :overlap s6x3)
        (s6x8 :after s6x)
        (document-creation-time :before s7d)
        (s7d :before s7x7)
        (s7x7 :overlap s7x9)
        (s7x9 :overlap s7x5)
        (s7x5 :overlap s7x3)
        (s7x5 :after s7x)
        (s8x23 :overlap s8x24)
        (s8x30 :after s8x11)
        (s8x11 :overlap s8x17)
        (s8x11 :after s8x12)
        (s8x11 :overlap s8x5)
        (s8x5 :overlap s8x9)
        (s8x5 :after s8x6)
        (s8x5 :overlap s8x2)
        (s8x2 :overlap s8x3)
        (s8t :before s8x23)
        (s8x24 :before s8x25)
        (s8x25 :before s8x7)
        (s8x7 :overlap s8x27)
        (s8x :overlap s8x21)
        (s8x21 :overlap s8x30)
        (document-creation-time :before s8x20)
        (s8t :contained s8x)
        (document-creation-time :before s9x)
        (s9x :overlap s9x4)
        (s9x :overlap s9x7)
        (document-creation-time :before s10x11)
        (s10x11 :before s10x3)
        (s10x3 :overlap s10x2)
        (s10x2 :after s10x)
        (document-creation-time :before s11x16)
        (s11x16 :after s11x2)
        (s11x2 :overlap s11x3)
        (s11x16 :overlap s11x5)
        (s11x3 :overlap s11x14)
        (s12x :after s12x4)
        (s12x4 :overlap s12x5)
        (s12x5 :after s12x6)
        (document-creation-time :before s12x9)
        (s12x9 :before s12t)
        (s12t :contained s12x)
        (s12x6 :overlap s12x13)
        (s13t :contained s13x)
        (document-creation-time :before s13t)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x4)
        (s13x :after s14x2)
        (s14x2 :overlap s14x)
        (s14x :overlap s14x19)
        (document-creation-time :before s14x19)
        (s14x19 :overlap s14x21)
        (s14x19 :overlap s14x10)
        (s14x10 :overlap s14x11)
        (s14x21 :overlap s14x13)
        (s15x3 :after s15x)
        (s15x :after s15x6)
        (s15x15 :after s15x19)
        (s14x :after s15x3)
        (s15x6 :after s15x14)
        (s15x14 :overlap s15x15)
        (s15x19 :overlap s15x21)
        (s15x19 :overlap s16x7)
        (s16x7 :contained s16x)
        (s16x7 :before s16x10)
        (s17m :after s17x8)
        (s16x :overlap s17x10)
        (s17x8 :after s17x16)
        (s17x16 :after s17x)
        (s17x :after s17x2)
        (s17x15 :after s17x2)
        (s16x :after s17m)
        (s16x :overlap s17x15)
        (s17m :overlap s17x15)
        (document-creation-time :before s18x3)
        (s18x3 :overlap s18x15)
        (s18x15 :overlap s18x6)
        (s18x6 :overlap s18x11)
        (document-creation-time :before s19x5)
        (s19x3 :overlap s19x29)
        (s19x29 :overlap s19x30)
        (s19x30 :overlap s19x32)
        (s19x32 :overlap s19x23)
        (s19x30 :overlap s19x34)
        (s19x34 :overlap s19x35)
        (s19x3 :overlap s19x4)
        (s19x3 :after s19x28)
        (s19x5 :before s19x7)
        (s19x7 :before s19x14)
        (s19x14 :overlap s19x9)
        (s19x14 :overlap s19x16)
        (s19x9 :overlap s19x17)
        (s19x17 :after s19x25)
        (s19x25 :before s19x21)
        (s19x21 :before s19x24)
        (document-creation-time :before s20x)
        (s20x :overlap s20x2)
        (s20x2 :overlap s20x4)
        (s20x4 :overlap s20x3)
        (s20x3 :overlap s20x17)
        (s21x2 :after s21x4)
        (s21x2 :before s21x)
        (s21x :overlap s21e)
        (document-creation-time :overlap s21x8)
        (s21x8 :overlap s21x9)
        (s21x9 :overlap s21x2)
        (s21x :overlap s21x12)
        (s21x :overlap s21i5)
        (s21x :overlap s21i6)
        (s21x :overlap s21x10)
        (document-creation-time :before s22x7)
        (s22x7 :after s22x4)
        (s23x13 :before s23x10)
        (s23x10 :overlap s23x5)
        (s23x13 :after s23x3)
        (document-creation-time :before s23x13)
        (s23x5 :overlap s23x8)
        (s23x5 :after s23x7)
        (document-creation-time :before s24x9)
        (s24x9 :overlap s24x)
        (s24x :after s24x5)
        (s24x5 :after s24x2)
        (document-creation-time :before s25x)
        (document-creation-time :before s26d)
        (s26d :contained s26x)
        (s26x :after s26x3)
        (s26d :before s26x5)
        (document-creation-time :before s27x2)
        (document-creation-time :before s27x13)
        (present-reference :overlap s27x5)
        (present-reference :overlap s27x6)
        (present-reference :overlap s27h)
        (present-reference :overlap s27x9)
        (document-creation-time :before s28x)
        (s28x :before s28x3)
        (document-creation-time :before s28x5)
        (s28x5 :overlap s28x8)
        (s28x8 :before s28x9)
        (s28x :after s28i)
        (s28x19 :after s28x16)
        (s28x16 :overlap s28x17)
        (s28x19 :overlap s28x2)
        (s28x5 :overlap s28x19)
        (s28x2 :after s28x13)
        (s28x13 :overlap s28x14)
        (document-creation-time :before s29x)
        (s29x :after s29x2)
        (s29x2 :after s29x3)
        (s29x :after s29x13)
        (s29x13 :after s29x14)
        (s29x13 :before s29x17)
        (s29x3 :overlap s29x6)
        (s29x13 :after s29d)
        (s29d :contained s29x8)
        (s29x17 :overlap s29x25)
        (s29x6 :overlap s29x27)
        (s29x13 :before s29x37)
        (s29x37 :before s29x32))
    :modal ((root :modal author)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1i2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x2)
        (root :modal author)
        (author :full-negative s3i2)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x21)
        (author :full-negative s3x6)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x25)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x17)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x18)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x13)
        (author :full-affirmative s4i2)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x10)
        (root :modal author)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x27)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x25)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x23)
        (author :full-affirmative s8x21)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x17)
        (author :full-negative s8x14)
        (author :full-affirmative s8x12)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x30)
        (author :full-affirmative s8x18)
        (root :modal author)
        (root :modal author)
        (author :full-negative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x16)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x13)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x12)
        (author :full-affirmative s13x15)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x21)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x9)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x11)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s15x3)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x15)
        (author :full-affirmative s15x19)
        (author :full-affirmative s15x21)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s17x15)
        (author :full-affirmative s17x14)
        (author :full-affirmative s17m)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x10)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s18x15)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s19x14)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x9)
        (author :full-affirmative s19x17)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19i2)
        (author :full-affirmative s19x5)
        (author :full-affirmative s19x24)
        (author :full-affirmative s19x21)
        (author :full-affirmative s19x25)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x32)
        (author :full-affirmative s19x23)
        (author :full-affirmative s19x30)
        (author :full-affirmative s19x29)
        (author :full-affirmative s19x28)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x35)
        (author :full-affirmative s19x34)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20x4)
        (author :full-affirmative s20x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21i5)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s23x13)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x4)
        (author :full-affirmative s23x14)
        (author :full-affirmative s23h2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x9)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s25x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27h)
        (author :full-affirmative s27x9)
        (author :full-affirmative s27x13)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28i)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x19)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x6)
        (author :full-affirmative s29x17)
        (author :full-affirmative s29x14)
        (author :full-affirmative s29x13)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x25)
        (author :full-affirmative s29x27)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29x37)
        (author :full-affirmative s29x32)
        (root :modal author))
    :coref ((s1x :same-event s2x2)
        (s5x2 :same-event s6x8)
        (s4x10 :same-event s8x20)
        (s8x20 :same-event s12x9)
        (s13i2 :same-entity s14x17)
        (s21x :subset-of s22x7)
        (s21x :subset-of s22x4)
        (s21x :same-event s29x37)))

### Differences between run 1 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91; identity-91 :ARG1 案; identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; international-organization :possessor 车队; international-organization; international-organization :name name; identity-91 :ARG2 事件; 事件 :mod 空袭-01; 空袭-01; 空袭-01 :ARG0 armed-organization; name :op1 "国防军"; country :possessor armed-organization ... (40 more)
  you have, the gold does not: and; and :op1 指-01; 指-01; 指-01 :ARG1 案; 遇袭-00 :ARG1 案; 车队 :possessor organization; organization; organization :name name; 指-01 :ARG2 事件; 进行-01 :ARG1 事件; 进行-01; 进行-01 :ARG0 armed-organization; name :op2 "国防军"; 进行-01 :ARG1 空袭 ... (25 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 身亡-01 :ARG0 工作者; 工作者; 工作者 :mod 人道; 工作者 :quant 7; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 这场; 这场; 袭击-01 :aspect performance
  you have, the gold does not: 致使-01; 致使-01 :ARG0 袭击; 袭击; 袭击 :mod 这; 这; 致使-01 :ARG1 者; 者; 工作-01 :ARG0 者; 工作-01; 者 :mod 人道; 者 :quant 7; 者 :unit 名; 名; 者 :possessor 车队 ... (5 more)
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: and :op1 宣布-01; 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; and :op2 指出-01; 指出-01 :ARG0 international-organization; identity-91 :ARG1 行为 ... (21 more)
  you have, the gold does not: consecutive; consecutive :op1 宣布-01; 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 暂停-01 :ARG1 行动; 行动; 行动 :mod 援助; 援助; 援助 :mod 人道; 行动 :possessor organization; 行动 :place local-region; 宣布-01 :temporal 后 ... (27 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; and; and :op1 承认-01; and :op2 道歉-01; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; identity-91 :ARG1 空袭-01; 空袭-01; 空袭-01 :mod 这次; 空袭-01 :aspect performance; 以为-01 :ARG0 country; 成员 :mod 武装-01; 武装-01 ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 consecutive; consecutive; consecutive :op1 承认-01; consecutive :op2 道歉-01; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; identity-91 :ARG1 空袭; 空袭; 空袭 :mod 这次; 以为-01 :ARG0 以方; 成员 :mod 武装; 武装 ... (6 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and
  you have, the gold does not: and :op1 反击-01; 反击-01 :ARG0 方面; 方面; 方面 :mod country; 反击-01 :ARG1 event; 反击-01 :temporal 随即; 随即; 宣战-01 :ARG0 方面; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 面临-01; 面临-01 :mod 正; 正; 面临-01 :temporal 此后; 此后; 面临-01 :aspect process; have-reason-91 :ARG2 and; and; and :op1 封锁-01; 封锁-01 :aspect process; and :op2 等; 等
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; international-organization; international-organization :name name; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG0 international-organization; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道主义; 平民 :place local-region ... (4 more)
  you have, the gold does not: organization :part 人员; organization; organization :name name; 提供-01 :ARG0 organization; 提供-01 :ARG1 援助; 援助; 援助 :mod 人道主义; 平民 :mod local-region; 提供-01 :aspect process; 身亡-01 :place 中; 中; 中 :op1 行动; 行动
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 通过-01 :ARG0 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; 参与-01 :ARG0 法官; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01 ... (37 more)
  you have, the gold does not: 通过-01 :ARG0 官; 官; 官 :mod 法官; 参与-01 :ARG0 官; 审理-01 :ARG1 诉-01; 诉-01; 诉-01 :ARG0 country; 诉-01 :ARG1 country; 诉-01 :ARG2 犯下-01; 罪 :mod 灭绝; 灭绝; 罪 :mod 种族; 审理-01 :aspect process; 参与-01 :aspect process ... (46 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: and-but :op1 面临-01; 面临-01 :ARG1 危机; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; 发生-01 :aspect activity; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG2 中; 中; 中 :op1 裁决; and-but :op1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 危机 :topic 面临-01; 面临-01 :ARG1 大饥荒; 面临-01 :mod 正; 正 ... (8 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; 报告-01 :aspect performance
  you have, the gold does not: and; and :op1 死亡-01; 死亡-01 :mod 已经; 已经; 死亡-01 :reason or; or :op1 营养不良; 营养不良; or :op2 脱水; 脱水; 死亡-01 :source 报告-01; 观察员 :mod organization; organization; organization :name name; and :op2 identity-91
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: identity-91 :ARG1 international-organization; international-organization; international-organization :name name; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; and :op2 致力于-01; 致力于-01; 致力于-01 :ARG0 international-organization ... (15 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; and :op2 致力-01; 致力-01; 致力-01 :ARG0 organization ... (15 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and :op1 开火-01; 开火-01 :ARG0 狙击手; 狙击手; 狙击手 :part armed-organization; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; 开火-01 :temporal temporal-quantity; temporal-quantity :mod 前; 前 :op1 事发-01; 事发-01; 事发-01 :aspect performance ... (18 more)
  you have, the gold does not: consecutive; consecutive :op1 开火-01; 开火-01 :ARG0 手; 手; 狙击-01 :ARG0 手; 狙击-01; 手 :possessor armed-organization; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :mod 曾; 曾; 开火-01 :temporal 前 ... (23 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 粮食 :quant 约; 约; 约 :op1 100; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道 ... (13 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 粮食 :quant 左右; 左右; 左右 :op1 100; 粮食 :purpose 救援; 救援; 救援 :mod 人道主义; 人道主义; 港口 :place 北部; local-region :part 北部; local-region; local-region :name name ... (5 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01 ... (10 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 运送-01 :aspect process; 仓库 :place city; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援; 存放-01 :aspect state; 前往-01 :manner 下; 下; 下 :op1 车队; 组成-01 :ARG1 车队; 组成-01 :ARG0 汽车 ... (5 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; ordinal-entity :unit 辆; 汽车 :part 车队; consecutive :op3 and; 存活-01 :aspect state ... (6 more)
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :mod 精确; 导弹 :possessor 无人机; 无人机 :possessor armed-organization; armed-organization; armed-organization :name name; name :op1 "以军"; 汽车 :unit 辆; 命中-01 :mod 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 and ... (8 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: ordinal-entity :unit 辆; 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十; temporal-quantity :unit 秒钟; and :op2 离-02; 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置; 击毁-01 :place 位置; ordinal-entity :unit 辆; 离-02 :ARG2 distance-quantity; distance-quantity :quant 约 ... (3 more)
  you have, the gold does not: 车 :unit 辆; 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :duration 秒钟; 秒钟 :quant 数十; 行驶-01 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 距离; 距离; 距离 :topic 位置; 击毁-01 :ARG1 位置; 汽车 :unit 辆 ... (7 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 幸存者; 移动-01 :ARG2 汽车; ordinal-entity :unit 辆; 移动-01 :purpose 继续-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01 ... (15 more)
  you have, the gold does not: but-91; but-91 :ARG1 consecutive; consecutive :op1 移动-01; 移动-01 :ARG0 者; 者; 幸存-01 :ARG0 者; 幸存-01; 移动-01 :place 上; 上; 上 :op1 汽车; 汽车 :unit 辆; consecutive :op2 继续-01; 继续-01 :ARG0 者; 逃命-01 :ARG0 者 ... (24 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; ordinal-entity :unit 辆; 命中-01 :mode expressive
  you have, the gold does not: and :op1 达-01; 达-01; 达-01 :ARG0 距离; 距离 :topic 逃离-01; 追杀-01 :aspect process; 逃离-01 :aspect process; 达-01 :ARG1 distance-quantity; 达-01 :aspect state; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 车 :mod 几乎; 命中-01 :mod 都 ... (5 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03 ... (51 more)
  you have, the gold does not: but-91 :ARG1 得到-01; 得到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 称-01 :ARG0 情报; 称-01; 称-01 :ARG1 and; and :op1 发现-01; 发现-01 :ARG1 混入-01; 混入-01; 混入-01 :ARG0 人员; 人员 :mod 武装; 武装 ... (49 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 印有-01 :manner 清楚; 印有-01 :aspect state; but-91 :ARG2 发动-01 ... (19 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; 指出-01 :ARG1 发动-01; 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "以军"; 发动-01 :ARG1 袭击; 袭击; 袭击 :ARG1 车队; 发动-01 :place 地带; 地带; 地带 :mod 去冲突 ... (19 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; 分析-01 :ARG1 影像; 分析-01 :aspect performance; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91 ... (38 more)
  you have, the gold does not: and :op1 and; and :op1 进行-01; 进行-01; 进行-01 :ARG0 organization; 组织 :mod 调查; 调查; 组织 :mod 报导; 报导; 进行-01 :ARG1 分析; 分析; 分析 :mod 影像; 进行-01 :aspect performance; 报导-01 :ARG1 具有-01; 具有-01 ... (70 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00 ... (10 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 and; and; and :op1 位置; 发生-01 :place 位置; 发生-01; 发生-01 :ARG0 空袭; 空袭; 空袭 :ord ordinal-entity; 发生-01 :aspect performance; and :op2 空袭; 空袭; 空袭 :ord ordinal-entity ... (20 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路; identity-91 ... (24 more)
  you have, the gold does not: and :op1 指定-01; 道路 :possessor 地点; 遇袭-00 :ARG1 地点; 地点 :mod 头; 头; 地点 :quant 2; 地点 :unit 次; 次; 道路 :mod 可用; 可用; 可用 :topic 援助; 援助; 援助 :mod 人道主义; 指定-01 :source organization ... (10 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG0 organization; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :quant 7; 工作者 :part international-organization; international-organization ... (15 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 移送-01 :ARG0 association; association; association :name name; 移送-01 :ARG1 者; 者; 工作-01 :ARG0 者; 工作-01; 者 :mod 人道; 者 :quant 7; 者 :unit 名; 者 :possessor organization; 穿着-01 :ARG0 者; 穿着-01 ... (23 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: 运-01; 运-01 :ARG1 遗体; 运-01 :ARG2 医院; 医院 :place 南部; local-region :part 南部; 运-01 :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员
  you have, the gold does not: and; and :op1 运回-01; 遗体 :possessor 人员; 运回-01 :ARG2 国; 国; 国 :mod 原居; 原居; 运回-01 :temporal date-entity; and :op2 葬-00; 葬-00 :ARG1 雇员; 葬-00 :mod 则; 则
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 居-02 :aspect state; and :op2 person; person ... (39 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; include-91 :ARG1 人; include-91 :ARG2 者; 者; 遇难-01 :ARG0 者; 遇难-01; 遇难-01 :aspect performance; identity-91 :ARG2 人; 人; 人 :refer-number plural ... (62 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 工作者 :mod nationality; nationality; nationality :name name; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 要求-01 :aspect performance ... (26 more)
  you have, the gold does not: 家属 :possessor 者; 者; 工作-01 :ARG0 者; 工作-01; 者 :mod 人道; 者 :place country; 要求-02 :ARG1 implicit-argument; implicit-argument; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 涉及-01; 涉及-01 :polarity umr-unknown; and :op2 拒绝-01; 家属 :possessor 者; 者 ... (28 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor ... (56 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :mod local-region; 供应-01 :aspect performance; 协调-01 :aspect performance; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity ... (58 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 空袭-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 暂停-01(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-negative 饶恕-01(s3)) ... (290 more)
  you have, the gold does not: (document-creation-time :overlap 指-01(s1)); (document-creation-time :before 进行-01(s1)); (进行-01(s1) :overlap 提供-01(s1)); (author :full-affirmative 指-01(s1)); (author :full-affirmative 进行-01(s1)); (进行-01(s1) :overlap 致使-01(s2)); (致使-01(s2) :overlap 身亡-01(s2)); (author :full-affirmative 致使-01(s2)); (车队(s1) :same-entity 车队(s2)); (身亡-01(s2) :after 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (指出-01(s3) :overlap 表示-01(s3)); (宣布-01(s3) :full-affirmative 暂停-01(s3)); (指出-01(s3) :full-negative 饶恕-01(s3)); (指出-01(s3) :full-affirmative 作为-01(s3)); (指出-01(s3) :full-affirmative 袭击-01(s3)); (表示-01(s3) :full-affirmative 震惊-01(s3)); (organization(s1) :same-entity organization(s3)); (事件(s1) :same-entity 事件(s3)); (进行-01(s1) :same-event 发生-01(s3)); (local-region(s1) :same-entity local-region(s3)); (谴责-01(s3) :after 承认-01(s4)); (道歉-01(s4) :after 坚持-01(s4)); (坚持-01(s4) :full-affirmative identity-91(s4)); (坚持-01(s4) :full-affirmative 以为-01(s4)); (坚持-01(s4) :full-affirmative 混入-01(s4)); (车队(s2) :same-entity 车队(s4)); (空袭(s1) :same-entity 空袭(s4)) ... (169 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91 :ARG1 案; identity-91 :ARG2 遇袭-00; international-organization :possessor 车队; international-organization; international-organization :name name; 遇袭-00 :place local-region; local-region; local-region :name name; identity-91 :ARG2 事件; 事件 :mod 空袭-01; name :op1 "国防军"; country :possessor armed-organization; country ... (31 more)
  you have, the gold does not: and; and :op1 指-01; 指-01; 指-01 :ARG1 案; 遇袭-00 :ARG1 案; 车队 :possessor organization; organization; organization :name name; identity-91 :ARG1 organization; 遇袭-00 :place location; location; location :name name; 指-01 :ARG2 事件; identity-91 :ARG1 事件 ... (28 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 身亡-01 :ARG0 工作者; 工作者; 工作者 :mod 人道; 工作者 :quant 7; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 致使-01; 致使-01 :ARG0 袭击-01; 致使-01 :ARG2 身亡-01; 身亡-01 :ARG0 者; 者; 工作-01 :ARG0 者; 工作-01; 工作-01 :mod 人道; 者 :quant 7; 者 :unit 名; 名; 者 :mod 全员; 全员; 车队 :part 者 ... (1 more)
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 援助-01; 行动-01 :place local-region; local-region; local-region :name name; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization ... (18 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 暂停-01 :ARG1 行动; 行动; 行动 :mod 人道; 行动 :place location; location; location :name name; 暂停-01 :quote 宣布-01; 宣布-01 :temporal 后; 指出-01 :ARG0 organization; 行为 :mod and ... (16 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 以为-01 :ARG0 country; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; 以为-01 :ARG0 以方; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; 成员 :possessor armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯" ... (5 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and
  you have, the gold does not: and :op1 反击-01; 反击-01 :ARG0 方面; 方面; 方面 :mod country; 反击-01 :ARG1 armed-organization; 反击-01 :temporal 随即; 随即; 宣战-01 :ARG0 方面; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :ARG0 local-region; local-region; local-region :name name; 面临-01 :aspect state; 面临-01 :cause 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :ARG1 local-region; 封锁-01 :aspect performance; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 面临-01; 面临-01 :ARG0 location; location; location :name name; 面临-01 :mod 正; 正; 面临-01 :temporal 此后; 此后; 面临-01 :aspect process; have-reason-91 :ARG2 缘故; 缘故 :example and; and; and :op1 封锁-01 ... (4 more)
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; international-organization; international-organization :name name; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG0 international-organization; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道主义; 平民 :place local-region ... (9 more)
  you have, the gold does not: 工作-01 :ARG0 organization; organization; organization :name name; 提供-01 :ARG0 organization; 提供-01 :ARG1 援助; 援助; 援助 :mod 人道主义; 平民 :mod location; location; location :name name; 提供-01 :aspect state; 工作-01 :aspect state; 身亡-01 :place 中; 中 ... (5 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01 ... (46 more)
  you have, the gold does not: 法官 :mod organization; organization; organization :name name; 审理-01 :ARG0 法官; 审理-01 :ARG1 案; 案; 诉-01 :ARG1 案; 诉-01; 诉-01 :ARG0 country; 诉-01 :ARG1 country; 诉-01 :ARG2 犯下-01; 罪 :mod 种族灭绝; 种族灭绝; 犯下-01 :aspect state ... (49 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 面临-01 :ARG0 local-region; local-region; local-region :name name; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG1 local-region; 发生-01 :aspect activity; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时; 裁决-01 :aspect performance ... (1 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 面临-01 :polarity -; 面临-01 :ARG0 location; location; location :name name; 危机 :mod 大饥荒; 面临-01 :mod 正; 正; 面临-01 :quote 写道-01; 面临-01 :aspect state; 发生-01 :ARG1 location; 发生-01 :mod 正在 ... (4 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; 死亡-01 :place local-region; local-region; local-region :name name
  you have, the gold does not: and; and :op1 死亡-01; 死亡-01 :reason or; or :op1 营养不良; 营养不良; 脱水-01 :aspect process; 死亡-01 :place location; location; location :name name; 死亡-01 :mod 已经; 已经; 死亡-01 :source 报告-01; 观察员 :mod organization; organization ... (2 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: identity-91 :ARG1 international-organization; international-organization; international-organization :name name; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; and :op2 致力于-01; 致力于-01; 致力于-01 :ARG0 international-organization ... (16 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; and :op2 致力-01; 致力-01; 致力-01 :ARG0 organization ... (20 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and :op1 开火-01; 开火-01 :ARG0 狙击手; 狙击手; 狙击手 :part armed-organization; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; 开火-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前 :op1 事发-01; 事发-01 ... (20 more)
  you have, the gold does not: consecutive; consecutive :op1 开火-01; 开火-01 :ARG0 手; 手; 狙击-01 :ARG0 手; 狙击-01; 手 :mod armed-organization; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :mod 曾; 曾; 开火-01 :temporal 前 ... (21 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 粮食 :quant 约; 约; 约 :op1 100; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道 ... (11 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 粮食 :quant 左右; 左右; 左右 :op1 100; 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 北部 :part 港口; location :part 北部; location; location :name name; 卸下-01 :temporal 前 ... (2 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01 :ARG1 city; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 粮食 :mod 救援-01; 救援-01 ... (10 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 运送-01 :aspect habitual; 位于-01 :ARG1 仓库; 位于-01 :ARG2 city; 存放-01 :place 仓库; 粮食 :mod 救援; 救援; 存放-01 :aspect habitual; 组成-01 :ARG1 车队; 组成-01 :ARG2 汽车; 护送-01 :ARG1 货车; 护送-01 :aspect process ... (3 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name; name :op1 "以色列"; ordinal-entity :unit 辆; 汽车 :part 车队; consecutive :op3 and; and ... (10 more)
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :possessor 无人机; 无人机 :possessor 以军; 以军; 汽车 :unit 辆; 命中-01 :temporal 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 移动-01; 移动-01 :ARG1 人员; 存活-01 :aspect performance; 移动-01 :ARG2 车 ... (6 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: ordinal-entity :unit 辆; 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十; temporal-quantity :unit 秒钟; and :op2 离-02; 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置; ordinal-entity :unit 辆; 离-02 :ARG2 distance-quantity; distance-quantity :quant 约; 约 ... (2 more)
  you have, the gold does not: 车 :unit 辆; 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :duration 秒钟; 秒钟 :quant 数十; 行驶-01 :aspect performance; and :op2 相隔-01; 相隔-01; 相隔-01 :ARG1 位置; 命中-01 :place 位置; 命中-01; 命中-01 :ARG1 车; 命中-01 :aspect performance ... (10 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 幸存者; ordinal-entity :unit 辆; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01; ordinal-entity :unit 次; 次 ... (16 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 者; 者; 幸存-01 :ARG0 者; 幸存-01; 汽车 :unit 辆; 逃命-01 :ARG0 者; 逃命-01 :aspect process; 继续-01 :aspect process; but-91 :ARG2 consecutive; consecutive :op1 袭击-01; 袭击-01 :ARG1 者; 袭击-01 :temporal 后 ... (17 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; ordinal-entity :unit 辆; 命中-01 :mode expressive
  you have, the gold does not: and :op1 达-01; 达-01; 达-01 :ARG0 距离; 逃离-01 :ARG1 距离; 追杀-01 :aspect process; 逃离-01 :aspect process; 达-01 :ARG1 distance-quantity; 达-01 :aspect state; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 车 :mod 几乎; 命中-01 :mod 都 ... (6 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03 ... (54 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 称-01 :ARG1 情报; 称-01; 称-01 :ARG2 发现-01; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG1 人员; 人员 :mod 武装; 武装 ... (42 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 印有-01 :manner 清楚; 印有-01 :aspect state; but-91 :ARG2 发动-01 ... (16 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; 指出-01 :ARG1 发动-01; 发动-01 :ARG0 以军; 以军; 发动-01 :place 地带; 地带; 控制-01 :ARG1 地带; 控制-01 :ARG0 以军; 地带 :mod 去冲突; 去冲突; 发动-01 :concession 印-01; 印-01 ... (9 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; organization; organization :name name; name; name :op1 "啤令猫"; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and ... (68 more)
  you have, the gold does not: empty
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument ... (4 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG1 位置; 发生-01 :place 位置; 发生-01; 发生-01 :ARG0 空袭-01; 发生-01 :aspect performance; 相隔-01 :ARG2 空袭-01; 相隔-01 :extent distance-quantity; distance-quantity :unit 米; 米; 相隔-01 :aspect state; and :op2 隔-01; 隔-01 ... (14 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路; identity-91; identity-91 :ARG2 accessible-road-for-humanitarian-aid ... (21 more)
  you have, the gold does not: and :op1 指定-01; 遇袭-00 :ARG1 地点; ordinal-entity :value 2; 可-02 :ARG1 道路; 可-02; 可-02 :ARG2 援助; 援助; 援助 :mod 人道主义; 可-02 :aspect state; 指定-01 :source organization; organization; organization :name name; 遇袭-00 :ARG1 地点; 遇袭-00 :ord ordinal-entity ... (6 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; name :op3 "新月"; name :op4 "会"; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :quant 7; 工作者 :part international-organization ... (19 more)
  you have, the gold does not: but-91 :ARG1 移送-01; name :op3 "新月会"; 移送-01 :ARG1 者; 者; 工作-01 :ARG0 者; 工作-01; 工作-01 :mod 人道; 穿着-01 :ARG0 者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 者 :quant 7; 者 :unit 名 ... (15 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region; local-region; local-region :name name; 运-02 :aspect performance
  you have, the gold does not: 运-01; 运-01 :ARG1 遗体; 运-01 :ARG2 医院; 医院 :place 南部; location :part 南部; location; location :name name; 运-01 :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 原居国; 运回-01 :path country; 运回-01 :time date-entity; 运回-01 :aspect performance; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country ... (7 more)
  you have, the gold does not: and; and :op1 运-01; 运-01; 运-01 :ARG1 遗体; 遗体 :possessor 人员; 运-01 :path country; 运-01 :ARG2 国; 国; 原居-01 :ARG1 国; 原居-01; 原居-01 :ARG0 人员; 原居-01 :aspect state; 运-01 :temporal date-entity; 运-01 :aspect performance ... (9 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; local-region; local-region :name name; 居-02 :mod 原 ... (40 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; include-91 :ARG1 人; include-91 :ARG2 者; 者; 遇难-01 :ARG0 者; 遇难-01; identity-91 :ARG2 人; 人; 人 :mod 巴勒斯坦; 巴勒斯坦 ... (55 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 工作者 :mod nationality; nationality; nationality :name name; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 要求-01 :aspect performance ... (22 more)
  you have, the gold does not: 家属 :possessor 者; 者; 工作-01 :ARG0 者; 工作-01; 工作-01 :mod 人道; 者 :mod 籍; 籍; 籍 :mod country; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 涉及-01; 涉及-01 :polarity umr-unknown; and :op2 拒绝-01; 家属 :possessor 者; 者 ... (32 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; local-region ... (55 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 organization; 粮食 :unit 公吨; 平民 :mod location; location; location :name name; 协调-01 :aspect performance; 计划-01 :aspect state; but-91 :ARG2 and ... (45 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 空袭-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 暂停-01(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)) ... (330 more)
  you have, the gold does not: (document-creation-time :before 空袭-01(s1)); (author :full-affirmative 指-01(s1)); (空袭-01(s1) :overlap 致使-01(s2)); (author :full-affirmative 致使-01(s2)); (遇袭-00(s1) :same-event 袭击-01(s2)); (致使-01(s2) :after 宣布-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (宣布-01(s3) :overlap 谴责-01(s3)); (宣布-01(s3) :full-affirmative 暂停-01(s3)); (指出-01(s3) :full-affirmative 饶恕-01(s3)); (organization(s1) :same-entity organization(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (location(s1) :same-entity location(s3)); (宣布-01(s3) :after 承认-01(s4)); (承认-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :full-affirmative identity-91(s4)); (document-creation-time :before 发动-01(s5)); (发动-01(s5) :after 反击-01(s5)); (反击-01(s5) :after 爆发-01(s5)); (document-creation-time :overlap 面临-01(s6)); (面临-01(s6) :overlap 封锁-01(s6)); (location(s3) :same-entity location(s6)); (country(s5) :same-entity country(s6)); (document-creation-time :before 身亡-01(s7)); (location(s6) :same-entity name(s7)); (document-creation-time :before 通过-01(s8)); (空袭-01(s1) :before 通过-01(s8)); (通过-01(s8) :overlap 要求-02(s8)) ... (98 more)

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
