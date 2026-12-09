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
- Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院. 接触 is 接触-01 (gold zh-t0002 s25).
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
- X 致使/造成 Y with a noun subject → `(have-cause-91 :ARG1 Y-event :ARG2 X)` at the root, never 致使-01 (gold doc 10 s2: 这场 袭击 致使 … 身亡 → `(have-cause-91 :ARG1 (身亡-01 …) :ARG2 (袭击-01 :mod (这场)))`). When 致使 follows a full clause (…发生爆炸 ，致使 23 人 死亡 119 人伤) → the clause's event is the root with `:cause-of (and :op1 (死亡-01 …) :op2 (伤-01 …))`, no have-cause-91 (gold zh-t0002 s2). 导致 keeps its own predicate: X 导致 Y → `(导致-01 :ARG1 X :ARG2 Y)` (gold zh-t0017 s8).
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
- In wiki articles (gold zh-t0001, zh-t0002), where the text writes 《 》 around a newspaper's name, the marks are ops: 《 世界 新闻 周报 》 → `(newspaper :name (name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))`; the same for 《 纽约时报 》, 《 大纪元 时报 》, 《 文汇报 》. A name written without the marks gets none (美国 世界 新闻 周报, 新浪网).
- Exception to 'no :quote': in wiki articles that retell tabloid or hearsay stories (gold zh-t0001 s15-s51) and in wiki articles about an incident such as a bombing (gold zh-t0002), every content event of 表示/称/宣布/写道/声明/告诉/报道/发表 takes `:quote <the reporting event>` inside the graph, e.g. `(报导-01 :ARG1 (拍-01 … :quote 报导-01))`, `(宣布-01 :ARG1 (举行-01 … :quote 宣布-01))`, `(写道-01 :ARG1 (and (碎-01 … :quote 写道-01) …))`. The source entity is still the conceiver in the modal triples. Short wire-style news reports keep no :quote.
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
- Senses from gold zh-t0002: 提供 庇护/帮助 (an event) → 提供-02 (ARG0 the provider, ARG2 the receiver, ARG3 the event: `(提供-02 :ARG2 儿童 :ARG3 (庇护-01 …))`); 跟 X 有 联系 → `(联系-02 :ARG1 X :ARG1 person)`, with no 有-03; 与 X 存在 关联 → `(关联-01 :ARG1 X)`; 抵 (arrive) → 抵-02; 破门 → 破-02; 献给-01; 系上-01; 推向-01 (ARG2 the direction); 指定-02; 投入-02; 疑似-01 (ARG0 the entity, ARG1 what it is suspected to be). Words with no entry (憔悴, 浮肿) → `(have-mod-91 :ARG1 (神情 :possessor X) :ARG2 (憔悴))`.
- Superlatives and firsts limited by 自 X 以来: 自 X 以来 … 死伤 最 惨重 的 袭击 → `(袭击-01 :place-of (and (死-01) (伤-01) :ARG1-of (have-degree-91 :ARG2 (惨重-01) :ARG3 (最) :range (以来 :op1 X))))`; 自 Y 以来 的 首起 袭击 → `(袭击-01 :ord (ordinal-entity :value 1 :range (以来 :op1 Y)))`. Never `:temporal (以来 …)` and never `:mod (首起)` here (gold zh-t0002 s6).
- 欧洲 足球 协会 (UEFA) and other football associations → `sports-organization`, never association or international-organization. 英国 政府 / 当地 政府 / 多国 政府 in zh-t0002 → plain `(政府 :place (country "英国"))`, `(政府 :place (当地))`, `(政府 :mod 国)`, not a government-organization named "政府". A bare 父母 with no possessor written → plain `(父母)`, with no have-rel-role-91.

## Edits so far (most recent last)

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
- applied modify: Both runs put have-cause-91 at the root of a clause + 致使 sentence; gold used :cause-of
- applied modify: Gold zh-t0002 (wiki article on the Manchester attack) uses :quote throughout; both runs wrote none
- applied modify: Both runs dropped the 《 》 ops for 《 纽约时报 》 in zh-t0002
- applied modify: Both runs wrote 接触-00 from this list; gold has 接触-01
- applied add: Both runs used wrong senses and roles for these verbs
- applied add: Both runs wrote :temporal 以来 and :mod 首起
- applied add: Runs mistyped UEFA, named 政府, and wrapped bare 父母 in have-rel-role-91

The practice material is given to you in 11 parts; this is part 11. The current notes already hold what you wrote from the earlier parts.

## Practice document 18 (zh-t0007)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年 2 月 5 日 在 日本 发布 。
2	此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。
3	江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。
4	他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。
5	可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。
6	他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事件 等 。
7	柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。
8	金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。
9	但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。
10	他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。
11	之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。
12	经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。
13	但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。
14	在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。
15	轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。
16	在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。
17	而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。
18	之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。
19	柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。
20	柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。
21	金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的 死者 是 另 一个 掌权者 双叶 要 。
22	透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。
23	柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。
24	在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。
25	柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。
26	浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。
27	金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。
28	可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。
29	金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。
30	他们 亦 发现 了 土田 文子 。
31	金田一 最后 揭露 真凶 为 日冲 龙平 。
32	日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。
33	鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。
34	此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。
35	在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。
36	他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。
37	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。
38	他们 还 在 地下 矿坑 发现 大量 炸弹 。
39	二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
40	柯南 之后 亦 击败 浅见 京太郎 。
41	在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。
42	他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。
43	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。
44	他们 还 遇到 鸟羽 美悠 。
45	二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
46	但 日冲 龙平 却 带走 了 日冲 龙一 。
47	金田一 最终 成功 击败 日冲 龙平 。
48	二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿 抢 到手 ， 并 把 岛屿 名称 更 改为 夕闇岛 。
49	而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。
50	此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。
51	大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。
52	在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。
53	「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。
54	「 移动 」 指令 能 让玩家 移动 至 不同 地点 。
55	「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。
56	「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。
57	而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。
58	此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 的 关键词 。
59	除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。
60	俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。
61	3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。
62	笔记 调查 即 检查 物品 并 填写 答案 。
63	当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。
64	「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。
65	在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。
66	在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。
67	当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。
68	若 生命 条 下跌 至 零 ， 游戏 将会 结束 。
69	此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。
70	足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。
71	滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。
72	定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。
73	锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。
74	于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒险 解谜 任天堂 DS 游戏 ， 并且 表示 此 游戏 将会于 2009 年 2 月 5 日 发布 ， 其 价格 为 5040 円 （ 含税 ） 。
75	此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。
76	此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。
77	此 游戏 的 销量 不错 。
78	在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
79	在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。
80	在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
81	截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。
82	截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1r / identity-91
    :ARG1 (s1g / game
        :name (s1n / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》"))
    :ARG2 (s1y / 游戏
        :quant 1
        :unit (s1u / 款)
        :medium (s1m / product
            :name (s1n2 / name :op1 "任天堂" :op2 "DS"))
        :ARG1-of (s1d / 开发-01
            :ARG0 (s1c / company
                :name (s1n3 / name :op1 "南梦宫" :op2 "万代"))
            :aspect performance)
        :ARG1-of (s1p / 发布-01
            :temporal (s1t / date-entity :year 2009 :month 2 :day 5)
            :place (s1j / country
                :name (s1n4 / name :op1 "日本"))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2r / 作为-02
    :ARG0 (s2a / and
        :op1 (s2k / individual-person
            :name (s2n / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2j / individual-person
            :name (s2n2 / name :op1 "金田一一")))
    :ARG1 (s2z / 主角)
    :ARG2 (s2c / 章节
        :mod (s2e / 每个)
        :part-of (s2g / 游戏
            :mod (s2t / 此)))
    :manner (s2m / 交替-01
        :ARG0 s2a
        :aspect habitual)
    :aspect habitual)

# ::snt 3
# sentence level graph:
(s3r / 来到-01
    :ARG0 (s3g / 一行人
        :ARG2-of (s3i / include-91
            :ARG1 (s3a / and
                :op1 (s3k / individual-person
                    :name (s3n1 / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3l / individual-person
                    :name (s3n2 / name :op1 "毛利" :op2 "兰"))
                :op3 (s3o / individual-person
                    :name (s3n3 / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3h / individual-person
                    :name (s3n4 / name :op1 "阿笠" :op2 "博士"))
                :op5 (s3e / 等))))
    :ARG1 (s3d / island
        :name (s3n5 / name :op1 "夕闇岛")
        :ARG1-of (s3q / identity-91
            :ARG2 (s3s / 胜地
                :place-of (s3v / 旅游-01
                    :aspect state))
            :aspect state))
    :purpose (s3w / 调查-01
        :ARG0 s3g
        :ARG1 (s3x / 神隐-00
            :ARG1-of (s3y / identity-91
                :ARG2 (s3z / 现象
                    :mod (s3m / 不可思义))
                :aspect state)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / consecutive
    :op1 (s4a / 遇上-01
        :ARG0 (s4t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s4m / individual-person
            :name (s4n / name :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4d / 决定-01
        :ARG0 s4t
        :ARG1 (s4h / 协助-02
            :ARG0 s4t
            :ARG1 (s4s / person :refer-person 3rd :refer-number singular)
            :ARG2 (s4x / 寻找-01
                :ARG0 s4t
                :ARG1 (s4b / and
                    :op1 (s4j / individual-person
                        :name (s4n2 / name :op1 "金田一一")
                        :ARG0-of (s4v / 神隐-00
                            :aspect performance))
                    :op2 (s4k / individual-person
                        :name (s4n3 / name :op1 "剑持勇")
                        :ARG1-of (s4i / identity-91
                            :ARG2 (s4q / 刑事)
                            :aspect state)))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / but-91
    :ARG1 (s5k / 杀-01
        :ARG1 (s5m / individual-person
            :name (s5n / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (s5h / have-rel-role-91
                :ARG2 (s5j / individual-person
                    :name (s5n2 / name :op1 "金田一"))
                :ARG3 (s5t / 同学
                    :temporal (s5z / 中学))))
        :temporal (s5q / 期间
            :op1 (s5x / 寻找-01
                :ARG1 s5j
                :aspect process))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / 发现-01
    :ARG0 (s6t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s6e / 事件
        :quant (s6q / 很多)
        :ARG0-of (s6o / 奇怪-01
            :aspect state)
        :ARG0-of (s6b / 包括-01
            :ARG1 (s6a / and
                :op1 (s6i / island
                    :name (s6n / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                    :ARG1-of (s6d / 描述-01
                        :ARG0 (s6j / individual-person
                            :name (s6n2 / name :op1 "金田一"))
                        :aspect performance))
                :op2 (s6c / 惨剧
                    :temporal (s6f / 前
                        :op1 (s6g / temporal-quantity :quant 25 :unit (s6u / 年))))
                :op3 (s6s / 事件
                    :ARG1-of (s6y / identity-91
                        :ARG2 (s6z / 自杀-01
                            :ARG0 (s6k / individual-person
                                :name (s6n3 / name :op1 "一之濑" :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :op4 (s6w / 等))
            :aspect state))
    :temporal (s6v / 调查-01
        :ARG0 s6t
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7f / 找出-01
        :ARG0 (s7k / individual-person
            :name (s7n / name :op1 "柯南"))
        :ARG1 (s7z / 真凶
            :ARG1-of (s7i / identity-91
                :ARG2 (s7l / individual-person
                    :name (s7n2 / name :op1 "滨田" :op2 "凉子"))
                :aspect state))
        :temporal (s7t / 最终)
        :mod (s7c / 成功)
        :aspect performance)
    :op2 (s7a / identity-91
        :ARG1 (s7s / 身份
            :ARG0-of (s7m / 真实-01
                :aspect state)
            :possessor s7l)
        :ARG2 (s7e / individual-person
            :name (s7n3 / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7j / individual-person
                    :name (s7n4 / name :op1 "惠一"))
                :ARG3 (s7d / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8r / 来到-01
    :ARG0 (s8j / individual-person
        :name (s8n / name :op1 "金田一"))
    :ARG1 (s8d / island
        :name (s8n2 / name :op1 "夕闇岛"))
    :reason (s8y / 邀请-01
        :ARG0 (s8m / individual-person
            :name (s8n3 / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8j
        :ARG2 (s8l / 来-01
            :ARG0 s8j
            :ARG1 s8d
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / but-91
    :ARG1 (s9f / 发现-01
        :ARG0 (s9a / and
            :op1 (s9j / individual-person
                :name (s9n / name :op1 "金田一"))
            :op2 (s9k / individual-person
                :name (s9n2 / name :op1 "剑持"))
            :ARG0-of (s9v / 神隐-00
                :aspect performance))
        :ARG1 (s9h / have-location-91
            :ARG1 s9a
            :ARG2 (s9i / 岛屿
                :quant 1
                :unit (s9u / 个)
                :ARG0-of (s9l / 看似-01
                    :ARG1 (s9d / island
                        :name (s9n3 / name :op1 "夕闇岛")
                        :temporal (s9q / 前
                            :op1 (s9t / temporal-quantity :quant 25 :unit (s9y / 年))))
                    :aspect state)
                :ARG1-of (s9o / identity-91
                    :ARG2 (s9e / island
                        :name (s9n4 / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))
                    :aspect state))
            :aspect state)
        :mod (s9c / 却)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / 通信-00
    :ARG0 (s10t / person :refer-person 3rd :refer-number plural)
    :ARG2 (s10k / individual-person
        :name (s10n / name :op1 "柯南"))
    :instrument (s10b / 徽章
        :mod (s10d / 侦探)
        :mod (s10m / 通信)
        :ARG1-of (s10c / 捡回-01
            :ARG0 s10t
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11r / consecutive
    :op1 (s11k / 杀-01
        :ARG1 (s11m / 男子
            :quant 1
            :unit (s11u / 名))
        :place (s11l / 图书馆)
        :temporal (s11z / 之后)
        :aspect performance)
    :op2 (s11s / 声称-01
        :ARG0 (s11p / 人
            :place (s11q / 上
                :op1 (s11d / 岛)))
        :ARG1 (s11i / identity-91
            :ARG1 (s11n / 人
                :mod (s11o / 那个))
            :ARG2 (s11e / individual-person
                :name (s11n2 / name :op1 "一之濑" :op2 "惠一")
                :ARG1-of (s11y / identity-91
                    :ARG2 (s11g / 者
                        :ARG0-of (s11h / 掌权-01
                            :place (s11w / 上
                                :op1 s11d)
                            :aspect state))
                    :aspect state))
            :aspect state)
        :mod (s11c / 都)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12r / 发现-01
    :ARG0 (s12j / individual-person
        :name (s12n / name :op1 "金田一"))
    :ARG1 (s12i / identity-91
        :ARG1 (s12z / 真凶)
        :ARG2 (s12p / person
            :ARG0-of (s12s / 声称-01
                :ARG1 (s12m / individual-person
                    :name (s12n2 / name :op1 "鸟羽" :op2 "美鹤")
                    :ARG1-of (s12y / identity-91
                        :ARG2 (s12q / 母亲
                            :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12l / individual-person
                                    :name (s12n3 / name :op1 "鸟羽" :op2 "美佐"))))
                        :aspect state))
                :aspect state))
        :aspect state)
    :temporal (s12t / 终于)
    :manner (s12d / 调查-01
        :aspect process)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13r / but-91
    :ARG1 (s13d / 带走-01
        :ARG0 (s13l / individual-person
            :name (s13n / name :op1 "日冲龙平")
            :ARG1-of (s13i / identity-91
                :ARG2 (s13g / 领袖
                    :mod (s13k / 矿工))
                :aspect state))
        :ARG1 (s13m / individual-person
            :name (s13n2 / name :op1 "美鹤"))
        :temporal (s13t / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14r / 袭击-01
    :ARG1 (s14d / island
        :name (s14n / name :op1 "夕闇岛")
        :ARG1-of (s14s / 所在-01
            :ARG0 (s14k / individual-person
                :name (s14n2 / name :op1 "柯南"))
            :aspect state))
    :instrument (s14b / 炸弹)
    :manner (s14m / 接连-01
        :aspect state)
    :temporal (s14p / 破解-01
        :ARG0 (s14j / individual-person
            :name (s14n3 / name :op1 "金田一"))
        :ARG1 (s14c / 案件)
        :aspect process)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15r / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15l / 轮船)
        :op2 (s15c / 餐厅
            :place (s15h / 海上))
        :op3 (s15g / 馆
            :topic (s15d / 数据
                :mod (s15x / 乡土))))
    :mod (s15j / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16r / 发现-01
    :ARG0 (s16k / individual-person
        :name (s16n / name :op1 "柯南"))
    :ARG1 (s16m / 矿坑
        :quant 1
        :unit (s16u / 个)
        :ARG1-of (s16f / 废弃-01
            :aspect state))
    :place (s16x / 下
        :op1 (s16g / 馆
            :topic (s16d / 资料
                :mod (s16y / 乡土))
            :ARG1-of (s16z / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17r / 神隐-00
    :ARG0 (s17g / organization
        :name (s17n / name :op1 "少年" :op2 "侦探团"))
    :temporal (s17d / 当晚)
    :temporal (s17c / 调查-01
        :ARG0 s17g
        :ARG1 (s17m / 矿坑
            :ARG1-of (s17f / 废弃-01
                :aspect state))
        :aspect process)
    :mod (s17y / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18f / 发现-01
        :ARG0 (s18k / individual-person
            :name (s18n / name :op1 "柯南"))
        :ARG1 (s18b / 尸体
            :possessor (s18a / and
                :op1 (s18j / individual-person
                    :name (s18n2 / name :op1 "箍" :op2 "山彻")
                    :ARG1-of (s18i / identity-91
                        :ARG2 (s18g / 记者
                            :ARG0-of (s18d / 调查-01
                                :ARG1 (s18c / 惨剧
                                    :temporal (s18q / 前
                                        :op1 (s18t / temporal-quantity :quant 25 :unit (s18u / 年))))
                                :aspect process))
                        :aspect state))
                :op2 (s18m / individual-person
                    :name (s18n3 / name :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91
                        :ARG2 s18j
                        :ARG3 (s18e / 导师)))))
        :temporal (s18z / 之后)
        :manner (s18y / 接连-01
            :aspect state)
        :aspect performance)
    :op2 (s18x / exist-91
        :ARG1 (s18w / 附近
            :op1 s18b)
        :ARG2 (s18v / 炸弹)
        :mod (s18o / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19r / 发现-01
    :ARG0 (s19k / individual-person
        :name (s19n / name :op1 "柯南"))
    :ARG1 (s19x / exist-91
        :ARG1 (s19e / 事件
            :mod (s19a / 袭击-01
                :instrument (s19b / 炸弹)
                :aspect performance))
        :ARG2 (s19f / 犯人
            :quant 2
            :unit (s19u / 个)
            :ARG1-of (s19i / identity-91
                :ARG2 (s19c / and
                    :op1 (s19z / 真凶)
                    :op2 (s19g / 者
                        :ARG0-of (s19d / 抄袭-01
                            :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19m / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20r / but-91
    :ARG1 (s20f / 找出-01
        :ARG0 (s20k / individual-person
            :name (s20n / name :op1 "柯南"))
        :ARG1 (s20i / identity-91
            :ARG1 (s20g / 者
                :ARG0-of (s20d / 抄袭-01
                    :aspect performance))
            :ARG2 (s20l / individual-person
                :name (s20n2 / name :op1 "仓本" :op2 "高史")
                :ARG1-of (s20h / have-rel-role-91
                    :ARG2 (s20m / individual-person
                        :name (s20n3 / name :op1 "木本" :op2 "阳司")
                        :ARG1-of (s20y / identity-91
                            :ARG2 (s20z / 者
                                :ARG0-of (s20q / 掌权-01
                                    :place (s20p / 岛屿)
                                    :aspect state))
                            :aspect state))
                    :ARG3 (s20s / 秘书)))
            :aspect state)
        :temporal (s20t / 最终)
        :aspect performance)
    :ARG2 (s20v / 掳走-01
        :ARG0 (s20w / 真凶
            :mod (s20a / 袭击-01
                :instrument (s20b / 炸弹)
                :aspect performance))
        :ARG1 s20m
        :temporal (s20x / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21r / and
    :op1 (s21f / 发现-01
        :ARG0 (s21j / individual-person
            :name (s21n / name :op1 "金田一"))
        :ARG1 (s21g / 女孩
            :quant 1
            :unit (s21u / 个)
            :ARG0-of (s21m / 目睹-01
                :ARG1 (s21e / 事件
                    :ARG1-of (s21y / identity-91
                        :ARG2 (s21k / 杀人-01
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :ARG0-of (s21o / 失忆-00
                :aspect state))
        :place (s21p / 上
            :op1 (s21h / 海滩))
        :temporal (s21t / 后
            :op1 (s21d / 解决-01
                :ARG0 s21j
                :ARG1 (s21c / 事件
                    :ARG1-of (s21b / 杀-01
                        :ARG1 (s21l / individual-person
                            :name (s21n2 / name :op1 "一之濑" :op2 "惠一"))
                        :aspect performance))
                :aspect performance))
        :aspect performance)
    :op2 (s21s / 声称-01
        :ARG0 (s21i / 岛民)
        :ARG1 (s21a / identity-91
            :ARG1 (s21z / 者
                :ARG0-of (s21w / 死-01
                    :aspect performance)
                :part-of (s21x / 事件
                    :mod (s21q / 该)
                    :ARG1-of (s21v / identity-91
                        :ARG2 (s21r2 / 杀人-01
                            :aspect performance)
                        :aspect state)))
            :ARG2 (s21aa / individual-person
                :name (s21n3 / name :op1 "双叶" :op2 "要")
                :ARG1-of (s21ab / identity-91
                    :ARG2 (s21ac / 者
                        :mod (s21ad / 另)
                        :ARG0-of (s21ae / 掌权-01
                            :aspect state))
                    :aspect state))
            :aspect state)
        :mod (s21af / 都)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22r / but-91
    :ARG1 (s22f / 找出-01
        :ARG0 (s22j / individual-person
            :name (s22n / name :op1 "金田一"))
        :ARG1 (s22z / 真凶
            :ARG1-of (s22i / identity-91
                :ARG2 (s22h / individual-person
                    :name (s22n2 / name :op1 "须永" :op2 "秀雄"))
                :aspect state))
        :medium (s22c / 证词
            :possessor (s22g / 女孩
                :ARG0-of (s22m / 失忆-00
                    :aspect state)))
        :aspect performance)
    :ARG2 (s22t / 逃走-01
        :ARG0 s22h
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23r / 参加-01
    :ARG0 (s23k / individual-person
        :name (s23n / name :op1 "柯南"))
    :ARG1 (s23y / 宴会
        :ARG1-of (s23j / 举办-01
            :ARG0 (s23z / 者
                :ARG0-of (s23q / 掌权-01
                    :place (s23d / island
                        :name (s23n2 / name :op1 "夕闇岛"))
                    :aspect state))
            :aspect performance))
    :purpose (s23c / 调查-01
        :ARG0 s23k
        :ARG1 (s23h / 惨剧
            :temporal (s23f / 前
                :op1 (s23t / temporal-quantity :quant 25 :unit (s23u / 年))))
        :aspect process)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 杀-01
    :ARG1 (s24a / and
        :op1 (s24k / individual-person
            :name (s24n / name :op1 "土田" :op2 "幸惠")
            :ARG1-of (s24h / have-rel-role-91
                :ARG2 (s24l / individual-person
                    :name (s24n2 / name :op1 "土田" :op2 "文子")
                    :ARG1-of (s24i / identity-91
                        :ARG2 (s24g / 者
                            :ARG0-of (s24q / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24d / 女儿)))
        :op2 (s24m / individual-person
            :name (s24n3 / name :op1 "水川" :op2 "英二")
            :ARG1-of (s24j / have-rel-role-91
                :ARG2 (s24o / individual-person
                    :name (s24n4 / name :op1 "水川" :op2 "助吉")
                    :ARG1-of (s24y / identity-91
                        :ARG2 (s24z / 者
                            :ARG0-of (s24w / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24e / 儿子))))
    :place (s24p / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25r / but-91
    :ARG1 (s25f / 发现-01
        :ARG0 (s25k / individual-person
            :name (s25n / name :op1 "柯南"))
        :ARG1 (s25i / identity-91
            :ARG1 (s25z / 真凶)
            :ARG2 (s25m / individual-person
                :name (s25n2 / name :op1 "土田" :op2 "明美")
                :ARG1-of (s25h / have-rel-role-91
                    :ARG2 (s25l / individual-person
                        :name (s25n3 / name :op1 "土田" :op2 "文子"))
                    :ARG3 (s25d / 女儿)))
            :aspect state)
        :temporal (s25t / 最终)
        :aspect performance)
    :ARG2 (s25j / identity-91
        :ARG1 (s25g / 者
            :ARG0-of (s25s / 指使-01
                :ARG1 s25m
                :aspect performance))
        :ARG2 (s25q / individual-person
            :name (s25n4 / name :op1 "浅见" :op2 "京太郎")
            :ARG1-of (s25y / identity-91
                :ARG2 (s25w / 真凶
                    :mod (s25a / 袭击-01
                        :instrument (s25b / 炸弹)
                        :aspect performance))
                :aspect state))
        :mod (s25c / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26r / 掳走-01
    :ARG0 (s26k / individual-person
        :name (s26n / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26l / individual-person
            :name (s26n2 / name :op1 "土田" :op2 "文子"))
        :op2 (s26m / individual-person
            :name (s26n3 / name :op1 "水川" :op2 "助吉")))
    :temporal (s26t / 逃走-01
        :ARG0 s26k
        :aspect performance)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27r / 带到-01
    :ARG0 (s27l / individual-person
        :name (s27n / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27p / person :refer-person 3rd :refer-number singular)
    :ARG2 (s27g / 公馆
        :possessor (s27m / individual-person
            :name (s27n2 / name :op1 "三井" :op2 "镇长")))
    :temporal (s27t / 后
        :op1 (s27f / 侦破-01
            :ARG0 (s27j / individual-person
                :name (s27n3 / name :op1 "金田一"))
            :ARG1 (s27c / 案件)
            :aspect performance))
    :mod (s27b / 便)
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28r / but-91
    :ARG1 (s28f / 包围-01
        :ARG0 (s28k / 矿工)
        :ARG1 (s28g / 公馆)
        :mod (s28b / 便)
        :temporal (s28t / 后
            :op1 (s28j / 进入-01
                :ARG0 (s28m / individual-person
                    :name (s28n / name :op1 "金田一"))
                :ARG1 s28g
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29r / and
    :op1 (s29f / 发现-01
        :ARG0 (s29j / individual-person
            :name (s29n / name :op1 "金田一"))
        :ARG1 (s29b / 尸体
            :quant 1
            :unit (s29u / 具))
        :mod (s29a / 还)
        :aspect performance)
    :op2 (s29s / 声称-01
        :ARG0 (s29g / 人
            :ARG2-of (s29i / include-91
                :ARG1 (s29c / and
                    :op1 (s29l / individual-person
                        :name (s29n2 / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s29e / 等))))
        :ARG1 (s29d / identity-91
            :ARG1 (s29z / 者
                :ARG0-of (s29w / 死-01
                    :aspect performance))
            :ARG2 (s29m / individual-person
                :name (s29n3 / name :op1 "三井" :op2 "镇长"))
            :aspect state)
        :mod (s29o / 则)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30r / 发现-01
    :ARG0 (s30t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s30l / individual-person
        :name (s30n / name :op1 "土田" :op2 "文子"))
    :mod (s30y / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31r / 揭露-01
    :ARG0 (s31j / individual-person
        :name (s31n / name :op1 "金田一"))
    :ARG1 (s31i / identity-91
        :ARG1 (s31z / 真凶)
        :ARG2 (s31l / individual-person
            :name (s31n2 / name :op1 "日冲" :op2 "龙平"))
        :aspect state)
    :temporal (s31t / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32r / consecutive
    :op1 (s32f / 困-01
        :ARG0 (s32l / individual-person
            :name (s32n / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32g / 人
            :ARG2-of (s32i / include-91
                :ARG1 (s32a / and
                    :op1 (s32j / individual-person
                        :name (s32n2 / name :op1 "金田一"))
                    :op2 (s32e / 等))))
        :ARG2 (s32m / 中
            :op1 (s32h / 小屋
                :mod (s32b / 炸弹)))
        :temporal (s32t / 随即)
        :aspect performance)
    :op2 (s32s / 救出-01
        :ARG0 (s32k / individual-person
            :name (s32n3 / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 (s32p / person :refer-person 3rd :refer-number plural)
        :mod (s32y / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33r / 表明-01
    :ARG0 (s33k / individual-person
        :name (s33n / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33i / identity-91
        :ARG1 s33k
        :ARG2 (s33m / individual-person
            :name (s33n2 / name :op1 "鸟羽" :op2 "美悠")
            :ARG1-of (s33h / have-rel-role-91
                :ARG2 (s33l / individual-person
                    :name (s33n3 / name :op1 "鸟羽" :op2 "美佐"))
                :ARG3 (s33d / 姊姊)))
        :mod (s33q / 其实)
        :aspect state)
    :temporal (s33t / 之后)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34r / exist-91
    :ARG1 (s34g / 游戏
        :mod (s34t / 此))
    :ARG2 (s34e / 结局
        :quant 2
        :unit (s34u / 个)
        :ARG1-of (s34i / identity-91
            :ARG2 (s34a / and
                :op1 (s34b / 结局
                    :topic (s34k / individual-person
                        :name (s34n / name :op1 "柯南")))
                :op2 (s34c / 结局
                    :topic (s34j / individual-person
                        :name (s34n2 / name :op1 "金田一"))))
            :mod (s34m / 分别)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35r / 知道-01
    :ARG0 (s35k / individual-person
        :name (s35n / name :op1 "柯南"))
    :ARG1 (s35i / identity-91
        :ARG1 (s35d / island
            :name (s35n2 / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
            :ARG1-of (s35s / 所谓-01
                :aspect state))
        :ARG2 (s35h / island
            :name (s35n3 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s35e / 结局
        :topic s35k)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36r / consecutive
    :op1 (s36f / 来到-01
        :ARG0 (s36t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s36h / island
            :name (s36n / name :op1 "日暮" :op2 "岛"))
        :reason (s36x / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s36p / 破案-01
        :ARG0 (s36a / and
            :op1 s36t
            :op2 (s36j / individual-person
                :name (s36n2 / name :op1 "金田一")))
        :manner (s36m / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37r / but-91
    :ARG1 (s37k / 杀掉-01
        :ARG0 (s37b / 炸弹)
        :ARG1 (s37m / individual-person
            :name (s37n / name :op1 "熊田" :op2 "巡警"))
        :mod (s37c / 却)
        :temporal (s37t / 说出-01
            :ARG0 s37m
            :ARG1 (s37h / 惨剧
                :temporal (s37q / 前
                    :op1 (s37u / temporal-quantity :quant 25 :unit (s37y / 年))))
            :aspect performance)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38r / 发现-01
    :ARG0 (s38t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s38b / 炸弹
        :quant (s38q / 大量))
    :place (s38k / 矿坑
        :place (s38d / 地下))
    :mod (s38a / 还)
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39r / and
    :op1 (s39h / 合作-01
        :ARG0 (s39p / 人 :quant 2)
        :ARG1 (s39f / 侦破-01
            :ARG0 s39p
            :ARG1 (s39c / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s39d / 发现-01
        :ARG0 s39p
        :ARG1 (s39i / identity-91
            :ARG1 (s39z / 真凶)
            :ARG2 (s39k / individual-person
                :name (s39n / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39j / identity-91
        :ARG1 (s39t / person :refer-person 3rd :refer-number singular)
        :ARG2 (s39l / individual-person
            :name (s39n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s39y / identity-91
                :ARG2 (s39g / 者
                    :ARG0-of (s39q / 掌权-01
                        :place (s39m / island
                            :name (s39n3 / name :op1 "夕闇岛"))
                        :aspect state)
                    :ARG1-of (s39b / have-degree-91
                        :ARG2 (s39o / 高)
                        :ARG3 (s39w / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40r / 击败-01
    :ARG0 (s40k / individual-person
        :name (s40n / name :op1 "柯南"))
    :ARG1 (s40l / individual-person
        :name (s40n2 / name :op1 "浅见" :op2 "京太郎"))
    :temporal (s40t / 之后)
    :mod (s40y / 亦)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41r / 知道-01
    :ARG0 (s41j / individual-person
        :name (s41n / name :op1 "金田一"))
    :ARG1 (s41i / identity-91
        :ARG1 (s41d / 岛屿
            :ARG1-of (s41s / 所在-01
                :ARG0 (s41t / person :refer-person 3rd :refer-number plural)
                :aspect state))
        :ARG2 (s41h / island
            :name (s41n2 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s41e / 结局
        :topic s41j)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42r / consecutive
    :op1 (s42f / 回到-01
        :ARG0 (s42t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s42d / island
            :name (s42n / name :op1 "夕闇岛"))
        :reason (s42x / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s42p / 破案-01
        :ARG0 (s42a / and
            :op1 s42t
            :op2 (s42k / individual-person
                :name (s42n2 / name :op1 "柯南")))
        :manner (s42m / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43r / but-91
    :ARG1 (s43k / 杀掉-01
        :ARG1 (s43m / individual-person
            :name (s43n / name :op1 "熊田" :op2 "巡警"))
        :mod (s43c / 却)
        :temporal (s43t / 说出-01
            :ARG0 s43m
            :ARG1 (s43h / 惨剧
                :temporal (s43q / 前
                    :op1 (s43u / temporal-quantity :quant 25 :unit (s43y / 年))))
            :aspect performance)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44r / 遇到-01
    :ARG0 (s44t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s44m / individual-person
        :name (s44n / name :op1 "鸟羽" :op2 "美悠"))
    :mod (s44a / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45r / and
    :op1 (s45h / 合作-01
        :ARG0 (s45p / 人 :quant 2)
        :ARG1 (s45f / 侦破-01
            :ARG0 s45p
            :ARG1 (s45c / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s45d / 发现-01
        :ARG0 s45p
        :ARG1 (s45i / identity-91
            :ARG1 (s45z / 真凶)
            :ARG2 (s45k / individual-person
                :name (s45n / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45j / identity-91
        :ARG1 (s45t / person :refer-person 3rd :refer-number singular)
        :ARG2 (s45l / individual-person
            :name (s45n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s45y / identity-91
                :ARG2 (s45g / 者
                    :ARG0-of (s45q / 掌权-01
                        :place (s45m / island
                            :name (s45n3 / name :op1 "夕闇岛"))
                        :aspect state)
                    :ARG1-of (s45b / have-degree-91
                        :ARG2 (s45o / 高)
                        :ARG3 (s45w / 最)))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46r / but-91
    :ARG1 (s46d / 带走-01
        :ARG0 (s46l / individual-person
            :name (s46n / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46m / individual-person
            :name (s46n2 / name :op1 "日冲" :op2 "龙一"))
        :mod (s46c / 却)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47r / 击败-01
    :ARG0 (s47j / individual-person
        :name (s47n / name :op1 "金田一"))
    :ARG1 (s47l / individual-person
        :name (s47n2 / name :op1 "日冲" :op2 "龙平"))
    :temporal (s47t / 最终)
    :mod (s47c / 成功)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48r / 知道-01
    :ARG0 (s48p / 人 :quant 2)
    :ARG1 (s48i / identity-91
        :ARG1 (s48h / 惨剧
            :temporal (s48q / 前
                :op1 (s48t / temporal-quantity :quant 25 :unit (s48u / 年))))
        :ARG2 (s48c / consecutive
            :op1 (s48f / 找到-01
                :ARG0 (s48d / island
                    :name (s48n / name :op1 "夕闇岛"))
                :ARG1 (s48g / 金矿)
                :aspect performance)
            :op2 (s48k / 杀掉-01
                :ARG0 (s48b / island
                    :name (s48n2 / name :op1 "日暮" :op2 "岛")
                    :ARG1-of (s48l / 领导-01
                        :ARG0 (s48m / individual-person
                            :name (s48n3 / name :op1 "日冲" :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48a / and
                    :op1 (s48z / 者
                        :ARG0-of (s48y / 掌权-01
                            :place s48d
                            :aspect state))
                    :op2 (s48x / 居民))
                :mod (s48w / 全部)
                :aspect performance)
            :op3 (s48v / 抢-04
                :ARG0 s48b
                :ARG2 s48g
                :aspect performance)
            :op4 (s48o / 改为-01
                :ARG0 s48b
                :ARG1 (s48e / 名称
                    :possessor (s48j / 岛屿))
                :ARG2 s48d
                :mod (s48s / 更)
                :aspect performance))
        :aspect state)
    :temporal (s48aa / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49r / and
    :op1 (s49i / identity-91
        :ARG1 (s49g / 人
            :ARG2-of (s49n / include-91
                :ARG1 (s49a / and
                    :op1 (s49l / individual-person
                        :name (s49n1 / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s49e / 等))))
        :ARG2 (s49z / 者
            :ARG0-of (s49y / 生还-01
                :place (s49d / island
                    :name (s49n2 / name :op1 "夕闇岛"))
                :aspect performance))
        :aspect state)
    :op2 (s49b / 报复-01
        :ARG0 s49g
        :ARG2 (s49q / 者
            :ARG0-of (s49w / 掌权-01
                :place (s49h / island
                    :name (s49n3 / name :op1 "日暮" :op2 "岛"))
                :aspect state)
            :example (s49c / and
                :op1 (s49m / individual-person
                    :name (s49n4 / name :op1 "日冲" :op2 "龙一"))
                :op2 (s49f / 等)))
        :manner (s49v / 方式
            :ARG1-of (s49u / identity-91
                :ARG2 (s49t / 重现-01
                    :ARG0 s49g
                    :ARG1 (s49k / 惨剧
                        :temporal (s49j / 前
                            :op1 (s49o / temporal-quantity :quant 25 :unit (s49p / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50r / have-cause-91
    :ARG1 (s50f / 发展-05
        :ARG0 (s50s / 主线
            :mod (s50g / 故事))
        :manner (s50m / 形式
            :mod (s50d / 单线))
        :aspect process)
    :ARG2 (s50j / 进行-04
        :ARG0 (s50t / 游戏
            :mod (s50y / 此))
        :manner (s50h / 形式
            :ARG1-of (s50i / identity-91
                :ARG2 (s50x / 小说
                    :mod (s50v / 视觉))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 51
# sentence level graph:
(s51r / 进行-04
    :ARG0 (s51g / 游戏
        :quant (s51q / 大部分))
    :manner (s51m / 形式
        :ARG1-of (s51i / identity-91
            :ARG2 (s51f / 侦查-01
                :aspect process)
            :aspect state))
    :mod (s51d / 都)
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52r / and
    :op1 (s52n / 需要-02
        :ARG0 (s52p / 玩家)
        :ARG2 (s52t / 触-01
            :ARG0 s52p
            :ARG1 (s52h / 荧幕)
            :manner (s52q / 轻)
            :purpose (s52s / 选择-01
                :ARG0 s52p
                :ARG1 (s52c / 指令)
                :aspect performance)
            :aspect performance)
        :topic (s52f / 侦查-01
            :aspect process)
        :aspect state)
    :op2 (s52i / identity-91
        :ARG1 s52c
        :ARG2 (s52a / and
            :op1 (s52d / 指令
                :purpose (s52e / 对话-01
                    :aspect process))
            :op2 (s52g / 指令
                :purpose (s52j / 移动-01
                    :aspect process))
            :op3 (s52k / 指令
                :purpose (s52l / 调查-01
                    :aspect process))
            :op4 (s52m / 指令
                :purpose (s52o / 检查-01
                    :ARG1 (s52u / 词
                        :mod (s52v / 关键))
                    :aspect process))
            :op5 (s52w / 指令
                :mod (s52x / 特别)))
        :mod (s52y / 分别)
        :aspect state))

# ::snt 53
# sentence level graph:
(s53r / and
    :op1 (s53l / 让-02
        :ARG0 (s53z / 指令
            :purpose (s53d / 对话-01
                :aspect process))
        :ARG1 (s53p / 玩家)
        :ARG2 (s53g / 沟通-01
            :ARG0 s53p
            :ARG1 (s53j / 角色
                :mod (s53b / 不同))
            :aspect performance)
        :aspect state)
    :op2 (s53h / 获取-01
        :ARG0 s53p
        :ARG1 (s53o / or
            :op1 (s53x / 信息
                :mod (s53q / 一定))
            :op2 (s53y / 意见))
        :aspect performance))

# ::snt 54
# sentence level graph:
(s54r / 让-02
    :ARG0 (s54z / 指令
        :purpose (s54d / 移动-01
            :aspect process))
    :ARG1 (s54p / 玩家)
    :ARG2 (s54m / 移动-01
        :ARG0 s54p
        :goal (s54g / 地点
            :mod (s54b / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55r / 让-02
    :ARG0 (s55z / 指令
        :purpose (s55d / 调查-01
            :aspect process))
    :ARG1 (s55p / 玩家)
    :ARG2 (s55m / 调查-01
        :ARG0 s55p
        :ARG1 (s55s / 事物
            :ARG0-of (s55k / 可疑-01
                :aspect state)
            :place (s55g / 所在地
                :possessor (s55t / thing :refer-person 3rd :refer-number singular)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56r / 让-02
    :ARG0 (s56z / 指令
        :purpose (s56d / 检查-01
            :ARG1 (s56w / 词
                :mod (s56v / 关键))
            :aspect process))
    :ARG1 (s56p / 玩家)
    :ARG2 (s56m / 检查-01
        :ARG0 s56p
        :ARG1 (s56k / 词
            :mod (s56l / 关键)
            :ARG1-of (s56g / 得-01
                :ARG0 s56p
                :aspect performance)
            :ARG1-of (s56i / identity-91
                :ARG2 (s56a / and
                    :op1 (s56b / 证据)
                    :op2 (s56c / 证言)
                    :op3 (s56e / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57r / identity-91
    :ARG1 (s57z / 指令
        :mod (s57y / 特别))
    :ARG2 (s57o / or
        :op1 (s57q / 启动-01
            :ARG1 (s57d / 对决-00
                :ARG0 (s57a / and
                    :op1 (s57j / 主角)
                    :op2 (s57k / 真凶))
                :aspect performance)
            :aspect performance)
        :op2 (s57u / 使用-01
            :ARG1 (s57b / 徽章
                :mod (s57m / 通信))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58r / and
    :op1 (s58u / 使用-01
        :ARG0 (s58g / 游戏
            :mod (s58t / 此))
        :ARG1 (s58s / 系统
            :part (s58w / 词
                :mod (s58v / 关键)))
        :aspect state)
    :op2 (s58l / 让-02
        :ARG0 s58g
        :ARG1 (s58p / 玩家)
        :ARG2 (s58m / 结合-02
            :ARG0 s58p
            :ARG1 (s58k / 词
                :mod (s58x / 关键)
                :mod (s58y / 相关))
            :purpose (s58d / 得出-01
                :ARG0 s58p
                :ARG1 (s58n / 词
                    :quant 1
                    :unit (s58q / 个)
                    :mod (s58o / 新)
                    :mod (s58z / 关键))
                :aspect performance)
            :aspect performance)
        :mod (s58a / 还)
        :ARG1-of (s58b / subtract-91
            :ARG2 (s58c / 让-02
                :ARG0 s58g
                :ARG1 s58p
                :ARG2 (s58e / 检查-01
                    :ARG0 s58p
                    :ARG1 (s58f / 词
                        :mod (s58h / 关键)
                        :ARG1-of (s58i / 得-01
                            :ARG0 s58p
                            :aspect performance))
                    :aspect performance)
                :aspect state)
            :aspect state)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59r / 包含-01
    :ARG0 (s59g / 游戏
        :mod (s59t / 此))
    :ARG1 (s59d / 调查-01
        :mod (s59a / 特殊)
        :quant 3
        :unit (s59u / 种)
        :ARG1-of (s59i / identity-91
            :ARG2 (s59c / and
                :op1 (s59e / 调查-01
                    :instrument (s59h / 俯视图))
                :op2 (s59f / 调查-01
                    :mod (s59j / 3D))
                :op3 (s59k / 调查-01
                    :mod (s59l / 笔记)))
            :mod (s59m / 分别)
            :aspect state))
    :mod (s59n / 还)
    :ARG1-of (s59o / subtract-91
        :ARG2 (s59p / thing :refer-person 3rd :refer-number singular)
        :aspect state)
    :aspect state)

# ::snt 60
# sentence level graph:
(s60r / identity-91
    :ARG1 (s60a / 调查-01
        :instrument (s60b / 俯视图))
    :ARG2 (s60c / 利用-01
        :ARG1 (s60d / 俯视图)
        :purpose (s60e / 调查-01
            :ARG1 (s60f / 所在地
                :possessor (s60g / 人和物
                    :mod (s60h / 不同)))
            :temporal (s60i / 发生-01
                :ARG1 (s60j / 凶案)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61r / identity-91
    :ARG1 (s61a / 调查-01
        :mod (s61b / 3D))
    :ARG2 (s61c / have-reason-91
        :ARG1 (s61d / 让-02
            :ARG1 (s61p / 玩家)
            :ARG2 (s61e / 检查-01
                :ARG0 s61p
                :ARG1 (s61f / 部分
                    :mod (s61g / 每个)
                    :part (s61h / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61i / 显示-01
            :ARG1 (s61j / 证物)
            :manner (s61k / 形式
                :mod (s61l / 立体))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 62
# sentence level graph:
(s62r / identity-91
    :ARG1 (s62a / 调查-01
        :mod (s62b / 笔记))
    :ARG2 (s62c / and
        :op1 (s62d / 检查-01
            :ARG1 (s62e / 物品)
            :aspect performance)
        :op2 (s62f / 填写-01
            :ARG1 (s62g / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63r / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63j / 阶段
        :temporal-of (s63k / 解决-01
            :aspect process))
    :temporal (s63t / 后
        :op1 (s63u / 使用-01
            :ARG0 (s63p / 玩家)
            :ARG1 (s63z / 指令
                :mod (s63y / 特别))
            :aspect performance))
    :mod (s63m / 就)
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64r / 分为-01
    :ARG1 (s64a / 阶段
        :temporal-of (s64b / 解决-01
            :aspect process))
    :ARG2 (s64c / 部分
        :quant 2
        :ARG1-of (s64d / identity-91
            :ARG2 (s64e / and
                :op1 (s64f / 组织-02
                    :ARG1 (s64g / 概念图)
                    :aspect process)
                :op2 (s64h / 对峙-01
                    :ARG0 (s64i / 玩家)
                    :companion (s64j / 犯人)
                    :aspect process))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65r / 需要-02
    :ARG0 (s65p / 玩家)
    :ARG2 (s65f / 放置-01
        :ARG0 s65p
        :ARG1 (s65k / 词
            :mod (s65l / 关键)
            :mod (s65m / 不同))
        :ARG2 (s65w / 位置
            :mod (s65x / 不同)
            :part (s65g / 概念图))
        :aspect performance)
    :topic (s65t / 组织-02
        :ARG1 (s65h / 概念图)
        :aspect process)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66r / 需要-02
    :ARG0 (s66p / 玩家)
    :ARG2 (s66f / 出示-01
        :ARG0 s66p
        :ARG1 (s66z / 证物
            :mod (s66y / 不同))
        :purpose (s66g / 反驳-01
            :ARG0 s66p
            :ARG1 (s66h / 自辩
                :possessor (s66j / 犯人))
            :aspect performance)
        :aspect performance)
    :topic (s66t / 对峙-01
        :ARG0 s66p
        :companion (s66k / 犯人)
        :aspect process)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67r / 扣减-00
    :ARG1 (s67s / 生命条
        :possessor (s67p / 玩家))
    :temporal (s67d / 出示-01
        :ARG0 s67p
        :ARG1 (s67w / 词
            :mod (s67v / 关键)
            :mod (s67y / 错误))
        :aspect performance)
    :mod (s67m / 就)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68r / have-condition-91
    :ARG1 (s68a / 结束-01
        :ARG1 (s68g / 游戏)
        :aspect performance)
    :ARG2 (s68b / 下跌-02
        :ARG0 (s68c / 生命条)
        :ARG1 (s68d / energy-quantity :quant 0)
        :aspect performance)
    :aspect state)

# ::snt 69
# sentence level graph:
(s69r / 附设-01
    :ARG0 (s69g / 游戏
        :mod (s69t / 此))
    :ARG1 (s69x / 游戏
        :mod (s69y / 小)
        :quant (s69q / 不少)
        :ARG0-of (s69i / 包括-01
            :ARG1 (s69a / and
                :op1 (s69b / 游戏
                    :topic (s69c / 足球))
                :op2 (s69d / 游戏
                    :topic (s69e / 滑板))
                :op3 (s69f / 游戏
                    :topic (s69h / 拆除-01
                        :ARG1 (s69j / 炸弹
                            :mod (s69k / 定时))
                        :aspect process))
                :op4 (s69l / 游戏
                    :topic (s69m / 解除-01
                        :ARG1 (s69n / 锁)
                        :aspect process)))
            :aspect state))
    :mod (s69o / 亦)
    :aspect state)

# ::snt 70
# sentence level graph:
(s70r / identity-91
    :ARG1 (s70a / 游戏
        :topic (s70b / 足球))
    :ARG2 (s70c / 控制-01
        :ARG1 (s70d / individual-person
            :name (s70n / name :op1 "柯南")
            :ARG0-of (s70e / 踢-01
                :ARG1 (s70f / 足球)
                :goal (s70g / 上
                    :op1 (s70h / 标靶))
                :purpose (s70i / 得分-00
                    :ARG0 s70d
                    :aspect performance)
                :aspect performance))
        :temporal (s70j / 内
            :op1 (s70k / 时间
                :mod (s70l / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71r / identity-91
    :ARG1 (s71a / 游戏
        :topic (s71b / 滑板))
    :ARG2 (s71c / 控制-01
        :ARG1 (s71d / individual-person
            :name (s71n / name :op1 "柯南")
            :ARG0-of (s71e / 避过-01
                :ARG1 (s71f / 障碍物)
                :aspect performance)
            :ARG0-of (s71g / 到达-01
                :ARG1 (s71h / 终点)
                :temporal (s71i / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72r / identity-91
    :ARG1 (s72a / 游戏
        :topic (s72b / 拆除-01
            :ARG1 (s72c / 炸弹
                :mod (s72d / 定时))
            :aspect process))
    :ARG2 (s72e / 拆除-01
        :ARG1 (s72f / 炸弹)
        :temporal (s72g / 内
            :op1 (s72h / 时间
                :mod (s72i / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73r / identity-91
    :ARG1 (s73a / 游戏
        :topic (s73b / 解除-01
            :ARG1 (s73c / 锁)
            :aspect process))
    :ARG2 (s73d / 重组-01
        :ARG1 (s73e / 轨道)
        :cause-of (s73f / consecutive
            :op1 (s73g / 通过-02
                :ARG0 (s73h / 球)
                :ARG1 (s73i / 轨道)
                :aspect performance)
            :op2 (s73j / 到达-01
                :ARG0 s73h
                :ARG1 (s73k / 终点)
                :aspect performance))
        :purpose (s73l / 解除-01
            :ARG1 (s73m / 锁)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74r / and
    :op1 (s74a / 宣布-01
        :ARG0 (s74c / company
            :name (s74n / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74i / identity-91
            :ARG1 (s74g / 游戏
                :mod (s74t / 此)
                :ARG1-of (s74v / have-value-91
                    :ARG2 (s74w / monetary-quantity
                        :quant 5040
                        :unit (s74z / 円)
                        :mod (s74k / 含税))))
            :ARG2 (s74h / 游戏
                :quant 1
                :unit (s74u / 个)
                :topic (s74x / 冒险)
                :topic (s74y / 解谜)
                :medium (s74m / product
                    :name (s74n2 / name :op1 "任天堂" :op2 "DS")))
            :aspect state)
        :place (s74p / 招待会
            :mod (s74q / 游戏)
            :mod (s74r2 / 新闻))
        :temporal (s74d / date-entity :year 2008 :month 11 :day 28)
        :aspect performance)
    :op2 (s74b / 表示-01
        :ARG0 s74c
        :ARG1 (s74e / 发布-01
            :ARG1 s74g
            :temporal (s74f / date-entity :year 2009 :month 2 :day 5)
            :aspect performance)
        :aspect performance))

# ::snt 75
# sentence level graph:
(s75r / identity-91
    :ARG1 (s75g / 游戏
        :mod (s75t / 此))
    :ARG2 (s75h / 游戏
        :place-of (s75c / 合作-01
            :ARG0 (s75a / and
                :op1 (s75k / individual-person
                    :name (s75n / name :op1 "江户川" :op2 "柯南"))
                :op2 (s75j / individual-person
                    :name (s75n2 / name :op1 "金田一一"))
                :ARG1-of (s75i / identity-91
                    :ARG2 (s75d / 侦探
                        :quant 2
                        :mod (s75f / 名)
                        :place (s75l / 界
                            :mod (s75m / 漫画
                                :mod (s75o / 推理))))
                    :aspect state))
            :manner (s75q / 携手)
            :place (s75p / 游戏
                :medium (s75x / product
                    :name (s75n3 / name :op1 "NDS")))
            :ord (s75y / ordinal-entity :value 1)
            :aspect performance))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76r / identity-91
    :ARG1 (s76g / 游戏
        :mod (s76t / 此))
    :ARG2 (s76h / 游戏
        :ARG0-of (s76k / 纪念-01
            :ARG1 (s76c / 创刊-01
                :ARG0 (s76a / and
                    :op1 (s76m / magazine
                        :name (s76n / name :op1 "周刊" :op2 "少年" :op3 "Sunday"))
                    :op2 (s76o / magazine
                        :name (s76n2 / name :op1 "周刊" :op2 "少年" :op3 "Magazine")))
                :duration (s76q / temporal-quantity :quant 50 :unit (s76u / 周年))
                :aspect performance)
            :aspect performance))
    :mod (s76y / 亦)
    :aspect state)

# ::snt 77
# sentence level graph:
(s77r / 不错-01
    :ARG0 (s77s / 销量
        :mod (s77g / 游戏
            :mod (s77t / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78r / and
    :op1 (s78s / 售出-01
        :ARG1 (s78g / 游戏
            :quant 24470
            :unit (s78u / 套))
        :mod (s78c / 共)
        :temporal (s78w / 星期
            :quant 1
            :unit (s78x / 个)
            :duration-of (s78h / 后
                :op1 (s78f / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i / identity-91
        :ARG1 (s78a / 游戏
            :mod (s78t / 此))
        :ARG2 (s78j / 游戏
            :mod (s78m / 销量
                :ARG1-of (s78d / have-degree-91
                    :ARG2 (s78e / 高)
                    :ARG3 (s78o / ordinal-entity :value 6)))
            :temporal (s78k / 星期
                :mod (s78l / 那个)))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79r / and
    :op1 (s79d / 下降-02
        :ARG0 (s79s / 销量
            :possessor (s79t / thing :refer-person 3rd :refer-number singular))
        :ARG1 (s79g / 游戏
            :quant 13753
            :unit (s79u / 套))
        :temporal (s79w / 星期
            :quant 1
            :unit (s79x / 个)
            :ARG1-of (s79j / 接着-01
                :aspect state))
        :aspect performance)
    :op2 (s79p / 排行-01
        :ARG0 s79s
        :ARG1 (s79o / ordinal-entity :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80r / and
    :op1 (s80s / 售出-01
        :ARG1 (s80g / 游戏
            :quant 19973
            :unit (s80u / 套))
        :mod (s80c / 共)
        :temporal (s80w / 星期
            :ord (s80o / ordinal-entity :value 2)
            :temporal (s80d / date-entity :year 2009 :month 2))
        :aspect performance)
    :op2 (s80i / identity-91
        :ARG1 (s80a / 游戏
            :mod (s80t / 此))
        :ARG2 (s80j / 游戏
            :mod (s80m / 销量
                :ARG1-of (s80e / have-degree-91
                    :ARG2 (s80f / 高)
                    :ARG3 (s80h / ordinal-entity :value 6)))
            :temporal (s80k / 星期
                :mod (s80l / 那个)))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81r / 售出-01
    :ARG1 (s81g / 游戏
        :quant 73929
        :unit (s81u / 套))
    :place (s81j / country
        :name (s81n / name :op1 "日本"))
    :mod (s81y / 已)
    :temporal (s81t / 截至
        :op1 (s81d / date-entity :year 2009 :month 12 :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82r / 售出-01
    :ARG1 (s82a / 逾-01
        :ARG1 (s82g / 游戏
            :quant 80000
            :unit (s82u / 套)))
    :place (s82j / country
        :name (s82n / name :op1 "日本"))
    :mod (s82y / 已)
    :temporal (s82t / 截至
        :op1 (s82d / date-entity :year 2013 :month 7 :day 6))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1p)
               (s1p :before s1d)
               (present-reference :overlap s2r)
               (document-creation-time :before s3r)
               (s3r :after s3w)
               (s3r :after s4a)
               (s4a :after s4d)
               (s4d :after s5k)
               (s5x :overlap s5k)
               (s5k :after s6r)
               (s6r :overlap s6v)
               (s6r :after s7f)
               (document-creation-time :before s8r)
               (s7f :after s9f)
               (s9f :after s10r)
               (s10r :after s11k)
               (s11k :after s11s)
               (s11s :after s12r)
               (s12r :after s13d)
               (s13d :after s14r)
               (s14p :overlap s14r)
               (s14r :after s15r)
               (s15r :after s16r)
               (s16r :after s17r)
               (s17c :overlap s17r)
               (s17r :after s18f)
               (s18f :overlap s18x)
               (s18f :after s19r)
               (s19r :after s20f)
               (s20f :after s20v)
               (s20v :after s21f)
               (s21f :after s21d)
               (s21f :after s22f)
               (s22f :after s22t)
               (s22t :after s23r)
               (s23r :after s23c)
               (s23r :after s24r)
               (s24r :after s25f)
               (s25f :after s26r)
               (s26r :after s26t)
               (s26t :after s27r)
               (s27r :before s27f)
               (s27r :after s28f)
               (s28f :after s28j)
               (s28j :after s29f)
               (s29f :overlap s29s)
               (s29f :after s30r)
               (s30r :after s31r)
               (s31r :after s32f)
               (s32f :after s32s)
               (s32s :after s33r)
               (present-reference :overlap s34r)
               (document-creation-time :before s35r)
               (s35r :after s36f)
               (s36f :after s36p)
               (s36p :after s37k)
               (s37k :after s38r)
               (s37t :before s37k)
               (s38r :after s39d)
               (s39d :overlap s39h)
               (s39d :after s40r)
               (document-creation-time :before s41r)
               (s41r :after s42f)
               (s42f :after s42p)
               (s42p :after s43k)
               (s43t :before s43k)
               (s43k :after s44r)
               (s44r :after s45d)
               (s45d :overlap s45h)
               (s45d :after s46d)
               (s46d :after s47r)
               (document-creation-time :before s48r)
               (s48f :after s48k)
               (s48k :after s48v)
               (s48v :after s48o)
               (document-creation-time :before s49r)
               (document-creation-time :before s6f)
               (document-creation-time :before s9q)
               (document-creation-time :before s18q)
               (document-creation-time :before s23f)
               (document-creation-time :before s37q)
               (document-creation-time :before s43q)
               (document-creation-time :before s48q)
               (document-creation-time :before s49j)
               (present-reference :overlap s50r)
               (present-reference :overlap s51r)
               (present-reference :overlap s52n)
               (present-reference :overlap s53l)
               (present-reference :overlap s54r)
               (present-reference :overlap s55r)
               (present-reference :overlap s56r)
               (present-reference :overlap s57r)
               (present-reference :overlap s58u)
               (present-reference :overlap s59r)
               (present-reference :overlap s60r)
               (present-reference :overlap s61r)
               (present-reference :overlap s62r)
               (present-reference :overlap s63r)
               (s63r :after s63u)
               (present-reference :overlap s64r)
               (present-reference :overlap s65r)
               (present-reference :overlap s66r)
               (present-reference :overlap s67r)
               (s67r :after s67d)
               (present-reference :overlap s68r)
               (present-reference :overlap s69r)
               (present-reference :overlap s70r)
               (present-reference :overlap s71r)
               (present-reference :overlap s72r)
               (present-reference :overlap s73r)
               (s73d :after s73g)
               (s73g :after s73j)
               (document-creation-time :before s74d)
               (s74d :overlap s74a)
               (document-creation-time :before s74f)
               (s74f :overlap s74e)
               (s74a :before s74b)
               (present-reference :overlap s75r)
               (present-reference :overlap s76r)
               (present-reference :overlap s77r)
               (document-creation-time :before s78s)
               (s78s :after s78f)
               (s78s :overlap s78w)
               (document-creation-time :before s79d)
               (s78s :after s79d)
               (document-creation-time :before s80d)
               (s80d :overlap s80s)
               (document-creation-time :before s81d)
               (s81d :overlap s81r)
               (document-creation-time :before s82d)
               (s82d :overlap s82r))
    :modal ((root :modal author)
            (author :full-affirmative s1r)
            (author :full-affirmative s1d)
            (author :full-affirmative s1p)
            (author :full-affirmative s2r)
            (author :full-affirmative s2m)
            (author :full-affirmative s3r)
            (author :full-affirmative s3q)
            (author :full-affirmative s3v)
            (author :full-affirmative s3w)
            (author :full-affirmative s3x)
            (author :full-affirmative s3y)
            (author :full-affirmative s4a)
            (author :full-affirmative s4t)
            (s4t :full-affirmative s4d)
            (s4d :unspecified s4h)
            (s4h :unspecified s4x)
            (author :full-affirmative s4v)
            (author :full-affirmative s4i)
            (author :full-affirmative s5k)
            (author :full-affirmative s5x)
            (author :full-affirmative s6r)
            (author :full-affirmative s6o)
            (author :full-affirmative s6b)
            (author :full-affirmative s6d)
            (author :full-affirmative s6y)
            (author :full-affirmative s6z)
            (author :full-affirmative s6v)
            (author :full-affirmative s7f)
            (author :full-affirmative s7a)
            (author :full-affirmative s7m)
            (author :full-affirmative s7i)
            (author :full-affirmative s8r)
            (author :full-affirmative s8y)
            (author :full-affirmative s8l)
            (author :full-affirmative s9f)
            (author :full-affirmative s9h)
            (author :full-affirmative s9l)
            (author :full-affirmative s9o)
            (author :full-affirmative s9v)
            (author :full-affirmative s10r)
            (author :full-affirmative s10c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11s)
            (author :full-affirmative s11i)
            (author :full-affirmative s11y)
            (author :full-affirmative s11h)
            (author :full-affirmative s12r)
            (author :full-affirmative s12i)
            (author :full-affirmative s12s)
            (author :full-affirmative s12y)
            (author :full-affirmative s12d)
            (author :full-affirmative s13d)
            (author :full-affirmative s13i)
            (author :full-affirmative s14r)
            (author :full-affirmative s14s)
            (author :full-affirmative s14m)
            (author :full-affirmative s14p)
            (author :full-affirmative s15r)
            (author :full-affirmative s16r)
            (author :full-affirmative s16f)
            (author :full-affirmative s16z)
            (author :full-affirmative s17r)
            (author :full-affirmative s17c)
            (author :full-affirmative s17f)
            (author :full-affirmative s18f)
            (author :full-affirmative s18x)
            (author :full-affirmative s18i)
            (author :full-affirmative s18d)
            (author :full-affirmative s18y)
            (author :full-affirmative s19r)
            (author :full-affirmative s19x)
            (author :full-affirmative s19a)
            (author :full-affirmative s19i)
            (author :full-affirmative s19d)
            (author :full-affirmative s20f)
            (author :full-affirmative s20i)
            (author :full-affirmative s20d)
            (author :full-affirmative s20y)
            (author :full-affirmative s20q)
            (author :full-affirmative s20v)
            (author :full-affirmative s20a)
            (author :full-affirmative s21f)
            (author :full-affirmative s21m)
            (author :full-affirmative s21y)
            (author :full-affirmative s21k)
            (author :full-affirmative s21o)
            (author :full-affirmative s21d)
            (author :full-affirmative s21b)
            (author :full-affirmative s21s)
            (author :full-affirmative s21a)
            (author :full-affirmative s21w)
            (author :full-affirmative s21v)
            (author :full-affirmative s21r2)
            (author :full-affirmative s21ab)
            (author :full-affirmative s21ae)
            (author :full-affirmative s22f)
            (author :full-affirmative s22i)
            (author :full-affirmative s22m)
            (author :full-affirmative s22t)
            (author :full-affirmative s23r)
            (author :full-affirmative s23j)
            (author :full-affirmative s23q)
            (author :full-affirmative s23c)
            (author :full-affirmative s24r)
            (author :full-affirmative s24i)
            (author :full-affirmative s24q)
            (author :full-affirmative s24y)
            (author :full-affirmative s24w)
            (author :full-affirmative s25f)
            (author :full-affirmative s25i)
            (author :full-affirmative s25j)
            (author :full-affirmative s25s)
            (author :full-affirmative s25y)
            (author :full-affirmative s25a)
            (author :full-affirmative s26r)
            (author :full-affirmative s26t)
            (author :full-affirmative s27r)
            (author :full-affirmative s27f)
            (author :full-affirmative s28f)
            (author :full-affirmative s28j)
            (author :full-affirmative s29f)
            (author :full-affirmative s29s)
            (author :full-affirmative s29d)
            (author :full-affirmative s29w)
            (author :full-affirmative s30r)
            (author :full-affirmative s31r)
            (author :full-affirmative s31i)
            (author :full-affirmative s32f)
            (author :full-affirmative s32s)
            (author :full-affirmative s33r)
            (author :full-affirmative s33i)
            (author :full-affirmative s34r)
            (author :full-affirmative s34i)
            (author :full-affirmative s35r)
            (author :full-affirmative s35i)
            (author :full-affirmative s35s)
            (author :full-affirmative s36f)
            (author :full-affirmative s36p)
            (author :full-affirmative s37k)
            (author :full-affirmative s37t)
            (author :full-affirmative s38r)
            (author :full-affirmative s39h)
            (author :full-affirmative s39f)
            (author :full-affirmative s39d)
            (author :full-affirmative s39i)
            (author :full-affirmative s39j)
            (author :full-affirmative s39y)
            (author :full-affirmative s39q)
            (author :full-affirmative s40r)
            (author :full-affirmative s41r)
            (author :full-affirmative s41i)
            (author :full-affirmative s41s)
            (author :full-affirmative s42f)
            (author :full-affirmative s42p)
            (author :full-affirmative s43k)
            (author :full-affirmative s43t)
            (author :full-affirmative s44r)
            (author :full-affirmative s45h)
            (author :full-affirmative s45f)
            (author :full-affirmative s45d)
            (author :full-affirmative s45i)
            (author :full-affirmative s45j)
            (author :full-affirmative s45y)
            (author :full-affirmative s45q)
            (author :full-affirmative s46d)
            (author :full-affirmative s47r)
            (author :full-affirmative s48r)
            (author :full-affirmative s48i)
            (author :full-affirmative s48f)
            (author :full-affirmative s48k)
            (author :full-affirmative s48v)
            (author :full-affirmative s48o)
            (author :full-affirmative s48l)
            (author :full-affirmative s48y)
            (author :full-affirmative s49i)
            (author :full-affirmative s49y)
            (author :full-affirmative s49b)
            (author :full-affirmative s49w)
            (author :full-affirmative s49u)
            (author :full-affirmative s49t)
            (author :full-affirmative s50r)
            (author :full-affirmative s50f)
            (author :full-affirmative s50j)
            (author :full-affirmative s50i)
            (author :full-affirmative s51r)
            (author :full-affirmative s51i)
            (author :full-affirmative s51f)
            (author :full-affirmative s52n)
            (s52n :unspecified s52t)
            (s52t :unspecified s52s)
            (author :full-affirmative s52i)
            (author :full-affirmative s52f)
            (author :full-affirmative s52e)
            (author :full-affirmative s52j)
            (author :full-affirmative s52l)
            (author :full-affirmative s52o)
            (author :neutral-affirmative s53l)
            (s53l :unspecified s53g)
            (author :neutral-affirmative s53h)
            (author :full-affirmative s53d)
            (author :neutral-affirmative s54r)
            (s54r :unspecified s54m)
            (author :full-affirmative s54d)
            (author :neutral-affirmative s55r)
            (s55r :unspecified s55m)
            (author :full-affirmative s55d)
            (author :full-affirmative s55k)
            (author :neutral-affirmative s56r)
            (s56r :unspecified s56m)
            (author :full-affirmative s56d)
            (author :full-affirmative s56g)
            (author :full-affirmative s56i)
            (author :full-affirmative s57r)
            (author :full-affirmative s57q)
            (author :full-affirmative s57d)
            (author :full-affirmative s57u)
            (author :full-affirmative s58u)
            (author :neutral-affirmative s58l)
            (s58l :unspecified s58m)
            (s58m :unspecified s58d)
            (author :neutral-affirmative s58c)
            (s58c :unspecified s58e)
            (author :full-affirmative s58b)
            (author :full-affirmative s58i)
            (author :full-affirmative s59r)
            (author :full-affirmative s59i)
            (author :full-affirmative s59o)
            (author :full-affirmative s60r)
            (author :full-affirmative s60c)
            (author :full-affirmative s60e)
            (author :full-affirmative s60i)
            (author :full-affirmative s61r)
            (author :full-affirmative s61c)
            (author :full-affirmative s61d)
            (s61d :unspecified s61e)
            (author :full-affirmative s61i)
            (author :full-affirmative s62r)
            (author :full-affirmative s62d)
            (author :full-affirmative s62f)
            (author :full-affirmative s63r)
            (author :full-affirmative s63u)
            (author :full-affirmative s63k)
            (author :full-affirmative s64r)
            (author :full-affirmative s64d)
            (author :full-affirmative s64b)
            (author :full-affirmative s64f)
            (author :full-affirmative s64h)
            (author :full-affirmative s65r)
            (s65r :unspecified s65f)
            (author :full-affirmative s65t)
            (author :full-affirmative s66r)
            (s66r :unspecified s66f)
            (s66f :unspecified s66g)
            (author :full-affirmative s66t)
            (author :full-affirmative s67r)
            (author :full-affirmative s67d)
            (author :full-affirmative s68a)
            (author :full-affirmative s68b)
            (author :full-affirmative s69r)
            (author :full-affirmative s69i)
            (author :full-affirmative s69h)
            (author :full-affirmative s69m)
            (author :full-affirmative s70r)
            (author :full-affirmative s70c)
            (author :full-affirmative s70e)
            (author :full-affirmative s70i)
            (author :full-affirmative s71r)
            (author :full-affirmative s71c)
            (author :full-affirmative s71e)
            (author :full-affirmative s71g)
            (author :full-affirmative s72r)
            (author :full-affirmative s72b)
            (author :full-affirmative s72e)
            (author :full-affirmative s73r)
            (author :full-affirmative s73d)
            (author :neutral-affirmative s73g)
            (author :full-affirmative s73j)
            (author :full-affirmative s73l)
            (author :full-affirmative s74a)
            (author :full-affirmative s74i)
            (author :full-affirmative s74b)
            (author :full-affirmative s74e)
            (author :full-affirmative s75r)
            (author :full-affirmative s75c)
            (author :full-affirmative s75i)
            (author :full-affirmative s76r)
            (author :full-affirmative s76k)
            (author :full-affirmative s76c)
            (author :full-affirmative s77r)
            (author :full-affirmative s78s)
            (author :full-affirmative s78i)
            (author :full-affirmative s78f)
            (author :full-affirmative s79d)
            (author :full-affirmative s79p)
            (author :full-affirmative s79j)
            (author :full-affirmative s80s)
            (author :full-affirmative s80i)
            (author :full-affirmative s81r)
            (author :full-affirmative s82r))
    :coref ((s1g :same-entity s2g)
            (s2g :same-entity s34g)
            (s34g :same-entity s50t)
            (s50t :same-entity s51g)
            (s51g :same-entity s58g)
            (s58g :same-entity s59g)
            (s59g :same-entity s63g)
            (s63g :same-entity s68g)
            (s68g :same-entity s69g)
            (s69g :same-entity s74g)
            (s74g :same-entity s75g)
            (s75g :same-entity s76g)
            (s76g :same-entity s77g)
            (s77g :same-entity s78a)
            (s78a :same-entity s80a)
            (s2k :same-entity s3k)
            (s3k :same-entity s7k)
            (s7k :same-entity s10k)
            (s10k :same-entity s14k)
            (s14k :same-entity s16k)
            (s16k :same-entity s18k)
            (s18k :same-entity s19k)
            (s19k :same-entity s20k)
            (s20k :same-entity s23k)
            (s23k :same-entity s34k)
            (s34k :same-entity s35k)
            (s35k :same-entity s40k)
            (s40k :same-entity s42k)
            (s42k :same-entity s75k)
            (s2j :same-entity s4j)
            (s4j :same-entity s5j)
            (s5j :same-entity s6j)
            (s6j :same-entity s8j)
            (s8j :same-entity s9j)
            (s9j :same-entity s12j)
            (s12j :same-entity s14j)
            (s14j :same-entity s21j)
            (s21j :same-entity s22j)
            (s22j :same-entity s27j)
            (s27j :same-entity s28m)
            (s28m :same-entity s29j)
            (s29j :same-entity s31j)
            (s31j :same-entity s32j)
            (s32j :same-entity s34j)
            (s34j :same-entity s36j)
            (s36j :same-entity s41j)
            (s3d :same-entity s8d)
            (s8d :same-entity s14d)
            (s14d :same-entity s23d)
            (s23d :same-entity s39m)
            (s39m :same-entity s42d)
            (s42d :same-entity s48d)
            (s48d :same-entity s49d)
            (s35h :same-entity s36h)
            (s36h :same-entity s41h)
            (s41h :same-entity s48b)
            (s48b :same-entity s49h)
            (s6i :same-entity s9e)
            (s9e :same-entity s35d)
            (s13l :same-entity s27l)
            (s27l :same-entity s29l)
            (s29l :same-entity s31l)
            (s31l :same-entity s32l)
            (s32l :same-entity s46l)
            (s46l :same-entity s47l)
            (s47l :same-entity s49l)
            (s39l :same-entity s45l)
            (s45l :same-entity s46m)
            (s46m :same-entity s48m)
            (s48m :same-entity s49m)
            (s5m :same-entity s8m)
            (s8m :same-entity s12l)
            (s12l :same-entity s33l)
            (s12m :same-entity s13m)
            (s13m :same-entity s32k)
            (s32k :same-entity s33k)
            (s25q :same-entity s26k)
            (s26k :same-entity s40l)
            (s37m :same-entity s43m)
            (s6k :same-entity s7j)
            (s7j :same-entity s11e)
            (s11e :same-entity s21l)
            (s24l :same-entity s25l)
            (s25l :same-entity s26l)
            (s26l :same-entity s30l)
            (s24o :same-entity s26m)
            (s6c :same-event s18c)
            (s18c :same-event s23h)
            (s23h :same-event s37h)
            (s37h :same-event s43h)
            (s43h :same-event s48h)
            (s48h :same-event s49k)
            (s4t :same-entity s6t)
            (s6t :same-entity s10t)
            (s10t :same-entity s30t)
            (s30t :same-entity s36t)
            (s36t :same-entity s38t)
            (s33m :same-entity s44m)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1g / game
            :name (s1n / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》"))
        :ARG2 (s1y / 游戏
            :quant 1
            :unit (s1u / 款)
            :ARG1-of (s1d / 开发-01
                :ARG0 (s1c / company
                    :name (s1n2 / name :op1 "南梦宫" :op2 "万代"))
                :aspect performance)
            :medium (s1p / product
                :name (s1n3 / name :op1 "任天堂" :op2 "DS")))
        :aspect state)
    :op2 (s1f / 发布-01
        :ARG1 s1g
        :temporal (s1t / date-entity :year 2009 :month 2 :day 5)
        :place (s1j / country
            :name (s1n4 / name :op1 "日本"))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2z / 作为-02
    :ARG0 (s2a / and
        :op1 (s2k / individual-person
            :name (s2n1 / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2j / individual-person
            :name (s2n2 / name :op1 "金田一一")))
    :ARG1 (s2r / 主角)
    :ARG2 (s2c / 章节
        :mod (s2m / 每个)
        :part-of (s2g / 游戏
            :mod (s2t / 此)))
    :manner (s2e / 交替-01
        :ARG0 s2a
        :aspect state)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / 来到-01
    :ARG0 (s3x / 一行人
        :ARG2-of (s3i / include-91
            :ARG1 (s3a / and
                :op1 (s3k / individual-person
                    :name (s3n1 / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3l2 / individual-person
                    :name (s3n2 / name :op1 "毛利" :op2 "兰"))
                :op3 (s3m / individual-person
                    :name (s3n3 / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3o / individual-person
                    :name (s3n4 / name :op1 "阿笠" :op2 "博士"))
                :op5 (s3d / 等))))
    :ARG1 (s3s / island
        :name (s3n5 / name :op1 "夕闇岛")
        :ARG1-of (s3e / identity-91
            :ARG2 (s3g / 胜地
                :place-of (s3l / 旅游-01
                    :aspect habitual))
            :aspect state))
    :purpose (s3v / 调查-01
        :ARG0 s3x
        :ARG1 (s3p / 现象
            :mod (s3q / 不可)
            :mod (s3r / 思义)
            :ARG2-of (s3j / identity-91
                :ARG1 (s3h / 神隐-00
                    :aspect state)
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4co / consecutive
    :op1 (s4m / 遇上-01
        :ARG0 (s4t / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4n / individual-person
            :name (s4n1 / name :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4d / 决定-01
        :ARG0 s4t
        :ARG1 (s4h / 协助-02
            :ARG0 s4t
            :ARG1 (s4s / person
                :refer-person 3rd
                :refer-number singular)
            :ARG2 (s4f / 寻找-01
                :ARG0 s4t
                :ARG1 (s4a / and
                    :op1 (s4k / individual-person
                        :name (s4n2 / name :op1 "金田一一"))
                    :op2 (s4j / individual-person
                        :name (s4n3 / name :op1 "剑持勇")
                        :ARG1-of (s4i / identity-91
                            :ARG2 (s4x / 刑事)
                            :aspect state))
                    :ARG0-of (s4v / 神隐-00
                        :aspect state))
                :aspect activity)
            :aspect performance)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5k / 杀-01
        :ARG1 (s5p / individual-person
            :name (s5n1 / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (s5r / have-rel-role-91
                :ARG2 (s5j / individual-person
                    :name (s5n2 / name :op1 "金田一"))
                :ARG3 (s5t / 同学
                    :temporal (s5z / 中学))))
        :temporal (s5q / 期间
            :op1 (s5f / 寻找-01
                :ARG1 s5j
                :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 发现-01
    :ARG0 (s6t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6e / 事件
        :quant (s6q / 很多)
        :ARG0-of (s6o / 奇怪-01
            :aspect state)
        :ARG0-of (s6i / 包括-01
            :ARG1 (s6a / and
                :op1 (s6d / island
                    :name (s6n1 / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                    :ARG1-of (s6x / 描述-01
                        :ARG0 (s6k / individual-person
                            :name (s6n2 / name :op1 "金田一"))
                        :aspect performance))
                :op2 (s6c2 / 惨剧
                    :temporal (s6b / 前
                        :op1 (s6m / temporal-quantity :quant 25 :unit (s6u / 年))))
                :op3 (s6s / 事件
                    :ARG1-of (s6j / identity-91
                        :ARG2 (s6z / 自杀-01
                            :ARG0 (s6p / individual-person
                                :name (s6n3 / name :op1 "一之濑" :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :op4 (s6g / 等)))
        :aspect state)
    :temporal (s6c / 调查-01
        :ARG0 s6t
        :aspect activity)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 找出-01
        :ARG0 (s7k / individual-person
            :name (s7n1 / name :op1 "柯南"))
        :ARG1 (s7z / 真凶
            :ARG1-of (s7i / identity-91
                :ARG2 (s7r / individual-person
                    :name (s7n2 / name :op1 "滨田" :op2 "凉子"))
                :aspect state))
        :temporal (s7t / 最终)
        :mod (s7c / 成功)
        :aspect performance)
    :op2 (s7j / identity-91
        :ARG1 (s7s / 身份
            :possessor s7r
            :ARG0-of (s7e / 真实-01
                :aspect state))
        :ARG2 (s7h / individual-person
            :name (s7n3 / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7d / have-rel-role-91
                :ARG2 (s7p / individual-person
                    :name (s7n4 / name :op1 "惠一"))
                :ARG3 (s7n / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8c / 来到-01
    :ARG0 (s8k / individual-person
        :name (s8n1 / name :op1 "金田一"))
    :ARG1 (s8i / island
        :name (s8n2 / name :op1 "夕闇岛"))
    :reason (s8y / 邀请-01
        :ARG0 (s8p / individual-person
            :name (s8n3 / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8k
        :ARG2 (s8l / 来-01
            :ARG0 s8k
            :ARG1 s8i
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9f / 发现-01
        :ARG0 (s9a / and
            :op1 (s9k / individual-person
                :name (s9n1 / name :op1 "金田一"))
            :op2 (s9j / individual-person
                :name (s9n2 / name :op1 "剑持"))
            :ARG0-of (s9v / 神隐-00
                :aspect state))
        :ARG1 (s9h / have-location-91
            :ARG1 s9a
            :ARG2 (s9d / 岛屿
                :quant 1
                :unit (s9u / 个)
                :ARG0-of (s9s / 看似-01
                    :ARG1 (s9i / island
                        :name (s9n3 / name :op1 "夕闇岛")
                        :temporal (s9q / 前
                            :op1 (s9m / temporal-quantity :quant 25 :unit (s9y / 年))))
                    :aspect state)
                :ARG1-of (s9e / identity-91
                    :ARG2 (s9l / island
                        :name (s9n4 / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))
                    :aspect state))
            :aspect state)
        :mod (s9c / 却)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10t / 通信-00
    :ARG0 (s10p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG2 (s10k / individual-person
        :name (s10n / name :op1 "柯南"))
    :instrument (s10h / 徽章
        :mod (s10d / 侦探)
        :mod (s10m / 通信)
        :ARG1-of (s10j / 捡回-01
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11k / 杀-01
        :ARG1 (s11m / 男子
            :quant 1
            :unit (s11u / 名))
        :place (s11l / 图书馆)
        :temporal (s11z / 之后)
        :aspect performance)
    :op2 (s11s / 声称-01
        :ARG0 (s11r / 人
            :place (s11d / 岛上))
        :mod (s11o / 都)
        :ARG1 (s11i / identity-91
            :ARG1 (s11p / 人
                :mod (s11t / 那个))
            :ARG2 (s11q / individual-person
                :name (s11n / name :op1 "一之濑" :op2 "惠一")
                :ARG1-of (s11e / identity-91
                    :ARG2 (s11g / 者
                        :ARG0-of (s11y / 掌权-01
                            :place (s11x / 岛上)
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12k / individual-person
        :name (s12n1 / name :op1 "金田一"))
    :ARG1 (s12i / identity-91
        :ARG1 (s12z / 真凶)
        :ARG2 (s12e / person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s12s / 声称-01
                :ARG1 (s12m / individual-person
                    :name (s12n2 / name :op1 "鸟羽" :op2 "美鹤")
                    :ARG1-of (s12j / identity-91
                        :ARG2 (s12r / 母亲
                            :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12p / individual-person
                                    :name (s12n3 / name :op1 "鸟羽" :op2 "美佐"))))
                        :aspect state))
                :aspect state))
        :aspect state)
    :manner (s12d / 调查-01
        :aspect performance)
    :temporal (s12t / 终于)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13d / 带走-01
        :ARG0 (s13p / individual-person
            :name (s13n1 / name :op1 "日冲龙平")
            :ARG1-of (s13i / identity-91
                :ARG2 (s13l / 领袖
                    :mod (s13k / 矿工))
                :aspect state))
        :ARG1 (s13m / individual-person
            :name (s13n2 / name :op1 "美鹤"))
        :temporal (s13t / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 袭击-01
    :ARG1 (s14i / island
        :name (s14n1 / name :op1 "夕闇岛")
        :ARG1-of (s14s / 所在-01
            :ARG0 (s14k / individual-person
                :name (s14n2 / name :op1 "柯南"))
            :aspect state))
    :instrument (s14b / 炸弹)
    :manner (s14c / 接连-01
        :aspect process)
    :temporal (s14j / 破解-01
        :ARG0 (s14p / individual-person
            :name (s14n3 / name :op1 "金田一"))
        :ARG1 (s14e / 案件)
        :aspect performance)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15b / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15s / 轮船)
        :op2 (s15c / 餐厅
            :place (s15h / 海上))
        :op3 (s15g / 馆
            :topic (s15d / 数据
                :mod (s15x / 乡土))))
    :mod (s15j / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 发现-01
    :ARG0 (s16k / individual-person
        :name (s16n / name :op1 "柯南"))
    :ARG1 (s16m / 矿坑
        :quant 1
        :unit (s16u / 个)
        :ARG1-of (s16w / 废弃-01
            :aspect state))
    :place (s16x / 下
        :op1 (s16g / 资料馆
            :mod (s16h / 乡土)
            :ARG1-of (s16z / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17s / 神隐-00
    :ARG0 (s17t / 侦探团
        :mod (s17k / 少年))
    :temporal (s17d / 当晚)
    :temporal (s17c / 调查-01
        :ARG0 s17t
        :ARG1 (s17m / 矿坑
            :ARG1-of (s17w / 废弃-01
                :aspect state))
        :aspect activity)
    :mod (s17y / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18f / 发现-01
        :ARG0 (s18k / individual-person
            :name (s18n1 / name :op1 "柯南"))
        :ARG1 (s18b / 尸体
            :possessor (s18c / and
                :op1 (s18j / individual-person
                    :name (s18n2 / name :op1 "箍" :op2 "山彻")
                    :ARG1-of (s18i / identity-91
                        :ARG2 (s18r / 记者
                            :ARG0-of (s18d / 调查-01
                                :ARG1 (s18z / 惨剧
                                    :temporal (s18q / 前
                                        :op1 (s18m / temporal-quantity :quant 25 :unit (s18u / 年))))
                                :aspect activity))
                        :aspect state))
                :op2 (s18p / individual-person
                    :name (s18n3 / name :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91
                        :ARG2 s18j
                        :ARG3 (s18x / 导师)))))
        :manner (s18v / 接连-01
            :aspect process)
        :temporal (s18t / 之后)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18l / 附近
            :op1 s18b)
        :ARG2 (s18o / 炸弹)
        :mod (s18y / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19f / 发现-01
    :ARG0 (s19k / individual-person
        :name (s19n / name :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19s / 事件
            :ARG1-of (s19i / identity-91
                :ARG2 (s19a / 袭击-01
                    :instrument (s19b / 炸弹)
                    :aspect performance)
                :aspect state))
        :ARG2 (s19c / 犯人
            :quant 2
            :unit (s19u / 个)
            :ARG1-of (s19j / identity-91
                :ARG2 (s19d / and
                    :op1 (s19z / 真凶)
                    :op2 (s19g / 者
                        :ARG0-of (s19h / 抄袭-01
                            :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19m / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20f / 找出-01
        :ARG0 (s20k / individual-person
            :name (s20n1 / name :op1 "柯南"))
        :ARG1 (s20i / identity-91
            :ARG1 (s20g / 者
                :ARG0-of (s20h / 抄袭-01
                    :aspect performance))
            :ARG2 (s20p / individual-person
                :name (s20n2 / name :op1 "仓本" :op2 "高史")
                :ARG1-of (s20r / have-rel-role-91
                    :ARG2 (s20m / individual-person
                        :name (s20n3 / name :op1 "木本" :op2 "阳司")
                        :ARG1-of (s20e / identity-91
                            :ARG2 (s20z / 者
                                :ARG0-of (s20y / 掌权-01
                                    :place (s20u / 上
                                        :op1 (s20d / 岛屿))
                                    :aspect state))
                            :aspect state))
                    :ARG3 (s20s / 秘书)))
            :aspect state)
        :temporal (s20t / 最终)
        :aspect performance)
    :ARG2 (s20q / 掳走-01
        :ARG0 (s20x / 真凶
            :mod (s20a / 袭击-01
                :instrument (s20c / 炸弹)
                :aspect performance))
        :ARG1 s20m
        :temporal (s20w / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 发现-01
        :ARG0 (s21k / individual-person
            :name (s21n1 / name :op1 "金田一"))
        :ARG1 (s21g / 女孩
            :quant 1
            :unit (s21u / 个)
            :ARG0-of (s21m / 目睹-01
                :ARG1 (s21s / 事件
                    :ARG1-of (s21i / identity-91
                        :ARG2 (s21r / 杀人-01
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :ARG0-of (s21l / 失忆-00
                :aspect state))
        :place (s21h / 上
            :op1 (s21b / 海滩))
        :temporal (s21t / 后
            :op1 (s21j / 解决-01
                :ARG0 s21k
                :ARG1 (s21e / 事件
                    :ARG1-of (s21d / identity-91
                        :ARG2 (s21z / 杀-01
                            :ARG1 (s21p / individual-person
                                :name (s21n2 / name :op1 "一之濑" :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op2 (s21c / 声称-01
        :ARG0 (s21x / 岛民)
        :mod (s21o / 都)
        :ARG1 (s21y / identity-91
            :ARG1 (s21w / 者
                :ARG0-of (s21v / 死-01
                    :aspect performance)
                :part-of (s21q / 事件
                    :mod (s21aa / 该)
                    :ARG1-of (s21ab / identity-91
                        :ARG2 (s21ac / 杀人-01
                            :aspect performance)
                        :aspect state)))
            :ARG2 (s21ad / individual-person
                :name (s21n3 / name :op1 "双叶" :op2 "要")
                :ARG1-of (s21ae / identity-91
                    :ARG2 (s21af / 者
                        :mod (s21ag / 另)
                        :ARG0-of (s21ah / 掌权-01
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22f / 找出-01
        :ARG0 (s22k / individual-person
            :name (s22n1 / name :op1 "金田一"))
        :ARG1 (s22z / 真凶
            :ARG1-of (s22i / identity-91
                :ARG2 (s22p / individual-person
                    :name (s22n2 / name :op1 "须永" :op2 "秀雄"))
                :aspect state))
        :medium (s22c / 证词
            :possessor (s22g / 女孩
                :ARG0-of (s22l / 失忆-00
                    :aspect state)))
        :aspect performance)
    :ARG2 (s22t / 逃走-01
        :ARG0 (s22q / individual-person
            :name (s22n3 / name :op1 "秀雄"))
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23p / 参加-01
    :ARG0 (s23k / individual-person
        :name (s23n1 / name :op1 "柯南"))
    :ARG1 (s23b / 宴会
        :ARG1-of (s23h / 举办-01
            :ARG0 (s23g / 者
                :ARG0-of (s23y / 掌权-01
                    :place (s23i / island
                        :name (s23n2 / name :op1 "夕闇岛"))
                    :aspect state))
            :aspect performance))
    :purpose (s23d / 调查-01
        :ARG0 s23k
        :ARG1 (s23z / 惨剧
            :temporal (s23q / 前
                :op1 (s23m / temporal-quantity :quant 25 :unit (s23u / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24k / 杀-01
    :ARG1 (s24a / and
        :op1 (s24p / individual-person
            :name (s24n1 / name :op1 "土田" :op2 "幸惠")
            :ARG1-of (s24r / have-rel-role-91
                :ARG2 (s24q / individual-person
                    :name (s24n2 / name :op1 "土田" :op2 "文子")
                    :ARG1-of (s24i / identity-91
                        :ARG2 (s24g / 者
                            :ARG0-of (s24y / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24d / 女儿)))
        :op2 (s24m / individual-person
            :name (s24n3 / name :op1 "水川" :op2 "英二")
            :ARG1-of (s24s / have-rel-role-91
                :ARG2 (s24t / individual-person
                    :name (s24n4 / name :op1 "水川" :op2 "助吉")
                    :ARG1-of (s24j / identity-91
                        :ARG2 (s24h / 者
                            :ARG0-of (s24x / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24e / 儿子))))
    :place (s24b / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25f / 发现-01
        :ARG0 (s25k / individual-person
            :name (s25n1 / name :op1 "柯南"))
        :ARG1 (s25i / identity-91
            :ARG1 (s25z / 真凶)
            :ARG2 (s25m / individual-person
                :name (s25n2 / name :op1 "土田" :op2 "明美")
                :ARG1-of (s25r / have-rel-role-91
                    :ARG2 (s25q / individual-person
                        :name (s25n3 / name :op1 "土田" :op2 "文子"))
                    :ARG3 (s25d / 女儿)))
            :aspect state)
        :temporal (s25t / 最终)
        :aspect performance)
    :ARG2 (s25j / identity-91
        :ARG1 (s25g / 者
            :ARG0-of (s25h / 指使-01
                :ARG1 s25m
                :aspect performance))
        :ARG2 (s25p / individual-person
            :name (s25n4 / name :op1 "浅见" :op2 "京太郎")
            :ARG1-of (s25e / identity-91
                :ARG2 (s25x / 真凶
                    :mod (s25a / 袭击-01
                        :instrument (s25c / 炸弹)
                        :aspect performance))
                :aspect state))
        :mod (s25y / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26k / 掳走-01
    :ARG0 (s26p / individual-person
        :name (s26n1 / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26q / individual-person
            :name (s26n2 / name :op1 "土田" :op2 "文子"))
        :op2 (s26r / individual-person
            :name (s26n3 / name :op1 "水川" :op2 "助吉")))
    :temporal (s26t / 逃走-01
        :ARG0 s26p
        :aspect performance)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27d / 带到-01
    :ARG0 (s27p / individual-person
        :name (s27n1 / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27h / person
        :refer-person 3rd
        :refer-number singular)
    :ARG2 (s27g / 公馆
        :possessor (s27m / individual-person
            :name (s27n2 / name :op1 "三井" :op2 "镇长")))
    :mod (s27b / 便)
    :temporal (s27t / 后
        :op1 (s27s / 侦破-01
            :ARG0 (s27k / individual-person
                :name (s27n3 / name :op1 "金田一"))
            :ARG1 (s27a / 案件)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG1 (s28p / 包围-01
        :ARG0 (s28k / 矿工)
        :ARG1 (s28g / 公馆)
        :mod (s28m / 便)
        :temporal (s28t / 后
            :op1 (s28j / 进入-01
                :ARG0 (s28q / individual-person
                    :name (s28n / name :op1 "金田一"))
                :ARG1 s28g
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29f / 发现-01
        :ARG0 (s29k / individual-person
            :name (s29n1 / name :op1 "金田一"))
        :ARG1 (s29s / 尸体
            :quant 1
            :unit (s29u / 具))
        :mod (s29m / 还)
        :aspect performance)
    :op2 (s29d / 声称-01
        :ARG0 (s29r / 人
            :ARG2-of (s29i / include-91
                :ARG1 (s29a / and
                    :op1 (s29p / individual-person
                        :name (s29n2 / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s29e / 等))))
        :mod (s29z / 则)
        :ARG1 (s29j / identity-91
            :ARG1 (s29g / 者
                :ARG0-of (s29h / 死-01
                    :aspect performance))
            :ARG2 (s29q / individual-person
                :name (s29n3 / name :op1 "三井" :op2 "镇长"))
            :aspect state)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30f / 发现-01
    :ARG0 (s30p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30k / individual-person
        :name (s30n / name :op1 "土田" :op2 "文子"))
    :mod (s30y / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31j / 揭露-01
    :ARG0 (s31k / individual-person
        :name (s31n1 / name :op1 "金田一"))
    :ARG1 (s31i / identity-91
        :ARG1 (s31z / 真凶)
        :ARG2 (s31p / individual-person
            :name (s31n2 / name :op1 "日冲" :op2 "龙平"))
        :aspect state)
    :temporal (s31t / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32k / 困-01
        :ARG0 (s32p / individual-person
            :name (s32n1 / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32r / 人
            :ARG2-of (s32i / include-91
                :ARG1 (s32a / and
                    :op1 (s32q / individual-person
                        :name (s32n2 / name :op1 "金田一"))
                    :op2 (s32e / 等))))
        :ARG2 (s32z / 中
            :op1 (s32x / 小屋
                :mod (s32y / 炸弹)))
        :temporal (s32t / 随即)
        :aspect performance)
    :op2 (s32s / 救出-01
        :ARG0 (s32m / individual-person
            :name (s32n3 / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 (s32h / person
            :refer-person 3rd
            :refer-number plural)
        :mod (s32g / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33b / 表明-01
    :ARG0 (s33k / individual-person
        :name (s33n1 / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33i / identity-91
        :ARG1 s33k
        :ARG2 (s33p / individual-person
            :name (s33n2 / name :op1 "鸟羽" :op2 "美悠")
            :ARG1-of (s33r / have-rel-role-91
                :ARG2 (s33q / individual-person
                    :name (s33n3 / name :op1 "鸟羽" :op2 "美佐"))
                :ARG3 (s33d / 姊姊)))
        :mod (s33y / 其实)
        :aspect state)
    :temporal (s33t / 之后)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34g / 游戏
        :mod (s34t / 此))
    :ARG2 (s34j / 结局
        :quant 2
        :unit (s34u / 个)
        :ARG1-of (s34i / identity-91
            :ARG2 (s34a / and
                :op1 (s34c / 结局
                    :topic (s34k / individual-person
                        :name (s34n1 / name :op1 "柯南")))
                :op2 (s34d / 结局
                    :topic (s34m / individual-person
                        :name (s34n2 / name :op1 "金田一"))))
            :mod (s34f / 分别)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35k / 知道-01
    :ARG0 (s35p / individual-person
        :name (s35n1 / name :op1 "柯南"))
    :ARG1 (s35i / identity-91
        :ARG1 (s35d / island
            :name (s35n2 / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
            :ARG1-of (s35s / 所谓-01
                :aspect state))
        :ARG2 (s35h / island
            :name (s35n3 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s35e / 结局
        :topic (s35q / individual-person
            :name (s35n4 / name :op1 "柯南")))
    :aspect state)

# ::snt 36
# sentence level graph:
(s36c / consecutive
    :op1 (s36d / 来到-01
        :ARG0 (s36p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36i / island
            :name (s36n1 / name :op1 "日暮" :op2 "岛"))
        :reason (s36r / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op2 (s36b / 破案-01
        :ARG0 (s36a / and
            :op1 s36p
            :op2 (s36k / individual-person
                :name (s36n2 / name :op1 "金田一")))
        :manner (s36m / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37k / 杀掉-01
        :ARG1 (s37p / individual-person
            :name (s37n1 / name :op1 "熊田" :op2 "巡警"))
        :instrument (s37x / 炸弹)
        :mod (s37c / 却)
        :temporal (s37s / 说出-01
            :ARG0 s37p
            :ARG1 (s37z / 惨剧
                :temporal (s37q / 前
                    :op1 (s37m / temporal-quantity :quant 25 :unit (s37u / 年))))
            :aspect performance)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38f / 发现-01
    :ARG0 (s38p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38b / 炸弹
        :quant (s38q / 大量))
    :place (s38k / 矿坑
        :place (s38d / 地下))
    :mod (s38m / 还)
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39h / 合作-01
        :ARG0 (s39r / 人
            :quant 2)
        :ARG1 (s39s / 侦破-01
            :ARG0 s39r
            :ARG1 (s39c / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s39f / 发现-01
        :ARG0 s39r
        :ARG1 (s39i / identity-91
            :ARG1 (s39z / 真凶)
            :ARG2 (s39k / individual-person
                :name (s39n1 / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39j / identity-91
        :ARG1 (s39p / person
            :refer-person 3rd
            :refer-number singular)
        :ARG2 (s39q / individual-person
            :name (s39n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s39e / identity-91
                :ARG2 (s39g / 者
                    :ARG0-of (s39y / 掌权-01
                        :place (s39d / island
                            :name (s39n3 / name :op1 "夕闇岛"))
                        :aspect state)
                    :ARG1-of (s39m / have-degree-91
                        :ARG2 (s39h2 / 高)
                        :ARG3 (s39t / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40k / 击败-01
    :ARG0 (s40p / individual-person
        :name (s40n1 / name :op1 "柯南"))
    :ARG1 (s40q / individual-person
        :name (s40n2 / name :op1 "浅见" :op2 "京太郎"))
    :temporal (s40t / 之后)
    :mod (s40y / 亦)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41k / 知道-01
    :ARG0 (s41p / individual-person
        :name (s41n1 / name :op1 "金田一"))
    :ARG1 (s41i / identity-91
        :ARG1 (s41d / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41t / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41g / island
            :name (s41n2 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s41e / 结局
        :topic (s41q / individual-person
            :name (s41n3 / name :op1 "金田一")))
    :aspect state)

# ::snt 42
# sentence level graph:
(s42c / consecutive
    :op1 (s42d / 回到-01
        :ARG0 (s42p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42i / island
            :name (s42n1 / name :op1 "夕闇岛"))
        :reason (s42r / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op2 (s42b / 破案-01
        :ARG0 (s42a / and
            :op1 s42p
            :op2 (s42k / individual-person
                :name (s42n2 / name :op1 "柯南")))
        :manner (s42m / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43k / 杀掉-01
        :ARG1 (s43p / individual-person
            :name (s43n1 / name :op1 "熊田" :op2 "巡警"))
        :mod (s43c / 却)
        :temporal (s43s / 说出-01
            :ARG0 s43p
            :ARG1 (s43z / 惨剧
                :temporal (s43q / 前
                    :op1 (s43m / temporal-quantity :quant 25 :unit (s43u / 年))))
            :aspect performance)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44m / 遇到-01
    :ARG0 (s44p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44k / individual-person
        :name (s44n / name :op1 "鸟羽" :op2 "美悠"))
    :mod (s44y / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45h / 合作-01
        :ARG0 (s45r / 人
            :quant 2)
        :ARG1 (s45s / 侦破-01
            :ARG0 s45r
            :ARG1 (s45c / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s45f / 发现-01
        :ARG0 s45r
        :ARG1 (s45i / identity-91
            :ARG1 (s45z / 真凶)
            :ARG2 (s45k / individual-person
                :name (s45n1 / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45j / identity-91
        :ARG1 (s45p / person
            :refer-person 3rd
            :refer-number singular)
        :ARG2 (s45q / individual-person
            :name (s45n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s45e / identity-91
                :ARG2 (s45g / 者
                    :ARG0-of (s45y / 掌权-01
                        :place (s45d / island
                            :name (s45n3 / name :op1 "夕闇岛"))
                        :aspect state)
                    :ARG1-of (s45m / have-degree-91
                        :ARG2 (s45h2 / 高)
                        :ARG3 (s45t / 最)))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46d / 带走-01
        :ARG0 (s46p / individual-person
            :name (s46n1 / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46q / individual-person
            :name (s46n2 / name :op1 "日冲" :op2 "龙一"))
        :mod (s46c / 却)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47k / 击败-01
    :ARG0 (s47p / individual-person
        :name (s47n1 / name :op1 "金田一"))
    :ARG1 (s47q / individual-person
        :name (s47n2 / name :op1 "日冲" :op2 "龙平"))
    :temporal (s47t / 最终)
    :mod (s47c / 成功)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48k / 知道-01
    :ARG0 (s48r / 人
        :quant 2)
    :ARG1 (s48i / identity-91
        :ARG1 (s48z / 惨剧
            :temporal (s48q / 前
                :op1 (s48m / temporal-quantity :quant 25 :unit (s48u / 年))))
        :ARG2 (s48a / and
            :op1 (s48f / 找到-01
                :ARG0 (s48d / island
                    :name (s48n1 / name :op1 "夕闇岛"))
                :ARG1 (s48g / 金矿)
                :aspect performance)
            :op2 (s48s / 杀掉-01
                :ARG0 (s48h / island
                    :name (s48n2 / name :op1 "日暮" :op2 "岛")
                    :ARG1-of (s48l / 领导-01
                        :ARG0 (s48p / individual-person
                            :name (s48n3 / name :op1 "日冲" :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48c / and
                    :op1 (s48e / 者
                        :ARG0-of (s48y / 掌权-01
                            :place s48d
                            :aspect state))
                    :op2 (s48j / 居民))
                :mod (s48x / 全部)
                :aspect performance)
            :op3 (s48t / 抢-04
                :ARG0 s48h
                :ARG2 s48g
                :mod (s48w / 到手)
                :aspect performance)
            :op4 (s48v / 改为-01
                :ARG0 s48h
                :ARG1 (s48o / 名称
                    :possessor (s48b / 岛屿))
                :ARG2 (s48aa / island
                    :name (s48n4 / name :op1 "夕闇岛"))
                :mod (s48ab / 更)
                :aspect performance))
        :aspect state)
    :temporal (s48ac / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i / identity-91
        :ARG1 (s49r / 人
            :ARG2-of (s49n / include-91
                :ARG1 (s49c / and
                    :op1 (s49p / individual-person
                        :name (s49n1 / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s49e / 等))))
        :ARG2 (s49g / 者
            :ARG0-of (s49h / 生还-01
                :place (s49d / island
                    :name (s49n2 / name :op1 "夕闇岛"))
                :aspect performance))
        :aspect state)
    :op2 (s49k / 报复-01
        :ARG0 (s49t / person
            :refer-person 3rd
            :refer-number plural)
        :ARG2 (s49q / 人
            :ARG2-of (s49m / include-91
                :ARG1 (s49f / and
                    :op1 (s49x / individual-person
                        :name (s49n3 / name :op1 "日冲" :op2 "龙一"))
                    :op2 (s49y / 等)))
            :ARG1-of (s49z / identity-91
                :ARG2 (s49w / 者
                    :ARG0-of (s49v / 掌权-01
                        :place (s49u / island
                            :name (s49n4 / name :op1 "日暮" :op2 "岛"))
                        :aspect state))
                :aspect state))
        :manner (s49o / 方式
            :ARG1-of (s49j / identity-91
                :ARG2 (s49s / 重现-01
                    :ARG1 (s49b / 惨剧
                        :temporal (s49l / 前
                            :op1 (s49aa / temporal-quantity :quant 25 :unit (s49ab / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50h / have-cause-91
    :ARG1 (s50d / 发展-05
        :ARG0 (s50z / 主线
            :mod (s50y / 故事)
            :possessor (s50g2 / 游戏))
        :manner (s50f / 形式
            :mod (s50e / 单线))
        :aspect performance)
    :ARG2 (s50j / 进行-04
        :ARG0 (s50g / 游戏
            :mod (s50t / 此))
        :manner (s50m / 形式
            :ARG1-of (s50i / identity-91
                :ARG2 (s50x / 小说
                    :mod (s50v / 视觉))
                :aspect state))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51j / 进行-04
    :ARG0 (s51g / 游戏
        :quant (s51q / 大部分))
    :mod (s51d / 都)
    :manner (s51m / 形式
        :ARG1-of (s51i / identity-91
            :ARG2 (s51c / 侦查-01
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52n / 需要-02
        :ARG0 (s52p / 玩家)
        :ARG2 (s52t / 触-01
            :ARG0 s52p
            :ARG1 (s52r / 荧幕)
            :manner (s52q / 轻)
            :purpose (s52s / 选择-01
                :ARG0 s52p
                :ARG1 (s52c / 指令)
                :aspect performance)
            :aspect performance)
        :topic (s52d / 侦查-01
            :aspect process)
        :aspect state)
    :op2 (s52i / identity-91
        :ARG1 (s52z / 指令)
        :ARG2 (s52b / and
            :op1 (s52e / 指令
                :purpose (s52f / 对话-01
                    :aspect process))
            :op2 (s52g / 指令
                :purpose (s52h / 移动-01
                    :aspect process))
            :op3 (s52j / 指令
                :purpose (s52k / 调查-01
                    :aspect process))
            :op4 (s52l / 指令
                :purpose (s52m / 检查-01
                    :ARG1 (s52o / 词
                        :mod (s52u / 关键))
                    :aspect process))
            :op5 (s52v / 指令
                :mod (s52w / 特别)))
        :mod (s52x / 分别)
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53r / 让-02
        :ARG0 (s53c / 指令
            :purpose (s53d / 对话-01
                :aspect process))
        :ARG1 (s53p / 玩家)
        :ARG2 (s53g / 沟通-01
            :ARG0 s53p
            :ARG1 (s53j / 角色
                :mod (s53k / 不同))
            :aspect performance)
        :aspect state)
    :op2 (s53h / 获取-01
        :ARG0 s53p
        :ARG1 (s53o / or
            :op1 (s53x / 信息
                :mod (s53y / 一定))
            :op2 (s53z / 意见))
        :aspect performance))

# ::snt 54
# sentence level graph:
(s54r / 让-02
    :ARG0 (s54c / 指令
        :purpose (s54d / 移动-01
            :aspect process))
    :ARG1 (s54p / 玩家)
    :ARG2 (s54m / 移动-01
        :ARG0 s54p
        :goal (s54g / 地点
            :mod (s54k / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55r / 让-02
    :ARG0 (s55c / 指令
        :purpose (s55d / 调查-01
            :aspect process))
    :ARG1 (s55p / 玩家)
    :ARG2 (s55m / 调查-01
        :ARG0 s55p
        :ARG1 (s55g / 事物
            :ARG0-of (s55k / 可疑-01
                :aspect state)
            :place (s55s / 所在地
                :possessor s55p))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56r / 让-02
    :ARG0 (s56c / 指令
        :purpose (s56d / 检查-01
            :ARG1 (s56e / 词
                :mod (s56f / 关键))
            :aspect process))
    :ARG1 (s56p / 玩家)
    :ARG2 (s56m / 检查-01
        :ARG0 s56p
        :ARG1 (s56g / 词
            :mod (s56h / 关键)
            :ARG1-of (s56k / 得-01
                :ARG0 s56p
                :aspect performance)
            :ARG1-of (s56i / identity-91
                :ARG2 (s56a / and
                    :op1 (s56x / 证据)
                    :op2 (s56y / 证言)
                    :op3 (s56z / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i / identity-91
    :ARG1 (s57c / 指令
        :mod (s57t / 特别))
    :ARG2 (s57o / or
        :op1 (s57d / 指令
            :purpose (s57q / 启动-01
                :ARG1 (s57e / 对决-01
                    :ARG0 (s57a / and
                        :op1 (s57z / 主角)
                        :op2 (s57y / 真凶))
                    :aspect performance)
                :aspect performance))
        :op2 (s57u / 使用-01
            :ARG1 (s57h / 徽章
                :mod (s57m / 通信))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58u / 使用-01
        :ARG0 (s58g / 游戏
            :mod (s58t / 此))
        :ARG1 (s58s / 系统
            :part (s58w / 词
                :mod (s58k / 关键)))
        :aspect state)
    :op2 (s58r / 让-02
        :ARG0 s58s
        :ARG1 (s58p / 玩家)
        :ARG2 (s58j / 结合-02
            :ARG0 s58p
            :ARG1 (s58c / 词
                :mod (s58d / 关键)
                :mod (s58e / 相关))
            :purpose (s58h / 得出-01
                :ARG0 s58p
                :ARG1 (s58n / 词
                    :quant 1
                    :unit (s58q / 个)
                    :mod (s58x / 新)
                    :mod (s58y / 关键))
                :aspect performance)
            :aspect performance)
        :mod (s58m / 还)
        :ARG1-of (s58b / subtract-91
            :ARG2 (s58z / 让-02
                :ARG0 s58s
                :ARG1 s58p
                :ARG2 (s58f / 检查-01
                    :ARG0 s58p
                    :ARG1 (s58o / 词
                        :mod (s58v / 关键)
                        :ARG1-of (s58i / 得-01
                            :ARG0 s58p
                            :aspect performance))
                    :aspect performance)
                :aspect state))
        :aspect state))

# ::snt 59
# sentence level graph:
(s59b / 包含-01
    :ARG0 (s59g / 游戏
        :mod (s59t / 此))
    :ARG1 (s59d / 调查
        :ARG0-of (s59e / 特殊-01
            :aspect state)
        :mod (s59f / 形式
            :quant 3
            :unit (s59u / 种))
        :ARG1-of (s59i / identity-91
            :ARG2 (s59a / and
                :op1 (s59x / 调查-01
                    :instrument (s59k / 俯视图)
                    :aspect process)
                :op2 (s59y / 调查-01
                    :instrument (s59l / 3D)
                    :aspect process)
                :op3 (s59z / 调查-01
                    :instrument (s59m / 笔记)
                    :aspect process))
            :mod (s59n / 分别)
            :aspect state))
    :mod (s59h / 还)
    :ARG1-of (s59s / subtract-91
        :ARG2 (s59c / thing
            :refer-person 3rd
            :refer-number singular))
    :aspect state)

# ::snt 60
# sentence level graph:
(s60i / identity-91
    :ARG1 (s60a / 调查-01
        :instrument (s60b / 俯视图)
        :aspect process)
    :ARG2 (s60c / 调查-01
        :instrument (s60d / 俯视图)
        :ARG1 (s60e / 所在地
            :possessor (s60f / 人和物
                :mod (s60g / 不同))
            :temporal (s60h / 发生-01
                :ARG1 (s60j / 凶案)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i / identity-91
    :ARG1 (s61a / 调查-01
        :instrument (s61b / 3D)
        :aspect process)
    :ARG2 (s61h / have-reason-91
        :ARG1 (s61r / 让-02
            :ARG1 (s61p / 玩家)
            :ARG2 (s61c / 检查-01
                :ARG0 s61p
                :ARG1 (s61d / 部分
                    :mod (s61e / 每个)
                    :part (s61g / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61s / 显示-01
            :ARG1 s61g
            :manner (s61m / 形式
                :mod (s61l / 立体))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i / identity-91
    :ARG1 (s62a / 调查-01
        :instrument (s62b / 笔记)
        :aspect process)
    :ARG2 (s62c / and
        :op1 (s62d / 检查-01
            :ARG1 (s62e / 物品)
            :aspect performance)
        :op2 (s62f / 填写-01
            :ARG1 (s62g / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63j / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63s / 阶段
        :temporal-of (s63c / 解决-01
            :aspect process))
    :mod (s63m / 就)
    :temporal (s63t / 后
        :op1 (s63u / 使用-01
            :ARG0 (s63p / 玩家)
            :ARG1 (s63z / 指令
                :mod (s63y / 特别))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64f / 分为-01
    :ARG1 (s64s / 阶段
        :temporal-of (s64c / 解决-01
            :aspect process))
    :ARG2 (s64b / 部分
        :quant 2
        :ARG1-of (s64i / identity-91
            :ARG2 (s64a / and
                :op1 (s64o / 组织-02
                    :ARG1 (s64g / 概念图)
                    :aspect process)
                :op2 (s64d / 对峙-01
                    :ARG0 (s64e / 犯人)
                    :aspect process))
            :aspect state))
    :aspect performance)

# ::snt 65
# sentence level graph:
(s65n / 需要-02
    :ARG0 (s65p / 玩家)
    :ARG2 (s65f / 放置-01
        :ARG0 s65p
        :ARG1 (s65k / 词
            :mod (s65m / 关键)
            :mod (s65b / 不同))
        :ARG2 (s65w / 位置
            :mod (s65x / 不同)
            :part-of (s65g / 概念图))
        :aspect performance)
    :place (s65o / 组织-02
        :ARG1 s65g
        :aspect process)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66n / 需要-02
    :ARG0 (s66p / 玩家)
    :ARG2 (s66c / 出示-01
        :ARG0 s66p
        :ARG1 (s66z / 证物
            :mod (s66y / 不同))
        :purpose (s66f / 反驳-01
            :ARG0 s66p
            :ARG1 (s66s / 自辩
                :possessor (s66e / 犯人))
            :aspect performance)
        :aspect performance)
    :place (s66d / 对峙-01
        :ARG0 s66e
        :aspect process)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67k / 扣减-00
    :ARG1 (s67t / 条
        :mod (s67m / 生命)
        :possessor (s67p / 玩家))
    :mod (s67j / 就)
    :temporal (s67s / 出示-01
        :ARG0 s67p
        :ARG1 (s67g / 词
            :mod (s67h / 关键)
            :mod (s67w / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68j / 结束-01
        :ARG1 (s68g / 游戏)
        :aspect performance)
    :ARG2 (s68d / 下跌-02
        :ARG0 (s68t / 条
            :mod (s68m / 生命))
        :ARG1 (s68e / energy-quantity
            :quant 0)
        :aspect performance)
    :aspect state)

# ::snt 69
# sentence level graph:
(s69f / 附设-01
    :ARG0 (s69g / 游戏
        :mod (s69t / 此))
    :ARG1 (s69y / 游戏
        :mod (s69x / 小)
        :quant (s69q / 不少)
        :mod (s69z / 其中)
        :ARG0-of (s69i / 包括-01
            :ARG1 (s69a / and
                :op1 (s69b / 游戏
                    :topic (s69c / 足球))
                :op2 (s69d / 游戏
                    :topic (s69e / 滑板))
                :op3 (s69h / 游戏
                    :topic (s69k / 拆除-01
                        :ARG1 (s69l / 炸弹
                            :mod (s69m / 定时))
                        :aspect process))
                :op4 (s69n / 游戏
                    :topic (s69o / 解除-01
                        :ARG1 (s69p / 锁)
                        :aspect process)))
            :aspect state))
    :mod (s69u / 亦)
    :aspect state)

# ::snt 70
# sentence level graph:
(s70i / identity-91
    :ARG1 (s70g / 游戏
        :topic (s70f / 足球))
    :ARG2 (s70c / 控制-01
        :ARG1 (s70k / individual-person
            :name (s70n / name :op1 "柯南")
            :ARG0-of (s70t / 踢-01
                :ARG1 (s70z / 足球)
                :direction (s70b / 标靶)
                :purpose (s70d / 得分-00
                    :place (s70u / 上
                        :op1 s70b)
                    :aspect performance)
                :aspect performance))
        :temporal (s70m / 内
            :op1 (s70s / 时间
                :mod (s70y / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i / identity-91
    :ARG1 (s71g / 游戏
        :topic (s71f / 滑板))
    :ARG2 (s71c / 控制-01
        :ARG1 (s71k / individual-person
            :name (s71n / name :op1 "柯南")
            :ARG0-of (s71b / 避过-01
                :ARG1 (s71z / 障碍物)
                :aspect performance)
            :ARG0-of (s71d / 到达-01
                :ARG1 (s71e / 终点)
                :temporal (s71t / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i / identity-91
    :ARG1 (s72g / 游戏
        :topic (s72f / 拆除-01
            :ARG1 (s72b / 炸弹
                :mod (s72d / 定时))
            :aspect process))
    :ARG2 (s72c / 拆除-01
        :ARG1 (s72e / 炸弹)
        :temporal (s72m / 内
            :op1 (s72s / 时间
                :mod (s72y / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i / identity-91
    :ARG1 (s73g / 游戏
        :topic (s73f / 解除-01
            :ARG1 (s73l / 锁)
            :aspect process))
    :ARG2 (s73r / 重组-01
        :ARG1 (s73t / 轨道)
        :cause-of (s73c / consecutive
            :op1 (s73p / 通过-02
                :ARG0 (s73q / 球)
                :ARG1 s73t
                :aspect performance)
            :op2 (s73d / 到达-01
                :ARG0 s73q
                :ARG1 (s73e / 终点)
                :aspect performance))
        :purpose (s73j / 解除-01
            :ARG1 s73l
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74d / 宣布-01
        :ARG0 (s74c / company
            :name (s74n1 / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74i / identity-91
            :ARG1 (s74g / 游戏
                :mod (s74t / 此))
            :ARG2 (s74y / 游戏
                :quant 1
                :unit (s74u / 个)
                :topic (s74m / 冒险)
                :topic (s74k / 解谜)
                :medium (s74p / product
                    :name (s74n2 / name :op1 "任天堂" :op2 "DS")))
            :aspect state)
        :temporal (s74e / date-entity :year 2008 :month 11 :day 28)
        :place (s74z / 招待会
            :quant 1
            :unit (s74v / 个)
            :mod (s74x / 新闻
                :mod (s74w / 游戏)))
        :aspect performance)
    :op2 (s74b / 表示-01
        :ARG0 s74c
        :ARG1 (s74f / 发布-01
            :ARG1 (s74h / 游戏
                :mod (s74q / 此)
                :ARG1-of (s74r / have-value-91
                    :ARG2 (s74o / monetary-quantity
                        :quant 5040
                        :unit (s74s / 円)
                        :mod (s74l / 含税))))
            :temporal (s74j / date-entity :year 2009 :month 2 :day 5)
            :aspect performance)
        :aspect performance))

# ::snt 75
# sentence level graph:
(s75i / identity-91
    :ARG1 (s75g / 游戏
        :mod (s75t / 此))
    :ARG2 (s75y / 游戏
        :place-of (s75h / 合作-01
            :ARG0 (s75a / and
                :op1 (s75k / individual-person
                    :name (s75n1 / name :op1 "江户川" :op2 "柯南"))
                :op2 (s75j / individual-person
                    :name (s75n2 / name :op1 "金田一一"))
                :ARG1-of (s75d / identity-91
                    :ARG2 (s75x / 侦探
                        :quant 2
                        :unit (s75u / 名)
                        :mod (s75m / 大)
                        :place (s75w / 界
                            :topic (s75v / 漫画
                                :topic (s75z / 推理)))
                        :aspect state)))
            :ord (s75o / ordinal-entity :value 1)
            :place (s75q / 游戏
                :medium (s75p / product
                    :name (s75n3 / name :op1 "NDS")))
            :manner (s75s / 携手)
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i / identity-91
    :ARG1 (s76g / 游戏
        :mod (s76t / 此))
    :ARG2 (s76y / 游戏
        :ARG0-of (s76k / 纪念-01
            :ARG1 (s76c / 创刊-01
                :ARG0 (s76a / and
                    :op1 (s76m / magazine
                        :name (s76n1 / name :op1 "周刊" :op2 "少年" :op3 "Sunday"))
                    :op2 (s76n / magazine
                        :name (s76n2 / name :op1 "周刊" :op2 "少年" :op3 "Magazine")))
                :duration (s76d / temporal-quantity :quant 50 :unit (s76u / 周年))
                :aspect performance)
            :aspect state))
    :mod (s76q / 亦)
    :aspect state)

# ::snt 77
# sentence level graph:
(s77b / 不错-01
    :ARG0 (s77s / 销量
        :mod (s77g / 游戏
            :mod (s77t / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78s / 售出-01
        :ARG1 (s78g / 游戏
            :quant 24470
            :unit (s78u / 套))
        :mod (s78c / 共)
        :temporal (s78x / 星期
            :quant 1
            :unit (s78v / 个)
            :duration-of (s78h / 后
                :op1 (s78f / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i / identity-91
        :ARG1 (s78t / 游戏
            :mod (s78m / 此))
        :ARG2 (s78y / 游戏
            :mod (s78z / 销量
                :ARG1-of (s78d / have-degree-91
                    :ARG2 (s78e / 高)
                    :ARG3 (s78o / ordinal-entity :value 6)))
            :temporal (s78w / 星期
                :mod (s78k / 那个)))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79d / 下降-02
        :ARG0 (s79s / 销量
            :possessor (s79t / 游戏
                :mod (s79m / 其)))
        :ARG1 (s79g / 游戏
            :quant 13753
            :unit (s79u / 套))
        :temporal (s79x / 星期
            :quant 1
            :unit (s79v / 个)
            :ARG1-of (s79j / 接着-01
                :aspect state))
        :aspect performance)
    :op2 (s79p / 排行-01
        :ARG0 s79s
        :ARG1 (s79o / ordinal-entity :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80s / 售出-01
        :ARG1 (s80g / 游戏
            :quant 19973
            :unit (s80u / 套))
        :mod (s80c / 共)
        :temporal (s80x / 星期
            :ord (s80o / ordinal-entity :value 2)
            :temporal (s80d / date-entity :year 2009 :month 2))
        :aspect performance)
    :op2 (s80i / identity-91
        :ARG1 (s80t / 游戏
            :mod (s80m / 此))
        :ARG2 (s80y / 游戏
            :mod (s80z / 销量
                :ARG1-of (s80e / have-degree-91
                    :ARG2 (s80f / 高)
                    :ARG3 (s80p / ordinal-entity :value 6)))
            :temporal (s80w / 星期
                :mod (s80k / 那个)))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81s / 售出-01
    :ARG1 (s81g / 游戏
        :quant 73929
        :unit (s81u / 套))
    :mod (s81m / 已)
    :place (s81j / country
        :name (s81n / name :op1 "日本"))
    :temporal (s81t / 截至
        :op1 (s81d / date-entity :year 2009 :month 12 :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82s / 售出-01
    :ARG1 (s82y / 逾-01
        :ARG1 (s82g / 游戏
            :quant 80000
            :unit (s82u / 套))
        :aspect state)
    :mod (s82m / 已)
    :place (s82j / country
        :name (s82n / name :op1 "日本"))
    :temporal (s82t / 截至
        :op1 (s82d / date-entity :year 2013 :month 7 :day 6))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1f :before s1d)
               (document-creation-time :overlap s2z)
               (document-creation-time :overlap s3c)
               (s3c :after s4d)
               (s4d :after s5k)
               (s4d :after s4m)
               (s5k :after s6f)
               (s6f :after s7f)
               (s7f :after s8c)
               (s8c :after s9f)
               (s9f :after s10t)
               (s10t :after s11k)
               (s11k :after s11s)
               (s11s :after s12f)
               (s12f :after s13d)
               (s13d :after s14a)
               (s14a :overlap s14j)
               (s14a :after s15b)
               (s15b :after s16f)
               (s16f :after s17s)
               (s17s :after s18f)
               (s18f :after s19f)
               (s19f :after s20f)
               (s20f :after s21f)
               (s21f :after s22f)
               (s22f :after s23p)
               (s23p :after s24k)
               (s24k :after s25f)
               (s25f :after s26k)
               (s26k :after s27d)
               (s27d :after s28p)
               (s28p :after s29f)
               (s29f :after s30f)
               (s30f :after s31j)
               (s31j :after s32k)
               (s32k :after s32s)
               (s32s :after s33b)
               (s33b :after s35k)
               (s35k :after s36d)
               (s36d :after s36b)
               (s36b :after s37k)
               (s37k :after s38f)
               (s38f :after s39f)
               (s39f :after s40k)
               (s33b :after s41k)
               (s41k :after s42d)
               (s42d :after s42b)
               (s42b :after s43k)
               (s43k :after s44m)
               (s44m :after s45f)
               (s45f :after s46d)
               (s46d :after s47k)
               (s47k :after s48k)
               (s48k :after s49k)
               (document-creation-time :overlap s34e)
               (document-creation-time :overlap s50j)
               (s50j :overlap s50d)
               (document-creation-time :overlap s51j)
               (document-creation-time :overlap s52n)
               (s52n :overlap s52t)
               (document-creation-time :overlap s52i)
               (document-creation-time :overlap s53r)
               (document-creation-time :overlap s54r)
               (document-creation-time :overlap s55r)
               (document-creation-time :overlap s56r)
               (document-creation-time :overlap s57i)
               (document-creation-time :overlap s58u)
               (document-creation-time :overlap s58r)
               (document-creation-time :overlap s59b)
               (document-creation-time :overlap s60i)
               (document-creation-time :overlap s61i)
               (document-creation-time :overlap s62i)
               (document-creation-time :overlap s63j)
               (s63j :after s63u)
               (document-creation-time :overlap s64f)
               (document-creation-time :overlap s65n)
               (document-creation-time :overlap s66n)
               (document-creation-time :overlap s67k)
               (s67k :after s67s)
               (document-creation-time :overlap s68h)
               (s68h :overlap s68d)
               (document-creation-time :overlap s69f)
               (document-creation-time :overlap s70i)
               (document-creation-time :overlap s71i)
               (document-creation-time :overlap s72i)
               (document-creation-time :overlap s73i)
               (document-creation-time :before s74e)
               (s74e :overlap s74d)
               (s74d :overlap s74b)
               (document-creation-time :before s74j)
               (s74j :overlap s74f)
               (document-creation-time :overlap s75i)
               (document-creation-time :overlap s76i)
               (document-creation-time :overlap s77b)
               (document-creation-time :before s78s)
               (s78s :after s78f)
               (s78s :overlap s78x)
               (document-creation-time :before s79d)
               (s78s :after s79d)
               (s79d :overlap s79x)
               (document-creation-time :before s80s)
               (s80d :overlap s80s)
               (document-creation-time :before s80d)
               (document-creation-time :before s81s)
               (s81d :contained s81s)
               (document-creation-time :before s81d)
               (document-creation-time :before s82s)
               (s82d :contained s82s)
               (document-creation-time :before s82d))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1d)
            (author :full-affirmative s1i)
            (author :full-affirmative s2z)
            (author :full-affirmative s3c)
            (author :full-affirmative s3v)
            (author :full-affirmative s3j)
            (author :full-affirmative s4m)
            (author :full-affirmative s4t)
            (s4t :full-affirmative s4d)
            (s4d :unspecified s4h)
            (s4h :unspecified s4f)
            (author :full-affirmative s5k)
            (author :full-affirmative s5f)
            (author :full-affirmative s6f)
            (author :full-affirmative s6c)
            (author :full-affirmative s6o)
            (author :full-affirmative s6i)
            (author :full-affirmative s6x)
            (author :full-affirmative s6z)
            (author :full-affirmative s6j)
            (author :full-affirmative s7f)
            (author :full-affirmative s7j)
            (author :full-affirmative s7e)
            (author :full-affirmative s8c)
            (author :full-affirmative s8y)
            (author :full-affirmative s8l)
            (author :full-affirmative s9f)
            (author :full-affirmative s9h)
            (author :full-affirmative s9s)
            (author :full-affirmative s10t)
            (author :full-affirmative s11k)
            (author :full-affirmative s11s)
            (author :full-affirmative s11i)
            (author :full-affirmative s12f)
            (author :full-affirmative s12i)
            (author :full-affirmative s12s)
            (author :full-affirmative s12d)
            (author :full-affirmative s13d)
            (author :full-affirmative s14a)
            (author :full-affirmative s14j)
            (author :full-affirmative s15b)
            (author :full-affirmative s16f)
            (author :full-affirmative s17s)
            (author :full-affirmative s17c)
            (author :full-affirmative s18f)
            (author :full-affirmative s18e)
            (author :full-affirmative s18d)
            (author :full-affirmative s19f)
            (author :full-affirmative s19e)
            (author :full-affirmative s20f)
            (author :full-affirmative s20i)
            (author :full-affirmative s20q)
            (author :full-affirmative s21f)
            (author :full-affirmative s21m)
            (author :full-affirmative s21c)
            (author :full-affirmative s21y)
            (author :full-affirmative s21j)
            (author :full-affirmative s22f)
            (author :full-affirmative s22t)
            (author :full-affirmative s23p)
            (author :full-affirmative s23d)
            (author :full-affirmative s23h)
            (author :full-affirmative s24k)
            (author :full-affirmative s25f)
            (author :full-affirmative s25i)
            (author :full-affirmative s25j)
            (author :full-affirmative s26k)
            (author :full-affirmative s26t)
            (author :full-affirmative s27d)
            (author :full-affirmative s27s)
            (author :full-affirmative s28p)
            (author :full-affirmative s28j)
            (author :full-affirmative s29f)
            (author :full-affirmative s29d)
            (author :full-affirmative s29j)
            (author :full-affirmative s30f)
            (author :full-affirmative s31j)
            (author :full-affirmative s31i)
            (author :full-affirmative s32k)
            (author :full-affirmative s32s)
            (author :full-affirmative s33b)
            (author :full-affirmative s33i)
            (author :full-affirmative s34e)
            (author :full-affirmative s34i)
            (author :full-affirmative s35k)
            (author :full-affirmative s35i)
            (author :full-affirmative s36d)
            (author :full-affirmative s36b)
            (author :full-affirmative s37k)
            (author :full-affirmative s37s)
            (author :full-affirmative s38f)
            (author :full-affirmative s39h)
            (author :full-affirmative s39s)
            (author :full-affirmative s39f)
            (author :full-affirmative s39i)
            (author :full-affirmative s39j)
            (author :full-affirmative s40k)
            (author :full-affirmative s41k)
            (author :full-affirmative s41i)
            (author :full-affirmative s42d)
            (author :full-affirmative s42b)
            (author :full-affirmative s43k)
            (author :full-affirmative s43s)
            (author :full-affirmative s44m)
            (author :full-affirmative s45h)
            (author :full-affirmative s45s)
            (author :full-affirmative s45f)
            (author :full-affirmative s45i)
            (author :full-affirmative s45j)
            (author :full-affirmative s46d)
            (author :full-affirmative s47k)
            (author :full-affirmative s48k)
            (author :full-affirmative s48i)
            (author :full-affirmative s48f)
            (author :full-affirmative s48s)
            (author :full-affirmative s48t)
            (author :full-affirmative s48v)
            (author :full-affirmative s48l)
            (author :full-affirmative s49i)
            (author :full-affirmative s49k)
            (author :full-affirmative s49h)
            (author :full-affirmative s49s)
            (author :full-affirmative s49j)
            (author :full-affirmative s50h)
            (author :full-affirmative s50d)
            (author :full-affirmative s50j)
            (author :full-affirmative s51j)
            (author :full-affirmative s51c)
            (author :full-affirmative s52p)
            (s52p :full-affirmative s52n)
            (s52n :unspecified s52t)
            (s52t :unspecified s52s)
            (author :full-affirmative s52i)
            (author :full-affirmative s52f)
            (author :full-affirmative s52h)
            (author :full-affirmative s52k)
            (author :full-affirmative s52m)
            (author :neutral-affirmative s53r)
            (s53r :unspecified s53g)
            (author :full-affirmative s53d)
            (author :neutral-affirmative s53h)
            (author :neutral-affirmative s54r)
            (s54r :unspecified s54m)
            (author :full-affirmative s54d)
            (author :neutral-affirmative s55r)
            (s55r :unspecified s55m)
            (author :full-affirmative s55d)
            (author :full-affirmative s55k)
            (author :neutral-affirmative s56r)
            (s56r :unspecified s56m)
            (author :full-affirmative s56d)
            (author :full-affirmative s56k)
            (author :full-affirmative s56i)
            (author :full-affirmative s57i)
            (author :full-affirmative s57q)
            (author :full-affirmative s57e)
            (author :full-affirmative s57u)
            (author :full-affirmative s58u)
            (author :neutral-affirmative s58r)
            (s58r :unspecified s58j)
            (s58j :unspecified s58h)
            (author :neutral-affirmative s58z)
            (s58z :unspecified s58f)
            (author :full-affirmative s58i)
            (author :full-affirmative s59b)
            (author :full-affirmative s59e)
            (author :full-affirmative s59i)
            (author :full-affirmative s59x)
            (author :full-affirmative s59y)
            (author :full-affirmative s59z)
            (author :full-affirmative s60i)
            (author :full-affirmative s60a)
            (author :full-affirmative s60c)
            (author :full-affirmative s60h)
            (author :full-affirmative s61i)
            (author :full-affirmative s61a)
            (author :full-affirmative s61h)
            (author :full-affirmative s61r)
            (s61r :unspecified s61c)
            (author :full-affirmative s61s)
            (author :full-affirmative s62i)
            (author :full-affirmative s62a)
            (author :full-affirmative s62d)
            (author :full-affirmative s62f)
            (author :full-affirmative s63j)
            (author :full-affirmative s63u)
            (author :full-affirmative s63c)
            (author :full-affirmative s64f)
            (author :full-affirmative s64c)
            (author :full-affirmative s64i)
            (author :full-affirmative s64o)
            (author :full-affirmative s64d)
            (author :full-affirmative s65p)
            (s65p :full-affirmative s65n)
            (s65n :unspecified s65f)
            (author :full-affirmative s65o)
            (author :full-affirmative s66p)
            (s66p :full-affirmative s66n)
            (s66n :unspecified s66c)
            (s66c :unspecified s66f)
            (author :full-affirmative s66d)
            (author :full-affirmative s67k)
            (author :full-affirmative s67s)
            (author :full-affirmative s68h)
            (author :full-affirmative s68j)
            (author :full-affirmative s68d)
            (author :full-affirmative s69f)
            (author :full-affirmative s69i)
            (author :full-affirmative s69k)
            (author :full-affirmative s69o)
            (author :full-affirmative s70i)
            (author :full-affirmative s70c)
            (author :full-affirmative s70t)
            (author :full-affirmative s70d)
            (author :full-affirmative s71i)
            (author :full-affirmative s71c)
            (author :full-affirmative s71b)
            (author :full-affirmative s71d)
            (author :full-affirmative s72i)
            (author :full-affirmative s72f)
            (author :full-affirmative s72c)
            (author :full-affirmative s73i)
            (author :full-affirmative s73f)
            (author :full-affirmative s73r)
            (author :neutral-affirmative s73p)
            (author :full-affirmative s73d)
            (author :full-affirmative s73j)
            (author :full-affirmative s74d)
            (author :full-affirmative s74i)
            (author :full-affirmative s74b)
            (author :full-affirmative s74f)
            (author :full-affirmative s75i)
            (author :full-affirmative s75h)
            (author :full-affirmative s75d)
            (author :full-affirmative s76i)
            (author :full-affirmative s76k)
            (author :full-affirmative s76c)
            (author :full-affirmative s77b)
            (author :full-affirmative s78s)
            (author :full-affirmative s78f)
            (author :full-affirmative s78i)
            (author :full-affirmative s79d)
            (author :full-affirmative s79p)
            (author :full-affirmative s79j)
            (author :full-affirmative s80s)
            (author :full-affirmative s80i)
            (author :full-affirmative s81s)
            (author :full-affirmative s82s)
            (author :full-affirmative s82y))
    :coref ((s2g :same-entity s34g)
            (s34g :same-entity s50g)
            (s50g :same-entity s58g)
            (s58g :same-entity s59g)
            (s59g :same-entity s69g)
            (s69g :same-entity s74g)
            (s74g :same-entity s75g)
            (s75g :same-entity s76g)
            (s76g :same-entity s77g)
            (s77g :same-entity s78t)
            (s78t :same-entity s79t)
            (s79t :same-entity s80t)
            (s2k :same-entity s3k)
            (s3k :same-entity s7k)
            (s7k :same-entity s10k)
            (s10k :same-entity s14k)
            (s14k :same-entity s16k)
            (s16k :same-entity s18k)
            (s18k :same-entity s19k)
            (s19k :same-entity s20k)
            (s20k :same-entity s23k)
            (s23k :same-entity s35p)
            (s35p :same-entity s40p)
            (s2j :same-entity s4k)
            (s4k :same-entity s5j)
            (s5j :same-entity s8k)
            (s8k :same-entity s12k)
            (s12k :same-entity s14p)
            (s14p :same-entity s21k)
            (s21k :same-entity s22k)
            (s22k :same-entity s27k)
            (s27k :same-entity s28q)
            (s28q :same-entity s29k)
            (s29k :same-entity s31k)
            (s31k :same-entity s41p)
            (s41p :same-entity s47p)
            (s5p :same-entity s8p)
            (s8p :same-entity s12p)
            (s12m :same-entity s13m)
            (s13m :same-entity s32m)
            (s32m :same-entity s33k)
            (s13p :same-entity s27p)
            (s27p :same-entity s29p)
            (s29p :same-entity s31p)
            (s31p :same-entity s32p)
            (s32p :same-entity s46p)
            (s46p :same-entity s47q)
            (s37p :same-entity s43p)
            (s39q :same-entity s46q)
            (s46q :same-entity s48p)
            (s25p :same-entity s26p)
            (s25q :same-entity s26q)
            (s23z :same-event s18z)
            (s37z :same-event s43z)
            (s43z :same-event s48z)
            (s48z :same-event s49b)
            (s35d :same-entity s41g)
            (s3s :same-entity s8i)
            (s8i :same-entity s14i)
            (s36i :same-entity s41g)
            (s9l :same-entity s35d)
            (s4t :same-entity s6t)
            (s6t :same-entity s10p)
            (s27h :same-entity s30p)
            (s30p :same-entity s36p)
            (s36p :same-entity s38p)
            (s11s :same-event s21c)
            (s3v :same-event s23d)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1g / game
        :name (s1n / name
            :op1 "《"
            :op2 "名"
            :op3 "侦探"
            :op4 "柯南"
            :op5 "&"
            :op6 "金田一"
            :op7 "少年"
            :op8 "之"
            :op9 "事件簿"
            :op10 "两"
            :op11 "大名"
            :op12 "侦探"
            :op13 "的"
            :op14 "相逢"
            :op15 "》"))
    :ARG2 (s1x / 游戏
        :quant 1
        :unit (s1x2 / 款)
        :ARG1-of (s1x3 / 开发-01
            :ARG0 (s1c2 / company
                :name (s1n3 / name
                    :op1 "南梦宫"
                    :op2 "万代"
                    :op3 "游戏"))
            :aspect performance)
        :ARG1-of (s1x4 / 发布-01
            :temporal (s1d2 / date-entity
                :year 2009
                :month 2
                :day 5)
            :place (s1c3 / country
                :name (s1n4 / name
                    :op1 "日本"))
            :aspect performance)
        :medium (s1p / product
            :name (s1n2 / name
                :op1 "任天堂"
                :op2 "DS")))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2x / 作为-02
    :ARG0 (s2a / and
        :op1 (s2i2 / individual-person
            :name (s2n / name
                :op1 "江户川"
                :op2 "柯南"))
        :op2 (s2i3 / individual-person
            :name (s2n2 / name
                :op1 "金田一")))
    :ARG1 (s2x2 / 主角)
    :ARG2 (s2x3 / 章节
        :mod (s2x4 / 每个)
        :part (s2x5 / 游戏
            :mod (s2x6 / 此)))
    :manner (s2x7 / 交替-01
        :ARG0 s2a
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x / 来到-01
    :ARG0 (s3x8 / 一行人
        :ARG2-of (s3i5 / include-91
            :ARG1 (s3a / and
                :op1 (s3i6 / individual-person
                    :name (s3n2 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s3i7 / individual-person
                    :name (s3n3 / name
                        :op1 "毛利"
                        :op2 "兰"))
                :op3 (s3i8 / individual-person
                    :name (s3n4 / name
                        :op1 "毛利"
                        :op2 "小五郎"))
                :op4 (s3i9 / individual-person
                    :name (s3n5 / name
                        :op1 "阿笠"
                        :op2 "博士"))
                :op5 (s3x9 / 等))
            :aspect state))
    :ARG1 (s3i2 / island
        :name (s3n / name
            :op1 "夕闇岛")
        :ARG1-of (s3i3 / identity-91
            :ARG2 (s3x3 / 胜地
                :place-of (s3x4 / 旅游-01
                    :aspect process))
            :aspect state))
    :purpose (s3x2 / 调查-01
        :ARG0 s3x8
        :ARG1 (s3x5 / 神隐
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3x6 / 现象
                    :mod (s3x7 / 不可思义))))
        :aspect performance)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4x / 遇上-01
        :ARG0 (s4p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4i5 / individual-person
            :name (s4n3 / name
                :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4x2 / 决定-01
        :ARG0 s4p
        :ARG1 (s4x3 / 协助-02
            :ARG0 s4p
            :ARG1 s4i5
            :ARG2 (s4x4 / 寻找-01
                :ARG1 (s4a / and
                    :op1 (s4i2 / individual-person
                        :name (s4n / name
                            :op1 "金田一"))
                    :op2 (s4i3 / individual-person
                        :name (s4n2 / name
                            :op1 "剑持勇")
                        :ARG1-of (s4i4 / identity-91
                            :ARG2 (s4x5 / 刑事)))
                    :ARG0-of (s4x6 / 神隐-00
                        :aspect performance))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 杀-01
        :ARG1 (s5i2 / individual-person
            :name (s5n / name
                :op1 "鸟羽"
                :op2 "美佐")
            :ARG1-of (s5h / have-rel-role-91
                :ARG2 (s5i5 / individual-person
                    :name (s5n2 / name
                        :op1 "金田一"))
                :ARG3 (s5x2 / 同学
                    :temporal (s5x3 / 中学))))
        :temporal (s5x4 / 期间
            :op1 (s5x5 / 寻找-01
                :ARG1 s5i5
                :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 发现-01
    :ARG0 (s6p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6x2 / 事件
        :quant (s6x4 / 很多)
        :ARG0-of (s6x5 / 奇怪-01
            :aspect state)
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6e / event
                :name (s6n / name
                    :op1 "另"
                    :op2 "一个"
                    :op3 "夕闇岛")
                :ARG1-of (s6x9 / 描述-01
                    :ARG0 (s6i3 / individual-person
                        :name (s6n2 / name
                            :op1 "金田一"))
                    :aspect state))
            :ARG2 (s6x6 / 惨剧
                :temporal (s6x10 / 前
                    :op1 (s6t / temporal-quantity
                        :quant 25
                        :unit (s6x11 / 年))))
            :ARG3 (s6x7 / 事件
                :ARG1-of (s6i4 / identity-91
                    :ARG2 (s6x12 / 自杀-01
                        :ARG0 (s6i5 / individual-person
                            :name (s6n3 / name
                                :op1 "一之濑"
                                :op2 "惠一"))
                        :aspect performance)))
            :ARG4 (s6x8 / 等)
            :aspect state))
    :temporal (s6x3 / 调查-01
        :ARG0 s6p
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 找出-01
        :ARG0 (s7i3 / individual-person
            :name (s7n / name
                :op1 "柯南"))
        :ARG1 (s7x2 / 真凶
            :ARG1-of (s7i4 / identity-91
                :ARG2 (s7i5 / individual-person
                    :name (s7n2 / name
                        :op1 "滨田"
                        :op2 "凉子"))
                :aspect state))
        :temporal (s7x3 / 最终)
        :mod (s7x4 / 成功)
        :aspect performance)
    :op2 (s7i2 / identity-91
        :ARG1 (s7x5 / 身份
            :possessor s7i4
            :ARG0-of (s7x6 / 真实-01
                :aspect state))
        :ARG2 (s7i6 / individual-person
            :name (s7n3 / name
                :op1 "一之濑"
                :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7i7 / individual-person
                    :name (s7n4 / name
                        :op1 "惠一"))
                :ARG3 (s7x7 / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8x / 来到-01
    :ARG0 (s8i2 / individual-person
        :name (s8n / name
            :op1 "金田一"))
    :ARG1 (s8i3 / island
        :name (s8n2 / name
            :op1 "夕闇岛"))
    :reason (s8x2 / 邀请-01
        :ARG0 (s8i4 / individual-person
            :name (s8n3 / name
                :op1 "鸟羽"
                :op2 "美佐"))
        :ARG1 s8i2
        :ARG2 (s8x3 / 来-01
            :ARG0 s8i2
            :ARG1 s8i3
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 发现-01
        :ARG0 (s9a / and
            :op1 (s9i2 / individual-person
                :name (s9n / name
                    :op1 "金田一"))
            :op2 (s9i3 / individual-person
                :name (s9n2 / name
                    :op1 "剑持"))
            :ARG0-of (s9x8 / 神隐-00
                :aspect performance))
        :ARG1 (s9h / have-location-91
            :ARG1 s9a
            :ARG2 (s9x2 / 岛屿
                :quant 1
                :unit (s9x3 / 个)
                :ARG0-of (s9x4 / 看似-01
                    :ARG1 (s9i4 / island
                        :name (s9n3 / name
                            :op1 "夕闇岛")
                        :temporal (s9x5 / 前
                            :op1 (s9t / temporal-quantity
                                :quant 25
                                :unit (s9x6 / 年)))
                        :ARG0-of (s9x7 / 即-02
                            :ARG2 (s9i6 / island
                                :name (s9n5 / name
                                    :op1 "另"
                                    :op2 "一个"
                                    :op3 "夕闇岛"))
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s9x9 / 却)))

# ::snt 10
# sentence level graph:
(s10x / 通信-00
    :ARG0 (s10p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG2 (s10i2 / individual-person
        :name (s10n / name
            :op1 "柯南"))
    :instrument (s10x4 / 徽章
        :mod (s10x5 / 通信-01
            :aspect process)
        :mod (s10x6 / 侦探)
        :ARG1-of (s10x7 / 捡回-01
            :ARG0 s10p
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11x / 杀-01
        :ARG1 (s11x3 / 男子
            :quant 1
            :unit (s11x4 / 名))
        :place (s11x5 / 图书馆)
        :temporal (s11x6 / 之后)
        :aspect performance)
    :op2 (s11x2 / 声称-01
        :ARG0 (s11x7 / 人
            :place (s11x8 / 岛上))
        :ARG1 (s11i2 / identity-91
            :ARG1 (s11x10 / 人
                :mod (s11x11 / 那)
                :unit (s11x12 / 个))
            :ARG2 (s11i3 / individual-person
                :name (s11n / name
                    :op1 "一之濑"
                    :op2 "惠一")
                :ARG1-of (s11i4 / identity-91
                    :ARG2 (s11x13 / 者
                        :ARG0-of (s11x14 / 掌权-01
                            :place (s11x15 / 岛上)
                            :aspect state))
                    :aspect state))
            :aspect state)
        :mod (s11x9 / 都)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12x / 发现-01
    :ARG0 (s12i2 / individual-person
        :name (s12n / name
            :op1 "金田一"))
    :ARG1 (s12i3 / identity-91
        :ARG1 (s12x2 / 真凶)
        :ARG2 (s12i4 / individual-person
            :ARG0-of (s12x3 / 声称-01
                :ARG1 (s12i5 / individual-person
                    :name (s12n2 / name
                        :op1 "鸟羽"
                        :op2 "美鹤")
                    :ARG1-of (s12i6 / identity-91
                        :ARG2 (s12x4 / 母亲
                            :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12i7 / individual-person
                                    :name (s12n3 / name
                                        :op1 "鸟羽"
                                        :op2 "美佐"))))
                        :aspect state))
                :aspect state))
        :aspect state)
    :manner (s12x5 / 调查-01
        :ARG0 s12i2
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13x / 带走-01
        :ARG0 (s13i2 / individual-person
            :name (s13n / name
                :op1 "日冲龙平")
            :ARG1-of (s13i4 / identity-91
                :ARG2 (s13x3 / 领袖
                    :mod (s13x4 / 矿工))
                :aspect state))
        :ARG1 (s13i3 / individual-person
            :name (s13n2 / name
                :op1 "美鹤"))
        :temporal (s13x2 / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 袭击-01
    :ARG1 (s14i2 / island
        :name (s14n / name
            :op1 "夕闇岛")
        :ARG1-of (s14x6 / 所在-01
            :ARG0 (s14i4 / individual-person
                :name (s14n3 / name
                    :op1 "柯南"))
            :aspect state))
    :instrument (s14x2 / 炸弹)
    :manner (s14x3 / 接连-01)
    :temporal (s14x5 / 破解-01
        :ARG0 (s14i3 / individual-person
            :name (s14n2 / name
                :op1 "金田一"))
        :ARG1 (s14x4 / 案件)
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15x / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15x2 / 轮船)
        :op2 (s15x3 / 餐厅
            :place (s15x5 / 海上))
        :op3 (s15x4 / 馆
            :topic (s15x7 / 数据
                :mod (s15x8 / 乡土))))
    :quant (s15x9 / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16x / 发现-01
    :ARG0 (s16i2 / individual-person
        :name (s16n / name
            :op1 "柯南"))
    :ARG1 (s16x2 / 矿坑
        :quant 1
        :unit (s16x3 / 个)
        :ARG1-of (s16x4 / 废弃-01
            :aspect state))
    :place (s16x5 / 下
        :op1 (s16x6 / 馆
            :topic (s16x7 / 资料
                :mod (s16x8 / 乡土))
            :ARG1-of (s16x9 / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 神隐-00
    :ARG0 (s17x2 / 团
        :part (s17x3 / 侦探
            :mod (s17x4 / 少年)))
    :temporal (s17x5 / 当晚)
    :temporal (s17x6 / 调查-01
        :ARG0 s17x2
        :ARG1 (s17x8 / 矿坑
            :ARG1-of (s17x9 / 废弃-01
                :aspect performance))
        :aspect activity)
    :mod (s17x7 / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "柯南"))
        :ARG1 (s18x4 / 尸体
            :possessor (s18a2 / and
                :op1 (s18i3 / individual-person
                    :name (s18n2 / name
                        :op1 "箍"
                        :op2 "山彻")
                    :ARG1-of (s18i5 / identity-91
                        :ARG2 (s18x5 / 记者
                            :ARG0-of (s18x6 / 调查-01
                                :ARG1 (s18x7 / 惨剧
                                    :temporal (s18x8 / 前
                                        :op1 (s18t / temporal-quantity
                                            :unit (s18x9 / 年)
                                            :quant 25)))
                                :aspect activity))))
                :op2 (s18i4 / individual-person
                    :name (s18n3 / name
                        :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91
                        :ARG2 s18i3
                        :ARG3 (s18x10 / 导师)))))
        :mod (s18x2 / 接连)
        :temporal (s18x3 / 之后)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18x11 / 附近
            :op1 s18x4)
        :ARG2 (s18x12 / 炸弹)
        :mod (s18x13 / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19x / 发现-01
    :ARG0 (s19i2 / individual-person
        :name (s19n / name
            :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19x4 / 事件
            :ARG1-of (s19i3 / identity-91
                :ARG2 (s19x6 / 袭击-01
                    :instrument (s19x7 / 炸弹)
                    :aspect performance)
                :aspect state))
        :ARG2 (s19x5 / 犯人
            :quant 2
            :unit (s19x8 / 个)
            :ARG1-of (s19i4 / identity-91
                :ARG2 (s19a / and
                    :op1 (s19x9 / 真凶)
                    :op2 (s19x10 / 者
                        :ARG0-of (s19x11 / 抄袭-01
                            :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19x2 / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20x / 找出-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "柯南"))
        :ARG1 (s20x4 / 者
            :ARG0-of (s20x5 / 抄袭-01
                :aspect performance)
            :ARG1-of (s20i3 / identity-91
                :ARG2 (s20i4 / individual-person
                    :name (s20n2 / name
                        :op1 "仓本"
                        :op2 "高史")
                    :ARG1-of (s20h2 / have-rel-role-91
                        :ARG2 (s20i7 / individual-person
                            :name (s20n3 / name
                                :op1 "木本"
                                :op2 "阳司")
                            :ARG1-of (s20x7 / 者
                                :ARG0-of (s20x8 / 掌权-01
                                    :aspect state
                                    :place (s20x9 / 上
                                        :op1 (s20x10 / 岛屿)))))
                        :ARG3 (s20x6 / 秘书)))
                :aspect state))
        :temporal (s20x3 / 最终)
        :aspect performance)
    :ARG2 (s20x2 / 掳走-01
        :ARG0 (s20x12 / 真凶
            :mod (s20x13 / 袭击-01
                :instrument (s20x14 / 炸弹)
                :aspect performance))
        :ARG1 s20i7
        :temporal (s20x11 / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 发现-01
        :ARG0 (s21i2 / individual-person
            :name (s21n / name
                :op1 "金田一"))
        :ARG1 (s21x3 / 女孩
            :ARG0-of (s21x4 / 失忆-00
                :reason (s21x5 / 目睹-01
                    :ARG0 s21x3
                    :ARG1 (s21x9 / 事件
                        :ARG1-of (s21i3 / identity-91
                            :ARG2 (s21x10 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect state)
                :aspect state)
            :quant 1
            :unit (s21x6 / 个))
        :place (s21x7 / 上
            :op1 (s21x8 / 海滩))
        :temporal (s21x11 / 后
            :op1 (s21x12 / 解决-01
                :ARG0 s21i2
                :ARG1 (s21x13 / 事件
                    :ARG1-of (s21i4 / identity-91
                        :ARG2 (s21x14 / 杀-01
                            :ARG1 (s21i5 / individual-person
                                :name (s21n2 / name
                                    :op1 "一之濑"
                                    :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op2 (s21x2 / 声称-01
        :ARG0 (s21x15 / 岛民)
        :ARG1 (s21i6 / identity-91
            :ARG1 (s21x16 / 者
                :ARG0-of (s21x17 / 死-01
                    :place (s21x18 / 事件
                        :mod (s21x19 / 该)
                        :ARG1-of (s21i7 / identity-91
                            :ARG2 (s21x20 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect performance))
            :ARG2 (s21x21 / 者
                :ARG0-of (s21x22 / 掌权-01
                    :aspect state)
                :mod (s21x23 / 另)
                :quant 1
                :unit (s21x24 / 个)
                :ARG1-of (s21i8 / identity-91
                    :ARG2 (s21i9 / individual-person
                        :name (s21n3 / name
                            :op1 "双叶"
                            :op2 "要"))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s21x25 / 都)))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22x / 找出-01
        :ARG0 (s22i2 / individual-person
            :name (s22n / name
                :op1 "金田一"))
        :ARG1 (s22i3 / individual-person
            :name (s22n2 / name
                :op1 "须永"
                :op2 "秀雄")
            :ARG1-of (s22i5 / identity-91
                :ARG2 (s22x6 / 真凶)
                :aspect state))
        :medium (s22x3 / 证词
            :ARG1 (s22i4 / implicit-predicate
                :ARG0 (s22x4 / 女孩
                    :ARG0-of (s22x5 / 失忆-00
                        :aspect state))))
        :aspect performance)
    :ARG2 (s22x2 / 逃走-01
        :ARG0 s22i3
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 参加-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "柯南"))
    :ARG1 (s23x2 / 宴会
        :ARG1-of (s23x3 / 举办-01
            :ARG0 (s23x4 / 者
                :ARG0-of (s23x5 / 掌权-01
                    :aspect state
                    :place (s23i3 / island
                        :name (s23n2 / name
                            :op1 "夕闇岛"))))
            :aspect performance))
    :purpose (s23x6 / 调查-01
        :ARG0 s23i2
        :ARG1 (s23x7 / 惨剧
            :temporal (s23x8 / 前
                :op1 (s23t / temporal-quantity
                    :quant 25
                    :unit (s23x9 / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 杀-01
    :ARG1 (s24a / and
        :op1 (s24i2 / individual-person
            :name (s24n / name
                :op1 "土田"
                :op2 "幸惠")
            :ARG1-of (s24h / have-rel-role-91
                :ARG2 (s24i4 / individual-person
                    :name (s24n3 / name
                        :op1 "土田"
                        :op2 "文子")
                    :ARG1-of (s24i5 / identity-91
                        :ARG2 (s24x4 / 者
                            :ARG0-of (s24x5 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x3 / 女儿)
                :aspect state))
        :op2 (s24i3 / individual-person
            :name (s24n2 / name
                :op1 "水川"
                :op2 "英二")
            :ARG1-of (s24h2 / have-rel-role-91
                :ARG2 (s24i6 / individual-person
                    :name (s24n4 / name
                        :op1 "水川"
                        :op2 "助吉")
                    :ARG1-of (s24i7 / identity-91
                        :ARG2 (s24x7 / 者
                            :ARG0-of (s24x8 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x6 / 儿子)
                :aspect state)))
    :place (s24x2 / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25x / 发现-01
        :ARG0 (s25i3 / individual-person
            :name (s25n / name
                :op1 "柯南"))
        :ARG1 (s25i4 / identity-91
            :ARG1 (s25x2 / 真凶)
            :ARG2 (s25i5 / individual-person
                :name (s25n2 / name
                    :op1 "土田"
                    :op2 "明美")
                :ARG1-of (s25h / have-rel-role-91
                    :ARG2 (s25i6 / individual-person
                        :name (s25n3 / name
                            :op1 "土田"
                            :op2 "文子"))
                    :ARG3 (s25x3 / 女儿)))
            :aspect state)
        :temporal (s25x4 / 最终)
        :aspect performance)
    :ARG2 (s25i2 / identity-91
        :ARG1 (s25x5 / 者
            :ARG0-of (s25x6 / 指使-01
                :ARG1 s25i5
                :aspect performance))
        :ARG2 (s25i7 / individual-person
            :name (s25n4 / name
                :op1 "浅见"
                :op2 "京太郎")
            :ARG1-of (s25i8 / identity-91
                :ARG2 (s25x8 / 真凶
                    :mod (s25x9 / 袭击-01
                        :instrument (s25x10 / 炸弹)
                        :aspect performance))
                :aspect state))
        :mod (s25x7 / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26x / 掳走-01
    :ARG0 (s26i2 / individual-person
        :name (s26n / name
            :op1 "浅见"
            :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26i3 / individual-person
            :name (s26n2 / name
                :op1 "土田"
                :op2 "文子"))
        :op2 (s26i4 / individual-person
            :name (s26n3 / name
                :op1 "水川"
                :op2 "助吉")))
    :temporal (s26x2 / 逃走-01
        :ARG0 s26i2
        :aspect activity)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27x / 带到-01
    :ARG0 (s27i2 / individual-person
        :name (s27n / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG1 (s27i3 / individual-person
        :name (s27n2 / name
            :op1 "金田一"))
    :ARG2 (s27x2 / 公馆
        :possessor (s27i4 / individual-person
            :name (s27n3 / name
                :op1 "三井"
                :op2 "镇长")))
    :temporal (s27x3 / 后
        :op1 (s27x4 / 侦破-01
            :ARG0 s27i3
            :ARG1 (s27x5 / 案件)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG2 (s28x / 包围-01
        :ARG0 (s28x2 / 矿工)
        :ARG1 (s28x3 / 公馆)
        :mod (s28x4 / 便)
        :temporal (s28x5 / 后
            :op1 (s28x6 / 进入-01
                :ARG0 (s28i2 / individual-person
                    :name (s28n / name
                        :op1 "金田一"))
                :ARG1 s28x3
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 发现-01
        :ARG0 (s29i2 / individual-person
            :name (s29n / name
                :op1 "金田一"))
        :ARG1 (s29x4 / 尸体
            :quant 1
            :unit (s29x5 / 具))
        :mod (s29x3 / 还)
        :aspect performance)
    :op2 (s29x2 / 声称-01
        :ARG0 (s29x6 / 人
            :ARG2-of (s29i6 / include-91
                :ARG1 (s29a / and
                    :op1 (s29i3 / individual-person
                        :name (s29n2 / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s29x7 / 等))))
        :ARG1 (s29i4 / identity-91
            :ARG1 (s29x8 / 者
                :ARG0-of (s29x9 / 死-01
                    :aspect performance))
            :ARG2 (s29i5 / individual-person
                :name (s29n3 / name
                    :op1 "三井"
                    :op2 "镇长")))
        :mod (s29x10 / 则)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30x / 发现-01
    :ARG0 (s30p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30i2 / individual-person
        :name (s30n / name
            :op1 "土田"
            :op2 "文子"))
    :mod (s30x2 / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 揭露-01
    :ARG0 (s31i2 / individual-person
        :name (s31n / name
            :op1 "金田一"))
    :ARG1 (s31i3 / identity-91
        :ARG1 (s31x3 / 真凶)
        :ARG2 (s31i4 / individual-person
            :name (s31n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :aspect state)
    :temporal (s31x2 / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32x / 困-01
        :ARG0 (s32i3 / individual-person
            :name (s32n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s32x4 / 人
            :ARG2-of (s32i5 / include-91
                :ARG1 (s32a / and
                    :op1 (s32i4 / individual-person
                        :name (s32n3 / name
                            :op1 "金田一"))
                    :op2 (s32x5 / 等))))
        :ARG2 (s32x6 / 中
            :op1 (s32x7 / 小屋
                :mod (s32x8 / 炸弹)))
        :aspect state
        :temporal (s32x9 / 随即))
    :op2 (s32x2 / 救出-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "鸟羽"
                :op2 "美鹤"))
        :ARG1 s32x4
        :mod (s32x3 / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 表明-01
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "鸟羽"
            :op2 "美鹤"))
    :ARG1 (s33i3 / identity-91
        :ARG1 s33i2
        :ARG2 (s33i4 / individual-person
            :name (s33n2 / name
                :op1 "鸟羽"
                :op2 "美悠")
            :ARG1-of (s33h / have-rel-role-91
                :ARG2 (s33i5 / individual-person
                    :name (s33n3 / name
                        :op1 "鸟羽"
                        :op2 "美佐"))
                :ARG3 (s33x3 / 姊姊)))
        :aspect state)
    :temporal (s33x2 / 之后)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34x2 / 游戏
        :mod (s34x4 / 此))
    :ARG2 (s34x3 / 结局
        :quant 2
        :unit (s34x5 / 个)
        :ARG1-of (s34i2 / identity-91
            :ARG2 (s34a / and
                :op1 (s34x6 / 结局
                    :topic (s34i3 / individual-person
                        :name (s34n / name
                            :op1 "柯南")))
                :op2 (s34x7 / 结局
                    :topic (s34i4 / individual-person
                        :name (s34n2 / name
                            :op1 "金田一"))))
            :mod (s34x8 / 分别-01)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 知道-01
    :ARG0 (s35i2 / individual-person
        :name (s35n / name
            :op1 "柯南"))
    :ARG1 (s35i3 / identity-91
        :ARG1 (s35i6 / island
            :name (s35n4 / name
                :op1 "另"
                :op2 "一个"
                :op3 "夕闇岛")
            :ARG1-of (s35x5 / 所谓-01
                :aspect state))
        :ARG2 (s35i5 / island
            :name (s35n3 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s35x2 / 结局
        :topic s35i2)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 来到-01
        :ARG0 (s36p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36i2 / island
            :name (s36n / name
                :op1 "日暮"
                :op2 "岛"))
        :reason (s36t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s36x2 / 破案-01
        :ARG0 (s36a2 / and
            :op1 s36p
            :op2 (s36i3 / individual-person
                :name (s36n2 / name
                    :op1 "金田一")))
        :manner (s36x3 / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37x / 杀掉-01
        :ARG1 (s37i2 / individual-person
            :name (s37n / name
                :op1 "熊田"
                :op2 "巡警"))
        :instrument (s37x2 / 炸弹)
        :temporal (s37x3 / 说出-01
            :ARG0 s37i2
            :ARG1 (s37x4 / 惨剧
                :temporal (s37x5 / 前
                    :op1 (s37t / temporal-quantity
                        :quant 25
                        :unit (s37x6 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38x / 发现-01
    :ARG0 (s38p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38x2 / 炸弹
        :quant (s38x6 / 大量))
    :mod (s38x3 / 还)
    :place (s38x4 / 矿坑
        :place (s38x5 / 地下))
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39x / 合作-01
        :ARG0 (s39x2 / 人
            :quant 2)
        :ARG1 (s39x3 / 侦破-01
            :ARG0 s39x2
            :ARG1 (s39x4 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s39x5 / 发现-01
        :ARG0 s39x2
        :ARG1 (s39i3 / identity-91
            :ARG1 (s39x6 / 真凶)
            :ARG2 (s39i4 / individual-person
                :name (s39n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39i2 / identity-91
        :ARG1 s39i4
        :ARG2 (s39i5 / individual-person
            :name (s39n2 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s39i6 / identity-91
                :ARG2 (s39x7 / 者
                    :ARG0-of (s39x8 / 掌权-01
                        :aspect state
                        :place (s39i7 / island
                            :name (s39n3 / name
                                :op1 "夕闇岛")))
                    :ARG1-of (s39h / have-degree-91
                        :ARG2 (s39x9 / 高)
                        :ARG3 (s39x10 / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40x / 击败-01
    :ARG0 (s40i2 / individual-person
        :name (s40n / name
            :op1 "柯南"))
    :ARG1 (s40i3 / individual-person
        :name (s40n2 / name
            :op1 "浅见"
            :op2 "京太郎"))
    :mod (s40x2 / 亦)
    :temporal (s40x3 / 之后)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41x / 知道-01
    :ARG0 (s41i2 / individual-person
        :name (s41n / name
            :op1 "金田一"))
    :ARG1 (s41i3 / identity-91
        :ARG1 (s41x3 / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41p / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41i4 / island
            :name (s41n2 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s41x2 / 结局
        :topic s41i2)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42x / 回到-01
        :ARG0 (s42p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42i2 / island
            :name (s42n / name
                :op1 "夕闇岛"))
        :reason (s42t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s42x2 / 破案-01
        :ARG0 (s42a2 / and
            :op1 s42p
            :op2 (s42i3 / individual-person
                :name (s42n2 / name
                    :op1 "柯南")))
        :manner (s42x3 / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43x / 杀掉-01
        :ARG1 (s43i2 / individual-person
            :name (s43n / name
                :op1 "熊田"
                :op2 "巡警"))
        :temporal (s43x2 / 说出-01
            :ARG0 s43i2
            :ARG1 (s43x3 / 惨剧
                :temporal (s43x4 / 前
                    :op1 (s43t / temporal-quantity
                        :quant 25
                        :unit (s43x5 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44x / 遇到-01
    :ARG0 (s44p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44i2 / individual-person
        :name (s44n / name
            :op1 "鸟羽"
            :op2 "美悠"))
    :mod (s44x2 / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 合作-01
        :ARG0 (s45x4 / 人
            :quant 2)
        :ARG1 (s45x2 / 侦破-01
            :ARG0 s45x4
            :ARG1 (s45x3 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s45x5 / 发现-01
        :ARG0 s45x4
        :ARG1 (s45i2 / identity-91
            :ARG1 (s45x6 / 真凶)
            :ARG2 (s45i3 / individual-person
                :name (s45n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45i4 / identity-91
        :ARG1 s45i3
        :ARG2 (s45i5 / individual-person
            :name (s45n3 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s45i6 / identity-91
                :ARG2 (s45x7 / 者
                    :ARG1-of (s45h / have-degree-91
                        :ARG2 (s45x9 / 高)
                        :ARG3 (s45x8 / 最))
                    :ARG0-of (s45x10 / 掌权-01
                        :aspect state
                        :place (s45i7 / island
                            :name (s45n2 / name
                                :op1 "夕闇岛"))))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46x / 带走-01
        :ARG0 (s46i2 / individual-person
            :name (s46n / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s46i3 / individual-person
            :name (s46n2 / name
                :op1 "日冲"
                :op2 "龙一"))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47x / 击败-01
    :ARG0 (s47i2 / individual-person
        :name (s47n / name
            :op1 "金田一"))
    :ARG1 (s47i3 / individual-person
        :name (s47n2 / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG0-of (s47x2 / 成功-01
        :aspect state)
    :temporal (s47x3 / 最终)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48x / 知道-01
    :ARG0 (s48x2 / 人
        :quant 2)
    :ARG1 (s48i2 / identity-91
        :ARG1 (s48x8 / 惨剧
            :temporal (s48x9 / 前
                :op1 (s48t / temporal-quantity
                    :quant 25
                    :unit (s48x10 / 年))))
        :ARG2 (s48c / consecutive
            :op1 (s48x7 / 找到-01
                :ARG1 (s48x11 / 金矿)
                :place (s48i3 / island
                    :name (s48n / name
                        :op1 "夕闇岛"))
                :aspect performance)
            :op2 (s48x5 / 杀掉-01
                :ARG0 (s48i4 / island
                    :name (s48n2 / name
                        :op1 "日暮"
                        :op2 "岛")
                    :ARG1-of (s48x16 / 领导-01
                        :ARG0 (s48i7 / individual-person
                            :name (s48n4 / name
                                :op1 "日冲"
                                :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48a2 / and
                    :op1 (s48x13 / 者
                        :ARG0-of (s48x15 / 掌权-01
                            :aspect state
                            :place s48i3))
                    :op2 (s48x14 / 居民
                        :ARG0-of (s48i6 / implicit-predicate
                            :ARG1 s48i3)))
                :quant (s48x12 / 全部)
                :aspect performance)
            :op3 (s48x4 / 抢-04
                :ARG0 s48i4
                :ARG1 s48x11
                :aspect performance)
            :op4 (s48x19 / 更改-01
                :ARG0 s48i4
                :ARG1 (s48x17 / 名称
                    :possessor s48n2)
                :aspect performance
                :end-state (s48i9 / island
                    :name (s48n5 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :temporal (s48x6 / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / identity-91
        :ARG1 (s49x2 / 人
            :ARG2-of (s49i8 / include-91
                :ARG1 (s49a2 / and
                    :op1 (s49i3 / individual-person
                        :name (s49n / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s49x3 / 等))))
        :ARG2 (s49x4 / 者
            :ARG0-of (s49x5 / 生还-01
                :aspect performance
                :place (s49i4 / island
                    :name (s49n2 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :op2 (s49x / 报复-01
        :ARG0 s49x2
        :ARG2 (s49x6 / 者
            :ARG0-of (s49x7 / 掌权-01
                :aspect state
                :place (s49i5 / island
                    :name (s49n3 / name
                        :op1 "日暮"
                        :op2 "岛")))
            :example (s49a3 / and
                :op1 (s49i6 / individual-person
                    :name (s49n4 / name
                        :op1 "日冲"
                        :op2 "龙一"))
                :op2 (s49x8 / 等)))
        :manner (s49x9 / 方式
            :ARG1-of (s49i7 / identity-91
                :ARG2 (s49x10 / 重现-01
                    :ARG1 (s49x11 / 惨剧
                        :temporal (s49x12 / 前
                            :op1 (s49t / temporal-quantity
                                :quant 25
                                :unit (s49x13 / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50h / have-reason-91
    :ARG1 (s50x / 发展-05
        :ARG0 (s50x9 / 主线
            :part (s50x8 / 故事
                :part s50x3))
        :manner (s50x10 / 形式
            :mod (s50x11 / 单线))
        :aspect performance)
    :ARG2 (s50x2 / 进行-04
        :ARG0 (s50x3 / 游戏
            :mod (s50x4 / 此))
        :manner (s50x5 / 形式
            :ARG1-of (s50i2 / identity-91
                :ARG2 (s50x6 / 小说
                    :mod (s50x7 / 视觉))
                :aspect state))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 进行-04
    :ARG0 (s51x2 / 游戏
        :quant (s51x3 / 大部分))
    :manner (s51x4 / 形式
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x5 / 侦查-01
                :aspect process)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x4 / 选择-01
        :ARG0 (s52x2 / 玩家)
        :ARG1 (s52x22 / 指令)
        :aspect performance
        :manner (s52x / 需要-02
            :ARG0 s52x2
            :ARG2 (s52x3 / 触-01
                :ARG0 s52x2
                :ARG1 (s52x5 / 荧幕)
                :manner (s52x6 / 轻)
                :aspect performance)
            :aspect state))
    :op2 (s52i2 / identity-91
        :ARG1 (s52x7 / 指令)
        :ARG2 (s52a3 / and
            :op1 (s52x8 / 指令
                :purpose (s52x9 / 对话-01
                    :aspect process))
            :op2 (s52x10 / 指令
                :purpose (s52x14 / 移动-01
                    :aspect process))
            :op3 (s52x11 / 指令
                :purpose (s52x15 / 调查-01
                    :aspect process))
            :op4 (s52x12 / 指令
                :purpose (s52x16 / 检查-01
                    :ARG1 (s52x18 / 词
                        :mod (s52x19 / 关键))
                    :aspect process))
            :op5 (s52x13 / 指令
                :mod (s52x17 / 特别)))
        :aspect state
        :mod (s52x21 / 分别))
    :topic (s52x20 / 侦查-01
        :aspect performance))

# ::snt 53
# sentence level graph:
(s53x / 让-02
    :ARG0 (s53x2 / 指令
        :purpose (s53x3 / 对话-01
            :aspect process))
    :ARG1 (s53x4 / 玩家)
    :ARG2 (s53a / and
        :op1 (s53x5 / 沟通-01
            :ARG0 s53x4
            :ARG1 (s53x7 / 角色
                :mod (s53x8 / 不同)
                :refer-number plural)
            :aspect performance)
        :op2 (s53x6 / 获取-01
            :ARG0 s53x4
            :ARG1 (s53a2 / and
                :op1 (s53x9 / 信息)
                :op2 (s53x10 / 意见)
                :mod (s53x12 / 一定))
            :aspect performance))
    :aspect state)

# ::snt 54
# sentence level graph:
(s54x / 让-02
    :ARG0 (s54x2 / 指令
        :purpose (s54x3 / 移动-01
            :aspect process))
    :ARG1 (s54x4 / 玩家)
    :ARG2 (s54x5 / 移动-01
        :ARG0 s54x4
        :goal (s54x6 / 地点
            :mod (s54x7 / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55x / 让-02
    :ARG0 (s55x2 / 指令
        :purpose (s55x5 / 调查-01
            :aspect process))
    :ARG1 (s55x3 / 玩家)
    :ARG2 (s55x4 / 调查-01
        :ARG0 s55x3
        :ARG1 (s55x6 / 事物
            :ARG0-of (s55x7 / 可疑-01
                :aspect state)
            :place (s55x8 / 地
                :ARG1-of (s55x9 / 所在-01
                    :ARG0 s55x3
                    :aspect state)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56x / 让-02
    :ARG0 (s56x2 / 指令
        :purpose (s56x5 / 检查-01
            :ARG1 (s56x6 / 词
                :mod (s56x7 / 关键))
            :aspect process))
    :ARG1 (s56x3 / 玩家)
    :ARG2 (s56x4 / 检查-01
        :ARG1 (s56x8 / 词
            :mod (s56x9 / 关键)
            :ARG1-of (s56x10 / 得-01
                :ARG0 s56x3
                :aspect performance)
            :ARG1-of (s56i2 / identity-91
                :ARG2 (s56a / and
                    :op1 (s56x11 / 证据)
                    :op2 (s56x12 / 证言)
                    :op3 (s56x13 / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i2 / identity-91
    :ARG1 (s57x / 指令
        :mod (s57x2 / 特别))
    :ARG2 (s57a / and
        :op1 (s57x3 / 指令
            :ARG0-of (s57x5 / 启动-01
                :ARG1 (s57x6 / 对决-01
                    :ARG0 (s57a2 / and
                        :op1 (s57x7 / 主角)
                        :op2 (s57x8 / 真凶))
                    :aspect performance)
                :aspect performance))
        :op2 (s57x4 / 使用-01
            :ARG1 (s57x9 / 徽章
                :purpose (s57x10 / 通信-00
                    :aspect process))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58x / 让-02
    :ARG0 (s58x2 / 系统
        :part (s58x3 / 词
            :mod (s58x4 / 关键))
        :ARG1-of (s58x5 / 使用-01
            :ARG0 (s58x6 / 游戏
                :mod (s58x7 / 此))
            :aspect state))
    :ARG1 (s58a / and
        :op1 (s58x8 / 结合-02
            :ARG0 (s58x12 / 玩家)
            :ARG1 (s58x9 / 词
                :mod (s58x10 / 关键)
                :mod (s58x11 / 相关))
            :ARG2 (s58x13 / 词
                :mod (s58x14 / 关键)
                :mod (s58x15 / 新)
                :quant 1
                :unit (s58x16 / 个))
            :aspect performance
            :modal-predicate s58x)
        :op2 (s58x18 / 检查-01
            :ARG0 s58x12
            :ARG1 (s58x19 / 词
                :mod (s58x20 / 关键)
                :ARG1-of (s58x22 / 得-01
                    :ARG0 s58x12
                    :aspect performance))
            :aspect performance))
    :aspect state)

# ::snt 59
# sentence level graph:
(s59x / 包含-01
    :ARG0 (s59x15 / 游戏
        :mod (s59x16 / 此))
    :ARG1 (s59x4 / 调查
        :ARG1-of (s59i2 / identity-91
            :ARG2 (s59a2 / and
                :op1 (s59x5 / 调查
                    :instrument (s59x6 / 俯视图))
                :op2 (s59x7 / 调查
                    :mod (s59x8 / 3d))
                :op3 (s59x9 / 调查
                    :instrument (s59x10 / 笔记)))
            :mod (s59x11 / 分别)
            :aspect state)
        :manner (s59x12 / 形式
            :unit (s59x13 / 种)
            :quant 3)
        :ARG0-of (s59x14 / 特殊-01
            :aspect state))
    :aspect state
    :mod (s59x3 / 还)
    :ARG1-of (s59s / subtract-91
        :ARG2 (s59t / thing
            :refer-number singular
            :refer-person 3rd)))

# ::snt 60
# sentence level graph:
(s60i2 / identity-91
    :ARG1 (s60x / 调查
        :instrument (s60x2 / 俯视图))
    :ARG2 (s60x3 / 调查-01
        :ARG1 (s60x5 / 地
            :ARG1-of (s60x6 / 所在-01
                :ARG0 (s60a / and
                    :op1 (s60x7 / 人
                        :ARG0-of (s60x9 / 不同-01
                            :aspect state))
                    :op2 (s60x8 / 物
                        :ARG0-of s60x9))
                :temporal (s60x10 / 发生-01
                    :ARG0 (s60x11 / 凶案)
                    :aspect performance)
                :aspect state))
        :instrument (s60x4 / 俯视图)
        :aspect endeavor)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i2 / identity-91
    :ARG1 (s61x / 调查
        :mod (s61x2 / 3d))
    :ARG2 (s61h / have-reason-91
        :ARG1 (s61x3 / 让-02
            :ARG1 (s61x8 / 检查-01
                :ARG0 (s61x9 / 玩家)
                :ARG1 (s61x10 / 部分
                    :mod (s61x11 / 每个)
                    :part (s61x12 / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61x4 / 显示-01
            :ARG1 (s61x7 / 证物)
            :manner (s61x5 / 形式
                :mod (s61x6 / 立体))
            :aspect performance))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i2 / identity-91
    :ARG1 (s62x / 调查
        :instrument (s62x2 / 笔记))
    :ARG2 (s62a / and
        :op1 (s62x3 / 检查-01
            :ARG1 (s62x5 / 物品)
            :aspect performance)
        :op2 (s62x4 / 填写-01
            :ARG1 (s62x6 / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63x / 进入-01
    :ARG0 (s63x2 / 游戏)
    :ARG1 (s63x3 / 阶段
        :temporal-of (s63x4 / 解决-01
            :aspect process))
    :temporal (s63x5 / 后
        :op1 (s63x6 / 使用-01
            :ARG0 (s63x7 / 玩家)
            :ARG1 (s63x8 / 指令
                :ARG0-of (s63x9 / 特别-01
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64x / 分为-01
    :ARG1 (s64x2 / 阶段
        :temporal-of (s64x4 / 解决-01
            :aspect process))
    :ARG2 (s64x3 / 部分
        :quant 2
        :ARG1-of (s64i2 / identity-91
            :ARG2 (s64a / and
                :op1 (s64x9 / 组织-01
                    :ARG1 (s64x10 / 概念图)
                    :aspect performance)
                :op2 (s64x6 / 对峙-01
                    :ARG0 (s64a2 / and
                        :op1 (s64i3 / implicit-argument)
                        :op2 (s64x5 / 犯人))
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65x / 需要-02
    :ARG0 (s65x2 / 玩家)
    :ARG1 (s65x3 / 放置-01
        :ARG1 (s65x6 / 词
            :mod (s65x7 / 关键)
            :mod (s65x8 / 不同))
        :place (s65x9 / 位置
            :mod (s65x10 / 不同)
            :part (s65x11 / 概念图))
        :aspect performance)
    :temporal (s65x4 / 组织-02
        :ARG0 s65x2
        :ARG1 (s65x5 / 概念图)
        :aspect performance)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66x / 需要-02
    :ARG0 (s66x2 / 玩家)
    :ARG2 (s66x3 / 出示-01
        :ARG0 s66x2
        :ARG1 (s66x6 / 证物
            :mod (s66x7 / 不同))
        :purpose (s66x8 / 反驳-01
            :ARG0 s66x2
            :ARG1 (s66x9 / 自辩
                :ARG1-of (s66i2 / implicit-argument))
            :aspect performance)
        :aspect performance)
    :topic (s66x4 / 对峙-01
        :ARG0 (s66a / and
            :op1 s66x2
            :op2 (s66x10 / 玩家))
        :aspect performance)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67x / 扣减-00
    :ARG1 (s67x2 / 生命条
        :possessor s67x4)
    :temporal (s67x3 / 出示-01
        :ARG0 (s67x4 / 玩家)
        :ARG1 (s67x5 / 关键词
            :mod (s67x6 / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68x / 结束-01
        :ARG1 (s68x2 / 游戏)
        :aspect performance)
    :ARG2 (s68x3 / 下跌-02
        :ARG0 (s68x4 / 生命条)
        :ARG1 (s68e / energy-quantity
            :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69x / 附设-01
    :ARG0 (s69x2 / 游戏
        :mod (s69x4 / 此))
    :ARG1 (s69x3 / 游戏
        :quant (s69x6 / 不少)
        :mod (s69x7 / 小)
        :ARG0-of (s69x8 / 包括-01
            :ARG1 (s69a / and
                :op1 (s69x9 / 游戏
                    :topic (s69x13 / 足球))
                :op2 (s69x10 / 游戏
                    :topic (s69x14 / 滑板))
                :op3 (s69x11 / 游戏
                    :topic (s69x15 / 拆除-01
                        :ARG1 (s69x16 / 炸弹
                            :mod (s69x17 / 定时))
                        :aspect process))
                :op4 (s69x12 / 游戏
                    :topic (s69x18 / 解除-01
                        :ARG1 (s69x19 / 锁)
                        :aspect process)))
            :aspect state))
    :mod (s69x5 / 亦)
    :aspect state)

# ::snt 70
# sentence level graph:
(s70i2 / identity-91
    :ARG1 (s70x / 游戏
        :topic (s70x3 / 足球))
    :ARG2 (s70x2 / 控制-01
        :ARG1 (s70i3 / individual-person
            :name (s70n / name
                :op1 "柯南")
            :ARG0-of (s70x4 / 踢-01
                :ARG1 (s70x5 / 足球)
                :goal (s70x6 / 上
                    :op1 (s70x7 / 标靶))
                :aspect performance))
        :purpose (s70x8 / 得分-00
            :ARG0 s70i3
            :aspect performance)
        :temporal (s70x9 / 内
            :op1 (s70x10 / 时间
                :mod (s70x11 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i2 / identity-91
    :ARG1 (s71x / 游戏
        :topic (s71x2 / 滑板))
    :ARG2 (s71x3 / 控制-01
        :ARG1 (s71i3 / individual-person
            :name (s71n / name
                :op1 "柯南")
            :ARG0-of (s71x4 / 避过-01
                :ARG1 (s71x6 / 障碍物)
                :aspect performance)
            :ARG0-of (s71x5 / 到达-01
                :ARG0 s71i3
                :ARG1 (s71x8 / 终点)
                :temporal (s71x7 / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i2 / identity-91
    :ARG1 (s72x6 / 游戏
        :topic (s72x7 / 拆除-01
            :ARG1 (s72x8 / 炸弹
                :mod (s72x9 / 定时))
            :aspect process))
    :ARG2 (s72x / 拆除-01
        :ARG1 (s72x2 / 炸弹)
        :temporal (s72x3 / 内
            :op1 (s72x4 / 时间
                :mod (s72x5 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i2 / identity-91
    :ARG1 (s73x / 游戏
        :topic (s73x2 / 解除-01
            :ARG1 (s73x3 / 锁)
            :aspect process))
    :ARG2 (s73x4 / 重组-01
        :ARG1 (s73x9 / 轨道)
        :cause-of (s73c / consecutive
            :op1 (s73x5 / 通过-02
                :ARG0 (s73x10 / 球)
                :ARG1 (s73x11 / 轨道)
                :aspect performance)
            :op2 (s73x6 / 到达-01
                :ARG0 s73x10
                :ARG1 (s73x12 / 终点)
                :aspect performance))
        :purpose (s73x7 / 解除-01
            :ARG1 (s73x8 / 锁)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74x / 宣布-01
        :ARG0 (s74c / company
            :name (s74n / name
                :op1 "NAMCO"
                :op2 "BANDAI"
                :op3 "Games"
                :op4 "Inc"
                :op5 "."))
        :ARG1 (s74i2 / identity-91
            :ARG1 (s74x7 / 游戏
                :mod (s74x8 / 此))
            :ARG2 (s74x9 / 游戏
                :topic (s74x10 / 解谜)
                :topic (s74x11 / 冒险)
                :quant 1
                :unit (s74x12 / 个)
                :medium (s74p / product
                    :name (s74n3 / name
                        :op1 "任天堂"
                        :op2 "DS")))
            :aspect state)
        :aspect performance
        :temporal (s74d / date-entity
            :year 2008
            :month 11
            :day 28))
    :op2 (s74x2 / 表示-01
        :ARG0 s74c
        :ARG1 (s74a2 / and
            :op1 (s74x13 / 发布-01
                :ARG1 (s74s / s74i2)
                :temporal (s74d2 / date-entity
                    :year 2009
                    :month 2
                    :day 5)
                :aspect performance)
            :op2 (s74i3 / identity-91
                :ARG1 (s74x14 / 价格
                    :possessor s74s)
                :ARG2 (s74m / monetary-quantity
                    :value 5040
                    :unit (s74x15 / 円)
                    :ARG2-of (s74i4 / include-91
                        :ARG1 (s74x16 / 税)))
                :aspect state))
        :aspect performance)
    :place (s74x3 / 招待会
        :unit (s74x4 / 个)
        :quant 1
        :mod (s74x5 / 新闻
            :mod (s74x6 / 游戏))))

# ::snt 75
# sentence level graph:
(s75i2 / identity-91
    :ARG1 (s75x / 游戏
        :mod (s75x3 / 此))
    :ARG2 (s75x2 / 游戏
        :place-of (s75x4 / 合作-01
            :ARG0 (s75a / and
                :op1 (s75i6 / individual-person
                    :name (s75n3 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s75i5 / individual-person
                    :name (s75n2 / name
                        :op1 "金田一"))
                :ARG1-of (s75i4 / identity-91
                    :ARG2 (s75x6 / 名侦探
                        :part (s75x7 / 界
                            :mod (s75x8 / 漫画
                                :mod (s75x9 / 推理-01
                                    :aspect process)))
                        :mod (s75x10 / 大)
                        :quant 2)
                    :aspect state))
            :aspect performance
            :ord (s75o / ordinal-entity
                :value 1)
            :place (s75x5 / 游戏
                :medium (s75p / product
                    :name (s75n / name
                        :op1 "NDS")))))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i2 / identity-91
    :ARG1 (s76x / 游戏
        :mod (s76x2 / 此))
    :ARG2 (s76x3 / 游戏
        :mod (s76x4 / 纪念-01
            :ARG1 (s76x5 / 周年
                :age 50
                :duration-of (s76b / before
                    :op1 (s76x6 / 创刊-01
                        :ARG0 (s76a / and
                            :op1 (s76m / magazine
                                :name (s76n / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Sunday"))
                            :op2 (s76m2 / magazine
                                :name (s76n2 / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Magazine")))
                        :aspect performance)))
            :aspect process))
    :aspect state
    :mod (s76x7 / 亦))

# ::snt 77
# sentence level graph:
(s77x / 不错-01
    :ARG0 (s77x2 / 销量
        :mod (s77x3 / 游戏
            :mod (s77x4 / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78x / 售出-01
        :ARG1 (s78x2 / 游戏
            :unit (s78x3 / 套)
            :quant 24470)
        :mod (s78x4 / 共)
        :temporal (s78x12 / 星期
            :quant 1
            :unit (s78x13 / 个)
            :duration-of (s78x14 / 后
                :op1 (s78x15 / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i2 / identity-91
        :ARG1 (s78x5 / 游戏
            :mod (s78x6 / 此))
        :ARG2 (s78x7 / 游戏
            :mod-of (s78x8 / 销量
                :ARG1-of (s78h2 / have-degree-91
                    :ARG2 (s78x9 / 高)
                    :ARG3 (s78o / ordinal-entity
                        :value 6))
                :temporal s78x12))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79x / 下降-02
        :ARG0 (s79x2 / 销量
            :mod (s79t / thing
                :refer-number singular
                :refer-person 3rd))
        :ARG1 (s79x3 / 游戏
            :quant 13753
            :unit (s79x4 / 套))
        :temporal (s79x6 / 星期
            :quant 1
            :unit (s79x7 / 个)
            :ARG1-of (s79x8 / 接着-01
                :aspect state))
        :aspect state)
    :op2 (s79x5 / 排行-01
        :ARG0 s79x2
        :ARG1 (s79o / ordinal-entity
            :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80x / 售出-01
        :ARG1 (s80x2 / 游戏
            :quant 19973
            :unit (s80x3 / 套))
        :mod (s80x4 / 共)
        :temporal (s80x8 / 星期
            :ord (s80o2 / ordinal-entity
                :value 2)
            :temporal (s80d / date-entity
                :year 2009
                :month 2))
        :aspect performance)
    :op2 (s80i2 / identity-91
        :ARG1 (s80x5 / 游戏
            :mod (s80x6 / 此))
        :ARG2 (s80x7 / 游戏
            :mod-of (s80x9 / 销量
                :ARG1-of (s80h / have-degree-91
                    :ARG2 (s80x10 / 高)
                    :ARG3 (s80o / ordinal-entity
                        :value 6))))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81x / 售出-01
    :ARG1 (s81x2 / 游戏
        :quant 73939
        :unit (s81x3 / 套))
    :place (s81c / country
        :name (s81n / name
            :op1 "日本"))
    :mod (s81x4 / 已)
    :temporal (s81x5 / 截至
        :op1 (s81d / date-entity
            :year 2009
            :month 12
            :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82x / 售出-01
    :ARG1 (s82x2 / 逾-01
        :ARG1 (s82x3 / 游戏
            :quant 80000
            :unit (s82x4 / 套))
        :aspect state)
    :place (s82c / country
        :name (s82n / name
            :op1 "日本"))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1d2 :overlap s1x4)
        (s1x4 :overlap s1i2)
        (s1x4 :before s1x3)
        (document-creation-time :before s1d2)
        (document-creation-time :overlap s2x)
        (s2x :overlap s2x7)
        (document-creation-time :before s3x)
        (s3x :overlap s3x2)
        (s3x :after s4x)
        (s4x :after s4x2)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x4)
        (s4x4 :before s4x6)
        (s4x4 :overlap s5x5)
        (s5x5 :contained s5x)
        (s3x2 :overlap s6x3)
        (s6x3 :contained s6x)
        (s6x :overlap s6x5)
        (s6x5 :overlap s6i2)
        (s6i2 :overlap s6x9)
        (s6i2 :before s6x12)
        (s6x :after s7x)
        (s7x :overlap s7i2)
        (s7i2 :overlap s7x6)
        (document-creation-time :before s8x)
        (s8x :before s8x2)
        (s8x :overlap s8x3)
        (s8x :after s9x)
        (s9x :overlap s9h)
        (s9h :overlap s9x4)
        (s9x4 :overlap s9x7)
        (s9x :overlap s9x8)
        (s9x :after s10x)
        (s10x :before s10x7)
        (s10x :after s11x)
        (s11x :after s11x2)
        (s11x2 :overlap s11i2)
        (s11x2 :after s12x)
        (s12x :overlap s12i3)
        (s12i3 :overlap s12x3)
        (s12x :before s12x5)
        (s12x :after s13x)
        (s12x :overlap s14x5)
        (s14x :overlap s14x5)
        (s14x :overlap s14x6)
        (s14x :after s15x)
        (s15x :after s16x)
        (s16x :after s16x4)
        (s16x :before s16x9)
        (s16x :after s17x)
        (s17x6 :contained s17x)
        (s17x6 :overlap s17x9)
        (s17x :after s18x)
        (s18x :overlap s18e)
        (s18x :before s18x6)
        (s18x :after s19x)
        (s19x :overlap s19e)
        (s19e :overlap s19i3)
        (s19i3 :before s19x6)
        (s19i3 :overlap s19i4)
        (s19i4 :before s19x11)
        (s19x :after s20x)
        (s20x :before s20x5)
        (s20x :overlap s20i3)
        (s20i3 :overlap s20x8)
        (s20x :after s20x2)
        (s20x2 :before s20x13)
        (s14x5 :overlap s21x12)
        (s21x :overlap s21x4)
        (s21x4 :overlap s21x5)
        (s21x5 :before s21x10)
        (s21x :before s21x12)
        (s21x :overlap s21x2)
        (s21x2 :before s21x17)
        (s21x17 :overlap s21x20)
        (s21x2 :overlap s21x22)
        (s21x2 :after s22x)
        (s22x :overlap s22i5)
        (s22x :overlap s22x5)
        (s22x :after s22x2)
        (document-creation-time :before s23x)
        (s23x :overlap s23x3)
        (s23x3 :overlap s23x5)
        (s23x :overlap s23x6)
        (s23x :after s24x)
        (s24x :overlap s24x5)
        (s24x :overlap s24x8)
        (s24x :after s25x)
        (s25x :overlap s25i4)
        (s25x :overlap s25i2)
        (s25i2 :before s25x6)
        (s25i2 :before s25x9)
        (s25x :after s26x)
        (s26x :overlap s26x2)
        (s22x :after s27x)
        (s27x :before s27x4)
        (s27x :after s28x)
        (s28x :before s28x6)
        (s28x6 :after s29x)
        (s29x :after s29x2)
        (s29x2 :before s29x9)
        (s29x :after s30x)
        (s30x :after s31x)
        (s31x :after s32x)
        (s32x :after s32x2)
        (s32x2 :after s33x)
        (document-creation-time :overlap s34e)
        (document-creation-time :before s35x)
        (s35x :overlap s35i3)
        (s35x :overlap s35x5)
        (s35x :after s36x)
        (s36x :after s36x2)
        (s36x :after s37x)
        (s37x :before s37x3)
        (s37x :after s38x)
        (s38x :overlap s39x)
        (s39x :overlap s39x3)
        (s39x :overlap s39x5)
        (s39x5 :overlap s39i3)
        (s39x5 :overlap s39i2)
        (s39x5 :overlap s39x8)
        (s39x5 :after s40x)
        (document-creation-time :before s41x)
        (s41x :overlap s41i3)
        (s41x :after s42x)
        (s42x :after s42x2)
        (s42x :after s43x)
        (s43x :before s43x2)
        (s43x :after s44x)
        (s44x :overlap s45x)
        (s45x :overlap s45x2)
        (s45x :overlap s45x5)
        (s45x5 :overlap s45i2)
        (s45x5 :overlap s45i4)
        (s45i4 :overlap s45x10)
        (s45x5 :after s46x)
        (s46x :after s47x)
        (s47x :overlap s47x2)
        (document-creation-time :before s48x)
        (s48x :before s48x7)
        (s48x7 :after s48x5)
        (s48x5 :overlap s48x16)
        (s48x5 :overlap s48x15)
        (s48x5 :after s48x4)
        (s48x4 :after s48x19)
        (document-creation-time :before s49x5)
        (s49x5 :after s49x)
        (s49x :overlap s49x7)
        (s49x :overlap s49x10)
        (document-creation-time :overlap s50x)
        (s50x :overlap s50x2)
        (s50x2 :overlap s51x)
        (document-creation-time :overlap s52x)
        (s52x :overlap s52x3)
        (s52x :overlap s52x4)
        (s52x :overlap s52x20)
        (document-creation-time :overlap s53x)
        (s53x :overlap s53x5)
        (s53x :overlap s53x6)
        (document-creation-time :overlap s54x)
        (s54x :overlap s54x5)
        (document-creation-time :overlap s55x)
        (s55x :overlap s55x4)
        (s55x4 :overlap s55x7)
        (s55x4 :overlap s55x9)
        (document-creation-time :overlap s56x)
        (s56x :overlap s56x4)
        (s56x4 :before s56x10)
        (s57i2 :overlap s57x5)
        (s57x5 :overlap s57x7)
        (s57i2 :overlap s57x4)
        (s57x4 :overlap s57x10)
        (document-creation-time :overlap s57i2)
        (document-creation-time :overlap s58x)
        (s58x :overlap s58x5)
        (s58x :overlap s58x8)
        (s58x18 :before s58x22)
        (document-creation-time :overlap s59x)
        (s59x :overlap s59x14)
        (document-creation-time :overlap s60x3)
        (s60x3 :overlap s60x6)
        (s60x6 :overlap s60x9)
        (s60x3 :before s60x10)
        (document-creation-time :overlap s61x3)
        (s61x8 :overlap s61x4)
        (document-creation-time :overlap s62x3)
        (s62x3 :overlap s62x4)
        (document-creation-time :overlap s63x)
        (s63x :before s63x6)
        (s63x6 :overlap s63x9)
        (document-creation-time :overlap s64x)
        (s64x :overlap s64x9)
        (s64x :overlap s64x6)
        (document-creation-time :overlap s65x)
        (s65x :overlap s65x3)
        (s65x :overlap s65x4)
        (document-creation-time :overlap s66x)
        (s66x :overlap s66x3)
        (s66x3 :overlap s66x8)
        (s66x :overlap s66x4)
        (document-creation-time :overlap s67x)
        (s67x :before s67x3)
        (document-creation-time :overlap s68x3)
        (s68x :before s68x3)
        (document-creation-time :overlap s69x)
        (s69x :overlap s69x8)
        (document-creation-time :overlap s70i2)
        (s70i2 :overlap s70x4)
        (s70x4 :after s70x8)
        (document-creation-time :overlap s71i2)
        (s71i2 :overlap s71x3)
        (s71x3 :overlap s71x4)
        (s71x4 :overlap s71x5)
        (document-creation-time :overlap s72i2)
        (s72i2 :overlap s72x)
        (document-creation-time :overlap s73i2)
        (s73i2 :overlap s73x4)
        (s73x4 :overlap s73x5)
        (s73x4 :overlap s73x6)
        (s73x4 :after s73x7)
        (s74d :overlap s74x)
        (s74x2 :overlap s74x)
        (s74d2 :overlap s74x13)
        (s74x13 :overlap s74i3)
        (document-creation-time :before s74d)
        (document-creation-time :before s74d2)
        (document-creation-time :overlap s75i2)
        (s75i2 :overlap s75x4)
        (document-creation-time :overlap s76i2)
        (s76i2 :overlap s76x4)
        (s76x4 :before s76x6)
        (document-creation-time :overlap s77x)
        (s74x13 :after s78x)
        (s78x :before s78x15)
        (s78x :overlap s78i2)
        (s79x :before s78x15)
        (s79x :overlap s79x8)
        (s79x :overlap s79x5)
        (s80x8 :overlap s80x)
        (s80x :overlap s80i2)
        (s81x :overlap s81x5))
    :modal ((root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (s3x8 :full-affirmative s3x)
        (s3x :unspecified s3x2)
        (author :full-affirmative s3x8)
        (root :modal author)
        (author :full-affirmative s4p)
        (author :full-affirmative s4p)
        (s4p :full-affirmative s4x3)
        (s4x3 :unspecified s4x4)
        (s4p :full-affirmative s4x2)
        (s4x2 :unspecified s4x3)
        (author :full-affirmative s4p)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9h)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x8)
        (root :modal author)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11i4)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12i6)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x)
        (root :modal author)
        (author :full-affirmative s13i4)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x9)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18e)
        (root :modal author)
        (author :full-affirmative s19x6)
        (author :full-affirmative s19i3)
        (author :full-affirmative s19x11)
        (author :full-affirmative s19i4)
        (author :full-affirmative s19x)
        (author :full-affirmative s19e)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x8)
        (author :full-affirmative s20i3)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x13)
        (author :full-affirmative s20x2)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21i3)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x14)
        (author :full-affirmative s21i4)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x20)
        (author :full-affirmative s21i7)
        (author :full-affirmative s21x17)
        (author :full-affirmative s21x22)
        (author :full-affirmative s21i8)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22i5)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i5)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24i7)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25i4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x6)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25i8)
        (author :full-affirmative s25i2)
        (root :modal author)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x2)
        (root :modal author)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31i3)
        (author :full-affirmative s31x)
        (root :modal author)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34i2)
        (author :full-affirmative s34e)
        (root :modal author)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35i3)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x2)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x)
        (root :modal author)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39x)
        (author :full-affirmative s39i3)
        (author :full-affirmative s39x5)
        (author :full-affirmative s39x8)
        (author :full-affirmative s39i6)
        (author :full-affirmative s39i2)
        (root :modal author)
        (author :full-affirmative s40x)
        (root :modal author)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x)
        (author :full-affirmative s42x2)
        (root :modal author)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (root :modal author)
        (author :full-affirmative s44x)
        (root :modal author)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x)
        (author :full-affirmative s45i2)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45i6)
        (author :full-affirmative s45i4)
        (root :modal author)
        (author :full-affirmative s46x)
        (root :modal author)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x16)
        (author :full-affirmative s48x15)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x19)
        (author :full-affirmative s48i2)
        (author :full-affirmative s48x)
        (root :modal author)
        (author :full-affirmative s49x5)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x10)
        (author :full-affirmative s49i7)
        (author :full-affirmative s49x)
        (root :modal author)
        (author :full-affirmative s50x)
        (author :full-affirmative s50i2)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x)
        (root :modal author)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x3)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x4)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (root :modal author)
        (author :full-affirmative s53x2)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x5)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x6)
        (author :neutral-affirmative s53x2)
        (root :modal author)
        (author :full-affirmative s54x2)
        (s54x2 :full-affirmative s54x)
        (s54x :unspecified s54x5)
        (author :neutral-affirmative s54x2)
        (root :modal author)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (s55x2 :full-affirmative s55x)
        (s55x :unspecified s55x4)
        (author :neutral-affirmative s55x2)
        (root :modal author)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (s56x2 :full-affirmative s56x)
        (s56x :unspecified s56x4)
        (author :neutral-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57a2)
        (s57a2 :full-affirmative s57x5)
        (s57x5 :unspecified s57x6)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (root :modal author)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58x2)
        (author :neutral-affirmative s58x2)
        (s58x2 :full-affirmative s58x)
        (s58x :unspecified s58x8)
        (author :neutral-affirmative s58x2)
        (root :modal author)
        (author :full-affirmative s59i2)
        (author :full-affirmative s59x12)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x14)
        (root :modal author)
        (author :full-affirmative s60x9)
        (author :full-affirmative s60x10)
        (author :full-affirmative s60x6)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60i2)
        (root :modal author)
        (s61x9 :full-affirmative s61x3)
        (s61x3 :unspecified s61x8)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (root :modal author)
        (author :full-affirmative s62x3)
        (author :full-affirmative s62x4)
        (author :full-affirmative s62i2)
        (root :modal author)
        (author :full-affirmative s63x4)
        (author :full-affirmative s63x9)
        (author :full-affirmative s63x6)
        (author :full-affirmative s63x)
        (root :modal author)
        (author :full-affirmative s64x4)
        (author :full-affirmative s64x9)
        (author :full-affirmative s64x6)
        (author :full-affirmative s64i2)
        (author :full-affirmative s64x)
        (root :modal author)
        (s65x2 :full-affirmative s65x)
        (s65x :unspecified s65x3)
        (author :full-affirmative s65x2)
        (author :full-affirmative s65x2)
        (root :modal author)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x8)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x3)
        (author :full-affirmative s66x2)
        (author :full-affirmative s66x2)
        (root :modal author)
        (author :full-affirmative s67x3)
        (author :full-affirmative s67x)
        (root :modal author)
        (s68x4 :full-affirmative s68h)
        (s68h :unspecified s68x)
        (author :full-affirmative s68x4)
        (root :modal author)
        (author :full-affirmative s69x15)
        (author :full-affirmative s69x18)
        (author :full-affirmative s69x8)
        (author :full-affirmative s69x)
        (root :modal author)
        (s70i3 :full-affirmative s70x2)
        (s70x2 :unspecified s70x4)
        (s70i3 :full-affirmative s70x4)
        (s70x4 :unspecified s70x8)
        (author :full-affirmative s70i3)
        (author :full-affirmative s70i3)
        (root :modal author)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x4)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x5)
        (author :full-affirmative s71i3)
        (author :full-affirmative s71i3)
        (root :modal author)
        (author :full-affirmative s72x7)
        (author :full-affirmative s72x)
        (author :full-affirmative s72i2)
        (root :modal author)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (s73x10 :full-affirmative s73x4)
        (s73x4 :unspecified s73x7)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (root :modal author)
        (author :full-affirmative s74i2)
        (author :full-affirmative s74x)
        (author :full-affirmative s74x13)
        (author :full-affirmative s74i3)
        (author :full-affirmative s74x2)
        (root :modal author)
        (author :full-affirmative s75x9)
        (author :full-affirmative s75i6)
        (author :full-affirmative s75x4)
        (author :full-affirmative s75i2)
        (root :modal author)
        (author :full-affirmative s76x6)
        (author :full-affirmative s76x4)
        (author :full-affirmative s76i2)
        (root :modal author)
        (author :full-affirmative s77x)
        (root :modal author)
        (author :full-affirmative s78x15)
        (author :full-affirmative s78x)
        (author :full-affirmative s78i2)
        (root :modal author)
        (author :full-affirmative s79x8)
        (author :full-affirmative s79x)
        (author :full-affirmative s79x5)
        (root :modal author)
        (author :full-affirmative s80x)
        (author :full-affirmative s80i2)
        (root :modal author)
        (author :full-affirmative s81x)
        (root :modal author)
        (author :full-affirmative s82x2)
        (author :full-affirmative s82x))
    :coref ((s1g :same-entity s2x5)
        (s2i2 :same-entity s3i6)
        (s3x8 :same-entity s4p)
        (s2i3 :same-entity s4i2)
        (s4i2 :same-entity s5i5)
        (s4x4 :same-event s5x5)
        (s5i5 :same-entity s6i3)
        (s4p :same-entity s6p)
        (s3x2 :same-event s6x3)
        (s3i6 :same-entity s7i3)
        (s6i5 :same-entity s7i7)
        (s6i3 :same-entity s8i2)
        (s3i2 :same-entity s8i3)
        (s5i2 :same-entity s8i4)
        (s8x :same-event s8x3)
        (s8i2 :same-entity s9i2)
        (s8i3 :same-entity s9i4)
        (s4i3 :same-entity s9i3)
        (s9a :same-entity s10p)
        (s7i3 :same-entity s10i2)
        (s7i7 :same-entity s11i3)
        (s9i2 :same-entity s12i2)
        (s8i4 :same-entity s12i7)
        (s12i5 :same-entity s13i3)
        (s9i6 :same-entity s14i2)
        (s10i2 :same-entity s14i4)
        (s12i2 :same-entity s14i3)
        (s14i4 :same-entity s16i2)
        (s16x2 :same-entity s17x8)
        (s16i2 :same-entity s18i2)
        (s18i2 :same-entity s19i2)
        (s14x :same-event s19x6)
        (s19i2 :same-entity s20i2)
        (s19x10 :same-entity s20x4)
        (s19x9 :same-entity s20x12)
        (s14i3 :same-entity s21i2)
        (s11i3 :same-entity s21i5)
        (s14x5 :same-event s21x12)
        (s21x3 :same-entity s22x4)
        (s21i2 :same-entity s22i2)
        (s20i2 :same-entity s23i2)
        (s14i2 :same-entity s23i3)
        (s18x7 :same-event s23x7)
        (s23i2 :same-entity s25i3)
        (s24i4 :same-entity s25i6)
        (s25i7 :same-entity s26i2)
        (s25i6 :same-entity s26i3)
        (s24i6 :same-entity s26i4)
        (s22i2 :same-entity s27i3)
        (s13i2 :same-entity s27i2)
        (s22x :same-event s27x4)
        (s27i3 :same-entity s28i2)
        (s27x2 :same-entity s28x3)
        (s28i2 :same-entity s29i2)
        (s27i2 :same-entity s29i3)
        (s27i4 :same-entity s29i5)
        (s30p :subset-of s29x6)
        (s30p :subset-of s29i2)
        (s26i3 :same-entity s30i2)
        (s29i2 :same-entity s31i2)
        (s29i3 :same-entity s31i4)
        (s31i4 :same-entity s32i3)
        (s31i2 :same-entity s32i4)
        (s13i3 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s12i7 :same-entity s33i5)
        (s2x5 :same-entity s34x2)
        (s25i3 :same-entity s34i3)
        (s32i4 :same-entity s34i4)
        (s34x6 :same-entity s35x2)
        (s34i3 :same-entity s35i2)
        (s9i6 :same-entity s35i6)
        (s36p :subset-of s35i2)
        (s35i5 :same-entity s36i2)
        (s35x :same-event s36t)
        (s34i4 :same-entity s36i3)
        (s23x7 :same-entity s37x4)
        (s36p :same-entity s38p)
        (s39x2 :subset-of s36i3)
        (s39x2 :subset-of s35i2)
        (s32i3 :same-entity s39i5)
        (s35i2 :same-entity s40i2)
        (s26i2 :same-entity s40i3)
        (s36i3 :same-entity s41i2)
        (s34x7 :same-entity s41x2)
        (s36i2 :same-entity s41i4)
        (s41p :subset-of s41i2)
        (s41p :same-entity s42p)
        (s40i2 :same-entity s42i3)
        (s41x :same-event s42t)
        (s37i2 :same-entity s43i2)
        (s37x4 :same-event s43x3)
        (s42p :same-entity s44p)
        (s33i4 :same-entity s44i2)
        (s45x4 :subset-of s42i3)
        (s45x4 :subset-of s41i2)
        (s39i4 :same-entity s45i3)
        (s39i5 :same-entity s45i5)
        (s42i2 :same-entity s45i7)
        (s45i5 :same-entity s46i3)
        (s32i3 :same-entity s46i2)
        (s41i2 :same-entity s47i2)
        (s46i2 :same-entity s47i3)
        (s45x4 :same-entity s48x2)
        (s43x3 :same-event s48x8)
        (s45i7 :same-entity s48i3)
        (s36i2 :same-entity s48i4)
        (s46i3 :same-entity s48i7)
        (s47i3 :same-entity s49i3)
        (s48i3 :same-entity s49i4)
        (s48i7 :same-entity s49i6)
        (s48i4 :same-entity s49i5)
        (s48x8 :same-event s49x11)
        (s34x2 :same-entity s50x3)
        (s52x8 :same-entity s53x2)
        (s52x10 :same-entity s54x2)
        (s52x11 :same-entity s55x2)
        (s52x12 :same-entity s56x2)
        (s52x13 :same-entity s57x)
        (s50x3 :same-entity s58x6)
        (s58x6 :same-entity s59x15)
        (s58x2 :same-entity s59t)
        (s59x5 :same-entity s60x)
        (s59x7 :same-entity s61x)
        (s59x9 :same-entity s62x)
        (s57x :same-entity s63x8)
        (s63x3 :same-entity s64x2)
        (s64x9 :same-event s65x4)
        (s64x6 :same-event s66x4)
        (s59x15 :same-entity s69x2)
        (s69x9 :same-entity s70x)
        (s42i3 :same-entity s70i3)
        (s69x10 :same-entity s71x)
        (s70i3 :same-entity s71i3)
        (s69x11 :same-entity s72x6)
        (s69x12 :same-entity s73x)
        (s69x2 :same-entity s74x7)
        (s74x7 :same-entity s75x)
        (s71i3 :same-entity s75i4)
        (s47i2 :same-entity s75i5)
        (s75x :same-entity s76x)
        (s76x :same-entity s77x3)
        (s74x13 :same-event s78x15)
        (s76x :same-entity s78x5)
        (s78x5 :same-entity s79t)
        (s78x5 :same-entity s80x5)
        (s1c3 :same-entity s81c)
        (s81c :same-entity s82c)))

### Differences between run 1 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: name :op3 "游戏"
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: name :op1 "金田一"; 章节 :part 游戏; 交替-01 :aspect performance; 作为-02 :aspect state
  you have, the gold does not: name :op1 "金田一一"; 游戏 :part 章节; 交替-01 :aspect habitual; 作为-02 :aspect habitual
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: include-91 :aspect state; 旅游-01 :aspect process; 调查-01 :ARG1 神隐; 神隐; identity-91 :ARG1 神隐; 来到-01 :aspect state
  you have, the gold does not: 旅游-01 :aspect state; 调查-01 :ARG1 神隐-00; 神隐-00; identity-91 :ARG1 神隐-00; identity-91 :aspect state; 神隐-00 :aspect performance; 来到-01 :aspect performance
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: 协助-02 :ARG1 individual-person; name :op1 "金田一"; 神隐-00 :ARG0 and
  you have, the gold does not: 协助-02 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 寻找-01 :ARG0 person; name :op1 "金田一一"; 神隐-00 :ARG0 individual-person; identity-91 :aspect state
Sentence 5 (可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。)
  the gold has, you do not: 寻找-01 :aspect activity
  you have, the gold does not: 寻找-01 :aspect process
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; include-91 :ARG3 事件; include-91 :ARG4 等; include-91 :aspect state; 调查-01 :aspect performance
  you have, the gold does not: 包括-01 :ARG0 事件; 包括-01; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name; 描述-01 :ARG1 island; 描述-01 :aspect performance; and :op2 惨剧; and :op3 事件; identity-91 :aspect state; and :op4 等; 包括-01 :aspect state ... (1 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 身份 :possessor identity-91
  you have, the gold does not: 身份 :possessor individual-person
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 来到-01 :aspect state
  you have, the gold does not: 来到-01 :aspect performance
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: 即-02 :ARG0 island; 即-02; 即-02 :ARG2 island; 即-02 :aspect state; 发现-01 :aspect state
  you have, the gold does not: identity-91 :ARG1 岛屿; identity-91; identity-91 :ARG2 island; identity-91 :aspect state; 发现-01 :aspect performance
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 徽章 :mod 通信-01; 通信-01; 通信-01 :aspect process
  you have, the gold does not: 徽章 :mod 通信; 通信
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: 人 :place 岛上; 岛上; 人 :mod 那; 那; 人 :unit 个; 个; 掌权-01 :place 岛上; 岛上
  you have, the gold does not: 人 :place 上; 上; 上 :op1 岛; 岛; 人 :mod 那个; 那个; 掌权-01 :place 上; 上; 上 :op1 岛
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: identity-91 :ARG2 individual-person; 声称-01 :ARG0 individual-person; individual-person; 调查-01 :ARG0 individual-person; 调查-01 :aspect performance
  you have, the gold does not: identity-91 :ARG2 person; person; 声称-01 :ARG0 person; 发现-01 :temporal 终于; 终于; 调查-01 :aspect process
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 破解-01 :aspect activity
  you have, the gold does not: 接连-01 :aspect state; 破解-01 :aspect process
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 炸毁-01 :quant 均
  you have, the gold does not: 炸毁-01 :mod 均
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 少年; 调查-01 :ARG0 团; 废弃-01 :aspect performance; 调查-01 :aspect activity
  you have, the gold does not: 神隐-00 :ARG0 organization; organization; organization :name name; name; name :op1 "少年"; name :op2 "侦探团"; 调查-01 :ARG0 organization; 废弃-01 :aspect state; 调查-01 :aspect process
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: 调查-01 :aspect activity; 发现-01 :mod 接连; 接连
  you have, the gold does not: 调查-01 :aspect process; identity-91 :aspect state; 发现-01 :manner 接连-01; 接连-01; 接连-01 :aspect state
Sentence 19 (柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。)
  the gold has, you do not: identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; identity-91; identity-91 :aspect state
  you have, the gold does not: 事件 :mod 袭击-01
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: 找出-01 :ARG1 者; 者 :ARG1 individual-person; 掌权-01 :place 上; 上; 上 :op1 岛屿
  you have, the gold does not: 找出-01 :ARG1 identity-91; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 掌权-01 :place 岛屿; identity-91 :aspect state
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: 失忆-00 :reason 目睹-01; 目睹-01 :aspect state; identity-91 :ARG2 杀-01; 死-01 :place 事件; identity-91 :ARG1 事件; 者 :quant 1; 者 :unit 个; 个; identity-91 :ARG1 者; identity-91; identity-91 :aspect state
  you have, the gold does not: 目睹-01 :aspect performance; 杀-01 :ARG1 事件; 事件 :part 者; identity-91 :ARG1 individual-person
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩
  you have, the gold does not: 找出-01 :ARG1 真凶; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; 证词 :possessor 女孩
Sentence 23 (柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。)
  the gold has, you do not: 调查-01 :aspect activity
  you have, the gold does not: 调查-01 :aspect process
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: have-rel-role-91 :aspect state; have-rel-role-91 :aspect state
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 逃走-01 :aspect activity
  you have, the gold does not: 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  the gold has, you do not: 带到-01 :ARG1 individual-person
  you have, the gold does not: 带到-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 带到-01 :mod 便; 便
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91 :ARG2 包围-01
  you have, the gold does not: but-91 :ARG1 包围-01
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; consecutive :op2 声称-01
  you have, the gold does not: and :op1 发现-01; and :op2 声称-01; and; identity-91 :aspect state
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: 困-01 :aspect state; 救出-01 :ARG1 人
  you have, the gold does not: 困-01 :aspect performance; 救出-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number plural
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: 表明-01 :aspect state
  you have, the gold does not: identity-91 :mod 其实; 其实; 表明-01 :aspect performance
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: identity-91 :mod 分别-01; 分别-01
  you have, the gold does not: identity-91 :mod 分别; 分别
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and :op1 来到-01; and :op2 破案-01; and
  you have, the gold does not: consecutive; consecutive :op1 来到-01; consecutive :op2 破案-01
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: 杀掉-01 :instrument 炸弹; 说出-01 :aspect process
  you have, the gold does not: 杀掉-01 :ARG0 炸弹; 杀掉-01 :mod 却; 却; 说出-01 :aspect performance
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: identity-91 :ARG1 individual-person
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: have-location-91 :ARG2 岛屿; have-location-91; have-location-91 :ARG1 person
  you have, the gold does not: 所在-01 :ARG1 岛屿; 所在-01; 所在-01 :ARG0 person; 所在-01 :aspect state
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and :op1 回到-01; and :op2 破案-01; and
  you have, the gold does not: consecutive; consecutive :op1 回到-01; consecutive :op2 破案-01
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: 说出-01 :aspect process
  you have, the gold does not: 杀掉-01 :mod 却; 却; 说出-01 :aspect performance
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: identity-91 :ARG1 individual-person
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  you have, the gold does not: 带走-01 :mod 却; 却
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state
  you have, the gold does not: 击败-01 :mod 成功; 成功
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: 找到-01 :place island; implicit-predicate :ARG0 居民; implicit-predicate; implicit-predicate :ARG1 island; 杀掉-01 :quant 全部; 抢-04 :ARG1 金矿; consecutive :op4 更改-01; 更改-01; 更改-01 :ARG0 island; 更改-01 :ARG1 名称; 名称 :possessor name; 更改-01 :aspect performance; 更改-01 :end-state island; island ... (3 more)
  you have, the gold does not: 找到-01 :ARG0 island; 杀掉-01 :mod 全部; 抢-04 :ARG2 金矿; consecutive :op4 改为-01; 改为-01; 改为-01 :ARG0 island; 改为-01 :ARG1 名称; 名称 :possessor 岛屿; 岛屿; 改为-01 :ARG2 island; 改为-01 :mod 更; 更; 改为-01 :aspect performance
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  you have, the gold does not: 重现-01 :ARG0 人
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 发展-05; 主线 :part 故事; 故事 :part 游戏; 发展-05 :aspect performance; have-reason-91 :ARG2 进行-04
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 发展-05; 主线 :mod 故事; 发展-05 :aspect process; have-cause-91 :ARG2 进行-04; have-cause-91 :aspect state
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  you have, the gold does not: identity-91 :aspect state; 进行-04 :mod 都; 都
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and :op1 选择-01; 选择-01 :manner 需要-02; 指令; and :topic 侦查-01; 侦查-01 :aspect performance
  you have, the gold does not: and :op1 需要-02; 触-01 :purpose 选择-01; 需要-02 :topic 侦查-01; 侦查-01 :aspect process
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 让-02 :ARG2 and; and :op1 沟通-01; 角色 :refer-number plural; 获取-01 :ARG1 and; and; and :op1 信息; and :op2 意见; and :mod 一定
  you have, the gold does not: and :op1 让-02; 让-02 :ARG2 沟通-01; 获取-01 :ARG1 or; or; or :op1 信息; 信息 :mod 一定; or :op2 意见
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 事物 :place 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 玩家; 所在-01 :aspect state
  you have, the gold does not: 事物 :place 所在地; 所在地; 所在地 :possessor thing; thing; thing :refer-person 3rd; thing :refer-number singular
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  you have, the gold does not: 检查-01 :ARG0 玩家
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 指令; 指令; 启动-01 :ARG0 指令; 启动-01 :ARG1 对决-01; 对决-01; 对决-01 :ARG0 and; and; 对决-01 :aspect performance; and :op2 使用-01; 徽章 :purpose 通信-00; 通信-00; 通信-00 :aspect process
  you have, the gold does not: identity-91 :ARG2 or; or; or :op1 启动-01; 启动-01 :ARG1 对决-00; 对决-00; 对决-00 :ARG0 and; 对决-00 :aspect performance; or :op2 使用-01; 徽章 :mod 通信; 通信
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02 :ARG0 系统; 让-02 :ARG1 and; and :op1 结合-02; 结合-02 :ARG2 词; 结合-02 :modal-predicate 让-02; and :op2 检查-01
  you have, the gold does not: and :op1 使用-01; and :op2 让-02; 让-02 :ARG0 游戏; 让-02 :ARG1 玩家; 让-02 :ARG2 结合-02; 结合-02 :purpose 得出-01; 得出-01; 得出-01 :ARG0 玩家; 得出-01 :ARG1 词; 得出-01 :aspect performance; 让-02 :mod 还; 还; subtract-91 :ARG1 让-02; subtract-91 ... (7 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: 包含-01 :ARG1 调查; 调查; identity-91 :ARG1 调查; and :op1 调查; 调查; 调查 :instrument 俯视图; and :op2 调查; 调查; 调查 :mod 3d; 3d; and :op3 调查; 调查; 调查 :instrument 笔记; 调查 :manner 形式 ... (6 more)
  you have, the gold does not: 包含-01 :ARG1 调查-01; 调查-01; 调查-01 :mod 特殊; 特殊; 调查-01 :quant 3; 调查-01 :unit 种; identity-91 :ARG1 调查-01; and :op1 调查-01; 调查-01; 调查-01 :instrument 俯视图; and :op2 调查-01; 调查-01; 调查-01 :mod 3D; 3D ... (4 more)
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: identity-91 :ARG1 调查; 调查; 调查 :instrument 俯视图; identity-91 :ARG2 调查-01; 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 and; and; and :op1 人; 人; 不同-01 :ARG0 人; 不同-01 ... (8 more)
  you have, the gold does not: identity-91 :ARG1 调查-01; identity-91 :ARG2 利用-01; 利用-01; 利用-01 :ARG1 俯视图; 利用-01 :purpose 调查-01; 调查-01; 调查-01 :ARG1 所在地; 所在地; 所在地 :possessor 人和物; 人和物; 人和物 :mod 不同; 不同; 调查-01 :temporal 发生-01; 发生-01 :ARG1 凶案 ... (2 more)
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: identity-91 :ARG1 调查; 调查; 调查 :mod 3d; 3d; 让-02 :ARG1 检查-01
  you have, the gold does not: identity-91 :ARG1 调查-01; 调查-01; 调查-01 :mod 3D; 3D; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01; have-reason-91 :aspect state
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: identity-91 :ARG1 调查; 调查; 调查 :instrument 笔记
  you have, the gold does not: identity-91 :ARG1 调查-01; 调查-01; 调查-01 :mod 笔记
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state
  you have, the gold does not: 指令 :mod 特别; 特别; 进入-01 :mod 就; 就
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 组织-01 :aspect performance; 对峙-01 :ARG0 and; and; and :op1 implicit-argument; implicit-argument; and :op2 犯人; 对峙-01 :aspect performance
  you have, the gold does not: and :op1 组织-02; 组织-02; 组织-02 :ARG1 概念图; 组织-02 :aspect process; 对峙-01 :ARG0 玩家; 玩家; 对峙-01 :companion 犯人; 对峙-01 :aspect process
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02 :ARG1 放置-01; 放置-01 :place 位置; 需要-02 :temporal 组织-02; 组织-02 :ARG0 玩家; 组织-02 :aspect performance
  you have, the gold does not: 需要-02 :ARG2 放置-01; 放置-01 :ARG0 玩家; 放置-01 :ARG2 位置; 需要-02 :topic 组织-02; 组织-02 :aspect process
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: implicit-argument :ARG1 自辩; implicit-argument; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家; 玩家; 对峙-01 :aspect performance
  you have, the gold does not: 自辩 :possessor 犯人; 犯人; 对峙-01 :ARG0 玩家; 对峙-01 :companion 犯人; 犯人; 对峙-01 :aspect process
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 出示-01 :ARG1 关键词; 关键词; 关键词 :mod 错误
  you have, the gold does not: 出示-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 错误; 扣减-00 :mod 就; 就
Sentence 68 (若 生命 条 下跌 至 零 ， 游戏 将会 结束 。)
  you have, the gold does not: have-condition-91 :aspect state
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: 控制-01 :purpose 得分-00
  you have, the gold does not: 踢-01 :purpose 得分-00
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: 到达-01 :ARG0 individual-person
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: 表示-01 :ARG1 and; and; and :op1 发布-01; 发布-01 :ARG1 s74i2; s74i2; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; 价格 :possessor s74i2; identity-91 :ARG2 monetary-quantity; monetary-quantity :value 5040; include-91 :ARG2 monetary-quantity; include-91 ... (8 more)
  you have, the gold does not: have-value-91 :ARG1 游戏; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity :quant 5040; monetary-quantity :mod 含税; 含税; 宣布-01 :place 招待会; 招待会 :mod 游戏; 表示-01 :ARG1 发布-01; 发布-01 :ARG1 游戏
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: name :op1 "金田一"; identity-91 :ARG2 名侦探; 名侦探; 名侦探 :part 界; 漫画 :mod 推理-01; 推理-01; 推理-01 :aspect process; 名侦探 :mod 大; 大; 名侦探 :quant 2
  you have, the gold does not: name :op1 "金田一一"; identity-91 :ARG2 侦探; 侦探; 侦探 :quant 2; 侦探 :mod 名; 名; 侦探 :place 界; 漫画 :mod 推理; 推理; 合作-01 :manner 携手; 携手
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: 游戏 :mod 纪念-01; 纪念-01 :ARG1 周年; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; 纪念-01 :aspect process
  you have, the gold does not: 纪念-01 :ARG0 游戏; 纪念-01 :ARG1 创刊-01; 创刊-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 周年; 纪念-01 :aspect performance
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 销量 :mod 游戏; 销量 :temporal 星期
  you have, the gold does not: 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: 销量 :mod thing; 下降-02 :aspect state
  you have, the gold does not: 销量 :possessor thing; 下降-02 :aspect performance
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 销量 :mod 游戏
  you have, the gold does not: 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939
  you have, the gold does not: 游戏 :quant 73929
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  the gold has, you do not: 逾-01 :aspect state
  you have, the gold does not: 售出-01 :mod 已; 已; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity; date-entity :year 2013; date-entity :month 7; date-entity :day 6
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :overlap identity-91(s1)); (document-creation-time :overlap 作为-02(s2)); (作为-02(s2) :overlap 交替-01(s2)); (来到-01(s3) :overlap 调查-01(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (author :full-affirmative person(s4)); (一行人(s3) :same-entity person(s4)); (寻找-01(s4) :overlap 寻找-01(s5)); (寻找-01(s5) :contained 杀-01(s5)); (寻找-01(s4) :same-event 寻找-01(s5)); (调查-01(s3) :overlap 调查-01(s6)); (调查-01(s6) :contained 发现-01(s6)); (发现-01(s6) :overlap 奇怪-01(s6)); (奇怪-01(s6) :overlap include-91(s6)); (include-91(s6) :overlap 描述-01(s6)); (include-91(s6) :before 自杀-01(s6)); (author :full-affirmative include-91(s6)); (调查-01(s3) :same-event 调查-01(s6)) ... (333 more)
  you have, the gold does not: (present-reference :overlap 作为-02(s2)); (来到-01(s3) :after 调查-01(s3)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 旅游-01(s3)); (author :full-affirmative 调查-01(s3)); (author :full-affirmative 神隐-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 遇上-01(s4)); (author :full-affirmative 神隐-00(s4)); (author :full-affirmative identity-91(s4)); (决定-01(s4) :after 杀-01(s5)); (寻找-01(s5) :overlap 杀-01(s5)); (杀-01(s5) :after 发现-01(s6)); (发现-01(s6) :overlap 调查-01(s6)); (document-creation-time :before 前(s6)); (author :full-affirmative 包括-01(s6)); (author :full-affirmative identity-91(s6)); (找出-01(s7) :after 发现-01(s9)); (document-creation-time :before 前(s9)); (author :full-affirmative identity-91(s9)); (island(s6) :same-entity island(s9)); (person(s6) :same-entity person(s10)); (带走-01(s13) :after 袭击-01(s14)); (破解-01(s14) :overlap 袭击-01(s14)); (author :full-affirmative 接连-01(s14)); (island(s8) :same-entity island(s14)); (调查-01(s17) :overlap 神隐-00(s17)) ... (152 more)

### Differences between run 2 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: name :op3 "游戏"; 发布-01 :ARG1 游戏
  you have, the gold does not: and; and :op1 identity-91; and :op2 发布-01; 发布-01 :ARG1 game
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: name :op1 "金田一"; 章节 :part 游戏; 交替-01 :aspect performance
  you have, the gold does not: name :op1 "金田一一"; 游戏 :part 章节; 交替-01 :aspect state
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: include-91 :aspect state; 旅游-01 :aspect process; 调查-01 :ARG1 神隐; 神隐; identity-91 :ARG1 神隐; 现象 :mod 不可思义; 不可思义; 来到-01 :aspect state
  you have, the gold does not: 旅游-01 :aspect habitual; 调查-01 :ARG1 现象; 现象 :mod 不可; 不可; 现象 :mod 思义; 思义; identity-91 :ARG1 神隐-00; 神隐-00; 神隐-00 :aspect state; identity-91 :aspect state; 来到-01 :aspect performance
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: 协助-02 :ARG1 individual-person; name :op1 "金田一"; 神隐-00 :aspect performance; 寻找-01 :aspect process; 协助-02 :aspect process
  you have, the gold does not: 协助-02 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 寻找-01 :ARG0 person; name :op1 "金田一一"; identity-91 :aspect state; 神隐-00 :aspect state; 寻找-01 :aspect activity; 协助-02 :aspect performance
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; include-91 :ARG3 事件; include-91 :ARG4 等; include-91 :aspect state; 调查-01 :aspect performance
  you have, the gold does not: 包括-01 :ARG0 事件; 包括-01; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name; 描述-01 :ARG1 island; 描述-01 :aspect performance; and :op2 惨剧; and :op3 事件; identity-91 :aspect state; and :op4 等; 事件 :aspect state ... (1 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 身份 :possessor identity-91
  you have, the gold does not: 身份 :possessor individual-person
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 来到-01 :aspect state
  you have, the gold does not: 来到-01 :aspect performance
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: 神隐-00 :aspect performance; 即-02 :ARG0 island; 即-02; 即-02 :ARG2 island; 即-02 :aspect state; 发现-01 :aspect state
  you have, the gold does not: 神隐-00 :aspect state; identity-91 :ARG1 岛屿; identity-91; identity-91 :ARG2 island; identity-91 :aspect state; 发现-01 :aspect performance
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 徽章 :mod 通信-01; 通信-01; 通信-01 :aspect process; 捡回-01 :ARG0 person
  you have, the gold does not: 徽章 :mod 通信; 通信
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: 人 :mod 那; 那; 人 :unit 个; 个
  you have, the gold does not: 人 :mod 那个; 那个
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: identity-91 :ARG2 individual-person; 声称-01 :ARG0 individual-person; individual-person; 调查-01 :ARG0 individual-person
  you have, the gold does not: identity-91 :ARG2 person; person; person :refer-person 3rd; person :refer-number singular; 声称-01 :ARG0 person; 发现-01 :temporal 终于; 终于
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 破解-01 :aspect activity
  you have, the gold does not: 接连-01 :aspect process; 破解-01 :aspect performance
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 炸毁-01 :quant 均
  you have, the gold does not: 炸毁-01 :mod 均
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 下 :op1 馆; 馆; 馆 :topic 资料; 资料; 资料 :mod 乡土; 炸毁-01 :ARG1 馆
  you have, the gold does not: 下 :op1 资料馆; 资料馆; 资料馆 :mod 乡土; 炸毁-01 :ARG1 资料馆
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 调查-01 :ARG0 团; 废弃-01 :aspect performance
  you have, the gold does not: 神隐-00 :ARG0 侦探团; 侦探团; 侦探团 :mod 少年; 调查-01 :ARG0 侦探团; 废弃-01 :aspect state
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: 发现-01 :mod 接连; 接连
  you have, the gold does not: identity-91 :aspect state; 发现-01 :manner 接连-01; 接连-01; 接连-01 :aspect process
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: 找出-01 :ARG1 者; 者 :ARG1 individual-person
  you have, the gold does not: 找出-01 :ARG1 identity-91; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; identity-91 :aspect state
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: 失忆-00 :reason 目睹-01; 目睹-01 :aspect state; 死-01 :place 事件; 者 :quant 1; 者 :unit 个; 个; identity-91 :ARG1 者
  you have, the gold does not: 目睹-01 :aspect performance; 事件 :part 者; identity-91 :ARG1 individual-person
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩
  you have, the gold does not: 找出-01 :ARG1 真凶; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; 证词 :possessor 女孩; individual-person; individual-person :name name; name; name :op1 "秀雄"
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: have-rel-role-91 :aspect state; have-rel-role-91 :aspect state
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 逃走-01 :aspect activity
  you have, the gold does not: 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  the gold has, you do not: 带到-01 :ARG1 individual-person
  you have, the gold does not: 带到-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 带到-01 :mod 便; 便
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91 :ARG2 包围-01
  you have, the gold does not: but-91 :ARG1 包围-01
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  you have, the gold does not: identity-91 :aspect state
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: 困-01 :aspect state; 救出-01 :ARG1 人
  you have, the gold does not: 困-01 :aspect performance; 救出-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number plural
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: 表明-01 :aspect state
  you have, the gold does not: identity-91 :mod 其实; 其实; 表明-01 :aspect performance
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: identity-91 :mod 分别-01; 分别-01
  you have, the gold does not: identity-91 :mod 分别; 分别
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  you have, the gold does not: individual-person; individual-person :name name; name; name :op1 "柯南"
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and :op1 来到-01; and :op2 破案-01; and
  you have, the gold does not: consecutive; consecutive :op1 来到-01; consecutive :op2 破案-01
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: 说出-01 :aspect process
  you have, the gold does not: 杀掉-01 :mod 却; 却; 说出-01 :aspect performance
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: identity-91 :ARG1 individual-person
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  you have, the gold does not: individual-person; individual-person :name name; name; name :op1 "金田一"
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and :op1 回到-01; and :op2 破案-01; and
  you have, the gold does not: consecutive; consecutive :op1 回到-01; consecutive :op2 破案-01
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: 说出-01 :aspect process
  you have, the gold does not: 杀掉-01 :mod 却; 却; 说出-01 :aspect performance
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: identity-91 :ARG1 individual-person
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  you have, the gold does not: 带走-01 :mod 却; 却
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state
  you have, the gold does not: 击败-01 :mod 成功; 成功
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: identity-91 :ARG2 consecutive; consecutive; consecutive :op1 找到-01; 找到-01 :place island; consecutive :op2 杀掉-01; implicit-predicate :ARG0 居民; implicit-predicate; implicit-predicate :ARG1 island; 杀掉-01 :quant 全部; consecutive :op3 抢-04; 抢-04 :ARG1 金矿; consecutive :op4 更改-01; 更改-01; 更改-01 :ARG0 island ... (4 more)
  you have, the gold does not: identity-91 :ARG2 and; and :op1 找到-01; 找到-01 :ARG0 island; and :op2 杀掉-01; and; 杀掉-01 :mod 全部; and :op3 抢-04; 抢-04 :ARG2 金矿; 抢-04 :mod 到手; 到手; and :op4 改为-01; 改为-01; 改为-01 :ARG0 island; 改为-01 :ARG1 名称 ... (6 more)
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: 报复-01 :ARG0 人; 报复-01 :ARG2 者; 者 :example and
  you have, the gold does not: 报复-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 报复-01 :ARG2 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; identity-91 :ARG1 人; identity-91 :ARG2 者; identity-91; identity-91 :aspect state
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 发展-05; 主线 :part 故事; 故事 :part 游戏; have-reason-91 :ARG2 进行-04
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 发展-05; 主线 :mod 故事; 主线 :possessor 游戏; have-cause-91 :ARG2 进行-04; 游戏
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  you have, the gold does not: 进行-04 :mod 都; 都; identity-91 :aspect state
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and :op1 选择-01; 选择-01 :manner 需要-02; and :topic 侦查-01; 侦查-01 :aspect performance
  you have, the gold does not: and :op1 需要-02; 触-01 :purpose 选择-01; 需要-02 :topic 侦查-01; 侦查-01 :aspect process
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 让-02 :ARG2 and; and :op1 沟通-01; 角色 :refer-number plural; 获取-01 :ARG1 and; and; and :op1 信息; and :op2 意见; and :mod 一定
  you have, the gold does not: and :op1 让-02; 让-02 :ARG2 沟通-01; 获取-01 :ARG1 or; or; or :op1 信息; 信息 :mod 一定; or :op2 意见
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 事物 :place 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 玩家; 所在-01 :aspect state
  you have, the gold does not: 事物 :place 所在地; 所在地; 所在地 :possessor 玩家
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  you have, the gold does not: 检查-01 :ARG0 玩家
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 指令; 启动-01 :ARG0 指令; and; and :op2 使用-01; 徽章 :purpose 通信-00; 通信-00; 通信-00 :aspect process
  you have, the gold does not: identity-91 :ARG2 or; or; or :op1 指令; 指令 :purpose 启动-01; or :op2 使用-01; 徽章 :mod 通信; 通信
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02 :ARG1 and; and :op1 结合-02; 结合-02 :ARG2 词; 结合-02 :modal-predicate 让-02; and :op2 检查-01
  you have, the gold does not: and :op1 使用-01; and :op2 让-02; 让-02 :ARG1 玩家; 让-02 :ARG2 结合-02; 结合-02 :purpose 得出-01; 得出-01; 得出-01 :ARG0 玩家; 得出-01 :ARG1 词; 得出-01 :aspect performance; 让-02 :mod 还; 还; subtract-91 :ARG1 让-02; subtract-91; subtract-91 :ARG2 让-02 ... (5 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: and :op1 调查; 调查; 调查 :instrument 俯视图; and :op2 调查; 调查; 调查 :mod 3d; 3d; and :op3 调查; 调查; 调查 :instrument 笔记; 调查 :manner 形式
  you have, the gold does not: 调查 :mod 形式; and :op1 调查-01; 调查-01; 调查-01 :instrument 俯视图; 调查-01 :aspect process; and :op2 调查-01; 调查-01; 调查-01 :instrument 3D; 3D; 调查-01 :aspect process; and :op3 调查-01; 调查-01; 调查-01 :instrument 笔记; 调查-01 :aspect process
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: identity-91 :ARG1 调查; 调查; 调查 :instrument 俯视图; 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 and; and; and :op1 人; 人; 不同-01 :ARG0 人; 不同-01; 不同-01 :aspect state ... (7 more)
  you have, the gold does not: identity-91 :ARG1 调查-01; 调查-01 :aspect process; 调查-01; 调查-01 :instrument 俯视图; 调查-01 :ARG1 所在地; 所在地; 所在地 :possessor 人和物; 人和物; 人和物 :mod 不同; 不同; 所在地 :temporal 发生-01; 发生-01 :ARG1 凶案; 调查-01 :aspect performance
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: identity-91 :ARG1 调查; 调查; 调查 :mod 3d; 3d; 让-02 :ARG1 检查-01; 证物
  you have, the gold does not: identity-91 :ARG1 调查-01; 调查-01; 调查-01 :instrument 3D; 3D; 调查-01 :aspect process; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01; have-reason-91 :aspect state
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: identity-91 :ARG1 调查; 调查; 调查 :instrument 笔记
  you have, the gold does not: identity-91 :ARG1 调查-01; 调查-01; 调查-01 :instrument 笔记; 调查-01 :aspect process
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state
  you have, the gold does not: 进入-01 :mod 就; 就; 指令 :mod 特别; 特别
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 组织-01 :aspect performance; 对峙-01 :ARG0 and; and; and :op1 implicit-argument; implicit-argument; and :op2 犯人; 对峙-01 :aspect performance; 分为-01 :aspect state
  you have, the gold does not: and :op1 组织-02; 组织-02; 组织-02 :ARG1 概念图; 组织-02 :aspect process; 对峙-01 :ARG0 犯人; 对峙-01 :aspect process; 分为-01 :aspect performance
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02 :ARG1 放置-01; 放置-01 :place 位置; 位置 :part 概念图; 需要-02 :temporal 组织-02; 组织-02 :ARG0 玩家; 概念图; 组织-02 :aspect performance
  you have, the gold does not: 需要-02 :ARG2 放置-01; 放置-01 :ARG0 玩家; 放置-01 :ARG2 位置; 概念图 :part 位置; 需要-02 :place 组织-02; 组织-02 :aspect process
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: implicit-argument :ARG1 自辩; implicit-argument; 需要-02 :topic 对峙-01; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家; 玩家; 对峙-01 :aspect performance
  you have, the gold does not: 自辩 :possessor 犯人; 犯人; 需要-02 :place 对峙-01; 对峙-01 :ARG0 犯人; 对峙-01 :aspect process
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 扣减-00 :ARG1 生命条; 生命条; 生命条 :possessor 玩家; 出示-01 :ARG1 关键词; 关键词; 关键词 :mod 错误
  you have, the gold does not: 扣减-00 :ARG1 条; 条; 条 :mod 生命; 生命; 条 :possessor 玩家; 扣减-00 :mod 就; 就; 出示-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 错误
Sentence 68 (若 生命 条 下跌 至 零 ， 游戏 将会 结束 。)
  the gold has, you do not: 下跌-02 :ARG0 生命条; 生命条
  you have, the gold does not: 下跌-02 :ARG0 条; 条; 条 :mod 生命; 生命; have-condition-91 :aspect state
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  you have, the gold does not: 游戏 :mod 其中; 其中
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: 踢-01 :goal 上; 控制-01 :purpose 得分-00; 得分-00 :ARG0 individual-person
  you have, the gold does not: 踢-01 :direction 标靶; 踢-01 :purpose 得分-00; 得分-00 :place 上
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: 到达-01 :ARG0 individual-person
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: 轨道; 锁
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: 表示-01 :ARG1 and; and; and :op1 发布-01; 发布-01 :ARG1 s74i2; s74i2; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; 价格 :possessor s74i2; identity-91 :ARG2 monetary-quantity; monetary-quantity :value 5040; include-91 :ARG2 monetary-quantity; include-91 ... (4 more)
  you have, the gold does not: 宣布-01 :place 招待会; 表示-01 :ARG1 发布-01; 发布-01 :ARG1 游戏; 游戏; 游戏 :mod 此; 此; have-value-91 :ARG1 游戏; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity :quant 5040; monetary-quantity :mod 含税; 含税
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: name :op1 "金田一"; identity-91 :ARG2 名侦探; 名侦探; 名侦探 :part 界; 界 :mod 漫画; 漫画 :mod 推理-01; 推理-01; 推理-01 :aspect process; 名侦探 :mod 大; 名侦探 :quant 2; identity-91 :aspect state
  you have, the gold does not: name :op1 "金田一一"; identity-91 :ARG2 侦探; 侦探; 侦探 :quant 2; 侦探 :unit 名; 名; 侦探 :mod 大; 侦探 :place 界; 界 :topic 漫画; 漫画 :topic 推理; 推理; 侦探 :aspect state; 合作-01 :manner 携手; 携手 ... (1 more)
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: 游戏 :mod 纪念-01; 纪念-01 :ARG1 周年; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; 纪念-01 :aspect process
  you have, the gold does not: 纪念-01 :ARG0 游戏; 纪念-01 :ARG1 创刊-01; 创刊-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 周年; 纪念-01 :aspect state
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 销量 :mod 游戏; 销量 :temporal 星期
  you have, the gold does not: 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 下降-02 :aspect state
  you have, the gold does not: 销量 :possessor 游戏; 游戏 :mod 其; 其; 游戏; 下降-02 :aspect performance
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 销量 :mod 游戏
  you have, the gold does not: 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939
  you have, the gold does not: 游戏 :quant 73929
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  you have, the gold does not: 售出-01 :mod 已; 已; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity; date-entity :year 2013; date-entity :month 7; date-entity :day 6
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap identity-91(s1)); (document-creation-time :before date-entity(s1)); (作为-02(s2) :overlap 交替-01(s2)); (author :full-affirmative 交替-01(s2)); (game(s1) :same-entity 游戏(s2)); (document-creation-time :before 来到-01(s3)); (来到-01(s3) :overlap 调查-01(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (来到-01(s3) :after 遇上-01(s4)); (遇上-01(s4) :after 决定-01(s4)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (author :full-affirmative person(s4)); (一行人(s3) :same-entity person(s4)); (寻找-01(s4) :overlap 寻找-01(s5)); (寻找-01(s5) :contained 杀-01(s5)); (寻找-01(s4) :same-event 寻找-01(s5)); (调查-01(s3) :overlap 调查-01(s6)); (调查-01(s6) :contained 发现-01(s6)) ... (388 more)
  you have, the gold does not: (document-creation-time :before 发布-01(s1)); (document-creation-time :overlap 来到-01(s3)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 调查-01(s3)); (author :full-affirmative identity-91(s3)); (来到-01(s3) :after 决定-01(s4)); (决定-01(s4) :after 遇上-01(s4)); (author :full-affirmative 遇上-01(s4)); (决定-01(s4) :after 杀-01(s5)); (杀-01(s5) :after 发现-01(s6)); (author :full-affirmative 包括-01(s6)); (author :full-affirmative identity-91(s6)); (找出-01(s7) :after 来到-01(s8)); (individual-person(s5) :same-entity individual-person(s8)); (person(s6) :same-entity person(s10)); (individual-person(s8) :same-entity individual-person(s12)); (带走-01(s13) :after 袭击-01(s14)); (island(s8) :same-entity island(s14)); (找出-01(s20) :after 发现-01(s21)); (声称-01(s11) :same-event 声称-01(s21)); (发现-01(s21) :after 找出-01(s22)); (找出-01(s22) :after 参加-01(s23)); (惨剧(s23) :same-event 惨剧(s18)); (调查-01(s3) :same-event 调查-01(s23)); (掳走-01(s26) :after 带到-01(s27)); (包围-01(s28) :after 发现-01(s29)); (author :full-affirmative identity-91(s29)); (person(s27) :same-entity person(s30)) ... (106 more)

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
