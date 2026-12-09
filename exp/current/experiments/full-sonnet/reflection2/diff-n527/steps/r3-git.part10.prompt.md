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
- Never relate a node to itself in `:coref` (run 2 again wrote `(s10l :same-entity s10l)`). Check every coref triple: the two variables must differ and come from different sentences. A second mention inside the same sentence reuses the first variable. Before you finish, also check that every variable you use is defined; run 1 left a placeholder `w12dummy`.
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
- An age N 岁 → `:age (temporal-quantity :quant N :unit (岁))`; 70 多岁 → `:age (多 :op1 70)` (gold doc 13 s9, s31). 未满 N 岁 → `(满-02 :ARG0 person :ARG1 (temporal-quantity …) :polarity -)`; 未满 年龄 要求 → `(满-02 :ARG0 (年龄) :ARG1 (要求) :polarity -)`.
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
- 需要-02 (ARG0 the needer, ARG2 the action) when a needer is written; with no needer (港铁 多个 站点 需要 关闭) → `(需要-01 :ARG1 (关闭-01 :ARG1 站点))` (gold zh-t0016 s4). 作为-02 (ARG0 the persons, ARG1 the role, ARG2 where); 协助-02 (ARG1 the person helped, ARG2 the action).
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
- **In news, 因/因为/由于 X ，Y and 受 X 影响 (而) Y → `(Y … :cause X)` on the result event** (gold doc 5 s5 and s6, doc 6 s10, doc 8 s2: 受 风暴 影响 ， 降 暴雨 → `(降-01 … :cause (影响-01 …))`). In biographies and wiki life stories the gold (doc 13) used reason instead: 因 X 而 Y / 由于 X ，Y → `(have-reason-91 :ARG1 Y :ARG2 X)` at the root (s4, s12, s17), or `(Y :reason X)` on a negated result (s10: 因 未满 年龄 要求 而 未 被 录取). 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.
- X 来到 Y 的 原因 是 因 Z 的 邀请 而 来 → `(来到-01 :ARG0 X :ARG1 Y :reason (邀请-01 :ARG0 Z :ARG1 X :ARG2 (来-01 :ARG0 X :ARG1 Y)))`, not identity-91 with 原因, and no `:mod (则)`.
  - **若/如果 X，Y → `(have-condition-91 :ARG1 Y :ARG2 X)` at the top.** 当 X 时/后 → `:temporal (时/后 :op1 X)`, not `:condition`.
  - 为/为了 X, Y → `:purpose X` on Y.
  - 除了 X 外 Y / 除此以外 → `subtract-91` (`:ARG1-of (subtract-91 :ARG2 (thing …))`).
- **Narrated sequences → `consecutive`.** In plot summaries, news narratives and biographies, successive actions joined by ， / 并 / 而 are consecutive. Exception: in wiki histories of a company, station or institution (founded…, got a licence…, started broadcasting), the gold joins the steps with plain `and` (gold zh-t0003 s6, s12, s20, s24).
    - Examples: 遇上 … 并 决定 …; 男子 被 杀 ， 人 都 声称 …; 发现 尸体 ， 而 X 则 声称 …; 困 在 … ， 幸好 X 把 他们 救出.
    - Both runs used and. Use and only for simultaneous states or listed facts.
  - 与 X 连手 破案 → `(破案-01 :ARG0 (and :op1 they :op2 X) :manner (连手))`.
  - 二人 合作 侦破 案件 ， 发现 A ， 而 他 就是 B → `(and :op1 (合作-01 :ARG0 (人 :quant 2) :ARG1 (侦破-01 …)) :op2 (发现-01 …) :op3 (identity-91 …))`.
  - 并/且/和/及/、 between nouns → `and`. 如/例如/等 after a noun → `:example (and … (等))`.
- **Role words:**
- **Write these as `:mod (word)` on the event:** 也, 亦, 已/已经, 曾, 均, 都, 仍/仍然, 又, 还, 才, 就, 便, 却, 则, 更, 共, 并, 甚至, 不仅, 分别, 成功, 幸好, 重新, 再次, 主要, 只, 原本, 正好, 事实上, 同样, 一度. **只能 is one node, `:mod (只能)`**: 婚姻 只能 是 … → `:mod (只能)`, never `:mod (只)` (both runs did in zh-t0014 s2).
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
- X 致使/造成 Y as the main verb → `(have-cause-91 :ARG1 Y-event :ARG2 X)` at the root, never 致使-01 (gold doc 10 s2: 这场 袭击 致使 … 身亡 → `(have-cause-91 :ARG1 (身亡-01 …) :ARG2 (袭击-01 :mod (这场)))`). But 导致 keeps its own predicate: X 导致 Y → `(导致-01 :ARG1 X :ARG2 Y)` (gold zh-t0017 s8).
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
- 然后 opening a sentence → `(and :op1 (implicit-predicate) :op2 clause)`. 另外/此外 in news and biographies → no implicit-predicate: drop it at the start of a sentence (gold zh-t0013 s5, doc 13 s25, s37), and inside a sentence join the two clauses with `(and :op1 X :op2 Y)` (gold zh-t0015 s12). But in wiki articles about a TV episode or film, sentence-initial 此外 and 然后 是 → `(and :op1 (implicit-predicate) :op2 clause)` (gold doc 16 s40, s46, s49).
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
- A date → `(document-creation-time :before date)` plus `(date :contained X)` for each event that happens within it (gold zh-t0016 s3, s5, s6, s9, s10, s11, s14), not `:overlap`. The same goes for 在 两小时 内 (`(内 :contained 发出-01)`).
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
- Government bodies are named entities even when written as common nouns: 国会 → `(government-organization :name (name :op1 "国会"))`; 联邦 国会 → `"联邦" "国会"`; 中国 政府 → `(government-organization :name (name :op1 "政府") :mod (country :name (name :op1 "中国")))`. But a bare 政府 with no country written → plain `(政府)` (gold zh-t0016 s6, s14), while 港府 stays `(government-organization :name (name :op1 "港府"))`.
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
- Only a trailing 尽管 X (Y ， 尽管 X) → `(Y :concession X)` (gold doc 9 s10, s11). A sentence-initial 尽管/虽然 X ，Y, even with no 但, → `(but-91 :ARG1 X :ARG2 Y)` (gold doc 16 s42, s44), never have-concession-91.
- Recorded words from news gold: 水浸 → `(浸-01 :ARG2 (水))`; 超过 N → `(超过-01 :ARG1 N)`, not 逾-01; 无需 上班 → `(上班-01 :polarity -)`; 不战而降 → `不战而降-01` (one predicate); 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 开始 + V in news → `(V :ARG1-of (开始-01))`. In wiki text and biographies, 开始 + V is the head instead: `(开始-01 :ARG0 subject :ARG1 (V-01 :ARG0 subject))` (gold zh-t0003 s13, s20; doc 13 s7, s14). "考入 X 之后 ， 于海 才 开始 学习 音乐" → `(consecutive :op1 (考入-01 …) :op2 (开始-01 … :mod (才)))`, not `:temporal (后 …)`.
- Weekday and part of day go into one date-entity: 星期五 下午 → `(date-entity :weekday (星期五) :dayperiod (下午))`; 清晨 五时半 → `(date-entity :dayperiod (清晨) :time (05h30m))`. In news reports write clock times hours-first: 7 日 23 时 44 分 → `(date-entity :day 7 :time (23h44m))`; 0 时 15 分 → `(00h15m)`; 零时 → `(00h00m)`. Never `h23m44` in news (both runs did in zh-t0016).
- An unnamed role noun of an organization (法官, 观察员, 成员) → `(法官 :ARG3-of (have-org-role-92 :ARG2 (international-organization :name …)))` (gold doc 10 s8, s10). 哈马斯 成员 → `(成员 :ARG1-of (have-org-role-92 :ARG2 (哈马斯)))`.
- UN bodies and NGOs working across countries (世界 中央 厨房, 联合国, 联合国 国际法院, UNRWA, OCHA) → `international-organization`. 加沙 and 加沙 地带 → `local-region`, never `location`. Hospitals → `facility`. Drop 市 from a city name: 代尔 拜莱赫 市 → `(city :name (name :op1 "代尔拜莱赫"))`; 拉法 市 → `"拉法"`.
- 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country :name (name :op1 "以色列")))`. 以军 → `(军队 :possessor-of (country "以色列"))`. Never name "以军".
- X 籍 / 国籍 (nationality of a person) → `(nationality :name …)`: 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality :name (name :op1 "澳大利亚")))`. But a party followed by 籍 (中国 国民党 籍 立法 委员 X) means party membership, not nationality: `(X :ARG1-of (have-org-role-91 :ARG2 (political-party :name (name "国民党")) :ARG3 (委员 :mod (立法))))`.
- Event 前/后 + a quantity: 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`; 空袭 发生 前 一 小时 → the same with `(小时)`. 此后 → `:temporal (后 :op1 (此))`.
- Event nouns with an entry are events with aspect, not bare nouns: 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01, 裁决-01, 分析-01. Drop the light verb 进行 (对 X 进行 空袭 / 进行 影像 分析) and make the noun the predicate, with X as ARG1. Keep 予以 (予以 反击 → `(予以-01 :ARG0 … :ARG1 (反击-01))`) and 发动 (发动-01 :ARG1 (袭击-01)).
- X 是 指 Y → `(identity-91 :ARG1 X :ARG2 Y)`, with no 指-01 node.
- A region part of a place (X 南部/北部/中部 的 Y) → `(Y :part (南部 :part (local-region X)))`: 加沙 南部 的 医院 → `(医院 :part (南部 :part (local-region "加沙")))`.
- 是否 V (an embedded yes/no question) → `(truth-value :polarity-of V)`, never `:polarity umr-unknown` on V.
- 据 X 报告 ，clause → `(报告-01 :ARG0 X :ARG1 clause)` as the root. 根据 X (an agency) ，clause → `:ARG1-of (have-source-91 :ARG2 X)` on the root.
- In news and wiki text, complements of 要求, 计划 and 致力于 are also `(author :full-affirmative …)` (gold doc 10 s8, s12, s28, s29; doc 12 s14, s15), not `:unspecified`. Never make 指出, 写道, 报导, 称, 宣布 or 认为 a conceiver.
- Senses from news gold doc 10: 长达-01 (ARG0 thing, ARG1 length); 印有-01 (ARG0 the thing printed, ARG1 the surface); 离-02 (ARG0 entity, ARG1 measured from, ARG2 distance); 位于-01 (ARG0 thing, ARG1 place); 用以-01 (ARG0 thing used, ARG1 use); 致力于-01 (one predicate); 运-02 (ARG2 destination); 不治身亡-01; 获 + V (passive) → `(获-01 :ARG0 the undergoer :ARG1 (V-01 …))`.
- In news, two clauses contrasting what two parties did, with or without 而 … 则 (遗体 运回 …，而 雇员 则 葬 …; 微软 等 陆续 投入 竞逐 ， 苹果 就 没有 新 产品 发布) → `contrast-91` (ARG1 first clause, ARG2 the contrasted clause; doc 10 wrote :op1/:op2). In plot summaries, X ，而 Y 则 Z (two events of the story) → plain `and`, with 不料 as `:manner` on the `and` (gold doc 16 s14).
- 因为/由于 X ，所以 Y (two full clauses with an explicit 所以/因此 before Y) → `(have-cause-91 :ARG1 Y :ARG2 X)` at the root, never have-reason-91 (gold doc 11 s3, s4, s8). With no 所以, keep `:cause X` on Y.
- Modifier words follow the tokenization: words written as separate tokens get one `:mod` each (贞孝 节烈 牌坊 → `(牌坊 :mod (贞孝) :mod (节烈))`); a single token stays one node (贞孝节烈 牌坊 → `:mod (贞孝节烈)`).
- Languages are named entities: 普通话, 粤语, 韩语, 中文 → `(language :name (name :op1 "普通话"))`. Attach them with `:medium`: 以 普通话 广播 → `(广播-01 :medium (language …))`; 中文 电视 → `(电视 :medium (language "中文"))`; 韩语 节目 时段 → `(时段 :mod (节目) :medium (language "韩语"))`. Never write a bare 普通话 node.
- 启播 (start broadcasting) → `(启-01 :ARG0 station :ARG1 (播-01))`, never 启播-00. 总部 设于 X / 并设 Y → `(设-01 :ARG1 总部 :ARG3 X)` / `(设-01 :ARG1 Y)`, not 设有-01 and not `:place`.
- A broadcaster's named channel or program (城市 2 高清 台, Talentvision II, 《 在 加 学 英语 》) → `broadcast-program`, with 《 》 kept as ops. TV stations themselves (城市 电视, 世界 电视), and BBC One as the broadcaster of an episode (在 BBC One 播放/首播), → `company`. `show` stays for drama episodes in plot summaries.
- An abbreviation in parentheses is never a name op. 加拿大 视讯 委员会 （ CRTC ） → `(government-organization :name (name "加拿大" "视讯" "委员会") :ARG1-of (identity-91 :ARG2 (organization :name (name :op1 "CRTC"))))`. （ 简称 「 中文 电视 」 ） → `:ARG1-of (简称-01 :ARG2 (name :op1 "中文" :op2 "电视"))`.
- 位于 as a relative clause on the located thing: 位于 金门 县 的 X → `(X :ARG0-of (位于-01 :ARG1 (county …)))`, never `:ARG1-of`, because the thing is ARG0 and the place is ARG1.
- 认为 (belief, not speech) takes no `:quote` on its content. Content events of 认为 and 宣布 in wiki or news are `(author :full-affirmative …)`.
- 进行 + event noun anywhere (进行 改革, 进行 改组) → the noun's predicate with the subject as its argument (`(改革-01 :ARG1 company)`), with no 进行-01 node.
- Clock times sit inside a date-entity, in 24-hour form when evening or night is clear: 当晚 11 : 30 → `(date-entity :time (h23m30))`; 星期六 11 : 40 → `(date-entity :weekday (星期六) :time (h23m40))`; 每晚 7 : 30 → `:frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30)))`. 同年 秋季 → `(date-entity :year 2001 :season (秋季))`, with the year repeated.
- A post in a named body (X 的 委员/主席/理事/团长/演奏员/总监/执委/评委, 任 X 团长) → `(委员 :ARG3-of (have-org-role-91 :ARG2 org))`, never `:part-of org` or `:place org`. Several posts in the same body share one have-org-role-91 node, and EVERY title points to it: 任 解放军 军乐团 演奏员 、 指挥 、 团长 → `(and :op1 (演奏员 :ARG3-of (s2h / have-org-role-91 :ARG2 org)) :op2 (指挥 :ARG3-of s2h) :op3 (团长 :ARG3-of s2h))`. Never put :ARG3-of on the `and`, and never only on the first title. 第十一届 全国 政协 委员 → `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization "全国" "政协" :ord (ordinal-entity :value 11 :unit (届)))))`.
- A span X 至 Y (间) for a held post → `:duration (between :op1 (date-entity …) :op2 (date-entity …))`, not `:temporal (间 :op1 (至 …))`. 至 date alone (until) → `:temporal (至 :op1 date)`.
- 不再 V → `(不再-01 :ARG0 (V …))`: 至 2010 年 不再 担任 → `(不再-01 :ARG0 (担任-01 …) :temporal (至 :op1 …))`, not V with `:polarity -`.
- Biographies and wiki life stories count as wiki text: the content of 表示/认为/写下/呼吁/称 takes no `:quote`, and every content event is `(author :full-affirmative …)` (gold doc 13 s28-s37), never the speaker as conceiver.
- 文化 大革命 → `(event :name (name "文化" "大革命"))`; 处于 X 时期 → `(时期 :temporal-of (event …))`. A department of an army: 解放军 总 政治部 → `(政治部 :mod (总) :part (armed-organization :name (name "解放军")))`.
- Senses from gold doc 13: 呼吁-01 (ARG0 the one appealing, ARG2 the action called for); 了解-02 (knowing); 摸索-02; 评价-02; 认为-02; 聘为 → 聘-01 (ARG1 the person hired, ARG2 the post); 为 国歌 立法 → `(立法-01 :affectee (国歌))`.
- Exceptions to splitting 者: 优胜者 stays one node `(优胜者)` (gold doc 14, every sentence), also with a count: 优胜 的 两位 设计师 → `(优胜者 :quant 2 :unit (位))`. 淘汰 豁免权 of 下一场 挑战 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :ARG1 优胜者 :place (挑战 :mod (下一场)) :aspect process) :aspect process))`: both events take `process`, never performance or state.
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
- In all news text (one incident or several reports, gold doc 17, zh-t0013, zh-t0015), do not chain sentences with `:after`. Anchor each sentence's main event as `(document-creation-time :before X)` and order the events inside the sentence.
- N ，其中 包括 A、B、C 等 (in plot or wiki text) stays inside one graph and attaches to N: `(N :ARG0-of (包括-01 :ARG1 (and A B C)))`. Never write a separate `and` clause with 包括-01 (gold doc 18 s6, s69).
- Aspect in game-mechanic text: an event that names a command, minigame, mode or stage (对话 指令, 移动 指令, 拆除 游戏, 解除 游戏, 以 侦查 形式, 解决 阶段) → `process`, never activity. 游戏 以 X 形式 进行 (进行-04), 控制 柯南 … (控制-01) and the acts the player performs → `performance`.
- 柯南 结局 / 金田一 结局 → `(结局 :topic (individual-person …))`, not `:mod`. 所谓 的 X → `(X :ARG1-of (所谓-01))`. 二人 合作 侦破 案件 → 合作-01 with `:aspect state`.
- Senses from gold doc 18: 使用 X 与 Y 通信 → `(通信-00 :ARG0 they :ARG2 Y :instrument X)`, with no 使用-01 node; 受到 炸弹 袭击 → `(袭击-01 :ARG1 victim :instrument (炸弹))`; 解破 → 破解-01; 接连 → `:manner (接连-01)`; 交替 作为 → `:manner (交替-01 :ARG0 …)`; 看似 → 看似-01 (ARG0 the entity, ARG1 what it looks like); 杀掉 → 杀掉-01; 经过 调查 → `:manner (调查-01)`; write `have-location-91`, not have-place-91.
- 此 游戏 售出 N 套 游戏 → `(售出-01 :ARG1 (游戏 :quant N :unit (套)))` only: no second `:ARG1`, no `:ARG0` and no separate 此 游戏 node (gold doc 18 s78-s82). Genre words before 游戏 → one `:topic` each (冒险 解谜 游戏 → `:topic (冒险) :topic (解谜)`).
- Degree adverbs on a property, a state or a verb become a node under `:degree`: 非常 有限 → `(有限-01 :degree (非常))`; 非常 看重 → `(看重-01 :degree (非常))`; 十分 痛苦 → `(痛苦-01 :degree (十分))`; 更 让 他 痛苦 → `:degree (更)`. Never write them as `:mod`, and never as bare `:degree intensifier`, except 最为 X → `(X :degree intensifier)`. Keep 只能 as one node, `:mod (只能)`, not `:mod (只)`.
- Senses from gold zh-t0008/zh-t0009: 授权 X 做 V → `(授权-01 :ARG0 X :ARG1 (V …))`, not 授权-02. The gold shifts the roles of 搭载 and 配有 up by one: 显示器 搭载 传感器 → `(搭载-01 :ARG1 显示器 :ARG2 传感器)`; 头盔 配有 处理器 → `(配有-01 :ARG1 头盔 :ARG2 处理器)`.
- A defining opening sentence "X 是 由 B 设计/制造 … 的 一种 N" → the root is the event: `(设计-01 :ARG0 B :ARG1 X …)`, with the other relative clauses as `:ARG0-of`/`:ARG1-of` on X; no identity-91 root and no second N node. Company 推出 首款 N “Name” → `(推出-01 :ARG1 (N :mod (首款) :ARG1-of (identity-91 :ARG2 (product :name …))))`: the common noun is the head and the name is ARG2.
- Never replace the written words with a verb that is not in the sentence. 气温 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`, never 跌-01 or 下降-02 (gold zh-t0015 s1; both runs invented the verb).
- Gold senses that override the lookup: 视 X 为 Y → `视-01` (ARG0, ARG1 X, ARG2 Y), never 视-02. A union of partners (同性 伴侣 结合, 民事 结合) → `(结合-01 :ARG1 (伴侣 …))`; keep 结合-02 only for combining things into a result. 半倒 → `半倒-01` (ARG1 the building, like 倒塌-01), never 半 + 倒. 做好 → `做好-01` as one predicate, never `(做-01 :mod (好))`.
- 这 referring to a clause earlier in the same sentence → reuse that clause's event variable: 神父 将 被 允许 …，这 对 … 具有 重要 意义 → `(允许-01 … :ARG0-of (具有-01 :ARG1 (意义 …)))` (gold zh-t0014 s3). A 这 with no such clause in the sentence → a plain `(这)` node, not `(thing :refer-person 3rd)` (gold s6, s11).
- A number of occurrences of an event (共 发生 7 次 地震) → `(发生-01 :ARG1 (地震 …) :mod (frequency-quantity :quant 7 :unit (次)))`, not `:quant 7 :unit (次)` on the noun.
- 全 台 (all of Taiwan) → `(region :name (name :op1 "全" :op2 "台"))` (gold zh-t0013 s3, s4), never `(台 :mod (全))` or `(全台)`. 宜 + V (it is advisable to V) → its own node `(宜-01 :ARG1 (V …))`, like 须-01.
- X ，所以/因此 Y with no 因为 before X → `(Y … :ARG1-of (have-reason-91 :ARG2 X))`, nested for chains (雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 无法 提早 预告 → 低-01 has-reason the 大/突然 clauses, and 预告-01 has-reason 低-01). Never have-cause-91 at the root for these (gold zh-t0016 s12, s13, s15).
- In news, a clause followed by its direct consequences (政府 启动 极端 情况 ， 学校 停课 ， 上班族 无需 上班; 出入口 遭遇 水浸 ， 人 被 困 ， 列车 停驶) → `(X … :cause-of (and :op1 Y :op2 Z))`, not consecutive or a flat and (gold zh-t0016 s6, s8).
- X 创下 (有) 纪录 以来 的 最高 / 新高 → no 创下-01 node: `(X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最) :range (以来 :op1 (纪录 :ARG1-of (have-start-91 :ARG2 (date-entity :year 1884))))))`; for 新高 write `:ARG3 (新)` (gold zh-t0016 s7, s9).
- 形容 X 为 / 是 Y → `形容-03` (ARG2 the description). 五百年一遇 → `(遇-01 :aspect habitual :frequency (temporal-quantity :quant 500 :unit (年)))` with `(present-reference :overlap 遇-01)`; never a single bare node `(五百年一遇)`.
- Wars and named military operations → `war`: 缅甸 内战 → `(war :name (name :op1 "缅甸" :op2 "内战"))`; 1027 行动, 1111 行动 → `(war :name (name :op1 "1027" :op2 "行动"))`. Never `event`. 政变 is an event: `(政变-01 :mod (军事) :aspect performance)`, never a bare noun.
- A numeral written in Chinese characters as its own word stays a concept node: 一 小时 → `:quant (一) :unit (小时)`; 前 两天 → `:quant (两) :unit (天)`; 明清 二代 → `(明清 :quant (二) :unit (代))`; 四 大 字 → `:quant (四)`; 第二 任 → `(第二)`; 民国 十三 年 → `(十三)`. Arabic digits stay bare (3 天 → `:quant 3`), and classifier compounds 一辆/一款/一名 → `:quant 1` (gold zh-t0018, zh-t0011).
- Historical periods take `:era`, not `:temporal`: 中国 古代 的 产物 → `(产物 :era (古代 …))`; 封建 时代 → `:era (时代 :mod (封建))`; 在 清代 → `:era (清代)`; 清代 当局 → `(当局 :era (清代))`; 民国 十三 年 十一 月 → `:era (民国 :year (十三) :month (十一))` (gold zh-t0011).
- Exception to 须-01: 必须 X 才能 Y → `(Y :condition X :mod (才能))`, with `:mod (必须)` on X and no 须 node: 牌坊 必须 得到 官方 准许 才能 兴建 → `(兴建-01 :ARG1 牌坊 :condition (准许-01 :ARG1-of (得到-01 :mod (必须))) :mod (才能))`. Under 要求 in news (要求 以色列 必须 保证 …), drop 必须 and write `要求-02 :ARG2 (保证-01 …)`. Keep 须-01 for the token 须 and in show-rule texts.
- Map coordinates → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`, attached as `:place` of the event (第一次 空袭 的 坐标 是 北纬 … 东经 …). Never write 北纬/东经 nodes with :quant, :unit (°) or :value.
- 31 人 死亡 ， 其中 27 人 为 儿童 → one graph: `(死亡-01 :ARG1 (人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童))))))`. 遇难者 中 1 人 为 A ， 1 人 来自 B … → root `(include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 (person :quant 1 :ARG0-of (来自-01 :ARG1 B)) …) :ARG2 (遇难者))`. Never a separate identity-91 clause with `:mod (其中)`.
- N 次 + event (连续 进行 的 3 次 无人机 空袭) → `(空袭-01 :frequency 3 :unit (次) …)`, never `:quant 3`. 头 两次 遇袭 → `(遇袭-00 :ARG1-of (have-frequency-91 :ARG2 2 :ord (ordinal-entity :value 1)))`.
- 哈马斯 as an actor (发动 行动, 宣战 target) → `(armed-organization :name (name :op1 "哈马斯"))`, never political-organization. 由于 X 等 缘故 ，Y → `(Y :cause (缘故 :ARG2-of (include-91 :ARG1 X)))`, with no `:example (等)`.
- Staff of a named organization (UNRWA 有 173 名 工作 人员 身亡) → `(人员 :quant 173 :unit (名) :ARG0-of (工作-01 :place (international-organization …)))`, not have-org-role-92. Keep have-org-role-92 for the role nouns 法官, 观察员 and 成员.
- In news, one-token compounds stay whole: 大饥荒 → `(大饥荒)`, 营养不良 → `营养不良-01`, 遇难者 → `(遇难者)`, 去冲突地带 → `(去冲突地带)`. A quoted designation with an English gloss in parentheses is not a name: `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`.
- Never invent a concept such as `truth-value-placeholder`: 是否 V is always `(truth-value :polarity-of V)`. 具有 X 国籍 → `(have-91 :ARG1 person :ARG2 (国籍 …))`, not 具有-01. 美加 籍 → `(and :op1 (nationality "美国") :op2 (nationality "加拿大"))`, never one name "美加".
- 认为 + a whole clause (社会 认为 ， 牌坊 束缚 …) → `认为-01` (ARG0, ARG1 the clause). Use 认为-02 only for 认为 X 是/为 Y with the regarded entity as ARG1 and Y as ARG2. Other senses: 移动 到 X → X as `:goal` (or ARG2), never ARG1; 用于 → `用于-01` (ARG1 the thing, ARG2 the use); 运回 → `运回-01`, not 运-02.
- X ，因此 Y, where 因此 points back to clauses earlier in the same sentence, and 有见于/见 X ，Y → `(have-reason-91 :ARG1 Y :ARG2 X)` at the root, with several clauses joined by `and` on either side. Do not write `:reason (thing :refer-person 3rd)` here and do not wrap the sentence in but-91 (gold zh-t0003 s10, s16, s17: 新时代 改变 初衷 ， 表示 无意 … ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 :ARG0 (计划)) :ARG2 (and :op1 (改变-01 …) :op2 (表示-01 …)))`).
- Senses from gold zh-t0003: - 售予 X → `售-01` (ARG2 the buyer). 批予 → `(批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient))`. - 申请 获批 → `(批-01 :ARG1 (申请))`, with 申请 a bare noun. - 购自 → `购自-01` (ARG2 the source), as a relative clause on the bought thing. - 无意 V → `(无意-01 :ARG0 X :ARG1 V)`, never `:mod` or `:polarity -`. - 告吹 → `告吹-00`. - 自制 / 有 自制 节目 → `(自制-01 :ARG0 X :ARG1 (节目))`, with no have-91. - 改为 → `改为-01` (ARG1 the thing changed, ARG2 the new thing). - 加入 节目 → `加入-02`.
- 转型 为 X / 改组 为 X → `转型-01`/`改组-01` with the new form as `:end-state X` and the old form (从 Y) as `:source Y` (gold zh-t0003 s12, s15, s17). Never 转型-03 with ARG2/ARG3, and never `:goal`.
- Station-description words from zh-t0003: - 收费 before a noun → `(电视台 :mod (收费-01))`. - 每天 alone → `:frequency (每天)`; use rate-entity-91 only with a count (每天 两次). - 起步 阶段 → `(阶段 :temporal-of (起步-01))`. - 台湾, 中国 大陆, 加东 and 加西 → `country-region`, never country or a bare noun.
- The token 必须 (outside show-rule texts) → `必须-01` with the required action as :ARG0, no 须-01 node and no implicit person: 所以 必须 要 立法 保护 国歌 → `(必须-01 :ARG0 (立法-01 :purpose (保护-01 :ARG1 国歌)))`. 理应 V → `(理应-00 :ARG0 (V …))` as its own head (gold doc 13 s33: 理应 受到 法律 的 保护 → `(理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 (法律))))`).
- "他 (也) 是 A 委员 ， B 委员 ， C 主席" or "X 是 Y 的 兼职 教授" → `(identity-91 :ARG1 he :ARG2 (and :op1 (委员 :ARG3-of (have-org-role-91 :ARG2 A)) :op2 … ))`, with the titles as the ARG2 of identity-91, not have-org-role-91 with :ARG1 he (gold doc 13 s3; s25: `(教授 :mod (兼职) :place (大学 …))`).
- Senses from gold doc 13: 自办 → 自办-01 (never 办-01 :manner 自); 现任 → 现任-01; 获评 为 / 被 评为 → 评为-01 (ARG1 the person, ARG2 the title); 被 老师 分配 吹奏 X → `(分配-01 :ARG0 老师 :ARG1 (吹奏-00 :ARG0 he :ARG1 X) :ARG2 he)`; the token 存在 → 存在-01 (ARG0 the thing, ARG1 问题), not have-91; 带队 → 带队-01; 评价 → 评价-02, not -01. 多次 is one node `:frequency (多次)`; 名师 名家 → `(and 名师 名家)`; 工程兵 → `(兵 :topic (工程))`. 音乐 周报 → `magazine`; 中央 音乐 学院 and 北京 大学 → `university`.
- In show-rule texts, 每队/每位 + noun: 每队 设计师 → `(设计师 :part (每队))`, never `:mod (每队)` (gold doc 14 s9-s22). 每位 设计师 keeps `:mod (每位)`.
- 须 以 X 为/作为 Y ， 设计 Z → the 为/作为 predicate is the ARG1 of 须-01 and 设计 is its `:purpose`: `(须-01 :ARG0 p :ARG1 (作为-01 :ARG1 (胶带) :ARG2 (材料 :place (挑战 :mod (本次))) :purpose (设计-01 :ARG0 p …) :aspect state))`; 以 纽约 为 灵感 → `(为-02 :ARG0 city :ARG1 (灵感) :purpose (设计-01 …))`. Never `设计-01 :manner (作为-01 …)`, and never `材料 :mod/:possessor 挑战`.
- 以 队制 形式 进行 → `:manner (形式 :mod (队制))`, with no identity-91. Use identity-91 only for a quoted action term (以 「侦查」 的 形式).
- 本季 最后 一场/一个 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`, never `:quant 1 :mod (最后) :temporal (本季)` (gold doc 14 s20, s30). 本季 stays one node: never `(季 :mod (本))`.
- 选择 X 加入 Y → `(选择-01 :ARG0 … :ARG1 (X :ARG0-of (加入-01 :ARG1 Y)))`: X, the person chosen, is ARG1, not the 加入 event.
- A modifier noun that gives the field or kind of a person, set or event takes `:topic`, not `:mod`: 缝纫 助手 → `(助手 :topic (缝纫))`; 秋装 系列 → `(系列 :topic (秋装))`; 毕业 晚会 礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`; 香水 发布会 → `(发布会 :topic (香水))`; 时尚 编辑 → `(编辑 :topic (时尚))`.
- 刊载 → `刊载-01` (ARG0 the place or cover, ARG1 what is published), never 刊登-01. 欧洲 的 时尚之都 ： A 、 B … (a list of the members) → `(时尚之都 :ARG1-of (include-91 :ARG2 (and A B …)))`, not identity-91.
- X 是 一个 … 节目 ， 在 date 由 country 首播 → one identity-91 graph: `(identity-91 :ARG1 (show … :ARG0-of (首播-01 :place (country …) :temporal (date-entity …))) :ARG2 (节目 …))`. Do not write `and`, and the country is `:place`, not ARG0.
- Exception for wiki articles about a newspaper or tabloid (gold zh-t0001): where the text writes 《 》 around a newspaper's name, the marks are ops: 《 世界 新闻 周报 》 → `(newspaper :name (name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))`; the same for 《 大纪元 时报 》, 《 时代 商报 》, 《 文汇报 》. A name written without the marks gets none (美国 世界 新闻 周报, 新浪网).
- Exception to 'no :quote': in wiki articles that retell tabloid or hearsay stories (X 引用 报导 …, 被 指, 表示, 称, 形容; gold zh-t0001 s15-s51), every content event takes `:quote <the reporting event>` inside the graph, e.g. `(报导-01 :ARG1 (拍-01 … :quote 报导-01))`, `(指-02 :ARG1 (有-03 … :quote 指-02))`. The source entity is still the conceiver in the modal triples.
- In wiki articles (not news), 因为/由于/因而 X → `(have-reason-91 :ARG1 Y :ARG2 X)` or `(Y :reason X)`, never `:cause` and never consecutive (gold zh-t0001 s5, s29, s48, s50, s51). 因为 X ，为 Y ，于是 Z → `(have-reason-91 :ARG1 (have-purpose-91 :ARG1 Z :ARG2 Y) :ARG2 X)` (s7).
- 不过 opening a sentence and linking it to the previous sentence is dropped: no but-91 (gold zh-t0001 s10, s28). 不过/但 between two clauses inside one sentence stays but-91.
- 要 + V meaning 'will / is going to' (布什 要 把 夏威夷 卖 给 日本) is dropped, never 须-01. Outside show-rule texts the token 必须 is 必须-01, never 须-01 (gold zh-t0001 s25: `(必须-01 :ARG0 (新闻 …) :ARG1 (看-05 …))`).
- 有 senses from gold zh-t0001: 有 能力 → `(有-06 :ARG0 person :ARG1 (能力 :ARG1-of (identity-91 :ARG2 action)))`; 看起来 有 这么 一回事 → `(有-04 :ARG1 (事 :mod (这么) :unit (回) :quant 1) :manner (看-05 :ARG0 X))`; X 有 A、B、C 等 listing examples → `(X :example (and A B C (等)))` with no 有 node.
- Senses from gold zh-t0001: 当 总统 → 当-02 (ARG0 the holder, ARG1 the post); 属 自己 的 X → `(X :ARG0-of (属-02 :ARG1 owner))`; 怀 孩子 → 怀-02; 拿着 → 拿-03; 送 进 → 送进-01 (ARG1 the destination); 跟进 → 跟进-02; 据 X 所言 → `(言-02 :ARG0 X :ARG1 content)`. Write -00 for 注销, 背书, 加注 and 摄 (摄得) as in the gold.
- 美国 前 第一夫人 X → `(X :ARG1-of (have-rel-role-91 :ARG3 (第一夫人 :mod (前) :place (country "美国"))))`, not have-org-role-91.
- The 开始-head rule for non-news text also covers wiki articles about publications: 该刊 开始 加注 警语 → `(开始-01 :ARG0 (刊 …) :ARG1 (加注-00 :ARG1 (警语)))`, never `:ARG1-of (开始-01)` (gold zh-t0001 s28).
- Before finishing, search the output for `:poss`, `:part-of-and` and any coref triple whose two ends are the same variable; run 2 of zh-t0001 again wrote all three (`(s43k :same-entity s43k)`).
- 故 / 故此 / 因而 / 于是 introducing a result clause in plot summaries and wiki articles → `(have-reason-91 :ARG1 result-clause :ARG2 cause-clause)`, never consecutive or and (gold doc 16 s10, s17, s19, s25, s36, s39, s45: 深信 X ，于是 诱使 Y → `(have-reason-91 :ARG1 (诱使-00 …) :ARG2 (深信-01 …))`).
- A trailing ，令/使 + clause stating a consequence (令 这集 打 大 折扣, 令人 觉得 沉闷, 令 故事 的 深度 不足, 这 也 使 她 …) → `(cause-event :cause-of (result-event …))`, with no 令-01 or 使 node (gold doc 16 s37, s54, s56, s58). Keep 令-01 only when someone orders someone to act (戴立克 令 X 攻击 博士).
- 把 X 合成 为 Y → `(合成-01 :ARG0 … :ARG1 X :result Y)`, never :ARG2 Y. 大萧条 as a time → `(date-entity :era (大萧条))`, never a named event (gold doc 16 s8, s11, s37, s58).
- Aspect: an event that is only attempted, planned, believed or predicted and not completed (the V under 试图/企图/打算/深信/会: 改造, 杀掉, 合成, 拆走, 停泊) → `process`, not performance (gold doc 16 s3, s11, s22, s23, s25, s48, s58).
- 在 X 的 合作/相救/帮助 下 → `:reason X` on the result event (gold doc 16 s3, s23: 在 琼斯 出手 相救 下 博士 幸免于难 → `(幸免于难-01 :reason (and (出手-01 …) (相救-00 …)))`). Keep `:cause` for 在 X 的 指令 下.
- Senses from gold doc 16: 交由 → 交由-01 (ARG2 the one put in charge), not 交-01; 侧重于 → 侧重-01 (ARG1 the thing, ARG2 its focus), not 侧重于-00; (出现) 异常 → `(异常-01 :ARG0 (基因))`; 意识 到 → 意识-01; 拆 走 → one node 拆走; 这时 → `:temporal (时 :mod (这))`; 影评人 stays one node `(影评人)`.

## Edits so far (most recent last)

- applied add: Both runs dropped 《 》 in ~20 newspaper names in zh-t0001; gold kept them
- applied add: Gold zh-t0001 uses :quote on all reported content; both runs wrote none
- applied add: Both runs wrote :cause/consecutive in wiki text
- applied add: Both runs wrapped sentences opening with 不过 in but-91
- applied add: Run 1 turned 要 and 必须 into 须-01
- applied add: Both runs wrote have-91/exist-91/identity-91 where gold uses 有-0N or :example
- applied add: Runs guessed wrong senses for these verbs
- applied add: Both runs used have-org-role-91 for 第一夫人
- applied add: Both runs wrote :ARG1-of 开始-01 in a wiki article
- applied add: Run 2 repeated invented roles and a self-coref
- applied modify: Both runs used concession for sentence-initial 尽管/虽然; gold uses but-91
- applied add: Both runs wrote consecutive/and for 故/于是 in 7 sentences
- applied add: Both runs created 令-01/使-00 nodes for consequence clauses
- applied add: Both runs used ARG2 for 合成 result and named event for 大萧条
- applied add: Both runs gave performance to uncompleted embedded events
- applied add: Runs wrote :manner/:cause for help-under constructions
- applied modify: Run 1 dropped 此外 in the TV-episode article; gold kept and+implicit-predicate
- applied modify: Both runs applied the news contrast-91 rule to a plot summary
- applied modify: Run 1 typed BBC One as broadcast-program
- applied add: Runs guessed -00 or wrong senses and split 影评人

The practice material is given to you in 11 parts; this is part 10. The current notes already hold what you wrote from the earlier parts.

## Practice document 17 (zh-t0002)

The document, one sentence per line: the sentence number, a tab, its words.

1	2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；
2	演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。
3	当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。
4	现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。
5	大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。
6	这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 的 首起 恐怖 袭击 。
7	警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。
8	死者 包括 袭击者 。
9	西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 岁 以下 的 儿童 。
10	歌手 格兰德 并未 在 事件 中 受伤 。
11	警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。
12	1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪玆伯里 清真寺 礼拜 ， 有 消息 指 他们 的 保安 父亲 是 该 清真寺 的 常客 。
13	但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”
14	阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。
15	2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ 仇恨 面目 ” 。
16	2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。
17	父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。
18	阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。
19	阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。
20	警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 ” 的 人士 。
21	一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。
22	声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。
23	法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。
24	袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。
25	弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。
26	《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。
27	事发 时 大多数 受害者 就 在 袭击者 周围 。
28	袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 。
29	疑似 手动 引爆器 的 小型 装置 也 被 发现 。
30	内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 泄露 表示 愤怒 ， 这 妨碍 了 调查 工作 ， 调查 人员 需要 避免 引起 袭击者 共犯 的 警觉 。
31	她 要求 美方 不 继续 泄露 信息 。
32	情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正 不断 扩大 。
33	BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 无形中 摧毁 了 他们 的 调查 行动 及 受害者 目击者 的 自信 。 白厅 消息 人士 补充 道 ： ‘ 我们 深感 愤怒 ， 这种 行为 绝对 不能 接受 。 ’
34	第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。
35	后来 据 确认 物品 是 遗留 在 现场 的 衣物 。
36	曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。
37	事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。
38	附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。
39	部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。
40	首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。
41	安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。
42	后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。
43	各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。
44	女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。
45	政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林 群体 发动 种族 清洗 的 嫌疑 ， 惹来 非议 。
46	当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 ， 并 在 球场 周边 加强 安全 防护 措施 ， 且 比赛 中 ， 两队 球员 不约而同 地 系上 黑丝带 ， 表达 对此 事件 罹难者 的 哀悼 ；
47	在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 出席 开幕 演出 ， 并 透过 声明 表示 ： 「 对 我们 而言 ， 这 不是 演出 的 时机 。 」
48	而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万 英镑 作为 救助 基金 ， 其 关键字 「 ACITYUNITED 」 （ 团结 之 城 ） 与 相关 图文 衍伸 作品 ， 在 社交 网络 成为 大 话题 。
49	曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 演唱会 ， 虽然 事后 得知 妻儿 安然无恙 ， 不过 因为 该 事件 造成 的 伤亡 ， 球团 对于 有关 家庭 的 相关 问题 并未 表态 后续 的 意见 ， 但 在 事发 当晚 ， 主球场 阿提哈德 球场 就 被 当地 政府 指定 为 紧急 救难 中心 ， 协助 安顿 事件 中 的 伤员 者 。
50	英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 原本 预定 要 进行 的 夺冠 游街 庆祝 活动 取消 ， 并 将 原本 预定 作为 庆祝 的 资源 ， 投入 救助 与 赈灾 行列 ；
51	另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。
52	2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球比赛 。
53	亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」
54	唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。
55	翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。
56	事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。
57	唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。
58	亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。
59	5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 酷玩 乐团 、 小 贾斯汀 、 亚瑟小子 、 奈尔 · 霍兰 、 菲瑞 · 威廉斯 、 黑眼 豆豆 以及 接招 合唱团 ， 所 募得 资金 已 超过 250 万美元 。
60	多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙利 、 印度 、 伊朗 、 以色列 、 日本 、 肯亚 、 马来西亚 、 荷兰 、 挪威 、 巴勒斯坦 、 菲律宾 、 俄罗斯 、 新加坡 、 西班牙 、 瑞典 和 美国 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1j / 举行-01
    :ARG0 (s1g / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1s / 歌手
                :place (s1c / country :name (s1n2 / name :op1 "美国")))))
    :ARG1 (s1y / 演唱会)
    :place (s1f / sports-facility :name (s1n3 / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2a / and
        :op1 (s2d / 死亡-01
            :ARG1 (s2p / 人 :quant 23)
            :aspect performance)
        :op2 (s2w / 伤-01
            :ARG1 (s2q / 人 :quant 119)
            :aspect performance))
    :ARG2 (s2b / 爆炸-01
        :temporal (s2l / 临近-01
            :ARG0 (s2y / 演唱会)
            :ARG1 (s2r / 尾声)
            :aspect state)
        :temporal (s2t / date-entity
            :timezone (s2z / 时间 :mod (s2c / 当地))
            :time (s2m / h22m33))
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3b / 爆炸-01
    :place (s3q / 区域 :part (s3s / 体育场))
    :temporal (s3t / date-entity :day (s3d / 当晚) :time (s3m / h22m33))
    :temporal (s3l / 临近-01
        :ARG0 (s3y / event
            :name (s3n / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3g / individual-person :name (s3n2 / name :op1 "格兰德")))
        :ARG1 (s3w / 尾声)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 达-01
        :ARG0 (s4o / 观众 :place (s4x / 现场))
        :ARG1 (s4p / 人 :quant 21000)
        :aspect state)
    :op2 (s4c / and
        :op1 (s4l / 离开-01
            :ARG0 (s4r / 人士 :quant (s4q / 大批))
            :ARG1 (s4s / 体育场)
            :temporal (s4e / 事发-01 :ARG0 (s4i / implicit-argument) :aspect performance)
            :aspect process)
        :op2 (s4j / 聚集-01
            :ARG0 s4r
            :ARG1 (s4h / 大堂)
            :purpose (s4g / 购买-01
                :ARG0 s4r
                :ARG1 (s4k / 纪念品)
                :aspect performance)
            :aspect process)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 宣布-01
        :ARG0 (s5p / 警察
            :place (s5r / local-region :name (s5n / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5e / 事件)
        :ARG2 (s5t / 袭击-01 :mod (s5k / 恐怖) :aspect performance)
        :aspect performance)
    :op2 (s5d / 认定-02
        :ARG0 s5p
        :ARG1 s5e
        :ARG2 (s5g / 攻击-01
            :manner (s5z / 自杀-01 :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6i / identity-91
        :ARG1 (s6t / thing :refer-person 3rd :refer-number singular)
        :ARG2 (s6k / 袭击-01
            :mod (s6m / 恐怖)
            :place (s6c / country :name (s6n / name :op1 "英国"))
            :ARG1-of (s6d / have-degree-91 :ARG2 (s6h / 惨重) :ARG3 (s6z / 最))
            :temporal (s6y / 以来
                :op1 (s6b / 爆炸-01
                    :mod (s6q / 七七)
                    :place (s6l / city :name (s6n2 / name :op1 "伦敦"))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s6j / identity-91
        :ARG1 s6t
        :ARG2 (s6u / 袭击-01
            :mod (s6v / 恐怖)
            :mod (s6w / 首起)
            :place (s6x / city :name (s6n3 / name :op1 "曼彻斯特"))
            :temporal (s6e / 以来
                :op1 (s6f / 策动-01
                    :ARG0 (s6g / military :name (s6n4 / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                    :ARG1 (s6o / 爆炸-01 :aspect performance)
                    :temporal (s6r / date-entity :year 1996)
                    :aspect performance))
            :aspect performance)
        :mod (s6p / 也)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7c / 声称-01
    :ARG0 (s7p / 警方)
    :ARG1 (s7a / and
        :op1 (s7d / 身亡-01
            :ARG0 (s7q / 人 :quant 23)
            :reason (s7b / 爆炸-01 :aspect performance)
            :aspect performance)
        :op2 (s7i / 受伤-01
            :ARG1 (s7r / 人
                :quant 59
                :ARG0-of (s7k / 包括-01 :ARG1 (s7e / 儿童) :aspect state)
                :mod (s7m / 另有))
            :aspect performance))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8i / 包括-01
    :ARG0 (s8a / 者 :ARG0-of (s8d / 死-01 :aspect performance))
    :ARG1 (s8b / 者 :ARG0-of (s8k / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9p / 派遣-01
        :ARG0 (s9o / organization :name (s9n / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9c / 救护车 :quant 60 :unit (s9u / 辆))
        :ARG2 (s9g / 赶往-01 :ARG0 s9c :ARG1 (s9x / 现场) :aspect performance)
        :aspect performance)
    :op2 (s9s / 护送-01
        :ARG0 s9o
        :ARG1 (s9r / 人 :quant 59)
        :ARG2 (s9d / 到-01 :ARG1 (s9h / 医院 :mod (s9m / 当地)) :aspect performance)
        :aspect performance)
    :op3 (s9j / 救治-01
        :ARG0 s9o
        :ARG1 (s9z / 者 :ARG0-of (s9w / 伤-01 :manner (s9q / 轻) :aspect state))
        :place (s9y / 现场)
        :aspect performance)
    :op4 (s9i / identity-91
        :ARG1 (s9e / 人
            :quant 12
            :ARG1-of (s9k / include-91
                :ARG2 (s9l / 者 :ARG0-of (s9t / 伤-01 :aspect state))))
        :ARG2 (s9f / 儿童 :age (s9v / 以下 :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10s / 受伤-01
    :polarity -
    :ARG1 (s10g / individual-person
        :name (s10n / name :op1 "格兰德")
        :ARG1-of (s10i / identity-91 :ARG2 (s10h / 歌手)))
    :place (s10e / 事件)
    :mod (s10m / 并)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 认定-02
        :ARG0 (s11p / 警方)
        :ARG1 (s11x / 者 :ARG0-of (s11q / 袭击-01 :aspect performance))
        :ARG2 (s11m / individual-person
            :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :age 22
            :ARG1-of (s11i / identity-91
                :ARG2 (s11y / 移民
                    :mod (s11c / nationality :name (s11n2 / name :op1 "英国"))
                    :mod (s11w / world-region :name (s11n3 / name :op1 "中东"))
                    :mod (s11e / 裔))))
        :aspect performance)
    :op2 (s11r / 引起-01
        :ARG0 s11m
        :ARG1 (s11z / 注意 :possessor (s11b / 部门 :mod (s11f / 情报)))
        :mod (s11g / 已)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12b / 出生-01
        :ARG0 (s12h / individual-person :refer-person 3rd :refer-number singular)
        :temporal (s12d / date-entity :year 1994)
        :place (s12f / 家庭
            :quant 1
            :unit (s12u / 个)
            :mod (s12l / nationality :name (s12n / name :op1 "利比亚"))
            :mod (s12m / religious-group :name (s12n2 / name :op1 "穆斯林"))
            :place (s12x / 南部 :part (s12c / city :name (s12n5 / name :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12g / 长大-01
        :ARG0 s12h
        :place (s12r / city-district :name (s12n3 / name :op1 "华里区"))
        :aspect performance)
    :op3 (s12z / 住在-01
        :ARG0 s12h
        :ARG1 (s12y / city-district :name (s12n4 / name :op1 "法尔洛菲德"))
        :aspect state)
    :op4 (s12q / 去-01
        :ARG0 (s12k / and
            :op1 (s12s / individual-person :name (s12n6 / name :op1 "萨尔曼"))
            :op2 (s12v / 弟兄 :possessor s12h))
        :ARG1 (s12w / religious-organization :name (s12n7 / name :op1 "迪玆伯里" :op2 "清真寺"))
        :purpose (s12o / 礼拜-00 :ARG0 s12k :aspect habitual)
        :frequency (s12e / 常)
        :aspect habitual)
    :op5 (s12j / 指-02
        :ARG0 (s12i / 消息 :quant (s12t / 有))
        :ARG1 (s12p / identity-91
            :ARG1 (s12f2 / 父亲
                :mod (s12bb / 保安)
                :ARG3-of (s12r2 / have-rel-role-91 :ARG2 s12k))
            :ARG2 (s12ck / 常客 :part-of s12w)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13d / 否认-01
            :ARG0 (s13z / 者
                :ARG0-of (s13l / 礼拜-00 :place (s13s / 寺) :aspect habitual))
            :ARG1 (s13r / 说法 :mod (s13m / 这) :quant 1)
            :aspect performance)
        :op2 (s13e / 表示-01
            :ARG0 s13z
            :ARG1 (s13c / and
                :op1 (s13k / 知道-01
                    :polarity -
                    :ARG0 (s13w / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13i / identity-91
                        :ARG1 (s13h / person :refer-person 3rd :refer-number singular)
                        :ARG2 (s13u / umr-unknown)
                        :aspect state)
                    :aspect state)
                :op2 (s13j / 见-01
                    :polarity -
                    :ARG0 s13w
                    :ARG1 s13h
                    :mod (s13o / 都)
                    :aspect performance))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / consecutive
    :op1 (s14j / 加入-01
        :ARG0 (s14p / individual-person :name (s14n / name :op1 "阿比迪"))
        :ARG1 (s14h / 黑帮)
        :aspect performance)
    :op2 (s14b / 变成-01
        :ARG1 s14p
        :ARG2 (s14f / 分子 :mod (s14g / 激进))
        :temporal (s14t / 近年来)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-00
        :ARG0 (s15q / religious-organization :name (s15n / name :op1 "清真寺"))
        :ARG1 (s15s / 支持-01
            :ARG0 s15q
            :ARG1 (s15c / and
                :op1 (s15d / 反-01 :ARG1 (s15e / 恐))
                :op2 (s15f / 尊严 :mod (s15g / 生命)))
            :aspect state)
        :temporal (s15y / date-entity :year 2015)
        :mod (s15z / 曾)
        :aspect performance)
    :op2 (s15r / 震惊-01
        :ARG0 (s15k / 抱怨-01
            :ARG0 (s15p / individual-person :name (s15n2 / name :op1 "阿比迪"))
            :temporal (s15t / 当时)
            :aspect performance)
        :ARG1 (s15h / 人 :ARG0-of (s15l / 负责-01 :aspect state))
        :aspect performance)
    :op3 (s15m / 展现-01
        :ARG0 s15p
        :ARG1 (s15v / 面目 :mod (s15w / 仇恨))
        :ARG1-of (s15i / 继续-01 :aspect process)
        :temporal (s15x / 后 :op1 s15b)
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16j / 就读-01
        :ARG0 (s16p / individual-person :name (s16n / name :op1 "阿比迪"))
        :ARG1 (s16s / school :name (s16n2 / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16y / date-entity :year 2014)
        :aspect process)
    :op2 (s16x / 学习-01
        :ARG0 s16p
        :ARG1 (s16g / 管理 :mod (s16h / 工商))
        :aspect process)
    :op3 (s16k / 开除-01
        :ARG1 s16p
        :ARG2 s16s
        :temporal (s16t / 后)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17h / 回到-01
    :ARG0 (s17p / person
        :refer-number plural
        :ARG1-of (s17r / have-rel-role-91 :ARG2 (s17i / implicit-argument) :ARG3 (s17f / 父母)))
    :ARG1 (s17c / country :name (s17n / name :op1 "利比亚"))
    :temporal (s17x / 后
        :op1 (s17d / 下台-01
            :ARG0 (s17k / individual-person :name (s17n2 / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18c / 成为-01
        :ARG0 (s18z / 住处
            :possessor (s18p / individual-person :name (s18n / name :op1 "阿贝迪"))
            :place (s18f / city-district :name (s18n2 / name :op1 "法尔洛菲德")))
        :ARG1 (s18k / 重点
            :topic (s18d / 调查-01 :ARG0 (s18o / 警察) :aspect process))
        :aspect performance)
    :op2 (s18l / 利用-01
        :ARG0 (s18w / 警察 :mod (s18v / 武装))
        :ARG1 (s18y / 炸药 :mod (s18u / 遥控))
        :purpose (s18q / consecutive
            :op1 (s18b / 破-01 :ARG0 s18w :ARG1 (s18m / 门) :aspect performance)
            :op2 (s18j / 进入-01 :ARG0 s18w :ARG1 (s18h / 房屋) :aspect performance))
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 被捕-01
        :ARG0 (s19i / individual-person
            :name (s19n / name :op1 "伊斯梅尔")
            :age 23
            :ARG1-of (s19r / have-rel-role-91
                :ARG2 (s19p / individual-person :name (s19n2 / name :op1 "阿贝迪"))
                :ARG3 (s19g / 哥哥)))
        :place (s19m / 南部 :part (s19c / city :name (s19n3 / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19y / 有关-01
        :ARG0 s19i
        :ARG2 (s19z / 袭击-01 :aspect performance)
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20b / 行动-01
        :ARG0 (s20p / 警方)
        :place (s20d / 地点
            :quant 2
            :unit (s20u / 个)
            :mod (s20m / 另外)
            :place (s20n / 南部 :part (s20c / city :name (s20n2 / name :op1 "曼彻斯特"))))
        :mod (s20e / 还)
        :aspect performance)
    :op2 (s20f / 突袭-01
        :ARG0 s20p
        :ARG1 (s20g / 住址
            :quant 1
            :unit (s20v / 个)
            :place (s20h / city-district :name (s20n3 / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20i / 逮捕-01
        :ARG0 s20p
        :ARG1 (s20j / 人士
            :quant 3
            :unit (s20w / 名)
            :ARG0-of (s20k / 支援-01
                :ARG1 (s20l / 网络
                    :possessor (s20x / 者 :ARG0-of (s20q / 袭击-01 :aspect performance)))
                :aspect state))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21b / 报-01
    :ARG0 (s21p / 人员
        :quant 1
        :unit (s21u / 位)
        :ARG0-of (s21g / 工作-01
            :place (s21h / 社区 :mod (s21m / religious-group :name (s21n / name :op1 "穆斯林")))
            :aspect habitual))
    :ARG1 (s21c / 称-02
        :ARG1 (s21a / and
            :op1 (s21w / 警告-01
                :ARG0 (s21t / person :refer-person 3rd :refer-number plural)
                :ARG1 (s21e / 人
                    :refer-number plural
                    :place (s21y / country :name (s21n2 / name :op1 "英国")))
                :temporal (s21q / 前 :op1 (s21r / temporal-quantity :quant 5 :unit (s21v / 年)))
                :mod (s21x / 曾)
                :aspect performance)
            :op2 (s21f / 发表-01
                :ARG0 (s21s / individual-person :name (s21n3 / name :op1 "萨尔曼"))
                :ARG1 (s21j / 言论
                    :topic (s21z / 声援-01
                        :ARG1 (s21k / 分子 :mod (s21l / 恐怖))
                        :aspect performance))
                :mod (s21o / 曾)
                :aspect performance))
        :aspect state)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22t / 试图-01
    :ARG0 (s22o / 机关 :mod (s22i / 情报))
    :ARG1 (s22d / 确定-01
        :ARG0 s22o
        :ARG1 (s22r / or
            :op1 (s22x / 行事-01
                :ARG0 (s22p / 者 :ARG0-of (s22q / 袭击-01 :aspect performance))
                :manner (s22v / 单独)
                :aspect performance)
            :op2 (s22m / identity-91
                :ARG1 s22p
                :ARG2 (s22n / 成员
                    :part-of (s22w / 网络 :mod (s22y / 恐怖) :mod (s22z / 主义)))
                :aspect state))
        :aspect performance)
    :temporal (s22h / 后
        :op1 (s22f / 浮现-01
            :ARG1 (s22g / 情报
                :ARG1-of (s22c / 声称-01
                    :ARG1 (s22e / 回到-01
                        :ARG0 (s22b / person :refer-person 3rd :refer-number singular)
                        :ARG1 (s22k / country :name (s22n2 / name :op1 "叙利亚"))
                        :temporal (s22j / 最近)
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect process)

# ::snt 23
# sentence level graph:
(s23t / 告诉-01
    :ARG0 (s23p / individual-person
        :name (s23n / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23o / have-org-role-91
            :ARG2 (s23g / government-organization :name (s23n2 / name :op1 "法国" :op2 "内政" :op3 "部"))
            :ARG3 (s23m / 部长)))
    :ARG2 (s23d / 电视台 :place (s23c / country :name (s23n3 / name :op1 "法国")))
    :ARG1 (s23a / and
        :op1 (s23h / 回来-01
            :ARG0 (s23s / individual-person :name (s23n4 / name :op1 "萨尔曼"))
            :ARG1 (s23y / country :name (s23n5 / name :op1 "叙利亚"))
            :aspect performance)
        :op2 (s23j / 有-03
            :ARG0 (s23b / and
                :op1 s23s
                :op2 (s23i / country :name (s23n6 / name :op1 "伊斯兰国")))
            :ARG1 (s23l / 联系
                :ARG1-of (s23z / 证实-01 :mod (s23e / 已) :aspect state))
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 逮捕-01
        :ARG0 (s24d / 当局 :place (s24c / country :name (s24n / name :op1 "叙利亚")))
        :ARG1 (s24f / 父亲
            :ARG3-of (s24r / have-rel-role-91
                :ARG2 (s24p / 者 :ARG0-of (s24q / 袭击-01 :aspect performance))))
        :temporal (s24t / date-entity :month 5 :day 23)
        :aspect performance)
    :op2 (s24g / 逮捕-01
        :ARG0 s24d
        :ARG1 (s24h / 弟弟 :possessor s24p)
        :temporal (s24u / date-entity :month 5 :day 24)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25h / 怀疑-01
    :ARG1 (s25a / and
        :op1 (s25p / 策划-01
            :ARG0 (s25d / 弟弟)
            :ARG1 (s25x / 袭击-01 :aspect performance)
            :place (s25c / country :name (s25n / name :op1 "叙利亚"))
            :aspect performance)
        :op2 (s25j / 接触-00
            :ARG0 s25d
            :ARG1 (s25s / individual-person :name (s25n2 / name :op1 "萨尔曼"))
            :frequency (s25f / 频繁)
            :aspect habitual)
        :op3 (s25k / 熟知-01
            :ARG0 s25d
            :ARG1 (s25l / 计划
                :topic (s25m / 爆炸-01
                    :place (s25z / sports-facility :name (s25n3 / name :op1 "曼彻斯特" :op2 "竞技场"))
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26d / 显示-01
    :ARG0 (s26t / 图片
        :topic (s26c / 残片
            :part-of (s26z / 装置 :mod (s26j / 简易) :mod (s26k / 爆炸)))
        :ARG1-of (s26f / 发表-01
            :ARG0 (s26n / newspaper :name (s26n2 / name :op1 "纽约时报"))
            :aspect performance))
    :ARG1 (s26a / and
        :op1 (s26b / 藏-01
            :ARG1 (s26y / 炸药 :possessor (s26x / 炸弹))
            :ARG2 (s26e / 中
                :op1 (s26g / 容器 :mod (s26h / 金属) :mod (s26i / 轻量级)))
            :aspect state)
        :op2 (s26m / 藏-01
            :ARG1 s26y
            :ARG2 (s26o / 中
                :op1 (s26q / or
                    :op1 (s26r / 夹克衫 :mod (s26s / 黑色))
                    :op2 (s26u / 背包 :mod (s26v / 蓝色))))
            :aspect state))
    :aspect state)

# ::snt 27
# sentence level graph:
(s27h / have-location-91
    :ARG1 (s27v / 者
        :quant (s27q / 大多数)
        :ARG1-of (s27s / 受害-01 :aspect state))
    :ARG2 (s27z / 周围
        :op1 (s27p / 者 :ARG0-of (s27r / 袭击-01 :aspect performance)))
    :temporal (s27e / 事发-01 :ARG0 (s27i / implicit-argument) :aspect performance)
    :mod (s27m / 就)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 掀翻-00
        :ARG0 (s28c / 冲击力 :possessor (s28d / 爆炸-01 :aspect performance))
        :ARG1 (s28e / 身躯
            :possessor (s28f / 者 :ARG0-of (s28g / 袭击-01 :aspect performance)))
        :aspect performance)
    :op2 (s28h / 穿透-00
        :ARG0 s28e
        :ARG1 (s28i / 大门
            :ARG0-of (s28j / 进入-01
                :ARG1 (s28k / sports-facility :name (s28n / name :op1 "竞技场"))
                :aspect state))
        :aspect performance)
    :op3 (s28l / 暗示-01
        :ARG0 s28h
        :ARG1 (s28m / 藏-01
            :ARG1 (s28o / 装置 :mod (s28p / 爆炸))
            :ARG2 (s28q / 中 :op1 (s28r / 背包))
            :aspect state)
        :aspect state)
    :op4 (s28t / 推-01
        :ARG0 (s28u / 爆炸-01 :aspect performance)
        :ARG1 s28f
        :direction (s28v / 前)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29f / 发现-01
    :ARG1 (s29d / 装置
        :mod (s29x / 小型)
        :ARG0-of (s29y / 疑似-01
            :ARG1 (s29z / 引爆器 :mod (s29w / 手动))
            :aspect state))
    :mod (s29a / 也)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 表示-01
        :ARG0 (s30p / individual-person
            :name (s30n / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30o / have-org-role-91
                :ARG3 (s30m / 大臣 :mod (s30n2 / 内政))))
        :ARG1 (s30c / 愤怒-01
            :ARG0 s30p
            :ARG1 (s30d / 泄露-01
                :ARG1 (s30e / and
                    :op1 (s30f / 名字
                        :possessor (s30g / individual-person :name (s30n3 / name :op1 "阿贝迪")))
                    :op2 (s30h / 信息
                        :mod (s30i / 其他)
                        :mod (s30j / 绝密)
                        :ARG1-of (s30k / 交给-01
                            :ARG2 (s30l / and
                                :op1 (s30q / 情报部门
                                    :place (s30y / country :name (s30n4 / name :op1 "美国")))
                                :op2 (s30r / 情报部门
                                    :place (s30z / country :name (s30n5 / name :op1 "法国")))))))
                :place (s30s / 媒体 :mod (s30t / 新闻))
                :temporal (s30u / 内
                    :op1 (s30v / temporal-quantity
                        :quant (s30w / 数)
                        :unit (s30x / 小时)
                        :mod (s30aa / 后 :op1 (s30ab / 案发-01 :aspect performance))))
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op2 (s30ac / 妨碍-01
        :ARG0 s30d
        :ARG1 (s30ad / 工作 :mod (s30ae / 调查))
        :aspect performance)
    :op3 (s30af / 需要-02
        :ARG0 (s30ag / 人员 :mod (s30ah / 调查))
        :ARG2 (s30ai / 避免-01
            :ARG0 s30ag
            :ARG1 (s30aj / 引起-01
                :ARG1 (s30ak / 警觉
                    :possessor (s30al / 共犯
                        :ARG3-of (s30am / have-rel-role-91
                            :ARG2 (s30an / 者 :ARG0-of (s30ao / 袭击-01 :aspect performance)))))
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31y / 要求-02
    :ARG0 (s31p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31m / 方 :place (s31c / country :name (s31n / name :op1 "美国")))
    :ARG2 (s31x / 泄露-01
        :polarity -
        :ARG0 s31m
        :ARG1 (s31i / 信息)
        :mod (s31j / 继续)
        :aspect habitual)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 认为-02
        :ARG1 (s32c / 行为
            :mod (s32d / 这种)
            :mod (s32e / 背叛-01
                :ARG0 (s32f / 官员
                    :part-of (s32g / 机构 :mod (s32h / 情报))
                    :ARG0-of (s32i / 我行我素-01 :aspect state))
                :aspect performance))
        :ARG2 (s32j / 不利-01
            :ARG0 s32c
            :ARG1 (s32k / 取得-01
                :ARG0 (s32l / 行动 :mod (s32m / 国际) :mod (s32n / 调查))
                :ARG1 (s32o / 成功)
                :aspect performance)
            :manner (s32p / 极其)
            :aspect state)
        :aspect state)
    :op2 (s32q / 表明-01
        :ARG0 s32c
        :ARG1 (s32r / 扩大-01
            :ARG1 (s32s / 漏洞
                :part-of (s32t / 安全
                    :mod (s32u / 行动
                        :place (s32v / and
                            :op1 (s32w / country :name (s32n2 / name :op1 "美国"))
                            :op2 (s32x / country :name (s32n3 / name :op1 "法国"))))))
            :manner (s32y / 不断)
            :mod (s32z / 正)
            :aspect process)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33b / 报道-01
    :ARG0 (s33n / newspaper :name (s33n2 / name :op1 "BBC"))
    :ARG1 (s33a / and
        :op1 (s33c / 表示-01
            :ARG0 (s33d / and
                :op1 (s33e / government-organization
                    :name (s33n3 / name :op1 "政府")
                    :mod (s33f / country :name (s33n4 / name :op1 "英国")))
                :op2 (s33g / 警察 :place (s33h / country :name (s33n5 / name :op1 "英国"))))
            :ARG1 (s33i / 愤怒-01
                :ARG0 s33d
                :temporal (s33j / 后
                    :op1 (s33k / 展示-01
                        :ARG0 (s33l / 报纸 :place (s33m / country :name (s33n6 / name :op1 "美国")))
                        :ARG1 (s33o / 照片
                            :topic (s33p / 现场
                                :place-of (s33q / 爆炸-01
                                    :place (s33r / city :name (s33n7 / name :op1 "曼彻斯特"))
                                    :aspect performance)))
                        :manner (s33s / 明显)
                        :aspect performance))
                :aspect state)
            :aspect performance)
        :op2 (s33t / 表示-01
            :ARG0 (s33u / 主任
                :ARG3-of (s33v / have-org-role-91 :ARG2 (s33w / 警察 :mod (s33x / 反恐))))
            :ARG1 (s33y / 摧毁-01
                :ARG0 (s33z / 泄露-01 :aspect performance)
                :ARG1 (s33aa / and
                    :op1 (s33ab / 行动 :mod (s33ac / 调查) :possessor (s33ad / person :refer-person 3rd :refer-number plural))
                    :op2 (s33ae / 自信
                        :possessor (s33af / and
                            :op1 (s33ag / 者 :ARG1-of (s33ah / 受害-01))
                            :op2 (s33ai / 者 :ARG0-of (s33aj / 目击-01)))))
                :manner (s33ak / 无形中)
                :aspect performance)
            :aspect performance)
        :op3 (s33al / 道-01
            :ARG0 (s33am / 人士
                :mod (s33an / 消息)
                :place (s33ao / government-organization :name (s33n8 / name :op1 "白厅")))
            :mod (s33ap / 补充-01)
            :ARG1 (s33aq / and
                :op1 (s33ar / 愤怒-01
                    :ARG0 (s33as / person :refer-person 1st :refer-number plural)
                    :manner (s33at / 深)
                    :aspect state)
                :op2 (s33au / 接受-01
                    :polarity -
                    :ARG1 (s33av / 行为 :mod (s33aw / 这种))
                    :mod (s33ax / 绝对)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / consecutive
    :op1 (s34f / 发现-01
        :ARG0 (s34p / 警方)
        :ARG1 (s34w / 物品 :ARG0-of (s34k / 可疑-01 :aspect state))
        :place (s34g / park :name (s34n / name :op1 "在座" :op2 "堂" :op3 "花园"))
        :temporal (s34t / date-entity :day (s34d / 第二天) :time (s34m / h13m32))
        :aspect performance)
    :op2 (s34c / 出动-01
        :ARG0 s34p
        :ARG1 (s34x / 小组 :ARG0-of (s34y / 控制-01 :ARG1 (s34z / 爆炸-01 :aspect performance) :aspect performance))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35c / 确认-02
    :ARG1 (s35w / 物品)
    :ARG2 (s35y / 衣物
        :ARG1-of (s35l / 遗留-01 :place (s35x / 现场) :aspect state))
    :temporal (s35h / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36p / 提供-01
    :ARG0 (s36a / and
        :op1 (s36r / 居民 :place (s36c / city :name (s36n / name :op1 "曼彻斯特")))
        :op2 (s36g / 公司 :mod (s36h / 出租车)))
    :ARG1 (s36b / and
        :op1 (s36d / 交通 :mod (s36e / 免费))
        :op2 (s36f / 住宿 :mod (s36i / 免费)))
    :ARG2 (s36m / 民众
        :ARG1-of (s36o / 滞留-01 :place (s36y / 演唱会) :aspect state))
    :medium (s36t / cultural-artifact :name (s36n2 / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37z / 走散-00
    :ARG0 (s37a / and
        :op1 (s37p / 父母 :quant (s37q / 许多))
        :op2 (s37c / 孩子))
    :place (s37y / 演唱会)
    :temporal (s37h / 后
        :op1 (s37e / 事发-01 :ARG0 (s37i / implicit-argument) :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / consecutive
    :op1 (s38p / 提供-01
        :ARG0 (s38h / 酒店 :quant 1 :unit (s38u / 家) :mod (s38m / 附近))
        :ARG1 (s38b / 庇护-01
            :ARG0 s38h
            :ARG1 (s38c / 儿童 :ARG1-of (s38d / 走失-00 :aspect performance))
            :aspect performance)
        :ARG2 s38c
        :aspect performance)
    :op2 (s38t / 带到-01
        :ARG0 (s38w / 警方)
        :ARG1 (s38f / 父母 :refer-number plural)
        :ARG2 s38h
        :purpose (s38r / 认领-00 :ARG0 s38f :ARG1 (s38k / 小孩) :aspect performance)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / consecutive
    :op1 (s39p / 暂停-01
        :ARG1 (s39s / 服务
            :possessor (s39v / station
                :name (s39n / name :op1 "曼彻斯特维多利亚站")
                :mod (s39b / 部分)
                :place (s39x / 下方
                    :op1 (s39g / sports-facility :name (s39n2 / name :op1 "竞技场")))))
        :aspect performance)
    :op2 (s39d / 疏散-01
        :ARG1 (s39c / 乘客)
        :aspect performance)
    :op3 (s39f / 关闭-01
        :ARG1 s39v
        :temporal (s39t / 第二天)
        :ARG1-of (s39i / 继续-01 :aspect process)
        :aspect process))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40c / 称-01
        :ARG0 (s40p / individual-person
            :name (s40n / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40o / have-org-role-91 :ARG3 (s40m / 首相)))
        :ARG1 (s40e / 事件)
        :ARG2 (s40t / 袭击-01
            :mod (s40k / 恐怖)
            :mod (s40j / 骇人听闻)
            :aspect performance)
        :aspect performance)
    :op2 (s40h / 主持-01
        :ARG0 s40p
        :ARG1 (s40w / 委员会 :mod (s40x / 情况 :mod (s40y / 紧急) :mod (s40z / 民事)))
        :temporal (s40d / 第二天 :temporal (s40g / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41c / 称-01
        :ARG0 (s41p / individual-person :name (s41n / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41e / 事件)
        :ARG2 (s41t / 行为 :mod (s41k / 邪恶))
        :aspect performance)
    :op2 (s41z / 致敬-01
        :ARG0 s41p
        :ARG1 (s41b / and
            :op1 (s41r / 居民 :mod (s41m / 当地))
            :op2 (s41q / 企业)
            :ARG0-of (s41h / 帮助-01 :ARG1 (s41v / 受害者) :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42c / 宣布-01
    :ARG0 (s42p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42h / 举行-01
        :ARG1 (s42y / 仪式 :mod (s42s / 守夜))
        :place (s42g / park :name (s42n / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42d / date-entity :day (s42e / 第二天) :dayperiod (s42f / 晚上))
        :aspect performance)
    :temporal (s42t / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43c / 宣布-01
    :ARG0 (s43p / 党派 :mod (s43m / 各大))
    :ARG1 (s43d / 暂停-01
        :ARG1 (s43a / 活动
            :mod (s43k / 竞选)
            :topic (s43b / 大选
                :place (s43y / country :name (s43n / name :op1 "英国"))
                :temporal (s43t / date-entity :year 2017)))
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44t / 同情-01
    :ARG0 (s44p / individual-person
        :name (s44n / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44o / have-org-role-91 :ARG3 (s44q / 女王)))
    :ARG1 (s44r / 人
        :refer-number plural
        :ARG1-of (s44s / 影响-01
            :ARG0 (s44e / 事件 :mod (s44m / 这起) :mod (s44k / 可怕))
            :aspect state))
    :manner (s44j / 深切 :degree intensifier)
    :aspect state)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45p / 作家 :mod (s45m / 专栏) :mod (s45n / 政治))
        :ARG1 (s45t / 推特)
        :temporal (s45h / 后
            :op1 (s45e / 事发-01 :ARG0 (s45i / implicit-argument) :aspect performance))
        :aspect performance)
    :op2 (s45c / 称-02
        :ARG0 s45p
        :ARG1 (s45d / 需要-02
            :ARG0 (s45j / implicit-argument)
            :ARG2 (s45f / 寻找-01
                :ARG1 (s45g / 方案 :mod (s45k / 最终) :mod (s45l / 解决))
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op3 (s45q / 认为-02
        :ARG0 (s45r / 人 :quant (s45s / 部分))
        :ARG1 (s45u / 有-03
            :ARG0 (s45v / 推特 :mod (s45w / 这条) :possessor s45p)
            :ARG1 (s45x / 嫌疑
                :topic (s45y / 煽动-01
                    :ARG1 (s45z / 发动-01
                        :ARG1 (s45aa / 清洗 :mod (s45ab / 种族))
                        :affectee (s45ac / 群体
                            :mod (s45ad / religious-group :name (s45n2 / name :op1 "穆斯林"))
                            :place (s45ae / country :name (s45n3 / name :op1 "英国")))
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :aspect state)
    :op4 (s45af / 非议-01
        :ARG1 s45v
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 举办-01
        :ARG0 (s46c / association :name (s46n / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46d / 仪式 :mod (s46e / 默哀-01 :aspect performance))
        :temporal (s46f / 前
            :op1 (s46g / 开赛-01
                :ARG0 (s46k / and
                    :op1 (s46l / sports-organization
                        :name (s46n2 / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部")
                        :mod (s46m / 球会)
                        :mod (s46o / 当地))
                    :op2 (s46p / sports-organization
                        :name (s46n3 / name :op1 "阿贾克斯")
                        :place (s46q / country :name (s46n4 / name :op1 "荷兰"))))
                :ARG1 (s46h / game
                    :name (s46n5 / name :op1 "欧霸杯" :op2 "决赛")
                    :temporal (s46i / date-entity :year 2017)
                    :place (s46j / country :name (s46n6 / name :op1 "瑞典")))
                :aspect performance))
        :aspect performance)
    :op2 (s46r / 加强-01
        :ARG0 s46c
        :ARG1 (s46s / 措施 :mod (s46t / 防护) :mod (s46u / 安全))
        :place (s46v / 周边 :op1 (s46w / 球场))
        :aspect performance)
    :op3 (s46x / 系-01
        :ARG0 (s46y / 球员 :part-of (s46z / 队 :quant 2))
        :ARG1 (s46aa / 丝带 :mod (s46ab / 黑))
        :manner (s46ac / 不约而同)
        :temporal (s46ad / 比赛-01 :aspect process)
        :purpose (s46ae / 哀悼-01
            :ARG0 s46y
            :ARG1 (s46af / 者 :ARG1-of (s46ag / 罹难-01 :aspect performance))
            :aspect performance)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47m / sports-organization :name (s47n / name :op1 "曼联"))
        :ARG1 (s47c / have-condition-91
            :ARG1 (s47d / 举办-01
                :polarity -
                :ARG1 (s47e / 仪式 :mod (s47f / 游行) :mod (s47g / 庆祝))
                :aspect performance)
            :ARG2 (s47h / 夺冠-01 :mod (s47i / 顺利) :aspect performance)
            :aspect state)
        :temporal (s47j / 前 :op1 (s47k / thing :refer-person 3rd :refer-number singular))
        :mod (s47l / 也)
        :manner (s47o / 对外)
        :aspect performance)
    :op2 (s47p / 决议-01
        :ARG0 (s47q / 乐团
            :mod (s47r / 当地)
            :place (s47s / country :name (s47n2 / name :op1 "瑞典")))
        :ARG1 (s47t / 取消-01
            :ARG0 s47q
            :ARG1 (s47u / 出席-01
                :ARG0 s47q
                :ARG1 (s47v / 演出 :mod (s47w / 开幕))
                :aspect performance)
            :aspect performance)
        :temporal (s47x / 后
            :op1 (s47y / 获知-01
                :ARG0 s47q
                :ARG1 (s47z / 事件 :mod (s47aa / 爆炸))
                :aspect performance))
        :aspect performance)
    :op3 (s47ab / 表示-01
        :ARG0 s47q
        :ARG1 (s47ac / identity-91
            :polarity -
            :ARG1 (s47ad / thing :refer-person 3rd :refer-number singular)
            :ARG2 (s47ae / 时机 :topic (s47af / 演出))
            :aspect state)
        :medium (s47ag / 声明)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献-01
        :ARG0 (s48c / 球会)
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / city :name (s48n / name :op1 "曼彻斯特市"))
        :temporal (s48f / 后
            :op1 (s48g / 夺冠-01
                :ARG0 (s48h / sports-organization :name (s48n2 / name :op1 "曼联"))
                :place (s48i / game :name (s48n3 / name :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48j / 捐出-01
        :ARG0 (s48k / and
            :op1 (s48l / sports-organization
                :name (s48n4 / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部")
                :mod (s48m / 同城)
                :mod (s48o / 劲旅))
            :op2 s48h)
        :ARG1 (s48p / monetary-quantity :quant 1000000 :unit (s48q / 英镑))
        :purpose (s48r / 基金 :mod (s48s / 救助))
        :mod (s48t / 亦)
        :manner (s48u / 联手)
        :temporal (s48v / 同时)
        :aspect performance)
    :op3 (s48w / 成为-01
        :ARG0 (s48x / and
            :op1 (s48y / 关键字
                :ARG1-of (s48z / identity-91 :ARG2 (s48aa / string-entity :value "ACITYUNITED")))
            :op2 (s48ab / 作品 :mod (s48ac / 衍伸) :mod (s48ad / 图文)))
        :ARG1 (s48ae / 话题 :mod (s48af / 大))
        :place (s48ag / 网络 :mod (s48ah / 社交))
        :aspect state))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / 震惊-01
        :ARG1 (s49c / individual-person
            :name (s49n / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")
            :ARG1-of (s49d / have-org-role-91
                :ARG2 (s49e / sports-organization :name (s49n2 / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部队"))
                :ARG3 (s49f / 教练 :mod (s49g / 总))))
        :manner (s49h / 相当)
        :temporal (s49i / 后
            :op1 (s49j / 听闻-01
                :ARG0 s49c
                :ARG1 (s49k / 事件 :mod (s49l / 爆炸))
                :aspect performance))
        :cause (s49m / 参与-01
            :ARG0 (s49o / person
                :refer-number plural
                :ARG1-of (s49p / have-rel-role-91 :ARG2 s49c :ARG3 (s49q / 妻儿)))
            :ARG1 (s49r / 演唱会
                :possessor (s49s / individual-person :name (s49n3 / name :op1 "亚莉安娜"))
                :temporal (s49t / 当晚))
            :mod (s49u / 正好)
            :mod (s49v / 也)
            :aspect performance)
        :concession (s49w / 得知-01
            :ARG0 s49c
            :ARG1 (s49x / 安然无恙-01 :ARG0 s49o :aspect state)
            :temporal (s49y / 事后)
            :aspect performance)
        :aspect performance)
    :op2 (s49z / but-91
        :ARG1 (s49aa / 表态-01
            :polarity -
            :ARG0 (s49ab / 球团)
            :ARG1 (s49ac / 意见
                :mod (s49ad / 后续)
                :topic (s49ae / 问题
                    :mod (s49af / 相关)
                    :topic (s49ag / 家庭 :mod (s49ah / 有关))))
            :cause (s49ai / 伤亡 :ARG1-of (s49aj / 造成-01 :ARG0 s49k :aspect performance))
            :aspect performance)
        :ARG2 (s49ak / 指定-01
            :ARG0 (s49al / government-organization
                :name (s49n4 / name :op1 "政府")
                :mod (s49am / 当地))
            :ARG1 (s49an / sports-facility
                :name (s49n5 / name :op1 "阿提哈德" :op2 "球场")
                :mod (s49ao / 主球场))
            :ARG2 (s49ap / 中心 :mod (s49aq / 紧急) :mod (s49ar / 救难))
            :temporal (s49as / 当晚 :temporal (s49at / 事发-01 :ARG0 (s49au / implicit-argument) :aspect performance))
            :purpose (s49av / 协助-02
                :ARG1 (s49aw / implicit-argument)
                :ARG2 (s49ax / 安顿-01
                    :ARG1 (s49ay / 员 :ARG0-of (s49az / 伤-01 :aspect state))
                    :aspect performance)
                :aspect performance)
            :aspect performance)))

# ::snt 50
# sentence level graph:
(s50a / consecutive
    :op1 (s50b / 拿下-01
        :ARG0 (s50c / sports-organization
            :name (s50n / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部")
            :ARG1-of (s50d / include-91 :ARG2 (s50e / 球队 :mod (s50f / 决赛))))
        :ARG1 (s50g / 总冠军
            :place (s50h / league :name (s50n2 / name :op1 "英格兰" :op2 "超级" :op3 "联赛")))
        :mod (s50i / 甫)
        :aspect performance)
    :op2 (s50j / 取消-01
        :ARG0 s50c
        :ARG1 (s50k / 活动
            :mod (s50l / 庆祝)
            :mod (s50m / 游街)
            :mod (s50n3 / 夺冠)
            :ARG1-of (s50o / 预定-01 :mod (s50p / 原本) :aspect state))
        :reason (s50q / 事件 :mod (s50r / 突发) :mod (s50s / 此一))
        :temporal (s50t / 前夕
            :op1 (s50u / 开赛-01
                :ARG1 (s50v / game :name (s50n4 / name :op1 "英格兰" :op2 "足总杯" :op3 "总决赛"))
                :aspect performance))
        :aspect performance)
    :op3 (s50w / 投入-01
        :ARG0 s50c
        :ARG1 (s50x / 资源 :ARG1-of (s50y / 预定-01 :ARG2 (s50z / 庆祝-01 :aspect performance) :aspect state))
        :ARG2 (s50aa / 行列 :mod (s50ab / 救助) :mod (s50ac / 赈灾))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51c / 取消-01
    :ARG0 (s51a / sports-organization
        :name (s51n / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部")
        :ARG1-of (s51i / include-91
            :ARG2 (s51q / 队伍 :mod (s51m / 另) :mod (s51r / 决赛))))
    :ARG1 (s51h / 活动
        :mod (s51d / 直播)
        :ARG1-of (s51p / 举办-01
            :place (s51s / sports-facility :name (s51n2 / name :op1 "酋长" :op2 "球场"))
            :mod (s51o / 原订)
            :aspect performance))
    :reason (s51f / 因素 :mod (s51g / 安全))
    :mod (s51e / 也)
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52c / 成为-01
    :ARG0 (s52a / sports-facility
        :name (s52n / name :op1 "千禧" :op2 "球场")
        :ARG1-of (s52i / identity-91
            :ARG2 (s52f / 场地
                :mod (s52g / 决赛)
                :part-of (s52h / event
                    :name (s52n2 / name :op1 "欧洲" :op2 "冠军" :op3 "联赛" :op4 "决赛")
                    :temporal (s52y / date-entity :year 2017)))))
    :ARG1 (s52b / 比赛
        :mod (s52d / 足球)
        :ord (s52e / ordinal-entity :value 1)
        :place-of (s52j / 封闭-01
            :ARG1 (s52k / 顶棚)
            :cause (s52l / and
                :op1 (s52m / 音乐会)
                :op2 (s52o / 球赛 :mod (s52p / 橄榄)))
            :aspect performance))
    :cause (s52q / 事件 :mod (s52r / 此一))
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53w / 写道-01
    :ARG0 (s53p / individual-person
        :name (s53n / name :op1 "亚莉安娜")
        :mod (s53b / 本人))
    :ARG1 (s53c / and
        :op1 (s53d / 碎-01
            :ARG1 (s53x / 心 :possessor s53p)
            :mod (s53y / 都)
            :aspect performance)
        :op2 (s53f / 觉得-01
            :ARG0 s53p
            :ARG1 (s53g / 抱歉-01 :ARG0 s53p :aspect state)
            :aspect state)
        :op3 (s53j / 不知-01
            :ARG0 s53p
            :ARG1 (s53k / 说-01 :ARG0 s53p :ARG1 (s53l / umr-unknown) :aspect performance)
            :mod (s53m / 也)
            :aspect state))
    :ARG2 (s53t / cultural-artifact :name (s53n2 / name :op1 "推特"))
    :temporal (s53h / temporal-quantity
        :quant (s53q / 几)
        :unit (s53u / 小时)
        :mod (s53a / 后 :op1 (s53e / 事发-01 :ARG0 (s53i / implicit-argument) :aspect performance)))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54c / 确定-01
        :ARG0 (s54p / 公司 :mod (s54q / 唱片))
        :ARG1 (s54d / 取消-01
            :ARG0 s54p
            :ARG1 (s54e / 演出
                :mod (s54f / 场次)
                :mod (s54g / 欧洲)
                :part-of (s54h / event :name (s54n / name :op1 "危险尤物" :op2 "世界" :op3 "巡回")))
            :aspect performance)
        :temporal (s54t / 其后)
        :aspect performance)
    :op2 (s54i / 让-02
        :ARG0 s54p
        :ARG1 (s54y / individual-person :name (s54n2 / name :op1 "亚莉安娜"))
        :ARG2 (s54j / 返回-01
            :ARG0 s54y
            :ARG1 (s54k / 家
                :place (s54l / state
                    :name (s54n3 / name :op1 "佛罗里达" :op2 "州")
                    :place (s54m / country :name (s54n4 / name :op1 "美国"))))
            :purpose (s54o / 休息-01 :ARG0 s54y :aspect process)
            :mod (s54r / 先)
            :aspect performance)
        :aspect state))

# ::snt 55
# sentence level graph:
(s55b / 拍到-01
    :ARG0 (s55m / 媒体)
    :ARG2 (s55p / individual-person
        :name (s55n / name :op1 "亚莉安娜")
        :ARG0-of (s55a / 抵-01
            :ARG1 (s55s / state :name (s55n2 / name :op1 "佛州"))
            :manner (s55c / 搭乘-01 :ARG1 (s55d / 飞机 :mod (s55e / 私人)) :aspect performance)
            :temporal (s55t / date-entity :day (s55u / 翌日) :dayperiod (s55v / 下午))
            :aspect performance))
    :ARG1 (s55f / and
        :op1 (s55g / 憔悴-01 :ARG0 (s55h / 神情) :aspect state)
        :op2 (s55i / 浮肿-01 :ARG0 (s55j / 眼睛 :possessor s55p) :aspect state))
    :aspect performance)

# ::snt 56
# sentence level graph:
(s56f / 发表-01
    :ARG0 (s56p / individual-person :name (s56n / name :op1 "亚莉安娜"))
    :ARG1 (s56a / 声明-01
        :ARG0 s56p
        :ARG1 (s56b / and
            :op1 (s56c / 支付-01
                :ARG0 s56p
                :ARG1 (s56d / 费用
                    :mod (s56e / 丧葬)
                    :possessor (s56g / 粉丝
                        :quant (s56h / 所有)
                        :ARG1-of (s56i / 遇难-01 :aspect performance)))
                :aspect performance)
            :op2 (s56j / 举办-01
                :ARG0 s56p
                :ARG1 (s56k / 追思-01 :aspect performance)
                :aspect performance))
        :aspect performance)
    :temporal (s56t / temporal-quantity
        :quant 3
        :unit (s56u / 天)
        :mod (s56v / 后 :op1 (s56w / 事发-01 :ARG0 (s56x / implicit-argument) :aspect performance)))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57c / 宣布-01
    :ARG0 (s57p / 公司 :mod (s57q / 唱片))
    :ARG1 (s57a / and
        :op1 (s57d / 照常-01
            :ARG0 (s57e / 举行-01
                :ARG1 (s57f / 演唱会
                    :place (s57g / 国家 :mod (s57h / 欧洲) :mod (s57i / 部分)))
                :aspect performance)
            :aspect state)
        :op2 (s57j / 照常-01
            :ARG0 (s57k / 举行-01
                :ARG1 (s57l / 巡回
                    :place (s57m / continent :name (s57n / name :op1 "亚洲")))
                :aspect performance)
            :aspect state))
    :mod (s57o / 也)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58c / 宣布-01
    :ARG0 (s58p / individual-person :name (s58n / name :op1 "亚莉安娜"))
    :ARG1 (s58h / 重返-01
        :ARG0 s58p
        :ARG1 (s58m / city
            :name (s58n2 / name :op1 "曼彻斯特")
            :place (s58y / country :name (s58n3 / name :op1 "英国"))
            :ARG1-of (s58i / identity-91
                :ARG2 (s58f / 发生地
                    :place-of (s58g / 发生-01 :ARG1 (s58e / 事故) :aspect performance))))
        :purpose (s58j / 举行-01
            :ARG0 s58p
            :ARG1 (s58k / 演唱会
                :mod (s58l / 公益)
                :ARG1-of (s58q / identity-91
                    :ARG2 (s58r / event :name (s58n4 / name :op1 "One" :op2 "Love" :op3 "Manchester"))))
            :aspect performance)
        :aspect performance)
    :temporal (s58t / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59b / 宣布-01
        :ARG0 (s59i / implicit-argument)
        :ARG1 (s59c / 举行-01
            :ARG1 (s59d / 演唱会 :mod (s59e / 公益))
            :place (s59f / sports-facility :name (s59n / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
            :temporal (s59g / date-entity :month 6 :day 4)
            :aspect performance)
        :temporal (s59h / date-entity :month 5 :day 30)
        :aspect performance)
    :op2 (s59j / 包括-01
        :ARG0 (s59k / 艺人 :ARG0-of (s59l / 演出-00 :manner (s59m / 共同) :aspect performance))
        :ARG1 (s59o / and
            :op1 (s59p / individual-person :name (s59n2 / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
            :op2 (s59q / individual-person :name (s59n3 / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
            :op3 (s59r / social-group :name (s59n4 / name :op1 "酷玩" :op2 "乐团"))
            :op4 (s59s / individual-person :name (s59n5 / name :op1 "小" :op2 "贾斯汀"))
            :op5 (s59t / social-group :name (s59n6 / name :op1 "亚瑟小子"))
            :op6 (s59u / individual-person :name (s59n7 / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
            :op7 (s59v / individual-person :name (s59n8 / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
            :op8 (s59w / social-group :name (s59n9 / name :op1 "黑眼" :op2 "豆豆"))
            :op9 (s59x / social-group :name (s59n10 / name :op1 "接招" :op2 "合唱团")))
        :aspect state)
    :op3 (s59y / 超过-01
        :ARG0 (s59z / 资金 :ARG1-of (s59aa / 募得-01 :aspect performance))
        :ARG1 (s59ab / monetary-quantity :quant 2500000 :unit (s59ac / 美元))
        :mod (s59ad / 已)
        :aspect state))

# ::snt 60
# sentence level graph:
(s60a / 慰问-01
    :ARG0 (s60b / and
        :op1 (s60c / 领导人 :mod (s60d / 国 :quant (s60e / 多)
            :ARG0-of (s60f / 包括-01
                :ARG1 (s60g / and
                    :op1 (s60h / country :name (s60n1 / name :op1 "亚美尼亚"))
                    :op2 (s60i / country :name (s60n2 / name :op1 "澳大利亚"))
                    :op3 (s60j / country :name (s60n3 / name :op1 "亚塞拜然"))
                    :op4 (s60k / country :name (s60n4 / name :op1 "比利时"))
                    :op5 (s60l / country :name (s60n5 / name :op1 "加拿大"))
                    :op6 (s60m / country :name (s60n6 / name :op1 "中国"))
                    :op7 (s60o / country :name (s60n7 / name :op1 "法国"))
                    :op8 (s60p / country :name (s60n8 / name :op1 "德国"))
                    :op9 (s60q / country :name (s60n9 / name :op1 "希腊"))
                    :op10 (s60r / country :name (s60n10 / name :op1 "匈牙利"))
                    :op11 (s60s / country :name (s60n11 / name :op1 "印度"))
                    :op12 (s60t / country :name (s60n12 / name :op1 "伊朗"))
                    :op13 (s60u / country :name (s60n13 / name :op1 "以色列"))
                    :op14 (s60v / country :name (s60n14 / name :op1 "日本"))
                    :op15 (s60w / country :name (s60n15 / name :op1 "肯亚"))
                    :op16 (s60x / country :name (s60n16 / name :op1 "马来西亚"))
                    :op17 (s60y / country :name (s60n17 / name :op1 "荷兰"))
                    :op18 (s60z / country :name (s60n18 / name :op1 "挪威"))
                    :op19 (s60aa / country :name (s60n19 / name :op1 "巴勒斯坦"))
                    :op20 (s60ab / country :name (s60n20 / name :op1 "菲律宾"))
                    :op21 (s60ac / country :name (s60n21 / name :op1 "俄罗斯"))
                    :op22 (s60ad / country :name (s60n22 / name :op1 "新加坡"))
                    :op23 (s60ae / country :name (s60n23 / name :op1 "西班牙"))
                    :op24 (s60af / country :name (s60n24 / name :op1 "瑞典"))
                    :op25 (s60ag / country :name (s60n25 / name :op1 "美国")))
                :aspect state)))
        :op2 (s60ah / 政府 :mod s60d))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1j)
               (document-creation-time :before s2h)
               (s2h :overlap s2b)
               (s2b :overlap s2l)
               (s2t :overlap s2b)
               (s2b :before s2d)
               (s2b :before s2w)
               (document-creation-time :before s3b)
               (s3t :overlap s3b)
               (s3b :overlap s3l)
               (document-creation-time :before s4d)
               (s4d :overlap s4l)
               (s4l :before s4j)
               (s4j :before s4g)
               (s4l :overlap s4e)
               (document-creation-time :before s5x)
               (s5x :before s5d)
               (s5d :overlap s5g)
               (s5g :overlap s5z)
               (document-creation-time :overlap s6i)
               (s6i :overlap s6j)
               (s6i :overlap s6k)
               (s6k :after s6b)
               (s6u :after s6f)
               (s6f :before s6o)
               (document-creation-time :before s7c)
               (s7c :after s7d)
               (s7c :after s7i)
               (s7d :overlap s7b)
               (s7i :overlap s7b)
               (document-creation-time :before s8i)
               (s8i :overlap s8d)
               (s8i :overlap s8k)
               (document-creation-time :before s9p)
               (s9p :overlap s9g)
               (s9p :before s9s)
               (s9s :before s9j)
               (s9j :overlap s9i)
               (s9i :overlap s9w)
               (s9i :overlap s9t)
               (document-creation-time :before s10s)
               (document-creation-time :before s11d)
               (s11d :overlap s11q)
               (s11d :overlap s11r)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (s12b :before s12g)
               (s12g :before s12z)
               (s12z :overlap s12q)
               (s12q :overlap s12o)
               (document-creation-time :before s12j)
               (document-creation-time :before s13d)
               (s13d :overlap s13e)
               (s13e :overlap s13k)
               (s13e :overlap s13j)
               (s13d :overlap s13l)
               (document-creation-time :before s14j)
               (s14j :before s14b)
               (document-creation-time :before s15y)
               (s15y :overlap s15b)
               (s15b :overlap s15s)
               (s15b :before s15k)
               (s15k :before s15r)
               (s15b :before s15m)
               (s15r :overlap s15l)
               (s15m :overlap s15i)
               (document-creation-time :before s16y)
               (s16y :overlap s16j)
               (s16j :overlap s16x)
               (s16j :before s16k)
               (document-creation-time :before s17h)
               (s17h :after s17d)
               (document-creation-time :before s18c)
               (s18c :overlap s18d)
               (s18c :before s18l)
               (s18l :before s18b)
               (s18b :before s18j)
               (document-creation-time :before s19b)
               (s19b :overlap s19y)
               (document-creation-time :before s20b)
               (s20b :before s20f)
               (s20f :before s20i)
               (s20i :overlap s20k)
               (s20k :overlap s20q)
               (document-creation-time :before s21b)
               (s21b :after s21w)
               (s21b :after s21f)
               (s21b :overlap s21c)
               (s21f :overlap s21z)
               (document-creation-time :before s22t)
               (s22t :overlap s22d)
               (s22t :after s22f)
               (s22f :after s22e)
               (s22f :overlap s22c)
               (s22d :overlap s22x)
               (s22d :overlap s22m)
               (s22x :overlap s22q)
               (document-creation-time :before s23t)
               (s23t :after s23h)
               (s23h :overlap s23j)
               (s23j :overlap s23z)
               (document-creation-time :before s24t)
               (document-creation-time :before s24u)
               (s24t :overlap s24b)
               (s24u :overlap s24g)
               (s24b :overlap s24q)
               (document-creation-time :before s25h)
               (s25h :overlap s25p)
               (s25h :overlap s25j)
               (s25h :overlap s25k)
               (s25p :overlap s25x)
               (s25k :overlap s25m)
               (document-creation-time :before s26f)
               (s26f :before s26d)
               (s26d :overlap s26b)
               (s26d :overlap s26m)
               (document-creation-time :before s27h)
               (s27h :overlap s27e)
               (s27h :overlap s27r)
               (document-creation-time :before s28d)
               (s28d :overlap s28b)
               (s28b :before s28h)
               (s28h :overlap s28l)
               (s28h :overlap s28t)
               (s28t :overlap s28u)
               (s28l :overlap s28m)
               (s28g :overlap s28b)
               (document-creation-time :before s29f)
               (s29f :overlap s29y)
               (document-creation-time :before s30b)
               (s30b :overlap s30c)
               (s30c :after s30d)
               (s30d :after s30ab)
               (s30d :overlap s30ac)
               (document-creation-time :overlap s30af)
               (s30af :overlap s30ai)
               (s30ai :overlap s30aj)
               (s30aj :overlap s30ao)
               (document-creation-time :before s31y)
               (s31y :after s31x)
               (document-creation-time :before s32b)
               (s32b :overlap s32j)
               (s32b :overlap s32e)
               (s32j :overlap s32k)
               (s32q :overlap s32r)
               (document-creation-time :before s32q)
               (document-creation-time :before s33b)
               (s33b :after s33c)
               (s33c :after s33i)
               (s33i :after s33k)
               (s33k :after s33q)
               (s33b :after s33t)
               (s33t :overlap s33y)
               (s33y :overlap s33z)
               (s33b :after s33al)
               (s33al :overlap s33ar)
               (s33al :overlap s33au)
               (s33aj :overlap s33t)
               (s33ah :overlap s33t)
               (document-creation-time :before s34t)
               (s34t :overlap s34f)
               (s34f :before s34c)
               (s34c :overlap s34y)
               (s34y :overlap s34z)
               (document-creation-time :before s35c)
               (s35c :after s35l)
               (s34f :before s35c)
               (document-creation-time :before s36p)
               (s36p :overlap s36o)
               (document-creation-time :before s37z)
               (s37z :after s37e)
               (document-creation-time :before s38p)
               (s38p :overlap s38b)
               (s38p :before s38t)
               (s38t :before s38r)
               (s38b :overlap s38d)
               (document-creation-time :before s39p)
               (s39p :before s39d)
               (s39d :before s39f)
               (s39f :overlap s39i)
               (document-creation-time :before s40c)
               (s40c :before s40h)
               (document-creation-time :before s40d)
               (s40d :overlap s40h)
               (document-creation-time :before s41c)
               (s41c :before s41z)
               (s41z :overlap s41h)
               (document-creation-time :before s42c)
               (document-creation-time :before s42d)
               (s42c :before s42h)
               (s42d :overlap s42h)
               (document-creation-time :before s43c)
               (s43c :after s43d)
               (document-creation-time :before s44t)
               (s44t :after s44s)
               (document-creation-time :before s45b)
               (s45b :after s45e)
               (s45b :overlap s45c)
               (s45c :overlap s45d)
               (s45d :overlap s45f)
               (s45b :overlap s45q)
               (s45q :overlap s45u)
               (s45u :overlap s45y)
               (s45y :overlap s45z)
               (s45q :before s45af)
               (document-creation-time :before s46g)
               (s46g :after s46b)
               (s46b :overlap s46e)
               (s46b :overlap s46r)
               (s46g :overlap s46x)
               (s46x :overlap s46ad)
               (s46x :overlap s46ae)
               (document-creation-time :before s47b)
               (s47b :after s47c)
               (s47c :overlap s47d)
               (s47h :before s47d)
               (document-creation-time :before s47p)
               (s47p :after s47y)
               (s47p :overlap s47t)
               (s47t :overlap s47u)
               (s47p :overlap s47ab)
               (s47ab :overlap s47ac)
               (document-creation-time :before s48g)
               (s48g :before s48b)
               (s48b :overlap s48j)
               (s48j :overlap s48w)
               (document-creation-time :before s49j)
               (s49j :before s49b)
               (s49b :overlap s49m)
               (s49b :after s49w)
               (s49b :before s49aa)
               (s49aa :overlap s49ai)
               (s49ak :overlap s49at)
               (s49ak :overlap s49av)
               (s49av :overlap s49ax)
               (document-creation-time :before s49ak)
               (document-creation-time :before s50b)
               (s50b :before s50j)
               (s50j :before s50w)
               (s50j :overlap s50u)
               (s50w :overlap s50z)
               (document-creation-time :before s51c)
               (s51c :overlap s51p)
               (document-creation-time :before s52c)
               (s52c :overlap s52j)
               (document-creation-time :before s53e)
               (s53e :before s53w)
               (s53w :overlap s53d)
               (s53d :overlap s53f)
               (s53f :overlap s53j)
               (s53j :overlap s53k)
               (document-creation-time :before s54c)
               (s54c :overlap s54d)
               (s54c :before s54i)
               (s54i :before s54j)
               (s54j :before s54o)
               (document-creation-time :before s55a)
               (s55a :before s55b)
               (s55c :overlap s55a)
               (s55b :overlap s55g)
               (s55b :overlap s55i)
               (document-creation-time :before s56w)
               (s56w :before s56f)
               (s56f :overlap s56a)
               (s56a :overlap s56c)
               (s56a :overlap s56j)
               (document-creation-time :before s57c)
               (s57c :overlap s57d)
               (s57c :overlap s57j)
               (s57d :overlap s57e)
               (s57j :overlap s57k)
               (document-creation-time :before s58t)
               (s58t :overlap s58c)
               (s58c :before s58h)
               (s58h :before s58j)
               (s58h :overlap s58g)
               (document-creation-time :before s59h)
               (s59h :overlap s59b)
               (s59b :before s59c)
               (s59g :overlap s59c)
               (s59c :overlap s59j)
               (s59j :overlap s59l)
               (document-creation-time :overlap s59y)
               (s59y :after s59aa)
               (document-creation-time :before s60a))
    :modal ((root :modal author)
            (author :full-affirmative s1j)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2w)
            (author :full-affirmative s2b)
            (author :full-affirmative s2l)
            (author :full-affirmative s3b)
            (author :full-affirmative s3l)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4j)
            (author :full-affirmative s4g)
            (author :full-affirmative s4e)
            (author :full-affirmative s5x)
            (author :full-affirmative s5t)
            (author :full-affirmative s5d)
            (author :full-affirmative s5g)
            (author :full-affirmative s5z)
            (author :full-affirmative s6i)
            (author :full-affirmative s6j)
            (author :full-affirmative s6k)
            (author :full-affirmative s6u)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6o)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7k)
            (author :full-affirmative s8i)
            (author :full-affirmative s8d)
            (author :full-affirmative s8k)
            (author :full-affirmative s9p)
            (author :full-affirmative s9g)
            (author :full-affirmative s9s)
            (author :full-affirmative s9d)
            (author :full-affirmative s9j)
            (author :full-affirmative s9w)
            (author :full-affirmative s9i)
            (author :full-affirmative s9t)
            (author :full-negative s10s)
            (author :full-affirmative s11d)
            (author :full-affirmative s11q)
            (author :full-affirmative s11r)
            (author :full-affirmative s12b)
            (author :full-affirmative s12g)
            (author :full-affirmative s12z)
            (author :full-affirmative s12q)
            (author :full-affirmative s12o)
            (author :full-affirmative s12j)
            (author :full-affirmative s12p)
            (author :full-affirmative s13d)
            (author :full-affirmative s13e)
            (author :full-affirmative s13l)
            (author :full-negative s13k)
            (author :full-negative s13j)
            (author :full-negative s13i)
            (author :full-affirmative s14j)
            (author :full-affirmative s14b)
            (author :full-affirmative s15b)
            (author :full-affirmative s15s)
            (author :full-affirmative s15r)
            (author :full-affirmative s15k)
            (author :full-affirmative s15l)
            (author :full-affirmative s15m)
            (author :full-affirmative s15i)
            (author :full-affirmative s16j)
            (author :full-affirmative s16x)
            (author :full-affirmative s16k)
            (author :full-affirmative s17h)
            (author :full-affirmative s17d)
            (author :full-affirmative s18c)
            (author :full-affirmative s18d)
            (author :full-affirmative s18l)
            (author :full-affirmative s18b)
            (author :full-affirmative s18j)
            (author :full-affirmative s19b)
            (author :full-affirmative s19y)
            (author :full-affirmative s19z)
            (author :full-affirmative s20b)
            (author :full-affirmative s20f)
            (author :full-affirmative s20i)
            (author :full-affirmative s20q)
            (author :neutral-affirmative s20k)
            (author :full-affirmative s21b)
            (author :full-affirmative s21c)
            (author :full-affirmative s21w)
            (author :full-affirmative s21f)
            (author :full-affirmative s21z)
            (author :full-affirmative s22t)
            (author :full-affirmative s22f)
            (author :full-affirmative s22c)
            (author :neutral-affirmative s22e)
            (author :neutral-affirmative s22d)
            (author :neutral-affirmative s22x)
            (author :neutral-affirmative s22m)
            (author :full-affirmative s22q)
            (author :full-affirmative s23t)
            (author :full-affirmative s23h)
            (author :full-affirmative s23j)
            (author :full-affirmative s23z)
            (author :full-affirmative s24b)
            (author :full-affirmative s24g)
            (author :full-affirmative s24q)
            (author :full-affirmative s25h)
            (author :neutral-affirmative s25p)
            (author :neutral-affirmative s25j)
            (author :neutral-affirmative s25k)
            (author :full-affirmative s25x)
            (author :full-affirmative s25m)
            (author :full-affirmative s26f)
            (author :full-affirmative s26d)
            (author :full-affirmative s26b)
            (author :full-affirmative s26m)
            (author :full-affirmative s27h)
            (author :full-affirmative s27s)
            (author :full-affirmative s27e)
            (author :full-affirmative s27r)
            (author :full-affirmative s28d)
            (author :full-affirmative s28b)
            (author :full-affirmative s28g)
            (author :full-affirmative s28h)
            (author :full-affirmative s28j)
            (author :full-affirmative s28l)
            (author :neutral-affirmative s28m)
            (author :full-affirmative s28t)
            (author :full-affirmative s28u)
            (author :full-affirmative s29f)
            (author :neutral-affirmative s29y)
            (author :full-affirmative s30b)
            (author :full-affirmative s30c)
            (author :full-affirmative s30d)
            (author :full-affirmative s30ab)
            (author :full-affirmative s30ac)
            (author :full-affirmative s30af)
            (author :unspecified s30ai)
            (author :unspecified s30aj)
            (author :full-affirmative s30ao)
            (author :full-affirmative s30k)
            (author :full-negative s31x)
            (author :full-affirmative s31y)
            (author :full-affirmative s32b)
            (author :full-affirmative s32e)
            (author :full-affirmative s32i)
            (author :full-affirmative s32j)
            (author :full-affirmative s32k)
            (author :full-affirmative s32q)
            (author :full-affirmative s32r)
            (author :full-affirmative s33b)
            (author :full-affirmative s33c)
            (author :full-affirmative s33i)
            (author :full-affirmative s33k)
            (author :full-affirmative s33q)
            (author :full-affirmative s33t)
            (author :full-affirmative s33y)
            (author :full-affirmative s33z)
            (author :full-affirmative s33ah)
            (author :full-affirmative s33aj)
            (author :full-affirmative s33al)
            (author :full-affirmative s33ar)
            (author :full-negative s33au)
            (author :full-affirmative s34f)
            (author :full-affirmative s34c)
            (author :full-affirmative s34k)
            (author :full-affirmative s34y)
            (author :full-affirmative s34z)
            (author :full-affirmative s35c)
            (author :full-affirmative s35l)
            (author :full-affirmative s36p)
            (author :full-affirmative s36o)
            (author :full-affirmative s37z)
            (author :full-affirmative s37e)
            (author :full-affirmative s38p)
            (author :full-affirmative s38b)
            (author :full-affirmative s38d)
            (author :full-affirmative s38t)
            (author :full-affirmative s38r)
            (author :full-affirmative s39p)
            (author :full-affirmative s39d)
            (author :full-affirmative s39f)
            (author :full-affirmative s39i)
            (author :full-affirmative s40c)
            (author :full-affirmative s40h)
            (author :full-affirmative s41c)
            (author :full-affirmative s41z)
            (author :full-affirmative s41h)
            (author :full-affirmative s42c)
            (author :full-affirmative s42h)
            (author :full-affirmative s43c)
            (author :full-affirmative s43d)
            (author :full-affirmative s44t)
            (author :full-affirmative s44s)
            (author :full-affirmative s45b)
            (author :full-affirmative s45e)
            (author :full-affirmative s45c)
            (author :full-affirmative s45d)
            (author :full-affirmative s45f)
            (author :full-affirmative s45q)
            (author :full-affirmative s45u)
            (author :neutral-affirmative s45y)
            (author :neutral-affirmative s45z)
            (author :full-affirmative s45af)
            (author :full-affirmative s46b)
            (author :full-affirmative s46e)
            (author :full-affirmative s46g)
            (author :full-affirmative s46r)
            (author :full-affirmative s46x)
            (author :full-affirmative s46ad)
            (author :full-affirmative s46ae)
            (author :full-affirmative s47b)
            (author :full-affirmative s47c)
            (author :full-negative s47d)
            (author :full-affirmative s47h)
            (author :full-affirmative s47p)
            (author :full-affirmative s47t)
            (author :full-affirmative s47u)
            (author :full-affirmative s47y)
            (author :full-affirmative s47ab)
            (author :full-negative s47ac)
            (author :full-affirmative s48b)
            (author :full-affirmative s48g)
            (author :full-affirmative s48j)
            (author :full-affirmative s48w)
            (author :full-affirmative s49b)
            (author :full-affirmative s49j)
            (author :full-affirmative s49m)
            (author :full-affirmative s49w)
            (author :full-affirmative s49x)
            (author :full-negative s49aa)
            (author :full-affirmative s49aj)
            (author :full-affirmative s49ak)
            (author :full-affirmative s49at)
            (author :full-affirmative s49av)
            (author :full-affirmative s49ax)
            (author :full-affirmative s49az)
            (author :full-affirmative s50b)
            (author :full-affirmative s50j)
            (author :full-affirmative s50o)
            (author :full-affirmative s50u)
            (author :full-affirmative s50w)
            (author :full-affirmative s50y)
            (author :full-affirmative s50z)
            (author :full-affirmative s51c)
            (author :full-affirmative s51p)
            (author :full-affirmative s52c)
            (author :full-affirmative s52j)
            (author :full-affirmative s53w)
            (author :full-affirmative s53e)
            (author :full-affirmative s53d)
            (author :full-affirmative s53f)
            (author :full-affirmative s53g)
            (author :full-affirmative s53j)
            (author :neutral-affirmative s53k)
            (author :full-affirmative s54c)
            (author :full-affirmative s54d)
            (author :full-affirmative s54i)
            (s54i :unspecified s54j)
            (s54j :unspecified s54o)
            (author :full-affirmative s55b)
            (author :full-affirmative s55a)
            (author :full-affirmative s55c)
            (author :full-affirmative s55g)
            (author :full-affirmative s55i)
            (author :full-affirmative s56f)
            (author :full-affirmative s56a)
            (author :full-affirmative s56w)
            (author :neutral-affirmative s56c)
            (author :neutral-affirmative s56j)
            (author :full-affirmative s56k)
            (author :full-affirmative s56i)
            (author :full-affirmative s57c)
            (author :full-affirmative s57d)
            (author :full-affirmative s57j)
            (author :full-affirmative s57e)
            (author :full-affirmative s57k)
            (author :full-affirmative s58c)
            (author :full-affirmative s58h)
            (author :full-affirmative s58j)
            (author :full-affirmative s58g)
            (author :full-affirmative s59b)
            (author :full-affirmative s59c)
            (author :full-affirmative s59j)
            (author :full-affirmative s59l)
            (author :full-affirmative s59y)
            (author :full-affirmative s59aa)
            (author :full-affirmative s60a)
            (author :full-affirmative s60f))
    :coref ((s1g :same-entity s3g)
            (s3g :same-entity s10g)
            (s10g :same-entity s49s)
            (s49s :same-entity s53p)
            (s53p :same-entity s54y)
            (s54y :same-entity s55p)
            (s55p :same-entity s56p)
            (s56p :same-entity s58p)
            (s1y :same-entity s2y)
            (s2y :same-entity s3y)
            (s2b :same-event s3b)
            (s3b :same-event s7b)
            (s5t :same-event s6k)
            (s5e :same-entity s10e)
            (s10e :same-entity s40e)
            (s40e :same-entity s41e)
            (s8b :same-entity s11x)
            (s11x :same-entity s22p)
            (s22p :same-entity s24p)
            (s11m :same-entity s12h)
            (s12h :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s18p)
            (s18p :same-entity s19p)
            (s12s :same-entity s21s)
            (s21s :same-entity s23s)
            (s24h :same-entity s25d)
            (s1f :same-entity s28k)
            (s28k :same-entity s39g)
            (s46l :same-entity s47m)
            (s47m :same-entity s48h)
            (s48l :same-entity s49e)
            (s12w :same-entity s15q)
            (s6x :same-entity s12c)
            (s12c :same-entity s36c)
            (s37y :same-entity s36y)
            (s36y :same-entity s38h)
            (s25m :same-event s28d)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 举行-01
    :ARG0 (s1b / individual-person
        :name (s1c / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1d / identity-91
            :ARG2 (s1e / 歌手
                :place (s1f / country :name (s1g / name :op1 "美国")))))
    :ARG1 (s1h / 演唱会)
    :place (s1i / sports-facility :name (s1j / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1k / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / have-cause-91
    :ARG1 (s2b / and
        :op1 (s2c / 死亡-01
            :ARG1 (s2d / 人 :quant 23)
            :aspect performance)
        :op2 (s2e / 伤-01
            :ARG1 (s2f / 人 :quant 119)
            :aspect performance))
    :ARG2 (s2g / 爆炸-01
        :temporal (s2h / date-entity
            :timezone (s2i / 时间 :mod (s2j / 当地))
            :time (s2k / h22m33))
        :temporal (s2l / 临近-01
            :ARG0 (s2m / 演唱会)
            :ARG1 (s2n / 尾声)
            :aspect state)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / 爆炸-01
    :place (s3b / 区域 :mod (s3c / 体育场))
    :temporal (s3d / date-entity :day (s3e / 当晚) :time (s3f / h22m33))
    :temporal (s3g / 临近-01
        :ARG0 (s3h / event
            :name (s3i / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3j / individual-person :name (s3k / name :op1 "格兰德")))
        :ARG1 (s3l / 尾声)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 达-01
        :ARG0 (s4c / 观众 :mod (s4d / 现场))
        :ARG1 (s4e / 人 :quant 21000)
        :aspect state)
    :op2 (s4f / 离开-01
        :ARG0 (s4g / 人士 :quant (s4h / 大批))
        :ARG1 (s4i / 体育场)
        :temporal (s4j / 事发-01 :ARG0 (s4k / implicit-argument) :aspect performance)
        :aspect process)
    :op3 (s4l / 聚集-01
        :ARG0 s4g
        :place (s4m / 大堂)
        :purpose (s4n / 购买-01 :ARG0 s4g :ARG1 (s4o / 纪念品) :aspect performance)
        :aspect process))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 宣布-01
        :ARG0 (s5c / 警察 :place (s5d / local-region :name (s5e / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5f / 事件)
        :ARG2 (s5g / 袭击 :mod (s5h / 恐怖))
        :aspect performance)
    :op2 (s5i / 认定-02
        :ARG0 s5c
        :ARG1 (s5j / thing :refer-person 3rd :refer-number singular)
        :ARG2 (s5k / 攻击-01 :manner (s5l / 自杀-01 :aspect performance) :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / identity-91
        :ARG1 (s6c / 这)
        :ARG2 (s6d / 袭击-01
            :mod (s6e / 恐怖)
            :ARG0-of (s6f / 死伤-01
                :ARG1-of (s6g / have-degree-91 :ARG2 (s6h / 惨重) :ARG3 (s6i / 最))
                :place (s6j / country :name (s6k / name :op1 "英国"))
                :aspect state)
            :temporal (s6l / 以来
                :op1 (s6m / event :name (s6n / name :op1 "伦敦" :op2 "七七" :op3 "爆炸案")))
            :aspect performance)
        :aspect state)
    :op2 (s6o / identity-91
        :ARG1 s6c
        :ARG2 (s6p / 袭击-01
            :mod (s6q / 恐怖)
            :mod (s6r / 首起)
            :place (s6s / city :name (s6t / name :op1 "曼彻斯特"))
            :temporal (s6u / 以来
                :op1 (s6v / 策动-01
                    :ARG0 (s6w / armed-organization :name (s6x / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                    :ARG1 (s6y / 爆炸案)
                    :temporal (s6z / date-entity :year 1996)
                    :aspect performance))
            :aspect performance)
        :mod (s6a2 / 也)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / 声称-01
    :ARG0 (s7b / 警方)
    :ARG1 (s7c / and
        :op1 (s7d / 身亡-01
            :ARG0 (s7e / 人 :quant 23)
            :reason (s7f / 爆炸-01 :aspect performance)
            :aspect performance)
        :op2 (s7g / 受伤-01
            :ARG0 (s7h / 人 :quant 59 :ARG0-of (s7i / 包括-01 :ARG1 (s7j / 儿童) :aspect state))
            :mod (s7k / 另)
            :aspect performance))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 包括-01
    :ARG0 (s8b / 者 :ARG0-of (s8c / 死-01 :aspect performance))
    :ARG1 (s8d / 者 :ARG0-of (s8e / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 派遣-01
        :ARG0 (s9c / organization :name (s9d / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9e / 救护车 :quant 60 :unit (s9f / 辆))
        :ARG2 (s9g / 赶往-01 :ARG0 s9e :ARG1 (s9h / 现场) :aspect performance)
        :aspect performance)
    :op2 (s9i / 护送-01
        :ARG0 s9c
        :ARG1 (s9j / 人 :quant 59)
        :goal (s9k / 医院 :mod (s9l / 当地))
        :aspect performance)
    :op3 (s9m / 救治-01
        :ARG0 s9c
        :ARG1 (s9n / 者 :ARG1-of (s9o / 伤-01 :mod (s9p / 轻) :aspect state))
        :place (s9q / 现场)
        :aspect performance)
    :op4 (s9r / identity-91
        :ARG1 (s9s / 人 :quant 12 :ARG1-of (s9t / include-91 :ARG2 (s9u / 者 :ARG0-of (s9v / 伤-01 :aspect state))))
        :ARG2 (s9w / 儿童 :age (s9x / 以下 :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / 受伤-01
    :polarity -
    :ARG0 (s10b / individual-person
        :name (s10c / name :op1 "格兰德")
        :ARG1-of (s10d / identity-91 :ARG2 (s10e / 歌手)))
    :place (s10f / 事件)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 认定-02
        :ARG0 (s11c / 警方)
        :ARG1 (s11d / 者 :ARG0-of (s11e / 袭击-01 :aspect performance))
        :ARG2 (s11f / individual-person
            :name (s11g / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :age 22
            :ARG1-of (s11h / identity-91
                :ARG2 (s11i / 移民
                    :mod (s11j / nationality :name (s11k / name :op1 "英国"))
                    :mod (s11l / 裔 :mod (s11m / world-region :name (s11n / name :op1 "中东"))))))
        :aspect performance)
    :op2 (s11o / 引起-01
        :ARG0 s11f
        :ARG1 (s11p / 注意 :possessor (s11q / 部门 :mod (s11r / 情报)))
        :mod (s11s / 已)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 出生-01
        :ARG0 (s12c / individual-person :refer-person 3rd :refer-number singular)
        :temporal (s12d / date-entity :year 1994)
        :place (s12e / 家庭
            :quant 1 :unit (s12f / 个)
            :mod (s12g / country :name (s12h / name :op1 "利比亚"))
            :mod (s12i / 穆斯林)
            :place (s12j / 南部 :part (s12k / city :name (s12l / name :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12m / 长大-01
        :ARG0 s12c
        :place (s12n / city-district :name (s12o / name :op1 "华里区"))
        :aspect process)
    :op3 (s12p / 住在-01
        :ARG0 s12c
        :ARG1 (s12q / city-district :name (s12r / name :op1 "法尔洛菲德"))
        :aspect state)
    :op4 (s12s / 去-01
        :ARG0 (s12t / and
            :op1 (s12u / individual-person :name (s12v / name :op1 "萨尔曼"))
            :op2 (s12w / 弟兄 :possessor s12c))
        :ARG1 (s12x / religious-organization :name (s12y / name :op1 "迪玆伯里" :op2 "清真寺"))
        :purpose (s12z / 礼拜-00 :aspect habitual)
        :frequency (s12a2 / 常)
        :aspect habitual)
    :op5 (s12b2 / 指-02
        :ARG0 (s12c2 / 消息 :quant (s12d2 / 有))
        :ARG1 (s12e2 / identity-91
            :ARG1 (s12f2 / 父亲 :mod (s12g2 / 保安) :ARG3-of (s12h2 / have-rel-role-91 :ARG2 (s12i2 / person :refer-person 3rd :refer-number plural)))
            :ARG2 (s12j2 / 常客 :mod (s12k2 / 清真寺 :mod (s12l2 / 该)))
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13c / 否认-01
            :ARG0 (s13d / 者 :ARG0-of (s13e / 礼拜-00 :place (s13f / 寺) :aspect habitual))
            :ARG1 (s13g / 说法 :mod (s13h / 这一))
            :aspect performance)
        :op2 (s13i / 表示-01
            :ARG0 s13d
            :ARG1 (s13j / and
                :op1 (s13k / 知道-01
                    :polarity -
                    :ARG0 (s13l / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13m / identity-91 :ARG1 (s13n / person :refer-person 3rd :refer-number singular) :ARG2 (s13o / umr-unknown) :aspect state)
                    :aspect state)
                :op2 (s13p / 见-01
                    :polarity -
                    :ARG0 s13l
                    :ARG1 s13n
                    :mod (s13q / 都)
                    :aspect performance))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / consecutive
    :op1 (s14b / 加入-01
        :ARG0 (s14c / individual-person :name (s14d / name :op1 "阿比迪"))
        :ARG1 (s14e / 黑帮)
        :aspect performance)
    :op2 (s14f / 变成-01
        :ARG1 s14c
        :ARG2 (s14g / 分子 :mod (s14h / 激进))
        :temporal (s14i / 近年)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-00
        :ARG0 (s15c / 清真寺)
        :ARG1 (s15d / 支持-01
            :ARG0 s15c
            :ARG1 (s15e / and
                :op1 (s15f / 反-01 :ARG1 (s15g / 恐))
                :op2 (s15h / 尊严 :mod (s15i / 生命)))
            :aspect state)
        :temporal (s15j / date-entity :year 2015)
        :mod (s15k / 曾)
        :aspect performance)
    :op2 (s15l / 震惊-01
        :ARG0 (s15m / 抱怨 :possessor (s15n / individual-person :name (s15o / name :op1 "阿比迪")) :temporal (s15p / 当时))
        :ARG1 (s15q / 人 :ARG0-of (s15r / 负责-01 :aspect state))
        :aspect performance)
    :op3 (s15s / 继续-01
        :ARG0 s15n
        :ARG1 (s15t / 展现-01
            :ARG0 s15n
            :ARG1 (s15u / 面目 :mod (s15v / 仇恨))
            :aspect performance)
        :temporal (s15w / 后 :op1 (s15x / 布告-00 :aspect performance))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 就读-01
        :ARG0 (s16c / individual-person :name (s16d / name :op1 "阿比迪"))
        :place (s16e / school :name (s16f / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16g / date-entity :year 2014)
        :aspect state)
    :op2 (s16h / 学习-01
        :ARG0 s16c
        :ARG1 (s16i / 管理 :mod (s16j / 工商))
        :aspect process)
    :op3 (s16k / 开除-01
        :ARG1 s16c
        :temporal (s16l / 后)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / 回到-01
    :ARG0 (s17b / 父母 :ARG3-of (s17c / have-rel-role-91 :ARG2 (s17d / implicit-argument)))
    :ARG1 (s17e / country :name (s17f / name :op1 "利比亚"))
    :temporal (s17g / 后
        :op1 (s17h / 下台-01
            :ARG0 (s17i / individual-person :name (s17j / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 成为-01
        :ARG0 (s18c / 住处
            :possessor (s18d / individual-person :name (s18e / name :op1 "阿贝迪"))
            :place (s18f / city-district :name (s18g / name :op1 "法尔洛菲德")))
        :ARG1 (s18h / 重点 :topic (s18i / 调查-01 :ARG0 (s18j / 警察) :aspect process))
        :aspect performance)
    :op2 (s18k / 进入-01
        :ARG0 (s18l / 警察 :mod (s18m / 武装))
        :ARG1 (s18n / 房屋)
        :manner (s18o / 破-01
            :ARG0 s18l
            :ARG1 (s18p / 门)
            :instrument (s18q / 炸药 :mod (s18r / 遥控))
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 被捕-01
        :ARG0 (s19c / individual-person
            :name (s19d / name :op1 "伊斯梅尔")
            :age 23
            :ARG1-of (s19e / have-rel-role-91
                :ARG2 (s19f / individual-person :name (s19g / name :op1 "阿贝迪"))
                :ARG3 (s19h / 哥哥)))
        :place (s19i / 南部 :part (s19j / city :name (s19k / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19l / 关联-01
        :ARG0 s19c
        :ARG1 (s19m / 案 :mod (s19n / 袭击))
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 展开-01
        :ARG0 (s20c / 警方)
        :ARG1 (s20d / 行动-01
            :place (s20e / 地点 :quant 2 :unit (s20f / 个) :mod (s20g / 另外)
                :place (s20h / 南部 :part (s20i / city :name (s20j / name :op1 "曼彻斯特"))))
            :aspect performance)
        :mod (s20k / 还)
        :aspect performance)
    :op2 (s20l / 突袭-01
        :ARG0 s20c
        :ARG1 (s20m / 住址 :quant 1 :unit (s20n / 个) :place (s20o / city-district :name (s20p / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20q / 逮捕-01
        :ARG0 s20c
        :ARG1 (s20r / 人士 :quant 3 :unit (s20s / 名)
            :ARG0-of (s20t / 支援-01
                :ARG1 (s20u / 网络 :possessor (s20v / 者 :ARG0-of (s20w / 袭击-01 :aspect performance)))
                :aspect activity))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / 报-01
    :ARG0 (s21b / 人员 :quant 1 :unit (s21c / 位)
        :ARG0-of (s21d / 工作-01 :place (s21e / 社区 :mod (s21f / 穆斯林)) :aspect habitual))
    :ARG1 (s21g / 称-02
        :ARG1 (s21h / and
            :op1 (s21i / 警告-01
                :ARG0 (s21j / person :refer-person 3rd :refer-number plural)
                :ARG1 (s21k / 人 :refer-number plural :place (s21l / country :name (s21m / name :op1 "英国")))
                :temporal (s21n / 前 :op1 (s21o / temporal-quantity :quant 5 :unit (s21p / 年)))
                :mod (s21q / 曾)
                :aspect performance)
            :op2 (s21r / 发表-01
                :ARG0 (s21s / individual-person :name (s21t / name :op1 "萨尔曼"))
                :ARG1 (s21u / 言论 :topic (s21v / 声援-01 :ARG1 (s21w / 分子 :mod (s21x / 恐怖)) :aspect activity))
                :mod (s21y / 曾)
                :aspect performance))
        :aspect state)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / 试图-01
    :ARG0 (s22b / 机关 :mod (s22c / 情报))
    :ARG1 (s22d / 确定-01
        :ARG0 s22b
        :ARG1 (s22e / or
            :op1 (s22f / 行事-01 :ARG0 (s22g / 者 :ARG0-of (s22h / 袭击-01 :aspect performance)) :manner (s22i / 单独) :aspect performance)
            :op2 (s22j / identity-91 :ARG1 s22g :ARG2 (s22k / 成员 :part-of (s22l / 网络 :mod (s22m / 恐怖主义))) :aspect state))
        :aspect performance)
    :temporal (s22n / 后
        :op1 (s22o / 浮现-01
            :ARG1 (s22p / 情报
                :ARG1-of (s22q / 声称-01
                    :ARG1 (s22r / 回到-01
                        :ARG0 (s22s / person :refer-person 3rd :refer-number singular)
                        :ARG1 (s22t / country :name (s22u / name :op1 "叙利亚"))
                        :temporal (s22v / 最近)
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect process)

# ::snt 23
# sentence level graph:
(s23a / 告诉-01
    :ARG0 (s23b / individual-person
        :name (s23c / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23d / have-org-role-91
            :ARG2 (s23e / government-organization :name (s23f / name :op1 "法国" :op2 "内政" :op3 "部"))
            :ARG3 (s23g / 部长)))
    :ARG2 (s23h / 电视台 :place (s23i / country :name (s23j / name :op1 "法国")))
    :ARG1 (s23k / and
        :op1 (s23l / 回来-01
            :ARG0 (s23m / individual-person :name (s23n / name :op1 "萨尔曼"))
            :source (s23o / country :name (s23p / name :op1 "叙利亚"))
            :aspect performance)
        :op2 (s23q / 有-03
            :ARG0 s23m
            :ARG1 (s23r / 联系
                :ARG1-of (s23s / 证实-01 :aspect state)
                :topic (s23t / country :name (s23u / name :op1 "伊斯兰国")))
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 逮捕-01
        :ARG0 (s24c / 当局 :place (s24d / country :name (s24e / name :op1 "叙利亚")))
        :ARG1 (s24f / 父亲 :ARG3-of (s24g / have-rel-role-91 :ARG2 (s24h / 者 :ARG0-of (s24i / 袭击-01 :aspect performance))))
        :temporal (s24j / date-entity :month 5 :day 23)
        :aspect performance)
    :op2 (s24k / 逮捕-01
        :ARG0 s24c
        :ARG1 (s24l / 弟弟 :possessor s24h)
        :temporal (s24m / date-entity :month 5 :day 24)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 怀疑-01
        :ARG1 (s25c / 策划-01
            :ARG0 (s25d / 弟弟)
            :ARG1 (s25e / 袭击-01 :aspect performance)
            :place (s25f / country :name (s25g / name :op1 "叙利亚"))
            :aspect activity)
        :aspect state)
    :op2 (s25h / 接触-00
        :ARG0 s25d
        :ARG1 (s25i / individual-person :name (s25j / name :op1 "萨尔曼"))
        :frequency (s25k / 频繁)
        :aspect habitual)
    :op3 (s25l / 熟知-01
        :ARG0 s25d
        :ARG1 (s25m / 计划 :topic (s25n / 爆炸案 :place (s25o / sports-facility :name (s25p / name :op1 "曼彻斯特" :op2 "竞技场"))))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / 显示-01
    :ARG0 (s26b / 图片
        :topic (s26c / 残片 :part-of (s26d / 装置 :mod (s26e / 简易) :mod (s26f / 爆炸)))
        :ARG1-of (s26g / 发表-01 :ARG0 (s26h / newspaper :name (s26i / name :op1 "纽约时报")) :aspect performance))
    :ARG1 (s26j / and
        :op1 (s26k / 藏-01
            :ARG1 (s26l / 炸药 :part-of (s26m / 炸弹))
            :place (s26n / 中 :op1 (s26o / 容器 :mod (s26p / 轻量级) :mod (s26q / 金属)))
            :aspect state)
        :op2 (s26r / 藏-01
            :ARG1 s26l
            :place (s26s / 中 :op1 (s26t / or
                :op1 (s26u / 夹克衫 :mod (s26v / 黑色))
                :op2 (s26w / 背包 :mod (s26x / 蓝色))))
            :aspect state))
    :aspect state)

# ::snt 27
# sentence level graph:
(s27a / have-location-91
    :ARG1 (s27b / 者 :ARG1-of (s27c / 受害-01 :aspect state) :quant (s27d / 大多数))
    :ARG2 (s27e / 周围 :op1 (s27f / 者 :ARG0-of (s27g / 袭击-01 :aspect performance)))
    :temporal (s27h / 事发-01 :ARG0 (s27i / implicit-argument) :aspect performance)
    :mod (s27j / 就)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 掀翻-00
        :ARG0 (s28c / 冲击力 :mod (s28d / 爆炸))
        :ARG1 (s28e / 身躯 :possessor (s28f / 者 :ARG0-of (s28g / 袭击-01 :aspect performance)))
        :aspect performance)
    :op2 (s28h / 穿透-00
        :ARG0 s28e
        :ARG1 (s28i / 大门 :ARG0-of (s28j / 进入-01 :ARG1 (s28k / 竞技场) :aspect performance))
        :aspect performance)
    :op3 (s28l / 暗示-01
        :ARG0 s28h
        :ARG1 (s28m / 藏-01
            :ARG1 (s28n / 装置 :mod (s28o / 爆炸))
            :place (s28p / 中 :op1 (s28q / 背包))
            :aspect state)
        :aspect performance)
    :op4 (s28r / 推-01
        :ARG0 s28c
        :ARG1 (s28s / person :refer-person 3rd :refer-number singular)
        :direction (s28t / 前)
        :temporal (s28u / 爆炸-01 :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / 发现-01
    :ARG1 (s29b / 装置 :mod (s29c / 小型)
        :ARG1-of (s29d / 疑似-01 :ARG2 (s29e / 引爆器 :mod (s29f / 手动)) :aspect state))
    :mod (s29g / 也)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 表示-01
        :ARG0 (s30c / individual-person
            :name (s30d / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30e / have-org-role-91 :ARG3 (s30f / 大臣 :mod (s30g / 内政))))
        :ARG1 (s30h / 愤怒-01
            :ARG0 (s30i / person :refer-person 3rd :refer-number singular)
            :ARG1 (s30j / 泄露-01
                :ARG1 (s30k / and
                    :op1 (s30l / 名字 :possessor (s30m / individual-person :name (s30n / name :op1 "阿贝迪")))
                    :op2 (s30o / 信息 :mod (s30p / 绝密)
                        :ARG1-of (s30q / 交给-01
                            :ARG2 (s30r / 部门 :mod (s30s / 情报)
                                :place (s30t / and
                                    :op1 (s30u / country :name (s30v / name :op1 "美国"))
                                    :op2 (s30w / country :name (s30x / name :op1 "法国")))))))
                :place (s30y / 媒体 :mod (s30z / 新闻))
                :temporal (s30a2 / 内 :op1 (s30b2 / temporal-quantity :quant (s30c2 / 数) :unit (s30d2 / 小时)))
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op2 (s30e2 / 妨碍-01
        :ARG0 (s30f2 / 这)
        :ARG1 (s30g2 / 工作 :mod (s30h2 / 调查))
        :aspect performance)
    :op3 (s30i2 / 需要-02
        :ARG0 (s30j2 / 人员 :mod (s30k2 / 调查))
        :ARG2 (s30l2 / 避免-01
            :ARG0 s30j2
            :ARG1 (s30m2 / 引起-01
                :ARG0 s30j2
                :ARG1 (s30n2 / 警觉 :possessor (s30o2 / 共犯 :ARG3-of (s30p2 / have-rel-role-91 :ARG2 (s30q2 / 者 :ARG0-of (s30r2 / 袭击-01 :aspect performance)))))
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / 要求-02
    :ARG0 (s31b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31c / 方 :mod (s31d / country :name (s31e / name :op1 "美国")))
    :ARG2 (s31f / 继续-01
        :polarity -
        :ARG1 (s31g / 泄露-01 :ARG0 s31c :ARG1 (s31h / 信息) :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 认为-02
        :ARG1 (s32c / 不利-01
            :ARG0 (s32d / 行为 :mod (s32e / 背叛) :mod (s32f / 这种)
                :possessor (s32g / 官员 :ARG0-of (s32h / 我行我素-01 :aspect habitual) :part-of (s32i / 机构 :mod (s32j / 情报))))
            :ARG1 (s32k / 取得-01 :ARG1 (s32l / 成功) :ARG0 (s32m / 行动 :mod (s32n / 国际) :mod (s32o / 调查)))
            :degree (s32p / 极其)
            :aspect state)
        :aspect state)
    :op2 (s32q / 表明-01
        :ARG0 s32d
        :ARG1 (s32r / 扩大-01
            :ARG1 (s32s / 漏洞 :mod (s32t / 安全)
                :part-of (s32u / 行动
                    :possessor (s32v / and
                        :op1 (s32w / country :name (s32x / name :op1 "美国"))
                        :op2 (s32y / country :name (s32z / name :op1 "法国")))))
            :mod (s32a2 / 正)
            :manner (s32b2 / 不断)
            :aspect process)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / 报道-01
    :ARG0 (s33b / company :name (s33c / name :op1 "BBC"))
    :ARG1 (s33d / and
        :op1 (s33e / 表示-01
            :ARG0 (s33f / and
                :op1 (s33g / government-organization :name (s33h / name :op1 "政府") :mod (s33i / country :name (s33j / name :op1 "英国")))
                :op2 (s33k / 警察))
            :ARG1 (s33l / 愤怒-01 :ARG0 s33f :aspect state)
            :temporal (s33m / 后
                :op1 (s33n / 展示-01
                    :ARG0 (s33o / newspaper :place (s33p / country :name (s33q / name :op1 "美国")))
                    :ARG1 (s33r / 照片 :topic (s33s / 现场 :part-of (s33t / 爆炸案 :place (s33u / city :name (s33v / name :op1 "曼彻斯特")))))
                    :manner (s33w / 明显)
                    :aspect performance))
            :aspect performance)
        :op2 (s33x / 表示-01
            :ARG0 (s33y / 主任 :mod (s33z / 警察 :mod (s33a2 / 反恐)))
            :ARG1 (s33b2 / 摧毁-01
                :ARG0 (s33c2 / 泄露-01 :aspect performance)
                :ARG1 (s33d2 / and
                    :op1 (s33e2 / 行动 :mod (s33f2 / 调查) :possessor (s33g2 / person :refer-person 3rd :refer-number plural))
                    :op2 (s33h2 / 自信 :possessor (s33i2 / 者 :ARG0-of (s33j2 / 目击-01 :aspect performance) :mod (s33k2 / 受害者))))
                :manner (s33l2 / 无形)
                :aspect performance)
            :aspect performance)
        :op3 (s33m2 / 道-01
            :mod (s33n2 / 补充-01)
            :ARG0 (s33o2 / 人士 :mod (s33p2 / 消息) :part-of (s33q2 / government-organization :name (s33r2 / name :op1 "白厅")))
            :ARG1 (s33s2 / and
                :op1 (s33t2 / 愤怒-01 :ARG0 (s33u2 / person :refer-person 1st :refer-number plural) :degree (s33v2 / 深) :aspect state)
                :op2 (s33w2 / 接受-01 :polarity - :ARG1 (s33x2 / 行为 :mod (s33y2 / 这种)) :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 发现-01
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品 :ARG0-of (s34e / 可疑-01 :aspect state))
        :place (s34f / park :name (s34g / name :op1 "座堂" :op2 "花园"))
        :temporal (s34h / date-entity :day (s34i / 第二天) :time (s34j / h13m32))
        :aspect performance)
    :op2 (s34k / 出动-01
        :ARG0 s34c
        :ARG1 (s34l / 小组 :mod (s34m / 控制-01 :ARG1 (s34n / 爆炸) :aspect state))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 确认-02
    :ARG1 (s35b / 物品)
    :ARG2 (s35c / 衣物 :ARG1-of (s35d / 遗留-01 :place (s35e / 现场) :aspect performance))
    :temporal (s35f / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / 提供-01
    :ARG0 (s36b / and
        :op1 (s36c / 居民 :mod (s36d / city :name (s36e / name :op1 "曼彻斯特")))
        :op2 (s36f / 公司 :mod (s36g / 出租车)))
    :ARG1 (s36h / and
        :op1 (s36i / 交通 :mod (s36j / 免费))
        :op2 (s36k / 住宿 :mod (s36l / 免费)))
    :ARG2 (s36m / 民众 :ARG1-of (s36n / 滞留-01 :place (s36o / 演唱会) :aspect state))
    :medium (s36p / cultural-artifact :name (s36q / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 走散-00
    :ARG0 (s37b / and
        :op1 (s37c / 父母 :quant (s37d / 许多))
        :op2 (s37e / 孩子))
    :place (s37f / 演唱会)
    :temporal (s37g / 后 :op1 (s37h / 事发-01 :ARG0 (s37i / implicit-argument) :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / consecutive
    :op1 (s38b / 提供-01
        :ARG0 (s38c / 酒店 :quant 1 :unit (s38d / 家) :mod (s38e / 附近))
        :ARG1 (s38f / 庇护-01 :aspect state)
        :ARG2 (s38g / 儿童 :ARG1-of (s38h / 走失-00 :aspect performance))
        :aspect performance)
    :op2 (s38i / 带到-01
        :ARG0 (s38j / 警方)
        :ARG1 (s38k / 父母 :refer-number plural)
        :ARG2 s38c
        :purpose (s38l / 认领-00 :ARG0 s38k :ARG1 (s38m / 小孩) :aspect performance)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / consecutive
    :op1 (s39b / 暂停-01
        :ARG0 (s39c / station :name (s39d / name :op1 "曼彻斯特" :op2 "维多利亚站")
            :ARG0-of (s39e / 地处-01 :ARG1 (s39f / 下方 :op1 (s39g / 竞技场)) :aspect state)
            :mod (s39h / 部分))
        :ARG1 (s39i / 服务)
        :aspect performance)
    :op2 (s39j / 疏散-01 :ARG1 (s39k / 乘客) :aspect performance)
    :op3 (s39l / 继续-01
        :ARG1 (s39m / 关闭-01 :ARG1 (s39n / 车站) :aspect state)
        :temporal (s39o / 第二天)
        :aspect state))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 称-01
        :ARG0 (s40c / individual-person
            :name (s40d / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40e / have-org-role-91 :ARG3 (s40f / 首相)))
        :ARG1 (s40g / 事件)
        :ARG2 (s40h / 袭击 :mod (s40i / 恐怖) :mod (s40j / 骇人听闻))
        :aspect performance)
    :op2 (s40k / 主持-01
        :ARG0 s40c
        :ARG1 (s40l / 委员会 :mod (s40m / 民事) :mod (s40n / 紧急) :mod (s40o / 情况))
        :temporal (s40p / 第二天 :temporal (s40q / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 称-01
        :ARG0 (s41c / individual-person :name (s41d / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41e / 事件)
        :ARG2 (s41f / 行为 :mod (s41g / 邪恶))
        :aspect performance)
    :op2 (s41h / 致敬-01
        :ARG0 s41c
        :ARG1 (s41i / and
            :op1 (s41j / 居民 :mod (s41k / 当地))
            :op2 (s41l / 企业))
        :ARG0-of? (s41m / 帮助-01 :ARG1 (s41n / 受害者))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01
    :ARG0 (s42b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01
        :ARG0 s42b
        :ARG1 (s42d / 仪式 :mod (s42e / 守夜))
        :place (s42f / park :name (s42g / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42h / 晚上 :temporal (s42i / 第二天))
        :aspect performance)
    :temporal (s42j / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / 宣布-01
    :ARG0 (s43b / 党派 :mod (s43c / 各大))
    :ARG1 (s43d / 暂停-01
        :ARG0 s43b
        :ARG1 (s43e / 活动 :mod (s43f / 竞选) :topic (s43g / 大选 :place (s43h / country :name (s43i / name :op1 "英国")) :temporal (s43j / date-entity :year 2017)))
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 表达-01
    :ARG0 (s44b / individual-person
        :name (s44c / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44d / have-org-role-91 :ARG3 (s44e / 女王)))
    :ARG1 (s44f / 同情-01 :ARG0 s44b :manner (s44g / 深切 :degree intensifier) :aspect state)
    :recipient (s44h / 人们 :refer-number plural
        :ARG1-of (s44i / 影响-01 :ARG0 (s44j / 事件 :mod (s44k / 这起) :mod (s44l / 可怕)) :aspect performance))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45c / 作家 :mod (s45d / 政治) :mod (s45e / 专栏))
        :ARG1 (s45f / 推特)
        :temporal (s45g / 后 :op1 (s45h / 事发-01 :ARG0 (s45i / implicit-argument) :aspect performance))
        :aspect performance)
    :op2 (s45j / 称-01
        :ARG0 s45c
        :ARG1 (s45k / 需要-02
            :ARG0 (s45l / implicit-argument)
            :ARG2 (s45m / 寻找-01 :ARG1 (s45n / 方案 :mod (s45o / 最终) :mod (s45p / 解决)) :aspect performance)
            :aspect state)
        :aspect performance)
    :op3 (s45q / 认为-02
        :ARG0 (s45r / 人 :quant (s45s / 部分))
        :ARG1 (s45t / 有-03
            :ARG0 (s45u / 推特 :possessor s45c)
            :ARG1 (s45v / 嫌疑
                :topic (s45w / 煽动-01
                    :ARG2 (s45x / 发动-01
                        :ARG1 (s45y / 清洗 :mod (s45z / 种族))
                        :ARG2 (s45a2 / 群体 :mod (s45b2 / 穆斯林) :place (s45c2 / country :name (s45d2 / name :op1 "英国")))
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :aspect state)
    :op4 (s45e2 / 惹来-01
        :ARG0 s45u
        :ARG1 (s45f2 / 非议-01 :aspect performance)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 举办-01
        :ARG0 (s46c / international-organization :name (s46d / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46e / 仪式 :mod (s46f / 默哀-01 :aspect performance))
        :temporal (s46g / 前
            :op1 (s46h / 开赛-01
                :ARG0 (s46i / 决赛 :mod (s46j / game :name (s46k / name :op1 "欧霸杯"))
                    :temporal (s46l / date-entity :year 2017)
                    :place (s46m / country :name (s46n / name :op1 "瑞典")))
                :aspect performance))
        :aspect performance)
    :op2 (s46o / 加强-01
        :ARG0 s46c
        :ARG1 (s46p / 措施 :mod (s46q / 防护) :mod (s46r / 安全))
        :place (s46s / 周边 :op1 (s46t / 球场))
        :aspect performance)
    :op3 (s46u / 系上-01
        :ARG0 (s46v / 球员 :mod (s46w / 两队))
        :ARG1 (s46x / 丝带 :mod (s46y / 黑))
        :manner (s46z / 不约而同)
        :temporal (s46a2 / 比赛)
        :purpose (s46b2 / 表达-01
            :ARG0 s46v
            :ARG1 (s46c2 / 哀悼-01 :ARG1 (s46d2 / 者 :ARG1-of (s46e2 / 罹难-01 :aspect performance)) :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47c / 曼联)
        :ARG1 (s47d / have-condition-91
            :ARG1 (s47e / 举办-01
                :polarity -
                :ARG0 s47c
                :ARG1 (s47f / 仪式 :mod (s47g / 游行) :mod (s47h / 庆祝))
                :aspect performance)
            :ARG2 (s47i / 夺冠-01 :ARG0 s47c :manner (s47j / 顺利) :aspect performance))
        :mod (s47k / 也)
        :temporal (s47l / 之前)
        :aspect performance)
    :op2 (s47m / 决议-01
        :ARG0 (s47n / 乐团 :mod (s47o / 当地) :place (s47p / country :name (s47q / name :op1 "瑞典")))
        :ARG1 (s47r / 取消-01
            :ARG0 s47n
            :ARG1 (s47s / 出席-01 :ARG0 s47n :ARG1 (s47t / 演出 :mod (s47u / 开幕)) :aspect performance)
            :aspect performance)
        :temporal (s47v / 后 :op1 (s47w / 获知-01 :ARG0 s47n :ARG1 (s47x / 事件 :mod (s47y / 爆炸)) :aspect performance))
        :aspect performance)
    :op3 (s47z / 表示-01
        :ARG0 s47n
        :ARG1 (s47a2 / identity-91
            :polarity -
            :ARG1 (s47b2 / 这)
            :ARG2 (s47c2 / 时机 :topic (s47d2 / 演出)))
        :medium (s47e2 / 声明)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献给-01
        :ARG0 (s48c / 球会)
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / city :name (s48f / name :op1 "曼彻斯特市"))
        :temporal (s48g / 后 :op1 (s48h / 夺冠-01 :ARG0 (s48i / 曼联) :place (s48j / game :name (s48k / name :op1 "欧霸杯")) :aspect performance))
        :aspect performance)
    :op2 (s48l / 捐出-01
        :ARG0 (s48m / sports-organization :name (s48n / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部") :mod (s48o / 同城) :mod (s48p / 劲旅))
        :ARG1 (s48q / monetary-quantity :quant 1000000 :unit (s48r / 英镑))
        :purpose (s48s / 作为-02 :ARG1 s48q :ARG2 (s48t / 基金 :mod (s48u / 救助)))
        :manner (s48v / 联手-01 :ARG0 s48m :ARG1 s48c)
        :mod (s48w / 亦)
        :aspect performance)
    :op4 (s48x / 成为-01
        :ARG0 (s48y / and
            :op1 (s48z / 关键字 :ARG1-of (s48a2 / identity-91 :ARG2 (s48b2 / string-entity :value "ACITYUNITED")))
            :op2 (s48c2 / 作品 :mod (s48d2 / 图文) :mod (s48e2 / 相关) :mod (s48f2 / 衍伸)))
        :ARG1 (s48g2 / 话题 :mod (s48h2 / 大))
        :place (s48i2 / 网络 :mod (s48j2 / 社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / have-cause-91
    :ARG1 (s49b / 震惊-01
        :ARG0 (s49c / individual-person
            :name (s49d / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")
            :ARG1-of (s49e / have-org-role-91 :ARG2 (s49f / sports-organization :name (s49g / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部")) :ARG3 (s49h / 总教练)))
        :temporal (s49i / 后 :op1 (s49j / 听闻-01 :ARG0 s49c :ARG1 (s49k / 事件 :mod (s49l / 爆炸案)) :aspect performance))
        :degree (s49m / 相当)
        :aspect state)
    :ARG2 (s49n / 参与-01
        :ARG0 (s49o / 妻儿 :ARG1-of (s49p / have-rel-role-91 :ARG2 s49c))
        :ARG1 (s49q / 演唱会 :possessor (s49r / individual-person :name (s49s / name :op1 "亚莉安娜")) :temporal (s49t / 当晚))
        :mod (s49u / 正好)
        :mod (s49v / 也)
        :aspect performance)
    :aspect state)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 取消-01
        :ARG0 (s50c / sports-organization :name (s50d / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部")
            :ARG1-of (s50e / include-91 :ARG2 (s50f / 球队 :mod (s50g / 决赛))))
        :ARG1 (s50h / 活动 :mod (s50i / 庆祝) :mod (s50j / 游街) :mod (s50k / 夺冠) :ARG1-of (s50l / 预定-01 :mod (s50m / 原本) :aspect state))
        :temporal (s50n / 前夕 :op1 (s50o / 开赛-01 :ARG0 (s50p / 总决赛 :mod (s50q / game :name (s50r / name :op1 "英格兰" :op2 "足总杯"))) :aspect performance))
        :cause (s50s / 突发事件 :mod (s50t / 此一))
        :aspect performance)
    :op2 (s50u / 投入-01
        :ARG0 s50c
        :ARG1 (s50v / 资源 :ARG1-of (s50w / 预定-01 :purpose (s50x / 庆祝-01 :aspect performance) :aspect state))
        :ARG2 (s50y / 行列 :mod (s50z / and :op1 (s50a2 / 救助) :op2 (s50b2 / 赈灾)))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 取消-01
    :ARG0 (s51b / sports-organization :name (s51c / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部")
        :ARG1-of (s51d / include-91 :ARG2 (s51e / 队伍 :mod (s51f / 决赛) :mod (s51g / 另一))))
    :ARG1 (s51h / 活动 :mod (s51i / 直播)
        :ARG1-of (s51j / 订-01 :mod (s51k / 原)
            :ARG2 (s51l / 举办-01 :place (s51m / sports-facility :name (s51n / name :op1 "酋长" :op2 "球场")) :aspect performance)
            :aspect state))
    :reason (s51o / 因素 :mod (s51p / 安全))
    :mod (s51q / 也)
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / 成为-01
    :ARG0 (s52b / 场地 :mod (s52c / 决赛)
        :topic (s52d / game :name (s52e / name :op1 "欧洲" :op2 "冠军" :op3 "联赛" :op4 "决赛") :temporal (s52f / date-entity :year 2017))
        :ARG1-of (s52g / identity-91 :ARG2 (s52h / sports-facility :name (s52i / name :op1 "千禧" :op2 "球场"))))
    :ARG1 (s52j / 足球比赛
        :mod (s52k / 首个)
        :ARG1-of (s52l / 封闭-01
            :ARG1 (s52m / 顶棚)
            :polarity -
            :reason (s52n / and :op1 (s52o / 音乐会) :op2 (s52p / 球赛 :mod (s52q / 橄榄)))
            :aspect performance))
    :cause (s52r / 事件 :mod (s52s / 此一))
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53a / 写道-01
    :ARG0 (s53b / individual-person :name (s53c / name :op1 "亚莉安娜") :mod (s53d / 本人))
    :ARG1 (s53e / and
        :op1 (s53f / 碎-01 :ARG1 (s53g / 心) :mod (s53h / 都) :aspect performance)
        :op2 (s53i / 觉得-01 :ARG0 s53b :ARG1 (s53j / 抱歉) :manner (s53k / 打从心底) :aspect state)
        :op3 (s53l / 知-01 :polarity - :ARG0 s53b :ARG1 (s53m / 说-01 :ARG0 s53b :ARG1 (s53n / umr-unknown)) :mod (s53o / 也) :aspect state))
    :ARG2 (s53p / cultural-artifact :name (s53q / name :op1 "推特"))
    :temporal (s53r / 后
        :op1 (s53s / temporal-quantity :quant (s53t / 几) :unit (s53u / 小时))
        :op2 (s53v / 事发-01 :ARG0 (s53w / implicit-argument) :aspect performance))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 确定-01
        :ARG0 (s54c / 公司 :mod (s54d / 唱片))
        :ARG1 (s54e / 取消-01
            :ARG0 s54c
            :ARG1 (s54f / 演出 :mod (s54g / 场次) :mod (s54h / 欧洲) :part-of (s54i / event :name (s54j / name :op1 "危险" :op2 "尤物" :op3 "世界" :op4 "巡回")))
            :aspect performance)
        :temporal (s54k / 其后)
        :aspect performance)
    :op2 (s54l / 让-02
        :ARG0 s54c
        :ARG1 (s54m / individual-person :name (s54n / name :op1 "亚莉安娜"))
        :ARG2 (s54o / 返回-01
            :ARG0 s54m
            :ARG1 (s54p / 家 :place (s54q / state :name (s54r / name :op1 "佛罗里达" :op2 "州") :place (s54s / country :name (s54t / name :op1 "美国"))))
            :purpose (s54u / 休息-01 :ARG0 s54m :aspect activity)
            :temporal (s54v / 先)
            :aspect performance)
        :aspect state))

# ::snt 55
# sentence level graph:
(s55a / 拍到-01
    :ARG0 (s55b / 媒体)
    :ARG2 (s55c / individual-person
        :name (s55d / name :op1 "亚莉安娜")
        :ARG0-of (s55e / 抵-01
            :ARG1 (s55f / state :name (s55g / name :op1 "佛州"))
            :manner (s55h / 搭乘-01 :ARG1 (s55i / 飞机 :mod (s55j / 私人)) :aspect performance)
            :temporal (s55k / 下午 :temporal (s55l / 翌日))
            :aspect performance))
    :ARG1 (s55m / and
        :op1 (s55n / 憔悴-01 :ARG0 (s55o / 神情) :aspect state)
        :op2 (s55p / 浮肿-01 :ARG0 (s55q / 眼睛) :aspect state))
    :aspect performance)

# ::snt 56
# sentence level graph:
(s56a / 发表-01
    :ARG0 (s56b / individual-person :name (s56c / name :op1 "亚莉安娜"))
    :ARG1 (s56d / 声明
        :topic (s56e / 愿意-01
            :ARG0 s56b
            :ARG1 (s56f / and
                :op1 (s56g / 支付-01
                    :ARG0 s56b
                    :ARG1 (s56h / 费用 :mod (s56i / 丧葬))
                    :ARG2 (s56j / 粉丝 :mod (s56k / 所有) :ARG1-of (s56l / 遇难-01 :aspect performance)))
                :op2 (s56m / 举办-01 :ARG0 s56b :ARG1 (s56n / 追思-01 :aspect performance) :aspect performance))
            :aspect state))
    :temporal (s56o / 后 :op1 (s56p / 事发-01 :ARG0 (s56q / implicit-argument) :aspect performance)
        :quant 3 :unit (s56r / 天))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57a / 宣布-01
    :ARG0 (s57b / 公司 :mod (s57c / 唱片))
    :ARG1 (s57d / 照常-01
        :ARG0 (s57e / and
            :op1 (s57f / 演唱会 :place (s57g / 国家 :mod (s57h / 欧洲) :mod (s57i / 部分)))
            :op2 (s57j / 巡回 :place (s57k / continent :name (s57l / name :op1 "亚洲"))))
        :aspect state)
    :mod (s57m / 也)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01
    :ARG0 (s58b / individual-person :name (s58c / name :op1 "亚莉安娜"))
    :ARG1 (s58d / 重返-01
        :ARG0 s58b
        :ARG1 (s58e / 发生地 :mod (s58f / 事故) :ARG1-of (s58g / identity-91 :ARG2 (s58h / city :name (s58i / name :op1 "英国" :op2 "曼彻斯特"))))
        :purpose (s58j / 举行-01
            :ARG0 s58b
            :ARG1 (s58k / 演唱会 :mod (s58l / 公益) :name (s58m / name :op1 "One" :op2 "Love" :op3 "Manchester"))
            :aspect performance)
        :aspect performance)
    :temporal (s58n / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / 宣布-01
    :ARG0 (s59b / implicit-argument)
    :ARG1 (s59c / 举行-01
        :ARG1 (s59d / 演唱会 :mod (s59e / 公益))
        :place (s59f / sports-facility :name (s59g / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
        :temporal (s59h / date-entity :month 6 :day 4)
        :aspect performance)
    :temporal (s59i / date-entity :month 5 :day 30)
    :aspect performance)

# ::snt 60
# sentence level graph:
(s60a / 表达-01
    :ARG0 (s60b / and
        :op1 (s60c / 领导人 :mod (s60d / 国 :quant (s60e / 多)))
        :op2 (s60f / government-organization :name (s60g / name :op1 "政府")))
    :ARG1 (s60h / 慰问-01 :aspect performance)
    :ARG0-of? (s60i / 包括-01
        :ARG1 (s60j / and
            :op1 (s60k / country :name (s60l / name :op1 "亚美尼亚"))
            :op2 (s60m / country :name (s60n / name :op1 "澳大利亚"))
            :op3 (s60o / country :name (s60p / name :op1 "亚塞拜然"))
            :op4 (s60q / country :name (s60r / name :op1 "比利时"))
            :op5 (s60s / country :name (s60t / name :op1 "加拿大"))
            :op6 (s60u / country :name (s60v / name :op1 "中国"))
            :op7 (s60w / country :name (s60x / name :op1 "法国"))
            :op8 (s60y / country :name (s60z / name :op1 "德国"))
            :op9 (s60a2 / country :name (s60b2 / name :op1 "希腊"))
            :op10 (s60c2 / country :name (s60d2 / name :op1 "匈牙利")))
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (document-creation-time :before s2a)
               (s1a :overlap s2g)
               (s2g :contained s2c)
               (document-creation-time :before s3a)
               (s3a :overlap s2g)
               (document-creation-time :before s4a)
               (document-creation-time :before s5a)
               (document-creation-time :before s6a)
               (document-creation-time :before s7a)
               (document-creation-time :before s8a)
               (document-creation-time :before s9a)
               (document-creation-time :before s10a)
               (document-creation-time :before s11a)
               (document-creation-time :before s12a)
               (document-creation-time :before s13a)
               (document-creation-time :before s14a)
               (document-creation-time :before s15a)
               (document-creation-time :before s16a)
               (document-creation-time :before s17a)
               (document-creation-time :before s18a)
               (document-creation-time :before s19a)
               (document-creation-time :before s20a)
               (document-creation-time :before s21a)
               (document-creation-time :before s22a)
               (document-creation-time :before s23a)
               (document-creation-time :before s24a)
               (document-creation-time :before s25a)
               (document-creation-time :before s26a)
               (document-creation-time :before s27a)
               (document-creation-time :before s28a)
               (document-creation-time :before s29a)
               (document-creation-time :before s30a)
               (document-creation-time :before s31a)
               (document-creation-time :before s32a)
               (document-creation-time :before s33a)
               (document-creation-time :before s34a)
               (document-creation-time :before s35a)
               (document-creation-time :before s36a)
               (document-creation-time :before s37a)
               (document-creation-time :before s38a)
               (document-creation-time :before s39a)
               (document-creation-time :before s40a)
               (document-creation-time :before s41a)
               (document-creation-time :before s42a)
               (document-creation-time :before s43a)
               (document-creation-time :before s44a)
               (document-creation-time :before s45a)
               (document-creation-time :before s46a)
               (document-creation-time :before s47a)
               (document-creation-time :before s48a)
               (document-creation-time :before s49a)
               (document-creation-time :before s50a)
               (document-creation-time :before s51a)
               (document-creation-time :before s52a)
               (document-creation-time :before s53a)
               (document-creation-time :before s54a)
               (document-creation-time :before s55a)
               (document-creation-time :before s56a)
               (document-creation-time :before s57a)
               (document-creation-time :before s58a)
               (document-creation-time :before s59a)
               (document-creation-time :before s60a)
               (s5b :before s5i)
               (s34b :before s34k)
               (s58a :before s59a))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s2a)
            (author :full-affirmative s2c)
            (author :full-affirmative s2e)
            (author :full-affirmative s2g)
            (author :full-affirmative s3a)
            (author :full-affirmative s4a)
            (author :full-affirmative s5b)
            (author :full-affirmative s5i)
            (author :full-affirmative s6b)
            (author :full-affirmative s6o)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s7g)
            (author :full-affirmative s8a)
            (author :full-affirmative s9b)
            (author :full-affirmative s9i)
            (author :full-affirmative s9m)
            (author :full-affirmative s9r)
            (author :full-negative s10a)
            (author :full-affirmative s11b)
            (author :full-affirmative s11o)
            (author :full-affirmative s12b)
            (author :full-affirmative s12m)
            (author :full-affirmative s12p)
            (author :full-affirmative s12s)
            (author :full-affirmative s12b2)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-negative s13k)
            (author :full-negative s13p)
            (author :full-affirmative s14b)
            (author :full-affirmative s14f)
            (author :full-affirmative s15b)
            (author :full-affirmative s15l)
            (author :full-affirmative s15s)
            (author :full-affirmative s16b)
            (author :full-affirmative s16h)
            (author :full-affirmative s16k)
            (author :full-affirmative s17a)
            (author :full-affirmative s18b)
            (author :full-affirmative s18k)
            (author :full-affirmative s19b)
            (author :full-affirmative s19l)
            (author :full-affirmative s20b)
            (author :full-affirmative s20l)
            (author :full-affirmative s20q)
            (author :neutral-affirmative s20t)
            (author :full-affirmative s21a)
            (author :full-affirmative s21i)
            (author :full-affirmative s21r)
            (author :full-affirmative s22a)
            (author :full-affirmative s22d)
            (author :neutral-affirmative s22r)
            (author :full-affirmative s23a)
            (author :full-affirmative s23l)
            (author :full-affirmative s23q)
            (author :full-affirmative s24b)
            (author :full-affirmative s24k)
            (author :full-affirmative s25b)
            (author :neutral-affirmative s25c)
            (author :full-affirmative s25h)
            (author :full-affirmative s25l)
            (author :full-affirmative s26a)
            (author :full-affirmative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28h)
            (author :full-affirmative s28l)
            (author :neutral-affirmative s28m)
            (author :full-affirmative s28r)
            (author :full-affirmative s29a)
            (author :neutral-affirmative s29d)
            (author :full-affirmative s30b)
            (author :full-affirmative s30h)
            (author :full-affirmative s30e2)
            (author :full-affirmative s30i2)
            (author :full-affirmative s31a)
            (author :full-negative s31f)
            (author :full-affirmative s32b)
            (author :full-affirmative s32c)
            (author :full-affirmative s32q)
            (author :full-affirmative s32r)
            (author :full-affirmative s33a)
            (author :full-affirmative s33e)
            (author :full-affirmative s33x)
            (author :full-affirmative s33m2)
            (author :full-affirmative s34b)
            (author :full-affirmative s34k)
            (author :full-affirmative s35a)
            (author :full-affirmative s36a)
            (author :full-affirmative s37a)
            (author :full-affirmative s38b)
            (author :full-affirmative s38i)
            (author :full-affirmative s39b)
            (author :full-affirmative s39j)
            (author :full-affirmative s39l)
            (author :full-affirmative s40b)
            (author :full-affirmative s40k)
            (author :full-affirmative s41b)
            (author :full-affirmative s41h)
            (author :full-affirmative s42a)
            (author :full-affirmative s42c)
            (author :full-affirmative s43a)
            (author :full-affirmative s43d)
            (author :full-affirmative s44a)
            (author :full-affirmative s45b)
            (author :full-affirmative s45j)
            (author :full-affirmative s45q)
            (author :full-affirmative s45e2)
            (author :full-affirmative s46b)
            (author :full-affirmative s46o)
            (author :full-affirmative s46u)
            (author :full-affirmative s47b)
            (author :full-affirmative s47m)
            (author :full-affirmative s47z)
            (author :full-affirmative s48b)
            (author :full-affirmative s48l)
            (author :full-affirmative s48x)
            (author :full-affirmative s49a)
            (author :full-affirmative s50b)
            (author :full-affirmative s50u)
            (author :full-affirmative s51a)
            (author :full-affirmative s52a)
            (author :full-affirmative s53a)
            (author :full-affirmative s54b)
            (author :full-affirmative s54l)
            (author :full-affirmative s55a)
            (author :full-affirmative s56a)
            (author :full-affirmative s57a)
            (author :full-affirmative s58a)
            (author :full-affirmative s59a)
            (author :full-affirmative s60a))
    :coref ((s1b :same-entity s3j)
            (s3j :same-entity s10b)
            (s1b :same-entity s49r)
            (s1b :same-entity s53b)
            (s53b :same-entity s54m)
            (s54m :same-entity s55c)
            (s55c :same-entity s56b)
            (s56b :same-entity s58b)
            (s1h :same-entity s2m)
            (s2g :same-event s3a)
            (s2m :same-entity s3h)
            (s11f :same-entity s14c)
            (s14c :same-entity s15n)
            (s15n :same-entity s16c)
            (s11f :same-entity s23m)
            (s23m :same-entity s25i)
            (s31b :same-entity s30c)
            (s45u :same-entity s45f)
            (s48m :same-entity s49f)
            (s47c :same-entity s48i)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 举行-01
    :ARG0 (s1i2 / individual-person
        :name (s1n / name
            :op1 "亚莉安娜"
            :op2 "·"
            :op3 "格兰德")
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x3 / 歌手
                :place (s1c / country
                    :name (s1n3 / name
                        :op1 "美国")))
            :aspect state))
    :ARG1 (s1x2 / 演唱会)
    :temporal (s1d / date-entity
        :year 2017
        :month 5
        :day 22)
    :place (s1s / sports-facility
        :name (s1n2 / name
            :op1 "英国"
            :op2 "曼彻斯特"
            :op3 "竞技场"))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 爆炸-01
    :temporal (s2x2 / 临近-01
        :ARG0 (s2x3 / 演唱会)
        :ARG1 (s2x4 / 尾声)
        :aspect state)
    :temporal (s2d / date-entity
        :time (s2h / h22m33)
        :timezone (s2x11 / 时间
            :mod (s2x12 / 当地)))
    :cause-of (s2a / and
        :op1 (s2x5 / 死亡-01
            :ARG1 (s2x9 / 人
                :quant 23)
            :aspect performance)
        :op2 (s2x8 / 伤-01
            :ARG1 (s2x10 / 人
                :quant 119)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x / 爆炸-01
    :place (s3x2 / 区域
        :mod (s3x3 / 体育场))
    :temporal (s3x4 / 临近-01
        :ARG0 (s3s / show
            :name (s3n / name
                :op1 "“"
                :op2 "危险"
                :op3 "女人"
                :op4 "”"
                :op5 "巡回"
                :op6 "演唱会")
            :ARG1-of (s3i2 / implicit-predicate
                :ARG0 (s3i3 / individual-person
                    :name (s3n2 / name
                        :op1 "格兰德"))))
        :ARG1 (s3x5 / 尾声)
        :aspect state)
    :temporal (s3d / date-entity
        :day (s3x6 / 当晚)
        :time (s3h / h22m33))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 达-01
        :ARG0 (s4x5 / 观众
            :place (s4x6 / 现场))
        :ARG1 (s4x7 / 人
            :quant 21000)
        :degree intensifier
        :aspect state)
    :op2 (s4x2 / 离开-01
        :ARG0 (s4x8 / 人士
            :quant (s4x9 / 大批))
        :ARG1 (s4x11 / 体育场)
        :temporal (s4x10 / 事发-01
            :ARG0 (s4i2 / implicit-argument)
            :aspect performance)
        :aspect activity)
    :op3 (s4x3 / 聚集-01
        :ARG0 s4x8
        :ARG1 (s4x12 / 大堂)
        :aspect state
        :purpose (s4x14 / 购买-01
            :ARG1 (s4x15 / 纪念品)
            :aspect activity)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 宣布-01
        :ARG0 (s5x3 / 警察
            :place (s5l / local-region
                :name (s5n / name
                    :op1 "大"
                    :op2 "曼彻斯特")))
        :ARG1 (s5x4 / 事件)
        :ARG2 (s5x5 / 袭击
            :mod (s5x6 / 恐怖))
        :aspect performance)
    :op2 (s5x2 / 认定-02
        :ARG0 s5x3
        :ARG1 s5x4
        :ARG2 (s5x7 / 攻击-01
            :manner (s5x8 / 自杀-01
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6i2 / identity-91
        :ARG1 (s6t / thing
            :refer-number singular)
        :ARG2 (s6x / 袭击-01
            :mod (s6x2 / 恐怖)
            :place-of (s6a2 / and
                :op1 (s6x3 / 死-01
                    :aspect state)
                :op2 (s6x4 / 伤-01
                    :aspect state)
                :ARG1-of (s6h / have-degree-91
                    :ARG2 (s6x5 / 惨重-01)
                    :ARG3 (s6x6 / 最)
                    :aspect state
                    :range (s6x12 / 以来
                        :op1 (s6e / event
                            :name (s6n4 / name
                                :op1 "伦敦"
                                :op2 "七七"
                                :op3 "爆炸案")))))
            :place (s6c / country
                :name (s6n / name
                    :op1 "英国"))
            :aspect performance)
        :aspect state)
    :op2 (s6i3 / identity-91
        :ARG1 s6t
        :ARG2 (s6x7 / 袭击-01
            :mod (s6x8 / 恐怖)
            :ord (s6o / ordinal-entity
                :value 1
                :range (s6x9 / 以来
                    :op1 (s6x10 / 爆炸案
                        :ARG1-of (s6x11 / 策动-01
                            :ARG0 (s6a3 / armed-organization
                                :name (s6n2 / name
                                    :op1 "临时派"
                                    :op2 "爱尔兰"
                                    :op3 "共和军"))
                            :temporal (s6d / date-entity
                                :year 1996)
                            :aspect performance))))
            :place (s6c2 / city
                :name (s6n3 / name
                    :op1 "曼彻斯特"))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7x / 声称-01
    :ARG0 (s7x2 / 警方)
    :ARG1 (s7a / and
        :op1 (s7x3 / 身亡-01
            :ARG0 (s7x4 / 人
                :quant 23)
            :reason (s7x5 / 爆炸-01)
            :aspect performance)
        :op2 (s7x6 / 受伤-01
            :ARG0 (s7x7 / 人
                :quant 59
                :ARG0-of (s7x8 / 包括-01
                    :ARG1 (s7x9 / 儿童)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 包括-01
    :ARG0 (s8x2 / 者
        :ARG0-of (s8x5 / 死-01
            :aspect state))
    :ARG1 (s8x3 / 者
        :ARG0-of (s8x4 / 袭击-01
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 派遣-01
        :ARG0 (s9o / organization
            :name (s9n / name
                :op1 "西北"
                :op2 "救护车"
                :op3 "服务"))
        :ARG1 (s9x4 / 救护车
            :unit (s9x5 / 辆)
            :quant 60)
        :ARG2 (s9x6 / 赶往-01
            :ARG0 (s9s / s9x4)
            :ARG1 (s9x7 / 现场)
            :aspect performance)
        :aspect performance)
    :op2 (s9x8 / 护送-01
        :ARG0 s9x4
        :ARG1 (s9x9 / 人
            :quant 59)
        :ARG2 (s9x10 / 到-01
            :ARG0 s9x9
            :ARG1 (s9x11 / 医院
                :place (s9x12 / 当地))
            :aspect performance)
        :aspect performance)
    :op3 (s9x13 / 救治-01
        :ARG0 s9x4
        :ARG1 (s9x14 / 者
            :ARG0-of (s9x15 / 轻伤-01
                :aspect state))
        :place (s9x16 / 现场)
        :aspect endeavor)
    :op4 (s9i2 / identity-91
        :ARG1 (s9x17 / 人
            :quant 12
            :ARG1-of (s9i3 / include-91
                :ARG2 (s9x2 / 者
                    :ARG0-of (s9x3 / 伤-01
                        :aspect performance)
                    :refer-number plural)))
        :ARG2 (s9x19 / 儿童
            :age (s9x20 / 以下
                :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10x / 受伤-01
    :ARG0 (s10i2 / individual-person
        :name (s10n / name
            :op1 "格兰德")
        :ARG1-of (s10i3 / identity-91
            :ARG2 (s10x2 / 歌手)))
    :place (s10x3 / 事件)
    :aspect performance
    :polarity -)

# ::snt 11
# sentence level graph:
(s11x / 认定-02
    :ARG0 (s11x2 / 警方)
    :ARG1 (s11x3 / 者
        :ARG0-of (s11x4 / 袭击-01
            :aspect performance))
    :ARG2 (s11i2 / individual-person
        :name (s11n / name
            :op1 "萨尔曼"
            :op2 "·"
            :op3 "拉马丹"
            :op4 "·"
            :op5 "阿比迪")
        :ARG1-of (s11i3 / identity-91
            :ARG2 (s11x5 / 移民
                :age 22
                :mod (s11x6 / 裔
                    :mod (s11w / world-region
                        :name (s11n2 / name
                            :op1 "中东"))))
            :mod (s11x7 / 籍
                :mod (s11c / country
                    :name (s11n3 / name
                        :op1 "英国")))
            :aspect state)
        :ARG0-of (s11x8 / 引起-01
            :ARG1 (s11x10 / 注意-01
                :ARG0 (s11x11 / 部门
                    :mod (s11x12 / 情报))
                :aspect state)
            :mod (s11x9 / 已)
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 出生-01
        :ARG0 (s12p / person
            :refer-person 3rd
            :refer-number singular)
        :temporal (s12d / date-entity
            :year 1994)
        :place (s12x5 / 家庭
            :mod (s12x6 / 穆斯林)
            :mod (s12c / country
                :name (s12n / name
                    :op1 "利比亚"))
            :quant 1
            :unit (s12x7 / 个)
            :place (s12x8 / 南部
                :part-of (s12c2 / city
                    :name (s12n2 / name
                        :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12x2 / 长大-01
        :ARG0 s12p
        :place (s12c3 / city-district
            :name (s12n3 / name
                :op1 "华里区"))
        :aspect performance)
    :op3 (s12x3 / 住-01
        :ARG0 s12p
        :ARG1 (s12c4 / city-district
            :name (s12n4 / name
                :op1 "法尔洛菲德"))
        :aspect activity)
    :op4 (s12a2 / and
        :op1 (s12x9 / 去-01
            :ARG0 (s12a3 / and
                :op1 (s12i2 / individual-person
                    :name (s12n5 / name
                        :op1 "萨尔曼"))
                :op2 (s12x11 / 弟兄
                    :possessor s12i2))
            :ARG1 (s12r / religious-organization
                :name (s12n6 / name
                    :op1 "迪玆伯里"
                    :op2 "清真寺"))
            :aspect habitual)
        :op2 (s12x10 / 礼拜-00
            :ARG0 s12a3
            :aspect habitual))
    :op5 (s12x4 / 指-02
        :ARG0 (s12x12 / 消息)
        :ARG1 (s12i3 / identity-91
            :ARG1 (s12x13 / 父亲
                :possessor s12a3
                :ARG1-of (s12i4 / identity-91
                    :ARG2 (s12x14 / 保安)
                    :aspect state))
            :ARG2 (s12x15 / 常客
                :ARG0-of (s12i5 / implicit-predicate
                    :ARG1 s12r))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG2 (s13a / and
        :op1 (s13x / 否认-01
            :ARG0 (s13x3 / 者
                :ARG0-of (s13x4 / 礼拜-00
                    :place (s13x5 / 寺)
                    :aspect habitual))
            :ARG1 (s13x6 / 说法
                :mod (s13x7 / 这)
                :quant 1)
            :aspect performance)
        :op2 (s13x2 / 表示-01
            :ARG0 s13x3
            :ARG1 (s13a2 / and
                :op1 (s13x8 / 知道-01
                    :ARG0 (s13p / person
                        :refer-person 1st
                        :refer-number plural)
                    :ARG1 (s13u / umr-unknown
                        :ARG1-of (s13i2 / identity-91
                            :ARG2 (s13p2 / person
                                :refer-number singular
                                :refer-person 3rd)
                            :aspect state))
                    :quote s13x2
                    :aspect state
                    :polarity -)
                :op2 (s13x9 / 见-01
                    :ARG0 s13p
                    :ARG1 s13p2
                    :mod (s13x11 / 都)
                    :quote s13x2
                    :aspect performance
                    :polarity -))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 加入-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "阿比迪"))
        :ARG1 (s14x5 / 黑帮)
        :aspect performance)
    :op2 (s14x2 / 变成-01
        :ARG0 s14i2
        :ARG2 (s14x3 / 分子
            :mod (s14x4 / 激进
                :aspect state))
        :temporal (s14x6 / 来
            :op1 (s14x7 / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15x / 布告-00
        :ARG0 (s15x2 / 清真寺)
        :temporal (s15d / date-entity
            :year 2015)
        :mod (s15x3 / 曾)
        :aspect performance
        :topic (s15a / and
            :op1 (s15x15 / 支持-01
                :ARG1 (s15x17 / 反-01
                    :ARG1 (s15x18 / 恐)))
            :op2 (s15x16 / 尊严
                :mod (s15x19 / 生命))))
    :op2 (s15x4 / 震惊-01
        :ARG0 (s15x5 / 抱怨-01
            :ARG0 (s15i2 / individual-person
                :name (s15n / name
                    :op1 "阿比迪"))
            :temporal (s15x6 / 当时)
            :aspect performance)
        :ARG1 (s15x7 / 人
            :ARG0-of (s15x8 / 负责-01))
        :aspect performance)
    :op3 (s15x9 / 继续-01
        :ARG0 s15i2
        :ARG1 (s15x10 / 展现-01
            :ARG0 s15i2
            :ARG1 (s15x11 / 面目
                :mod (s15x12 / 仇恨))
            :aspect performance)
        :temporal (s15x13 / 后
            :op1 (s15x14 / 布告-00
                :aspect performance))
        :aspect activity))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 就读-01
        :ARG0 (s16i2 / individual-person
            :name (s16n / name
                :op1 "阿比迪"))
        :ARG1 (s16s / school
            :name (s16n2 / name
                :op1 "索尔福德"
                :op2 "大学"))
        :temporal (s16d / date-entity
            :year 2014))
    :op2 (s16x2 / 学习-01
        :ARG0 s16i2
        :ARG1 (s16x4 / 管理
            :mod (s16x5 / 工商))
        :temporal s16d)
    :op3 (s16x3 / 开除-01
        :ARG0 s16s
        :ARG1 s16i2
        :temporal (s16x6 / 后)))

# ::snt 17
# sentence level graph:
(s17x / 回到-01
    :ARG0 (s17x2 / 父母)
    :ARG1 (s17c / country
        :name (s17n / name
            :op1 "利比亚"))
    :temporal (s17x3 / 后
        :op1 (s17x4 / 下台-01
            :ARG0 (s17i2 / individual-person
                :name (s17n2 / name
                    :op1 "穆阿迈尔"
                    :op2 "·"
                    :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 成为-01
        :ARG0 (s18x4 / 住处
            :place (s18c / city-district
                :name (s18n2 / name
                    :op1 "法尔洛菲德"))
            :possessor (s18i2 / individual-person
                :name (s18n / name
                    :op1 "阿贝迪")))
        :ARG1 (s18x5 / 重点
            :topic-of (s18x6 / 调查-01
                :ARG0 (s18x7 / 警察)
                :aspect activity))
        :aspect performance)
    :op2 (s18c2 / consecutive
        :op1 (s18x2 / 破-02
            :ARG0 (s18x8 / 警察
                :mod (s18x12 / 武装))
            :ARG1 (s18x9 / 门)
            :instrument (s18x10 / 炸药
                :mod (s18x11 / 遥控-01))
            :aspect performance)
        :op2 (s18x3 / 进入-01
            :ARG0 s18x8
            :ARG1 (s18x13 / 房屋)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19x4 / 被捕-01
        :ARG0 (s19i5 / individual-person
            :name (s19n6 / name
                :op1 "伊斯梅尔")
            :ARG1-of (s19i6 / identity-91
                :ARG2 (s19x6 / 哥哥
                    :age 23
                    :ARG4-of (s19h2 / have-rel-role-91
                        :ARG1 (s19i7 / individual-person
                            :name (s19n5 / name
                                :op1 "阿贝迪"))))
                :aspect state))
        :place (s19x5 / 南部
            :part-of (s19c2 / city
                :name (s19n4 / name
                    :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19x / 关联-01
        :ARG1 (s19x7 / 袭击案)
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 展开-01
        :ARG0 (s20x4 / 警方)
        :ARG1 (s20x5 / 行动-01
            :ARG0 s20x4
            :aspect activity)
        :place (s20x6 / 地点
            :mod (s20x7 / 另外)
            :quant 2
            :unit (s20x8 / 个)
            :place (s20x9 / 南部
                :part-of (s20c / city
                    :name (s20n / name
                        :op1 "曼彻斯特"))))
        :aspect performance
        :mod (s20x19 / 还))
    :op2 (s20x2 / 突袭-01
        :ARG0 s20x4
        :ARG1 (s20x10 / 住址
            :quant 1
            :unit (s20x11 / 个)
            :place (s20c2 / city-district
                :name (s20n2 / name
                    :op1 "华里区")))
        :aspect performance)
    :op3 (s20x3 / 逮捕-01
        :ARG0 s20x4
        :ARG1 (s20x12 / 人士
            :quant 3
            :unit (s20x13 / 名)
            :ARG0-of (s20x14 / 支援-01
                :ARG1 (s20x15 / 网络
                    :part-of (s20x16 / 者
                        :ARG0-of (s20x17 / 袭击-01
                            :aspect performance)))
                :aspect habitual))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21x / 报-01
    :ARG0 (s21x2 / 人员
        :unit (s21x3 / 位)
        :quant 1
        :ARG0-of (s21x4 / 工作-01
            :aspect habitual
            :place (s21x5 / 社区
                :mod (s21x6 / 穆斯林))))
    :ARG1 (s21x7 / 称-02
        :ARG0 s21x2
        :ARG1 (s21x8 / 警告-01
            :ARG0 s21x2
            :ARG1 (s21x9 / 人
                :refer-number plural
                :place (s21c / country
                    :name (s21n / name
                        :op1 "英国")))
            :aspect performance
            :mod (s21x17 / 曾)
            :temporal (s21x18 / 前
                :op1 (s21t / temporal-quantity
                    :quant 5
                    :unit (s21x19 / 年))))
        :ARG2 (s21x10 / 发表-01
            :ARG0 (s21i2 / individual-person
                :name (s21n2 / name
                    :op1 "萨尔曼"))
            :ARG1 (s21x12 / 言论)
            :ARG3 (s21x13 / 声援-01
                :ARG1 (s21x14 / 分子
                    :mod (s21x15 / 恐怖)))
            :mod (s21x16 / 曾)
            :aspect performance))
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22x / 试图-01
    :ARG0 (s22x2 / 机关
        :mod (s22x3 / 情报))
    :ARG1 (s22x11 / 确定-01
        :ARG0 s22x2
        :ARG1 (s22u / umr-choice
            :op1 (s22x12 / 行事-01
                :ARG0 (s22x13 / 者
                    :ARG0-of (s22x14 / 袭击-01
                        :aspect performance))
                :mod (s22x15 / 单独)
                :aspect performance)
            :op2 (s22h / have-role-91
                :ARG1 s22x13
                :ARG2 (s22x16 / 成员
                    :part-of (s22x17 / 网络
                        :mod (s22x18 / 主义
                            :mod (s22x19 / 恐怖))))))
        :aspect process)
    :temporal (s22x4 / 后
        :op1 (s22x5 / 浮现-01
            :ARG0 (s22x6 / 情报
                :ARG1-of (s22i2 / identity-91
                    :ARG2 (s22x7 / 声称-01
                        :ARG2 (s22x8 / 回-01
                            :ARG0 (s22p / person
                                :refer-number singular
                                :refer-person 3rd)
                            :ARG1 (s22c / country
                                :name (s22n / name
                                    :op1 "叙利亚"))
                            :temporal (s22x9 / 最近)
                            :aspect performance
                            :quote s22x7)
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23x / 告诉-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "热拉德"
            :op2 "·"
            :op3 "科隆博")
        :ARG1-of (s23h / have-org-role-91
            :ARG2 (s23g / government-organization
                :name (s23n2 / name
                    :op1 "法国"
                    :op2 "内政"
                    :op3 "部"))
            :ARG3 (s23x2 / 部长)))
    :ARG1 (s23a2 / and
        :op1 (s23x9 / 回来-01
            :ARG1 (s23c5 / country
                :name (s23n9 / name
                    :op1 "叙利亚"))
            :aspect performance
            :quote s23x)
        :op2 (s23x4 / 联系-02
            :ARG1 (s23c2 / country
                :name (s23n4 / name
                    :op1 "伊斯兰国"))
            :aspect state
            :ARG1-of (s23x5 / 证实-01
                :aspect performance
                :quote s23x)
            :ARG1 (s23i3 / individual-person
                :name (s23n5 / name
                    :op1 "萨尔曼"))
            :quote s23x))
    :ARG2 (s23x3 / 电视台
        :place (s23c / country
            :name (s23n3 / name
                :op1 "法国")))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 逮捕-01
        :ARG0 (s24x6 / 当局
            :place (s24c / country
                :name (s24n / name
                    :op1 "叙利亚")))
        :ARG1 (s24x3 / 父亲
            :ARG3-of (s24h / have-rel-role-91
                :ARG2 (s24x4 / 者
                    :ARG0-of (s24x5 / 袭击-01
                        :aspect performance))))
        :temporal (s24d / date-entity
            :day 23
            :month 5)
        :aspect performance)
    :op2 (s24x2 / 逮捕-01
        :ARG0 s24x6
        :ARG1 (s24x7 / 弟弟
            :ARG3-of (s24h2 / have-rel-role-91
                :ARG2 s24x4))
        :temporal (s24d2 / date-entity
            :day 24
            :month 5)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 怀疑-01
    :ARG1 (s25a / and
        :op1 (s25x2 / 策划-01
            :ARG0 (s25x5 / 弟弟)
            :ARG1 (s25x6 / 袭击-01
                :aspect performance)
            :place (s25c / country
                :name (s25n / name
                    :op1 "叙利亚"))
            :aspect performance)
        :op2 (s25x3 / 接触-01
            :ARG0 s25x5
            :ARG1 (s25i2 / individual-person
                :name (s25n2 / name
                    :op1 "萨尔曼"))
            :frequency (s25x7 / 频繁)
            :aspect performance)
        :op3 (s25x4 / 熟知-01
            :ARG0 s25x5
            :ARG1 (s25x8 / 计划-01
                :ARG2 (s25x9 / 案
                    :mod (s25x10 / 爆炸-01
                        :aspect performance)
                    :place (s25s / sports-facility
                        :name (s25n3 / name
                            :op1 "曼彻斯特"
                            :op2 "竞技场")))
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26x / 显示-01
    :ARG0 (s26x2 / 图片
        :ARG1-of (s26x4 / 发表-01
            :ARG0 (s26n / newspaper
                :name (s26n2 / name
                    :op1 "《"
                    :op2 "纽约时报"
                    :op3 "》"))
            :aspect performance)
        :mod (s26x5 / 残片
            :part (s26x6 / 装置
                :ARG0-of (s26x7 / 爆炸-01
                    :aspect process)
                :mod (s26x8 / 简易))))
    :ARG1 (s26x3 / 藏-01
        :ARG1 (s26x9 / 炸药
            :part-of (s26x10 / 炸弹))
        :aspect state
        :place (s26x21 / 中
            :op1 (s26x11 / 容器
                :ARG1-of (s26x12 / 藏-01
                    :aspect performance
                    :place (s26o / or
                        :op1 (s26x16 / 中
                            :op1 (s26x17 / 夹克衫
                                :mod (s26x18 / 黑色)))
                        :op2 (s26x13 / 中
                            :op1 (s26x14 / 背包
                                :mod (s26x15 / 蓝色)))))
                :mod (s26x19 / 轻量级)
                :material (s26x20 / 金属))))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27h / have-location-91
    :ARG0 (s27x / 者
        :ARG1-of (s27x2 / 受害-01
            :aspect performance)
        :quant (s27x3 / 大多数))
    :ARG1 (s27x4 / 周围
        :op1 (s27x5 / 者
            :ARG0-of (s27x6 / 袭击-01
                :aspect performance)))
    :temporal (s27x7 / 事发-01
        :ARG0 (s27i2 / implicit-argument)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 掀翻-00
        :ARG0 (s28x4 / 冲击力
            :mod (s28x5 / 爆炸))
        :ARG1 (s28x6 / 身躯
            :part (s28x7 / 者
                :ARG0-of (s28x8 / 袭击-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s28x2 / 穿透-00
        :ARG0 s28x6
        :ARG1 (s28x10 / 大门
            :medium-of (s28x9 / 进入-01
                :ARG1 (s28x11 / 竞技场)
                :aspect process))
        :aspect performance)
    :ARG0-of (s28x3 / 暗示-01
        :ARG1 (s28a2 / and
            :op1 (s28x16 / 藏-01
                :ARG1 (s28x19 / 装置
                    :ARG0-of (s28x20 / 爆炸-01
                        :aspect process))
                :place (s28x17 / 中
                    :op1 (s28x18 / 背包))
                :aspect performance)
            :op2 (s28x12 / 推向-01
                :ARG0 s28x19
                :ARG1 s28x7
                :ARG2 (s28x14 / 前)
                :aspect performance
                :temporal (s28x13 / 爆炸-01
                    :aspect performance)))
        :aspect state))

# ::snt 29
# sentence level graph:
(s29x / 发现-01
    :ARG1 (s29x2 / 装置
        :mod (s29x3 / 小型)
        :ARG0-of (s29x4 / 疑似-01
            :ARG1 (s29x5 / 引爆器
                :mod (s29x6 / 手动))
            :aspect state))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30x / 表示-01
    :ARG0 (s30i2 / individual-person
        :name (s30n / name
            :op1 "安珀"
            :op2 "·"
            :op3 "路德")
        :ARG1-of (s30h / have-org-role-91
            :ARG3 (s30x2 / 大臣
                :mod (s30x3 / 内政))))
    :ARG1 (s30a / and
        :op1 (s30x4 / 表示-01
            :ARG0 s30i2
            :ARG1 (s30x5 / 愤怒-01
                :ARG0 s30i2
                :aspect state
                :quote s30x)
            :ARG3 (s30x6 / 泄露-01
                :ARG0 (s30x7 / 媒体
                    :mod (s30x8 / 新闻))
                :ARG1 (s30a2 / and
                    :op1 (s30x9 / 名字
                        :possessor (s30i3 / individual-person
                            :name (s30n2 / name
                                :op1 "阿贝迪")))
                    :op2 (s30x10 / 信息
                        :mod (s30x11 / 绝密)
                        :subtraction s30x9)
                    :ARG1-of (s30x12 / 交给-01
                        :ARG2 (s30a3 / and
                            :op1 (s30x13 / 部门
                                :mod (s30x14 / 情报)
                                :place (s30c / country
                                    :name (s30n3 / name
                                        :op1 "美国")))
                            :op2 (s30x15 / 部门
                                :mod (s30x16 / 情报)
                                :place (s30c2 / country
                                    :name (s30n4 / name
                                        :op1 "法国"))))
                        :aspect performance
                        :quote s30x))
                :ARG0-of (s30x17 / 妨碍-01
                    :ARG1 (s30x18 / 工作
                        :mod (s30x19 / 调查-01
                            :aspect activity))
                    :aspect performance
                    :quote s30x)
                :aspect performance
                :quote s30x
                :temporal (s30x29 / 内
                    :op1 (s30t / temporal-quantity
                        :quant (s30x30 / 数)
                        :unit (s30x31 / 小时)
                        :temporal (s30i4 / implicit-argument
                            :op1 (s30x32 / 案发-01
                                :aspect performance)))))
            :quote s30x
            :aspect performance)
        :op2 (s30x20 / 需要-02
            :ARG1 (s30x21 / 人员
                :ARG0-of (s30x22 / 调查-01
                    :aspect activity
                    :quote s30x))
            :ARG2 (s30x23 / 避免-01
                :ARG0 s30x21
                :ARG1 (s30x24 / 引起-01
                    :ARG1 (s30x25 / 警觉-01
                        :ARG0 (s30x26 / 共犯
                            :ARG3-of (s30h2 / have-rel-role-91
                                :ARG2 (s30x27 / 者
                                    :ARG0-of (s30x28 / 袭击-01
                                        :aspect performance))))
                        :aspect state
                        :quote s30x)
                    :aspect performance
                    :quote s30x)
                :quote s30x
                :aspect performance)
            :aspect state
            :quote s30x))
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 要求-02
    :ARG0 (s31p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s31x2 / 方
        :mod (s31c / country
            :name (s31n / name
                :op1 "美")))
    :ARG2 (s31x3 / 继续-01
        :ARG0 s31x2
        :ARG1 (s31x4 / 泄露-01
            :ARG0 s31x2
            :ARG1 (s31x5 / 信息)
            :aspect process)
        :polarity -
        :aspect activity)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 认为-02
        :ARG1 (s32x3 / 行为
            :mod (s32x4 / 背叛-01
                :ARG0 (s32x6 / 官员
                    :mod (s32x7 / 我行我素)
                    :ARG1-of (s32h / have-org-role-91
                        :ARG2 (s32x8 / 机构
                            :mod (s32x9 / 情报))))
                :aspect performance
                :quote (s32s / s32i2))
            :mod (s32x5 / 这种))
        :ARG2 (s32x10 / 不利-01
            :ARG1 (s32x11 / 成功-01
                :ARG0 (s32x12 / 行动-01
                    :mod (s32x13 / 调查-01
                        :mod (s32x14 / 国际)
                        :aspect activity
                        :quote s32i2)
                    :aspect activity
                    :quote s32i2)
                :aspect process)
            :degree intensifier
            :aspect state
            :quote s32i2)
        :aspect state
        :quote (s32i2 / implicit-predicate))
    :op2 (s32x2 / 表明-01
        :ARG0 s32x3
        :ARG1 (s32x15 / 不断-01
            :ARG0 (s32x16 / 扩大-01
                :ARG1 (s32x17 / 漏洞
                    :mod (s32x18 / 安全))
                :aspect state
                :quote s32i2)
            :aspect state
            :quote s32i2
            :temporal (s32x19 / 正))
        :aspect performance
        :quote s32i2))

# ::snt 33
# sentence level graph:
(s33x / 称-02
    :ARG0 (s33x2 / 报道-01
        :ARG0 (s33c / company
            :name (s33n / name
                :op1 "BBC"))
        :aspect performance)
    :ARG1 (s33a / and
        :op1 (s33x3 / 表示-01
            :ARG0 (s33a2 / and
                :op1 (s33x4 / 政府
                    :place (s33c2 / country
                        :name (s33n2 / name
                            :op1 "英国")))
                :op2 (s33x5 / 警察
                    :place s33c2))
            :ARG1 (s33x6 / 愤怒-01
                :ARG0 s33a2
                :aspect state
                :quote s33x2)
            :temporal (s33x7 / 后
                :op1 (s33x8 / 展示-01
                    :ARG0 (s33x10 / 报纸
                        :place (s33c3 / country
                            :name (s33n3 / name
                                :op1 "美国")))
                    :ARG1 (s33x9 / 照片
                        :topic (s33x11 / 爆炸案
                            :place (s33c4 / city
                                :name (s33n4 / name
                                    :op1 "曼彻斯特")))
                        :mod (s33x12 / 现场))
                    :manner (s33x13 / 明显)
                    :aspect performance
                    :quote s33x2))
            :aspect performance
            :quote s33x2)
        :op2 (s33x14 / 表示-01
            :ARG0 (s33x16 / 主任
                :mod (s33x17 / 警察
                    :ARG0-of (s33x18 / 反-01
                        :ARG1 (s33x19 / 恐))))
            :ARG1 (s33x20 / 摧毁-01
                :ARG0 (s33x21 / 泄露-02
                    :aspect performance)
                :ARG1 (s33a3 / and
                    :op1 (s33x23 / 行动-01
                        :ARG1 (s33x24 / 调查-01
                            :ARG0 s33x17
                            :aspect activity)
                        :aspect activity)
                    :op2 (s33x25 / 自信-01
                        :ARG0 (s33x27 / 者
                            :ARG0-of (s33x28 / 受害-01
                                :aspect performance)))
                    :op3 (s33x26 / 自信-01
                        :ARG0 (s33x29 / 者
                            :ARG0-of (s33x30 / 目击-01
                                :aspect performance))))
                :mod (s33x22 / 无形中)
                :quote s33x2)
            :aspect performance
            :quote s33x2)
        :op3 (s33x15 / 道-01
            :ARG0 (s33x31 / 人士
                :mod (s33x32 / 消息)
                :place (s33g / government-organization
                    :name (s33n5 / name
                        :op1 "白厅")))
            :ARG1 (s33a4 / and
                :op1 (s33x34 / 愤怒-01
                    :ARG0 (s33p / person
                        :refer-person 1st
                        :refer-number plural)
                    :degree intensifier
                    :aspect state
                    :quote s33x15)
                :ARG0 (s33x36 / 接受-01
                    :ARG1 (s33x37 / 行为
                        :mod (s33x38 / 这种))
                    :mod (s33x39 / 绝对)
                    :aspect performance))
            :mod (s33x33 / 补充-01)
            :aspect performance
            :quote s33x2))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 发现-01
        :ARG0 (s34x6 / 警方)
        :ARG1 (s34x7 / 物品
            :ARG0-of (s34x8 / 可疑-01
                :aspect state)
            :place (s34p / park
                :name (s34n / name
                    :op1 "座堂"
                    :op2 "花园")))
        :temporal (s34d / date-entity
            :day (s34x9 / 第二天)
            :time (s34h / h13m32))
        :aspect performance)
    :op2 (s34x2 / 出动-01
        :ARG0 s34x6
        :ARG1 (s34x3 / 小组
            :ARG0-of (s34x4 / 控制-01
                :ARG1 (s34x5 / 爆炸-01
                    :aspect process)
                :aspect activity))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35x / 确认-02
    :ARG1 (s35x2 / 物品)
    :ARG2 (s35x3 / 衣物
        :ARG1-of (s35x4 / 遗留-01
            :ARG2 (s35x5 / 现场)
            :aspect performance))
    :temporal (s35x6 / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 提供-01
    :ARG0 (s36a / and
        :op1 (s36x2 / 居民
            :place (s36c / city
                :name (s36n / name
                    :op1 "曼彻斯特")))
        :op2 (s36x3 / 公司
            :mod (s36x4 / 出租车)))
    :ARG1 (s36a2 / and
        :op1 (s36x5 / 交通
            :mod (s36x7 / 免费))
        :op2 (s36x6 / 住宿
            :mod s36x7))
    :ARG2 (s36x8 / 民众
        :ARG0-of (s36x9 / 滞留-01
            :ARG1 (s36x10 / 演唱会)
            :aspect state))
    :medium (s36c2 / cultural-artifact
        :name (s36n2 / name
            :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 走散-00
    :ARG0 (s37a / and
        :op1 (s37x2 / 父母
            :quant (s37x4 / 许多))
        :op2 (s37x3 / 孩子
            :quant s37x4))
    :place (s37x5 / 演唱会)
    :temporal (s37x6 / 后
        :op1 (s37x7 / 事发-01
            :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x / 提供-02
        :ARG0 (s38x2 / 酒店
            :place (s38x3 / 附近)
            :quant 1
            :unit (s38x4 / 家))
        :ARG2 (s38x5 / 儿童
            :ARG0-of (s38x6 / 走失-00
                :aspect state))
        :ARG3 (s38x12 / 庇护-01
            :ARG0 s38x2
            :ARG1 s38x5
            :aspect performance)
        :aspect performance)
    :op2 (s38x7 / 带到-01
        :ARG0 (s38x13 / 警方)
        :ARG1 (s38x9 / 父母
            :refer-number plural)
        :ARG2 s38x2
        :aspect performance
        :purpose (s38x8 / 认领-00
            :ARG0 s38x9
            :ARG1 (s38x10 / 小孩)
            :aspect performance)))

# ::snt 39
# sentence level graph:
(s39c / consecutive
    :op1 (s39x / 暂停-01
        :ARG1 (s39x6 / 服务-01
            :ARG0 (s39s / station
                :name (s39n / name
                    :op1 "维多利亚站")
                :place (s39c2 / city
                    :name (s39n2 / name
                        :op1 "曼彻斯特"))
                :ARG0-of (s39x7 / 地处-01
                    :ARG1 (s39x11 / 下方
                        :op1 (s39x8 / 竞技场))
                    :mod (s39x9 / 部分)
                    :aspect state))
            :aspect process)
        :aspect state)
    :op2 (s39x2 / 疏散-01
        :ARG1 (s39x10 / 乘客)
        :aspect performance)
    :op3 (s39x3 / 继续-01
        :ARG1 (s39x4 / 关闭-01
            :ARG1 (s39x5 / 车站)
            :aspect state)
        :aspect state))

# ::snt 40
# sentence level graph:
(s40c / consecutive
    :op1 (s40x / 称-01
        :ARG0 (s40i3 / individual-person
            :name (s40n / name
                :op1 "特雷莎"
                :op2 "·"
                :op3 "梅")
            :ARG1-of (s40h / have-org-role-91
                :ARG3 (s40x3 / 首相)))
        :ARG1 (s40x4 / 事件)
        :ARG2 (s40x5 / 袭击-01
            :mod (s40x6 / 恐怖)
            :mod (s40x7 / 骇人听闻)
            :quote s40x
            :aspect performance)
        :aspect state)
    :op2 (s40x2 / 主持-01
        :ARG0 s40i3
        :ARG1 (s40x8 / 委员会
            :topic (s40x9 / 情况
                :manner (s40x10 / 紧急)
                :mod (s40x11 / 民事)))
        :temporal (s40x13 / 第二天
            :temporal (s40x14 / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41c / consecutive
    :op1 (s41x / 称-01
        :ARG0 (s41i3 / individual-person
            :name (s41n / name
                :op1 "安迪"
                :op2 "·"
                :op3 "伯纳姆"))
        :ARG1 (s41x3 / 事件)
        :ARG2 (s41x4 / 行为
            :mod (s41x5 / 邪恶)
            :quote s41x)
        :aspect state)
    :op2 (s41x2 / 致敬-01
        :ARG0 s41i3
        :ARG1 (s41a / and
            :op1 (s41x6 / 居民
                :mod (s41x8 / 当地))
            :op2 (s41x7 / 企业
                :mod s41x8)
            :ARG0-of (s41x9 / 帮助-01
                :ARG1 (s41x10 / 者
                    :ARG1-of (s41x11 / 受害-01
                        :aspect performance))
                :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42x / 宣布-01
    :ARG0 (s42p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s42x2 / 举行-01
        :ARG1 (s42x3 / 仪式
            :mod (s42x4 / 守夜))
        :place (s42p2 / park
            :name (s42n / name
                :op1 "阿尔伯特"
                :op2 "广场"))
        :aspect performance
        :temporal (s42x7 / 第二天
            :temporal (s42x8 / 晚上))
        :quote s42x)
    :aspect performance
    :temporal (s42x6 / 后来))

# ::snt 43
# sentence level graph:
(s43x / 宣布-01
    :ARG0 (s43x6 / 党派
        :mod (s43x7 / 各大))
    :ARG1 (s43x2 / 暂停-01
        :ARG0 (s43x3 / 活动
            :ARG1-of (s43i2 / identity-91
                :ARG2 (s43x4 / 竞选
                    :temporal (s43d / date-entity
                        :year 2017)
                    :place (s43c / country
                        :name (s43n / name
                            :op1 "英国"))
                    :mod (s43x5 / 大选))
                :aspect state))
        :aspect state
        :quote s43x)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 表达-01
    :ARG0 (s44i2 / individual-person
        :name (s44n / name
            :op1 "伊丽莎白"
            :op2 "二世")
        :ARG1 (s44h / have-org-role-91
            :ARG3 (s44x9 / 女王)))
    :ARG1 (s44x2 / 同情-01
        :ARG0 s44i2
        :manner (s44x3 / 深切
            :degree intensifier)
        :aspect state
        :quote s44x)
    :affectee (s44x4 / 人
        :refer-number plural
        :ARG1-of (s44x5 / 影响-01
            :ARG0 (s44x6 / 事件
                :mod (s44x7 / 可怕)
                :mod (s44x8 / 这起))
            :aspect performance
            :quote s44x))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 发表-01
        :ARG0 (s45x5 / 作家
            :mod (s45x6 / 专栏
                :topic (s45x7 / 政治)))
        :ARG1 (s45x8 / 推特)
        :temporal (s45x14 / 后
            :op1 (s45x15 / 事发-01
                :ARG0 (s45i2 / implicit-argument)
                :aspect performance))
        :aspect performance)
    :op2 (s45x2 / 称-02
        :ARG0 s45x5
        :ARG1 (s45x9 / 需要-01
            :ARG1 (s45x10 / 寻找-01
                :ARG1 (s45x11 / 方案
                    :ARG0-of (s45x12 / 解决-01
                        :aspect process
                        :quote s45x)
                    :mod (s45x13 / 最终))
                :aspect activity
                :quote s45x)
            :aspect state
            :quote s45x)
        :aspect performance
        :quote s45x)
    :op3 (s45x3 / 认为-02
        :ARG0 (s45x16 / 人
            :mod (s45x17 / 部分))
        :ARG1 (s45x18 / 推特
            :mod (s45x19 / 这)
            :unit (s45x20 / 条)
            :ARG1-of (s45i3 / implicit-argument
                :ARG0 s45x5))
        :ARG2 (s45e / exist-91
            :ARG0 s45x18
            :ARG1 (s45x21 / 嫌疑
                :mod (s45x22 / 煽动-01
                    :ARG0 s45x18
                    :ARG2 (s45x23 / 发动-02
                        :ARG1 (s45x24 / 群体
                            :mod (s45x25 / 穆斯林)
                            :place (s45c / country
                                :name (s45n / name
                                    :op1 "英国")))
                        :ARG2 (s45x26 / 清洗-01
                            :mod (s45x27 / 种族)
                            :aspect process)
                        :aspect process)
                    :aspect activity))
            :aspect state)
        :aspect state)
    :op4 (s45x4 / 惹来-01
        :ARG0 s45x18
        :ARG1 (s45x28 / 非议-01
            :aspect performance)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46x / 举办-01
        :ARG0 (s46s / sports-organization
            :name (s46n / name
                :op1 "欧洲"
                :op2 "足球"
                :op3 "协会"))
        :ARG1 (s46x5 / 仪式
            :manner (s46x6 / 默哀-01
                :aspect performance))
        :purpose (s46x7 / 此)
        :temporal (s46x8 / 前
            :op1 (s46x9 / 开赛-01
                :ARG0 (s46g / game
                    :name (s46n2 / name
                        :op1 "欧霸杯"
                        :op2 "决赛")
                    :temporal (s46d / date-entity
                        :year 2017)
                    :place (s46c / country
                        :name (s46n3 / name
                            :op1 "瑞典"))
                    :ARG1-of (s46i5 / implicit-predicate
                        :ARG0 (s46a3 / and
                            :op1 (s46s5 / sports-organization
                                :name (s46n7 / name
                                    :op1 "曼彻斯特联"
                                    :op2 "足球"
                                    :op3 "俱乐部")
                                :ARG1-of (s46i6 / identity-91
                                    :ARG2 (s46x28 / 球会
                                        :place (s46x29 / 当地))
                                    :aspect state))
                            :op2 (s46s4 / sports-organization
                                :name (s46n6 / name
                                    :op1 "荷兰"
                                    :op2 "阿贾克斯")))))
                :aspect performance))
        :aspect performance)
    :op2 (s46x2 / 加强-01
        :ARG0 s46s
        :ARG1 (s46x10 / 措施
            :place (s46x13 / 周边
                :part-of (s46x14 / 球场))
            :ARG1-of (s46i4 / identity-91
                :ARG2 (s46x11 / 防护-01
                    :aspect performance
                    :mod (s46x12 / 安全))))
        :aspect performance)
    :op3 (s46x3 / 系上-01
        :ARG0 (s46x19 / 球员
            :part-of (s46x20 / 队
                :quant 2
                :ARG1-of (s46i2 / identity-91
                    :ARG2 (s46a2 / and
                        :op1 (s46s2 / sports-organization
                            :name (s46n4 / name
                                :op1 "曼彻斯特联"
                                :op2 "足球"
                                :op3 "俱乐部")
                            :ARG1-of (s46i3 / identity-91
                                :ARG2 (s46x26 / 球会
                                    :place (s46x27 / 当地))
                                :aspect state))
                        :op2 (s46s3 / sports-organization
                            :name (s46n5 / name
                                :op1 "荷兰"
                                :op2 "阿贾克斯")))
                    :aspect state)))
        :ARG1 (s46x17 / 丝带
            :mod (s46x18 / 黑))
        :temporal (s46x15 / 比赛-01
            :aspect performance)
        :manner (s46x16 / 不约而同)
        :aspect performance
        :purpose (s46x4 / 表达-01
            :ARG0 s46x19
            :ARG1 (s46x21 / 哀悼-01
                :ARG1 (s46x22 / 者
                    :ARG0-of (s46x23 / 罹难-01
                        :quote s46x4
                        :aspect performance
                        :cause (s46x24 / 事件
                            :mod (s46x25 / 此))))
                :quote s46x4
                :aspect performance)
            :aspect performance)))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47x / 声明-01
        :ARG0 (s47s / sports-organization
            :name (s47n / name
                :op1 "曼联"))
        :ARG1 (s47h / have-condition-91
            :ARG1 (s47x6 / 举办-01
                :ARG0 s47s
                :ARG1 (s47x7 / 仪式
                    :mod (s47x8 / 游行-01
                        :purpose (s47x9 / 庆祝-01
                            :aspect process)
                        :aspect process))
                :aspect performance
                :polarity -)
            :ARG2 (s47x4 / 顺利-01
                :ARG0 (s47x5 / 夺冠-01
                    :ARG0 s47s
                    :aspect performance)
                :ARG0 s47s
                :aspect state))
        :aspect performance
        :temporal (s47x19 / 之前
            :op1 (s47t / thing
                :refer-number singular
                :refer-person 3rd))
        :mod (s47x23 / 也))
    :op2 (s47x2 / 决议-01
        :ARG0 (s47x12 / 乐团
            :place (s47x13 / 当地
                :op1 (s47c / country
                    :name (s47n2 / name
                        :op1 "瑞典"))))
        :ARG1 (s47x14 / 取消-01
            :ARG0 s47x12
            :ARG1 (s47x300 / 出席-01
                :ARG0 s47x12
                :ARG1 (s47x302 / 演出-01
                    :ARG0 s47x12
                    :mod (s47x303 / 开幕-01
                        :aspect process)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :temporal (s47x10 / 后
            :op1 (s47x11 / 获知-01
                :ARG0 s47x12
                :ARG1 (s47x21 / 事件
                    :ARG1-of (s47i3 / identity-91
                        :ARG2 (s47x22 / 爆炸-01
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op3 (s47x3 / 表示-01
        :ARG1 (s47x20 / 言-01
            :ARG0 (s47i2 / identity-91
                :ARG1 (s47x18 / 这)
                :ARG2 (s47x16 / 时机
                    :temporal-of (s47x17 / 演出-01
                        :aspect process))
                :polarity -
                :aspect state
                :quote s47x3)
            :ARG1 (s47p / person
                :refer-number plural
                :refer-person 1st)
            :aspect state)
        :medium (s47x15 / 声明-01
            :ARG0 s47x12
            :aspect performance)
        :quote s47x12
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48x / 献给-01
        :ARG0 (s48x4 / 球会)
        :ARG1 (s48x5 / 奖杯)
        :ARG2 (s48c / city
            :name (s48n / name
                :op1 "曼彻斯特市"))
        :temporal (s48x6 / 后
            :op1 (s48x7 / 夺冠-01
                :ARG0 (s48s / sports-organization
                    :name (s48n2 / name
                        :op1 "曼联"))
                :place (s48g / game
                    :name (s48n3 / name
                        :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48x2 / 捐出-01
        :ARG0 (s48a2 / and
            :op1 (s48s2 / sports-organization
                :name (s48n4 / name
                    :op1 "同城"
                    :op2 "劲旅"
                    :op3 "曼彻斯特城"
                    :op4 "足球"
                    :op5 "俱乐部"))
            :op2 s48s)
        :ARG1 (s48m / monetary-quantity
            :quant 1000000
            :unit (s48x10 / 英镑)
            :ARG1-of (s48x11 / 作为-01
                :ARG2 (s48x12 / 基金
                    :mod (s48x13 / 救助-01))
                :aspect state))
        :mod (s48x8 / 亦)
        :manner (s48x9 / 联手-01)
        :aspect performance)
    :op3 (s48x3 / 成为-01
        :ARG0 (s48a3 / and
            :op1 (s48x14 / 关键字
                :ARG1-of (s48i2 / identity-91
                    :ARG2 "ACITYUNITED"
                    :ARG1-of (s48i3 / identity-91
                        :ARG2 (s48x20 / 团结之城)))
                :possessor s48x12)
            :op2 (s48x15 / 作品
                :mod (s48x16 / 相关-01)
                :mod (s48x17 / 图文)
                :ARG1-of (s48x18 / 衍伸-01)))
        :ARG1 (s48x19 / 话题
            :mod (s48x21 / 大))
        :place (s48x22 / 网络
            :mod (s48x23 / 社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / but-91
        :ARG1 (s49h / have-reason-91
            :ARG1 (s49x / 震惊-01
                :ARG0 (s49i2 / individual-person
                    :name (s49n / name
                        :op1 "佩普"
                        :op2 "·"
                        :op3 "瓜迪奥拉")
                    :ARG1-of (s49h2 / have-org-role-91
                        :ARG2 (s49s / sports-organization
                            :name (s49n2 / name
                                :op1 "曼彻斯特城"
                                :op2 "足球"
                                :op3 "俱乐部队"))
                        :ARG3 (s49x4 / 教练
                            :mod (s49x5 / 总))))
                :temporal (s49x6 / 后
                    :op1 (s49x7 / 听闻-01
                        :ARG0 s49i2
                        :ARG1 (s49x8 / 事件
                            :ARG1-of (s49i3 / identity-91
                                :ARG2 (s49x9 / 爆炸案)
                                :aspect state))
                        :aspect performance))
                :degree intensifier
                :aspect state
                :mod (s49x38 / 相当))
            :ARG2 (s49x2 / 参与-01
                :ARG0 (s49p / person
                    :refer-number plural
                    :ARG1-of (s49h3 / have-rel-role-91
                        :ARG2 s49i2
                        :ARG3 (s49x10 / 妻儿)))
                :ARG1 (s49x13 / 演唱会
                    :temporal (s49x14 / 当晚)
                    :ARG1-of (s49i6 / implicit-argument
                        :ARG0 (s49i4 / individual-person
                            :name (s49n3 / name
                                :op1 "亚莉安娜"))
                        :aspect performance))
                :mod (s49x11 / 正好)
                :mod (s49x12 / 也)
                :aspect performance))
        :ARG2 (s49x3 / 得知-01
            :ARG0 s49i2
            :ARG2 (s49x15 / 安然无恙
                :ARG2-of (s49h4 / have-mod-91
                    :ARG1 s49p
                    :aspect state))
            :aspect state))
    :op2 (s49b3 / but-91
        :ARG1 (s49x16 / 表态-01
            :ARG0 s49s
            :ARG1 (s49x17 / 意见
                :mod (s49x18 / 后续)
                :topic (s49x19 / 问题
                    :ARG1-of (s49x20 / 相关-01
                        :ARG2 (s49x21 / 家庭))))
            :aspect performance
            :reason (s49x22 / 伤亡-01
                :ARG1-of (s49x23 / 造成-01
                    :ARG0 s49x9))))
    :op3 (s49b2 / but-91
        :ARG1 (s49x24 / 指定-02
            :ARG0 (s49x25 / 政府
                :place (s49x27 / 当地))
            :ARG1 (s49s2 / sports-facility
                :name (s49n4 / name
                    :op1 "阿提哈德"
                    :op2 "球场")
                :ARG1-of (s49i5 / identity-91
                    :ARG2 (s49x28 / 球场
                        :mod (s49x29 / 主))))
            :ARG2 (s49x26 / 中心
                :mod (s49x30 / 救难
                    :mod (s49x31 / 紧急)))
            :aspect state
            :purpose (s49x32 / 协助-02
                :ARG2 (s49x33 / 安顿-01
                    :ARG1 (s49x34 / 员
                        :ARG0-of (s49x35 / 伤-01
                            :reason s49x9))
                    :aspect performance)
                :aspect process)
            :temporal (s49x36 / 当晚
                :op1 (s49x37 / 事发-01
                    :aspect performance)))))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 取消-01
        :ARG0 (s50s / sports-organization
            :name (s50n / name
                :op1 "切尔西"
                :op2 "足球"
                :op3 "俱乐部")
            :ARG0-of (s50x6 / 拿下-01
                :ARG1 (s50x7 / 冠军
                    :mod (s50x8 / 总))
                :place (s50g / game
                    :name (s50n2 / name
                        :op1 "英格兰"
                        :op2 "超级"
                        :op3 "联赛"))
                :aspect performance
                :temporal (s50x26 / 甫))
            :ARG1-of (s50i2 / include-91
                :ARG2 (s50x9 / 球队
                    :part-of (s50x10 / 决赛)
                    :refer-number plural)))
        :ARG1 (s50x13 / 活动
            :mod (s50x14 / 庆祝-01
                :ARG1 (s50x16 / 夺冠-01))
            :manner (s50x15 / 游街-01)
            :ARG1-of (s50x17 / 预定-01
                :mod (s50x18 / 原本)
                :aspect performance))
        :reason (s50x3 / 事件
            :mod (s50x4 / 突发)
            :unit 1
            :mod (s50x5 / 此))
        :temporal (s50x11 / 前夕
            :op1 (s50x12 / 开赛-01
                :ARG0 (s50g2 / game
                    :name (s50n3 / name
                        :op1 "英格兰"
                        :op2 "足总杯"
                        :op3 "总决赛"))
                :aspect process))
        :aspect performance)
    :op2 (s50x2 / 投入-02
        :ARG0 s50s
        :ARG1 (s50x19 / 资源
            :ARG1-of (s50x24 / 预定-01
                :purpose (s50x23 / 庆祝-01
                    :aspect process)
                :mod (s50x25 / 原本)
                :aspect state))
        :ARG2 (s50x20 / 行列
            :part (s50x21 / 救助-01
                :aspect process)
            :part (s50x22 / 赈灾-01
                :aspect process))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 取消-01
    :ARG0 (s51s / sports-organization
        :name (s51n / name
            :op1 "阿森纳"
            :op2 "足球"
            :op3 "俱乐部")
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x4 / 队伍
                :mod (s51x5 / 决赛)
                :mod (s51x6 / 另)
                :quant 1)))
    :ARG1 (s51x2 / 活动
        :manner (s51x3 / 直播-01
            :aspect process)
        :ARG1-of (s51x7 / 举办-01
            :place (s51s2 / sports-facility
                :name (s51n2 / name
                    :op1 "酋长"
                    :op2 "球场")
                :ARG1-of (s51i3 / identity-91
                    :ARG2 (s51x8 / 主场
                        :possessor s51s)))
            :ARG1-of (s51x9 / 原订-01
                :aspect state)
            :aspect process))
    :reason (s51x10 / 因素
        :topic (s51x11 / 安全))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52x / 成为-01
    :ARG1 (s52s / sports-facility
        :name (s52n / name
            :op1 "千禧"
            :op2 "球场")
        :ARG1-of (s52i2 / identity-91
            :ARG2 (s52x2 / 场地
                :mod (s52x3 / 决赛)
                :place-of (s52e / event
                    :name (s52n2 / name
                        :op1 "2017"
                        :op2 "年"
                        :op3 "欧洲"
                        :op4 "冠军"
                        :op5 "联赛"
                        :op6 "决赛")))))
    :ARG2 (s52x4 / 比赛
        :mod (s52x5 / 足球)
        :ord (s52o / ordinal-entity
            :value 1
            :unit (s52x6 / 个))
        :ARG0-of (s52x7 / 封闭-01
            :ARG1 (s52x8 / 顶棚)
            :ARG1-of (s52h / have-reason-91
                :ARG2 (s52a / and
                    :op1 (s52x9 / 音乐会)
                    :op2 (s52x10 / 球赛
                        :mod (s52x11 / 橄榄)))
                :polarity -)
            :aspect performance))
    :aspect performance
    :reason (s52x12 / 事件
        :mod (s52x13 / 此)
        :quant 1))

# ::snt 53
# sentence level graph:
(s53x / 写道-01
    :ARG0 (s53i2 / individual-person
        :name (s53n / name
            :op1 "亚莉安娜"))
    :ARG1 (s53a / and
        :op1 (s53x2 / 碎-01
            :ARG0 (s53x3 / 心)
            :aspect state
            :quote s53x)
        :op2 (s53x4 / 觉得-01
            :ARG1 (s53x5 / 抱歉-01
                :quote s53x
                :aspect state)
            :manner (s53x6 / 打从心底)
            :aspect state)
        :op3 (s53x7 / 不知-01
            :ARG1 (s53x8 / 说-01
                :ARG1 (s53u / umr-unknown)
                :quote s53x
                :aspect process)
            :aspect state))
    :ARG2 (s53c / cultural-artifact
        :name (s53n2 / name
            :op1 "推特"))
    :temporal (s53i / implicit-argument
        :op1 (s53t / temporal-quantity
            :quant (s53x9 / 几)
            :unit (s53x10 / 小时)
            :temporal (s53x11 / 后
                :op1 (s53x12 / 事发-01
                    :ARG0 (s53i3 / implicit-argument)
                    :aspect performance
                    :modal-strength full-affirmative))))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x / 确定-01
        :ARG1 (s54x2 / 公司
            :mod (s54x3 / 唱片))
        :ARG2 (s54x4 / 取消-01
            :ARG1 (s54x5 / 演出-01
                :ARG1 (s54x6 / 场次
                    :part (s54e / event
                        :name (s54n / name
                            :op1 "危险"
                            :op2 "尤物"
                            :op3 "世界"
                            :op4 "巡回"))
                    :place (s54c / continent
                        :name (s54n2 / name
                            :op1 "欧洲")))
                :aspect process)
            :aspect performance)
        :aspect state
        :temporal (s54x11 / 其后))
    :op2 (s54x7 / 让-02
        :ARG0 s54x2
        :ARG1 (s54i2 / individual-person
            :name (s54n3 / name
                :op1 "亚莉安娜"))
        :ARG2 (s54a2 / and
            :op1 (s54x8 / 返回-01
                :ARG0 s54i2
                :ARG1 (s54x10 / 家
                    :place (s54s / state
                        :name (s54n4 / name
                            :op1 "佛罗里达"
                            :op2 "州")
                        :place (s54c2 / country
                            :name (s54n5 / name
                                :op1 "美国"))))
                :aspect performance)
            :op2 (s54x9 / 休息-01
                :ARG0 s54i2
                :aspect performance))
        :aspect performance
        :mod (s54x12 / 先)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x / 搭乘-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "亚莉安娜")
            :ARG2-of (s55x3 / 拍到-01
                :ARG0 (s55x4 / 媒体)
                :aspect performance))
        :ARG1 (s55x5 / 飞机
            :mod (s55x6 / 私人))
        :temporal (s55d / date-entity
            :timezone (s55x7 / 下午)
            :day (s55x8 / 翌日))
        :aspect performance)
    :op2 (s55x2 / 抵-02
        :ARG0 s55i2
        :ARG1 (s55s / state
            :name (s55n2 / name
                :op1 "佛州"))
        :aspect performance)
    :op3 (s55h / have-mod-91
        :ARG1 (s55x9 / 神情
            :possessor s55i2)
        :ARG2 (s55x10 / 憔悴)
        :aspect state)
    :op4 (s55h2 / have-mod-91
        :ARG1 (s55x11 / 眼睛
            :part-of s55i2)
        :ARG2 (s55x12 / 浮肿)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56x / 发表-01
    :ARG0 (s56i2 / individual-person
        :name (s56n / name
            :op1 "亚莉安娜"))
    :ARG1 (s56x2 / 声明-01
        :ARG0 s56i2
        :ARG1 (s56a / and
            :op1 (s56x3 / 愿意-01
                :ARG0 s56i2
                :ARG1 (s56x5 / 支付-01
                    :ARG1 (s56x6 / 费用
                        :mod (s56x7 / 丧葬
                            :mod (s56x8 / 粉丝
                                :ARG0-of (s56x9 / 遇难-01
                                    :aspect state
                                    :quote s56x2)
                                :mod (s56x10 / 所有))))
                    :aspect process
                    :quote s56x2)
                :aspect state
                :quote s56x2)
            :op2 (s56x4 / 举办-01
                :ARG1 (s56x11 / 追思-01
                    :ARG1 s56x8
                    :aspect performance
                    :quote s56x2)
                :aspect performance
                :quote s56x2))
        :aspect performance)
    :aspect performance
    :temporal (s56i3 / implicit-predicate
        :op1 (s56t / temporal-quantity
            :quant 3
            :unit (s56x12 / 天)
            :temporal-of (s56x13 / 后
                :op1 (s56x14 / 事发-01
                    :aspect performance)))))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 宣布-01
        :ARG0 (s57x2 / 公司
            :mod (s57x3 / 唱片))
        :ARG1 (s57x4 / 照常-01
            :ARG0 (s57x5 / 举行-01
                :ARG1 (s57a2 / and
                    :op1 (s57x6 / 演唱会
                        :place (s57x7 / 国家
                            :mod (s57c / continent
                                :name (s57n / name
                                    :op1 "欧洲")))
                        :mod (s57x8 / 部分))
                    :op2 (s57x9 / 巡回-01
                        :ARG1 (s57c2 / continent
                            :name (s57n2 / name
                                :op1 "亚洲"))
                        :aspect process
                        :quote s57x))
                :aspect process
                :quote s57x)
            :aspect state
            :quote s57x)
        :aspect performance))

# ::snt 58
# sentence level graph:
(s58x / 宣布-01
    :ARG0 (s58i2 / individual-person
        :name (s58n / name
            :op1 "亚莉安娜"))
    :ARG1 (s58a / and
        :op1 (s58x2 / 重返-01
            :ARG0 s58i2
            :ARG1 (s58x4 / 地
                :place-of (s58x5 / 发生-01
                    :ARG0 (s58x6 / 事故)
                    :aspect performance
                    :quote s58x)
                :ARG1-of (s58i3 / identity-91
                    :ARG2 (s58c / city
                        :name (s58n2 / name
                            :op1 "曼彻斯特")
                        :mod (s58c2 / country
                            :name (s58n3 / name
                                :op1 "英国")))))
            :aspect performance
            :quote s58x)
        :op2 (s58x3 / 举行-01
            :ARG0 s58i2
            :ARG1 (s58e / event
                :name (s58n4 / name
                    :op1 "公益"
                    :op2 "演唱会"
                    :op3 "One"
                    :op4 "Love"
                    :op5 "Manchester"))
            :aspect performance
            :quote s58x))
    :temporal (s58d / date-entity
        :month 5
        :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59x / 宣布-01
        :ARG1 (s59x2 / 举行-01
            :ARG1 (s59x5 / 演唱会
                :mod (s59x6 / 公益))
            :temporal (s59d2 / date-entity
                :month 6
                :day 4)
            :place (s59s / sports-facility
                :name (s59n / name
                    :op1 "老"
                    :op2 "特拉福德"
                    :op3 "板球场"))
            :aspect performance
            :quote s59x)
        :temporal (s59d / date-entity
            :month 5
            :day 30)
        :aspect performance)
    :op2 (s59x3 / 包括-01
        :ARG0 (s59x7 / 艺人
            :ARG0-of (s59x8 / 演出-01
                :ARG0-of (s59x9 / 共同-01
                    :aspect state
                    :quote s59x)
                :aspect performance
                :quote s59x))
        :ARG1 (s59a2 / and
            :op1 (s59i2 / individual-person
                :name (s59n2 / name
                    :op1 "凯蒂"
                    :op2 "·"
                    :op3 "佩芮"))
            :op2 (s59i4 / individual-person
                :name (s59n4 / name
                    :op1 "麦莉"
                    :op2 "·"
                    :op3 "希拉"))
            :op3 (s59s2 / social-group
                :name (s59n5 / name
                    :op1 "酷玩"
                    :op2 "乐团"))
            :op4 (s59i3 / individual-person
                :name (s59n3 / name
                    :op1 "小"
                    :op2 "贾斯汀"))
            :op5 (s59i5 / individual-person
                :name (s59n6 / name
                    :op1 "亚瑟小子"))
            :op6 (s59i6 / individual-person
                :name (s59n8 / name
                    :op1 "奈尔"
                    :op2 "·"
                    :op3 "霍兰"))
            :op7 (s59i7 / individual-person
                :name (s59n9 / name
                    :op1 "菲瑞"
                    :op2 "·"
                    :op3 "威廉斯"))
            :op8 (s59s3 / social-group
                :name (s59n7 / name
                    :op1 "黑眼"
                    :op2 "豆豆"))
            :op9 (s59s4 / social-group
                :name (s59n10 / name
                    :op1 "接招"
                    :op2 "合唱团")))
        :aspect state
        :quote s59x)
    :op3 (s59x4 / 超过-01
        :ARG0 (s59x10 / 资金
            :ARG1-of (s59x11 / 募得-01
                :aspect performance
                :quote s59x))
        :ARG1 (s59m / monetary-quantity
            :value 2500000
            :unit (s59x12 / 美元))
        :aspect state
        :quote s59x))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60x / 表达-01
        :ARG0 (s60a2 / and
            :op1 (s60x9 / 领导人
                :mod (s60x7 / 国
                    :quant (s60x10 / 多)))
            :op2 (s60x8 / 政府
                :mod s60x7))
        :ARG1 (s60x3 / 慰问-01
            :aspect performance)
        :aspect performance)
    :op2 (s60x2 / 包括-01
        :ARG1 (s60a3 / and
            :op1 (s60c / country
                :name (s60n / name
                    :op1 "亚美尼亚"))
            :op2 (s60c2 / country
                :name (s60n2 / name
                    :op1 "澳大利亚"))
            :op3 (s60c3 / country
                :name (s60n3 / name
                    :op1 "亚塞拜然"))
            :op4 (s60c4 / country
                :name (s60n4 / name
                    :op1 "比利时"))
            :op5 (s60c5 / country
                :name (s60n5 / name
                    :op1 "加拿大"))
            :op6 (s60c6 / country
                :name (s60n6 / name
                    :op1 "中国"))
            :op7 (s60c7 / country
                :name (s60n7 / name
                    :op1 "法国"))
            :op8 (s60c8 / country
                :name (s60n8 / name
                    :op1 "德国"))
            :op9 (s60c9 / country
                :name (s60n9 / name
                    :op1 "希腊"))
            :op10 (s60c10 / country
                :name (s60n10 / name
                    :op1 "匈牙利"))
            :op11 (s60c11 / country
                :name (s60n11 / name
                    :op1 "印度"))
            :op12 (s60c12 / country
                :name (s60n12 / name
                    :op1 "伊朗"))
            :op13 (s60c13 / country
                :name (s60n13 / name
                    :op1 "以色列"))
            :op14 (s60c14 / country
                :name (s60n14 / name
                    :op1 "日本"))
            :op15 (s60c15 / country
                :name (s60n15 / name
                    :op1 "肯亚"))
            :op16 (s60c16 / country
                :name (s60n16 / name
                    :op1 "马来西亚"))
            :op17 (s60c17 / country
                :name (s60n17 / name
                    :op1 "荷兰"))
            :op18 (s60c18 / country
                :name (s60n18 / name
                    :op1 "挪威"))
            :op19 (s60c19 / country
                :name (s60n19 / name
                    :op1 "巴勒斯坦"))
            :op20 (s60c20 / country
                :name (s60n20 / name
                    :op1 "菲律宾"))
            :op21 (s60c21 / country
                :name (s60n21 / name
                    :op1 "俄罗斯"))
            :op22 (s60c22 / country
                :name (s60n22 / name
                    :op1 "新加坡"))
            :op23 (s60c23 / country
                :name (s60n23 / name
                    :op1 "西班牙"))
            :op24 (s60c24 / country
                :name (s60n24 / name
                    :op1 "瑞典"))
            :op25 (s60c25 / country
                :name (s60n25 / name
                    :op1 "美国")))
        :aspect state))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :before s1d)
        (s2x :overlap s2x2)
        (s2x :after s2x5)
        (s2x :after s2x8)
        (s1x :after s2x)
        (s2d :overlap s2x)
        (document-creation-time :before s2d)
        (s3d :overlap s3x)
        (s3d :overlap s3x4)
        (s3d :overlap s3x)
        (document-creation-time :before s3d)
        (document-creation-time :before s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x10)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x14)
        (s4x10 :after s5x)
        (s5x :overlap s5x2)
        (s5x2 :before s5x7)
        (s5x7 :overlap s5x8)
        (document-creation-time :after s6i2)
        (s6i2 :overlap s6x)
        (s6x :after s6x3)
        (s6x :after s6x4)
        (s6x :after s6h)
        (s6i2 :overlap s6i3)
        (s6i3 :overlap s6x7)
        (s6x7 :before s6x11)
        (document-creation-time :before s6d)
        (s7x :before s7x3)
        (s7x3 :before s7x5)
        (s7x :before s7x6)
        (s7x6 :overlap s7x8)
        (s6x7 :after s7x)
        (s8x5 :before s8x4)
        (document-creation-time :overlap s8x)
        (s6x7 :after s9x)
        (s9x :overlap s9x6)
        (s9x6 :after s9x8)
        (s9x8 :overlap s9x10)
        (s9x8 :overlap s9x13)
        (s9x13 :before s9x15)
        (s9x13 :overlap s9i2)
        (s9i2 :overlap s9i3)
        (s9i3 :before s9x3)
        (document-creation-time :before s10x)
        (document-creation-time :before s11x)
        (s11x :before s11x4)
        (s11x :overlap s11i3)
        (s11x :before s11x8)
        (s11x8 :overlap s11x10)
        (document-creation-time :before s12x)
        (s12x :after s12x2)
        (s12x2 :overlap s12x9)
        (s12x9 :overlap s12x10)
        (document-creation-time :before s12x4)
        (s12x4 :overlap s12i3)
        (s12i3 :overlap s12i4)
        (document-creation-time :before s12d)
        (s12x4 :after s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x2)
        (s13x2 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s15d :overlap s15x)
        (document-creation-time :before s15d)
        (s15x :after s15x4)
        (s15x4 :before s15x5)
        (s15x5 :overlap s15x8)
        (s15x4 :after s15x9)
        (s15x9 :overlap s15x10)
        (s15x10 :before s15x14)
        (s16d :overlap s16x)
        (document-creation-time :before s16d)
        (s16x :overlap s16x2)
        (s16x2 :after s16x3)
        (document-creation-time :before s17x)
        (s17x :before s17x4)
        (document-creation-time :before s18x)
        (s18x :overlap s18x6)
        (s18x6 :overlap s18x2)
        (s18x2 :overlap s18x3)
        (document-creation-time :before s19x4)
        (s19x4 :overlap s19x)
        (document-creation-time :before s20x)
        (s20x :overlap s20x5)
        (s20x5 :overlap s20x2)
        (s20x2 :overlap s20x3)
        (s20x3 :before s20x14)
        (s20x14 :overlap s20x17)
        (document-creation-time :before s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (s21x7 :before s21x8)
        (s21x8 :before s21x10)
        (s21x10 :overlap s21x13)
        (document-creation-time :before s22x)
        (s22x :overlap s22x11)
        (s22x11 :before s22x12)
        (s22x12 :overlap s22x14)
        (s22x12 :overlap s22h)
        (s22x11 :before s22x5)
        (s22x5 :overlap s22x7)
        (s22x7 :before s22x8)
        (document-creation-time :before s23x)
        (s23x :after s23x9)
        (s23x9 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (s24d :overlap s24x)
        (s24d2 :overlap s24x2)
        (document-creation-time :before s24d)
        (document-creation-time :before s24d2)
        (s24x :after s24x2)
        (document-creation-time :before s25x)
        (s25x :before s25x2)
        (s25x2 :after s25x6)
        (s25x2 :overlap s25x3)
        (s25x3 :overlap s25x4)
        (s25x4 :overlap s25x8)
        (s25x8 :after s25x10)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (s26x4 :before s26x7)
        (s26x :before s26x3)
        (s26x3 :overlap s26x12)
        (document-creation-time :before s27h)
        (s27h :overlap s27x2)
        (s27x2 :before s27x6)
        (s27x6 :overlap s27x7)
        (s28x :before s28x8)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x3)
        (s28x3 :before s28x16)
        (s28x3 :before s28x12)
        (s28x12 :overlap s28x13)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x4)
        (s30x4 :overlap s30x5)
        (s30x5 :before s30x6)
        (s30x6 :before s30x12)
        (s30x6 :after s30x17)
        (s30x6 :before s30x32)
        (s30x :overlap s30x20)
        (s30x20 :overlap s30x22)
        (s30x20 :overlap s30x23)
        (s30x23 :overlap s30x24)
        (s30x24 :overlap s30x25)
        (s30x25 :before s30x28)
        (s30x :overlap s31x)
        (s31x :overlap s31x3)
        (s31x :before s31x4)
        (s32x :before s32x4)
        (s32x :overlap s32x10)
        (s32x10 :overlap s32x11)
        (s32x11 :overlap s32x12)
        (s32x12 :overlap s32x13)
        (s32x :overlap s32x2)
        (s32x2 :overlap s32x15)
        (s32x15 :overlap s32x16)
        (document-creation-time :before s33x)
        (s33x :overlap s33x2)
        (s33x :overlap s33x3)
        (s33x3 :overlap s33x6)
        (s33x6 :before s33x8)
        (s33x :before s33x14)
        (s33x14 :before s33x20)
        (s33x20 :before s33x21)
        (s33x20 :overlap s33x23)
        (s33x23 :overlap s33x24)
        (s33x20 :before s33x28)
        (s33x20 :before s33x30)
        (s34d :overlap s34x)
        (document-creation-time :before s34d)
        (s34x :overlap s34x8)
        (s34x :after s34x2)
        (s34x2 :overlap s34x4)
        (s34x :after s35x)
        (s35x :before s35x4)
        (document-creation-time :before s36x)
        (s36x :overlap s36x9)
        (document-creation-time :before s37x)
        (s37x :before s37x7)
        (s37x :after s38x)
        (s38x :before s38x6)
        (s38x :overlap s38x12)
        (s38x :after s38x7)
        (s38x7 :after s38x8)
        (s37x7 :before s39x)
        (s39x :overlap s39x6)
        (s39x :before s39x2)
        (s39x2 :before s39x3)
        (s39x3 :overlap s39x4)
        (document-creation-time :before s40x)
        (s40x :after s40x2)
        (document-creation-time :before s41x)
        (s41x :overlap s41x2)
        (s41x2 :before s41x9)
        (s41x9 :before s41x11)
        (s41x2 :after s42x)
        (s42x :after s42x2)
        (s42x7 :overlap s42x)
        (document-creation-time :before s43x)
        (document-creation-time :before s43d)
        (s43x :overlap s43x2)
        (document-creation-time :before s44x)
        (s44x :overlap s44x2)
        (s44x2 :before s44x5)
        (document-creation-time :before s45x)
        (s45x :before s45x15)
        (s45x :overlap s45x2)
        (s45x2 :overlap s45x9)
        (s45x9 :overlap s45x10)
        (s45x10 :overlap s45x12)
        (s45x2 :after s45x3)
        (s45x3 :overlap s45e)
        (s45e :overlap s45x22)
        (s45x22 :overlap s45x23)
        (s45x23 :overlap s45x26)
        (s45x3 :overlap s45x4)
        (s45x4 :overlap s45x28)
        (document-creation-time :before s46x)
        (s46x :overlap s46x6)
        (s46x :before s46x9)
        (s46x :overlap s46x2)
        (s46x2 :overlap s46x11)
        (s46x2 :overlap s46x3)
        (s46x3 :overlap s46x15)
        (s46x15 :overlap s46x4)
        (s46x4 :overlap s46x21)
        (s46x21 :before s46x23)
        (document-creation-time :before s46d)
        (s46x9 :before s47x)
        (s47x :after s47x6)
        (s47x6 :overlap s47x9)
        (s47x :after s47x4)
        (s47x4 :overlap s47x5)
        (document-creation-time :before s47x2)
        (s47x2 :overlap s47x14)
        (s47x14 :overlap s3x2)
        (s3x2 :overlap s47x303)
        (s47x2 :before s47x11)
        (s47x11 :before s47x22)
        (s47x2 :overlap s47x3)
        (s47x3 :overlap s47x18)
        (s47x3 :overlap s47x15)
        (s48x :after s48x7)
        (s48x :overlap s48x2)
        (s48x2 :overlap s48x11)
        (s48x11 :overlap s48x13)
        (document-creation-time :before s48x3)
        (s48x3 :overlap s48x16)
        (s48x16 :overlap s48x18)
        (document-creation-time :before s49x)
        (s49x :before s49x7)
        (s49x :before s49x2)
        (s49x2 :after s49x3)
        (s49x2 :after s49x3)
        (s49x3 :overlap s49h4)
        (s49x3 :after s49x16)
        (s49x16 :overlap s49x20)
        (s49x16 :before s49x22)
        (s49x22 :overlap s49x23)
        (document-creation-time :before s49x24)
        (s49x24 :after s49x32)
        (s49x32 :overlap s49x33)
        (s49x33 :before s49x35)
        (s49x24 :before s49x37)
        (document-creation-time :before s50x)
        (s50x :before s50x6)
        (s50x :overlap s50x14)
        (s50x14 :before s50x16)
        (s50x14 :overlap s50x15)
        (s50x15 :before s50x17)
        (s50x :after s50x12)
        (s50x :overlap s50x2)
        (s50x2 :before s50x24)
        (s50x24 :after s50x23)
        (s50x2 :overlap s50x21)
        (s50x21 :overlap s50x22)
        (document-creation-time :before s51x)
        (s51x :overlap s51x3)
        (s51x3 :overlap s51x7)
        (s51x7 :before s51x9)
        (document-creation-time :before s52x)
        (s52x :overlap s52x7)
        (document-creation-time :before s53x)
        (s53x :overlap s53x2)
        (s53x2 :overlap s53x4)
        (s53x4 :overlap s53x7)
        (s53x :before s53x12)
        (document-creation-time :before s54x)
        (s54x :overlap s54x4)
        (s54x4 :after s54x5)
        (s54x :overlap s54x7)
        (s54x7 :overlap s54x8)
        (s54x8 :overlap s54x9)
        (document-creation-time :before s55x)
        (s55x :overlap s55x3)
        (s55x :after s55x2)
        (s55x2 :overlap s55h)
        (s55h :overlap s55h2)
        (document-creation-time :before s55d)
        (document-creation-time :before s57x)
        (s57x :after s57x4)
        (s57x4 :overlap s57x5)
        (s57x5 :overlap s57x9)
        (document-creation-time :before s58d)
        (s58d :overlap s58x)
        (s58x :after s58x2)
        (s58x2 :before s58x5)
        (s58x :overlap s58x3)
        (s59d :overlap s59x)
        (s59d2 :overlap s59x2)
        (s59d2 :before s59d)
        (s59x2 :overlap s59x3)
        (s59x3 :overlap s59x8)
        (s59x8 :overlap s59x9)
        (document-creation-time :before s59x4)
        (document-creation-time :before s59d)
        (s59x4 :overlap s59x11)
        (document-creation-time :before s60x)
        (s60x :overlap s60x2))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6h)
        (author :full-affirmative s6x)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6i3)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x15)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x3)
        (root :modal author)
        (author :full-negative s10x)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11i3)
        (author :full-affirmative s11x10)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x2)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i4)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x4)
        (root :modal author)
        (s13x3 :full-affirmative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x3)
        (s13x3 :full-negative s13x8)
        (s13x3 :full-negative s13x9)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x3)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x10)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x9)
        (root :modal author)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x3)
        (root :modal author)
        (author :full-affirmative s19i6)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x14)
        (author :full-affirmative s20x3)
        (author :neutral-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x7)
        (author :full-affirmative s21x15)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (s21x9 :full-affirmative s21x4)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x19)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x8)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x10)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x14)
        (author :full-affirmative s22x12)
        (author :neutral-affirmative s22x11)
        (author :neutral-affirmative s22x8)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (s22x2 :full-affirmative s22x)
        (s22x :unspecified s22x11)
        (author :neutral-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x4)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (root :modal author)
        (author :full-affirmative s25x6)
        (author :neutral-affirmative s25x2)
        (author :neutral-affirmative s25x3)
        (author :full-affirmative s25x10)
        (author :neutral-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x8)
        (root :modal author)
        (author :full-affirmative s26x4)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x12)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x7)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x17)
        (author :neutral-affirmative s28x12)
        (author :full-affirmative s28x20)
        (author :full-affirmative s28x18)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x2)
        (author :neutral-affirmative s28x16)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (root :modal author)
        (author :neutral-affirmative s29x4)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (s30i2 :full-affirmative s30x5)
        (author :full-affirmative s30x12)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x19)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x17)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x6)
        (author :full-affirmative s30x32)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x4)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x22)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x28)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x25)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x24)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x23)
        (author :full-affirmative s30x20)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x)
        (author :full-affirmative s30i2)
        (root :modal author)
        (s31p :full-affirmative s31x4)
        (author :full-negative s31x3)
        (author :full-negative s31p)
        (author :full-affirmative s31x)
        (author :full-affirmative s31p)
        (root :modal author)
        (s32x6 :full-affirmative s32x4)
        (author :full-affirmative s32x13)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x12)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x11)
        (author :full-affirmative s32x10)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x16)
        (author :full-affirmative s32x15)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x6)
        (root :modal author)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x2)
        (s33x2 :full-affirmative s33x6)
        (author :full-affirmative s33x8)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x3)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x21)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x23)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x28)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x30)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x14)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x34)
        (author :full-affirmative s33x2)
        (author :neutral-negative s33x36)
        (author :neutral-negative s33x2)
        (author :full-affirmative s33x15)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33x2)
        (root :modal author)
        (author :neutral-affirmative s34x8)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34x8)
        (root :modal author)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x7)
        (author :full-affirmative s36x9)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x6)
        (author :full-affirmative s38x12)
        (author :full-affirmative s38x)
        (author :full-affirmative s38x7)
        (author :full-affirmative s38x8)
        (root :modal author)
        (author :full-affirmative s39x7)
        (author :full-affirmative s39x6)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x4)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x)
        (s39x :unspecified s39x6)
        (author :full-affirmative s39s)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x3)
        (s39x3 :unspecified s39x4)
        (author :full-affirmative s39s)
        (root :modal author)
        (author :full-affirmative s40h)
        (author :full-affirmative s40i3)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x)
        (root :modal author)
        (s41i3 :full-affirmative s41x5)
        (author :full-affirmative s41x11)
        (author :full-affirmative s41x9)
        (author :full-affirmative s41x2)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42x)
        (s42p :full-affirmative s42x2)
        (author :full-affirmative s42p)
        (root :modal author)
        (author :neutral-affirmative s43x4)
        (author :neutral-affirmative s43x6)
        (s43x6 :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x6)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44i2 :full-affirmative s44x2)
        (author :full-affirmative s44x5)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (root :modal author)
        (author :full-affirmative s45x15)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x)
        (author :full-affirmative s45x5)
        (s45x5 :full-affirmative s45x12)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x9)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x5)
        (author :neutral-affirmative s45x26)
        (author :neutral-affirmative s45x5)
        (s45x5 :neutral-affirmative s45x23)
        (author :neutral-affirmative s45x22)
        (author :neutral-affirmative s45x5)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x3)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x28)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x4)
        (author :full-affirmative s45x5)
        (root :modal author)
        (author :full-affirmative s46x6)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x9)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x11)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x15)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x3)
        (author :full-affirmative s46s)
        (s46s :full-affirmative s46x23)
        (author :full-affirmative s46x21)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x4)
        (author :full-affirmative s46s)
        (author :full-affirmative s46i6)
        (author :full-affirmative s46i3)
        (author :full-affirmative s46i2)
        (root :modal author)
        (author :full-affirmative s47x9)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x8)
        (author :full-affirmative s47s)
        (author :full-negative s47x6)
        (author :full-negative s47s)
        (author :neutral-affirmative s47x5)
        (author :neutral-affirmative s47s)
        (author :neutral-affirmative s47x4)
        (author :neutral-affirmative s47s)
        (author :full-affirmative s47x)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x303)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x302)
        (author :full-affirmative s47s)
        (author :full-negative s47x300)
        (author :full-negative s47s)
        (s47s :full-affirmative s47x14)
        (author :full-affirmative s47x11)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47s)
        (author :full-negative s47x18)
        (author :full-negative s47s)
        (s47s :full-negative s47i2)
        (s47s :full-affirmative s47x15)
        (author :full-affirmative s47x3)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x22)
        (author :full-affirmative s47i3)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48x3)
        (root :modal author)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x)
        (author :full-affirmative s49i6)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49h4)
        (author :full-affirmative s49x3)
        (author :full-negative s49x16)
        (author :full-affirmative s49x24)
        (author :full-affirmative s49x33)
        (author :full-affirmative s49x32)
        (author :full-affirmative s49x37)
        (root :modal author)
        (author :full-affirmative s50x6)
        (author :full-affirmative s50x17)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x12)
        (author :full-affirmative s50x)
        (author :full-affirmative s50x23)
        (author :full-affirmative s50x24)
        (author :full-affirmative s50x21)
        (author :full-affirmative s50x22)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51x9)
        (author :full-affirmative s51x7)
        (author :full-affirmative s51x)
        (root :modal author)
        (author :full-affirmative s52x7)
        (author :full-affirmative s52x)
        (root :modal author)
        (s53i2 :full-affirmative s53x2)
        (author :full-affirmative s53x5)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x4)
        (author :full-affirmative s53x8)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x7)
        (author :full-affirmative s53x)
        (author :full-affirmative s53i2)
        (root :modal author)
        (author :full-affirmative s54x5)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-affirmative s54x8)
        (author :full-affirmative s54x9)
        (author :full-affirmative s54x7)
        (root :modal author)
        (author :full-affirmative s55x3)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55h)
        (author :full-affirmative s55h2)
        (root :modal author)
        (s56i2 :full-affirmative s56x9)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x11)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x14)
        (root :modal author)
        (s57x2 :full-affirmative s57x9)
        (author :full-affirmative s57x5)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (s58i2 :full-affirmative s58x5)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x3)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x)
        (author :full-affirmative s58i2)
        (root :modal author)
        (s59x7 :full-affirmative s59x2)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x9)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x8)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x3)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x11)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x4)
        (author :full-affirmative s59x7)
        (root :modal author)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60x)
        (author :full-affirmative s60x2))
    :coref ((s1x2 :same-entity s2x3)
        (s2x :same-event s3x)
        (s1i2 :same-entity s3i3)
        (s2x3 :same-entity s3s)
        (s3x3 :same-entity s4x11)
        (s3x :same-event s4x10)
        (s4x10 :same-event s5x4)
        (s4x10 :same-event s5x7)
        (s5x4 :same-event s6x)
        (s5x4 :same-event s6x7)
        (s6x7 :same-event s7x5)
        (s6x3 :same-event s7x3)
        (s7x3 :same-event s8x5)
        (s6x7 :same-event s8x4)
        (s3i3 :same-entity s10i2)
        (s3x :same-event s10x3)
        (s8x3 :same-entity s11x3)
        (s11i2 :same-entity s12p)
        (s11i2 :same-entity s13p)
        (s13p2 :same-entity s14i2)
        (s14i2 :same-entity s15i2)
        (s15i2 :same-entity s16i2)
        (s12c4 :same-entity s18c)
        (s12x11 :subset-of s19x6)
        (s19i7 :same-entity s20x16)
        (s20x16 :same-entity s21i2)
        (s21i2 :same-entity s22p)
        (s5x7 :same-event s22x14)
        (s21i2 :same-entity s22x13)
        (s22c :same-entity s23c5)
        (s17x2 :subset-of s24x3)
        (s12x11 :subset-of s24x7)
        (s22x14 :same-event s24x5)
        (s24x7 :same-entity s25x5)
        (s24x4 :same-entity s25i2)
        (s4x11 :same-entity s25s)
        (s3x :same-event s25x10)
        (s25x6 :same-event s25x10)
        (s24c :same-entity s25c)
        (s3x :same-event s26x7)
        (s26x7 :same-event s27x7)
        (s25i2 :same-entity s27x5)
        (s27x6 :same-event s28x8)
        (s27x5 :same-entity s28x7)
        (s27x7 :same-event s28x13)
        (s25s :same-entity s28x11)
        (s28x7 :same-entity s30x27)
        (s28x7 :same-entity s30i3)
        (s30x :same-event s32i2)
        (s26x4 :same-event s33x8)
        (s25x9 :same-event s33x11)
        (s26x2 :same-entity s33x9)
        (s20c :same-entity s33c4)
        (s3s :same-event s36x10)
        (s33c4 :same-entity s36c)
        (s30x32 :same-event s37x7)
        (s36x10 :same-event s37x5)
        (s37x3 :same-entity s38x5)
        (s37x2 :same-entity s38x9)
        (s28x11 :same-entity s39x8)
        (s39s :same-entity s39x5)
        (s33x11 :same-event s40x4)
        (s3x :same-event s41x3)
        (s33x27 :same-entity s41x10)
        (s33x28 :same-event s41x11)
        (s3x :same-event s44x6)
        (s44x6 :same-event s45x15)
        (s45x2 :same-event s45x18)
        (s44x6 :same-event s45i2)
        (s7x3 :same-event s46x23)
        (s46s2 :same-entity s47s)
        (s46x9 :same-event s47x20)
        (s46x24 :same-event s47x21)
        (s36c :same-entity s48c)
        (s47s :same-entity s48s)
        (s46g :same-event s48g)
        (s48s :same-entity s49s)
        (s47x21 :same-event s49x8)
        (s37x5 :same-event s49x13)
        (s10i2 :same-entity s49i4)
        (s47x22 :same-event s49x37)
        (s49x9 :same-event s50x3)
        (s49x8 :same-event s50x3)
        (s50x3 :same-event s52x12)
        (s1i2 :same-entity s53i2)
        (s52x12 :same-event s53i3)
        (s53i2 :same-entity s54i2)
        (s54i2 :same-entity s55i2)
        (s55i2 :same-entity s56i2)
        (s49x37 :same-event s56x14)
        (s54x2 :same-entity s57x2)
        (s56i2 :same-entity s58i2)
        (s20c :same-entity s58c)))

### Differences between run 1 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: identity-91 :aspect state
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: and :cause 爆炸-01
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 and; have-cause-91 :ARG2 爆炸-01; have-cause-91 :aspect state
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 区域 :mod 体育场; 临近-01 :ARG0 show; show; show :name name; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person
  you have, the gold does not: 区域 :part 体育场; 临近-01 :ARG0 event; event; event :name name; event :possessor individual-person
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 达-01 :degree intensifier; and :op2 离开-01; 离开-01 :aspect activity; and :op3 聚集-01; 聚集-01 :aspect state; 购买-01 :aspect activity
  you have, the gold does not: and :op2 and; and; and :op1 离开-01; 离开-01 :aspect process; and :op2 聚集-01; 购买-01 :ARG0 人士; 购买-01 :aspect performance; 聚集-01 :aspect process
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖
  you have, the gold does not: 宣布-01 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; 袭击-01 :aspect performance
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91 :ARG2 惨重-01; 惨重-01; have-degree-91 :aspect state; have-degree-91 :range 以来; 以来 :op1 event ... (14 more)
  you have, the gold does not: thing :refer-person 3rd; have-degree-91 :ARG1 袭击-01; have-degree-91 :ARG2 惨重; 惨重; 袭击-01 :temporal 以来; 以来 :op1 爆炸-01; 爆炸-01; 爆炸-01 :mod 七七; 七七; 爆炸-01 :place city; 爆炸-01 :aspect performance; 袭击-01 :mod 首起; 首起; city ... (11 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 受伤-01 :ARG0 人; 声称-01 :aspect performance
  you have, the gold does not: 爆炸-01 :aspect performance; 受伤-01 :ARG1 人; 人 :mod 另有; 另有; 声称-01 :aspect state
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: and; and :op1 派遣-01; 赶往-01 :ARG0 s9x4; s9x4; and :op2 护送-01; 护送-01 :ARG0 救护车; 到-01 :ARG0 人; 医院 :place 当地; and :op3 救治-01; 救治-01 :ARG0 救护车; 轻伤-01 :ARG0 者; 轻伤-01; 轻伤-01 :aspect state; 救治-01 :aspect endeavor ... (3 more)
  you have, the gold does not: consecutive; consecutive :op1 派遣-01; 赶往-01 :ARG0 救护车; consecutive :op2 护送-01; 护送-01 :ARG0 organization; 医院 :mod 当地; consecutive :op3 救治-01; 救治-01 :ARG0 organization; 伤-01 :manner 轻; 轻; 伤-01 :aspect state; 救治-01 :aspect performance; consecutive :op4 identity-91; 伤-01 :ARG0 者 ... (2 more)
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01 :ARG0 individual-person
  you have, the gold does not: 受伤-01 :ARG1 individual-person; 受伤-01 :mod 并; 并
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; 裔 :mod world-region; identity-91 :mod 籍; 籍; 籍 :mod country; country; country :name name; identity-91 :aspect state; 引起-01 :ARG1 注意-01; 注意-01; 注意-01 :ARG0 部门; 注意-01 :aspect state
  you have, the gold does not: and; and :op1 认定-02; individual-person :age 22; 移民 :mod nationality; nationality; nationality :name name; 移民 :mod world-region; and :op2 引起-01; 引起-01 :ARG1 注意; 注意; 注意 :possessor 部门
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: and :op1 出生-01; 出生-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 家庭 :mod 穆斯林; 穆斯林; 家庭 :mod country; country; country :name name; city :part 南部; and :op2 长大-01; 长大-01 :ARG0 person; and :op3 住-01 ... (18 more)
  you have, the gold does not: consecutive; consecutive :op1 出生-01; 出生-01 :ARG0 individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 家庭 :mod nationality; nationality; nationality :name name; 家庭 :mod religious-group; religious-group; religious-group :name name; name :op1 "穆斯林"; 南部 :part city; consecutive :op2 长大-01 ... (20 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person; 知道-01 :quote 表示-01; 见-01 :quote 表示-01
  you have, the gold does not: but-91 :ARG1 and; 知道-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: 变成-01 :ARG0 individual-person; 激进 :aspect state; 变成-01 :temporal 来; 来; 来 :op1 近年; 近年
  you have, the gold does not: 变成-01 :ARG1 individual-person; 变成-01 :temporal 近年来; 近年来
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :ARG0 清真寺; 清真寺; 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; consecutive :op2 震惊-01; consecutive :op3 继续-01; 继续-01 :ARG0 individual-person; 展现-01 :aspect performance; 继续-01 :temporal 后; 布告-00; 布告-00 :aspect performance ... (1 more)
  you have, the gold does not: and :op1 布告-00; 布告-00 :ARG0 religious-organization; religious-organization; religious-organization :name name; name :op1 "清真寺"; 布告-00 :ARG1 支持-01; 支持-01 :ARG0 religious-organization; 支持-01 :ARG1 and; and; and :op1 反-01; 支持-01 :aspect state; and :op2 震惊-01; name; 负责-01 :aspect state ... (4 more)
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: and; and :op1 就读-01; and :op2 学习-01; 学习-01 :temporal date-entity; and :op3 开除-01; 开除-01 :ARG0 school
  you have, the gold does not: consecutive; consecutive :op1 就读-01; 就读-01 :aspect process; consecutive :op2 学习-01; 学习-01 :aspect process; consecutive :op3 开除-01; 开除-01 :ARG2 school; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  the gold has, you do not: 回到-01 :ARG0 父母
  you have, the gold does not: 回到-01 :ARG0 person; person; person :refer-number plural; have-rel-role-91 :ARG1 person; have-rel-role-91; have-rel-role-91 :ARG2 implicit-argument; implicit-argument; have-rel-role-91 :ARG3 父母
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 调查-01 :topic 重点; 调查-01 :aspect activity; and :op2 consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 破-02 :ARG1 门; 破-02 :instrument 炸药; 炸药 :mod 遥控-01; 遥控-01; 破-02 :aspect performance
  you have, the gold does not: 重点 :topic 调查-01; 调查-01 :aspect process; and :op2 利用-01; 利用-01; 利用-01 :ARG0 警察; 利用-01 :ARG1 炸药; 炸药 :mod 遥控; 遥控; 利用-01 :purpose consecutive; consecutive :op1 破-01; 破-01; 破-01 :ARG0 警察; 破-01 :ARG1 门; 破-01 :aspect performance ... (1 more)
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; identity-91 :aspect state; city :part 南部; and :op2 关联-01; 关联-01; 关联-01 :ARG1 袭击案; 袭击案; 关联-01 :aspect state
  you have, the gold does not: individual-person :age 23; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 哥哥; 南部 :part city; and :op2 有关-01; 有关-01; 有关-01 :ARG0 individual-person; 有关-01 :ARG2 袭击-01; 袭击-01; 袭击-01 :aspect performance; 有关-01 :aspect state
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: and; and :op1 展开-01; 展开-01; 展开-01 :ARG0 警方; 展开-01 :ARG1 行动-01; 行动-01 :aspect activity; 展开-01 :place 地点; city :part 南部; 展开-01 :aspect performance; 展开-01 :mod 还; and :op2 突袭-01; and :op3 逮捕-01; 者 :part 网络; 支援-01 :aspect habitual
  you have, the gold does not: consecutive; consecutive :op1 行动-01; 行动-01 :place 地点; 南部 :part city; 行动-01 :mod 还; 行动-01 :aspect performance; consecutive :op2 突袭-01; consecutive :op3 逮捕-01; 网络 :possessor 者; 支援-01 :aspect state
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 社区 :mod 穆斯林; 穆斯林; 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG0 人员; 称-02 :ARG2 发表-01; 发表-01 :ARG3 声援-01
  you have, the gold does not: 社区 :mod religious-group; religious-group; religious-group :name name; name :op1 "穆斯林"; 称-02 :ARG1 and; and; and :op1 警告-01; 警告-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; and :op2 发表-01; name; 言论 :topic 声援-01 ... (2 more)
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 确定-01 :ARG1 umr-choice; umr-choice; umr-choice :op1 行事-01; 行事-01 :mod 单独; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 主义 :mod 恐怖; 确定-01 :aspect process; 浮现-01 :ARG0 情报; identity-91 :ARG1 情报; identity-91 :ARG2 声称-01; 声称-01 :ARG2 回-01 ... (8 more)
  you have, the gold does not: 确定-01 :ARG1 or; or; or :op1 行事-01; 行事-01 :manner 单独; or :op2 identity-91; identity-91 :ARG1 者; identity-91 :ARG2 成员; 网络 :mod 恐怖; 确定-01 :aspect performance; 浮现-01 :ARG1 情报; 声称-01 :ARG1 情报; 声称-01 :ARG1 回到-01; 回到-01; 回到-01 :ARG0 person ... (5 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: 回来-01 :quote 告诉-01; and :op2 联系-02; 联系-02; 联系-02 :ARG1 country; 联系-02 :aspect state; 证实-01 :ARG1 联系-02; 证实-01 :aspect performance; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; 联系-02 :quote 告诉-01
  you have, the gold does not: 回来-01 :ARG0 individual-person; and :op2 有-03; 有-03; 有-03 :ARG0 and; and; and :op1 individual-person; and :op2 country; 有-03 :ARG1 联系; 联系; 证实-01 :ARG1 联系; 证实-01 :mod 已; 已; 证实-01 :aspect state; 有-03 :aspect state
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者
  you have, the gold does not: 弟弟 :possessor 者
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: and :op2 接触-01; 接触-01; 接触-01 :ARG0 弟弟; 接触-01 :ARG1 individual-person; 接触-01 :frequency 频繁; 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 案 :place sports-facility; 计划-01 :aspect performance
  you have, the gold does not: and :op2 接触-00; 接触-00; 接触-00 :ARG0 弟弟; 接触-00 :ARG1 individual-person; 接触-00 :frequency 频繁; 接触-00 :aspect habitual; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸-01; 爆炸-01 :place sports-facility
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: name :op1 "《"; name :op2 "纽约时报"; name :op3 "》"; 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :ARG0 装置; 爆炸-01; 爆炸-01 :aspect process; 显示-01 :ARG1 藏-01; 炸弹 :part 炸药; 藏-01 :place 中; 藏-01 :ARG1 容器; 藏-01 :aspect performance; 藏-01 :place or ... (7 more)
  you have, the gold does not: 图片 :topic 残片; 装置 :part 残片; 装置 :mod 爆炸; 爆炸; name :op1 "纽约时报"; 显示-01 :ARG1 and; and; and :op1 藏-01; 炸药 :possessor 炸弹; 藏-01 :ARG2 中; 容器 :mod 金属; and :op2 藏-01; 藏-01 :ARG1 炸药; 藏-01 :ARG2 中 ... (5 more)
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91 :ARG0 者; 受害-01 :aspect performance; have-location-91 :ARG1 周围
  you have, the gold does not: have-location-91 :ARG1 者; 受害-01 :aspect state; have-location-91 :ARG2 周围; have-location-91 :mod 就; 就; have-location-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: 冲击力 :mod 爆炸; 身躯 :part 者; 进入-01 :medium 大门; 进入-01 :ARG1 竞技场; 竞技场; 进入-01 :aspect process; 暗示-01 :ARG0 and; 暗示-01 :ARG1 and; and; and :op1 藏-01; 爆炸-01 :ARG0 装置; 爆炸-01 :aspect process; 藏-01 :place 中; 藏-01 :aspect performance ... (7 more)
  you have, the gold does not: 冲击力 :possessor 爆炸-01; 身躯 :possessor 者; 进入-01 :ARG0 大门; 进入-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; name; name :op1 "竞技场"; 进入-01 :aspect state; and :op3 暗示-01; 暗示-01 :ARG0 穿透-00; 暗示-01 :ARG1 藏-01; 装置 :mod 爆炸; 藏-01 :ARG2 中 ... (8 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  you have, the gold does not: 发现-01 :mod 也; 也
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 愤怒-01 :quote 表示-01; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 信息 :subtraction 名字; 交给-01 :ARG1 and; and :op1 部门; 部门; 部门 :mod 情报; 情报; 部门 :place country; and :op2 部门 ... (30 more)
  you have, the gold does not: 愤怒-01 :ARG1 泄露-01; 信息 :mod 其他; 其他; 交给-01 :ARG1 信息; and :op1 情报部门; 情报部门; 情报部门 :place country; and :op2 情报部门; 情报部门; 情报部门 :place country; 泄露-01 :place 媒体; temporal-quantity :mod 后; 后; 后 :op1 案发-01 ... (10 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 方 :mod country; name :op1 "美"; 要求-02 :ARG2 继续-01; 继续-01; 继续-01 :ARG0 方; 继续-01 :ARG1 泄露-01; 泄露-01 :aspect process; 继续-01 :polarity -; 继续-01 :aspect activity
  you have, the gold does not: 方 :place country; name :op1 "美国"; 要求-02 :ARG2 泄露-01; 泄露-01 :polarity -; 泄露-01 :mod 继续; 继续; 泄露-01 :aspect habitual
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 官员 :mod 我行我素; 我行我素; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构; 背叛-01 :quote s32i2; s32i2; 不利-01 :ARG1 成功-01; 成功-01; 成功-01 :ARG0 行动-01; 行动-01; 行动-01 :mod 调查-01; 调查-01; 调查-01 :mod 国际 ... (20 more)
  you have, the gold does not: 机构 :part 官员; 我行我素-01 :ARG0 官员; 我行我素-01; 我行我素-01 :aspect state; 不利-01 :ARG0 行为; 不利-01 :ARG1 取得-01; 取得-01; 取得-01 :ARG0 行动; 行动; 行动 :mod 国际; 行动 :mod 调查; 调查; 取得-01 :ARG1 成功; 成功 ... (24 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 报道-01 :ARG0 company; company; company :name name; 称-02 :ARG1 and; and :op1 政府; 政府; 政府 :place country; 愤怒-01 :quote 报道-01; 表示-01 :temporal 后; 照片 :topic 爆炸案; 爆炸案; 爆炸案 :place city ... (36 more)
  you have, the gold does not: 报道-01 :ARG0 newspaper; newspaper; newspaper :name name; 报道-01 :ARG1 and; and :op1 government-organization; name :op1 "政府"; government-organization :mod country; name :op1 "英国"; 愤怒-01 :temporal 后; country; country :name name; 照片 :topic 现场; 爆炸-01 :place 现场; 爆炸-01 ... (36 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: 物品 :place park; name :op1 "座堂"; name :op2 "花园"; 爆炸-01 :aspect process; 控制-01 :aspect activity
  you have, the gold does not: 发现-01 :place park; name :op1 "在座"; name :op2 "堂"; name :op3 "花园"; 爆炸-01 :aspect performance; 控制-01 :aspect performance
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 遗留-01 :ARG2 现场; 遗留-01 :aspect performance
  you have, the gold does not: 遗留-01 :place 现场; 遗留-01 :aspect state
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会
  you have, the gold does not: 免费; 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 孩子 :quant 许多
  you have, the gold does not: 事发-01 :ARG0 implicit-argument; implicit-argument
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: and; and :op1 提供-02; 提供-02; 提供-02 :ARG0 酒店; 酒店 :place 附近; 提供-02 :ARG2 儿童; 走失-00 :ARG0 儿童; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01; 提供-02 :aspect performance; and :op2 带到-01
  you have, the gold does not: consecutive; consecutive :op1 提供-01; 提供-01; 提供-01 :ARG0 酒店; 酒店 :mod 附近; 提供-01 :ARG1 庇护-01; 走失-00 :ARG1 儿童; 走失-00 :aspect performance; 提供-01 :ARG2 儿童; 提供-01 :aspect performance; consecutive :op2 带到-01
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name :op1 "曼彻斯特"; 地处-01 :ARG0 station; 地处-01; 地处-01 :ARG1 下方; 下方 :op1 竞技场; 竞技场; 地处-01 :mod 部分 ... (8 more)
  you have, the gold does not: 暂停-01 :ARG1 服务; 服务; 服务 :possessor station; name :op1 "曼彻斯特维多利亚站"; station :mod 部分; station :place 下方; 下方 :op1 sports-facility; sports-facility; sports-facility :name name; name :op1 "竞技场"; 暂停-01 :aspect performance; consecutive :op3 关闭-01; 关闭-01 :ARG1 station; 关闭-01 :temporal 第二天 ... (3 more)
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 袭击-01 :quote 称-01; 称-01 :aspect state; consecutive :op2 主持-01; 委员会 :topic 情况; 情况 :manner 紧急
  you have, the gold does not: and; and :op1 称-01; 称-01 :aspect performance; and :op2 主持-01; 委员会 :mod 情况; 情况 :mod 紧急
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 企业 :mod 当地; 帮助-01 :ARG1 者; 者; 受害-01 :ARG1 者; 受害-01; 受害-01 :aspect performance
  you have, the gold does not: and :op1 称-01; 称-01 :aspect performance; and :op2 致敬-01; and; 帮助-01 :ARG1 受害者; 受害者
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 举行-01 :temporal 第二天; 第二天 :temporal 晚上; 举行-01 :quote 宣布-01
  you have, the gold does not: 举行-01 :temporal date-entity; date-entity; date-entity :day 第二天; date-entity :dayperiod 晚上
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state; 暂停-01 :quote 宣布-01
  you have, the gold does not: 暂停-01 :ARG1 活动; 活动 :mod 竞选; 活动 :topic 大选; 大选 :place country; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: 表达-01; 表达-01 :ARG0 individual-person; individual-person :ARG1 have-org-role-91; 表达-01 :ARG1 同情-01; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 影响-01 :aspect performance; 影响-01 :quote 表达-01; 表达-01 :aspect performance
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; 同情-01 :ARG1 人; 影响-01 :aspect state
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01; 解决-01 :aspect process; 解决-01 :quote 发表-01; 寻找-01 :aspect activity; 寻找-01 :quote 发表-01; 需要-01 :aspect state; 需要-01 :quote 发表-01; 称-02 :quote 发表-01; 人 :mod 部分 ... (30 more)
  you have, the gold does not: 作家 :mod 政治; 称-02 :ARG1 需要-02; 需要-02; 需要-02 :ARG0 implicit-argument; 需要-02 :ARG2 寻找-01; 方案 :mod 解决; 解决; 寻找-01 :aspect performance; 需要-02 :aspect state; 人 :quant 部分; 认为-02 :ARG1 有-03; 有-03; 有-03 :ARG0 推特; 推特 :mod 这条 ... (20 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: 举办-01 :ARG0 sports-organization; 仪式 :manner 默哀-01; 举办-01 :purpose 此; 此; 开赛-01 :ARG0 game; implicit-predicate :ARG1 game; implicit-predicate; implicit-predicate :ARG0 and; identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 球会; 球会 :place 当地; identity-91 :aspect state; sports-organization ... (55 more)
  you have, the gold does not: 举办-01 :ARG0 association; association; association :name name; 仪式 :mod 默哀-01; 开赛-01 :ARG0 and; sports-organization :mod 球会; sports-organization :mod 当地; name :op1 "阿贾克斯"; sports-organization :place country; 开赛-01 :ARG1 game; country; country :name name; 加强-01 :ARG0 association; 措施 :mod 防护 ... (15 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 举办-01 :ARG0 sports-organization; 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01; 夺冠-01 :ARG0 sports-organization; 顺利-01 :ARG0 sports-organization; 顺利-01 :aspect state; 声明-01 :temporal 之前 ... (36 more)
  you have, the gold does not: 仪式 :mod 游行; 游行; 仪式 :mod 庆祝; 庆祝; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :mod 顺利; 顺利; have-condition-91 :aspect state; 声明-01 :temporal 前; 前; 前 :op1 thing; 声明-01 :manner 对外; 对外; 乐团 :mod 当地 ... (17 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: and :op1 献给-01; 献给-01; 献给-01 :ARG0 球会; 献给-01 :ARG1 奖杯; 献给-01 :ARG2 city; 献给-01 :temporal 后; 献给-01 :aspect performance; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球"; name :op5 "俱乐部"; 作为-01 :ARG1 monetary-quantity; 作为-01 ... (17 more)
  you have, the gold does not: and :op1 献-01; 献-01; 献-01 :ARG0 球会; 献-01 :ARG1 奖杯; 献-01 :ARG2 city; 献-01 :temporal 后; 献-01 :aspect performance; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; sports-organization :mod 同城; 同城; sports-organization :mod 劲旅; 劲旅 ... (13 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; 震惊-01 :ARG0 individual-person; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 爆炸案; 爆炸案; identity-91 :aspect state; 震惊-01 :degree intensifier; 震惊-01 :aspect state; 震惊-01 :mod 相当; have-reason-91 :ARG2 参与-01 ... (42 more)
  you have, the gold does not: and :op1 震惊-01; 震惊-01 :ARG1 individual-person; 震惊-01 :manner 相当; 事件 :mod 爆炸; 爆炸; 震惊-01 :cause 参与-01; 演唱会 :possessor individual-person; 震惊-01 :concession 得知-01; 得知-01 :ARG1 安然无恙-01; 安然无恙-01; 安然无恙-01 :ARG0 person; 安然无恙-01 :aspect state; 得知-01 :temporal 事后; 事后 ... (37 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and; and :op1 取消-01; 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总; 拿下-01 :place game; 拿下-01 :temporal 甫; 决赛 :part 球队; 球队 :refer-number plural; 活动 :mod 庆祝-01; 庆祝-01 :ARG1 夺冠-01; 夺冠-01; 活动 :manner 游街-01 ... (26 more)
  you have, the gold does not: consecutive; consecutive :op1 拿下-01; 球队 :mod 决赛; 拿下-01 :ARG1 总冠军; 总冠军; 总冠军 :place league; league; league :name name; 拿下-01 :mod 甫; consecutive :op2 取消-01; 活动 :mod 庆祝; 庆祝; 活动 :mod 游街; 游街 ... (19 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 主场; 主场; 主场 :possessor sports-organization; 原订-01 :ARG1 举办-01; 原订-01 ... (3 more)
  you have, the gold does not: include-91 :ARG1 sports-organization; include-91; include-91 :ARG2 队伍; 活动 :mod 直播; 直播; 举办-01 :mod 原订; 原订; 举办-01 :aspect performance; 因素 :mod 安全; 取消-01 :mod 也; 也
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01 :ARG1 sports-facility; event :place 场地; name :op1 "2017"; name :op2 "年"; name :op3 "欧洲"; name :op4 "冠军"; name :op5 "联赛"; name :op6 "决赛"; 成为-01 :ARG2 比赛; ordinal-entity :unit 个; 个; 封闭-01 :ARG0 比赛; have-reason-91 :ARG1 封闭-01; have-reason-91 ... (6 more)
  you have, the gold does not: 成为-01 :ARG0 sports-facility; event :part 场地; name :op1 "欧洲"; name :op2 "冠军"; name :op3 "联赛"; name :op4 "决赛"; event :temporal date-entity; date-entity; date-entity :year 2017; 成为-01 :ARG1 比赛; 封闭-01 :place 比赛; 封闭-01 :cause and; 成为-01 :cause 事件; 事件 :mod 此一 ... (1 more)
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :ARG0 心; 碎-01 :aspect state; 碎-01 :quote 写道-01; 抱歉-01 :quote 写道-01; 觉得-01 :manner 打从心底; 打从心底; 说-01 :quote 写道-01; 说-01 :aspect process; 写道-01 :temporal implicit-argument; implicit-argument :op1 temporal-quantity; temporal-quantity :temporal 后; implicit-argument; 事发-01 :modal-strength full-affirmative
  you have, the gold does not: individual-person :mod 本人; 本人; 碎-01 :ARG1 心; 心 :possessor individual-person; 碎-01 :mod 都; 都; 碎-01 :aspect performance; 觉得-01 :ARG0 individual-person; 抱歉-01 :ARG0 individual-person; 不知-01 :ARG0 individual-person; 说-01 :ARG0 individual-person; 说-01 :aspect performance; 不知-01 :mod 也; 也 ... (2 more)
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: 确定-01 :ARG1 公司; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次 :part event; name :op1 "危险"; name :op2 "尤物"; name :op3 "世界"; name :op4 "巡回"; 场次 :place continent; continent; continent :name name; name :op1 "欧洲" ... (10 more)
  you have, the gold does not: 确定-01 :ARG0 公司; 确定-01 :ARG1 取消-01; 取消-01 :ARG0 公司; 取消-01 :ARG1 演出; 演出; 演出 :mod 场次; 演出 :mod 欧洲; 欧洲; event :part 演出; name :op1 "危险尤物"; name :op2 "世界"; name :op3 "巡回"; 确定-01 :aspect performance; 让-02 :ARG2 返回-01 ... (4 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 搭乘-01 :ARG0 individual-person; 搭乘-01 :temporal date-entity; date-entity :timezone 下午; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state; 抵-02 :aspect performance; and :op3 have-mod-91; have-mod-91; have-mod-91 :ARG1 神情; 神情 :possessor individual-person; have-mod-91 :ARG2 憔悴 ... (9 more)
  you have, the gold does not: 抵-01 :ARG0 individual-person; 抵-01; 抵-01 :ARG1 state; 抵-01 :manner 搭乘-01; 抵-01 :temporal date-entity; date-entity :dayperiod 下午; 抵-01 :aspect performance; 拍到-01 :ARG1 and; and :op1 憔悴-01; 憔悴-01; 憔悴-01 :ARG0 神情; 憔悴-01 :aspect state; and :op2 浮肿-01; 浮肿-01 ... (3 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: and :op1 愿意-01; 愿意-01; 愿意-01 :ARG0 individual-person; 愿意-01 :ARG1 支付-01; 丧葬 :mod 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 粉丝 :mod 所有; 支付-01 :aspect process; 支付-01 :quote 声明-01; 愿意-01 :aspect state; 愿意-01 :quote 声明-01; 追思-01 :ARG1 粉丝 ... (6 more)
  you have, the gold does not: and :op1 支付-01; 支付-01 :ARG0 individual-person; 费用 :possessor 粉丝; 粉丝 :quant 所有; 遇难-01 :ARG1 粉丝; 遇难-01 :aspect performance; 支付-01 :aspect performance; 举办-01 :ARG0 individual-person; 发表-01 :temporal temporal-quantity; temporal-quantity :mod 后; 事发-01 :ARG0 implicit-argument; implicit-argument
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 宣布-01 :ARG1 照常-01; 举行-01 :ARG1 and; and; and :op1 演唱会; 国家 :mod continent; name :op1 "欧洲"; 演唱会 :mod 部分; and :op2 巡回-01; 巡回-01; 巡回-01 :ARG1 continent; continent; continent :name name; name ... (5 more)
  you have, the gold does not: 宣布-01 :ARG1 and; and :op1 照常-01; 举行-01 :ARG1 演唱会; 国家 :mod 欧洲; 欧洲; 国家 :mod 部分; 举行-01 :aspect performance; and :op2 照常-01; 照常-01; 照常-01 :ARG0 举行-01; 举行-01; 举行-01 :ARG1 巡回; 巡回; 巡回 :place continent ... (4 more)
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01 :ARG0 事故; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; identity-91 :ARG2 city; city :mod country; 重返-01 :quote 宣布-01; and :op2 举行-01; 举行-01 :ARG1 event ... (6 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 重返-01 :ARG1 city; city :place country; identity-91 :ARG1 city; identity-91 :ARG2 发生地; 发生地; 发生-01 :place 发生地; 发生-01 :ARG1 事故; 重返-01 :purpose 举行-01; 举行-01 :ARG1 演唱会; 演唱会; 演唱会 :mod 公益; 公益; identity-91 :ARG1 演唱会 ... (5 more)
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :quote 宣布-01; 演出-01 :ARG0 艺人; 演出-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :aspect performance; 演出-01 :quote 宣布-01; and :op5 individual-person; individual-person; individual-person :name name ... (4 more)
  you have, the gold does not: 宣布-01 :ARG0 implicit-argument; implicit-argument; name :op2 "特拉福德板"; name :op3 "球场"; 演出-00 :ARG0 艺人; 演出-00; 演出-00 :manner 共同; 共同; 演出-00 :aspect performance; and :op5 social-group; social-group; social-group :name name; monetary-quantity :quant 2500000; 超过-01 :mod 已 ... (1 more)
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: and :op1 表达-01; 表达-01; 表达-01 :ARG0 and; 表达-01 :ARG1 慰问-01; 表达-01 :aspect performance; and :op2 包括-01; and
  you have, the gold does not: 慰问-01 :ARG0 and; 包括-01 :ARG0 国
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (演唱会(s2) :same-entity show(s3)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)); (宣布-01(s5) :overlap 认定-02(s5)); (认定-02(s5) :before 攻击-01(s5)); (事发-01(s4) :same-event 事件(s5)); (事发-01(s4) :same-event 攻击-01(s5)); (document-creation-time :after identity-91(s6)); (袭击-01(s6) :after 死-01(s6)); (袭击-01(s6) :after 伤-01(s6)); (袭击-01(s6) :after have-degree-91(s6)); (identity-91(s6) :overlap 袭击-01(s6)); (袭击-01(s6) :before 策动-01(s6)); (document-creation-time :before date-entity(s6)); (author :full-affirmative 死-01(s6)); (author :full-affirmative 伤-01(s6)); (author :full-affirmative have-degree-91(s6)) ... (544 more)
  you have, the gold does not: (document-creation-time :before have-cause-91(s2)); (have-cause-91(s2) :overlap 爆炸-01(s2)); (爆炸-01(s2) :before 死亡-01(s2)); (爆炸-01(s2) :before 伤-01(s2)); (author :full-affirmative have-cause-91(s2)); (document-creation-time :before 爆炸-01(s3)); (爆炸-01(s3) :overlap 临近-01(s3)); (author :full-affirmative 爆炸-01(s3)); (演唱会(s2) :same-entity event(s3)); (离开-01(s4) :before 聚集-01(s4)); (聚集-01(s4) :before 购买-01(s4)); (document-creation-time :before 宣布-01(s5)); (宣布-01(s5) :before 认定-02(s5)); (认定-02(s5) :overlap 攻击-01(s5)); (author :full-affirmative 袭击-01(s5)); (document-creation-time :overlap identity-91(s6)); (袭击-01(s6) :after 爆炸-01(s6)); (袭击-01(s6) :after 策动-01(s6)); (策动-01(s6) :before 爆炸-01(s6)); (author :full-affirmative 爆炸-01(s6)); (author :full-affirmative 爆炸-01(s6)); (袭击-01(s5) :same-event 袭击-01(s6)); (document-creation-time :before 声称-01(s7)); (声称-01(s7) :after 身亡-01(s7)); (声称-01(s7) :after 受伤-01(s7)); (身亡-01(s7) :overlap 爆炸-01(s7)); (受伤-01(s7) :overlap 爆炸-01(s7)); (author :full-affirmative 爆炸-01(s7)) ... (272 more)

### Differences between run 2 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: identity-91 :aspect state
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: and :cause 爆炸-01
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 and; have-cause-91 :ARG2 爆炸-01; have-cause-91 :aspect state
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 临近-01 :ARG0 show; show; show :name name; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person
  you have, the gold does not: 临近-01 :ARG0 event; event; event :name name; event :possessor individual-person
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 达-01 :degree intensifier; 离开-01 :aspect activity; 聚集-01 :ARG1 大堂; 聚集-01 :aspect state; 购买-01 :aspect activity
  you have, the gold does not: 观众 :mod 现场; 离开-01 :aspect process; 聚集-01 :place 大堂; 购买-01 :ARG0 人士; 购买-01 :aspect performance; 聚集-01 :aspect process
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 认定-02 :ARG1 事件
  you have, the gold does not: 认定-02 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: identity-91 :ARG1 thing; thing; thing :refer-number singular; and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91 :ARG2 惨重-01; 惨重-01 ... (9 more)
  you have, the gold does not: identity-91 :ARG1 这; 这; 死伤-01 :ARG0 袭击-01; 死伤-01; have-degree-91 :ARG1 死伤-01; have-degree-91 :ARG2 惨重; 惨重; 死伤-01 :place country; 死伤-01 :aspect state; 袭击-01 :temporal 以来; identity-91 :ARG1 这; 袭击-01 :mod 首起; 首起; 袭击-01 :temporal 以来 ... (3 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 声称-01 :aspect performance
  you have, the gold does not: 爆炸-01 :aspect performance; 受伤-01 :mod 另; 另; 声称-01 :aspect state
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 赶往-01 :ARG0 s9x4; s9x4; 护送-01 :ARG0 救护车; 护送-01 :ARG2 到-01; 到-01; 到-01 :ARG0 人; 到-01 :ARG1 医院; 医院 :place 当地; 到-01 :aspect performance; 救治-01 :ARG0 救护车; 轻伤-01 :ARG0 者; 轻伤-01; 轻伤-01 :aspect state; 救治-01 :aspect endeavor ... (2 more)
  you have, the gold does not: 赶往-01 :ARG0 救护车; 护送-01 :ARG0 organization; 护送-01 :goal 医院; 医院 :mod 当地; 救治-01 :ARG0 organization; 伤-01 :ARG1 者; 伤-01 :mod 轻; 轻; 伤-01 :aspect state; 救治-01 :aspect performance; 伤-01; 伤-01 :aspect state
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; identity-91 :mod 籍; 籍; 籍 :mod country; country; country :name name; identity-91 :aspect state; 引起-01 :ARG1 注意-01; 注意-01; 注意-01 :ARG0 部门; 注意-01 :aspect state
  you have, the gold does not: and; and :op1 认定-02; individual-person :age 22; 移民 :mod nationality; nationality; nationality :name name; and :op2 引起-01; 引起-01 :ARG1 注意; 注意; 注意 :possessor 部门
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 出生-01 :ARG0 person; person :refer-number singular; city :part 南部; 长大-01 :ARG0 person; 长大-01 :aspect performance; and :op3 住-01; 住-01; 住-01 :ARG0 person; 住-01 :ARG1 city-district; 住-01 :aspect activity; and :op4 and; and :op1 去-01; and; and :op2 礼拜-00 ... (10 more)
  you have, the gold does not: 出生-01 :ARG0 individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 南部 :part city; 长大-01 :ARG0 individual-person; 长大-01 :aspect process; and :op3 住在-01; 住在-01; 住在-01 :ARG0 individual-person; 住在-01 :ARG1 city-district; 住在-01 :aspect state; and :op4 去-01; individual-person; 去-01 :purpose 礼拜-00 ... (14 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; 说法 :mod 这; 这; 说法 :quant 1; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person; 知道-01 :quote 表示-01; 见-01 :quote 表示-01
  you have, the gold does not: but-91 :ARG1 and; 说法 :mod 这一; 这一; 知道-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: 变成-01 :ARG0 individual-person; 激进 :aspect state; 变成-01 :temporal 来; 来; 来 :op1 近年
  you have, the gold does not: 变成-01 :ARG1 individual-person; 变成-01 :temporal 近年
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; consecutive :op2 震惊-01; 震惊-01 :ARG0 抱怨-01; 抱怨-01; 抱怨-01 :ARG0 individual-person; 抱怨-01 :temporal 当时; 抱怨-01 :aspect performance; consecutive :op3 继续-01; 继续-01 :aspect activity
  you have, the gold does not: and :op1 布告-00; 布告-00 :ARG1 支持-01; 支持-01 :ARG0 清真寺; 支持-01 :ARG1 and; and; and :op1 反-01; 支持-01 :aspect state; and :op2 震惊-01; 震惊-01 :ARG0 抱怨; 抱怨; 抱怨 :possessor individual-person; 抱怨 :temporal 当时; 负责-01 :aspect state; and :op3 继续-01 ... (1 more)
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: and; and :op1 就读-01; 就读-01 :ARG1 school; and :op2 学习-01; 学习-01 :temporal date-entity; and :op3 开除-01; 开除-01 :ARG0 school
  you have, the gold does not: consecutive; consecutive :op1 就读-01; 就读-01 :place school; 就读-01 :aspect state; consecutive :op2 学习-01; 学习-01 :aspect process; consecutive :op3 开除-01; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  you have, the gold does not: have-rel-role-91 :ARG3 父母; have-rel-role-91; have-rel-role-91 :ARG2 implicit-argument; implicit-argument
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: and; and :op1 成为-01; 调查-01 :topic 重点; 调查-01 :aspect activity; and :op2 consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 破-02 :ARG1 门; 破-02 :instrument 炸药; 炸药 :mod 遥控-01; 遥控-01; 破-02 :aspect performance
  you have, the gold does not: consecutive :op1 成为-01; 重点 :topic 调查-01; 调查-01 :aspect process; 进入-01 :manner 破-01; 破-01; 破-01 :ARG0 警察; 破-01 :ARG1 门; 破-01 :instrument 炸药; 炸药 :mod 遥控; 遥控; 破-01 :aspect performance
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; identity-91 :aspect state; city :part 南部; 关联-01 :ARG1 袭击案; 袭击案
  you have, the gold does not: individual-person :age 23; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 哥哥; 南部 :part city; 关联-01 :ARG0 individual-person; 关联-01 :ARG1 案; 案; 案 :mod 袭击; 袭击
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: 行动-01 :ARG0 警方; 行动-01 :aspect activity; 展开-01 :place 地点; city :part 南部; 者 :part 网络; 支援-01 :aspect habitual
  you have, the gold does not: 行动-01 :place 地点; 南部 :part city; 行动-01 :aspect performance; 网络 :possessor 者; 支援-01 :aspect activity
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG0 人员; 称-02 :ARG2 发表-01; 发表-01 :ARG3 声援-01
  you have, the gold does not: 称-02 :ARG1 and; and; and :op1 警告-01; 警告-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; and :op2 发表-01; 言论 :topic 声援-01; 声援-01 :aspect activity; 称-02 :aspect state
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 确定-01 :ARG1 umr-choice; umr-choice; umr-choice :op1 行事-01; 行事-01 :mod 单独; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :mod 主义; 主义; 主义 :mod 恐怖; 恐怖; 确定-01 :aspect process; 浮现-01 :ARG0 情报 ... (11 more)
  you have, the gold does not: 确定-01 :ARG1 or; or; or :op1 行事-01; 行事-01 :manner 单独; or :op2 identity-91; identity-91 :ARG1 者; identity-91 :ARG2 成员; 网络 :mod 恐怖主义; 恐怖主义; 确定-01 :aspect performance; 浮现-01 :ARG1 情报; 声称-01 :ARG1 情报; 声称-01 :ARG1 回到-01; 回到-01 ... (6 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: 回来-01 :ARG1 country; 回来-01 :quote 告诉-01; and :op2 联系-02; 联系-02; 联系-02 :ARG1 country; 联系-02 :aspect state; 证实-01 :ARG1 联系-02; 证实-01 :aspect performance; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; 联系-02 :quote 告诉-01
  you have, the gold does not: 回来-01 :ARG0 individual-person; 回来-01 :source country; and :op2 有-03; 有-03; 有-03 :ARG0 individual-person; 有-03 :ARG1 联系; 联系; 证实-01 :ARG1 联系; 证实-01 :aspect state; 联系 :topic country; 有-03 :aspect state
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者
  you have, the gold does not: 弟弟 :possessor 者
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and :op1 策划-01; 策划-01 :aspect performance; and :op2 接触-01; 接触-01; 接触-01 :ARG0 弟弟; 接触-01 :ARG1 individual-person; 接触-01 :frequency 频繁; 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01 ... (4 more)
  you have, the gold does not: and :op1 怀疑-01; 怀疑-01 :ARG1 策划-01; 策划-01 :aspect activity; and :op2 接触-00; 接触-00; 接触-00 :ARG0 弟弟; 接触-00 :ARG1 individual-person; 接触-00 :frequency 频繁; 接触-00 :aspect habitual; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸案; 爆炸案; 爆炸案 :place sports-facility
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: name :op1 "《"; name :op2 "纽约时报"; name :op3 "》"; 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :ARG0 装置; 爆炸-01; 爆炸-01 :aspect process; 显示-01 :ARG1 藏-01; 藏-01 :ARG1 容器; 藏-01 :aspect performance; 藏-01 :place or; or :op1 中; 中 :op1 夹克衫 ... (5 more)
  you have, the gold does not: 图片 :topic 残片; 装置 :part 残片; 装置 :mod 爆炸; 爆炸; name :op1 "纽约时报"; 显示-01 :ARG1 and; and; and :op1 藏-01; 容器 :mod 金属; and :op2 藏-01; 藏-01 :ARG1 炸药; 藏-01 :place 中; 中 :op1 or; or :op1 夹克衫 ... (3 more)
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91 :ARG0 者; 受害-01 :aspect performance; have-location-91 :ARG1 周围
  you have, the gold does not: have-location-91 :ARG1 者; 受害-01 :aspect state; have-location-91 :ARG2 周围; have-location-91 :mod 就; 就; have-location-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: 身躯 :part 者; 进入-01 :medium 大门; 进入-01 :aspect process; 暗示-01 :ARG0 and; 暗示-01 :ARG1 and; and; and :op1 藏-01; 爆炸-01 :ARG0 装置; 爆炸-01 :aspect process; 藏-01 :aspect performance; and :op2 推向-01; 推向-01; 推向-01 :ARG0 装置; 推向-01 :ARG1 者 ... (5 more)
  you have, the gold does not: 身躯 :possessor 者; 进入-01 :ARG0 大门; 进入-01 :aspect performance; and :op3 暗示-01; 暗示-01 :ARG0 穿透-00; 暗示-01 :ARG1 藏-01; 装置 :mod 爆炸; 爆炸; 藏-01 :aspect state; 暗示-01 :aspect performance; and :op4 推-01; 推-01; 推-01 :ARG0 冲击力; 推-01 :ARG1 person ... (6 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 疑似-01 :ARG0 装置; 疑似-01 :ARG1 引爆器
  you have, the gold does not: 疑似-01 :ARG1 装置; 疑似-01 :ARG2 引爆器; 发现-01 :mod 也; 也
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 愤怒-01 :ARG0 individual-person; 愤怒-01 :quote 表示-01; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 信息 :subtraction 名字; 交给-01 :ARG1 and; 交给-01 :ARG2 and; and :op1 部门; 部门 :place country; and :op2 部门; 部门 ... (32 more)
  you have, the gold does not: 愤怒-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 愤怒-01 :ARG1 泄露-01; 交给-01 :ARG1 信息; 交给-01 :ARG2 部门; 部门 :place and; and :op1 country; and :op2 country; 泄露-01 :place 媒体; and :op2 妨碍-01; 妨碍-01 :ARG0 这; 这 ... (10 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: name :op1 "美"; 继续-01 :ARG0 方; 泄露-01 :aspect process; 继续-01 :aspect activity
  you have, the gold does not: name :op1 "美国"; 泄露-01 :aspect performance; 继续-01 :aspect performance
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 认为-02 :ARG1 行为; 行为 :mod 背叛-01; 背叛-01; 背叛-01 :ARG0 官员; 官员 :mod 我行我素; 我行我素; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构; 背叛-01 :aspect performance; 背叛-01 :quote s32i2; s32i2; 认为-02 :ARG2 不利-01; 不利-01 :ARG1 成功-01 ... (25 more)
  you have, the gold does not: 认为-02 :ARG1 不利-01; 不利-01 :ARG0 行为; 行为 :mod 背叛; 背叛; 行为 :possessor 官员; 我行我素-01 :ARG0 官员; 我行我素-01; 我行我素-01 :aspect habitual; 机构 :part 官员; 不利-01 :ARG1 取得-01; 取得-01; 取得-01 :ARG1 成功; 成功; 取得-01 :ARG0 行动 ... (26 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 称-02 :ARG1 and; and :op1 政府; 政府; 政府 :place country; 警察 :place country; 愤怒-01 :quote 报道-01; 展示-01 :ARG0 报纸; 报纸; 报纸 :place country; 照片 :topic 爆炸案; 照片 :mod 现场; 展示-01 :quote 报道-01 ... (38 more)
  you have, the gold does not: 报道-01 :ARG1 and; and :op1 government-organization; name :op1 "政府"; government-organization :mod country; 展示-01 :ARG0 newspaper; newspaper; newspaper :place country; 照片 :topic 现场; 爆炸案 :part 现场; 警察 :mod 反恐; 反恐; 摧毁-01 :ARG0 泄露-01; 泄露-01; 泄露-01 :aspect performance ... (25 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 物品 :place park; consecutive :op2 出动-01; 控制-01 :ARG0 小组; 控制-01 :ARG1 爆炸-01; 爆炸-01; 爆炸-01 :aspect process; 控制-01 :aspect activity
  you have, the gold does not: and; and :op1 发现-01; 发现-01 :place park; and :op2 出动-01; 小组 :mod 控制-01; 控制-01 :ARG1 爆炸; 爆炸; 控制-01 :aspect state
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 遗留-01 :ARG2 现场
  you have, the gold does not: 遗留-01 :place 现场
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 居民 :place city; 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会
  you have, the gold does not: 居民 :mod city; 免费; 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 孩子 :quant 许多
  you have, the gold does not: 事发-01 :ARG0 implicit-argument; implicit-argument
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: and; and :op1 提供-02; 提供-02; 提供-02 :ARG0 酒店; 酒店 :place 附近; 提供-02 :ARG2 儿童; 走失-00 :ARG0 儿童; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 庇护-01 :aspect performance; 提供-02 :aspect performance; and :op2 带到-01
  you have, the gold does not: consecutive; consecutive :op1 提供-01; 提供-01; 提供-01 :ARG0 酒店; 酒店 :mod 附近; 提供-01 :ARG1 庇护-01; 庇护-01 :aspect state; 提供-01 :ARG2 儿童; 走失-00 :ARG1 儿童; 走失-00 :aspect performance; 提供-01 :aspect performance; consecutive :op2 带到-01
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name; 地处-01 :mod 部分; 服务-01 :aspect process; 暂停-01 :aspect state
  you have, the gold does not: 暂停-01 :ARG0 station; name :op2 "维多利亚站"; station :mod 部分; 暂停-01 :ARG1 服务; 服务; 暂停-01 :aspect performance; 继续-01 :temporal 第二天; 第二天
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; 袭击-01 :mod 骇人听闻; 袭击-01 :quote 称-01; 袭击-01 :aspect performance; 称-01 :aspect state; consecutive :op2 主持-01; 委员会 :topic 情况; 情况 :manner 紧急; 情况 :mod 民事
  you have, the gold does not: and; and :op1 称-01; 称-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 袭击 :mod 骇人听闻; 称-01 :aspect performance; and :op2 主持-01; 委员会 :mod 民事; 委员会 :mod 紧急; 委员会 :mod 情况
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 企业 :mod 当地; 帮助-01 :ARG0 and; 帮助-01 :ARG1 者; 者; 受害-01 :ARG1 者; 受害-01; 受害-01 :aspect performance; 帮助-01 :aspect performance
  you have, the gold does not: and :op1 称-01; 称-01 :aspect performance; and :op2 致敬-01; and; 致敬-01 :ARG0-of? 帮助-01; 帮助-01 :ARG1 受害者; 受害者
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 举行-01 :temporal 第二天; 第二天 :temporal 晚上; 举行-01 :quote 宣布-01
  you have, the gold does not: 举行-01 :ARG0 person; 举行-01 :temporal 晚上; 晚上 :temporal 第二天
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state; 暂停-01 :quote 宣布-01
  you have, the gold does not: 暂停-01 :ARG0 党派; 暂停-01 :ARG1 活动; 活动 :mod 竞选; 活动 :topic 大选; 大选 :place country; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人; 人 :refer-number plural; 影响-01 :ARG1 人; 影响-01 :quote 表达-01
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; 表达-01 :recipient 人们; 人们; 人们 :refer-number plural; 影响-01 :ARG1 人们
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; and :op2 称-02; 称-02; 称-02 :ARG0 作家; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01; 解决-01 :aspect process; 解决-01 :quote 发表-01; 寻找-01 :aspect activity; 寻找-01 :quote 发表-01; 需要-01 :aspect state ... (27 more)
  you have, the gold does not: 作家 :mod 政治; and :op2 称-01; 称-01; 称-01 :ARG0 作家; 称-01 :ARG1 需要-02; 需要-02; 需要-02 :ARG0 implicit-argument; 需要-02 :ARG2 寻找-01; 方案 :mod 解决; 解决; 寻找-01 :aspect performance; 需要-02 :aspect state; 称-01 :aspect performance; 人 :quant 部分 ... (15 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: 举办-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; 仪式 :manner 默哀-01; 举办-01 :purpose 此; 此; 开赛-01 :ARG0 game; name :op2 "决赛"; game :temporal date-entity; game :place country; implicit-predicate :ARG1 game; implicit-predicate; implicit-predicate :ARG0 and; and ... (68 more)
  you have, the gold does not: 举办-01 :ARG0 international-organization; international-organization; international-organization :name name; 仪式 :mod 默哀-01; 开赛-01 :ARG0 决赛; 决赛; 决赛 :mod game; 决赛 :temporal date-entity; 决赛 :place country; 加强-01 :ARG0 international-organization; 措施 :mod 防护; 防护; 措施 :mod 安全; 加强-01 :place 周边 ... (7 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 声明-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name :op1 "曼联"; 举办-01 :ARG0 sports-organization; 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01 ... (41 more)
  you have, the gold does not: 声明-01 :ARG0 曼联; 曼联; 举办-01 :ARG0 曼联; 仪式 :mod 游行; 游行; 仪式 :mod 庆祝; 庆祝; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :ARG0 曼联; 夺冠-01 :manner 顺利; 顺利; 乐团 :mod 当地; 乐团 :place country; 出席-01 :ARG1 演出 ... (11 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: 夺冠-01 :ARG0 sports-organization; name :op1 "曼联"; 捐出-01 :ARG0 and; and :op1 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球"; name :op5 "俱乐部"; and :op2 sports-organization; 作为-01 :ARG1 monetary-quantity ... (17 more)
  you have, the gold does not: 夺冠-01 :ARG0 曼联; 曼联; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; sports-organization :mod 同城; 同城; sports-organization :mod 劲旅; 劲旅; 捐出-01 :purpose 作为-02; 作为-02; 作为-02 :ARG1 monetary-quantity; 作为-02 :ARG2 基金 ... (12 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; name :op3 "俱乐部队"; have-org-role-91 :ARG3 教练; 教练; 教练 :mod 总; 总; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 爆炸案 ... (87 more)
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 震惊-01; name :op3 "俱乐部"; have-org-role-91 :ARG3 总教练; 总教练; 事件 :mod 爆炸案; 震惊-01 :degree 相当; have-cause-91 :ARG2 参与-01; 参与-01 :ARG0 妻儿; have-rel-role-91 :ARG1 妻儿; 演唱会 :possessor individual-person; have-cause-91 :aspect state
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: 拿下-01 :ARG0 sports-organization; 拿下-01; 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总; 拿下-01 :place game; name :op2 "超级"; name :op3 "联赛"; 拿下-01 :aspect performance; 拿下-01 :temporal 甫; 甫; 决赛 :part 球队; 球队 :refer-number plural ... (36 more)
  you have, the gold does not: 球队 :mod 决赛; 活动 :mod 庆祝; 庆祝; 活动 :mod 游街; 游街; 活动 :mod 夺冠; 夺冠; 开赛-01 :ARG0 总决赛; 总决赛; 总决赛 :mod game; 开赛-01 :aspect performance; 取消-01 :cause 突发事件; 突发事件; 突发事件 :mod 此一 ... (15 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍 :mod 另; 另; 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; 举办-01 :ARG1 活动; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 主场; 主场 ... (6 more)
  you have, the gold does not: include-91 :ARG1 sports-organization; include-91; include-91 :ARG2 队伍; 队伍 :mod 另一; 另一; 活动 :mod 直播; 直播; 订-01 :ARG1 活动; 订-01; 订-01 :mod 原; 原; 订-01 :ARG2 举办-01; 举办-01 :aspect performance; 订-01 :aspect state ... (3 more)
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01 :ARG1 sports-facility; identity-91 :ARG1 sports-facility; identity-91 :ARG2 场地; event :place 场地; event; event :name name; name :op1 "2017"; name :op2 "年"; name :op3 "欧洲"; name :op4 "冠军"; name :op5 "联赛"; name :op6 "决赛"; 成为-01 :ARG2 比赛; 比赛 ... (16 more)
  you have, the gold does not: 成为-01 :ARG0 场地; 场地 :topic game; game; game :name name; name :op1 "欧洲"; name :op2 "冠军"; name :op3 "联赛"; name :op4 "决赛"; game :temporal date-entity; date-entity; date-entity :year 2017; identity-91 :ARG1 场地; identity-91 :ARG2 sports-facility; 成为-01 :ARG1 足球比赛 ... (9 more)
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :ARG0 心; 碎-01 :aspect state; 碎-01 :quote 写道-01; 觉得-01 :ARG1 抱歉-01; 抱歉-01; 抱歉-01 :quote 写道-01; 抱歉-01 :aspect state; and :op3 不知-01; 不知-01; 不知-01 :ARG1 说-01; 说-01 :quote 写道-01; 说-01 :aspect process; 不知-01 :aspect state; 写道-01 :temporal implicit-argument ... (5 more)
  you have, the gold does not: individual-person :mod 本人; 本人; 碎-01 :ARG1 心; 碎-01 :mod 都; 都; 碎-01 :aspect performance; 觉得-01 :ARG0 individual-person; 觉得-01 :ARG1 抱歉; 抱歉; and :op3 知-01; 知-01; 知-01 :polarity -; 知-01 :ARG0 individual-person; 知-01 :ARG1 说-01 ... (7 more)
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: 确定-01 :ARG1 公司; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次 :part event; 场次 :place continent; continent; continent :name name; name :op1 "欧洲"; 演出-01 :aspect process; 确定-01 :aspect state; 让-02 :ARG2 and; and ... (6 more)
  you have, the gold does not: 确定-01 :ARG0 公司; 确定-01 :ARG1 取消-01; 取消-01 :ARG0 公司; 取消-01 :ARG1 演出; 演出; 演出 :mod 场次; 演出 :mod 欧洲; 欧洲; event :part 演出; 确定-01 :aspect performance; 让-02 :ARG2 返回-01; 返回-01 :purpose 休息-01; 休息-01 :aspect activity; 返回-01 :temporal 先 ... (1 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 搭乘-01 :ARG0 individual-person; 搭乘-01 :temporal date-entity; date-entity; date-entity :timezone 下午; date-entity :day 翌日; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state; 抵-02 :aspect performance; and :op3 have-mod-91; have-mod-91; have-mod-91 :ARG1 神情 ... (11 more)
  you have, the gold does not: 抵-01 :ARG0 individual-person; 抵-01; 抵-01 :ARG1 state; 抵-01 :manner 搭乘-01; 抵-01 :temporal 下午; 下午 :temporal 翌日; 抵-01 :aspect performance; 拍到-01 :ARG1 and; and :op1 憔悴-01; 憔悴-01; 憔悴-01 :ARG0 神情; 憔悴-01 :aspect state; and :op2 浮肿-01; 浮肿-01 ... (2 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG1 支付-01; 丧葬 :mod 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 支付-01 :aspect process; 支付-01 :quote 声明-01; 愿意-01 :quote 声明-01; 追思-01 :ARG1 粉丝 ... (10 more)
  you have, the gold does not: 发表-01 :ARG1 声明; 声明; 声明 :topic 愿意-01; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :ARG0 individual-person; 支付-01 :ARG2 粉丝; 遇难-01 :ARG1 粉丝; 遇难-01 :aspect performance; 举办-01 :ARG0 individual-person; 发表-01 :temporal 后; 事发-01 :ARG0 implicit-argument; implicit-argument; 后 :quant 3 ... (1 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 照常-01 :ARG0 举行-01; 举行-01; 举行-01 :ARG1 and; and; 国家 :mod continent; name :op1 "欧洲"; 演唱会 :mod 部分; and :op2 巡回-01; 巡回-01; 巡回-01 :ARG1 continent; continent; continent :name name; name ... (5 more)
  you have, the gold does not: 照常-01 :ARG0 and; 国家 :mod 欧洲; 欧洲; 国家 :mod 部分; and :op2 巡回; 巡回; 巡回 :place continent; 宣布-01 :mod 也; 也
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01; 发生-01 :ARG0 事故; 发生-01 :aspect performance; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; name :op1 "曼彻斯特"; city :mod country; country ... (13 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 重返-01 :ARG1 发生地; 发生地; 发生地 :mod 事故; identity-91 :ARG1 发生地; name :op2 "曼彻斯特"; 重返-01 :purpose 举行-01; 举行-01 :ARG1 演唱会; 演唱会; 演唱会 :mod 公益; 公益; 演唱会 :name name; name :op1 "One"; name :op2 "Love" ... (1 more)
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: and; and :op1 宣布-01; name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :quote 宣布-01; and :op2 包括-01; 包括-01; 包括-01 :ARG0 艺人; 艺人; 演出-01 :ARG0 艺人; 演出-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state ... (79 more)
  you have, the gold does not: 宣布-01 :ARG0 implicit-argument; implicit-argument; name :op2 "特拉福德板"; name :op3 "球场"
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: and :op1 表达-01; and :op2 政府; 政府; 政府 :mod 国; and :op2 包括-01; and; and :op11 country; country; country :name name; name :op1 "印度"; and :op12 country; country; country :name name; name ... (66 more)
  you have, the gold does not: and :op2 government-organization; government-organization; government-organization :name name; name :op1 "政府"; 表达-01 :ARG0-of? 包括-01
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 举行-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (author :full-affirmative 临近-01(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (author :full-affirmative 临近-01(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 达-01(s4)); (author :full-affirmative 事发-01(s4)); (author :full-affirmative 离开-01(s4)); (author :full-affirmative 聚集-01(s4)); (author :full-affirmative 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (爆炸-01(s3) :same-event 事发-01(s4)) ... (720 more)
  you have, the gold does not: (document-creation-time :before 举行-01(s1)); (document-creation-time :before have-cause-91(s2)); (举行-01(s1) :overlap 爆炸-01(s2)); (爆炸-01(s2) :contained 死亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (document-creation-time :before 爆炸-01(s3)); (爆炸-01(s3) :overlap 爆炸-01(s2)); (author :full-affirmative 爆炸-01(s3)); (演唱会(s2) :same-entity event(s3)); (document-creation-time :before and(s4)); (author :full-affirmative and(s4)); (document-creation-time :before and(s5)); (宣布-01(s5) :before 认定-02(s5)); (document-creation-time :before and(s6)); (document-creation-time :before 声称-01(s7)); (document-creation-time :before 包括-01(s8)); (document-creation-time :before and(s9)); (document-creation-time :before and(s11)); (document-creation-time :before and(s12)); (author :full-affirmative 住在-01(s12)); (document-creation-time :before but-91(s13)); (author :full-negative 知道-01(s13)); (author :full-negative 见-01(s13)); (document-creation-time :before consecutive(s14)); (individual-person(s11) :same-entity individual-person(s14)); (document-creation-time :before and(s15)); (document-creation-time :before consecutive(s16)); (author :full-affirmative 就读-01(s16)) ... (53 more)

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
