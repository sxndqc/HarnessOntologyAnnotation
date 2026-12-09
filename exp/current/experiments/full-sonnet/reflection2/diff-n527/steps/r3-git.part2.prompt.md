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
- Never relate a node to itself in `:coref` (both runs again wrote `(s7m :same-entity s7m)`). Check every coref triple: the two variables must differ and come from different sentences.
- **Senses: call `propbank_lookup` for every predicate before you write it. Never guess `-00`.**
  - Run 1 guessed `-00` for 来到, 遇上, 找出, 带到, 掳走, 逃走, 炸毁, 包围, 揭露, 表明, 困, 救出, 杀掉, 说出, 遇到, 侦破, 让, 包含, 附设, 分为, 重组, 填写, 拆除 and 显示. All of them have `-01` (or other) entries.
  - Use `-00` only when the lookup says "Not in PropBank" (例: 神隐-00, 通信-00, 扣减-00, 得分-00).
- **Names:** every token of the name, and every punctuation mark in it, is its own `:opN`. Never merge tokens.
  - 日暮 岛 → `"日暮" "岛"`; 箍 山彻 → `"箍" "山彻"`; 「 另 一个 夕闇岛 」 → `"另" "一个" "夕闇岛"`; 自由 神像 → `"自由" "神像"`; 大纪元 时报 → `"大纪元" "时报"`; 《 戴 立克 的 进化 》 → `"戴" "立克" "的" "进化"`.
  - The middle dot is its own op: 亚莉安娜 · 格兰德 → `"亚莉安娜" "·" "格兰德"`.
  - A title written right after a surname and used as the character's name is part of the name: 三井 镇长 → `(individual-person :name (name :op1 "三井" :op2 "镇长"))`; 熊田 巡警 → `"熊田" "巡警"`.
  - A place word written right before a facility can be part of its name: 英国 曼彻斯特 竞技场 → `(sports-facility :name (name "英国" "曼彻斯特" "竞技场"))`.
- Book-title marks 《 》 are ops only in video-game titles: `(game :name (name :op1 "《" :op2 "名" … :op15 "》"))`. They are never ops in magazines, newspapers, laws, TV episodes or shows, even inside a game article (gold doc 18 s76: `(magazine "周刊" "少年" "Sunday")`; doc 13: `(newspaper "解放军报")`, `(law "国歌法")`). The gold also left the “ ” out of a quoted event name in doc 13 s22: `(show "中国" "首届" … "展演")`.
  - Quotation marks inside a show name are ops: `"“" "危险" "女人" "”" "巡回" "演唱会"`.
- A quoted headline 「…」 that names an article → `(publication :name (name :op1 "「" :op2 "苏联" :op3 "复制" :op4 "一万个" :op5 "希特勒" :op6 "」") :quant 1 :unit (篇))`, with every token and both marks as ops. Never analyse the headline into predicates (identity-91, `:topic` 复制-01); both runs did in doc 15 s18-s20.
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
- 他/她 → `(person :refer-person 3rd :refer-number singular)`; 他们/我们 → `(person :refer-person 3rd/1st :refer-number plural)`. In a biography whose 他 is the named subject, the gold (doc 13) wrote `(individual-person :refer-person 3rd :refer-number singular)` for every 他.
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
- **Stative adjectives with an entry are events with their subject as `:ARG0`:** 奇怪-01, 真实-01, 可疑-01, 特殊-01, 特别-01, 不错-01, 荒唐-01, 显著-01, 严重-01, 众多-01, 有限-01. Exceptions: 废弃 and 接着 take the noun as `:ARG1` (`(矿坑 :ARG1-of (废弃-01))`, `(星期 :ARG1-of (接着-01))`); 不同 before a noun is plain `:mod (不同)` (不同 角色/地点/证物/位置).
  - Example: `(事件 :ARG0-of (奇怪-01))`.
  - 此 游戏 的 销量 不错 → `(不错-01 :ARG0 (销量 :mod (游戏 …)))`, not have-mod-91.
  - Use `have-mod-91` only for words without an entry.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
  - 销量 第六 高 → `(销量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6)))`.
- **Reported speech:** write no `:quote` in any text type, plot summaries included (gold doc 18: 声称 s11/s21/s29, 表明 s33, 宣布/表示 s74 have none). Every content event of 称/声称/表示/表明/宣布/写道 is `(author :full-affirmative …)`; never make the speaker or the reporting event a conceiver. 声称 itself takes `:aspect state`.
  - "X 称 A 是 B" → `(称-01 :ARG1 A :ARG2 B)`, with no identity-91.
  - 声称 自己 是 X → `(声称-01 :ARG0 p :ARG1 (individual-person X))`.
  - 报称 → `(报-01 :ARG1 (称-02 …))`; 补充 道 → `(道-01 :mod (补充-01))`.
- **Senses recorded from gold, with their roles:**
  - 让-02 (ARG0 the causer or enabler, **ARG1 the person**, ARG2 the action): 指令 能 让 玩家 移动 → `(让-02 :ARG0 (指令 …) :ARG1 (玩家) :ARG2 (移动-01 :ARG0 玩家))`.
  - 需要-02 (ARG0 the needer, ARG2 the action); 作为-02 (ARG0 the persons, ARG1 the role, ARG2 where); 协助-02 (ARG1 the person helped, ARG2 the action).
  - 进行-04 (ARG0 the thing that proceeds; 游戏 以 X 形式 进行); 发展-05 (ARG0).
- 下降-02 (ARG0 the thing, ARG1 the level reached); 下跌-02 only when an end level is given (跌 到 X); plain 下跌 / 由 X 下跌 → 下跌-01 (gold zh-t0009 s8); 排行-01 (ARG0, ARG1 the rank).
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
- **Complements of 决定, 协助, 需要, 让 and 须/必须, and purpose clauses (为了 X), take `:unspecified` from their governing event:** `(决定-01 :unspecified 协助-02)`, `(协助-02 :unspecified 寻找-01)`, `(来到-01 :unspecified 调查-01)`, `(让-02 :unspecified 移动-01)`. **须/必须/要 is always its own node `须-01` (ARG0 the person, ARG1 the action, aspect state)**; never drop it. 每位 设计师 须 设计 X → `(须-01 :ARG0 (设计师 …) :ARG1 (设计-01 :ARG0 设计师 …))`, with (author :full-affirmative 设计师), (设计师 :full-affirmative 须-01), (须-01 :unspecified 设计-01). Both runs dropped 须 in 12 sentences of doc 14.
    - The governing event itself is `(agent-entity :full-affirmative governing-event)`, with `(author :full-affirmative agent-entity)`.
    - Never write `partial-affirmative` for these.
  - Any other event as conceiver is wrong.
- 能/可以/可 + V (可 追溯, 可 接收) and 可能 + V → `(author :neutral-affirmative V)`, on the enabling predicate (让-02) when there is one. Write no possible-01 node, and never full- or partial-affirmative.
- 可 as a predicate → `可-02`. 不太可能 → `neutral-negative`. 难以/无法 + V → the V with `:polarity -` and `(author :full-negative V)` (gold doc 8 s12, s13). 可能/似乎/或许 + V → `(author :neutral-affirmative V)`, never partial-affirmative, never the speaker as conceiver.
- Content of a quoted speaker: in news text (docs 5, 6 and 7 of the practice) the gold attaches the content events directly to the author: `(author :full-affirmative content-event)`, `(author :full-negative negated-content)`. This holds even under 表示, 称, 提醒, 要求 and 禁止. Do not make speakers, documents or reporting events conceivers there.
- Hearsay from a cited news source or a dubious claimant (tabloid stories, 引用 报导, 据传, X 称 in doc 15) → the conceiver is the source ENTITY node, never the 引用/报导/称 event: `(author :full-affirmative paper)` + `(paper :partial-affirmative content-event)` (gold doc 15: s34n, s40n, s44n, s48n, and the speaker s43i2 for 称). Never write `(s34a :partial-affirmative …)` with an event as conceiver.
  - 将会/会 for scheduled or rule-governed outcomes (game rules) stays `full-affirmative`.
- **Discourse connectives:**
  - **但/但是/可是/然而 opening a sentence → `(but-91 :ARG1 clause)`.** The latest gold used ARG1 (s5, s9, s13, s37, s43, s46; once ARG2 in s28). Earlier gold also used ARG2.
  - **X ， 但 Y inside one sentence → `(but-91 :ARG1 X :ARG2 Y)`.** Both runs wrote `and-but` in s20, s22, s25 and s32. Never use and-but, and-contrast or have-concession-91 for 但.
  - 虽然/尽管 X，但 Y → `(but-91 :ARG1 X :ARG2 Y)`. 即使 → `:concession`. 不是 X 而是 Y → `and-but`, the one exception.
  - 却 / 则 / 便 / 更 / 还 / 亦 / 也 → `:mod (word)` on the event.
- **因/因为/由于 X ，Y and 受 X 影响 (而) Y → `(Y … :cause X)` on the result event**, never `:reason` and not have-reason-91 (gold doc 5 s5 and s6, doc 6 s10, doc 8 s2: 受 风暴 影响 ， 降 暴雨 → `(降-01 … :cause (影响-01 …))`). 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.
- X 来到 Y 的 原因 是 因 Z 的 邀请 而 来 → `(来到-01 :ARG0 X :ARG1 Y :reason (邀请-01 :ARG0 Z :ARG1 X :ARG2 (来-01 :ARG0 X :ARG1 Y)))`, not identity-91 with 原因, and no `:mod (则)`.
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
- X 后 → `:temporal (后 :op1 X)`; X 前 → `(前 :op1 X)`; X 期间 → `(期间 :op1 X)`; 直到 X → `(直到 :op1 X)`; 截至 date → `:temporal (截至 :op1 (date-entity …))`. But (当) X 时 and 在 X 同时 → `:temporal X` directly, with no 时/同时 node (gold doc 18 s6, s14, s17, s26, s37, s67). 在 … 星期 中 → `:temporal (星期 …)`, with no 中 node.
  - **25 年前 → `(前 :op1 (temporal-quantity :quant 25 :unit (年)))`.** Never use relative-position.
  - 发布 后 的 一个 星期 → `(星期 :quant 1 :unit (个) :duration-of (后 :op1 (发布-01)))`. 2009 年 2 月 第二个 星期 → `(星期 :ord (ordinal-entity :value 2) :temporal (date-entity :year 2009 :month 2))`.
  - Dates: `(date-entity :year 2023 :month 10 :day 7)`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `:decade 30 :century 20`. 1968 年 底 → `(底 :part-of (date-entity :year 1968))`.
  - Keep 今日, 当时, 当年, 当晚, 目前, 之后, 其后 and 早前 as word nodes.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
- **Non-verbal clauses:**
  - "A 是/为 B", apposition and 即 X → `identity-91` (ARG1 A, ARG2 B). 发现 真凶 为 X → `(发现-01 :ARG1 (identity-91 :ARG1 (真凶) :ARG2 X))`.
  - 并非/不是 B → identity-91 with `:polarity -`.
- **"X 有 N 个 Y" (features, parts or members of X) and thetic "Loc 有 X" → `exist-91` (ARG1 X or the location, ARG2 Y).** But resources a person has (预算, 时间, 机会) → `have-91`: 每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 → `(have-91 :ARG1 (设计师 …) :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit (美元)))) :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))) :purpose (完成-01 …))`. And 本季 有 16 位 设计师 争取 X (有 introducing the subject of a verb) → no 有 node: `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :ARG2 X :temporal (本季))`.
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
- NASA, 国务院, 白厅 → `government-organization`; armies, militias and rebel forces (缅军, X 国防军, 若开军, 人民 防卫军) → `military`; but 解放军 and its units (解放军 军乐团) → `armed-organization` (gold doc 13); an agency such as 天文台 → `organization`; parties → `political-party`; bands → `social-group`; a named concert or tour → `event`; a named final or cup → `game`.
- Stadiums → `sports-facility`; clubs → `sports-organization`; a mosque → `religious-organization`; a university (香港 中文 大学, 中大, 城大) → `university`, not school; 白宫/帝国大厦 → `building`; 中央公园 and squares → `park`.
- 地球/火星 → `planet`; 中东 → `world-region`; 欧洲/亚洲 → `continent`; 香港 and 深圳 → `city` (gold doc 8); 大 曼彻斯特 → `local-region`; districts → `city-district`; 伊斯兰国 → `country`; Twitter → `cultural-artifact`.
  - An alien race (戴 立克) → `ethnic-group`. A character known only by a title (博士) → plain `(博士)`.
  - Places: `(city "日照" :place (province "山东"))`. A nationality before a noun → `:place`: `(电视剧 :place (country "英国"))`. Never write a bare 英国.
- **Organization roles and office titles: `have-org-role-91` written as `:ARG1-of` on the holder, the title as `:ARG3`.** 天主教 教宗 方济各 → `(… :ARG1-of (have-org-role-91 :ARG2 (religious-organization :name …) :ARG3 (教宗)))`. Leave out :ARG2 when no organization is written.
- Example: 前 美国 总统 柯林顿 → `(individual-person "柯林顿" :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod (前))))`. The country is ARG2, not `:place` on the title. Never use identity-91 for 总统, 教宗, 会长 or 院士 (both runs did in doc 15 s35, s39, s41, s43, s50).
  - A role noun without a named holder: `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`.
  - Positions of power in a place (掌权者 of an island) are not org roles; use 掌权-01 as above.
- **TV, film and game texts:**
- 第 5 集 of 系列 3 → `(集 :ord (ordinal-entity :value 5) :part (系列 :ord (ordinal-entity :value 3) :part (show …)))`, as in gold doc 16. A genre phrase before the title (英国 科幻 电视剧 《X》) → `(show X :ARG1-of (identity-91 :ARG2 (电视剧 :topic (科幻) :place (country "英国"))))`, not :mod on the show.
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
- **Narrative progress: link each sentence's main event to the previous sentence's main event as `(previous :after current)`.** Exception: in episode-by-episode summaries of a reality show or competition (gold doc 14) the gold did not chain sentences. It wrote `(document-creation-time :before root)` for every sentence, rules and states included, and linked the other events of the sentence to the root with `:overlap` (`:before` only for an explicit earlier step).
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
- 在 + event, meeting or medium + 上/中 (在 活动 上, 在 开发商 大会 上, 在 宴会 上, 在 事件 中, 在 演唱会 中, 在 NDS 游戏 中, 在 招待会 中) → `:place (活动)` directly, with no 上/中 node. Keep `(上 :op1 X)` for physical places.
- Part of an object 有 Y: 硬币 周围 有 花环 / 头盔 的 正面 有 荧幕 → `(have-91 :ARG1 (硬币) :ARG2 (花环) :place (周围))`, not exist-91 with the part as ARG1. 这种 硬币 存在 多种 版本 → `(have-91 :ARG1 硬币 :ARG2 版本)`.
- In wiki and news descriptions of an object, a custom or a current fact (coin design, device features, regional customs, rarity), the gold anchors the state as `(present-reference :overlap X)`, not `(document-creation-time :overlap X)`.
- Light appositions take `:mod`: 阿耀 （ 化名 ） → `(… :mod (化名))`; 考生 兼 维基人 → `(考生 :mod (维基人))`. The single tokens 首款 and 首任 → `:mod (首款)`/`:mod (首任)`, not an ordinal. 第N届/第N次 → `:ord (ordinal-entity :value N :unit (届/次))`, kept out of names: “第四届 北京 十大 杰出 青年” → `(award :name (name "北京" "十大" "杰出" "青年") :ord (ordinal-entity :value 4 :unit (届)))`.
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
- Two clauses contrasting what two parties did, with or without 而 … 则 (遗体 运回 …，而 雇员 则 葬 …; 微软 等 陆续 投入 竞逐 ， 苹果 就 没有 新 产品 发布) → `contrast-91` (ARG1 first clause, ARG2 the contrasted clause; doc 10 wrote :op1/:op2). Do not use `and` for it.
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
- A post in a named body (X 的 委员/主席/理事/团长/演奏员/总监/执委/评委, 任 X 团长) → `(委员 :ARG3-of (have-org-role-91 :ARG2 org))`, never `:part-of org` or `:place org`. Several posts in the same body share one have-org-role-91 node. 第十一届 全国 政协 委员 → `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization "全国" "政协" :ord (ordinal-entity :value 11 :unit (届)))))`.
- A span X 至 Y (间) for a held post → `:duration (between :op1 (date-entity …) :op2 (date-entity …))`, not `:temporal (间 :op1 (至 …))`. 至 date alone (until) → `:temporal (至 :op1 date)`.
- 不再 V → `(不再-01 :ARG0 (V …))`: 至 2010 年 不再 担任 → `(不再-01 :ARG0 (担任-01 …) :temporal (至 :op1 …))`, not V with `:polarity -`.
- Biographies and wiki life stories count as wiki text: the content of 表示/认为/写下/呼吁/称 takes no `:quote`, and every content event is `(author :full-affirmative …)` (gold doc 13 s28-s37), never the speaker as conceiver.
- 文化 大革命 → `(event :name (name "文化" "大革命"))`; 处于 X 时期 → `(时期 :temporal-of (event …))`. A department of an army: 解放军 总 政治部 → `(政治部 :mod (总) :part (armed-organization :name (name "解放军")))`.
- Senses from gold doc 13: 呼吁-01 (ARG0 the one appealing, ARG2 the action called for); 了解-02 (knowing); 摸索-02; 评价-02; 认为-02; 聘为 → 聘-01 (ARG1 the person hired, ARG2 the post); 为 国歌 立法 → `(立法-01 :affectee (国歌))`.
- Exceptions to splitting 者: 优胜者 stays one node `(优胜者)` (gold doc 14, every sentence). 淘汰 豁免权 of 下一场 挑战 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)))))`.
- 告知-01: ARG1 the person told and ARG2 the content in the gold (被 告知 本季 为 团体 赛季 → `(告知-01 :ARG1 designers :ARG2 (identity-91 …))`). The content of 告知 takes no `:quote` and is `(author :full-affirmative …)`.
- 鉴于 X (的 关系) ，Y → the reason sits on the result event: `(Y … :ARG1-of (have-reason-91 :ARG2 X))` or `(Y … :reason X)`, never have-reason-91 or but-91 at the root. 但 鉴于 … was written without but-91 in the gold (doc 14 s24, s32). A trailing 结果 → `:mod (结果)` on the event.
- Senses from gold doc 14: 有关-01 (ARG0 the thing, ARG2 the topic: 有关 时装 设计 的 节目 → `(节目 :ARG0-of (有关-01 :ARG2 (设计-01 …)))`); 竞赛-01 (竞赛 节目 → `:mod (竞赛-01)`); 有别-01 (not 有别于-00); 用作-01 (礼服 用作 宣传 X → `(礼服 :ARG1-of (用作-01 :ARG2 (宣传-01 …)))`, not `:purpose`); 价值 N → `:ARG0-of (价值-01 :ARG1 (monetary-quantity …))`; 专访 → `(专访-01 :ARG0 magazine :ARG1 the person interviewed)`.
- A season number is not part of a show's name: 天桥 骄子 第十一季 → `(show :name (name "天桥" "骄子") :ord (ordinal-entity :value 11 :unit (季)))`. 本次 挑战 framing an event (本次 挑战 设计师 …, 在 本次 挑战 中 选出) → `:place (挑战 :mod (本次))` on the event, not `:temporal` or `:topic`.
- A car model with a generic head is a vehicle name: 2013年 型 Lexus GS 汽车 → `(vehicle :name (name "Lexus" "GS" "汽车") :mod (型 :temporal (date-entity :year 2013)))`. In plot and show summaries, dynamic events (获得, 得到, 进行, 担任, 争取), including ones the rules say will happen, are `performance`, not state, activity or process.
- 发行量 / 销量-type 'amount of V' with a figure: X 发行量 达到 120 万 份 → `(达到-01 :ARG0 (量 :quant-of (发行-01 :ARG1 X) :ARG1-of (have-quant-91 :ARG2 1200000 :unit (份))))`; never `(份 :quant N)` as the head (gold doc 15 s9, s10).
- News websites and TV news outlets cited as sources (凤凰网, 新浪网, 新华网, 环球网, 新唐人 电视, 中央 电视台 网站) → `newspaper`, with 网站/电视 inside the name; never company. 前 苏联 → `(country-region :name (name :op1 "前" :op2 "苏联"))`. 夏威夷 → `state`.
- Senses from gold doc 15: 被 指 / 指 (claim) → 指-02 (ARG1 the claim); 称 (claim) → 称-02; 要求 + action → 要求-03 (ARG1 the action); the token 成 → 成-01, not 成为-01; X 与 Y 有 关系 → `(有-03 :ARG0 (and X Y) :ARG1 (关系 …))`.
- 其中 ('among them') → `:mod (其中)` on the noun, never `:part-of (其中)` (gold doc 15 s2, s23, s30).
- Senses from gold doc 16: 到 → 到-01 (ARG1 the destination; use 来到-01 only for the token 来到); 吸引 X 收看 → 吸引-02 (ARG1 the people, ARG2 the action); 设在 → 设在-01 (ARG1 the thing set, ARG2 place or time), not 设-01; 企图 → 企图-01, not 试图-01; 不敌 → 不敌-01 with no :polarity; 全军覆没-01; 指示 (an order given to someone) → 指示-02. The gold -00 list of these notes overrides the lookup: write 制伏-00 and 诱使-00 even though PropBank offers -01.
- Distances: A 与 B 的 距离 为/是 N 公里 → `(距离-01 :ARG0 (and A B) :ARG1 (distance-quantity …))`; 距离 相当 有限 → `(有限-01 :ARG1 (距离-01 :ARG0 (and A B)))`. Never identity-91 with a 距离 noun.
- 有 with an abstract possessum (计划, 戏份, 出入, 意识, 不合理 的 地方, 问题 of a thing) → `have-91`, not exist-91 (gold doc 16 s2, s28, s31, s38, s54: 初稿 与 剧本 有 不少 出入 → `(have-91 :ARG1 (and 稿 剧本) :ARG2 (出入 :quant (不少)))`). Keep exist-91 for thetic location and for countable features or members (两个 结局, 两个 犯人).
- 首先/然后/还有 是 X 的 问题 ，clause → `(exist-91 :ARG1 (问题 :topic (X) :ARG1-of (identity-91 :ARG2 clause)))`, with no implicit-argument and no separate identity-91 for 是 (gold doc 16 s48, s49).
- Wiki articles about a TV episode, including their plot-summary sections and the reviews they quote (gold doc 16), take no `:quote` at all. Every content event of 称/指/认为/表示/直言 is `(author :full-affirmative …)` or `(author :full-negative …)`; never make the speaker or the reporting event a conceiver. Exceptions: a predicted future inside the content (将会 发动 袭击) → `(author :partial-affirmative …)`, and 不太可能 → `(author :neutral-negative …)`.
- 不 太 + V (不 太 满意) → V with no `:polarity` and no `:degree`, plus `(author :partial-negative V)` (gold doc 16 s59). 总括 而言 → one node `:mod (总括而言)`.
- 胡佛 村 and other named villages or neighbourhoods inside a city → `city-district`, never human-settlement.
- In gold doc 16, X 等 人 as an object (把 琼斯 等 人 合成…, 与 培 罗拉 等 人 道别) was `(人 :example (and (individual-person X) (等)))`, not include-91.
- Review outlets cited as 《 IGN 》 的 X, 《 DVD Talk 》 的 X: never put the 《 》 marks inside the name. IGN → `company`; DVD Talk → `magazine`; 娱乐 报纸 《 影音 俱乐部 》 → `(newspaper "影音" "俱乐部" :ARG1-of (identity-91 :ARG2 (报纸 :mod (娱乐))))`.
- Production sections of TV and film articles: filming events (取景, 拍摄, 外景 拍摄) take `:aspect habitual`, not performance (gold doc 16 s41-s44, s51).
- 事发 (the incident happens) → `事发-01` (ARG0 implicit-argument), never 发生-01 and never a 时 node: 事发 时 → `:temporal (事发-01 :ARG0 (implicit-argument))`; 事发 后 → `:temporal (后 :op1 (事发-01))` (gold doc 17 s4, s27, s37, s45).
- A background clause that sets the time of the main event (演唱会 临近 尾声 ， … 发生爆炸) → `(爆炸-01 :temporal (临近-01 …))`, not `and` of the two clauses (gold doc 17 s2, s3).
- Relative days: with a clock time they go into the date-entity as `:day`: 当晚 22 点 33 分 → `(date-entity :day (当晚) :time (h22m33))`; 第二天 傍晚 1 点 32 分 → `(date-entity :day (第二天) :time (h13m32))`. With only a part of the day → `(第二天 :temporal (早上))`. Never `:weekday (第二天/翌日)`.
- 宣布 X 为 Y / 确认 X 是 Y / 认定 X 为 Y → the verb's own roles, with no identity-91: `(宣布-01 :ARG1 事件 :ARG2 (袭击 :mod (恐怖)))`; `(确认-02 :ARG1 物品 :ARG2 (衣物 …))`.
- 女王, 首相, 大臣 and 部长 are office titles: have-org-role-91, never identity-91. 法国 内政 部长 X → `:ARG1-of (have-org-role-91 :ARG2 (government-organization :name (name "法国" "内政" "部")) :ARG3 (部长))`. A generic 电视台 is not named: 法国 电视台 → `(电视台 :place (country "法国"))`.
- More event nouns written as events in gold doc 17: 同情-01 (表达 她 的 同情 → `(同情-01 :ARG0 her)`, 最 深切 → `:manner (深切 :degree intensifier)`), 庇护-01, 慰问-01, 行动-01, 计划-01, 追思-01, 声明-01, 非议-01, 默哀-01, 自杀-01 (自杀 攻击 → `(攻击-01 :manner (自杀-01))`).
- Senses from gold doc 17: 走散-00, 走失-00, 掀翻-00 and 穿透-00 (write -00 although PropBank offers -01); 被捕 → 被捕-01 with the person arrested as :ARG0; 写道 → 写道-01 (ARG2 the medium: 于 推特 上 写道 → `:ARG2 (cultural-artifact "推特")`), not 写-01; 拍 到 → 拍到-01 (ARG2 the person in the picture); 事发 → 事发-01.
- A 和 B 于 D1 和 D2 分别 被 V → two V events joined by `and`, each with its own date-entity, with no `:mod (分别)` (gold doc 17 s24).
- 怀疑 (X is suspected of V-ing) and 疑似: 怀疑-01 is full-affirmative, and the suspected events are `(author :neutral-affirmative …)`.
- 他 的 妻儿 / 父母 as relatives of a named person → `(person :refer-number plural :ARG1-of (have-rel-role-91 :ARG2 X :ARG3 (妻儿)))`. 多国 X → `(X :mod (国 :quant (多)))`. 超过 with an amount → `(超过-01 :ARG0 thing :ARG1 (monetary-quantity …))`, never 逾-01.
- In news reports of one incident (gold doc 17), do not chain sentences with `:after`. Anchor each sentence's main event as `(document-creation-time :before X)` and order the events inside the sentence.
- N ，其中 包括 A、B、C 等 (in plot or wiki text) stays inside one graph and attaches to N: `(N :ARG0-of (包括-01 :ARG1 (and A B C)))`. Never write a separate `and` clause with 包括-01 (gold doc 18 s6, s69).
- Aspect in game-mechanic text: an event that names a command, minigame, mode or stage (对话 指令, 移动 指令, 拆除 游戏, 解除 游戏, 以 侦查 形式, 解决 阶段) → `process`, never activity. 游戏 以 X 形式 进行 (进行-04), 控制 柯南 … (控制-01) and the acts the player performs → `performance`.
- 柯南 结局 / 金田一 结局 → `(结局 :topic (individual-person …))`, not `:mod`. 所谓 的 X → `(X :ARG1-of (所谓-01))`. 二人 合作 侦破 案件 → 合作-01 with `:aspect state`.
- Senses from gold doc 18: 使用 X 与 Y 通信 → `(通信-00 :ARG0 they :ARG2 Y :instrument X)`, with no 使用-01 node; 受到 炸弹 袭击 → `(袭击-01 :ARG1 victim :instrument (炸弹))`; 解破 → 破解-01; 接连 → `:manner (接连-01)`; 交替 作为 → `:manner (交替-01 :ARG0 …)`; 看似 → 看似-01 (ARG0 the entity, ARG1 what it looks like); 杀掉 → 杀掉-01; 经过 调查 → `:manner (调查-01)`; write `have-location-91`, not have-place-91.
- 此 游戏 售出 N 套 游戏 → `(售出-01 :ARG1 (游戏 :quant N :unit (套)))` only: no second `:ARG1`, no `:ARG0` and no separate 此 游戏 node (gold doc 18 s78-s82). Genre words before 游戏 → one `:topic` each (冒险 解谜 游戏 → `:topic (冒险) :topic (解谜)`).
- Degree adverbs on a property or state become a node under `:degree`: 非常 有限 → `(有限-01 :degree (非常))`; 十分 痛苦 → `(痛苦-01 :degree (十分))`; 更 让 他 痛苦 → `:degree (更)`. Never write them as `:mod`, and never as bare `:degree intensifier`, except 最为 X → `(X :degree intensifier)`. Keep 只能 as one node, `:mod (只能)`, not `:mod (只)`.
- Senses from gold zh-t0008/zh-t0009: 授权 X 做 V → `(授权-01 :ARG0 X :ARG1 (V …))`, not 授权-02. The gold shifts the roles of 搭载 and 配有 up by one: 显示器 搭载 传感器 → `(搭载-01 :ARG1 显示器 :ARG2 传感器)`; 头盔 配有 处理器 → `(配有-01 :ARG1 头盔 :ARG2 处理器)`.
- A defining opening sentence "X 是 由 B 设计/制造 … 的 一种 N" → the root is the event: `(设计-01 :ARG0 B :ARG1 X …)`, with the other relative clauses as `:ARG0-of`/`:ARG1-of` on X; no identity-91 root and no second N node. Company 推出 首款 N “Name” → `(推出-01 :ARG1 (N :mod (首款) :ARG1-of (identity-91 :ARG2 (product :name …))))`: the common noun is the head and the name is ARG2.

## Edits so far (most recent last)

- applied add: Runs wrote 妻儿 :possessor, kept 多国 as one node, and wrote 逾-01
- applied add: Run 2 chained 50 news sentences, which the gold does not do
- applied modify: Gold doc 18 has no :quote and no reporting-event conceivers; both runs followed the old note
- applied modify: Gold drops 时/同时/中 in seven sentences; both runs kept them
- applied modify: Gold doc 18 has ARG1 for 废弃/接着 and a bare 不同 in s53-s66
- applied modify: Both runs again wrote (上 :op1 宴会) and (中 :op1 游戏)
- applied modify: Gold s8 adds 来-01 under 邀请-01
- applied add: Both runs split 其中 包括 off into a second clause
- applied add: Gold doc 18 s50-s73 has process for these, where the runs wrote activity
- applied add: Both runs wrote :mod for these and performance for 合作
- applied add: Runs guessed bare words, -00 senses or the wrong lemma for these
- applied add: Runs wrote a double ARG1/ARG0 for the game and :mod for genres
- applied modify: Both runs kept 《 》 in the magazine names of s76
- applied modify: Gold doc zh-t0012 uses university for 中大/城大/香港中文大学; runs wrote school per the note
- applied modify: Both runs wrote 下跌-02 where gold has 下跌-01 (no end point)
- applied add: Both runs wrote :mod (非常)/:degree intensifier and :mod (只); gold has :degree (word) and :mod (只能)
- applied add: Runs wrote 授权-02 and ARG0/ARG1 for 搭载/配有; gold differs
- applied add: Both runs put identity-91 at the root of zh-t0008 s1; run 2 inverted product/装置 in zh-t0009 s1
- applied modify: Both runs wrote and in zh-t0009 s9; gold contrast-91 ARG1/ARG2
- applied modify: Self-coref repeated in both runs of zh-t0009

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
(s1f / 发生-01
    :ARG1 (s1d / 地震
        :mod (s1m / 逆冲))
    :place (s1j / 近海
        :part-of (s1c / county
            :name (s1n / name :op1 "花莲")
            :place (s1t / country
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1a / date-entity :year 2024 :month 4 :day 3
        :dayperiod (s1u / 上午)
        :time (s1h / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2d / 资料
        :mod (s2g / 观测)
        :possessor (s2o / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2z / 震中)
            :ARG1 (s2b / and
                :op1 (s2c / 北纬 :quant 23.77 :unit (s2u / 度))
                :op2 (s2e / 东经 :quant 121.66 :unit (s2u2 / 度)))
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2j / 震级
                :mod (s2l / 里氏)
                :possessor (s2q / 地震
                    :possessor (s2p / thing :refer-person 3rd :refer-number singular)))
            :ARG1 (s2s / seismic-quantity :quant 7.2 :unit (s2u3 / 级) :scale (s2m / ML))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2k / 深度
                :possessor (s2y / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2u4 / 千米))
            :aspect state)
        :op4 (s2v / 观测-01
            :ARG1 (s2h / and
                :op1 (s2t / 烈度
                    :mod (s2zd / 最大)
                    :quant (s2q6 / 6强)
                    :topic (s2f / 分级
                        :mod (s2dz / 地震)
                        :possessor s2o))
                :op2 (s2t2 / 烈度
                    :quant 8
                    :unit (s2u5 / 度)
                    :topic (s2tb / 表
                        :mod (s2dz2 / 地震)
                        :possessor (s2mj / individual-person
                            :name (s2n3 / name :op1 "麦加利")))))
            :place (s2pv / city-district
                :name (s2n4 / name :op1 "和平" :op2 "村")
                :part-of (s2px / city-district
                    :name (s2n5 / name :op1 "秀林" :op2 "乡")
                    :part-of (s2pc / county
                        :name (s2n6 / name :op1 "花莲"))))
            :mod (s2b2 / 并)
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3j / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3k / 级
            :mod (s3g / 国家))
        :ARG1-of (s3i / identity-91
            :ARG2 (s3a / and
                :op1 (s3d1 / date-entity
                    :time (s3h1 / h07m58s18))
                :op2 (s3d2 / date-entity
                    :time (s3h2 / h07m58s24)))
            :mod (s3b / 分别)
            :aspect state))
    :place (s3p / 台
        :mod (s3q / 全))
    :mod (s3m / 共)
    :temporal (s3e / 期间
        :op1 (s3d / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4d / 地震
            :mod (s4m / 该次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01
                :ARG0 (s4r / 人 :quant 17)
                :aspect performance)
            :op2 (s4s / 受伤-01
                :ARG0 (s4r2 / 人 :quant 1155)
                :aspect performance)
            :op3 (s4t / 留置-01
                :ARG1 (s4r3 / 人 :quant 37)
                :aspect performance)
            :op4 (s4u / 失联-00
                :ARG1 (s4r4 / 人 :quant 2)
                :aspect performance))
        :place (s4p / 台
            :mod (s4q / 全))
        :temporal (s4j / 截至
            :op1 (s4e / date-entity :year 2024 :month 4 :day 13
                :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4c / and
        :op1 (s4f / 倒塌-01
            :ARG0 (s4w / 房屋
                :quant (s4x / 多)
                :unit (s4y / 栋))
            :aspect performance)
        :op2 (s4g / 倒-01
            :ARG0 s4w
            :manner (s4hh / 半)
            :aspect performance))
    :op3 (s4k / 损毁-01
        :ARG1 (s4i / 基建
            :example (s4o / and
                :op1 (s4o1 / 道路 :quant (s4v1 / 许多))
                :op2 (s4o2 / 桥梁 :quant (s4v2 / 许多))
                :op3 (s4o3 / 流水线 :mod (s4mw / 维生) :quant (s4v3 / 许多))
                :op4 (s4o4 / 学校 :quant (s4v4 / 许多))
                :op5 (s4o5 / 等)))
        :extent (s4n / 程度
            :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4v / 严重-01
        :ARG0 (s4zq / 灾情
            :part-of (s4dd / 东部
                :part-of (s4tw / country
                    :name (s4nn / name :op1 "台湾"))))
        :mod (s4qz / 其中)
        :mod (s4yy / 又)
        :mod (s4zw / 最为)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5i / implicit-predicate)
    :op2 (s5c / consecutive
        :op1 (s5t / 停驶-00
            :ARG0 (s5b / and
                :op1 (s5l1 / railway-line
                    :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
                :op2 (s5l2 / railway-line
                    :name (s5n2 / name :op1 "高铁"))
                :op3 (s5s / 系统
                    :mod (s5m / 捷运)
                    :mod (s5g / 各)))
            :cause (s5h / 适逢-01
                :ARG0 (s5f / 发生-01
                    :ARG1 (s5d / 地震)
                    :aspect performance)
                :ARG1 (s5r / 时段
                    :mod (s5k / 高峰)
                    :mod (s5k2 / 通勤))
                :aspect state)
            :temporal (s5y / 一度)
            :manner (s5q / 全面)
            :aspect performance)
        :op2 (s5e / 启动-01
            :ARG0 (s5z / 业者
                :mod (s5kk / 客运)
                :quant (s5x / 多)
                :unit (s5w / 家))
            :ARG1 (s5j / 接驳
                :mod (s5ls / 临时)
                :purpose (s5o / 疏运-00
                    :ARG1 (s5p / 人潮
                        :mod (s5t2 / 通勤))
                    :aspect performance))
            :temporal (s5hx / 后续)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6b / and
        :op1 (s6r1 / road
            :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road
            :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road
            :name (s6n3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :cause (s6y / 影响-01
        :ARG0 (s6d / 地震)
        :ARG1 s6b
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG1 (s7d / 地震
            :quant 7
            :unit (s7u / 次)
            :mod (s7q / seismic-quantity :quant 7.0 :scale (s7y / 以上)))
        :place (s7t / country
            :name (s7n / name :op1 "台湾"))
        :temporal (s7j / 间
            :op1 (s7tq / temporal-quantity :quant 50 :unit (s7ye / 年)
                :mod (s7g / 过去)))
        :mod (s7m / 共)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e / 地震
            :mod (s7z / 最近)
            :quant 1
            :unit (s7u2 / 次)
            :mod (s7q2 / seismic-quantity :quant 7.0 :scale (s7y2 / 以上)))
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7de / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9p / 贴出-01
        :ARG0 (s9f / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9r / have-org-role-91
                :ARG2 (s9y / political-party
                    :name (s9n2 / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9w / 委员
                    :mod (s9l / 立法)
                    :place (s9k / county
                        :name (s9n3 / name :op1 "花莲")))))
        :ARG1 (s9s / 状况
            :mod (s9z / 灾情)
            :possessor (s9j / 自家))
        :ARG2 (s9b / cultural-artifact
            :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9o / 外宿-00
        :ARG0 s9f
        :companion (s9x / individual-person
            :name (s9n5 / name :op1 "徐榛蔚")
            :ARG1-of (s9h / have-rel-role-91
                :ARG2 s9f
                :ARG3 (s9q / 妻子))
            :ARG1-of (s9r2 / have-org-role-91
                :ARG2 (s9k2 / county
                    :name (s9n6 / name :op1 "花莲"))
                :ARG3 (s9m / 县长)))
        :mod (s9v / 只好)
        :reason (s9a / 散落-01
            :ARG0 (s9i / 物品
                :place (s9u / 中
                    :op1 (s9e / 屋)))
            :ARG1 (s9g / 地 :quant 1)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10p / 批评-01
        :ARG0 (s10w / 网友
            :quant (s10q / 大批))
        :ARG1 (s10f / individual-person
            :name (s10n / name :op1 "傅崐萁"))
        :ARG2 (s10a / and
            :op1 (s10s / 收礼-01
                :ARG0 s10f
                :manner (s10sh / 手软)
                :aspect performance)
            :op2 (s10i / identity-91
                :ARG1 (s10t / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s10m / 民脂民膏)
                :mod (s10d / 都)
                :aspect state)
            :op3 (s10e / 等))
        :temporal (s10h / 后
            :op1 (s10v / 发布-01
                :ARG1 (s10x / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10r / 移除-00
        :ARG0 s10f
        :ARG1 s10x
        :temporal (s10sw / 随后)
        :aspect performance)
    :op3 (s10b / 表示-01
        :ARG0 s10f
        :ARG1 (s10k / and
            :op1 (s10z / 须-01
                :ARG0 (s10we / person :refer-person 1st :refer-number plural)
                :ARG1 (s10xf / 惜福-00
                    :ARG0 s10we
                    :aspect state)
                :temporal (s10zl / 自古以来)
                :topic (s10dz / 大灾大难)
                :purpose (s10xz / 息灾-00
                    :ARG0 s10we
                    :mod (s10cn / 才)
                    :aspect performance)
                :aspect state)
            :op2 (s10hy / 祸延-00
                :ARG0 (s10zo / 造-01
                    :ARG1 (s10ky / 口业
                        :mod (s10rh / 任何))
                    :aspect performance)
                :ARG1 (s10zs / 子孙)
                :mod (s10d2 / 都)
                :aspect performance))
        :temporal (s10j / date-entity :day 6)
        :temporal (s10jr / 接受-01
            :ARG0 s10f
            :ARG1 (s10fw / 访问-01
                :ARG0 (s10mt / 媒体)
                :ARG1 s10f
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11l / 议员
        :quant 28
        :unit (s11u / 位)
        :example (s11e / and
            :op1 (s11z / individual-person
                :name (s11n / name :op1 "张维倩")
                :ARG1-of (s11r / have-org-role-91
                    :ARG2 (s11o / political-organization
                        :name (s11n2 / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                    :ARG3 (s11t / 总召)))
            :op2 (s11d / 等)))
    :ARG1 (s11c / 捐出-01
        :ARG0 (s11p / 人
            :mod (s11m / 每个))
        :ARG1 (s11s / 薪资
            :quant 2000
            :unit (s11y / 元))
        :extent (s11q / monetary-quantity :quant 56000 :unit (s11y2 / 元))
        :mod (s11g / 共)
        :aspect performance)
    :temporal (s11da / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 对比-01
        :ARG0 (s12w / individual-person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12r / have-org-role-91
                :ARG2 (s12o / 办公室
                    :mod (s12g / 国会)
                    :possessor (s12k / individual-person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12r2 / have-org-role-91
                            :ARG2 (s12y / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12l / 委员
                                :mod (s12li / 立法)))))
                :ARG3 (s12z / 主任)))
        :ARG1 (s12c / 捐-01
            :ARG0 (s12zy / 职员
                :mod (s12qt / 全体)
                :part-of (s12hy / government-organization
                    :name (s12n4 / name :op1 "金门县" :op2 "议会")))
            :ARG1 (s12sa / 薪资
                :quant 1
                :unit (s12u / 日)
                :mod (s12sd / 所得))
            :example (s12e / 等)
            :aspect performance)
        :mod (s12ze / 则)
        :aspect performance)
    :op2 (s12ch / 称-02
        :ARG0 w12dummy
        :ARG1 (s12lp / 离谱-01
            :ARG0 (s12je / 金额
                :quant 56000
                :unit (s12yu / 元))
            :degree intensifier
            :mod (s12zh / 真的)
            :aspect state)
        :aspect performance)
    :op3 (s12zi / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言-01
            :ARG0 s12w
            :aspect performance)
        :ARG2 (s12ls / 勒索-01
            :mod (s12dd / 道德)
            :aspect performance)
        :manner (s12gs / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op4 (s12pp / 批评-01
        :ARG0 (s12wm / 网民)
        :mod (s12gy / 更有)
        :manner (s12yy / 引用-01
            :ARG0 s12wm
            :ARG1 (s12yl / 言论
                :possessor (s12kw / individual-person
                    :name (s12n5 / name :op1 "柯文哲")
                    :ARG1-of (s12r3 / have-org-role-91
                        :ARG2 s12y
                        :ARG3 (s12zx / 主席)))
                :temporal (s12rn / 任内
                    :op1 (s12r4 / have-org-role-91
                        :ARG1 s12kw
                        :ARG2 (s12ct / city
                            :name (s12n6 / name :op1 "台北"))
                        :ARG3 (s12sz / 市长))))
            :aspect performance)
        :ARG2 (s12td / 讨厌-01
            :ARG0 s12kw
            :ARG1 (s12jc / 捐-01
                :ARG0 (s12ip / implicit-argument)
                :ARG1 (s12xs / 薪水
                    :quant 1
                    :unit (s12ug / 个月))
                :temporal (s12yd / 遇到-01
                    :ARG0 s12ip
                    :ARG1 (s12zn / 灾难
                        :example (s12dz / 地震))
                    :aspect performance)
                :aspect performance)
            :mod (s12zu / 最)
            :aspect state)
        :ARG2 (s12bw / and
            :op1 (s12tw / 贪污-01
                :ARG0 (s12wo / person :refer-person 1st :refer-number singular)
                :polarity -
                :mod (s12yo / 又)
                :aspect state)
            :op2 (s12hv / have-91
                :ARG1 s12wo
                :ARG2 (s12qn / 钱
                    :quant (s12nm / 那么多))
                :reason (s12zm / umr-unknown)
                :mode interrogative
                :aspect state))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13k / individual-person
        :name (s13n / name :op1 "张启楷")
        :mod (s13b / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13p / 人
                    :mod (s13m / 每个))
                :ARG1 (s13d / 多少)
                :place (s13z / 节骨眼
                    :mod (s13t / 这)
                    :mod (s13jj / 救灾))
                :aspect performance)
            :ARG2 (s13x / 心意
                :quant 1
                :unit (s13u / 份))
            :mod (s13o / 都)
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13w / 问题
                :topic (s13ds / 多少))
            :polarity -
            :aspect state)
        :op3 (s13y / 一心-01
            :ARG0 (s13tw / 人
                :place (s13c2 / country
                    :name (s13n2 / name :op1 "台湾"))
                :mod (s13dj / 大家)
                :refer-person 1st
                :refer-number plural)
            :manner (s13h / and
                :op1 (s13wz / 物质)
                :op2 (s13jl / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1a :overlap s1f)
               (document-creation-time :before s2x)
               (s2x :overlap s2w)
               (s2x :overlap s2r)
               (s2x :overlap s2i)
               (s2x :overlap s2v)
               (document-creation-time :before s3f)
               (s3f :overlap s3d)
               (document-creation-time :before s4z)
               (s4z :before s4l)
               (s4z :overlap s4s)
               (s4z :overlap s4t)
               (s4z :overlap s4u)
               (s4z :overlap s4f)
               (s4z :overlap s4g)
               (s4z :overlap s4k)
               (s4z :overlap s4v)
               (document-creation-time :before s5t)
               (s5t :overlap s5h)
               (s5t :after s5e)
               (s5e :overlap s5o)
               (document-creation-time :before s6f)
               (s6f :overlap s6y)
               (document-creation-time :before s7f)
               (document-creation-time :before s7i)
               (s7i :before s7f)
               (document-creation-time :before s9p)
               (s9d :overlap s9p)
               (s9p :after s9o)
               (s9o :after s9a)
               (document-creation-time :before s10p)
               (s10p :before s10v)
               (s10p :after s10r)
               (s10r :after s10b)
               (s10b :overlap s10jr)
               (s10b :overlap s10z)
               (document-creation-time :before s11x)
               (s11da :overlap s11x)
               (s11x :overlap s11c)
               (document-creation-time :before s12d)
               (s12d :overlap s12ch)
               (s12ch :after s12zi)
               (s12zi :after s12pp)
               (s12pp :overlap s12yy)
               (s12pp :before s12td)
               (document-creation-time :before s13c)
               (s13c :overlap s13i))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2w)
            (author :full-affirmative s2r)
            (author :full-affirmative s2i)
            (author :full-affirmative s2v)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4t)
            (author :full-affirmative s4u)
            (author :full-affirmative s4f)
            (author :full-affirmative s4g)
            (author :full-affirmative s4k)
            (author :full-affirmative s4v)
            (author :full-affirmative s5t)
            (author :full-affirmative s5h)
            (author :full-affirmative s5f)
            (author :full-affirmative s5e)
            (author :full-affirmative s5o)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s9p)
            (author :full-affirmative s9o)
            (author :full-affirmative s9a)
            (author :full-affirmative s10p)
            (author :full-affirmative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10v)
            (author :full-affirmative s10r)
            (author :full-affirmative s10b)
            (author :full-affirmative s10jr)
            (author :full-affirmative s10fw)
            (author :full-affirmative s10z)
            (author :full-affirmative s10xf)
            (author :neutral-affirmative s10xz)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10zo)
            (author :full-affirmative s11x)
            (author :full-affirmative s11c)
            (author :full-affirmative s12d)
            (author :full-affirmative s12c)
            (author :full-affirmative s12ch)
            (author :full-affirmative s12lp)
            (author :full-affirmative s12zi)
            (author :full-affirmative s12fy)
            (author :full-affirmative s12ls)
            (author :full-affirmative s12pp)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12td)
            (author :full-affirmative s12jc)
            (author :full-affirmative s12yd)
            (author :full-negative s12tw)
            (author :full-negative s12hv)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-negative s13e)
            (author :full-affirmative s13y))
    :coref ((s1d :same-entity s3d)
            (s3d :same-entity s4d)
            (s4d :same-entity s5d)
            (s5d :same-entity s6d)
            (s9f :same-entity s10f)
            (s9s :same-entity s10x)
            (s11q :same-entity s12je)
            (s12k :same-entity s13k)
            (s12fy :same-event s13c)))

Two things in the graphs are broken. Please fix them or treat them as unreliable.
- **Dangling variable in s12:** `:ARG0 w12dummy` on the `称-02` node of sentence 12 is a leftover placeholder, not a defined node. It should be `s12w` (王如意).
- **Wrong coref:** `(s12fy :same-event s13c)` links sentence 12's 发言 event to sentence 13's 称 event. Neither is an obvious repeat of the other, so drop it.

I looked up the PropBank senses of most predicates, but I did not look up every one. The 造-01 in sentence 10 was not checked, and the same goes for 须-01 and 捐出-01 beyond what the notes say. The time nodes such as `h07m58s09` and `h11m45` follow the clock-time pattern in the notes, so their exact form is a best guess.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG1 (s1d / 地震
        :mod (s1m / 逆冲))
    :place (s1j / 近海
        :op1 (s1c / county
            :name (s1n / name :op1 "花莲" :op2 "县")
            :place (s1t / country
                :name (s1n1 / name :op1 "台湾"))))
    :temporal (s1e / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1u / 上午) :time (s1h / 07h58m09s))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2a / 资料
        :mod (s2b / 观测)
        :possessor (s2c / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2d / and
        :op1 (s2e / 位于-01
            :ARG0 (s2f / 震中)
            :ARG1 (s2g / and
                :op1 (s2h / 北纬 :quant 23.77 :unit (s2i / 度))
                :op2 (s2j / 东经 :quant 121.66 :unit (s2k / 度)))
            :aspect state)
        :op2 (s2l / 达到-01
            :ARG0 (s2m / 震级
                :mod (s2o / 里氏)
                :possessor (s2p / 地震))
            :ARG1 (s2q / seismic-quantity :quant 7.2 :unit (s2r / 级))
            :aspect state)
        :op3 (s2s / identity-91
            :ARG1 (s2t / 深度
                :part-of (s2u / 震源))
            :ARG2 (s2v / distance-quantity :quant 15.5 :unit (s2w / 千米))
            :aspect state)
        :op4 (s2y / 观测-01
            :ARG0 (s2z / implicit-argument)
            :ARG1 (s2aa / and
                :op1 (s2ab / 烈度
                    :mod (s2ac / 最大)
                    :mod (s2ad / 6强))
                :op2 (s2ae / 烈度
                    :quant 8
                    :unit (s2af / 度)))
            :place (s2ag / city-district
                :name (s2n2 / name :op1 "和平" :op2 "村")
                :place (s2ah / city-district
                    :name (s2n3 / name :op1 "秀林" :op2 "乡")))
            :mod (s2ai / 并)
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3m / 国家级)
        :ARG1-of (s3i / identity-91
            :ARG2 (s3a / and
                :op1 (s3d1 / date-entity :dayperiod (s3p / 上午) :time (s3h1 / 07h58m18s))
                :op2 (s3d2 / date-entity :time (s3h2 / 07h58m24s)))
            :mod (s3b / 分别)
            :aspect state))
    :place (s3q / 全台)
    :mod (s3g / 共)
    :temporal (s3r / 期间
        :op1 (s3d / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / and
    :op1 (s4a / 造成-01
        :ARG0 (s4b / 地震
            :mod (s4c / 该次))
        :ARG1 (s4d / and
            :op1 (s4e / 罹难-01
                :ARG1 (s4f / 人 :quant 17)
                :aspect performance)
            :op2 (s4g / 受伤-01
                :ARG1 (s4h / 人 :quant 1155)
                :aspect performance)
            :op3 (s4i / 留置-01
                :ARG1 (s4j / 人 :quant 37)
                :aspect performance)
            :op4 (s4k / 失联-00
                :ARG0 (s4l / 人 :quant 2)
                :aspect performance))
        :place (s4m / 全台)
        :temporal (s4n / 截至
            :op1 (s4o / date-entity :year 2024 :month 4 :day 13 :time (s4p / 11h45m)))
        :aspect performance)
    :op2 (s4q / or
        :op1 (s4r / 倒塌-01
            :ARG0 (s4s / 房屋 :quant (s4t / 多) :unit (s4u / 栋))
            :aspect performance)
        :op2 (s4v / 半倒-00
            :ARG0 s4s
            :aspect performance))
    :op3 (s4w / 受到-02
        :ARG0 (s4y / 基建
            :example (s4z / and
                :op1 (s4aa / 道路 :quant (s4ab / 许多))
                :op2 (s4ac / 桥梁)
                :op3 (s4ad / 流水线 :mod (s4ae / 维生))
                :op4 (s4af / 学校)
                :op5 (s4ag / 等)))
        :ARG1 (s4ah / 损毁-01
            :ARG1 s4y
            :extent (s4ai / 程度 :mod (s4aj / 不同)))
        :aspect performance)
    :op4 (s4ak / 严重-01
        :ARG0 (s4al / 灾情
            :part-of (s4am / 东部
                :part (s4an / country :name (s4n1 / name :op1 "台湾")))
            :mod (s4ao / 其中))
        :ARG1-of (s4ap / have-degree-91 :ARG2 (s4aq / 严重) :ARG3 (s4ar / 最为))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / and
    :op1 (s5i / implicit-predicate)
    :op2 (s5c / consecutive
        :op1 (s5t / 停驶-00
            :ARG0 (s5a / and
                :op1 (s5b / 铁路 :name (s5n / name :op1 "台铁" :op2 "北回线"))
                :op2 (s5d / 铁路 :name (s5n2 / name :op1 "高铁"))
                :op3 (s5e / 系统 :mod (s5f / 捷运) :mod (s5g / 各)))
            :manner (s5h / 全面)
            :frequency (s5j / 一度)
            :cause (s5k / 适逢-01
                :ARG0 (s5l / 发生-01 :ARG1 (s5m / 地震))
                :ARG1 (s5o / 时段 :mod (s5p / 通勤) :mod (s5q / 高峰))
                :aspect state)
            :aspect performance)
        :op2 (s5r / 启动-01
            :ARG0 (s5s / 业者 :mod (s5u / 客运) :quant (s5v / 多家))
            :ARG1 (s5w / 接驳 :mod (s5y / 临时)
                :purpose (s5z / 疏运-00 :ARG1 (s5aa / 人潮 :mod (s5ab / 通勤))))
            :temporal (s5ac / 后续)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6b / road :name (s6n / name :op1 "中横公路"))
        :op2 (s6c / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6d / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6g / 均)
    :cause (s6h / 影响-01
        :ARG0 (s6i / 地震)
        :ARG1 s6a
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7x / and
    :op1 (s7a / 发生-01
        :ARG1 (s7b / 地震
            :quant 7
            :unit (s7c / 次)
            :mod (s7d / seismic-quantity :quant 7.0 :scale (s7e / 以上)))
        :place (s7f / country :name (s7n / name :op1 "台湾"))
        :temporal (s7g / 间
            :op1 (s7h / temporal-quantity :quant 50 :unit (s7i / 年) :mod (s7j / 过去)))
        :mod (s7k / 共)
        :aspect performance)
    :op2 (s7l / identity-91
        :ARG1 (s7m / 地震
            :ord (s7o / ordinal-entity :value 1 :unit (s7p / 次))
            :mod (s7q / 最近)
            :mod (s7r / seismic-quantity :quant 7.0 :scale (s7s / 以上)))
        :ARG2 (s7t / 地震
            :name (s7n2 / name :op1 "恒春")
            :temporal (s7u / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9x / and
    :op1 (s9a / 贴出-01
        :ARG0 (s9b / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :mod (s9c / nationality :name (s9n1 / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9d / have-org-role-91
                :ARG2 (s9e / county :name (s9n2 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9f / 立法委员)))
        :ARG1 (s9g / 状况
            :mod (s9h / 灾情)
            :possessor (s9i / 自家))
        :ARG2 (s9j / cultural-artifact :name (s9n3 / name :op1 "Facebook"))
        :temporal (s9k / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9l / 散落-01
        :ARG0 (s9m / 物品 :place (s9o / 屋中))
        :ARG1 (s9p / 地 :quant 1)
        :aspect performance)
    :op3 (s9q / 外宿-00
        :ARG0 (s9r / and
            :op1 (s9s / individual-person :refer-person 3rd :refer-number singular)
            :op2 (s9t / individual-person
                :name (s9n4 / name :op1 "徐榛蔚")
                :ARG1-of (s9u / have-rel-role-91 :ARG2 s9b :ARG3 (s9v / 妻子))
                :ARG1-of (s9w / have-org-role-91
                    :ARG2 (s9y / county :name (s9n5 / name :op1 "花莲" :op2 "县"))
                    :ARG3 (s9z / 县长))))
        :mod (s9aa / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10x / consecutive
    :op1 (s10a / 批评-01
        :ARG0 (s10b / 网友 :quant (s10c / 大批))
        :ARG1 (s10d / and
            :op1 (s10e / 收礼收到手软)
            :op2 (s10f / identity-91 :ARG2 (s10g / 民脂民膏) :mod (s10h / 都))
            :op3 (s10i / 等))
        :temporal (s10j / 后
            :op1 (s10k / 发布-01 :ARG1 (s10l / 视频)))
        :aspect performance)
    :op2 (s10m / 移除-00
        :ARG0 (s10n / individual-person :name (s10o / name :op1 "傅崐萁"))
        :ARG1 s10l
        :temporal (s10p / 随后)
        :aspect performance)
    :op3 (s10q / 表示-01
        :ARG0 s10n
        :ARG1 (s10r / and
            :op1 (s10s / 须-01
                :ARG0 (s10t / person :refer-person 1st :refer-number plural)
                :ARG1 (s10u / 惜福-00 :ARG0 s10t)
                :aspect state)
            :op2 (s10v / 息灾-00
                :ARG0 s10t
                :mod (s10w / 才能)
                :aspect performance)
            :op3 (s10y / 祸延-00
                :ARG0 (s10z / 口业 :mod (s10aa / 任何))
                :ARG1 (s10ab / 子孙)
                :mod (s10ac / 都)
                :condition (s10ad / 造-01 :ARG1 s10z)
                :aspect performance)
            :temporal (s10ae / 自古以来))
        :ARG2 (s10af / 媒体)
        :temporal (s10ag / date-entity :day 6)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11b / 议员
        :quant 28
        :unit (s11c / 位)
        :example (s11d / and
            :op1 (s11e / individual-person
                :name (s11n / name :op1 "张维倩")
                :ARG1-of (s11f / have-org-role-91
                    :ARG2 (s11g / political-organization :name (s11n2 / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                    :ARG3 (s11h / 总召)))
            :op2 (s11i / 等)))
    :ARG1 (s11j / 捐出-01
        :ARG0 (s11k / 人 :mod (s11l / 每))
        :ARG1 (s11m / 薪资 :quant 2000 :unit (s11o / 元))
        :mod (s11p / 共)
        :extent (s11q / monetary-quantity :quant 56000 :unit (s11r / 元))
        :aspect performance)
    :temporal (s11s / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12a / 称-02
        :ARG0 (s12b / individual-person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12c / have-org-role-91
                :ARG2 (s12d / 办公室
                    :mod (s12e / 国会)
                    :possessor (s12f / individual-person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12g / have-org-role-91
                            :ARG2 (s12h / political-party :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12i / 立法委员))))
                :ARG3 (s12j / 主任)))
        :ARG1 (s12k / 离谱-01
            :ARG0 (s12l / 金额 :possessor (s12m / monetary-quantity :quant 56000 :unit (s12o / 元)))
            :degree intensifier
            :aspect state)
        :manner (s12p / 对比-01
            :ARG0 s12b
            :ARG1 (s12q / 所得 :mod (s12r / 薪资) :quant 1 :unit (s12s / 日))
            :instrument (s12t / 捐-01
                :ARG0 (s12u / 职员 :mod (s12v / 全体) :part-of (s12w / government-organization :name (s12n4 / name :op1 "金门县" :op2 "议会")))
                :aspect habitual)
            :aspect performance)
        :mod (s12y / 则)
        :aspect performance)
    :op2 (s12z / 质疑-01
        :ARG0 (s12aa / 公众)
        :ARG1 (s12ab / 发言 :possessor s12b
            :ARG1-of (s12ac / identity-91 :ARG2 (s12ad / 勒索 :mod (s12ae / 道德))))
        :temporal (s12af / 其后)
        :aspect performance)
    :op3 (s12ag / 引用-01
        :ARG0 (s12ah / 网民)
        :ARG1 (s12ai / 言论
            :possessor (s12aj / individual-person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12ak / have-org-role-91 :ARG2 s12h :ARG3 (s12al / 主席)))
            :temporal (s12am / 任内 :op1 (s12an / 台北市长)))
        :purpose (s12ao / 批评-01
            :ARG0 s12ah
            :ARG1 (s12ap / 讨厌-01
                :ARG0 s12aj
                :ARG1 (s12aq / 遇到-01
                    :ARG0 (s12ar / person)
                    :ARG1 (s12as / 地震 :example (s12at / 等))
                    :aspect performance)
                :ARG1-of (s12au / have-degree-91 :ARG2 (s12av / 讨厌) :ARG3 (s12aw / 最))
                :aspect state)
            :ARG2 (s12ax / and
                :op1 (s12ay / 捐-01
                    :ARG0 s12ar
                    :ARG1 (s12az / 薪水 :quant 1 :unit (s12ba / 个月))
                    :aspect performance)
                :op2 (s12bb / 贪污-01
                    :ARG0 s12aj
                    :polarity -
                    :aspect performance)
                :op3 (s12bc / have-91
                    :ARG1 s12aj
                    :ARG2 (s12bd / 钱 :quant (s12be / 那么多))
                    :polarity -
                    :aspect state))
            :aspect performance)
        :mod (s12bf / 更)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 称-02
    :ARG0 (s13b / individual-person
        :name (s13n / name :op1 "张启楷")
        :mod (s13c / 本人))
    :ARG1 (s13d / and
        :op1 (s13e / identity-91
            :ARG1 (s13f / 捐-01
                :ARG0 (s13g / 人 :mod (s13h / 每个))
                :ARG1 (s13i / 多少)
                :place (s13j / 节骨眼 :mod (s13k / 这) :mod (s13l / 救灾))
                :aspect habitual)
            :ARG2 (s13m / 心意 :quant 1 :unit (s13o / 份))
            :mod (s13p / 都)
            :aspect state)
        :op2 (s13q / have-91
            :ARG1 (s13r / 问题 :mod (s13s / 多少))
            :polarity -
            :aspect state)
        :op3 (s13t / 一心-01
            :ARG0 (s13u / 人 :mod (s13v / 台湾) :mod (s13w / 大家) :refer-person 1st :refer-number plural)
            :condition (s13x / and :op1 (s13y / 物质) :op2 (s13z / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1f :overlap s1e)
               (document-creation-time :before s2x)
               (document-creation-time :before s3f)
               (s1f :overlap s3f)
               (document-creation-time :before s4a)
               (s4a :after s4e)
               (document-creation-time :before s5t)
               (document-creation-time :before s5r)
               (s5t :before s5r)
               (document-creation-time :before s6f)
               (document-creation-time :before s7a)
               (document-creation-time :overlap s7l)
               (document-creation-time :before s9a)
               (s9a :overlap s9k)
               (document-creation-time :before s10a)
               (s10a :after s10m)
               (s10m :after s10q)
               (document-creation-time :before s11a)
               (document-creation-time :before s12a)
               (document-creation-time :before s12z)
               (document-creation-time :before s12ag)
               (document-creation-time :before s13a))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2e)
            (author :full-affirmative s2l)
            (author :full-affirmative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s3f)
            (author :full-affirmative s4a)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4i)
            (author :full-affirmative s4k)
            (author :full-affirmative s4r)
            (author :full-affirmative s4v)
            (author :full-affirmative s4w)
            (author :full-affirmative s4ah)
            (author :full-affirmative s4ak)
            (author :full-affirmative s5t)
            (author :full-affirmative s5k)
            (author :full-affirmative s5r)
            (author :full-affirmative s6f)
            (author :full-affirmative s6h)
            (author :full-affirmative s7a)
            (author :full-affirmative s7l)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9q)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s10m)
            (author :full-affirmative s10q)
            (author :full-affirmative s10s)
            (author :full-affirmative s10u)
            (author :full-affirmative s10v)
            (author :full-affirmative s10y)
            (author :full-affirmative s10ad)
            (author :full-affirmative s11a)
            (author :full-affirmative s11j)
            (author :full-affirmative s12a)
            (author :full-affirmative s12k)
            (author :full-affirmative s12p)
            (author :full-affirmative s12t)
            (author :full-affirmative s12z)
            (author :full-affirmative s12ag)
            (author :full-affirmative s12ao)
            (author :full-affirmative s12ap)
            (author :full-affirmative s12aq)
            (author :full-affirmative s12ay)
            (author :full-negative s12bb)
            (author :full-negative s12bc)
            (author :full-affirmative s13a)
            (author :full-affirmative s13e)
            (author :full-affirmative s13f)
            (author :full-negative s13q)
            (author :full-affirmative s13t))
    :coref ((s1d :same-entity s2p)
            (s2p :same-entity s3d)
            (s3d :same-entity s4b)
            (s4b :same-entity s5m)
            (s5m :same-entity s6i)
            (s9b :same-entity s10n)
            (s10l :same-entity s10l)
            (s12f :same-entity s13b)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; name :op1 "花莲"; county :place country; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (40 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (43 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 警报 :mod 级; 级; 级 :mod 国家; 国家; identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24; h07m58s24; identity-91 :mod 分别; 分别; identity-91 :aspect state ... (6 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; 倒塌-01 :ARG1 房屋; and :op2 半倒-01 ... (19 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该次; 该次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op4 失联-00; 失联-00; 失联-00 :ARG1 人; 失联-00 :aspect performance; 造成-01 :place 台; 台; 台 :mod 全; 全; date-entity :time h11m45 ... (41 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op2 高铁; 高铁; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01 ... (17 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 consecutive; consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; 停驶-00 :cause 适逢-01; 适逢-01 :ARG0 发生-01 ... (20 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; 1
  you have, the gold does not: 地震 :quant 7; 发生-01 :place country; country; country :name name; 发生-01 :temporal 间; 间; 间 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 年; 年; temporal-quantity :mod 过去; 过去; 发生-01 :mod 共 ... (2 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; have-org-role-91 :aspect state; 贴出-01 :place platform; platform; platform :name name; 贴出-01 :time date-entity; and :op2 外宿-01; 外宿-01 ... (12 more)
  you have, the gold does not: consecutive; consecutive :op1 贴出-01; have-org-role-91 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG3 委员; 状况 :possessor 自家; 自家; 贴出-01 :ARG2 cultural-artifact; cultural-artifact; cultural-artifact :name name; 贴出-01 :temporal date-entity; consecutive :op2 外宿-00; 外宿-00 ... (19 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; consecutive :op2 移除-01; 移除-01; 移除-01 :ARG0 individual-person; individual-person; individual-person :name name; name; 移除-01 :ARG1 视频 ... (38 more)
  you have, the gold does not: 网友 :quant 大批; 大批; 批评-01 :ARG1 individual-person; 批评-01 :ARG2 and; 收礼-01 :manner 手软; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :aspect state; and :op3 等; 等; consecutive :op2 移除-00; 移除-00 ... (35 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党" ... (16 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; name :op2 "议会"; name :op3 "民主"; name :op4 "进步"; name :op5 "党" ... (19 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "国会"; name :op2 "办公室" ... (70 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 委员; 委员; 委员 :mod 立法 ... (84 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾 ... (16 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :place 节骨眼; 节骨眼 :mod 这; 这 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 停驶-01(s5)) ... (54 more)
  you have, the gold does not: (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :overlap 地震(s3)); (地震(s1) :same-entity 地震(s3)); (造成-01(s4) :before 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 倒-01(s4)); (author :full-affirmative 严重-01(s4)); (地震(s3) :same-entity 地震(s4)); (document-creation-time :before 停驶-00(s5)); (停驶-00(s5) :overlap 适逢-01(s5)); (停驶-00(s5) :after 启动-01(s5)); (启动-01(s5) :overlap 疏运-00(s5)); (author :full-affirmative 停驶-00(s5)); (author :full-affirmative 疏运-00(s5)) ... (45 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 近海 :op1 county; name :op1 "花莲"; name :op2 "县"; county :place country; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time 07h58m09s; 07h58m09s
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (47 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (27 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :dayperiod 上午; 上午; date-entity :time 07h58m18s; 07h58m18s; date-entity :time 07h58m24s; 07h58m24s; identity-91 :mod 分别; 分别; identity-91 :aspect state; 发布-01 :place 全台; 全台 ... (2 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01 ... (19 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该次; 该次; and :op4 失联-00; 失联-00; 失联-00 :ARG0 人; 失联-00 :aspect performance; 造成-01 :place 全台; 全台; date-entity :time 11h45m; 11h45m; and :op2 or; or; or :op1 倒塌-01 ... (36 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; and :op2 高铁; 高铁; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 启动-01 :ARG1 and; and ... (18 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 consecutive; consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op1 铁路; 铁路; 铁路 :name name; and :op2 铁路; 铁路; 铁路 :name name; name ... (17 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; 地震 :quant 1; 1; identity-91 :ARG2 earthquake; earthquake; earthquake :name name ... (2 more)
  you have, the gold does not: 地震 :quant 7; 发生-01 :place country; country; country :name name; 发生-01 :temporal 间; 间; 间 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 年; 年; temporal-quantity :mod 过去; 过去; 发生-01 :mod 共 ... (9 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state; 贴出-01 :place platform; platform ... (19 more)
  you have, the gold does not: individual-person :mod nationality; nationality; nationality :name name; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG2 county; name :op2 "县"; have-org-role-91 :ARG3 立法委员; 立法委员; 状况 :possessor 自家; 自家; 贴出-01 :ARG2 cultural-artifact; cultural-artifact; cultural-artifact :name name ... (29 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; 发布-01 :aspect performance; consecutive :op2 移除-01; 移除-01 ... (48 more)
  you have, the gold does not: 网友 :quant 大批; 大批; and :op1 收礼收到手软; 收礼收到手软; and :op3 等; 等; consecutive :op2 移除-00; 移除-00; 移除-00 :ARG0 individual-person; 移除-00 :ARG1 视频; 移除-00 :temporal 随后; 随后; 移除-00 :aspect performance; and :op1 须-01 ... (23 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党" ... (16 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; name :op2 "议会"; name :op3 "民主"; name :op4 "进步"; name :op5 "党" ... (19 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "国会"; name :op2 "办公室"; name :op3 "主任" ... (71 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 立法委员; 立法委员; have-org-role-91 :ARG3 主任; 主任; 金额 :possessor monetary-quantity ... (68 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾 ... (10 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :place 节骨眼; 节骨眼 :mod 这; 这 ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)) ... (60 more)
  you have, the gold does not: (发生-01(s1) :overlap date-entity(s1)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-entity 地震(s2)); (document-creation-time :before 发布-01(s3)); (发生-01(s1) :overlap 发布-01(s3)); (地震(s2) :same-entity 地震(s3)); (造成-01(s4) :after 罹难-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)); (author :full-affirmative 受到-02(s4)); (author :full-affirmative 严重-01(s4)); (地震(s3) :same-entity 地震(s4)); (document-creation-time :before 停驶-00(s5)); (document-creation-time :before 启动-01(s5)); (停驶-00(s5) :before 启动-01(s5)); (author :full-affirmative 停驶-00(s5)); (地震(s4) :same-entity 地震(s5)); (地震(s5) :same-entity 地震(s6)); (document-creation-time :overlap identity-91(s7)); (贴出-01(s9) :overlap date-entity(s9)); (author :full-affirmative 外宿-00(s9)); (批评-01(s10) :after 移除-00(s10)); (移除-00(s10) :after 表示-01(s10)); (author :full-affirmative identity-91(s10)); (author :full-affirmative 移除-00(s10)); (author :full-affirmative 须-01(s10)) ... (18 more)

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
    :op1 (s1b / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1r / have-org-role-91
                :ARG2 (s1o / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1t / 教宗)))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1d / 神父)
            :ARG1 (s1e / 结合-02
                :ARG1 (s1f / 伴侣
                    :mod (s1g / 同性)))
            :aspect performance)
        :aspect performance)
    :op2 (s1h / 认为-01
        :ARG0 s1p
        :ARG1 (s1i / 受到-01
            :polarity -
            :ARG0 (s1j / implicit-argument)
            :ARG1 (s1k / 考究
                :mod (s1l / 道德))
            :temporal (s1m / 获得-01
                :ARG0 s1j
                :ARG1 (s1q / and
                    :op1 (s1u / 恩典
                        :possessor (s1v / 上帝))
                    :op2 (s1w / 慈爱
                        :possessor s1v))
                :aspect performance)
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
            :op2 (s2k / 进行-04
                :polarity -
                :ARG0 (s2l / 仪式
                    :mod (s2m / 祝福))
                :temporal (s2o / 结合-02
                    :mod (s2q / 民事)
                    :aspect state)
                :aspect performance)
            :op3 (s2r / 出现-01
                :polarity -
                :ARG1 (s2s / and
                    :op1 (s2t / 服饰
                        :possessor (s2u / 婚礼))
                    :op2 (s2v / 手势
                        :possessor s2u))
                :mod (s2w / 亦)
                :aspect performance))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / 宣布-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3r / have-org-role-91
            :ARG3 (s3t / 教宗)))
    :ARG1 (s3b / and
        :op1 (s3c / 允许-01
            :ARG1 (s3d / 神父)
            :ARG2 (s3e / 祝福-01
                :ARG0 s3d
                :ARG1 (s3f / 伴侣
                    :mod (s3g / 同性))
                :condition (s3h / 情况
                    :mod (s3i / 某些))
                :aspect performance)
            :aspect performance)
        :op2 (s3j / 具有-01
            :ARG0 (s3k / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s3l / 意义
                :mod (s3m / 重要))
            :affectee (s3o / 社区
                :mod (s3q / 同性恋)
                :part-of (s3s / religious-organization
                    :name (s3n2 / name :op1 "罗马" :op2 "天主教会")))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4v / country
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
                :condition (s4k / 情况
                    :mod (s4l / 某些))
                :aspect performance)
            :aspect performance)
        :ARG2 (s4m / and
            :op1 (s4o / 成为-01
                :polarity -
                :ARG0 (s4q / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s4r / 一部分
                    :part-of (s4s / 仪式
                        :mod (s4t / 正式)
                        :mod (s4u / 教堂)))
                :aspect state)
            :op2 (s4w / 联系-02
                :polarity -
                :mod (s4x / 也)
                :ARG0 s4q
                :ARG1 (s4y / or
                    :op1 (s4z / 结合-02
                        :mod (s4z2 / 民事))
                    :op2 (s4z3 / 婚礼))
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5r / have-org-role-91
                :ARG3 (s5t / 教宗)))
        :ARG1 (s5c / 文件
            :quant 1
            :unit (s5d / 份)
            :ARG1-of (s5e / 发布-01
                :ARG0 (s5v / country
                    :name (s5n2 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5f / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5g / 宣布-01
        :ARG0 s5p
        :ARG1 (s5h / 变化
            :mod (s5i / 这一)
            :ARG1-of (s5j / identity-91
                :ARG2 (s5k / or
                    :op1 (s5l / 阻止-01
                        :polarity -
                        :ARG0 (s5m / 人
                            :refer-number plural)
                        :ARG1 (s5o / 接触-01
                            :ARG0 (s5q / and
                                :op1 (s5q2 / 教会)
                                :op2 (s5x / 人
                                    :ARG0-of (s5s / 寻求-01
                                        :ARG1 (s5u / 帮助-01
                                            :ARG0 (s5w / 上帝))
                                        :instrument (s5y / 祝福
                                            :mod (s5z / 简单))
                                        :condition (s5z2 / 情况
                                            :quant (s5z3 / 各种))
                                        :aspect state)))
                            :aspect performance)
                        :aspect habitual)
                    :op2 (s5z4 / 禁止-01
                        :polarity -
                        :ARG0 s5m
                        :ARG1 s5o
                        :aspect habitual))
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6v / country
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
                            :quant (s6j / 所有))
                        :aspect state)
                    :op2 (s6k / 接纳-01
                        :ARG0 (s6l / 天主)
                        :ARG1 (s6m / 人
                            :quant (s6o / 所有))
                        :aspect state)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6q / 指出-01
        :ARG0 (s6r / 文件
            :mod (s6s / 该))
        :ARG1 (s6t / 须-01
            :ARG0 (s6u / 神父)
            :ARG1 (s6w / 做出-01
                :ARG0 s6u
                :ARG1 (s6x / 决定)
                :place (s6y / 上
                    :op1 (s6z / 基础
                        :mod (s6z2 / 逐案)))
                :aspect performance)
            :aspect state)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7v / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG0 s7v
        :ARG1 (s7c / 婚姻)
        :ARG2 (s7d / 之间
            :op1 (s7e / and
                :op1 (s7f / 男
                    :quant 1)
                :op2 (s7g / 女
                    :quant 1)))
        :mod (s7h / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8r / have-org-role-91
            :ARG2 (s8o / government-organization
                :name (s8n2 / name :op1 "教义" :op2 "部"))
            :ARG3 (s8t / 部长))
        :ARG1-of (s8r2 / have-org-role-91
            :ARG3 (s8u / 主教
                :mod (s8w / 总)))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / individual-person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8b / 坚定-01
        :ARG1 (s8c / 声明
            :mod (s8d / 新))
        :topic (s8e / 教义
            :mod (s8f / 传统)
            :possessor (s8g / 教会)
            :topic (s8h / 婚姻))
        :mod (s8j / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :polarity -
    :ARG1 (s9b / 人
        :mod (s9c / 那些)
        :ARG0-of (s9d / 接受-01
            :ARG1 (s9e / 祝福)
            :aspect habitual))
    :ARG2 (s9f / 达到-01
        :ARG0 s9b
        :ARG1 (s9g / and
            :op1 (s9h / 完美
                :mod (s9i / 道德))
            :op2 (s9j / 分析-01
                :mod (s9k / 彻底)
                :mod (s9l / 道德)
                :aspect performance))
        :temporal (s9m / 事先)
        :aspect performance)
    :source (s9n / 声明
        :mod (s9o / 这份))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10v / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity
        :year 2021)
    :ARG1 (s10b / 祝福-01
        :polarity -
        :ARG0 (s10c / 神父)
        :ARG1 (s10e / 婚姻
            :mod (s10f / 同性))
        :cause (s10g / 祝福-01
            :polarity -
            :ARG0 (s10h / 上帝)
            :ARG1 (s10i / 罪恶)
            :aspect habitual)
        :aspect habitual)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / identity-91
        :ARG1 (s11c / 祝福)
        :ARG2 (s11d / 仪式
            :quant 1
            :unit (s11e / 种)
            :mod (s11f / 礼拜-00)
            :mod (s11g / or
                :op1 (s11g2 / 祈祷)
                :op2 (s11g3 / 祈求)))
        :place (s11h / building
            :name (s11n / name :op1 "天主教堂"))
        :aspect state)
    :op2 (s11i / 执行-01
        :ARG0 (s11j / 神父)
        :ARG1 s11c
        :frequency (s11k / 通常)
        :aspect habitual)
    :op3 (s11l / 请求-01
        :ARG0 s11j
        :ARG1 (s11m / 上帝)
        :ARG2 (s11o / 表示-01
            :ARG0 s11m
            :ARG1 (s11p / 仁慈)
            :ARG2 (s11q / or
                :op1 (s11r / 人
                    :ARG1-of (s11s / 祝福-01
                        :aspect performance))
                :op2 (s11t / 人民))
            :aspect performance)
        :aspect habitual)
    :op4 (s11u / but-91
        :ARG1 (s11v / 改变-01
            :polarity -
            :ARG0 s11h
            :ARG1 (s11w / 立场
                :mod (s11x / 基本)
                :possessor s11h)
            :aspect performance)
        :ARG2 (s11y / 表明-01
            :ARG0 (s11z / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s11z2 / 缓和-01
                :ARG1 (s11z3 / 立场
                    :possessor s11h
                    :topic (s11z4 / 问题
                        :mod (s11z5 / 这个)))
                :extent (s11z6 / 一定)
                :aspect performance)
            :aspect performance)))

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
        :ARG0 s12p
        :ARG1 (s12f / 吸引-02
            :ARG0 s12p
            :ARG1 (s12g / 群体
                :mod (s12h / 性)
                :mod (s12i / 少数))
            :ARG2 (s12j / 进入-01
                :ARG0 s12g
                :ARG1 (s12k / 教会)
                :aspect performance)
            :manner (s12l / 改变-01
                :ARG0 s12p
                :ARG1 (s12m / 教义
                    :mod (s12o / 道德)
                    :quant (s12q / 某些))
                :aspect performance)
            :aspect performance)
        :temporal (s12r / 一直)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / have-example-91
    :ARG1 (s13b / implicit-predicate)
    :ARG2 (s13c / but-91
        :ARG1 (s13d / 教导-01
            :ARG0 (s13e / 教会)
            :ARG2 (s13f / identity-91
                :polarity -
                :ARG1 (s13g / and
                    :op1 (s13h / 同性恋者)
                    :op2 (s13i / 吸引-01
                        :mod (s13j / 同性)))
                :ARG2 (s13k / 罪)
                :aspect state)
            :aspect habitual)
        :ARG2 (s13l / identity-91
            :ARG1 (s13m / 行为
                :mod (s13n / 性)
                :mod (s13o / 同性))
            :ARG2 s13k
            :mod (s13p / 却)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :after s1c)
               (s1b :overlap s1h)
               (s1h :overlap s1i)
               (s1i :overlap s1m)
               (document-creation-time :before s2b)
               (s2b :overlap s2d)
               (s2b :overlap s2k)
               (s2k :overlap s2o)
               (s2b :overlap s2r)
               (document-creation-time :before s3a)
               (s3a :overlap s3c)
               (s3c :after s3e)
               (s3a :overlap s3j)
               (document-creation-time :before s4a)
               (s4a :overlap s4c)
               (s4c :after s4e)
               (s4a :overlap s4o)
               (s4a :overlap s4w)
               (document-creation-time :before s5b)
               (s5b :after s5e)
               (s5b :overlap s5g)
               (s5g :overlap s5l)
               (s5g :overlap s5z4)
               (s5l :overlap s5o)
               (s5o :overlap s5s)
               (document-creation-time :before s6b)
               (s6b :overlap s6c)
               (s6c :overlap s6g)
               (s6c :overlap s6k)
               (s6b :overlap s6q)
               (s6q :overlap s6t)
               (s6t :overlap s6w)
               (document-creation-time :before s7a)
               (s7a :overlap s7b)
               (document-creation-time :before s8a)
               (s8a :overlap s8b)
               (document-creation-time :before s9a)
               (s9a :overlap s9f)
               (s9f :overlap s9j)
               (s9a :overlap s9d)
               (document-creation-time :depends-on s10d)
               (document-creation-time :after s10d)
               (s10d :overlap s10a)
               (s10a :overlap s10b)
               (s10b :overlap s10g)
               (document-creation-time :overlap s11b)
               (document-creation-time :overlap s11i)
               (document-creation-time :overlap s11l)
               (s11l :overlap s11o)
               (s11o :overlap s11s)
               (document-creation-time :before s11u)
               (s11u :overlap s11v)
               (s11u :overlap s11y)
               (s11y :overlap s11z2)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (document-creation-time :before s12e)
               (s12e :overlap s12f)
               (s12f :overlap s12j)
               (s12f :overlap s12l)
               (document-creation-time :overlap s13d)
               (s13d :overlap s13f)
               (s13d :overlap s13l))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :neutral-affirmative s1c)
            (author :full-affirmative s1h)
            (author :full-negative s1i)
            (author :full-affirmative s1m)
            (author :full-affirmative s2b)
            (author :full-affirmative s2d)
            (author :full-negative s2k)
            (author :full-affirmative s2o)
            (author :full-negative s2r)
            (author :full-affirmative s3a)
            (author :full-affirmative s3c)
            (author :neutral-affirmative s3e)
            (author :full-affirmative s3j)
            (author :full-affirmative s4a)
            (author :full-affirmative s4c)
            (author :neutral-affirmative s4e)
            (author :full-negative s4o)
            (author :full-negative s4w)
            (author :full-affirmative s5b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5g)
            (author :full-negative s5l)
            (author :full-negative s5z4)
            (author :full-affirmative s5o)
            (author :neutral-affirmative s5s)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-affirmative s6w)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8b)
            (author :full-negative s9a)
            (author :full-affirmative s9d)
            (author :full-negative s9f)
            (author :full-negative s9j)
            (author :full-affirmative s10a)
            (author :full-negative s10b)
            (author :full-negative s10g)
            (author :full-affirmative s11b)
            (author :full-affirmative s11i)
            (author :full-affirmative s11l)
            (author :full-affirmative s11o)
            (author :full-affirmative s11s)
            (author :full-negative s11v)
            (author :full-affirmative s11y)
            (author :full-affirmative s11z2)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12f)
            (author :full-affirmative s12j)
            (author :full-affirmative s12l)
            (author :full-affirmative s13d)
            (author :full-negative s13f)
            (author :full-affirmative s13l))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1d :same-entity s3d)
            (s3d :same-entity s4d)
            (s4d :same-entity s6u)
            (s6u :same-entity s10c)
            (s1f :same-entity s3f)
            (s3f :same-entity s4g)
            (s5c :same-entity s6r)
            (s8c :same-entity s9n)
            (s1c :same-event s3e)
            (s3e :same-event s4e)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1x / and
    :op1 (s1p / 批准-01
        :ARG0 (s1a / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1b / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1c / 结合-01
                :ARG0 (s1t / 伴侣
                    :mod (s1m / 同性)))
            :aspect habitual)
        :aspect performance)
    :op2 (s1k / 认为-01
        :ARG0 s1a
        :ARG1 (s1e / 受到-01
            :polarity -
            :ARG0 (s1i / implicit-argument)
            :ARG1 (s1g / 考究-01
                :mod (s1d / 道德))
            :temporal (s1w / 获得-01
                :ARG0 s1i
                :ARG1 (s1y / and
                    :op1 (s1z / 恩典
                        :possessor (s1u / 上帝))
                    :op2 (s1z2 / 慈爱
                        :possessor s1u))
                :aspect performance)
            :aspect habitual)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG1 (s2c / 重申-01
        :ARG0 (s2a / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2x / and
            :op1 (s2i / identity-91
                :ARG1 (s2m / 婚姻)
                :ARG2 (s2z / 之间
                    :op1 (s2y / and
                        :op1 (s2o / 男 :quant 1)
                        :op2 (s2f / 女 :quant 1)))
                :mod (s2j / 只)
                :aspect state)
            :op2 (s2p / 进行-01
                :polarity -
                :ARG1 (s2r / 仪式
                    :topic (s2s / 祝福-01
                        :aspect habitual))
                :temporal (s2k / 结合-01
                    :mod (s2l / 民事)
                    :aspect state)
                :aspect habitual)
            :op3 (s2q / 出现-01
                :polarity -
                :mod (s2t / 亦)
                :ARG1 (s2u / and
                    :op1 (s2v / 服饰
                        :possessor (s2w / 婚礼))
                    :op2 (s2w2 / 手势
                        :possessor s2w))
                :aspect habitual))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / and
    :op1 (s3c / 宣布-01
        :ARG0 (s3a / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3d / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3f / 祝福-01
                :ARG0 s3s
                :ARG1 (s3t / 伴侣
                    :mod (s3m / 同性))
                :condition (s3q / 情况
                    :mod (s3k / 某些))
                :aspect habitual)
            :aspect state)
        :aspect performance)
    :op2 (s3e / 具有-01
        :ARG0 (s3r / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s3y / 意义
            :mod (s3z / 重要))
        :affectee (s3o / 社区
            :mod (s3g / 同性恋)
            :place (s3u / religious-organization
                :name (s3n2 / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4e / 表示-01
    :ARG0 (s4v / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4d / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4f / 祝福-01
                :ARG0 s4s
                :ARG1 (s4a / and
                    :op1 (s4t / 伴侣
                        :mod (s4m / 同性))
                    :op2 (s4t2 / 伴侣
                        :mod (s4r / 传统
                            :polarity -)))
                :aspect habitual)
            :condition (s4q / 情况
                :mod (s4k / 某些))
            :aspect state)
        :ARG2 (s4x / and
            :op1 (s4c / 成为-01
                :polarity -
                :ARG0 (s4i / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s4p / 部分
                    :quant 1
                    :part (s4y / 仪式
                        :mod (s4z / 正式)
                        :mod (s4z2 / 教堂)))
                :aspect state)
            :op2 (s4l / 联系-02
                :polarity -
                :mod (s4o / 也)
                :ARG0 s4i
                :ARG1 (s4u / or
                    :op1 (s4w / 结合-01
                        :mod (s4w2 / 民事))
                    :op2 (s4h / 婚礼))
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5x / and
    :op1 (s5p / 批准-01
        :ARG0 (s5a / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5d / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5v / country
                    :name (s5n2 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5t / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5c / 宣布-01
        :ARG0 s5a
        :ARG1 (s5b / 变化
            :mod (s5m / 这))
        :aspect performance)
    :op3 (s5q / and
        :op1 (s5r / 阻止-01
            :polarity -
            :ARG0 (s5g / 人
                :refer-number plural)
            :ARG1 (s5k / 接触-01
                :ARG0 (s5l / 教会)
                :ARG1 (s5o / 人
                    :ARG0-of (s5y / 寻求-01
                        :ARG1 (s5z / 帮助
                            :possessor (s5w / 上帝))
                        :manner (s5i / 祝福
                            :mod (s5j2 / 简单))
                        :aspect habitual)
                    :condition (s5s / 情况
                        :quant (s5e / 各种)))
                :aspect habitual)
            :aspect habitual)
        :op2 (s5r2 / 禁止-01
            :polarity -
            :ARG0 s5g
            :ARG1 s5k
            :aspect habitual)))

# ::snt 6
# sentence level graph:
(s6e / 表示-01
    :ARG0 (s6v / country
        :name (s6n / name :op1 "梵蒂冈"))
    :ARG1 (s6b / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6t / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s6m / 标志
                :topic (s6a / and
                    :op1 (s6w / 欢迎-01
                        :ARG0 (s6g / 上帝)
                        :ARG1 (s6p / 人
                            :quant (s6q / 所有))
                        :aspect habitual)
                    :op2 (s6w2 / 接纳-01
                        :ARG0 (s6h / 天主)
                        :ARG1 (s6p2 / 人
                            :quant (s6q2 / 所有))
                        :aspect habitual)))
            :aspect state)
        :ARG2 (s6z / 指出-01
            :ARG0 (s6f / 文件
                :mod (s6k / 该))
            :ARG1 (s6x / 须-01
                :ARG0 (s6s / 神父)
                :ARG1 (s6d / 做出-01
                    :ARG0 s6s
                    :ARG1 (s6j / 决定)
                    :place (s6o / 上
                        :op1 (s6y / 基础
                            :mod (s6i / 逐案)))
                    :aspect habitual)
                :aspect state)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7e / 表示-01
    :ARG0 (s7v / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7s / 视-02
        :ARG0 (s7i / implicit-argument)
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7z / 之间
            :op1 (s7y / and
                :op1 (s7o / 男 :quant 1)
                :op2 (s7f / 女 :quant 1)))
        :mod (s7r / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8e / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name :op1 "教义" :op2 "部"))
            :ARG3 (s8b / 部长))
        :ARG1-of (s8h2 / have-org-role-91
            :ARG3 (s8c / 总主教))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8p / individual-person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8f / 坚定-01
        :ARG1 (s8s / 声明
            :mod (s8m / 新))
        :mod (s8r / 仍然)
        :topic (s8t / 教义
            :mod (s8u / 传统)
            :topic (s8w / 婚姻)
            :possessor (s8g / 教会))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9q / 要求-02
    :polarity -
    :ARG1 (s9p / 人
        :mod (s9d / 那些)
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9b / 祝福)
            :aspect habitual))
    :ARG2 (s9r / 达到-01
        :ARG0 s9p
        :ARG1 (s9x / and
            :op1 (s9w / 完美
                :mod (s9m / 道德))
            :op2 (s9y / 分析
                :mod (s9z / 彻底)
                :mod (s9m2 / 道德)))
        :temporal (s9t / 事先)
        :aspect habitual)
    :ARG1-of (s9s / have-source-91
        :ARG2 (s9c / 声明
            :mod (s9k / 这份)))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10e / 表示-01
    :ARG0 (s10v / country
        :name (s10n / name :op1 "梵蒂冈"))
    :ARG1 (s10b / 祝福-01
        :polarity -
        :ARG0 (s10s / 神父)
        :ARG1 (s10m / 婚姻
            :mod (s10t / 同性))
        :cause (s10c / 祝福-01
            :polarity -
            :ARG0 (s10g / 上帝)
            :ARG1 (s10z / 罪恶)
            :aspect habitual)
        :aspect habitual)
    :temporal (s10d / date-entity :year 2021)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11x / and
    :op1 (s11i / identity-91
        :ARG1 (s11b / 祝福-01
            :aspect state)
        :ARG2 (s11r / 仪式
            :quant 1
            :unit (s11u / 种)
            :mod (s11l / 礼拜)
            :mod (s11o / or
                :op1 (s11p / 祈祷)
                :op2 (s11q / 祈求)))
        :place (s11c / religious-organization
            :name (s11n / name :op1 "天主教堂"))
        :aspect state)
    :op2 (s11e / 执行-01
        :ARG0 (s11s / 神父)
        :ARG1 s11b
        :frequency (s11f / 通常)
        :aspect habitual)
    :op3 (s11k / 请求-01
        :ARG0 s11s
        :ARG1 (s11g / 上帝)
        :ARG2 (s11t / 表示-01
            :ARG0 s11g
            :ARG1 (s11y / 仁慈)
            :ARG2 (s11w / or
                :op1 (s11h / 人
                    :ARG1-of (s11z / 祝福-01))
                :op2 (s11m / 人民)))
        :aspect habitual)
    :op4 (s11d / but-91
        :ARG1 (s11a / 改变-01
            :polarity -
            :ARG0 (s11c2 / religious-organization
                :name (s11n2 / name :op1 "天主教堂"))
            :ARG1 (s11j / 立场
                :mod (s11v / 基本)
                :possessor s11c2)
            :aspect performance)
        :ARG2 (s11h2 / 表明-01
            :ARG0 (s11t2 / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s11m2 / 缓和-01
                :ARG1 (s11j2 / 立场
                    :topic (s11q2 / 问题
                        :mod (s11z2 / 这个))
                    :possessor (s11c3 / religious-organization
                        :name (s11n3 / name :op1 "天主教堂")))
                :quant (s11y2 / 一定)
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12d / 当选-01
        :ARG0 (s12a / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12t / date-entity :year 2013)
        :aspect performance)
    :op2 (s12s / 试图-01
        :ARG0 s12a
        :mod (s12y / 一直)
        :ARG1 (s12c / 吸引-02
            :ARG0 s12a
            :ARG1 (s12g / 群体
                :mod (s12m / 性)
                :mod (s12m2 / 少数))
            :ARG2 (s12i / 进入-01
                :ARG0 s12g
                :ARG1 (s12h / 教会))
            :medium (s12k / 改变-01
                :ARG0 s12a
                :ARG1 (s12q / 教义
                    :mod (s12b / 道德)
                    :quant (s12w / 某些))
                :aspect performance)
            :aspect performance)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13e / have-example-91
    :ARG1 (s13i / implicit-predicate)
    :ARG2 (s13b / but-91
        :ARG1 (s13c / 教导-01
            :ARG0 (s13h / 教会)
            :ARG1 (s13a / and
                :op1 (s13t / 者
                    :mod (s13g / 同性恋))
                :op2 (s13x / 吸引
                    :mod (s13m / 同性)))
            :ARG2 (s13z / identity-91
                :polarity -
                :ARG1 (s13a2 / and
                    :op1 s13t
                    :op2 s13x)
                :ARG2 (s13r / 罪)
                :aspect state)
            :aspect habitual)
        :ARG2 (s13d / identity-91
            :mod (s13o / 却)
            :ARG1 (s13y / 性行为
                :mod (s13m2 / 同性))
            :ARG2 (s13r2 / 罪)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1p :overlap s1k)
               (s1k :overlap s1w)
               (document-creation-time :before s2c)
               (document-creation-time :before s3c)
               (document-creation-time :before s4e)
               (document-creation-time :before s5p)
               (s5p :overlap s5t)
               (s5p :overlap s5c)
               (document-creation-time :before s6e)
               (document-creation-time :before s7e)
               (document-creation-time :before s8e)
               (document-creation-time :before s9q)
               (document-creation-time :before s10e)
               (s10e :overlap s10d)
               (s10d :before s10b)
               (document-creation-time :overlap s11i)
               (document-creation-time :overlap s11e)
               (document-creation-time :overlap s11k)
               (document-creation-time :before s11a)
               (document-creation-time :before s11m2)
               (document-creation-time :before s12d)
               (s12d :overlap s12t)
               (s12d :overlap s12s)
               (document-creation-time :overlap s13c)
               (document-creation-time :overlap s13d))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1k)
            (author :neutral-affirmative s1b)
            (author :full-negative s1e)
            (author :full-affirmative s1w)
            (author :full-affirmative s2c)
            (author :full-affirmative s2i)
            (author :partial-negative s2p)
            (author :partial-negative s2q)
            (author :full-affirmative s3c)
            (author :full-affirmative s3d)
            (author :neutral-affirmative s3f)
            (author :full-affirmative s3e)
            (author :full-affirmative s4e)
            (author :full-affirmative s4d)
            (author :neutral-affirmative s4f)
            (author :partial-negative s4c)
            (author :partial-negative s4l)
            (author :full-affirmative s5p)
            (author :full-affirmative s5c)
            (author :full-affirmative s5f)
            (author :partial-negative s5r)
            (author :partial-negative s5r2)
            (author :full-affirmative s5k)
            (author :neutral-affirmative s5y)
            (author :full-affirmative s6e)
            (author :full-affirmative s6z)
            (author :partial-affirmative s6c)
            (author :full-affirmative s6w)
            (author :full-affirmative s6w2)
            (author :full-affirmative s6x)
            (s6x :unspecified s6d)
            (author :full-affirmative s7e)
            (author :full-affirmative s7s)
            (author :full-affirmative s8e)
            (author :full-affirmative s8f)
            (author :partial-negative s9q)
            (s9q :unspecified s9r)
            (author :full-affirmative s9a)
            (author :full-affirmative s10e)
            (author :full-negative s10b)
            (author :full-negative s10c)
            (author :full-affirmative s11i)
            (author :full-affirmative s11e)
            (author :full-affirmative s11k)
            (author :full-affirmative s11t)
            (author :full-negative s11a)
            (author :full-affirmative s11m2)
            (author :full-affirmative s11h2)
            (author :full-affirmative s12d)
            (author :full-affirmative s12s)
            (author :full-affirmative s12c)
            (author :full-affirmative s12k)
            (author :full-affirmative s13c)
            (author :full-negative s13z)
            (author :full-affirmative s13d))
    :coref ((s1a :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s5a)
            (s5a :same-entity s12a)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s3t :same-entity s4t)
            (s1b :same-event s3f)
            (s3f :same-event s4f)
            (s1u :same-entity s6g)
            (s6g :same-entity s10g)
            (s11c :same-entity s11c2)))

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
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 认为-01 :ARG0 person; 考究 :topic 道德; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 结合-02; 结合-02; 结合-02 :ARG1 伴侣; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 implicit-argument; implicit-argument; 考究 :mod 道德; 获得-01 :ARG0 implicit-argument; 恩典 :possessor 上帝 ... (1 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻 ... (19 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state ... (15 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马; 允许-01 :aspect state
  you have, the gold does not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 宣布-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 允许-01 :aspect performance; and :op2 具有-01; 具有-01 :ARG0 thing; thing; thing :refer-person 3rd ... (7 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分; 部分 ... (14 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect performance; 允许-01 :aspect performance; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :polarity -; 成为-01 :ARG0 thing; thing ... (21 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化; 变化 :mod 这; 这 ... (35 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化; 变化 :mod 这一; 这一 ... (25 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 标志 :topic and; 欢迎-01 :aspect state; 人; 人 :quant 所有; 所有; 接纳-01 :aspect state; 表示-01 :aspect performance; 指出-01 :ARG1 须-01; 须-01 ... (12 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教 ... (11 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 主教; 主教 ... (11 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 分析 :mod 彻底; implicit-predicate :aspect performance; 要求-02 :place 声明; 要求-02 :aspect performance
  you have, the gold does not: 接受-01 :aspect habitual; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :mod 彻底; 分析-01 :mod 道德; 分析-01 :aspect performance; 要求-02 :source 声明; 要求-02 :aspect habitual
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect habitual; 祝福-01 :aspect habitual; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 仪式 :mod 礼拜; 礼拜; 执行-01 :mod 通常; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; and :snt2 but-91 ... (19 more)
  you have, the gold does not: 仪式 :quant 1; 仪式 :unit 种; 种; 仪式 :mod 礼拜-00; 礼拜-00; identity-91 :place building; building; building :name name; name; name :op1 "天主教堂"; 执行-01 :frequency 通常; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人 ... (19 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 吸引-01 :manner 改变-01; 教义 :mod 某些; 吸引-01 :aspect habitual; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 吸引-02 :manner 改变-01; 改变-01 :ARG0 individual-person; 教义 :quant 某些 ... (2 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; 吸引; 吸引 :mod 同性; contrast-91 :ARG2 identity-91; identity-91 :ARG1 性行为; 性行为 ... (3 more)
  you have, the gold does not: have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG2 identity-91; and :op1 同性恋者; 同性恋者; and :op2 吸引-01; 吸引-01; 吸引-01 :mod 同性; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :ARG1 行为 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :after 祝福-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-04(s2)); (进行-04(s2) :overlap 结合-02(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-04(s2)); (author :full-affirmative 结合-02(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :after 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :neutral-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)) ... (122 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; 认为-01 :ARG0 person; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德; 受到-01 :aspect state; 上帝 :possessor 恩典 ... (2 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 结合-01 :ARG0 伴侣; 祝福-01 :aspect habitual; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 implicit-argument; implicit-argument; 受到-01 :ARG1 考究-01; 考究-01; 考究-01 :mod 道德; 获得-01 :ARG0 implicit-argument ... (3 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻 ... (19 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state ... (16 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 允许-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect habitual; and :op2 具有-01; 具有-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular ... (6 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :mod 教堂; 教堂 :mod 正式 ... (9 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 允许-01 :condition 情况; 允许-01 :aspect state; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :polarity -; 成为-01 :ARG0 thing; thing ... (17 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化; 变化 :quant 1; and :op3 implicit-predicate ... (38 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化; and :op3 and; and :op1 阻止-01 ... (23 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 标志 :mod and; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state ... (1 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 标志 :topic and; 欢迎-01 :aspect habitual; 人; 人 :quant 所有; 所有; 接纳-01 :aspect habitual; 指出-01 :ARG1 须-01 ... (14 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 implicit-argument; implicit-argument; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教; identity-91 :ARG1 person; identity-91 :ARG2 person; person ... (8 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 总主教; 总主教; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person ... (6 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance; 要求-02 :place 声明; 要求-02 :aspect performance
  you have, the gold does not: 接受-01 :aspect habitual; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 达到-01 :aspect habitual; have-source-91 :ARG1 要求-02; have-source-91; have-source-91 :ARG2 声明; 要求-02 :aspect habitual
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect habitual; 祝福-01 :aspect habitual; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝 ... (19 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect state; 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教堂"; 执行-01 :ARG1 祝福-01; 执行-01 :frequency 通常; 执行-01 :aspect habitual; 请求-01 :ARG0 神父 ... (26 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 教义 :mod 某些; 吸引-01 :aspect habitual; 试图-01 :temporal 一直 ... (1 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :mod 一直; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 吸引-02 :medium 改变-01; 改变-01 :ARG0 individual-person ... (3 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; contrast-91 :ARG2 identity-91; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 and; 教导-01 :ARG2 identity-91; and; and :op1 者; and :op2 吸引; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (document-creation-time :before 重申-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :partial-negative 进行-01(s2)); (author :partial-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :neutral-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (祝福-01(s1) :same-event 祝福-01(s3)); (document-creation-time :before 表示-01(s4)); (root :modal author); (author :full-affirmative 表示-01(s4)); (author :full-affirmative 允许-01(s4)); (author :neutral-affirmative 祝福-01(s4)); (author :partial-negative 成为-01(s4)); (author :partial-negative 联系-02(s4)); (神父(s3) :same-entity 神父(s4)) ... (78 more)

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
    :op1 (s1b / 跌-01
        :ARG0 (s1c / 气温
            :place (s1d / city
                :name (s1e / name :op1 "广州")))
        :ARG1 (s1f / temperature-quantity
            :quant 3.3
            :unit (s1g / 度))
        :manner (s1h / 急骤)
        :temporal (s1i / 随着
            :op1 (s1j / 袭击-01
                :ARG0 (s1k / 寒潮
                    :mod (s1l / 罕见)
                    :ARG1-of (s1m / 带来-01
                        :ARG0 (s1n / 冬至
                            :mod (s1o / 当日))
                        :aspect performance))
                :ARG1 (s1p / province
                    :name (s1q / name :op1 "广东"))
                :aspect performance))
        :aspect performance)
    :op2 (s1r / 打破-01
        :ARG0 s1b
        :ARG1 (s1s / 纪录
            :temporal (s1t / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 引发-01
    :ARG0 (s2b / 强制-01
        :ARG0 (s2c / 学校
            :quant (s2d / 有))
        :ARG1 (s2e / 学生)
        :ARG2 (s2f / 穿-01
            :ARG0 s2e
            :ARG1 (s2g / 校服)
            :place (s2h / 下
                :op1 (s2i / 寒潮))
            :aspect performance)
        :temporal (s2j / 面对-01
            :ARG1 (s2k / 学生
                :ARG0-of (s2l / 返校-01
                    :place (s2m / 环境
                        :mod (s2n / 严寒))
                    :ord (s2o / ordinal-entity :value 1)
                    :aspect performance))
            :aspect state)
        :aspect habitual)
    :ARG1 (s2p / 关注
        :mod (s2q / 广泛))
    :aspect performance)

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
    :temporal (s3n / 随着
        :op1 (s3o / 带来-01
            :ARG0 (s3p / 积雪)
            :ARG1 (s3q / 寒潮
                :mod (s3r / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 发出-01
    :ARG0 (s4b / 部门
        :mod (s4c / 教育)
        :place (s4d / 地
            :quant (s4e / 多)))
    :ARG1 (s4f / 提醒-01
        :ARG0 s4b
        :ARG1 (s4g / 学校)
        :ARG2 (s4h / and
            :op1 (s4i / 要求-02
                :ARG0 s4b
                :ARG1 s4g
                :ARG2 (s4j / 强迫-01
                    :ARG0 s4g
                    :ARG1 (s4k / 学生)
                    :ARG2 (s4l / 穿-01
                        :ARG0 s4k
                        :ARG1 (s4m / 校服)
                        :aspect performance)
                    :polarity -
                    :aspect habitual)
                :aspect performance)
            :op2 (s4n / 重视-01
                :ARG0 s4g
                :ARG1 (s4o / 安全
                    :possessor s4k)
                :aspect habitual))
        :aspect performance)
    :temporal (s4p / 面对-01
        :ARG1 (s4q / 学生
            :ARG0-of (s4r / 返校-01
                :place (s4s / 天气
                    :mod (s4t / 寒冷))
                :ord (s4u / ordinal-entity :value 1)
                :aspect performance))
        :aspect state)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :ARG0 (s5d / 小学
                :quant (s5e / 部分))
            :ARG1 (s5f / 穿-01
                :ARG1 (s5g / 校服)
                :manner (s5h / 外)
                :aspect performance)
            :polarity -
            :aspect habitual)
        :op2 (s5i / 提供-01
            :ARG0 (s5j / 校
                :quant (s5k / 有))
            :ARG1 (s5l / 保暖服)
            :aspect performance))
    :ARG2 (s5m / 投诉-01
        :ARG0 (s5n / 家长
            :mod (s5o / 中学生)
            :quant (s5p / 有))
        :ARG1 (s5q / and
            :op1 (s5r / 强制-01
                :ARG0 (s5s / 初中)
                :ARG1 (s5t / 外套)
                :ARG2 (s5u / 须-01
                    :ARG1 (s5v / 穿-01
                        :ARG1 (s5w / 校服)
                        :aspect performance)
                    :aspect state)
                :aspect habitual)
            :op2 (s5x / 保暖-01
                :mod (s5y / 难)
                :aspect state))
        :mod (s5z / 也)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 发-01
        :ARG0 (s6c / 学生
            :quant (s6d / 有))
        :ARG1 (s6e / 视频)
        :aspect performance)
    :op2 (s6f / 表示-01
        :ARG0 s6c
        :ARG1 (s6g / and
            :op1 (s6h / 要求-02
                :ARG0 (s6i / 学校)
                :ARG1 (s6j / 校服)
                :ARG2 (s6k / 着-01
                    :ARG1 (s6l / 外套
                        :mod (s6m / 校服))
                    :place (s6n / 外)
                    :aspect performance)
                :aspect habitual)
            :op2 (s6o / 酷似-01
                :ARG0 (s6p / 学生
                    :quant (s6q / 许多))
                :ARG1 (s6r / 人
                    :mod (s6s / 轮胎))
                :aspect state))
        :aspect performance))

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
    :ARG0 (s8b / government-organization
        :name (s8c / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8d / 要求-02
        :ARG1 (s8e / 学生)
        :ARG2 (s8f / 穿-01
            :ARG0 s8e
            :ARG1 (s8g / 校服)
            :manner (s8h / 统一)
            :purpose (s8i / 返校-01
                :ARG0 s8e
                :aspect performance)
            :aspect performance)
        :manner (s8j / 强制)
        :polarity -
        :aspect habitual)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 回应-01
    :ARG0 (s9b / government-organization
        :name (s9c / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG2 (s9d / and
        :op1 (s9e / 提醒-01
            :ARG0 s9b
            :ARG1 (s9f / 学校)
            :ARG2 (s9g / 重视-01
                :ARG0 s9f
                :ARG1 (s9h / 安全)
                :aspect habitual)
            :mod (s9i / 已)
            :aspect performance)
        :op2 (s9j / and-but
            :op1 (s9k / 要求-02
                :ARG0 s9b
                :ARG1 (s9l / 校服)
                :manner (s9m / 强制)
                :polarity -
                :aspect habitual)
            :op2 (s9n / 促进-01
                :ARG0 s9b
                :ARG1 (s9o / 做好-01
                    :ARG0 (s9p / 学生)
                    :ARG1 (s9q / and
                        :op1 (s9r / 防寒)
                        :op2 (s9s / 保暖))
                    :aspect performance)
                :aspect habitual)))
    :temporal (s9t / 面对-01
        :ARG1 (s9u / 情况
            :mod (s9v / 此))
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
                :mod (s10g / 下跌-02
                    :ARG0 (s10h / 气温
                        :place (s10i / 地区
                            :mod (s10j / 南方))
                        :temporal (s10k / 今年))
                    :aspect process))
            :ARG2 (s10l / 壮观)
            :aspect state)
        :op2 (s10m / 感冒-01
            :ARG0 (s10n / 返校生
                :ord (s10o / ordinal-entity :value 1 :unit (s10p / 批)))
            :mod (s10q / 易)
            :aspect habitual))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG1 (s11d / 校服)
            :aspect habitual)
        :ARG1 (s11e / 安全)
        :mod (s11f / 或)
        :aspect state)
    :op2 (s11g / 指引-01
        :ARG0 (s11h / 部门
            :mod (s11i / 教育))
        :ARG1 (s11j / 学校)
        :ARG2 (s11k / and
            :op1 (s11l / 生命
                :mod (s11m / 至上))
            :op2 (s11n / 着重-01
                :ARG0 s11j
                :ARG1 (s11o / 体验
                    :ARG0 (s11p / 学生)
                    :ARG1 (s11q / 安全))
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / government-organization
        :name (s12c / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12e / and
        :op1 (s12f / 提醒-01
            :ARG0 s12b
            :ARG1 (s12g / 学校
                :mod (s12h / 各))
            :ARG2 (s12i / and-but
                :op1 (s12j / 提醒-01
                    :ARG0 s12g
                    :ARG1 (s12k / 学生)
                    :ARG2 (s12l / 注意-01
                        :ARG0 s12k
                        :ARG1 (s12m / 保暖)
                        :aspect performance)
                    :temporal (s12n / 通知-01
                        :ARG0 s12g
                        :ARG1 (s12o / 返校-01
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :op2 (s12p / 要求-02
                    :ARG0 s12g
                    :ARG1 s12k
                    :ARG2 (s12q / 须-01
                        :ARG0 s12k
                        :ARG1 (s12r / 穿-01
                            :ARG0 s12k
                            :ARG1 (s12s / 校服)
                            :aspect performance)
                        :aspect state)
                    :manner (s12t / 强制)
                    :polarity -
                    :aspect habitual))
            :aspect performance)
        :op2 (s12u / 提供-01
            :ARG0 s12g
            :ARG1 (s12v / 热饮)
            :ARG2 s12k
            :purpose (s12w / 避寒-01
                :ARG0 s12k
                :aspect performance)
            :mod (s12x / 也)
            :aspect habitual))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-01
    :ARG0 (s13b / 学校
        :quant (s13c / 多)
        :unit (s13d / 所)
        :place (s13e / city
            :name (s13f / name :op1 "宁波")))
    :ARG2 (s13g / 穿-01
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :temporal (s13j / 上下课-00)
        :polarity -
        :aspect habitual)
    :mod (s13k / 同样)
    :temporal (s13l / 近期)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / have-mod-91
            :ARG1 (s14e / 速度
                :mod (s14f / 降温-01
                    :place (s14g / 地区
                        :mod (s14h / 南方))
                    :temporal (s14i / 今年)
                    :aspect process))
            :ARG2 (s14j / 异常)
            :aspect state)
        :op2 (s14k / 感冒-01
            :ARG0 (s14l / 学生
                :ord (s14m / ordinal-entity :value 1 :unit (s14n / 批))
                :ARG0-of (s14o / 体验-01
                    :ARG1 (s14p / 寒冬)
                    :aspect performance))
            :mod (s14q / 容易)
            :aspect habitual))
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
        :aspect state)
    :ARG1 (s15h / 学生)
    :ARG2 (s15i / 保暖-01
        :ARG0 s15h
        :place (s15j / 天气
            :mod (s15k / 严寒))
        :polarity -
        :aspect state)
    :mod (s15l / 或)
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16b / 部门
        :mod (s16c / 教育))
    :ARG1 (s16d / 学校)
    :ARG2 (s16e / identity-91
        :ARG1 (s16f / 安全
            :possessor (s16g / 学生))
        :ARG2 (s16h / 任务
            :mod (s16i / 首要))
        :cause (s16j / 安排-01
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / government-organization
            :name (s17d / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17e / 通知-01)
        :mod (s17f / 也)
        :aspect performance)
    :op2 (s17g / 禁止-01
        :ARG0 s17c
        :ARG1 (s17h / 强迫-01
            :ARG0 (s17i / 校方)
            :ARG1 (s17j / 学生)
            :ARG2 (s17k / 穿-01
                :ARG0 s17j
                :ARG1 (s17l / 校服)
                :aspect performance)
            :aspect habitual)
        :aspect performance)
    :op3 (s17m / 保障-01
        :ARG0 (s17n / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17o / 做足-01
            :ARG0 s17j
            :ARG1 (s17p / 防护)
            :temporal (s17q / 及时)
            :condition (s17r / 情况
                :ARG1-of (s17s / 经历-01
                    :ARG0 s17j
                    :ARG1 (s17t / 寒潮)
                    :duration (s17u / 久)
                    :polarity -
                    :aspect state))
            :aspect performance)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / 有利于-01
        :ARG0 (s18d / or
            :op1 (s18e / 延后-01
                :ARG0 (s18f / 学校)
                :ARG1 (s18g / 日期
                    :mod (s18h / 返校))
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
            :aspect state)
        :mod (s18o / 均)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1j :after s1b)
               (s1b :overlap s1r)
               (document-creation-time :before s2a)
               (document-creation-time :before s3a)
               (document-creation-time :before s4a)
               (document-creation-time :before s5m)
               (document-creation-time :before s5c)
               (document-creation-time :before s6b)
               (s6b :before s6f)
               (document-creation-time :overlap s7a)
               (document-creation-time :before s8a)
               (document-creation-time :before s9a)
               (document-creation-time :before s10a)
               (document-creation-time :before s11g)
               (document-creation-time :overlap s11b)
               (document-creation-time :before s12a)
               (s12d :contained s12a)
               (document-creation-time :before s13a)
               (document-creation-time :before s14a)
               (document-creation-time :overlap s15a)
               (document-creation-time :before s16a)
               (document-creation-time :before s17b)
               (document-creation-time :before s18a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-affirmative s1r)
            (author :full-affirmative s2a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-affirmative s3a)
            (author :full-affirmative s3o)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s4i)
            (author :full-negative s4j)
            (author :full-affirmative s4n)
            (author :full-negative s5c)
            (author :full-affirmative s5i)
            (author :full-affirmative s5m)
            (author :full-affirmative s5r)
            (author :full-affirmative s5u)
            (author :full-affirmative s5v)
            (author :full-affirmative s5x)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6h)
            (author :full-affirmative s6k)
            (author :full-affirmative s6o)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (author :full-negative s8d)
            (author :full-affirmative s9a)
            (author :full-affirmative s9e)
            (author :full-affirmative s9g)
            (author :full-negative s9k)
            (author :full-affirmative s9n)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :neutral-affirmative s10m)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11g)
            (author :full-affirmative s11n)
            (author :full-affirmative s12a)
            (author :full-affirmative s12f)
            (author :full-affirmative s12j)
            (author :full-affirmative s12l)
            (author :full-negative s12p)
            (author :full-affirmative s12u)
            (author :full-affirmative s13a)
            (author :neutral-negative s13g)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :neutral-affirmative s14k)
            (author :neutral-affirmative s15a)
            (author :full-affirmative s15b)
            (author :full-negative s15i)
            (author :full-affirmative s16a)
            (author :full-affirmative s16e)
            (author :full-affirmative s17b)
            (author :full-affirmative s17g)
            (author :full-affirmative s17h)
            (author :full-affirmative s17m)
            (author :full-affirmative s17o)
            (author :full-negative s17s)
            (author :full-affirmative s18a)
            (author :neutral-affirmative s18e)
            (author :neutral-affirmative s18j)
            (author :full-affirmative s18c)
            (author :neutral-affirmative s18m))
    :coref ((s1k :same-entity s3q)
            (s1d :same-entity s3d)
            (s2e :same-entity s4k)
            (s2g :same-entity s4m)
            (s4m :same-entity s5g)
            (s5g :same-entity s8g)
            (s2c :same-entity s4g)
            (s8b :same-entity s9b)
            (s9b :same-entity s12b)
            (s10b :same-entity s14b)
            (s14b :same-entity s18b)
            (s4f :same-event s9e)
            (s9e :same-event s12f)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1d / 下降-02
        :ARG0 (s1q / 气温
            :place (s1c / city
                :name (s1n / name :op1 "广州")))
        :ARG1 (s1t / temperature-quantity :quant 3.3 :unit (s1u / 度))
        :manner (s1m / 急骤)
        :temporal (s1s / 随着
            :op1 (s1x / 袭击-01
                :ARG0 (s1h / 寒潮
                    :mod (s1r / 罕见)
                    :ARG1-of (s1b / 带来-01
                        :temporal (s1dd / 当日
                            :mod (s1dz / 冬至))
                        :aspect performance))
                :ARG1 (s1g / province
                    :name (s1gn / name :op1 "广东"))
                :aspect performance))
        :aspect performance)
    :op2 (s1k / 打破-01
        :ARG0 s1d
        :ARG1 (s1j / 纪录
            :temporal (s1i / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 引发-01
    :ARG0 (s2b / 强制-01
        :ARG0 (s2c / 学校 :quant (s2y / 有))
        :ARG1 (s2d / 学生)
        :ARG2 (s2e / 穿-01
            :ARG0 s2d
            :ARG1 (s2f / 校服)
            :place (s2g / 下 :op1 (s2h / 寒潮))
            :aspect performance)
        :temporal (s2i / 面对-01
            :ARG0 s2c
            :ARG1 (s2j / 学生
                :ARG0-of (s2k / 返校-01
                    :ord (s2o / ordinal-entity :value 1)
                    :place (s2l / 环境 :mod (s2m / 严寒))
                    :aspect performance))
            :aspect performance)
        :aspect habitual)
    :ARG1 (s2p / 关注 :mod (s2q / 广泛))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3b / 地
        :example (s3c / and
            :op1 (s3d / city
                :name (s3n / name :op1 "广州")
                :place (s3e / province
                    :name (s3n2 / name :op1 "广东")))
            :op2 (s3f / 等)))
    :ARG1 (s3g / 温
        :ARG1-of (s3h / have-degree-91 :ARG2 (s3i / 低) :ARG3 (s3j / 最))
        :temporal (s3k / 今年))
    :temporal (s3l / 随着
        :op1 (s3m / 带来-01
            :ARG0 (s3o / 积雪)
            :ARG1 (s3p / 寒潮 :mod (s3q / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 发出-01
        :ARG0 (s4c / 部门
            :mod (s4d / 教育)
            :quant (s4e / 多地))
        :ARG1 (s4f / 提醒-01 :ARG0 s4c :ARG1 (s4g / 学校) :aspect performance)
        :temporal (s4h / 面对-01
            :ARG0 s4c
            :ARG1 (s4i / 学生
                :ARG0-of (s4j / 返校-01
                    :ord (s4k / ordinal-entity :value 1)
                    :place (s4l / 天气 :mod (s4m / 寒冷))
                    :aspect performance))
            :aspect performance)
        :aspect performance)
    :op2 (s4n / 要求-02
        :ARG0 s4c
        :ARG1 s4g
        :ARG2 (s4o / and
            :op1 (s4p / 强迫-01
                :polarity -
                :ARG0 s4g
                :ARG1 (s4q / 学生)
                :ARG2 (s4r / 穿-01 :ARG0 s4q :ARG1 (s4s / 校服) :aspect habitual)
                :aspect habitual)
            :op2 (s4t / 重视-01
                :ARG0 s4g
                :ARG1 (s4u / 安全 :possessor s4q)
                :aspect habitual))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :polarity -
            :ARG0 (s5d / 小学 :quant (s5e / 部分))
            :ARG2 (s5f / 穿-01 :ARG1 (s5g / 校服) :place (s5h / 外) :aspect habitual)
            :aspect habitual)
        :op2 (s5i / 提供-01
            :ARG0 (s5j / 校 :quant (s5k / 有))
            :ARG1 (s5l / 保暖服)
            :aspect habitual))
    :ARG2 (s5m / 投诉-01
        :ARG0 (s5n / 家长
            :quant (s5o / 有)
            :possessor (s5p / 中学生))
        :ARG1 (s5q / and
            :op1 (s5r / 强制-01
                :ARG0 (s5s / 初中)
                :ARG1 (s5t / 外套)
                :ARG2 (s5u / 穿-01 :ARG1 (s5v / 校服) :aspect habitual)
                :aspect habitual)
            :op2 (s5w / 保暖-01 :polarity - :mod (s5x / 难) :aspect state))
        :mod (s5y / 也)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6b / 学生
        :quant (s6c / 有)
        :ARG0-of (s6d / 发-01 :ARG1 (s6e / 视频) :aspect performance))
    :ARG1 (s6f / and
        :op1 (s6g / 要求-03
            :ARG0 (s6h / 学校)
            :ARG1 (s6i / 着-01
                :ARG1 (s6j / 外套 :mod (s6k / 校服))
                :place (s6l / 外)
                :aspect habitual)
            :aspect habitual)
        :op2 (s6m / 酷似-01
            :ARG0 (s6n / 学生 :quant (s6o / 许多))
            :ARG1 (s6p / 人 :mod (s6q / 轮胎))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7b / 温
        :place (s7c / city
            :name (s7n / name :op1 "广州"))
        :temporal (s7d / 冬至))
    :ARG2 (s7e / value-interval
        :op1 (s7f / temperature-quantity :quant 3.3 :unit (s7g / °C))
        :op2 (s7h / temperature-quantity :quant 12 :unit (s7i / °C)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8b / government-organization
        :name (s8n / name :op1 "教育局")
        :place (s8c / city
            :name (s8n2 / name :op1 "广州")))
    :ARG1 (s8d / 要求-02
        :polarity -
        :manner (s8e / 强制)
        :ARG1 (s8f / 学生)
        :ARG2 (s8g / 穿-01
            :ARG0 s8f
            :ARG1 (s8h / 校服)
            :manner (s8i / 统一)
            :purpose (s8j / 返校-01 :ARG0 s8f :aspect performance)
            :aspect performance)
        :aspect habitual)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 回应-01
    :ARG0 (s9b / government-organization
        :name (s9n / name :op1 "教育局")
        :place (s9c / city
            :name (s9n2 / name :op1 "广州")))
    :temporal (s9d / 面对-01 :ARG1 (s9e / 情况 :mod (s9f / 此)) :aspect performance)
    :ARG2 (s9g / and
        :op1 (s9h / 提醒-01
            :ARG0 s9b
            :ARG1 (s9i / 学校)
            :ARG2 (s9j / 重视-01 :ARG0 s9i :ARG1 (s9k / 安全) :aspect habitual)
            :mod (s9l / 已)
            :aspect performance)
        :op2 (s9m / and-but
            :op1 (s9n3 / 要求-02
                :polarity -
                :manner (s9o / 强制)
                :ARG0 s9b
                :ARG1 (s9p / 校服)
                :aspect habitual)
            :op2 (s9q / 促进-01
                :ARG0 s9b
                :ARG1 (s9r / 做-01
                    :ARG0 (s9s / 学生)
                    :ARG1 (s9t / and
                        :op1 (s9u / 防寒-01 :aspect performance)
                        :op2 (s9v / 保暖-01 :aspect performance))
                    :mod (s9w / 好)
                    :aspect performance)
                :aspect habitual)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 专家 :mod (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / 壮观-01
            :ARG0 (s10f / 幅度
                :mod (s10g / 下跌-01
                    :ARG0 (s10h / 气温
                        :place (s10i / 地区 :mod (s10j / 南方))
                        :temporal (s10k / 今年))
                    :aspect performance))
            :aspect state)
        :op2 (s10l / 感冒-01
            :ARG0 (s10m / 返校生
                :ord (s10n / ordinal-entity :value 1 :unit (s10o / 批)))
            :mod (s10p / 易)
            :aspect habitual))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01 :ARG1 (s11d / 校服) :aspect habitual)
        :ARG1 (s11e / 安全)
        :aspect state)
    :op2 (s11f / 指引-01
        :ARG0 (s11g / 部门 :mod (s11h / 教育))
        :ARG1 (s11i / 学校)
        :ARG2 (s11j / and
            :op1 (s11k / 至上-00 :ARG0 (s11l / 生命) :aspect state)
            :op2 (s11m / 着重-01
                :ARG0 s11i
                :ARG1 (s11n / 体验-01 :ARG0 (s11o / 学生) :ARG1 (s11p / 安全) :aspect state)
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / government-organization
        :name (s12n / name :op1 "教育局")
        :place (s12c / city
            :name (s12n2 / name :op1 "广州")))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12e / and
        :op1 (s12f / 提醒-01
            :ARG0 s12b
            :ARG1 (s12g / 学校 :mod (s12h / 各))
            :ARG2 (s12i / 提醒-01
                :ARG0 s12g
                :ARG1 (s12j / 学生)
                :ARG2 (s12k / 注意-01 :ARG0 s12j :ARG1 (s12l / 保暖-01 :aspect state) :aspect performance)
                :temporal (s12m / 通知-02
                    :ARG0 s12g
                    :ARG1 s12j
                    :ARG2 (s12o / 返校-01 :ARG0 s12j :aspect performance)
                    :aspect performance)
                :substitute (s12p / 要求-02
                    :polarity -
                    :manner (s12q / 强制)
                    :ARG1 s12j
                    :ARG2 (s12r / 须-01
                        :ARG0 s12j
                        :ARG1 (s12s / 穿-01 :ARG0 s12j :ARG1 (s12t / 校服) :aspect performance)
                        :aspect state)
                    :aspect habitual)
                :aspect habitual)
            :aspect performance)
        :op2 (s12u / 提供-01
            :ARG0 s12g
            :ARG1 (s12v / 热饮)
            :ARG2 s12j
            :mod (s12w / 也)
            :purpose (s12x / 避寒-01 :ARG0 s12j :aspect performance)
            :aspect habitual))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-01
    :ARG0 (s13b / 学校
        :quant (s13c / 多)
        :unit (s13d / 所)
        :place (s13e / city
            :name (s13n / name :op1 "宁波")))
    :mod (s13f / 同样)
    :ARG2 (s13g / 穿-01
        :polarity -
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :purpose (s13j / and
            :op1 (s13k / 上课-01 :aspect habitual)
            :op2 (s13l / 下课-01 :aspect habitual))
        :temporal (s13m / 近期)
        :aspect habitual)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / 异常-01
            :ARG0 (s14e / 速度
                :mod (s14f / 降温-01
                    :place (s14g / 地区 :mod (s14h / 南方))
                    :temporal (s14i / 今年)
                    :aspect performance))
            :aspect state)
        :op2 (s14j / 感冒-01
            :ARG0 (s14k / 学生
                :ord (s14l / ordinal-entity :value 1 :unit (s14m / 批))
                :ARG0-of (s14n / 体验-01 :ARG1 (s14o / 寒冬) :aspect performance))
            :mod (s14p / 容易)
            :aspect habitual))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 令-01
    :ARG0 (s15b / 习惯-01
        :ARG0 (s15c / 中学 :quant (s15d / 部分))
        :ARG1 (s15e / 强制-01 :ARG1 (s15f / 校服) :aspect habitual)
        :temporal (s15g / 过去)
        :aspect habitual)
    :ARG1 (s15h / 学生)
    :ARG2 (s15i / 保暖-01
        :polarity -
        :ARG0 s15h
        :place (s15j / 天气 :mod (s15k / 严寒))
        :aspect state)
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16b / 部门 :mod (s16c / 教育))
    :ARG1 (s16d / 学校)
    :ARG2 (s16e / 为-02
        :ARG0 s16d
        :ARG1 (s16f / 安全 :possessor (s16g / 学生))
        :ARG2 (s16h / 任务 :mod (s16i / 首要))
        :cause (s16j / 安排-01 :aspect performance)
        :aspect habitual)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / government-organization
            :name (s17n / name :op1 "教育局")
            :place (s17d / city
                :name (s17n2 / name :op1 "泉州")))
        :ARG1 (s17e / 通知-01
            :ARG0 s17c
            :ARG1 (s17f / 禁止-01
                :ARG0 s17c
                :ARG1 (s17g / 强迫-01
                    :ARG0 (s17h / 校方)
                    :ARG1 (s17i / 学生)
                    :ARG2 (s17j / 穿-01 :ARG0 s17i :ARG1 (s17k / 校服) :aspect habitual)
                    :aspect habitual)
                :aspect habitual)
            :aspect performance)
        :mod (s17l / 也)
        :aspect performance)
    :op2 (s17m / 保障-01
        :ARG0 (s17o / thing :refer-person 3rd :refer-number singular)
        :ARG1 (s17p / 做-01
            :ARG0 s17i
            :ARG1 (s17q / 防护)
            :mod (s17r / 足)
            :temporal (s17s / 及时)
            :condition (s17t / 情况
                :ARG1-of (s17u / 经历-01
                    :polarity -
                    :ARG0 s17i
                    :ARG1 (s17v / 寒潮)
                    :manner (s17w / 久)
                    :aspect state))
            :aspect performance)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 建议-01
        :ARG0 (s18c / 专家)
        :ARG1 (s18d / or
            :op1 (s18e / 延后-01
                :ARG0 (s18f / 学校)
                :manner (s18g / 适度)
                :ARG1 (s18h / 日期 :mod (s18i / 返校-01 :aspect performance))
                :aspect performance)
            :op2 (s18j / 安排-02
                :ARG0 s18f
                :ARG2 (s18k / 返校-01 :manner (s18l / 分批) :aspect performance)
                :aspect performance))
        :aspect performance)
    :op2 (s18m / 有利于-01
        :ARG0 s18d
        :ARG1 (s18n / 适应-01 :ARG0 (s18o / 学生) :aspect state)
        :mod (s18p / 均)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1a :after s2a)
               (s2a :after s3a)
               (s3a :after s4a)
               (s4a :after s5a)
               (s5a :after s6a)
               (document-creation-time :overlap s7a)
               (s7a :after s8a)
               (s8a :after s9a)
               (document-creation-time :before s10a)
               (document-creation-time :before s11a)
               (document-creation-time :before s12a)
               (document-creation-time :before s13a)
               (document-creation-time :before s14a)
               (document-creation-time :before s15a)
               (document-creation-time :before s16a)
               (document-creation-time :before s17a)
               (document-creation-time :before s18a)
               (s1x :before s1d)
               (s17b :before s17m))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1d)
            (author :full-affirmative s1x)
            (author :full-affirmative s1k)
            (author :full-affirmative s2a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2e)
            (author :full-affirmative s3a)
            (author :full-affirmative s4b)
            (author :full-affirmative s4n)
            (author :full-negative s4p)
            (author :full-affirmative s4r)
            (author :full-affirmative s4t)
            (author :full-negative s5c)
            (author :full-affirmative s5i)
            (author :full-affirmative s5m)
            (author :full-affirmative s5r)
            (author :full-affirmative s5u)
            (author :full-negative s5w)
            (author :full-affirmative s6a)
            (author :full-affirmative s6g)
            (author :full-affirmative s6i)
            (author :full-affirmative s6m)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (author :full-negative s8d)
            (author :full-affirmative s8g)
            (author :full-affirmative s9a)
            (author :full-affirmative s9h)
            (author :full-affirmative s9j)
            (author :full-negative s9n3)
            (author :full-affirmative s9q)
            (author :full-affirmative s9r)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :neutral-affirmative s10l)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11f)
            (author :full-affirmative s11k)
            (author :full-affirmative s11m)
            (author :full-affirmative s12a)
            (author :full-affirmative s12f)
            (author :full-affirmative s12i)
            (author :full-affirmative s12k)
            (author :full-negative s12p)
            (author :full-negative s12r)
            (author :full-negative s12s)
            (author :full-affirmative s12u)
            (author :neutral-affirmative s13a)
            (author :neutral-affirmative s13g)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :neutral-affirmative s14j)
            (author :full-affirmative s15b)
            (author :neutral-affirmative s15a)
            (author :full-negative s15i)
            (author :full-affirmative s16a)
            (author :full-affirmative s16e)
            (author :full-affirmative s17b)
            (author :full-affirmative s17f)
            (author :full-affirmative s17m)
            (author :full-affirmative s17p)
            (author :full-affirmative s18b)
            (author :neutral-affirmative s18e)
            (author :neutral-affirmative s18j)
            (author :full-affirmative s18m))
    :coref ((s2c :same-entity s4g)
            (s2j :same-entity s4i)
            (s4g :same-entity s9i)
            (s9i :same-entity s12g)
            (s8b :same-entity s9b)
            (s9b :same-entity s12b)
            (s10b :same-entity s14b)
            (s10b :same-entity s18c)
            (s8f :same-entity s12j)))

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
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 袭击-01 :ARG1 寒潮; 冬至 :temporal 当日 ... (1 more)
  you have, the gold does not: and; and :op1 跌-01; 跌-01; 跌-01 :ARG0 气温; name :op1 "广州"; 跌-01 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 跌-01 :manner 急骤; 急骤; 跌-01 :temporal 随着; 袭击-01 :ARG0 寒潮; 冬至 :mod 当日 ... (5 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :aspect performance; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严 ... (6 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :op1 寒潮; 穿-01 :aspect performance; 强制-01 :temporal 面对-01; 学生; 环境 :mod 严寒; 严寒; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 面对-01 :aspect state ... (4 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 city; city :place province; and :op2 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and; and :op1 强迫-01; 重视-01 :ARG2 安全
  you have, the gold does not: 部门 :place 地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :ARG1 学校; 提醒-01 :ARG2 and; and :op1 要求-02; 要求-02 :ARG0 部门; 要求-02 :ARG2 强迫-01; 强迫-01 :ARG0 学校; 穿-01 :ARG0 学生; 穿-01 :aspect performance; 重视-01 :ARG0 学校; 重视-01 :ARG1 安全 ... (8 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01; 穿-01 :ARG1 外套; 保暖-01 :ARG0 外套; 保暖-01 :polarity - ... (4 more)
  you have, the gold does not: 小学 :quant 部分; 穿-01 :manner 外; 外; 穿-01 :aspect performance; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance; 投诉-01 :ARG1 and; and; and :op1 强制-01; 强制-01 :ARG1 外套 ... (12 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: and; and :op1 发-01; and :op2 表示-01; 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG1 校服; 要求-02 :ARG2 着-01; 校服; 着-01 :place 外; 着-01 :aspect performance ... (3 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12
  you have, the gold does not: identity-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; name; name :op1 "广州市" ... (1 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect performance; 要求-02 :manner 强制; 要求-02 :polarity -; 要求-02 :aspect habitual
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 促进-01 :ARG0 教育局; 做好-01 :aspect habitual; 回应-01 :condition 面对-01; 情况 :quant 此
  you have, the gold does not: 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 要求-02 :ARG0 government-organization; 促进-01 :ARG0 government-organization; 做好-01 :aspect performance; 促进-01 :aspect habitual; 回应-01 :temporal 面对-01; 情况 :mod 此 ... (1 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01; 易-01 :aspect state ... (1 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 幅度; 幅度 :mod 下跌-02; 下跌-02; 下跌-02 :ARG0 气温; 地区 :mod 南方; 下跌-02 :aspect process; have-mod-91 :ARG2 壮观; have-mod-91 :aspect state; and :op2 感冒-01; 返校生 :ord ordinal-entity ... (6 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; 着重-01 :ARG0 implicit-argument; implicit-argument; 着重-01 :ARG2 安全 ... (4 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 影响-01 :mod 或; 或; 影响-01 :aspect state; and :op1 生命; 生命; 生命 :mod 至上; 至上; 着重-01 :ARG0 学校; 着重-01 :ARG1 体验; 体验; 体验 :ARG0 学生; 体验 :ARG1 安全
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :aspect state ... (30 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :ARG2 and-but; and-but; and-but :op1 提醒-01; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 注意-01 :ARG1 保暖; 保暖; 注意-01 :aspect performance ... (24 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期
  you have, the gold does not: 呼吁-01 :ARG2 穿-01; 穿-01 :temporal 上下课-00; 上下课-00; 穿-01 :polarity -; 呼吁-01 :temporal 近期
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01 ... (6 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 速度; 降温-01 :place 地区; 降温-01 :temporal 今年; 今年; 降温-01 :aspect process; have-mod-91 :ARG2 异常; 异常; have-mod-91 :aspect state; and :op2 感冒-01; 感冒-01 :ARG0 学生 ... (10 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 天气 :mod 寒; 寒; 寒 :extent 严; 严; 保暖-01 :aspect performance; 令-01 :aspect habitual
  you have, the gold does not: 令-01 :ARG0 习惯-01; 强制-01 :ARG1 校服; 习惯-01 :aspect state; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; 令-01 :mod 或; 或; 令-01 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; identity-91 :cause 安排-01; 安排-01 :aspect performance
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; 下达-01 :ARG1 通知-01; 通知-01; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance ... (27 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; and :op2 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :ARG0 or; or; or :op1 延后-01; or :op2 安排-02; 安排-02; 安排-02 :ARG0 学校; 安排-02 :ARG2 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect performance; 安排-02 :aspect performance; 有利于-01 :ARG1 适应-01 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 带来-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 返校-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)); (author :full-affirmative 面对-01(s4)); (author :full-affirmative 学校(s4)) ... (113 more)
  you have, the gold does not: (document-creation-time :before 跌-01(s1)); (袭击-01(s1) :after 跌-01(s1)); (跌-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 跌-01(s1)); (document-creation-time :before 引发-01(s2)); (document-creation-time :before 迎来-01(s3)); (寒潮(s1) :same-entity 寒潮(s3)); (city(s1) :same-entity city(s3)); (author :full-affirmative 提醒-01(s4)); (学生(s2) :same-entity 学生(s4)); (校服(s2) :same-entity 校服(s4)); (学校(s2) :same-entity 学校(s4)); (document-creation-time :before 投诉-01(s5)); (document-creation-time :before 强制-01(s5)); (author :full-affirmative 强制-01(s5)); (author :full-affirmative 须-01(s5)); (校服(s4) :same-entity 校服(s5)); (document-creation-time :before 发-01(s6)); (发-01(s6) :before 表示-01(s6)); (author :full-affirmative 要求-02(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 强调-01(s8)); (author :full-negative 要求-02(s8)); (校服(s5) :same-entity 校服(s8)); (author :full-negative 要求-02(s9)); (author :full-affirmative 促进-01(s9)); (government-organization(s8) :same-entity government-organization(s9)); (提醒-01(s4) :same-event 提醒-01(s9)) ... (28 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 袭击-01 :ARG1 寒潮; 带来-01 :ARG0 冬至 ... (2 more)
  you have, the gold does not: and; and :op1 下降-02; 下降-02; 下降-02 :ARG0 气温; name :op1 "广州"; 下降-02 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 下降-02 :manner 急骤; 急骤; 下降-02 :temporal 随着; 袭击-01 :ARG0 寒潮; 带来-01 :temporal 当日 ... (6 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :aspect performance; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严 ... (6 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :op1 寒潮; 穿-01 :aspect performance; 强制-01 :temporal 面对-01; 面对-01 :ARG0 学校; 学生; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 环境 :mod 严寒; 严寒 ... (5 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 city; city :place province; and :op2 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :ARG1 提醒; 提醒; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02 ... (1 more)
  you have, the gold does not: and :op1 发出-01; 部门 :quant 多地; 多地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :ARG1 学校; 提醒-01 :aspect performance; 面对-01 :ARG0 部门; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 返校-01 :place 天气; 返校-01 :aspect performance ... (10 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 强制-01 :ARG1 穿-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :mod 中学生; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01; 穿-01 :ARG1 外套 ... (5 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :place 外; 外; 穿-01 :aspect habitual; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect habitual; 家长 :possessor 中学生; 投诉-01 :ARG1 and; and ... (11 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-03; 要求-03; 要求-03 :ARG0 学校; 要求-03 :ARG1 着-01; 着-01 :place 外; 着-01 :aspect habitual; 要求-03 :aspect habitual; and :op2 酷似-01; 表示-01 :aspect performance
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12
  you have, the gold does not: identity-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; name :op1 "广州市"; name :op2 "教育局"
  you have, the gold does not: name :op1 "教育局"; government-organization :place city; city; city :name name; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :manner 强制; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect performance ... (1 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; name :op2 "市"; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 促进-01 :ARG0 教育局; 促进-01 :ARG1 做好-01; 做好-01; 做好-01 :ARG0 学生; 做好-01 :ARG1 and; and :op1 防寒 ... (6 more)
  you have, the gold does not: 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "教育局"; government-organization :place city; name; 回应-01 :temporal 面对-01; 情况 :mod 此; 面对-01 :aspect performance; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 要求-02 :ARG0 government-organization ... (15 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01; 易-01 :aspect state; 感冒-01 :aspect state
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-01; 壮观-01; 壮观-01 :ARG0 幅度; 幅度 :mod 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 壮观-01 :aspect state; and :op2 感冒-01; 返校生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 批 ... (3 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; 着重-01 :ARG0 implicit-argument; implicit-argument; 着重-01 :ARG2 安全 ... (2 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 影响-01 :aspect state; and :op1 至上-00; 至上-00; 至上-00 :ARG0 生命; 生命; 至上-00 :aspect state; 着重-01 :ARG0 学校; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 体验-01 :aspect state
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG0 教育局; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 通知-01; 通知-01 :ARG0 学校; 通知-01 :ARG1 返校-01; 返校-01 :ARG0 implicit-argument ... (27 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "教育局"; government-organization :place city; name; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 注意-01 :aspect performance; 提醒-01 :temporal 通知-02; 通知-02; 通知-02 :ARG0 学校 ... (25 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期
  you have, the gold does not: 呼吁-01 :ARG2 穿-01; 穿-01 :polarity -; 穿-01 :purpose and; and; and :op1 上课-01; 上课-01; 上课-01 :aspect habitual; and :op2 下课-01; 下课-01; 下课-01 :aspect habitual; 穿-01 :temporal 近期
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual; 异常-01 :temporal 年 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 异常-01 :ARG0 速度; 降温-01 :place 地区; 降温-01 :temporal 今年; 今年; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 批; 体验-01 :ARG0 学生 ... (5 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; or-91 :op2 令-01; 令-01 :ARG0 中学; 天气 :mod 寒; 寒; 寒 :extent 严; 严; 保暖-01 :aspect performance; 令-01 :aspect habitual
  you have, the gold does not: 令-01 :ARG0 习惯-01; 强制-01 :ARG1 校服; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; 令-01 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual ... (1 more)
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 为-02; 为-02; 为-02 :ARG0 学校; 为-02 :ARG1 安全; 安全; 安全 :possessor 学生; 为-02 :ARG2 任务; 任务 :mod 首要; 为-02 :cause 安排-01; 安排-01 :aspect performance; 为-02 :aspect habitual
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance; 禁止-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "教育局"; government-organization :place city; city; city :name name; name; name :op1 "泉州"; 下达-01 :ARG1 通知-01; 通知-01 ... (36 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and :op1 延后-01; 日期 :mod 返校; 返校; and :op2 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; or :op2 安排-02; 安排-02; 安排-02 :ARG0 学校; 安排-02 :ARG2 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect performance ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 带来-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 返校-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)) ... (120 more)
  you have, the gold does not: (document-creation-time :before and(s1)); (袭击-01(s1) :before 下降-02(s1)); (author :full-affirmative and(s1)); (author :full-affirmative 下降-02(s1)); (and(s1) :after 引发-01(s2)); (引发-01(s2) :after 迎来-01(s3)); (迎来-01(s3) :after and(s4)); (author :full-affirmative 穿-01(s4)); (学校(s2) :same-entity 学校(s4)); (学生(s2) :same-entity 学生(s4)); (and(s4) :after but-91(s5)); (author :full-affirmative 强制-01(s5)); (author :full-negative 保暖-01(s5)); (but-91(s5) :after 表示-01(s6)); (author :full-affirmative 要求-03(s6)); (document-creation-time :overlap identity-91(s7)); (identity-91(s7) :after 强调-01(s8)); (author :full-negative 要求-02(s8)); (强调-01(s8) :after 回应-01(s9)); (author :full-negative 要求-02(s9)); (author :full-affirmative 促进-01(s9)); (author :full-affirmative 做-01(s9)); (学校(s4) :same-entity 学校(s9)); (government-organization(s8) :same-entity government-organization(s9)); (document-creation-time :before 指出-01(s10)); (author :full-affirmative 壮观-01(s10)); (author :neutral-affirmative 感冒-01(s10)); (document-creation-time :before and(s11)) ... (27 more)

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
