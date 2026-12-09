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
- Never invent a role name or an entity type. Use only the roles and named-entity types of the specification. Never write `television-network`, `film`, `village`, `statue`, `team` or `place` as an entity type.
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
- 能/可以/可 + V (可 追溯, 可 接收) and 可能 + V → `(author :neutral-affirmative V)`, on the enabling predicate (让-02) when there is one. Write no possible-01 node, and never full- or partial-affirmative.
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
- 比如 X (a noun) → `(implicit-argument :example X)`. A sentence that opens with 如/例如/比如 and gives an example of the previous sentence → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)` (gold doc 11 s20).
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
- In news and wiki text, complements of 要求, 计划 and 致力于 are also `(author :full-affirmative …)` (gold doc 10 s8, s12, s28, s29; doc 12 s14, s15), not `:unspecified`. Never make 指出, 写道, 报导, 称, 宣布 or 认为 a conceiver.
- Senses from news gold doc 10: 长达-01 (ARG0 thing, ARG1 length); 印有-01 (ARG0 the thing printed, ARG1 the surface); 离-02 (ARG0 entity, ARG1 measured from, ARG2 distance); 位于-01 (ARG0 thing, ARG1 place); 用以-01 (ARG0 thing used, ARG1 use); 致力于-01 (one predicate); 运-02 (ARG2 destination); 不治身亡-01; 获 + V (passive) → `(获-01 :ARG0 the undergoer :ARG1 (V-01 …))`.
- 而 X 则 Y, contrasting what two parties did (遗体 运回 …，而 雇员 则 葬 …) → `(contrast-91 :op1 X :op2 Y)` (gold doc 10 s26). Do not use `and` for it.
- 因为/由于 X ，所以 Y (two full clauses with an explicit 所以/因此 before Y) → `(have-cause-91 :ARG1 Y :ARG2 X)` at the root, never have-reason-91 (gold doc 11 s3, s4, s8). With no 所以, keep `:cause X` on Y.
- Modifier words follow the tokenization: words written as separate tokens get one `:mod` each (贞孝 节烈 牌坊 → `(牌坊 :mod (贞孝) :mod (节烈))`); a single token stays one node (贞孝节烈 牌坊 → `:mod (贞孝节烈)`).
- Languages are named entities: 普通话, 粤语, 韩语, 中文 → `(language :name (name :op1 "普通话"))`. Attach them with `:medium`: 以 普通话 广播 → `(广播-01 :medium (language …))`; 中文 电视 → `(电视 :medium (language "中文"))`; 韩语 节目 时段 → `(时段 :mod (节目) :medium (language "韩语"))`. Never write a bare 普通话 node.
- 启播 (start broadcasting) → `(启-01 :ARG0 station :ARG1 (播-01))`, never 启播-00. 总部 设于 X / 并设 Y → `(设-01 :ARG1 总部 :ARG3 X)` / `(设-01 :ARG1 Y)`, not 设有-01 and not `:place`.
- A broadcaster's named channel or program (城市 2 高清 台, Talentvision II, 《 在 加 学 英语 》) → `broadcast-program`, with 《 》 kept as ops. TV stations themselves (城市 电视, 世界 电视) → `company`. `show` stays for drama episodes in plot summaries.
- An abbreviation in parentheses is never a name op. 加拿大 视讯 委员会 （ CRTC ） → `(government-organization :name (name "加拿大" "视讯" "委员会") :ARG1-of (identity-91 :ARG2 (organization :name (name :op1 "CRTC"))))`. （ 简称 「 中文 电视 」 ） → `:ARG1-of (简称-01 :ARG2 (name :op1 "中文" :op2 "电视"))`.
- 位于 as a relative clause on the located thing: 位于 金门 县 的 X → `(X :ARG0-of (位于-01 :ARG1 (county …)))`, never `:ARG1-of`, because the thing is ARG0 and the place is ARG1.
- 认为 (belief, not speech) takes no `:quote` on its content. Content events of 认为 and 宣布 in wiki or news are `(author :full-affirmative …)`.
- 进行 + event noun anywhere (进行 改革, 进行 改组) → the noun's predicate with the subject as its argument (`(改革-01 :ARG1 company)`), with no 进行-01 node.
- Clock times sit inside a date-entity, in 24-hour form when evening or night is clear: 当晚 11 : 30 → `(date-entity :time (h23m30))`; 星期六 11 : 40 → `(date-entity :weekday (星期六) :time (h23m40))`; 每晚 7 : 30 → `:frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30)))`. 同年 秋季 → `(date-entity :year 2001 :season (秋季))`, with the year repeated.

## Edits so far (most recent last)

- applied add: Gold doc 10 s28; matches the guidelines on embedded interrogatives
- applied add: Gold doc 10 s10, s23; the runs used :source
- applied modify: Gold doc 10 kept these whole; the runs split them
- applied add: Gold doc 10 attached every event to author; the runs used unspecified and speaker conceivers
- applied add: Both runs used 达-01, 印-01, 运-01, 致力-01 and identity-91 for distances
- applied add: Gold doc 10 s26 (and s17, s19); the runs wrote and or but-91
- applied add: Both runs wrote have-reason-91 for 由于…所以 in doc 11
- applied add: Run 1 merged separate tokens into one mod throughout doc 11
- applied add: Gold doc 12 wrote every language as a language entity with :medium; run 1 wrote bare nouns
- applied add: Gold doc 12 s1, s2, s3, s6, s7, s23, s24
- applied modify: Gold doc 12 used broadcast-program for TV channels and programs
- applied add: Gold doc 12 s3, s24, s30; the runs wrote show, book or company
- applied add: Run 1 put ( CRTC ) and the whole 简称 aside inside the name ops
- applied modify: Both runs wrote implicit-argument :example for 如 + clause
- applied add: Run 1 wrote :ARG1-of 位于-01 on the located buildings
- applied modify: Gold doc 12 s3 and s5 and doc 11 s16 used neutral-affirmative; the runs wrote full or partial
- applied modify: Run 2 wrote unspecified for 计划 complements in wiki doc 12
- applied add: Both runs put :quote and 认为 as conceiver in doc 11 s24 and s25; run 2 did the same under 宣布
- applied add: Run 2 kept 进行-01 in doc 12 s12 and s17
- applied add: Gold doc 12 s20 and s28; the runs wrote bare clock nodes, h11m30 and 同年 nodes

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
    :op1 (s1i / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "日照")
                :place (s1v / province
                    :name (s1n3 / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1z / 指挥家
            :mod (s1j / 军旅)
            :place (s1k / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1q / 指挥
            :mod (s1q2 / 一级)
            :mod (s1q3 / 国家))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1j2 / 军衔
            :mod (s1s3 / 少将
                :mod (s1l / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1x / and
            :op1 (s1s / school
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1s2 / school
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1d / 考入-01
        :ARG0 s1p
        :ARG1 (s1m / social-group
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1t / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2x / and
            :op1 (s2y / 演奏员
                :part-of (s2o / social-group
                    :name (s2n / name :op1 "解放军" :op2 "军乐团")))
            :op2 (s2z / 指挥)
            :op3 (s2d2 / 队长
                :mod (s2m / 乐队))
            :op4 (s2t2 / 团长
                :mod (s2f / 副))
            :op5 (s2t3 / 团长))
        :temporal (s2j / 间
            :op1 (s2u / 至
                :op1 (s2d / date-entity :year 1990)
                :op2 (s2e / date-entity :year 2011 :month 7)))
        :aspect performance)
    :op2 (s2r2 / 任-01
        :ARG0 s2i
        :ARG1 (s2g / 总监
            :mod (s2m2 / 音乐)
            :part-of s2o)
        :temporal (s2k / 现)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3x / and
            :op1 (s3w / 委员
                :part-of (s3o / political-organization
                    :name (s3n / name :op1 "全国" :op2 "政协")
                    :ord (s3q / ordinal-entity :value 11)))
            :op2 (s3w2 / 委员
                :part-of s3o
                :ord (s3q2 / ordinal-entity :value 12))
            :op3 (s3w3 / 委员
                :part-of (s3o2 / organization
                    :name (s3n2 / name :op1 "全国" :op2 "文联")))
            :op4 (s3w4 / 主席
                :part-of (s3o3 / association
                    :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会")))
            :op5 (s3w5 / 理事
                :part-of (s3o4 / association
                    :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))))
        :temporal (s3t / 同时)
        :mod (s3m / 也)
        :aspect state)
    :op2 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3t2 / 特殊)
            :mod (s3z / 政府)
            :ARG1-of (s3d / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :reason (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥
            :mod (s4y / 演奏-01
                :ARG1 (s4g / 国歌)
                :aspect performance)
            :part-of (s4h / 活动
                :mod (s4q / 庆典)
                :mod (s4w / 重大)
                :mod (s4c / 国家)))
        :mod (s4m / 曾)
        :frequency (s4f / 多次)
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5z / 提案-01
            :ARG1 (s5l / 立法-01
                :ARG1 (s5g / 国歌)
                :aspect performance)
            :aspect performance)
        :temporal (s5h / 后
            :op1 (s5d / 当选-01
                :ARG0 s5p
                :ARG1 (s5w / 委员
                    :part-of (s5o / political-organization
                        :name (s5n / name :op1 "全国" :op2 "政协")))
                :temporal (s5y / date-entity :year 2008)
                :aspect performance))
        :duration (s5u / temporal-quantity :quant 10 :unit (s5u2 / 年))
        :manner (s5c / 连续)
        :mod (s5m / 都)
        :place (s5s / 上
            :op1 (s5h2 / 会议
                :mod (s5o2 / 全国政协)))
        :aspect performance)
    :op2 (s5b / 成为-01
        :ARG0 s5p
        :ARG1 (s5r / 人
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :ARG1 (s5g2 / 国歌)
                    :aspect performance)
                :aspect performance)
            :mod (s5i / 主要))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 出生-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6y / city
            :name (s6n2 / name :op1 "日照")
            :place (s6v / province
                :name (s6n3 / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6k / city
            :name (s6n4 / name :op1 "高密"))
        :aspect process)
    :op3 (s6x / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7c / consecutive
    :op1 (s7a / 参加-01
        :ARG0 (s7p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7d / 队
            :mod (s7x / 宣传)
            :possessor (s7s / 学校))
        :temporal (s7t / 时
            :op1 (s7n / and
                :op1 (s7g / 年级
                    :ord (s7o / ordinal-entity :value 3))
                :op2 (s7g2 / 年级
                    :ord (s7o2 / ordinal-entity :value 4))
                :mod (s7e / 小学)))
        :aspect performance)
    :op2 (s7b / 开始-01
        :ARG0 s7p
        :ARG1 (s7z / 自学-01
            :ARG0 s7p
            :ARG1 (s7y / 乐器
                :mod (s7m / 民族)
                :example (s7l / and
                    :op1 (s7j / 竹笛)
                    :op2 (s7k / 口琴)
                    :op3 (s7r / 二胡)
                    :op4 (s7q / 等)))
            :aspect process)
        :aspect performance)
    :op3 (s7f / 演奏-01
        :ARG0 s7p
        :ARG1 (s7h / and
            :op1 (s7i / 语录歌)
            :op2 (s7i2 / 片段
                :mod (s7u / 样板戏)))
        :instrument (s7v / 乐器 :quant (s7w / 一些))
        :mod (s7m2 / 已经)
        :temporal (s7t2 / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8w / 为主-01
        :ARG0 (s8a / and
            :op1 (s8x / 学习-01
                :ARG0 (s8p / person :refer-person 3rd :refer-number singular)
                :ARG1 (s8m / 音乐)
                :aspect process)
            :op2 (s8y / 了解-01
                :ARG0 s8p
                :ARG1 s8m
                :aspect process))
        :ARG1 (s8z / 摸索
            :possessor (s8s / 自己))
        :mod (s8i / 主要)
        :temporal (s8t / 幼年)
        :aspect state)
    :op2 (s8d / 尽显-00
        :ARG1 (s8g / 天赋
            :mod (s8m2 / 音乐)
            :possessor s8p)
        :temporal (s8t2 / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9a / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age 13)
        :ARG1 (s9g / 年龄)
        :temporal (s9t / 底
            :part-of (s9d / date-entity :year 1968))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :purpose (s9j / 参加-01
            :ARG0 s9p
            :ARG1 (s9z / 兵
                :mod (s9m / 工程))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s10a / and
            :op1 (s10x / 体检)
            :op2 (s10y / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :polarity -
        :ARG1 s10p
        :reason (s10m / 满-01
            :polarity -
            :ARG0 s10p
            :ARG1 (s10r / 要求
                :mod (s10g / 年龄))
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11z / 招生-01
        :ARG0 (s11o / social-group
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11s / province
            :name (s11n2 / name :op1 "山东"))
        :temporal (s11t / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11k / city
            :name (s11n3 / name :op1 "高密")
            :mod (s11w / 整个))
        :ARG2 (s11m / 名额 :quant 8 :unit (s11u / 个))
        :mod (s11j / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / have-reason-91
        :ARG1 (s12x / 入选-01
            :polarity -
            :ARG0 (s12p / individual-person
                :name (s12n / name :op1 "于海"))
            :aspect performance)
        :ARG2 (s12d / 导致-01
            :ARG0 (s12k / 咳嗽-01
                :ARG0 s12p
                :aspect process)
            :ARG1 (s12e / exist-91
                :ARG1 (s12f / 肺部
                    :part-of s12p)
                :ARG2 (s12g / 钙化点)
                :aspect state)
            :aspect performance))
    :ARG2 (s12r2 / have-reason-91
        :ARG1 (s12j / 接到-01
            :ARG0 s12p
            :ARG1 (s12t / 通知-01
                :ARG1 (s12l / 让-02
                    :ARG0 s12t
                    :ARG1 s12p
                    :ARG2 (s12y / 体检-01
                        :ARG0 s12p
                        :mod (s12z / 再次)
                        :aspect performance)
                    :aspect state)
                :aspect performance)
            :temporal (s12h / 后
                :op1 (s12q / 时间 :quant (s12c / 数) :unit (s12u / 天)))
            :aspect performance)
        :ARG2 (s12v / 空缺-01
            :ARG1 (s12m / 名额 :quant 1 :unit (s12w / 个))
            :place (s12o / 县
                :mod (s12i / 临))
            :aspect state)))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13a / 通过-03
        :ARG0 (s13p / person :refer-person 3rd :refer-number singular
            :ARG0-of (s13m / 满-01
                :polarity -
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :temporal (s13t / 当时)
                :aspect state))
        :ARG1 (s13x / 体检)
        :manner (s13s / 顺利)
        :temporal (s13h / 后来)
        :aspect performance)
    :op2 (s13b / 考入-01
        :ARG0 s13p
        :ARG1 (s13o / social-group
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :reason (s13r / 凭借-01
            :ARG1 (s13d / and
                :op1 (s13e / 努力 :possessor s13p)
                :op2 (s13f / 天赋 :possessor s13p))
            :aspect state)
        :mod (s13z / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14k / 开始-01
    :ARG0 (s14p / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14x / 学习-01
        :ARG0 s14p
        :ARG1 (s14m / 音乐)
        :manner (s14z / 正式)
        :aspect process)
    :mod (s14c / 才)
    :temporal (s14h / 后
        :op1 (s14d / 考入-01
            :ARG0 s14p
            :ARG1 (s14o / social-group
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :polarity -
    :ARG0 (s15p / person :refer-person 3rd :refer-number singular)
    :undergoer (s15x / 乐器
        :mod (s15y / 西洋))
    :mod (s15w / 完全)
    :temporal (s15t / 前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15h / 家乡)
            :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16c / 吹奏-01
        :ARG0 (s16p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s16d / 单簧管)
        :aspect activity)
    :ARG2 s16p
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16o / social-group
                :name (s16n / name :op1 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17r / have-reason-91
        :ARG1 (s17e / exist-91
            :ARG1 (s17x / 学员
                :part-of (s17o / social-group
                    :name (s17n / name :op1 "解放军" :op2 "军乐团")))
            :ARG2 (s17t / 时间
                :mod (s17z / 专业)
                :mod (s17y / 学习)
                :quant (s17q / 不到
                    :op1 (s17w / temporal-quantity :quant 1 :unit (s17u / 小时))))
            :frequency (s17f / 每天)
            :mod (s17m / 只)
            :aspect state)
        :ARG2 (s17c / 处于-01
            :ARG0 s17o
            :ARG1 (s17h / 时期
                :mod (s17k / 文化大革命))
            :temporal (s17d / 当年)
            :aspect state))
    :ARG2 (s17a / and
        :op1 (s17l / 练习-01
            :ARG0 (s17p / person :refer-person 3rd :refer-number singular)
            :ARG1 (s17g / 单簧管)
            :temporal (s17s / 时间
                :ARG1-of (s17v / 休息-01
                    :ARG0 (s17i / 人 :mod (s17j / 别))
                    :aspect activity))
            :manner (s17a2 / 偷偷)
            :mod (s17m2 / 也)
            :aspect habitual)
        :op2 (s17l2 / 学习-01
            :ARG0 s17p
            :ARG1 (s17a3 / and
                :op1 (s17y2 / 视唱练耳)
                :op2 (s17y3 / 理论 :mod (s17m3 / 音乐)))
            :aspect habitual)))

# ::snt 18
# sentence level graph:
(s18g / 掌握-01
    :ARG0 (s18p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :part-of (s18x / 乐器
            :mod (s18w / 西洋)))
    :reason (s18r / 凭借-01
        :ARG1 (s18a / and
            :op1 (s18q / 勤奋)
            :op2 (s18z / 悟性))
        :aspect state)
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19a / 脱颖而出-01
        :ARG0 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :place (s19z / 中
            :op1 (s19k / 考核
                :temporal (s19t / 之后)))
        :aspect performance)
    :op2 (s19b / 进入-01
        :ARG0 s19p
        :ARG1 (s19j / 阶段
            :mod (s19x / 学习-01
                :place (s19y / 院校)
                :aspect process)
            :mod (s19m / and
                :op1 (s19e / 正规)
                :op2 (s19f / 紧张)))
        :temporal (s19t2 / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / consecutive
    :op1 (s20r / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20x / and
            :op1 (s20y / 演奏员
                :part-of (s20o / social-group
                    :name (s20n2 / name :op1 "解放军" :op2 "军乐团")))
            :op2 (s20z / 指挥)
            :op3 (s20d / 队长
                :mod (s20m / 乐队))
            :op4 (s20t / 团长
                :mod (s20f / 副)))
        :temporal (s20j / 间
            :op1 (s20u / 至
                :op1 (s20d1 / date-entity :year 1990)
                :op2 (s20d2 / date-entity :year 2003 :month 3)))
        :manner (s20a / 先后)
        :aspect performance)
    :op2 (s20h / 出任-01
        :ARG0 s20p
        :ARG1 (s20t2 / 团长
            :part-of (s20o2 / social-group
                :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团")))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20k / 担任-01
        :polarity -
        :ARG0 s20p
        :temporal (s20i / 至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :mod (s20g / 再)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21c / consecutive
    :op1 (s21a / 自办-01
        :ARG0 (s21p / implicit-argument)
        :ARG1 (s21x / 学会
            :mod (s21m / 管乐)
            :part-of (s21o / association
                :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会")))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21b / 推举-01
        :ARG1 s21p
        :ARG2 (s21z / 主席
            :ord (s21q / ordinal-entity :value 1))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG0 (s22p / implicit-argument)
    :ARG1 (s22e / event
        :name (s22n / name :op1 "“" :op2 "中国" :op3 "首届" :op4 "非职业" :op5 "优秀" :op6 "管乐" :op7 "团队" :op8 "展演" :op9 "”"))
    :temporal (s22t / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23f / 放到-01
        :ARG0 (s23p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力 :quant (s23q / 更多))
        :ARG2 (s23x / and
            :op1 (s23y / 推广-01
                :ARG1 (s23g / 管乐)
                :aspect process)
            :op2 (s23z / 普及-01
                :ARG1 s23g
                :aspect process))
        :temporal (s23h / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23b / 举办-01
        :ARG0 s23p
        :ARG1 (s23k / 讲座
            :topic (s23l / 普及-01
                :ARG1 (s23m / 音乐)
                :aspect process))
        :place (s23o / 高校 :mod (s23r / 各大))
        :manner (s23s / 先后)
        :aspect performance)
    :op3 (s23c / 演出-01
        :ARG0 s23p
        :place (s23u / and
            :op1 (s23v / 部队)
            :op2 (s23w / 学校)
            :op3 (s23w2 / 机关)
            :op4 (s23w3 / 厂矿)
            :mod (s23w4 / 全国各地))
        :manner (s23t / 带-01
            :ARG0 s23p
            :ARG1 (s23i / 队)
            :aspect performance)
        :frequency (s23e / 经常)
        :mod (s23m2 / 还)
        :aspect habitual)
    :op4 (s23d2 / 欢迎-01
        :ARG1 s23p
        :manner (s23n / 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :ARG0 (s24p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s24x / and
            :op1 (s24y / 执委
                :mod (s24z / 评审)
                :mod (s24j / 资格)
                :part-of (s24k / 系列
                    :mod (s24l / 艺术)
                    :part-of (s24m / 解放军)))
            :op2 (s24d / 主任
                :mod (s24f / 副)))
        :mod (s24h / 还)
        :aspect state)
    :op2 (s24c / 担任-01
        :ARG0 s24p
        :ARG1 (s24e / 评委
            :part-of (s24g / 比赛
                :mod (s24o / 音乐)
                :mod (s24q / 全国性)
                :quant (s24r / 许多)))
        :aspect state)
    :op3 (s24s / 担任-01
        :ARG0 s24p
        :ARG1 (s24t / 评委
            :part-of (s24u / 大赛
                :mod (s24v / 管乐)
                :mod (s24w / 国际)))
        :place (s24i / 国外)
        :frequency (s24n / 多次)
        :aspect performance)
    :op4 (s24z2 / 聘为-01
        :ARG0 (s24ed / government-organization
            :name (s24n2 / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24cm / 常委
            :part-of (s24cc / 委员会
                :mod (s24ar / 艺术)
                :mod (s24ed2 / 教育)
                :mod (s24qg / 全国)))
        :temporal (s24d2 / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25e / implicit-predicate)
    :op2 (s25b / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / individual-person
                :name (s25n / name :op1 "于海"))
            :ARG2 (s25j / 教授
                :mod (s25k / 兼职)
                :part-of (s25u / and
                    :op1 (s25s1 / school
                        :name (s25n2 / name :op1 "北京" :op2 "大学"))
                    :op2 (s25s2 / school
                        :name (s25n3 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                    :op3 (s25s3 / school
                        :name (s25n4 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                    :op4 (s25s4 / 等)
                    :quant (s25q / 十余)
                    :unit (s25t / 所)))
            :mod (s25m / 也)
            :aspect state)
        :op2 (s25c / 策划-01
            :ARG0 s25p
            :ARG1 (s25h / 活动
                :mod (s25l / 大型)
                :example (s25x / and
                    :op1 (s25f1 / festival
                        :name (s25n5 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                    :op2 (s25f2 / festival
                        :name (s25n6 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                    :op3 (s25f3 / event
                        :name (s25n7 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                    :op4 (s25f4 / 等)))
            :aspect performance)
        :op3 (s25d / 担任-01
            :ARG0 s25p
            :ARG1 (s25z / 总监
                :mod (s25y / 艺术))
            :aspect state)))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26a / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :part-of (s26o / political-organization
                :name (s26n2 / name :op1 "全国" :op2 "政协")
                :ord (s26q / ordinal-entity :value 11)))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26b / 进入-01
        :ARG0 s26p
        :ARG1 (s26g / 政界)
        :purpose (s26h / 参政-01
            :ARG0 s26p
            :aspect process)
        :temporal (s26t / 从此)
        :aspect performance)
    :op3 (s26l / 连任-01
        :ARG0 s26p
        :temporal (s26d2 / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s27z / 提案-01
        :ARG1 (s27l / 立法-01
            :ARG1 (s27g / 国歌)
            :aspect performance)
        :aspect performance)
    :temporal (s27h / 后
        :op1 (s27d / 当选-01
            :ARG0 s27p
            :ARG1 (s27w / 委员
                :part-of (s27o / political-organization
                    :name (s27n / name :op1 "全国" :op2 "政协")))
            :temporal (s27y / date-entity :year 2008)
            :aspect performance))
    :duration (s27u / temporal-quantity :quant 10 :unit (s27u2 / 年))
    :manner (s27c / 连续)
    :mod (s27m / 都)
    :place (s27s / 上
        :op1 (s27h2 / 会议
            :mod (s27o2 / 全国政协)))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG0 (s28u / 使用-01
            :ARG1 (s28g / 国歌)
            :quote s28b
            :aspect process)
        :ARG1 (s28l / 乱象
            :quant (s28q / 一些)
            :example (s28e / and
                :op1 (s28d / 改变-01
                    :ARG1 (s28x / and
                        :op1 (s28s / 速度 :possessor (s28g2 / 国歌))
                        :op2 (s28i / 情绪 :possessor s28g2))
                    :manner (s28m / 随意)
                    :quote s28b
                    :aspect performance)
                :op2 (s28f / and
                    :op1 (s28h / 嬉笑-01
                        :quote s28b
                        :aspect activity)
                    :op2 (s28k / 打闹-01
                        :quote s28b
                        :aspect activity)
                    :temporal (s28t2 / 时
                        :op1 (s28y / 演唱-01
                            :ARG1 (s28g3 / 国歌)
                            :quote s28b
                            :aspect activity)))
                :op3 (s28o / 播放-01
                    :ARG1 (s28g4 / 国歌)
                    :place (s28z / 中
                        :op1 (s28w / and
                            :op1 (s28w1 / 婚丧)
                            :op2 (s28w2 / 活动 :mod (s28w3 / 商业))))
                    :quote s28b
                    :aspect performance)))
        :temporal (s28t / 近年来)
        :quote s28b
        :aspect performance)
    :place (s28r / 上
        :op1 (s28v / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29a / 作出-01
    :ARG0 (s29p / 人 :quant (s29q / 一些))
    :ARG1 (s29x / 行为
        :mod (s29m / and
            :op1 (s29n / 尊重-01 :polarity - :aspect state)
            :op2 (s29y / 亵渎-01 :aspect performance)
            :op3 (s29z / 侮辱-01 :aspect performance))
        :example (s29e / 篡改-01
            :ARG0 (s29p2 / 人 :quant (s29q2 / 一些))
            :ARG1 (s29g / 国歌)
            :ARG2 (s29l / and
                :op1 (s29j / 歌 :mod (s29k / 二奶))
                :op2 (s29i / 歌 :mod (s29h / 炒股))
                :op3 (s29d / 等))
            :aspect performance))
    :mod (s29s / 还有)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30j / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30b / 变动 :quant (s30q / 几) :unit (s30u / 次))
        :place (s30s / 上 :op1 (s30h / 历史))
        :aspect performance)
    :op2 (s30t / 统一-01
        :polarity -
        :ARG1 (s30v / 版本 :mod (s30l / 乐谱))
        :aspect state)
    :op3 (s30e / exist-91
        :polarity -
        :ARG2 (s30x / 标准
            :ARG1-of (s30y / 统一-01 :aspect state))
        :topic (s30f / 方面
            :part-of (s30m / and
                :op1 (s30n / 速度 :mod (s30z / 唱奏))
                :op2 (s30o / 力度)
                :op3 (s30d / 等)))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31c / consecutive
    :op1 (s31a / 看到-01
        :ARG0 (s31p / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31x / 新闻
            :ARG1-of (s31i / identity-91
                :ARG2 (s31f / 发现-01
                    :ARG0 (s31m / 音乐家
                        :mod (s31o / 老)
                        :age (s31g / 多 :op1 70)
                        :quant 1 :unit (s31u / 位))
                    :ARG1 (s31e / exist-91
                        :ARG1 (s31v / 版本
                            :mod (s31w / 曲谱
                                :part-of (s31k / 国歌))
                            :quant 1 :unit (s31u2 / 个)
                            :ARG1-of (s31y / 引用-01
                                :place (s31z / 中 :op1 (s31r / 报道-01
                                    :ARG0 (s31md / 媒体)
                                    :aspect performance))
                                :aspect performance))
                        :ARG2 (s31h / 错误 :quant (s31q / 几十) :unit (s31u3 / 处))
                        :aspect state)
                    :aspect performance)
                :aspect state))
        :temporal (s31t / 时
            :op1 (s31j / 提交-01
                :ARG1 (s31d / 草案
                    :mod (s31l / law
                        :name (s31n2 / name :op1 "国歌法")))
                :ARG2 (s31o2 / 委员会
                    :mod (s31c2 / 常委会)
                    :part-of (s31g2 / government-organization
                        :name (s31n3 / name :op1 "全国" :op2 "人大")))
                :purpose (s31s / 初审-01 :aspect performance)
                :temporal (s31d2 / date-entity :year 2017 :month 6)
                :aspect performance))
        :aspect performance)
    :op2 (s31b / 表示-01
        :ARG0 s31p
        :ARG1 (s31z2 / 应该-01
            :polarity -
            :ARG0 (s31x2 / 现象 :mod (s31t3 / 这些))
            :mod (s31t4 / 太)
            :mod (s31t5 / 都)
            :quote s31b
            :aspect state)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s32c / 存在-01
        :ARG0 (s32x / 意识
            :mod (s32e / 教育)
            :possessor (s32g / 国歌))
        :ARG1 (s32w / 问题)
        :mod (s32m / 也)
        :temporal (s32t / 当时)
        :quote s32b
        :aspect state)
    :mod (s32m2 / 还)
    :temporal (s32h / 时
        :op1 (s32f / 发表-01
            :ARG0 s32p
            :ARG1 (s32z / 文章)
            :medium (s32n / newspaper
                :name (s32n2 / name :op1 "《" :op2 "中国" :op3 "艺术" :op4 "报" :op5 "》"))
            :aspect performance))
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / 认为-01
    :ARG0 (s33p / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33r / have-reason-91
        :ARG1 (s33l / 立法-01
            :purpose (s33b / 保护-01
                :ARG1 (s33g / 国歌)
                :aspect process)
            :quote s33a
            :aspect performance)
        :ARG2 (s33c / and
            :op1 (s33i / identity-91
                :ARG1 (s33g2 / 国歌)
                :ARG2 (s33s / 声音
                    :possessor (s33k / 国家)
                    :ord (s33o / ordinal-entity :value 1))
                :quote s33a
                :aspect state)
            :op2 (s33i2 / identity-91
                :ARG1 s33g2
                :ARG2 (s33z / 标志
                    :possessor (s33s2 / 声音 :possessor (s33k2 / 国家)))
                :quote s33a
                :aspect state)
            :op3 (s33h / 保护-01
                :ARG0 (s33f / 法律)
                :ARG1 (s33g3 / 国歌)
                :quote s33a
                :aspect state)))
    :reason (s33t / thing :refer-person 3rd :refer-number singular)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34f / 反映-01
        :ARG1 (s34x / and
            :op1 (s34a / 精神 :mod (s34m / 民族))
            :op2 (s34b / 情结 :mod (s34c / 爱国主义))
            :op3 (s34d / 故事 :mod (s34e / 中国))
            :ARG1-of (s34s / 渗透-01
                :ARG1 (s34g / 国歌)
                :aspect state))
        :medium (s34l / 立法-01
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35b / 通过-01
    :ARG0 (s35m / 会议
        :ord (s35o / ordinal-entity :value 3)
        :mod (s35q / 全体)
        :part-of (s35m2 / 会议
            :ord (s35o2 / ordinal-entity :value 29)
            :part-of (s35c / 委员会
                :mod (s35s / 常务)
                :part-of (s35g / government-organization
                    :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会")
                    :ord (s35o3 / ordinal-entity :value 12)))))
    :ARG1 (s35l / law
        :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :manner (s35v / 表决-01
        :ARG0 s35m
        :aspect performance)
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36p / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :ARG1-of (s36i / identity-91
            :ARG2 (s36a / and
                :op1 (s36e / exist-91
                    :ARG1 (s36k / 国歌)
                    :ARG2 (s36s / 故事 :mod (s36z / 中国))
                    :quote s36x
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 (s36k2 / 国歌)
                    :ARG2 (s36s2 / 精神 :mod (s36m / 民族))
                    :quote s36x
                    :aspect state)
                :op3 (s36h / 喝彩-00
                    :ARG0 (s36w / person :refer-person 1st :refer-number plural)
                    :reason (s36l / 立法-01
                        :ARG1 (s36k3 / 国歌 :possessor s36w)
                        :mod (s36f / 终于)
                        :quote s36x
                        :aspect performance)
                    :quote s36x
                    :aspect performance))
            :aspect state))
    :mod (s36y / 也)
    :reason (s36t / thing :refer-person 3rd :refer-number singular)
    :temporal (s36b / 后
        :op1 (s36d / 宣布-01
            :ARG1 (s36c / 通过-01
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37e / implicit-predicate)
    :op2 (s37h / 呼吁-02
        :ARG0 (s37p / individual-person
            :name (s37n / name :op1 "于海"))
        :ARG1 (s37l / 让-02
            :ARG0 (s37i / implicit-argument)
            :ARG1 (s37k / 孩子 :quant (s37q / 更多))
            :ARG2 (s37x / 喜欢-01
                :ARG0 s37k
                :ARG1 (s37y / 艺术 :mod (s37g / 管乐))
                :quote s37h
                :aspect state)
            :quote s37h
            :aspect state)
        :place (s37r / 上 :op1 (s37v / 会))
        :mod (s37m / 也)
        :temporal (s37t / 曾)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 评为-01
        :ARG1 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG2 (s38w / award
            :name (s38n2 / name :op1 "第四届" :op2 "北京" :op3 "十大" :op4 "杰出" :op5 "青年"))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38c / 评选-01
        :ARG0 (s38z / newspaper
            :name (s38n3 / name :op1 "《" :op2 "音乐" :op3 "周报" :op4 "》"))
        :ARG1 (s38y / award
            :name (s38n4 / name :op1 "2009" :op2 "中国" :op3 "音乐" :op4 "年度" :op5 "人物"))
        :ARG2 s38p
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39s / 授予-01
    :ARG0 (s39g / government-organization
        :name (s39n / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39w / award
        :name (s39n2 / name :op1 "“" :op2 "德艺双馨" :op3 "的" :op4 "名师" :op5 "名家" :op6 "”"))
    :ARG2 (s39p / implicit-argument)
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40e / 评价-01
        :ARG0 (s40n / newspaper
            :name (s40n1 / name :op1 "《" :op2 "解放军报" :op3 "》")
            :ARG1-of (s40c / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40p / individual-person
            :name (s40n2 / name :op1 "于海"))
        :medium (s40t / publication
            :name (s40n3 / name :op1 "《" :op2 "军中" :op3 "第一" :op4 "青年" :op5 "指挥" :op6 "》"))
        :mod (s40m / 曾)
        :aspect performance)
    :op2 (s40f / 称-01
        :ARG0 s40n
        :ARG1 (s40x / and
            :op1 (s40y / have-mod-91
                :ARG1 (s40z / 动作 :mod (s40k / 指挥))
                :ARG2 (s40l / and
                    :op1 (s40l1 / 朴实)
                    :op2 (s40l2 / 大方)
                    :op3 (s40l3 / 适度)
                    :op4 (s40l4 / 严谨))
                :quote s40f
                :aspect state)
            :op2 (s40g / exist-91
                :ARG1 (s40h / 中 :op1 (s40r / 柔))
                :ARG2 (s40r2 / 刚)
                :quote s40f
                :aspect state)
            :op3 (s40g2 / exist-91
                :ARG1 (s40h2 / 中 :op1 (s40r3 / 刚))
                :ARG2 (s40r4 / 柔)
                :quote s40f
                :aspect state)
            :op4 (s40i / 闪烁-01
                :ARG0 (s40j / and
                    :op1 (s40j1 / 点)
                    :op2 (s40j2 / 线)
                    :ARG1-of (s40v / 运行-01
                        :ARG0 (s40b / 指挥棒 :possessor s40p)
                        :aspect process))
                :ARG1 (s40q / and
                    :op1 (s40q1 / 活力 :mod (s40q3 / 生命))
                    :op2 (s40q2 / 光彩 :mod s40q3))
                :quote s40f
                :aspect process))
        :aspect performance)
    :op3 (s40o / 誉为-01
        :ARG0 (s40w / 界 :mod (s40w2 / 乐评))
        :ARG1 s40p
        :ARG2 (s40u / 指挥家
            :mod (s40k2 / 军旅)
            :place (s40c2 / 国内)
            :ARG1-of (s40hd / have-degree-91
                :ARG2 (s40rq / and
                    :op1 (s40rq1 / 人气)
                    :op2 (s40rq2 / 影响力))
                :ARG3 (s40z2 / 最)))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1d)
               (document-creation-time :before s1b)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s2r)
               (document-creation-time :overlap s2r2)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3e)
               (document-creation-time :before s4d)
               (document-creation-time :overlap s4k)
               (document-creation-time :before s5t)
               (s5t :before s5d)
               (document-creation-time :before s5y)
               (s5y :overlap s5d)
               (document-creation-time :overlap s5b)
               (document-creation-time :before s6c)
               (document-creation-time :before s6d)
               (s6d :overlap s6c)
               (s6c :after s6g)
               (document-creation-time :overlap s6x)
               (s6g :after s7a)
               (s7a :after s7b)
               (s7b :overlap s7f)
               (s7f :after s8w)
               (s8w :after s8d)
               (s8d :after s9a)
               (document-creation-time :before s9d)
               (s9a :after s9b)
               (s9b :after s10l)
               (s10l :after s11z)
               (document-creation-time :before s11t)
               (s11t :overlap s11z)
               (document-creation-time :overlap s11e)
               (s11z :after s12x)
               (s12x :after s12j)
               (s12j :after s13a)
               (s13a :after s13b)
               (s13b :after s14k)
               (s14d :before s14k)
               (s14k :after s15j)
               (s15l :before s15j)
               (s15j :after s16f)
               (s16j :before s16f)
               (document-creation-time :before s17e)
               (s17e :overlap s17l)
               (s17l :after s18g)
               (s18g :after s19a)
               (s19a :after s19b)
               (document-creation-time :before s20r)
               (s20r :after s20h)
               (s20h :after s20k)
               (document-creation-time :before s20d3)
               (s20d3 :overlap s20h)
               (document-creation-time :before s21a)
               (document-creation-time :before s21d)
               (s21d :overlap s21a)
               (s21a :after s21b)
               (s21b :after s22j)
               (document-creation-time :before s23f)
               (s23d :before s23f)
               (document-creation-time :before s23d)
               (s23f :overlap s23b)
               (s23b :overlap s23c)
               (s23c :after s23d2)
               (document-creation-time :before s24b)
               (document-creation-time :before s24d2)
               (s24d2 :overlap s24z2)
               (document-creation-time :overlap s25i)
               (document-creation-time :before s25c)
               (s25c :overlap s25d)
               (document-creation-time :before s26a)
               (document-creation-time :before s26d)
               (s26d :overlap s26a)
               (s26a :after s26b)
               (s26b :after s26l)
               (document-creation-time :before s26d2)
               (s26d2 :overlap s26l)
               (document-creation-time :before s27t)
               (s27d :before s27t)
               (document-creation-time :before s27y)
               (s27y :overlap s27d)
               (document-creation-time :before s28b)
               (s28b :overlap s28c)
               (document-creation-time :before s29a)
               (document-creation-time :overlap s30j)
               (document-creation-time :before s31j)
               (document-creation-time :before s31d2)
               (s31d2 :overlap s31j)
               (s31j :overlap s31a)
               (s31a :after s31b)
               (document-creation-time :before s32f)
               (s32f :overlap s32b)
               (document-creation-time :before s33a)
               (document-creation-time :before s34h)
               (document-creation-time :before s35b)
               (document-creation-time :before s35d)
               (s35d :overlap s35b)
               (s35b :after s36d)
               (s36d :after s36x)
               (document-creation-time :before s37h)
               (document-creation-time :before s38b)
               (document-creation-time :before s38d)
               (s38d :overlap s38b)
               (s38b :overlap s38c)
               (document-creation-time :before s39s)
               (document-creation-time :before s39d)
               (s39d :overlap s39s)
               (document-creation-time :before s40c)
               (document-creation-time :before s40d)
               (s40d :overlap s40c)
               (s40c :overlap s40e)
               (s40e :overlap s40f)
               (s40e :overlap s40o))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1d)
            (author :full-affirmative s1i)
            (author :full-affirmative s2r)
            (author :full-affirmative s2r2)
            (author :full-affirmative s3i)
            (author :full-affirmative s3e)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s5t)
            (author :full-affirmative s5d)
            (author :full-affirmative s5b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (s7b :unspecified s7z)
            (author :neutral-affirmative s7f)
            (author :full-affirmative s8w)
            (author :full-affirmative s8d)
            (author :full-affirmative s9a)
            (author :full-affirmative s9b)
            (s9b :unspecified s9j)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s12x)
            (author :full-affirmative s12d)
            (author :full-affirmative s12j)
            (author :full-affirmative s12v)
            (author :full-affirmative s13a)
            (author :full-affirmative s13b)
            (author :full-affirmative s14k)
            (s14k :unspecified s14x)
            (author :full-negative s15j)
            (author :full-affirmative s16f)
            (s16f :unspecified s16c)
            (author :full-affirmative s17e)
            (author :full-affirmative s17l)
            (author :full-affirmative s17l2)
            (author :full-affirmative s18g)
            (author :full-affirmative s19a)
            (author :full-affirmative s19b)
            (author :full-affirmative s20r)
            (author :full-affirmative s20h)
            (author :full-negative s20k)
            (author :full-affirmative s21a)
            (author :full-affirmative s21b)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s23d2)
            (author :full-affirmative s24b)
            (author :full-affirmative s24c)
            (author :full-affirmative s24s)
            (author :full-affirmative s24z2)
            (author :full-affirmative s25i)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s26a)
            (author :full-affirmative s26b)
            (s26b :unspecified s26h)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s27d)
            (author :full-affirmative s28b)
            (s28b :full-affirmative s28c)
            (author :full-affirmative s29a)
            (author :full-affirmative s30j)
            (author :full-negative s30t)
            (author :full-negative s30e)
            (author :full-affirmative s31a)
            (author :full-affirmative s31b)
            (s31b :full-affirmative s31z2)
            (author :full-affirmative s32b)
            (s32b :full-affirmative s32c)
            (author :full-affirmative s33a)
            (s33a :full-affirmative s33r)
            (author :full-affirmative s34h)
            (s34h :unspecified s34f)
            (author :full-affirmative s35b)
            (author :full-affirmative s36x)
            (s36x :full-affirmative s36e)
            (s36x :full-affirmative s36e2)
            (s36x :full-affirmative s36h)
            (author :full-affirmative s37h)
            (s37h :unspecified s37l)
            (author :full-affirmative s38b)
            (author :full-affirmative s38c)
            (author :full-affirmative s39s)
            (author :full-affirmative s40e)
            (author :full-affirmative s40f)
            (s40f :full-affirmative s40y)
            (author :full-affirmative s40o))
    :coref ((s1p :same-entity s4p)
            (s4p :same-entity s6p)
            (s6p :same-entity s9p)
            (s9p :same-entity s12p)
            (s12p :same-entity s14p)
            (s14p :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s31p)
            (s31p :same-entity s33p)
            (s33p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s40p)
            (s3p :same-entity s5p)
            (s5p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s10p)
            (s10p :same-entity s13p)
            (s13p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s32p)
            (s32p :same-entity s34p)
            (s1m :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s16o)
            (s16o :same-entity s17o)
            (s17o :same-entity s20o)
            (s5o :same-entity s26o)
            (s5g :same-entity s27g)
            (s27g :same-entity s28g)
            (s5d :same-event s27d)
            (s5t :same-event s27t)
            (s28g :same-entity s29g)
            (s29g :same-entity s30g)
            (s30g :same-entity s33g)
            (s33g :same-entity s34g)
            (s34g :same-entity s36k)
            (s5l :same-event s33l)
            (s33l :same-event s36l)
            (s35l :same-entity s31l)
            (s14d :same-event s13b)
            (s1d :same-event s13b)
            (s11z :same-event s11z)
            (s6y :same-entity s6y))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "日照")
                :place (s1v / province
                    :name (s1n3 / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1z / 指挥家
            :mod (s1j / 军旅)
            :place (s1k / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1d / 指挥
            :mod (s1e / 一级)
            :mod (s1g / 国家))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1j2 / 军衔
            :mod (s1s / 少将
                :mod (s1l / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1a2 / and
            :op1 (s1u / school
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / school
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k2 / 考入-01
        :ARG0 s1p
        :ARG1 (s1m / military
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1y / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "于海"))
        :ARG1 (s2a2 / and
            :op1 (s2x1 / 演奏员)
            :op2 (s2x2 / 指挥)
            :op3 (s2x3 / 队长
                :mod (s2m / 乐队))
            :op4 (s2x4 / 团长
                :mod (s2m2 / 副))
            :op5 (s2x5 / 团长))
        :place (s2o / military
            :name (s2n2 / name :op1 "解放军" :op2 "军乐团"))
        :temporal (s2j / 间
            :op1 (s2z / 至
                :op1 (s2d1 / date-entity :year 1990)
                :op2 (s2d2 / date-entity :year 2011 :month 7)))
        :aspect state)
    :op2 (s2r2 / 任-01
        :ARG0 s2p
        :ARG1 (s2t / 总监
            :mod (s2m3 / 音乐))
        :place s2o
        :temporal (s2w / 现在)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3b / and
            :op1 (s3w1 / 委员
                :ord (s3o / and
                    :op1 (s3o1 / ordinal-entity :value 11)
                    :op2 (s3o2 / ordinal-entity :value 12))
                :part-of (s3g1 / political-organization
                    :name (s3n1 / name :op1 "全国" :op2 "政协")))
            :op2 (s3w2 / 委员
                :part-of (s3g2 / organization
                    :name (s3n2 / name :op1 "全国" :op2 "文联")))
            :op3 (s3w3 / 主席
                :part-of (s3g3 / association
                    :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会")))
            :op4 (s3w4 / 理事
                :part-of (s3g4 / association
                    :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))))
        :mod (s3m / 也)
        :temporal (s3t / 同时)
        :aspect state)
    :op2 (s3e / 享受-01
        :ARG0 s3h
        :ARG1 (s3j / 津贴
            :mod (s3z / 政府)
            :mod (s3z2 / 特殊)
            :ARG1-of (s3d / 颁发-01
                :ARG0 (s3g5 / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91
    :ARG1 (s4k / 知名-01
        :ARG0 (s4p / individual-person
            :name (s4n / name :op1 "于海"))
        :aspect state)
    :ARG2 (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥
            :topic (s4y / 演奏-01
                :ARG1 (s4g / 国歌)
                :aspect performance)
            :place (s4h / 活动
                :mod (s4q / 庆典)
                :mod (s4m / 重大)
                :mod (s4m2 / 国家)))
        :mod (s4c / 曾)
        :frequency (s4f / 多次)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5p / 提案-01
            :ARG1 (s5l / 立法-01
                :ARG1 (s5g / 国歌)
                :aspect performance))
        :temporal (s5b / 后
            :op1 (s5d / 当选-01
                :ARG0 s5h
                :ARG1 (s5w / 委员
                    :part-of (s5o / political-organization
                        :name (s5n / name :op1 "全国" :op2 "政协")))
                :temporal (s5y / date-entity :year 2008)
                :aspect performance))
        :duration (s5u / temporal-quantity :quant 10 :unit (s5u2 / 年))
        :mod (s5m / 连续)
        :mod (s5m2 / 都)
        :place (s5e / 上
            :op1 (s5c / 会议
                :mod s5o))
        :aspect performance)
    :op2 (s5c2 / 成为-01
        :ARG0 s5h
        :ARG1 (s5r / 人
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :ARG1 s5g
                    :aspect performance)
                :aspect state)
            :mod (s5z / 主要))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6n2 / name :op1 "日照")
            :place (s6v / province
                :name (s6n3 / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6c2 / city
            :name (s6n4 / name :op1 "高密"))
        :aspect process)
    :op3 (s6x / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7c / 参加-01
        :ARG0 (s7h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7d / 宣传队
            :mod (s7x / 学校))
        :temporal (s7t / 时
            :op1 (s7a2 / and
                :op1 (s7g1 / 年级
                    :ord (s7o1 / ordinal-entity :value 3)
                    :mod (s7x2 / 小学))
                :op2 (s7g2 / 年级
                    :ord (s7o2 / ordinal-entity :value 4))))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7h
        :ARG1 (s7s / 学习-01
            :ARG0 s7h
            :ARG1 (s7y / 乐器
                :mod (s7m / 民族)
                :example (s7e / and
                    :op1 (s7z1 / 竹笛)
                    :op2 (s7z2 / 口琴)
                    :op3 (s7z3 / 二胡)
                    :op4 (s7z4 / 等)))
            :manner (s7zi / 自)
            :aspect process)
        :mod (s7b / 并)
        :aspect performance)
    :op3 (s7p / 演奏-01
        :ARG0 s7h
        :ARG1 (s7g / and
            :op1 (s7q1 / 歌
                :mod (s7q2 / 语录))
            :op2 (s7f / 片段
                :part (s7q3 / 样板戏)))
        :instrument (s7i / 乐器
            :quant (s7q / 一些))
        :temporal (s7w / 当时)
        :mod (s7y2 / 已经)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8w / 为主-01
        :ARG0 (s8b / and
            :op1 (s8x / 学习-01
                :ARG0 (s8h / person :refer-person 3rd :refer-number singular)
                :ARG1 (s8m / 音乐)
                :aspect process)
            :op2 (s8l / 了解-01
                :ARG0 s8h
                :ARG1 s8m
                :aspect process))
        :ARG1 (s8k / 摸索-01
            :ARG0 s8h
            :aspect process)
        :mod (s8z / 主要)
        :temporal (s8y / 幼年)
        :aspect state)
    :op2 (s8d / 尽显-00
        :ARG1 (s8t / 天赋
            :mod (s8m2 / 音乐)
            :possessor s8h)
        :temporal (s8z2 / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9x / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age 13)
        :ARG1 (s9g / 年龄)
        :temporal (s9d / 底
            :part-of (s9y / date-entity :year 1968))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :purpose (s9c / 参加-01
            :ARG0 s9p
            :ARG1 (s9e / 工程兵)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s10a / and
            :op1 (s10x / 体检)
            :op2 (s10z / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10r / have-reason-91
        :ARG1 (s10l / 录取-01
            :ARG1 s10h
            :polarity -
            :aspect performance)
        :ARG2 (s10m / 满-02
            :ARG0 s10h
            :ARG1 (s10g / 年龄
                :ARG1-of (s10y / 要求-04
                    :aspect state))
            :polarity -
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11z / 招生-01
        :ARG0 (s11o / military
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n2 / name :op1 "山东"))
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n3 / name :op1 "高密")
            :mod (s11m / 整个))
        :ARG2 (s11q / 名额
            :quant 8
            :unit (s11u / 个))
        :mod (s11o2 / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / have-reason-91
        :ARG1 (s12x / 入选-01
            :ARG0 (s12p / individual-person
                :name (s12n / name :op1 "于海"))
            :polarity -
            :aspect performance)
        :ARG2 (s12d / 导致-01
            :ARG0 (s12k / 咳嗽-01
                :ARG0 s12p
                :aspect process)
            :ARG1 (s12e / exist-91
                :ARG1 (s12f / 肺部)
                :ARG2 (s12g / 钙化点)
                :aspect state)
            :aspect state))
    :ARG2 (s12r2 / have-reason-91
        :ARG1 (s12j / 接到-01
            :ARG0 s12p
            :ARG1 (s12t / 通知-01
                :ARG1 (s12l / 让-02
                    :ARG1 s12p
                    :ARG2 (s12c / 体检-01
                        :ARG0 s12p
                        :mod (s12z / 再次)
                        :aspect performance)
                    :aspect state)
                :aspect performance)
            :temporal (s12h / 后
                :op1 (s12m / 天
                    :quant (s12q / 数)))
            :aspect performance)
        :ARG2 (s12v / 空缺-01
            :ARG0 (s12u / 名额
                :quant 1
                :unit (s12u2 / 个))
            :place (s12w / 临县)
            :aspect state)))

# ::snt 13
# sentence level graph:
(s13a / consecutive
    :op1 (s13t / 通过-01
        :ARG0 (s13h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s13x / 体检-01
            :ARG0 s13h
            :aspect performance)
        :mod (s13s / 顺利)
        :temporal (s13b / 后来)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13h
        :ARG1 (s13o / military
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :reason (s13p / 凭借-01
            :ARG1 (s13e / and
                :op1 (s13f / 努力
                    :possessor s13h)
                :op2 (s13g / 天赋
                    :possessor s13h))
            :aspect state)
        :mod (s13c / 成功)
        :mod (s13m / 并)
        :aspect performance)
    :ARG2-of (s13w / 满-02
        :ARG0 s13h
        :ARG1 (s13y / 岁
            :quant 15)
        :polarity -
        :temporal (s13d / 当时)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14k / 开始-01
    :ARG0 (s14p / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14s / 学习-01
        :ARG0 s14p
        :ARG1 (s14m / 音乐)
        :manner (s14z / 正式)
        :aspect process)
    :mod (s14c / 才)
    :temporal (s14h / 后
        :op1 (s14r / 考入-01
            :ARG0 s14p
            :ARG1 (s14o / military
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :ARG0 (s15h / person :refer-person 3rd :refer-number singular)
    :companion (s15y / 乐器
        :mod (s15x / 西洋))
    :polarity -
    :mod (s15w / 完全)
    :temporal (s15q / 前
        :op1 (s15l / 离开-01
            :ARG0 s15h
            :ARG1 (s15g / 家乡)
            :aspect performance))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16f / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16h / person :refer-person 3rd :refer-number singular)
    :ARG2 (s16c / 吹奏-01
        :ARG0 s16h
        :ARG1 (s16d / 单簧管)
        :aspect activity)
    :temporal (s16a / 后
        :op1 (s16j / 进入-01
            :ARG0 s16h
            :ARG1 (s16o / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17r / have-reason-91
        :ARG1 (s17e / exist-91
            :ARG1 (s17x / 学员
                :part-of (s17o / military
                    :name (s17n / name :op1 "解放军" :op2 "军乐团")))
            :ARG2 (s17t / 时间
                :mod (s17z / 专业)
                :mod (s17z2 / 学习)
                :quant (s17q / 不到
                    :op1 (s17u / temporal-quantity :quant 1 :unit (s17u2 / 小时))))
            :frequency (s17f / rate-entity-91
                :ARG2 (s17y / temporal-quantity :quant 1 :unit (s17y2 / 天)))
            :mod (s17m / 只)
            :aspect state)
        :ARG2 (s17c / 处于-01
            :ARG0 s17x
            :ARG1 (s17k / 时期
                :mod (s17d / 大革命
                    :mod (s17d2 / 文化)))
            :temporal (s17w / 当年)
            :aspect state))
    :ARG2 (s17a / and
        :op1 (s17l / 练习-01
            :ARG0 (s17h / person :refer-person 3rd :refer-number singular)
            :ARG1 (s17s / 单簧管)
            :manner (s17p / 偷偷)
            :mod (s17y3 / 也)
            :aspect habitual
            :ARG1-of (s17v / 利用-01
                :ARG0 s17h
                :ARG1 (s17i / 时间
                    :ARG1-of (s17j / 休息-01
                        :ARG0 (s17g / 人
                            :mod (s17g2 / 别)))
                    :aspect habitual)
                :aspect habitual))
        :op2 (s17m2 / 学习-01
            :ARG0 s17h
            :ARG1 (s17a2 / and
                :op1 (s17a3 / 视唱练耳)
                :op2 (s17a4 / 理论
                    :mod (s17a5 / 音乐)))
            :aspect habitual)))

# ::snt 18
# sentence level graph:
(s18z / 掌握-01
    :ARG0 (s18h / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :part-of (s18x / 乐器
            :mod (s18w / 西洋)))
    :reason (s18p / 凭借-01
        :ARG1 (s18a / and
            :op1 (s18q / 勤奋)
            :op2 (s18r / 悟性))
        :aspect state)
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :place (s19z / 中
            :op1 (s19k / 考核
                :mod (s19s / 之后)))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19e / 阶段
            :mod (s19m / and
                :op1 (s19m1 / 正规)
                :op2 (s19m2 / 紧张))
            :topic (s19x / 学习-01
                :place (s19y / 院校)
                :aspect process))
        :temporal (s19w / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20r / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20b / and
            :op1 (s20x1 / 演奏员)
            :op2 (s20x2 / 指挥)
            :op3 (s20x3 / 队长
                :mod (s20m / 乐队))
            :op4 (s20x4 / 团长
                :mod (s20m2 / 副)))
        :place (s20o / military
            :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))
        :temporal (s20j / 间
            :op1 (s20z / 至
                :op1 (s20d1 / date-entity :year 1990)
                :op2 (s20d2 / date-entity :year 2003 :month 3)))
        :manner (s20f / 先后)
        :aspect state)
    :op2 (s20c / 出任-01
        :ARG0 s20p
        :ARG1 (s20t / 团长)
        :place (s20o2 / military
            :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20d / 担任-01
        :ARG0 s20p
        :polarity -
        :mod (s20g / 再)
        :temporal (s20u / 至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21b / 自办-01
        :ARG0 (s21p / individual-person
            :name (s21n / name :op1 "于海"))
        :ARG1 (s21g / association
            :name (s21n2 / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21p
        :ARG2 (s21z / 主席
            :ord (s21o / ordinal-entity :value 1))
        :mod (s21m / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG0 (s22i / implicit-argument)
    :ARG1 (s22e / event
        :name (s22n / name :op1 "“" :op2 "中国" :op3 "首届" :op4 "非职业" :op5 "优秀" :op6 "管乐" :op7 "团队" :op8 "展演" :op9 "”"))
    :temporal (s22t / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23f / 放-01
        :ARG0 (s23h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力
            :quant (s23q / 更多))
        :ARG2 (s23b / and
            :op1 (s23t / 推广-01
                :ARG1 (s23g / 管乐)
                :aspect process)
            :op2 (s23p / 普及-01
                :ARG1 s23g
                :aspect process))
        :temporal (s23d / 后
            :op1 (s23y / date-entity :year 2010 :month 7))
        :aspect process)
    :op2 (s23c / 举办-01
        :ARG0 s23h
        :ARG1 (s23k / 讲座
            :mod (s23m / 普及)
            :topic (s23m2 / 音乐))
        :place (s23u / 高校
            :mod (s23z / 各大))
        :manner (s23x / 先后)
        :aspect performance)
    :op3 (s23e / 演出-01
        :ARG0 s23h
        :place (s23l / and
            :op1 (s23l1 / 部队)
            :op2 (s23l2 / 学校)
            :op3 (s23l3 / 机关)
            :op4 (s23l4 / 厂矿)
            :mod (s23l5 / 全国各地))
        :manner (s23r / 带队-01
            :ARG0 s23h
            :aspect habitual)
        :mod (s23w / 还)
        :frequency (s23v / 经常)
        :aspect habitual)
    :op4 (s23s / 受到-02
        :ARG0 s23h
        :ARG2 (s23z2 / 欢迎-01
            :ARG1 s23h
            :mod (s23z3 / 热烈)
            :aspect performance)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24t / 担任-01
        :ARG0 (s24h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s24b / and
            :op1 (s24x / 执委
                :mod (s24x2 / 评审)
                :mod (s24x3 / 资格)
                :topic (s24x4 / 系列
                    :mod (s24x5 / 艺术)
                    :part (s24x6 / 专业
                        :mod (s24x7 / 音乐))))
            :op2 (s24y / 主任
                :mod (s24y2 / 副)))
        :mod (s24m / 还)
        :aspect state)
    :op2 (s24t2 / 担任-01
        :ARG0 s24h
        :ARG1 (s24p / 评委
            :part-of (s24c / 比赛
                :quant (s24q / 许多)
                :mod (s24r / 全国性)
                :mod (s24s / 音乐)))
        :aspect state)
    :op3 (s24t3 / 担任-01
        :ARG0 s24h
        :ARG1 (s24p2 / 评委
            :part-of (s24c2 / 大赛
                :mod (s24r2 / 国际)
                :mod (s24s2 / 管乐)))
        :place (s24g / 国外)
        :frequency (s24f / 多次)
        :aspect habitual)
    :op4 (s24j / 聘为-01
        :ARG0 (s24o / government-organization
            :name (s24n / name :op1 "教育部"))
        :ARG1 s24h
        :ARG2 (s24z / 常委
            :part-of (s24w / 委员会
                :mod (s24w1 / 全国)
                :mod (s24w2 / 艺术)
                :mod (s24w3 / 教育)))
        :temporal (s24d / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25ip / implicit-predicate)
    :op2 (s25b / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / individual-person
                :name (s25n / name :op1 "于海"))
            :ARG2 (s25j / 教授
                :mod (s25m / 兼职)
                :part-of (s25u / 大学
                    :quant (s25q / 十余)
                    :unit (s25q2 / 所)
                    :example (s25e / and
                        :op1 (s25u1 / school
                            :name (s25n1 / name :op1 "北京" :op2 "大学"))
                        :op2 (s25u2 / school
                            :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                        :op3 (s25u3 / school
                            :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                        :op4 (s25u4 / 等))))
            :mod (s25y / 也)
            :aspect state)
        :op2 (s25c / 策划-01
            :ARG0 s25p
            :ARG1 (s25h / 活动
                :mod (s25z / 大型)
                :example (s25e2 / and
                    :op1 (s25f1 / festival
                        :name (s25n4 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                    :op2 (s25f2 / festival
                        :name (s25n5 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                    :op3 (s25f3 / event
                        :name (s25n6 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                    :op4 (s25f4 / 等)))
            :aspect performance)
        :op3 (s25d / 担任-01
            :ARG0 s25p
            :ARG1 (s25t / 总监
                :mod (s25t2 / 艺术))
            :mod (s25b2 / 并)
            :aspect state)))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26d / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ord (s26o / ordinal-entity :value 11)
            :part-of (s26g / political-organization
                :name (s26n2 / name :op1 "全国" :op2 "政协")))
        :temporal (s26y / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26p
        :ARG1 (s26z / 政界)
        :purpose (s26c / 参政-01
            :ARG0 s26p
            :aspect process)
        :temporal (s26t / 从此)
        :aspect performance)
    :op3 (s26l / 连任-01
        :ARG0 s26p
        :temporal (s26y2 / date-entity :year 2013)
        :mod (s26m / 并)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27h / person :refer-person 3rd :refer-number singular)
    :ARG1 (s27p / 提案-01
        :ARG1 (s27l / 立法-01
            :ARG1 (s27g / 国歌)
            :aspect performance))
    :temporal (s27b / 后
        :op1 (s27d / 当选-01
            :ARG0 s27h
            :ARG1 (s27w / 委员
                :part-of (s27o / political-organization
                    :name (s27n / name :op1 "全国" :op2 "政协")))
            :temporal (s27y / date-entity :year 2008)
            :aspect performance))
    :duration (s27u / temporal-quantity :quant 10 :unit (s27u2 / 年))
    :mod (s27m / 连续)
    :mod (s27m2 / 都)
    :place (s27e / 上
        :op1 (s27c / 会议
            :mod s27o))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28h / person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG0 (s28u / 使用-01
            :ARG1 (s28g / 国歌)
            :aspect process)
        :ARG1 (s28l / 乱象
            :quant (s28q / 一些)
            :example (s28e / and
                :op1 (s28d / 改变-01
                    :ARG1 (s28a / and
                        :op1 (s28s / 速度
                            :part-of s28g)
                        :op2 (s28z / 情绪
                            :part-of s28g))
                    :manner (s28m / 随意)
                    :quote s28b
                    :aspect habitual)
                :op2 (s28f / and
                    :op1 (s28x / 嬉笑-01
                        :ARG0 (s28i / implicit-argument)
                        :quote s28b
                        :aspect habitual)
                    :op2 (s28y / 打闹-01
                        :ARG0 s28i
                        :quote s28b
                        :aspect habitual)
                    :temporal (s28t / 时
                        :op1 (s28v / 演唱-01
                            :ARG1 s28g
                            :quote s28b
                            :aspect process)))
                :op3 (s28p / 播放-01
                    :ARG1 s28g
                    :place (s28w / 中
                        :op1 (s28k / and
                            :op1 (s28k1 / 婚丧)
                            :op2 (s28k2 / 活动
                                :mod (s28k3 / 商业))))
                    :quote s28b
                    :aspect habitual)))
        :temporal (s28j / 近年来)
        :quote s28b
        :aspect performance)
    :place (s28o / 上
        :op1 (s28r / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29z / 作出-01
    :ARG0 (s29p / 人
        :quant (s29q / 一些))
    :ARG1 (s29x / 行为
        :mod (s29a / and
            :op1 (s29a1 / 尊重-01
                :polarity -
                :aspect state)
            :op2 (s29a2 / 亵渎-01
                :aspect process)
            :op3 (s29a3 / 侮辱-01
                :aspect process))
        :topic (s29g / 国歌)
        :example (s29y / 篡改-01
            :ARG0 (s29p2 / 人
                :quant (s29q2 / 一些))
            :ARG1 s29g
            :ARG2 (s29e / and
                :op1 (s29e1 / 歌
                    :mod (s29e2 / 二奶))
                :op2 (s29e3 / 歌
                    :mod (s29e4 / 炒股))
                :op3 (s29e5 / 等))
            :aspect performance))
    :mod (s29m / 还)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30j / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30b / 变动
            :quant (s30q / 几)
            :unit (s30u / 次))
        :temporal (s30t / 上
            :op1 (s30h / 历史))
        :aspect performance)
    :op2 (s30y / 统一-01
        :ARG1 (s30v / 版本
            :mod (s30l / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30e / exist-91
        :ARG1 (s30f / 方面
            :mod (s30m / 唱奏)
            :example (s30x / and
                :op1 (s30x1 / 速度)
                :op2 (s30x2 / 力度)
                :op3 (s30x3 / 等)))
        :ARG2 (s30s / 标准
            :ARG1-of (s30z / 统一-01
                :aspect state))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / consecutive
    :op1 (s31k / 看到-01
        :ARG0 (s31p / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31x / 新闻
            :ARG1-of (s31i / identity-91
                :ARG2 (s31f / 发现-01
                    :ARG0 (s31m / 音乐家
                        :mod (s31m2 / 老)
                        :quant 1
                        :unit (s31m3 / 位)
                        :age (s31y / 多 :op1 70))
                    :ARG1 (s31e / exist-91
                        :ARG1 (s31v / 版本
                            :mod (s31v2 / 曲谱
                                :mod (s31g / 国歌))
                            :quant 1
                            :unit (s31v3 / 个)
                            :ARG1-of (s31q / 引用-01
                                :place (s31r / 报道-01
                                    :ARG0 (s31d / 媒体)
                                    :aspect process)
                                :aspect performance))
                        :ARG2 (s31w / 错误
                            :quant (s31z / 几十)
                            :unit (s31z2 / 处))
                        :aspect state)
                    :aspect performance)
                :aspect state))
        :temporal (s31t / 时
            :op1 (s31c / 提交-01
                :ARG1 (s31h / 草案
                    :mod (s31l / law
                        :name (s31n2 / name :op1 "《" :op2 "国歌法" :op3 "》")))
                :ARG2 (s31o / government-organization
                    :name (s31n3 / name :op1 "全国" :op2 "人大" :op3 "常委会"))
                :purpose (s31s / 初审-01
                    :ARG1 s31h
                    :aspect performance)
                :aspect performance))
        :temporal (s31d2 / date-entity :year 2017 :month 6)
        :aspect performance)
    :op2 (s31b / 表示-01
        :ARG0 s31p
        :ARG1 (s31y2 / 应该-01
            :ARG0 (s31u / 现象
                :mod (s31u2 / 这些))
            :polarity -
            :mod (s31t2 / 太)
            :mod (s31t3 / 都)
            :quote s31b
            :aspect state)
        :mod (s31b2 / 并)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32h / person :refer-person 3rd :refer-number singular)
    :ARG1 (s32c / 存在-01
        :ARG0 (s32y / 意识
            :mod (s32y2 / 教育)
            :possessor (s32g / 国歌))
        :ARG1 (s32w / 问题)
        :mod (s32m / 也)
        :temporal (s32d / 当时)
        :quote s32b
        :aspect state)
    :temporal (s32t / 时
        :op1 (s32f / 发表-01
            :ARG0 s32h
            :ARG1 (s32a / 文章)
            :medium (s32n / newspaper
                :name (s32n2 / name :op1 "《" :op2 "中国" :op3 "艺术" :op4 "报" :op5 "》"))
            :aspect performance))
    :mod (s32m2 / 还)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33r / 认为-01
    :ARG0 (s33p / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33h / have-reason-91
        :ARG1 (s33l / 立法-01
            :ARG0 (s33i / implicit-argument)
            :ARG1 (s33b / 保护-01
                :ARG1 (s33g / 国歌)
                :aspect state)
            :aspect performance)
        :ARG2 (s33a / and
            :op1 (s33d / identity-91
                :ARG1 s33g
                :ARG2 (s33e / and
                    :op1 (s33s1 / 声音
                        :ord (s33o / ordinal-entity :value 1)
                        :possessor (s33c / 国家))
                    :op2 (s33s2 / 标志
                        :part-of (s33s3 / 声音
                            :possessor s33c)))
                :aspect state)
            :op2 (s33f / 保护-01
                :ARG0 (s33z / 法律)
                :ARG1 s33g
                :aspect state)))
    :reason (s33t / thing :refer-person 3rd :refer-number singular)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34f / 反映-02
        :ARG0 (s34i / implicit-argument)
        :ARG1 (s34a / and
            :op1 (s34a1 / 精神
                :mod (s34a2 / 民族))
            :op2 (s34a3 / 情结
                :mod (s34a4 / 爱国主义))
            :op3 (s34a5 / 故事
                :mod (s34a6 / 中国))
            :ARG1-of (s34s / 渗透-01
                :ARG0 s34a
                :ARG1 (s34g / 国歌)
                :aspect state))
        :medium (s34l / 立法-01
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35b / 表决-01
    :ARG0 (s35m / 会议
        :ord (s35o / ordinal-entity :value 3)
        :mod (s35q / 全体)
        :part-of (s35m2 / 会议
            :ord (s35o2 / ordinal-entity :value 29)
            :part-of (s35g / government-organization
                :ord (s35o3 / ordinal-entity :value 12)
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会"))))
    :ARG1 (s35t / 通过-01
        :ARG0 s35m
        :ARG1 (s35l / law
            :name (s35n2 / name :op1 "《" :op2 "中华" :op3 "人民" :op4 "共和国" :op5 "国歌" :op6 "法" :op7 "》"))
        :aspect performance)
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36p / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36k / 感慨)
    :mod (s36y / 也)
    :reason (s36t / thing :refer-person 3rd :refer-number singular)
    :temporal (s36h / 后
        :op1 (s36b / 宣布-01
            :ARG1 (s36c / 通过-01
                :aspect performance)
            :aspect performance))
    :aspect performance
    :ARG2-of (s36a / and
        :op1 (s36e1 / exist-91
            :ARG1 (s36z / 中
                :op1 (s36g / 国歌))
            :ARG2 (s36s1 / 故事
                :mod (s36s2 / 中国))
            :quote s36x
            :aspect state)
        :op2 (s36e2 / exist-91
            :ARG1 (s36z2 / 中
                :op1 s36g)
            :ARG2 (s36s3 / 精神
                :mod (s36s4 / 民族))
            :quote s36x
            :aspect state)
        :op3 (s36w / 喝彩-00
            :ARG0 s36p
            :ARG1 (s36l / 立法-01
                :ARG1 (s36g2 / 国歌
                    :possessor (s36u / person :refer-person 1st :refer-number plural))
                :mod (s36f / 终于)
                :aspect performance)
            :quote s36x
            :aspect performance)))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37ip / implicit-predicate)
    :op2 (s37h / 呼吁-02
        :ARG0 (s37p / individual-person
            :name (s37n / name :op1 "于海"))
        :ARG1 (s37r / 让-02
            :ARG1 (s37c / 孩子
                :quant (s37q / 更多))
            :ARG2 (s37l / 喜欢-01
                :ARG0 s37c
                :ARG1 (s37y / 艺术
                    :mod (s37y2 / 管乐))
                :quote s37h
                :aspect state)
            :quote s37h
            :aspect state)
        :mod (s37m / 也)
        :temporal (s37t / 曾)
        :place (s37o / 上
            :op1 (s37u / 会))
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38h / 获评-00
        :ARG0 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG1 (s38y / 青年
            :ord (s38o / ordinal-entity :value 4)
            :quant 10
            :mod (s38m / 杰出)
            :place (s38c / city
                :name (s38n2 / name :op1 "北京")))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38e / 评选-01
        :ARG0 (s38g / newspaper
            :name (s38n3 / name :op1 "《" :op2 "音乐" :op3 "周报" :op4 "》"))
        :ARG1 (s38r / 人物
            :mod (s38r2 / 年度)
            :mod (s38r3 / 音乐)
            :place (s38k / country
                :name (s38n4 / name :op1 "中国"))
            :temporal (s38d2 / date-entity :year 2009))
        :ARG2 s38p
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39s / 授予-01
    :ARG0 (s39g / government-organization
        :name (s39n / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39t / and
        :op1 (s39t1 / 名师)
        :op2 (s39t2 / 名家)
        :mod (s39t3 / 德艺双馨))
    :ARG2 (s39i / implicit-argument)
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40e / 评价-01
        :ARG0 (s40n / newspaper
            :name (s40n2 / name :op1 "《" :op2 "解放军报" :op3 "》")
            :ARG1-of (s40c / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40p / individual-person
            :name (s40n3 / name :op1 "于海"))
        :manner (s40m / 题
            :ARG1-of (s40i / identity-91
                :ARG2 (s40b / publication
                    :name (s40n4 / name :op1 "《" :op2 "军中" :op3 "第一" :op4 "青年" :op5 "指挥" :op6 "》"))))
        :temporal (s40t / 曾)
        :aspect performance)
    :op2 (s40f / 称-01
        :ARG0 s40n
        :ARG1 (s40g / and
            :op1 (s40h1 / have-mod-91
                :ARG1 (s40z / 动作
                    :mod (s40z2 / 指挥))
                :ARG2 (s40y / and
                    :op1 (s40y1 / 朴实)
                    :op2 (s40y2 / 大方)
                    :op3 (s40y3 / 适度)
                    :op4 (s40y4 / 严谨))
                :quote s40f
                :aspect state)
            :op2 (s40x1 / exist-91
                :ARG1 (s40w1 / 中
                    :op1 (s40r1 / 柔))
                :ARG2 (s40r2 / 刚)
                :quote s40f
                :aspect state)
            :op3 (s40x2 / exist-91
                :ARG1 (s40w2 / 中
                    :op1 s40r2)
                :ARG2 s40r1
                :quote s40f
                :aspect state)
            :op4 (s40s / 闪烁-01
                :ARG0 (s40v / and
                    :op1 (s40v1 / 活力)
                    :op2 (s40v2 / 光彩)
                    :mod (s40v3 / 生命))
                :place (s40q / 之间
                    :op1 (s40u / and
                        :op1 (s40u1 / 点)
                        :op2 (s40u2 / 线)
                        :ARG1-of (s40k / 运行-02
                            :ARG0 (s40l / 指挥棒
                                :possessor (s40h2 / person :refer-person 3rd :refer-number singular))
                            :quote s40f
                            :aspect process)))
                :quote s40f
                :aspect process))
        :aspect performance)
    :op3 (s40o / 誉为-01
        :ARG0 (s40j / 乐评界)
        :ARG1 s40p
        :ARG2 (s40r / 指挥家
            :mod (s40mm / 军旅)
            :place (s40pl / 国内)
            :ARG1-of (s40d2 / have-degree-91
                :ARG2 (s40a2 / and
                    :op1 (s40a3 / 人气)
                    :op2 (s40a4 / 影响力))
                :ARG3 (s40m2 / 最)))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k2)
               (document-creation-time :overlap s2r2)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s4d)
               (document-creation-time :before s5t)
               (document-creation-time :before s6b)
               (s6b :after s6g)
               (s6g :overlap s6x)
               (document-creation-time :before s7c)
               (s7c :after s7k)
               (s7k :overlap s7p)
               (document-creation-time :before s8k)
               (s8k :after s8d)
               (document-creation-time :before s9x)
               (s9x :after s9b)
               (document-creation-time :before s10t)
               (s10t :after s10l)
               (document-creation-time :before s11z)
               (s11z :overlap s11e)
               (document-creation-time :before s12x)
               (s12x :after s12j)
               (document-creation-time :before s13t)
               (s13t :after s13k)
               (s13k :after s14k)
               (document-creation-time :before s14k)
               (document-creation-time :before s15j)
               (document-creation-time :before s16f)
               (s16f :after s17l)
               (document-creation-time :before s17l)
               (document-creation-time :before s18z)
               (s18z :after s19t)
               (document-creation-time :before s19t)
               (s19t :after s19j)
               (document-creation-time :before s20r)
               (s20r :after s20c)
               (s20c :after s20d)
               (document-creation-time :before s21b)
               (s21b :after s21t)
               (s21b :after s22j)
               (document-creation-time :before s22j)
               (document-creation-time :before s23f)
               (s23f :after s23c)
               (document-creation-time :before s24j)
               (document-creation-time :overlap s24t)
               (document-creation-time :overlap s25i)
               (document-creation-time :before s26d)
               (s26d :after s26j)
               (s26j :after s26l)
               (document-creation-time :before s27t)
               (document-creation-time :before s28b)
               (document-creation-time :before s29z)
               (document-creation-time :before s30j)
               (document-creation-time :before s31k)
               (s31k :after s31b)
               (document-creation-time :before s32b)
               (document-creation-time :before s33r)
               (document-creation-time :before s34h)
               (document-creation-time :before s35b)
               (s35b :after s36x)
               (document-creation-time :before s36x)
               (document-creation-time :before s37h)
               (document-creation-time :before s38h)
               (document-creation-time :before s39s)
               (document-creation-time :before s40e)
               (s40e :overlap s40f)
               (s40f :overlap s40o))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k2)
            (author :full-affirmative s2r)
            (author :full-affirmative s2r2)
            (author :full-affirmative s3i)
            (author :full-affirmative s3e)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s5t)
            (author :full-affirmative s5c2)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7k)
            (s7k :unspecified s7s)
            (author :neutral-affirmative s7p)
            (author :full-affirmative s8w)
            (author :full-affirmative s8d)
            (author :full-affirmative s9x)
            (author :full-affirmative s9b)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s10m)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12x)
            (author :full-affirmative s12d)
            (author :full-affirmative s12j)
            (author :full-affirmative s12v)
            (s12l :unspecified s12c)
            (author :full-affirmative s13t)
            (author :full-affirmative s13k)
            (author :full-affirmative s14k)
            (s14k :unspecified s14s)
            (author :full-negative s15j)
            (author :full-affirmative s16f)
            (s16f :unspecified s16c)
            (author :full-affirmative s17e)
            (author :full-affirmative s17l)
            (author :full-affirmative s17m2)
            (author :full-affirmative s18z)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s20r)
            (author :full-affirmative s20c)
            (author :full-negative s20d)
            (author :full-affirmative s21b)
            (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f)
            (author :full-affirmative s23c)
            (author :full-affirmative s23e)
            (author :full-affirmative s23s)
            (author :full-affirmative s24t)
            (author :full-affirmative s24t2)
            (author :full-affirmative s24t3)
            (author :full-affirmative s24j)
            (author :full-affirmative s25i)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s26d)
            (author :full-affirmative s26j)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s28b)
            (s28b :full-affirmative s28c)
            (author :full-affirmative s29z)
            (author :full-affirmative s30j)
            (author :full-negative s30y)
            (author :full-negative s30e)
            (author :full-affirmative s31k)
            (author :full-affirmative s31b)
            (s31b :full-affirmative s31y2)
            (author :full-affirmative s32b)
            (s32b :full-affirmative s32c)
            (author :full-affirmative s33r)
            (author :full-affirmative s34h)
            (s34h :unspecified s34f)
            (author :full-affirmative s35b)
            (author :full-affirmative s36x)
            (s36x :full-affirmative s36e1)
            (s36x :full-affirmative s36e2)
            (s36x :full-affirmative s36w)
            (author :full-affirmative s37h)
            (s37h :unspecified s37r)
            (author :full-affirmative s38h)
            (author :full-affirmative s38e)
            (author :full-affirmative s39s)
            (author :full-affirmative s40e)
            (author :full-affirmative s40f)
            (s40f :full-affirmative s40h1)
            (author :full-affirmative s40o))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3h)
            (s3h :same-entity s4p)
            (s4p :same-entity s5h)
            (s5h :same-entity s6p)
            (s6p :same-entity s7h)
            (s7h :same-entity s8h)
            (s8h :same-entity s9p)
            (s9p :same-entity s10h)
            (s10h :same-entity s12p)
            (s12p :same-entity s13h)
            (s13h :same-entity s14p)
            (s14p :same-entity s15h)
            (s15h :same-entity s16h)
            (s16h :same-entity s17h)
            (s17h :same-entity s18h)
            (s18h :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s21p)
            (s21p :same-entity s23h)
            (s23h :same-entity s24h)
            (s24h :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27h)
            (s27h :same-entity s28h)
            (s28h :same-entity s31p)
            (s31p :same-entity s32h)
            (s32h :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s40p)
            (s5g :same-entity s27g)
            (s5t :same-event s27t)
            (s5d :same-event s27d)
            (s2o :same-entity s20o)
            (s4g :same-entity s28g)
            (s28g :same-entity s29g)
            (s29g :same-entity s30g)
            (s30g :same-entity s32g)
            (s32g :same-entity s33g)
            (s33g :same-entity s34g)
            (s34g :same-entity s36g)
            (s5l :same-event s27l)
            (s35l :same-entity s31l)))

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
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; implicit-predicate :aspect state; and :op1 university; university; university :name name ... (6 more)
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; and :op1 school; school; school :name name; and :op2 school; school; school :name name; 考入-01 :ARG1 social-group ... (2 more)
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长 ... (13 more)
  you have, the gold does not: 任-01 :ARG1 and; and; and :op1 演奏员; social-group :part 演奏员; social-group; social-group :name name; social-group :part 总监; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; 任-01 :temporal 间; 间 :op1 至; 至 ... (9 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization :ord and; and; and :op1 ordinal-entity; ordinal-entity :unit 届; 届; and :op2 ordinal-entity; ordinal-entity :unit 届 ... (17 more)
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; political-organization :part 委员; political-organization :ord ordinal-entity; political-organization :part 委员; 委员 :ord ordinal-entity; and :op3 委员; 委员; organization :part 委员; and :op4 主席; association :part 主席; association ... (10 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :place 活动; 活动 :topic 庆典; 庆典 :mod 重大; 庆典 :mod 国家
  you have, the gold does not: 知名-01 :reason 担任-01; 活动 :part 指挥; 活动 :mod 庆典; 活动 :mod 重大; 活动 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提出-01 :place 会议; 会议 :mod government-organization; government-organization; government-organization :name name; 当选-01 :ARG0 individual-person ... (15 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 立法-01 :ARG1 国歌; 立法-01 :aspect performance; 当选-01 :ARG0 person; political-organization :part 委员; political-organization; political-organization :name name; 提出-01 :manner 连续; 提出-01 :mod 都 ... (12 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 成长-01 :ARG0 出生-01; 成长-01 :aspect performance
  you have, the gold does not: 成长-01 :ARG0 individual-person; 成长-01 :aspect process
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and :op1 参加-01; 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 参加-01 :ARG1 宣传队; 宣传队; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :temporal 小学; between :op2 年级; 年级 :value 4 ... (16 more)
  you have, the gold does not: consecutive; consecutive :op1 参加-01; 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 参加-01 :ARG1 队; 队; 队 :mod 宣传; 宣传; 队 :possessor 学校; 参加-01 :temporal 时; 时; 时 :op1 and ... (19 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 为主-01 :ARG1 摸索-02; 摸索-02 ... (4 more)
  you have, the gold does not: 学习-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 学习-01 :aspect process; and :op2 了解-01; 了解-01; 了解-01 :ARG0 person; 了解-01 :ARG1 音乐; 了解-01 :aspect process; 为主-01 :ARG1 摸索; 摸索; 摸索 :possessor 自己; 自己 ... (5 more)
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 兵 :topic 工程
  you have, the gold does not: consecutive; consecutive :op1 虚报-01; individual-person :age 13; consecutive :op2 报名-01; 报名-01 :ARG0 individual-person; 兵 :mod 工程
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 录取-01 :ARG1 individual-person; 录取-01 :reason 满-02; 满-02; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 满-02 :aspect state; 满-02 :polarity -
  you have, the gold does not: 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 录取-01 :ARG1 person; 录取-01 :reason 满-01; 满-01; 满-01 :polarity -; 满-01 :ARG0 person; 满-01 :ARG1 要求; 要求 :mod 年龄; 满-01 :aspect state
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; 招生-01 :ARG0 armed-organization
  you have, the gold does not: and :op1 招生-01; 招生-01 :ARG0 social-group; social-group; social-group :name name; 招生-01 :ARG1 province; 招生-01 :temporal date-entity
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 数; temporal-quantity :unit 天; but-01 :ARG2 have-reason-91; have-reason-91 :ARG2 exist-91; exist-91 :ARG0 肺部 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG2 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-01; 咳嗽-01 :aspect process; 导致-01 :ARG1 exist-91; exist-91 :ARG1 肺部; individual-person :part 肺部; exist-91 :ARG2 钙化点; 导致-01 :aspect performance; but-91 :ARG2 have-reason-91; 接到-01 :ARG1 通知-01; 通知-01 ... (15 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; 满-02 :temporal 当时; 满-02 :aspect state; 满-02 :polarity -; 考入-01 :ARG0 individual-person; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name ... (3 more)
  you have, the gold does not: 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 满-01 :ARG0 person; 满-01; 满-01 :polarity -; 满-01 :ARG1 temporal-quantity; 满-01 :temporal 当时; 满-01 :aspect state; 通过-03 :temporal 后来; 后来; 考入-01 :ARG0 person; 考入-01 :ARG1 social-group ... (4 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 开始-01; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 开始-01 :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person; 考入-01 :ARG1 social-group; social-group; social-group :name name; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 之前; 之前 :op1 离开-01; 离开-01 :ARG0 individual-person; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :polarity -; 接触-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接触-01 :undergoer 乐器; 接触-01 :mod 完全; 完全; 接触-01 :temporal 前; 前; 前 :op1 离开-01; 离开-01 :ARG0 person; 接触-01 :aspect performance
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: 分配-01 :ARG1 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect activity; 分配-01 :ARG2 person; 进入-01 :ARG0 person; 进入-01 :ARG1 social-group; social-group; social-group :name name; name ... (1 more)
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity ... (31 more)
  you have, the gold does not: have-reason-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; social-group :part 学员; social-group; social-group :name name; exist-91 :ARG2 时间; 时间 :mod 专业; 时间 :mod 学习; 学习; 时间 :quant 不到; 不到; 不到 :op1 temporal-quantity; exist-91 :frequency 每天 ... (28 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 要领 :mod 乐器; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 乐器 :part 要领; 掌握-01 :reason 凭借-01; 凭借-01 :aspect state; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: 脱颖而出-01 :place 中; 中; 中 :op1 考核; 阶段 :mod 学习-01; 阶段 :mod and; and; and :op1 正规; and :op2 紧张; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; 任-01 :duration between; between; between :op1 date-entity ... (15 more)
  you have, the gold does not: social-group :part 演奏员; social-group; social-group :name name; 队长 :mod 乐队; 任-01 :temporal 间; 间; 间 :op1 至; 至 :op2 date-entity; 任-01 :manner 先后; 任-01 :aspect performance; social-group :part 团长; social-group; social-group :name name; 出任-01 :aspect performance ... (8 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: 自办-01 :ARG1 association; name :op4 "管乐"; name :op5 "学会"; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: 自办-01 :ARG1 学会; 学会; 学会 :mod 管乐; 管乐; association :part 学会; 主席 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG1 show; show; show :name name; name :op1 "中国"; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: 举办-01 :ARG1 event; event; event :name name; name :op1 "“"; name :op2 "中国"; name :op3 "首届"; name :op4 "非职业"; name :op5 "优秀"; name :op6 "管乐"; name :op7 "团队"; name :op8 "展演"; name :op9 "”"
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; 举办-01 :ARG0 individual-person; 普及-01 :cause 讲座; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance ... (23 more)
  you have, the gold does not: 放到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 精力 :quant 更多; 更多; 推广-01 :aspect process; 普及-01 :aspect process; 放到-01 :temporal 后; 举办-01 :ARG0 person; 讲座 :topic 普及-01; 普及-01 :aspect process; 举办-01 :manner 先后; and :op3 演出-01 ... (18 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op2 "艺术"; name :op3 "系列"; name :op4 "（"; name :op5 "音乐" ... (38 more)
  you have, the gold does not: 担任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 执委 :mod 评审; 评审; 执委 :mod 资格; 资格; 系列 :part 执委; 系列; 系列 :mod 艺术; 艺术; 解放军 :part 系列; 解放军 ... (29 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: 教授 :place 大学; 大学; 大学 :unit 所; 大学 :example and; 大学 :quant 十余; and :op3 festival; festival; festival :name name; 担任-01 :place 活动
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 and; and :part 教授; and :quant 十余; and :unit 所; identity-91 :mod 也; 也; and; and :op3 event; event; event :name name
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity :unit 届; 届; 政协 :mod 全国; 全国; 参政-01 :aspect activity; 连任-01 :aspect state
  you have, the gold does not: political-organization :part 委员; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; political-organization :ord ordinal-entity; 参政-01 :aspect process; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提出-01 :mod 连续; 当选-01 :ARG0 individual-person; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国 ... (1 more)
  you have, the gold does not: 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 立法-01 :ARG1 国歌; 立法-01 :aspect performance; 当选-01 :ARG0 person; political-organization :part 委员; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :manner 连续 ... (8 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 使用-01 :aspect performance; 速度 :mod 国歌; 情绪 :mod 国歌; and :op1 嬉笑-00; 嬉笑-00; 嬉笑-00 :aspect performance; and :op2 打闹-00; 打闹-00; 打闹-00 :aspect performance; and :temporal 演唱-01 ... (7 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 使用-01 :quote 表示-01; 使用-01 :aspect process; 速度 :possessor 国歌; 国歌; 情绪 :possessor 国歌; 改变-01 :quote 表示-01; and :op1 嬉笑-01; 嬉笑-01; 嬉笑-01 :quote 表示-01; 嬉笑-01 :aspect activity ... (21 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至; 甚至; 篡改-01 :end-state have-example-91; have-example-91; have-example-91 :ARG2 and ... (3 more)
  you have, the gold does not: 行为 :mod and; and :op1 尊重-01; 尊重-01; 尊重-01 :polarity -; 尊重-01 :aspect state; and :op2 亵渎-01; 亵渎-01; 亵渎-01 :aspect performance; and :op3 侮辱-01; 侮辱-01; 侮辱-01 :aspect performance; 篡改-01 :ARG2 and; and; 歌 :mod 二奶 ... (3 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; exist-91 :ARG1 方面; 方面 :example and; 力度 :mod 唱奏; 标准 :mod 统一; 统一
  you have, the gold does not: 经历-01 :place 上; 上; 上 :op1 历史; and :op2 统一-01; 统一-01; 统一-01 :polarity -; 统一-01 :ARG1 版本; 统一-01 :aspect state; 统一-01 :ARG1 标准; 统一-01; 统一-01 :aspect state; exist-91 :topic 方面; and :part 方面
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; identity-91 :ARG1 发现-01; 引用-01 :ARG0 报道-01; 曲谱 :part 国歌; 发现-01 :aspect state; 看到-01 :temporal 提交-01; 提交-01 :ARG2 government-organization; name :op3 "常委会"; 提交-01 :purpose 初审-00; 初审-00; 看到-01 :aspect state; and :op2 表示-01; 表示-01 :ARG1 have-mod-91 ... (8 more)
  you have, the gold does not: consecutive; consecutive :op1 看到-01; identity-91 :ARG2 发现-01; 国歌 :part 曲谱; 引用-01 :place 中; 中; 中 :op1 报道-01; exist-91 :aspect state; 发现-01 :aspect performance; identity-91 :aspect state; 看到-01 :temporal 时; 时; 时 :op1 提交-01; 提交-01 :ARG2 委员会 ... (20 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 教育 :mod 国歌; 表示-01 :temporal 发表-01; 发表-01 :ARG0 individual-person; 发表-01 :place newspaper; name :op1 "中国"; name :op2 "艺术"; name :op3 "报"; 表示-01 :aspect state
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 意识 :possessor 国歌; 存在-01 :quote 表示-01; 表示-01 :mod 还; 还; 表示-01 :temporal 时; 时; 时 :op1 发表-01; 发表-01 :ARG0 person; 发表-01 :medium newspaper; name :op1 "《" ... (5 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 受到-01 :aspect performance ... (7 more)
  you have, the gold does not: 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 have-reason-91; have-reason-91 :ARG1 立法-01; 立法-01 :quote 认为-01; 立法-01 :aspect performance; 国歌; 声音 :possessor 国家; identity-91 :quote 认为-01; 标志 :possessor 声音; 声音 :possessor 国家; identity-91 :quote 认为-01; and :op3 保护-01; 国歌 ... (4 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; 故事 :topic country; country; country :name name ... (7 more)
  you have, the gold does not: 希望-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG1 and; 情结 :mod 爱国主义; 爱国主义; 故事 :mod 中国; 中国; 渗透-01 :ARG1 and; 渗透-01 :aspect state; 反映-01 :medium 立法-01 ... (2 more)
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name :op5 "常务"; name :op6 "委员会"; political-organization :ord ordinal-entity; ordinal-entity :unit 届; 届; 表决-01 :ARG1 通过-01; 表决-01 :temporal date-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity ... (2 more)
  you have, the gold does not: 通过-01 :ARG0 会议; 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; 委员会 :part 会议; 委员会; 委员会 :mod 常务; 常务; government-organization :part 委员会; government-organization; government-organization :name name; government-organization :ord ordinal-entity; 通过-01 :manner 表决-01 ... (1 more)
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: exist-91 :ARG1 中; 中; 中 :op1 国歌; 故事 :topic country; country; country :name name; name; name :op1 "中国"; exist-91 :ARG1 中; and :op3 喝彩-01; 喝彩-01; 喝彩-01 :ARG1 立法-01; 立法-01 :temporal 终于; 立法-01 :affectee 国歌 ... (1 more)
  you have, the gold does not: exist-91 :ARG1 国歌; 故事 :mod 中国; 中国; exist-91 :quote 写下-01; exist-91 :ARG1 国歌; exist-91 :quote 写下-01; and :op3 喝彩-00; 喝彩-00; 喝彩-00 :ARG0 person; 喝彩-00 :reason 立法-01; 立法-01 :ARG1 国歌; 国歌; 立法-01 :mod 终于; 立法-01 :quote 写下-01 ... (4 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; 呼吁-01 :ARG2 让-02; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上; 呼吁-01 :aspect performance
  you have, the gold does not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 呼吁-02; 呼吁-02; 呼吁-02 :ARG0 individual-person; 呼吁-02 :ARG1 让-02; 让-02 :ARG0 implicit-argument; implicit-argument; 喜欢-01 :quote 呼吁-02; 让-02 :quote 呼吁-02; 让-02 :aspect state; 呼吁-02 :place 上; 上 ... (7 more)
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 4; 评选-01 :ARG0 magazine; magazine; magazine :name name; name :op1 "音乐"; name :op2 "周报" ... (13 more)
  you have, the gold does not: name :op1 "第四届"; name :op2 "北京"; name :op3 "十大"; name :op4 "杰出"; name :op5 "青年"; 评选-01 :ARG0 newspaper; newspaper; newspaper :name name; name :op1 "《"; name :op2 "音乐"; name :op3 "周报"; name :op4 "》"; 评选-01 :ARG1 award; award ... (6 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家 ... (2 more)
  you have, the gold does not: 授予-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 award; award; award :name name; name; name :op1 "“"; name :op2 "德艺双馨"; name :op3 "的"; name :op4 "名师"; name :op5 "名家" ... (1 more)
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; name :op1 "解放军报"; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中 ... (44 more)
  you have, the gold does not: and :op1 评价-01; 评价-01; 评价-01 :ARG0 newspaper; name :op1 "《"; name :op2 "解放军报"; name :op3 "》"; 评价-01 :ARG1 individual-person; 评价-01 :medium publication; publication; publication :name name; name; name :op1 "《"; name :op2 "军中"; name :op3 "第一" ... (49 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (author :full-affirmative 立法-01(s5)); (author :full-affirmative 提案-01(s5)) ... (257 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before 毕业-01(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 任-01(s2)); (document-creation-time :overlap 任-01(s2)); (author :full-affirmative 任-01(s2)); (social-group(s1) :same-entity social-group(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 享受-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before 担任-01(s4)); (individual-person(s1) :same-entity individual-person(s4)); (document-creation-time :before 提出-01(s5)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 当选-01(s5)); (document-creation-time :overlap 成为-01(s5)); (person(s3) :same-entity person(s5)); (document-creation-time :before 出生-01(s6)); (document-creation-time :before date-entity(s6)); (document-creation-time :overlap 喜欢-01(s6)); (individual-person(s4) :same-entity individual-person(s6)); (city(s6) :same-entity city(s6)); (成长-01(s6) :after 参加-01(s7)); (参加-01(s7) :after 开始-01(s7)); (开始-01(s7) :unspecified 自学-01(s7)); (person(s5) :same-entity person(s7)); (演奏-01(s7) :after 为主-01(s8)); (person(s7) :same-entity person(s8)) ... (139 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; implicit-predicate :aspect state; and :op1 university; university; university :name name ... (6 more)
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; and :op1 school; school; school :name name; and :op2 school; school; school :name name; 考入-01 :ARG1 military ... (2 more)
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长 ... (15 more)
  you have, the gold does not: 任-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; 任-01 :place military; military; military :name name ... (14 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization :ord and; ordinal-entity :unit 届; 届; ordinal-entity :unit 届; 届; have-org-role-91 :ARG3 委员; have-org-role-91 ... (13 more)
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :ord and; political-organization :part 委员; organization :part 委员; association :part 主席; association; association :name name; association :part 理事; association; association :name name; identity-91 :mod 也 ... (5 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: 指挥 :mod 演奏-01; 活动 :topic 庆典; 庆典 :mod 重大; 庆典 :mod 国家
  you have, the gold does not: 指挥 :topic 演奏-01; 活动 :mod 庆典; 活动 :mod 重大; 活动 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :place 会议; 会议 :mod government-organization; government-organization; government-organization :name name ... (17 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 立法-01 :ARG1 国歌; 立法-01 :aspect performance; 当选-01 :ARG0 person; political-organization :part 委员; political-organization; political-organization :name name; 提出-01 :mod 连续; 提出-01 :mod 都 ... (11 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: and; and :op1 出生-01; and :op2 成长-01; 成长-01 :ARG0 出生-01; 成长-01 :aspect performance; and :op3 喜欢-01
  you have, the gold does not: consecutive; consecutive :op1 出生-01; consecutive :op2 成长-01; 成长-01 :ARG0 individual-person; 成长-01 :aspect process; consecutive :op3 喜欢-01
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and :op1 参加-01; 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :temporal 小学; between :op2 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor ... (14 more)
  you have, the gold does not: consecutive; consecutive :op1 参加-01; 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 宣传队 :mod 学校; 参加-01 :temporal 时; 时; 时 :op1 and; and :op1 年级; 年级 :mod 小学; and :op2 年级; 年级 :ord ordinal-entity ... (21 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 为主-01 :ARG1 摸索-02; 摸索-02 ... (4 more)
  you have, the gold does not: 学习-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 学习-01 :aspect process; and :op2 了解-01; 了解-01; 了解-01 :ARG0 person; 了解-01 :ARG1 音乐; 了解-01 :aspect process; 为主-01 :ARG1 摸索-01; 摸索-01; 摸索-01 :ARG0 person; 摸索-01 :aspect process ... (5 more)
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程
  you have, the gold does not: consecutive; consecutive :op1 虚报-01; individual-person :age 13; consecutive :op2 报名-01; 报名-01 :ARG0 individual-person; 参加-01 :ARG1 工程兵; 工程兵
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; but-91 :ARG2 录取-01; 录取-01 :ARG1 individual-person; 录取-01 :reason 满-02; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 要求
  you have, the gold does not: 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 录取-01; 录取-01 :ARG1 person; have-reason-91 :ARG2 满-02; 满-02 :ARG0 person; 满-02 :ARG1 年龄; 要求-04 :ARG1 年龄; 要求-04; 要求-04 :aspect state
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; 招生-01 :ARG0 armed-organization
  you have, the gold does not: and :op1 招生-01; 招生-01 :ARG0 military; military; military :name name; 招生-01 :ARG1 province; 招生-01 :temporal date-entity
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 数; temporal-quantity :unit 天; 空缺-01 :place 县; 县; 县 :mod 临 ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG2 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-01; 咳嗽-01 :aspect process; 导致-01 :ARG1 exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; 导致-01 :aspect state; but-91 :ARG2 have-reason-91; 接到-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG1 让-02 ... (13 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive :op1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02 :ARG1 temporal-quantity; temporal-quantity; temporal-quantity :quant 15; temporal-quantity :unit 岁; 通过-03 :ARG1 体检; 体检; 通过-03 :manner 顺利 ... (8 more)
  you have, the gold does not: consecutive :op1 通过-01; 通过-01; 通过-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 通过-01 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 person; 体检-01 :aspect performance; 通过-01 :mod 顺利; 通过-01 :temporal 后来; 后来; 通过-01 :aspect performance ... (12 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 开始-01; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 开始-01 :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person; 考入-01 :ARG1 military; military; military :name name; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 之前; 之前 :op1 离开-01; 离开-01 :ARG0 individual-person; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接触-01 :companion 乐器; 接触-01 :polarity -; 接触-01 :mod 完全; 完全; 接触-01 :temporal 前; 前; 前 :op1 离开-01; 离开-01 :ARG0 person; 接触-01 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person
  you have, the gold does not: 分配-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 分配-01 :ARG2 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 person; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect activity; 进入-01 :ARG0 person
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity ... (30 more)
  you have, the gold does not: have-reason-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; military :part 学员; military; military :name name; exist-91 :ARG2 时间; 时间 :mod 专业; 时间 :mod 学习; 学习; 时间 :quant 不到; 不到; 不到 :op1 temporal-quantity; exist-91 :frequency rate-entity-91 ... (38 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 要领 :mod 乐器; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 乐器 :part 要领; 掌握-01 :reason 凭借-01; 凭借-01 :aspect state; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 考核 :temporal 之后; 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: 脱颖而出-01 :place 中; 中; 中 :op1 考核; 考核 :mod 之后; 阶段 :mod and; and; and :op1 正规; and :op2 紧张; 阶段 :topic 学习-01; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; 任-01 :duration between; between; between :op1 date-entity ... (13 more)
  you have, the gold does not: 队长 :mod 乐队; 任-01 :place military; military; military :name name; 任-01 :temporal 间; 间; 间 :op1 至; 至 :op2 date-entity; 任-01 :manner 先后; 出任-01 :place military; military; military :name name; 出任-01 :aspect performance; consecutive :op3 担任-01 ... (6 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: 自办-01 :ARG0 implicit-argument; implicit-argument; 推举-01 :ARG1 implicit-argument; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: 自办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; name; 推举-01 :ARG1 individual-person; 主席 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 推举-01 :mod 并; 并
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG1 show; show; show :name name; name :op1 "中国"; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: 举办-01 :ARG1 event; event; event :name name; name :op1 "“"; name :op2 "中国"; name :op3 "首届"; name :op4 "非职业"; name :op5 "优秀"; name :op6 "管乐"; name :op7 "团队"; name :op8 "展演"; name :op9 "”"
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01; 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 放到-01 :ARG1 精力; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance ... (27 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 放-01 :ARG1 精力; 精力 :quant 更多; 更多; 放-01 :ARG2 and; 推广-01 :aspect process; 普及-01 :aspect process; 放-01 :temporal 后; 放-01 :aspect process ... (23 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op2 "艺术"; name :op3 "系列"; name :op4 "（"; name :op5 "音乐" ... (39 more)
  you have, the gold does not: 担任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 执委 :mod 评审; 评审; 执委 :mod 资格; 资格; 执委 :topic 系列; 系列; 系列 :mod 艺术; 艺术; 系列 :part 专业; 专业 ... (32 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: 教授 :place 大学; and :op3 festival; festival; festival :name name; 担任-01 :place 活动
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 and; 大学 :part 教授; identity-91 :mod 也; 也; and; and :op3 event; event; event :name name; 担任-01 :mod 并; 并
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity :unit 届; 届; 政协 :mod 全国; 全国; 参政-01 :aspect activity; 连任-01 :aspect state
  you have, the gold does not: 委员 :ord ordinal-entity; political-organization :part 委员; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 参政-01 :aspect process; 连任-01 :mod 并; 并; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提案-01 :ARG0 individual-person; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 当选-01 :ARG0 individual-person; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国 ... (1 more)
  you have, the gold does not: 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 立法-01 :ARG1 国歌; 立法-01 :aspect performance; 当选-01 :ARG0 person; political-organization :part 委员; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :mod 都 ... (6 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 使用-01 :aspect performance; 速度 :mod 国歌; 情绪 :mod 国歌; 改变-01 :aspect performance; and :op1 嬉笑-00; 嬉笑-00; 嬉笑-00 :aspect performance; and :op2 打闹-00; 打闹-00; 打闹-00 :aspect performance ... (9 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 使用-01 :aspect process; 国歌 :part 速度; 国歌 :part 情绪; 改变-01 :quote 表示-01; 改变-01 :aspect habitual; and :op1 嬉笑-01; 嬉笑-01; 嬉笑-01 :ARG0 implicit-argument; implicit-argument; 嬉笑-01 :quote 表示-01 ... (22 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至; 甚至; 篡改-01 :end-state have-example-91; have-example-91; have-example-91 :ARG2 and ... (3 more)
  you have, the gold does not: 行为 :mod and; and :op1 尊重-01; 尊重-01; 尊重-01 :polarity -; 尊重-01 :aspect state; and :op2 亵渎-01; 亵渎-01; 亵渎-01 :aspect process; and :op3 侮辱-01; 侮辱-01; 侮辱-01 :aspect process; 行为 :topic 国歌; 篡改-01 :ARG2 and; and ... (4 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; 速度 :mod 唱奏; 力度 :mod 唱奏; 标准 :mod 统一; 统一
  you have, the gold does not: 经历-01 :temporal 上; 上; 上 :op1 历史; and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state; 方面 :mod 唱奏; 统一-01 :ARG1 标准; 统一-01; 统一-01 :aspect state
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; identity-91 :ARG1 发现-01; 引用-01 :ARG0 报道-01; 报道-01 :aspect performance; 曲谱 :part 国歌; 发现-01 :aspect state; 看到-01 :temporal 提交-01; name :op1 "国歌法"; 提交-01 :purpose 初审-00; 初审-00; 提交-01 :temporal date-entity; 看到-01 :aspect state; and :op2 表示-01 ... (9 more)
  you have, the gold does not: consecutive; consecutive :op1 看到-01; identity-91 :ARG2 发现-01; 曲谱 :mod 国歌; 引用-01 :place 报道-01; 报道-01 :aspect process; exist-91 :aspect state; 发现-01 :aspect performance; identity-91 :aspect state; 看到-01 :temporal 时; 时; 时 :op1 提交-01; name :op1 "《"; name :op2 "国歌法" ... (21 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 教育 :mod 国歌; 表示-01 :temporal 发表-01; 发表-01 :ARG0 individual-person; 发表-01 :place newspaper; name :op1 "中国"; name :op2 "艺术"; name :op3 "报"; 表示-01 :aspect state
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 意识 :possessor 国歌; 存在-01 :quote 表示-01; 表示-01 :temporal 时; 时; 时 :op1 发表-01; 发表-01 :ARG0 person; 发表-01 :medium newspaper; name :op1 "《"; name :op2 "中国"; name :op3 "艺术" ... (5 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01 ... (16 more)
  you have, the gold does not: 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 have-reason-91; have-reason-91 :ARG1 立法-01; 立法-01 :ARG0 implicit-argument; implicit-argument; 立法-01 :ARG1 保护-01; 保护-01 :aspect state; 立法-01 :aspect performance; identity-91 :ARG2 and; and; and :op1 声音; 声音 :possessor 国家; and :op2 标志 ... (6 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; 故事 :topic country; country; country :name name; name; name :op1 "中国"; 渗透-01 :aspect performance ... (1 more)
  you have, the gold does not: 希望-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 反映-02 :ARG0 implicit-argument; implicit-argument; 情结 :mod 爱国主义; 爱国主义; 故事 :mod 中国; 中国; 渗透-01 :ARG1 and; 渗透-01 :aspect state; 立法-01 :aspect performance
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; ordinal-entity :unit 届; 届; name :op1 "中华"; name :op2 "人民"; name :op3 "共和国"; name :op4 "国歌"; name :op5 "法"; 表决-01 :mod 全体 ... (3 more)
  you have, the gold does not: 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; government-organization :part 会议; government-organization; government-organization :ord ordinal-entity; government-organization :name name; 通过-01 :ARG0 会议; name :op1 "《"; name :op2 "中华"; name :op3 "人民"; name :op4 "共和国"; name :op5 "国歌" ... (2 more)
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; 故事 :topic country; country; country :name name; name; name :op1 "中国"; and :op3 喝彩-01; 喝彩-01; 喝彩-01 :ARG1 立法-01; 立法-01 :temporal 终于; 立法-01 :affectee 国歌; 喝彩-01 :aspect performance ... (1 more)
  you have, the gold does not: 写下-01 :mod 也; 也; and :ARG2 写下-01; 故事 :mod 中国; 中国; exist-91 :quote 写下-01; 中; 中 :op1 国歌; exist-91 :quote 写下-01; and :op3 喝彩-00; 喝彩-00; 喝彩-00 :ARG0 individual-person; 喝彩-00 :ARG1 立法-01; 立法-01 :ARG1 国歌 ... (3 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; 呼吁-01 :ARG2 让-02; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上; 呼吁-01 :aspect performance
  you have, the gold does not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 呼吁-02; 呼吁-02; 呼吁-02 :ARG0 individual-person; 呼吁-02 :ARG1 让-02; 喜欢-01 :quote 呼吁-02; 让-02 :quote 呼吁-02; 让-02 :aspect state; 呼吁-02 :mod 也; 也; 呼吁-02 :temporal 曾; 曾 ... (5 more)
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; award; award :name name; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity :unit 届; 届; 评为-01 :aspect performance; 评为-01 :temporal date-entity ... (6 more)
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :ARG0 individual-person; 获评-00 :ARG1 青年; 青年; 青年 :ord ordinal-entity; 青年 :quant 10; 青年 :mod 杰出; 杰出; 青年 :place city; city; city :name name; 获评-00 :temporal date-entity; 获评-00 :aspect performance ... (8 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 名师 :mod 德艺双馨; 名家 :mod 德艺双馨
  you have, the gold does not: 授予-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "总"; name :op3 "政治部"; and :mod 德艺双馨
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; name :op1 "解放军报"; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 军中 ... (51 more)
  you have, the gold does not: and :op1 评价-01; 评价-01; 评价-01 :ARG0 newspaper; name :op1 "《"; name :op2 "解放军报"; name :op3 "》"; 评价-01 :ARG1 individual-person; 评价-01 :manner 题; identity-91 :ARG1 题; identity-91 :ARG2 publication; publication; publication :name name; name; name :op1 "《" ... (61 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)) ... (268 more)
  you have, the gold does not: (document-creation-time :before 考入-01(s1)); (document-creation-time :overlap 任-01(s2)); (author :full-affirmative 任-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (individual-person(s2) :same-entity person(s3)); (document-creation-time :before 担任-01(s4)); (person(s3) :same-entity individual-person(s4)); (document-creation-time :before 提出-01(s5)); (individual-person(s4) :same-entity person(s5)); (document-creation-time :before 出生-01(s6)); (person(s5) :same-entity individual-person(s6)); (参加-01(s7) :after 开始-01(s7)); (开始-01(s7) :unspecified 学习-01(s7)); (individual-person(s6) :same-entity person(s7)); (document-creation-time :before 摸索-01(s8)); (摸索-01(s8) :after 尽显-00(s8)); (person(s7) :same-entity person(s8)); (document-creation-time :before 虚报-01(s9)); (虚报-01(s9) :after 报名-01(s9)); (person(s8) :same-entity individual-person(s9)); (document-creation-time :before 通过-03(s10)); (individual-person(s9) :same-entity person(s10)); (document-creation-time :before 招生-01(s11)); (招生-01(s11) :overlap exist-91(s11)); (document-creation-time :before 入选-01(s12)); (入选-01(s12) :after 接到-01(s12)) ... (95 more)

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
