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
- 然后 opening a sentence → `(and :op1 (implicit-predicate) :op2 clause)`. 另外/此外 in news → no implicit-predicate: drop it at the start of a sentence (gold zh-t0013 s5), and inside a sentence join the two clauses with `(and :op1 X :op2 Y)` (gold zh-t0015 s12).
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
- X 籍 / 国籍 (nationality of a person) → `(nationality :name …)`: 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality :name (name :op1 "澳大利亚")))`. But a party followed by 籍 (中国 国民党 籍 立法 委员 X) means party membership, not nationality: `(X :ARG1-of (have-org-role-91 :ARG2 (political-party :name (name "国民党")) :ARG3 (委员 :mod (立法))))`.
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
- In all news text (one incident or several reports, gold doc 17, zh-t0013, zh-t0015), do not chain sentences with `:after`. Anchor each sentence's main event as `(document-creation-time :before X)` and order the events inside the sentence.
- N ，其中 包括 A、B、C 等 (in plot or wiki text) stays inside one graph and attaches to N: `(N :ARG0-of (包括-01 :ARG1 (and A B C)))`. Never write a separate `and` clause with 包括-01 (gold doc 18 s6, s69).
- Aspect in game-mechanic text: an event that names a command, minigame, mode or stage (对话 指令, 移动 指令, 拆除 游戏, 解除 游戏, 以 侦查 形式, 解决 阶段) → `process`, never activity. 游戏 以 X 形式 进行 (进行-04), 控制 柯南 … (控制-01) and the acts the player performs → `performance`.
- 柯南 结局 / 金田一 结局 → `(结局 :topic (individual-person …))`, not `:mod`. 所谓 的 X → `(X :ARG1-of (所谓-01))`. 二人 合作 侦破 案件 → 合作-01 with `:aspect state`.
- Senses from gold doc 18: 使用 X 与 Y 通信 → `(通信-00 :ARG0 they :ARG2 Y :instrument X)`, with no 使用-01 node; 受到 炸弹 袭击 → `(袭击-01 :ARG1 victim :instrument (炸弹))`; 解破 → 破解-01; 接连 → `:manner (接连-01)`; 交替 作为 → `:manner (交替-01 :ARG0 …)`; 看似 → 看似-01 (ARG0 the entity, ARG1 what it looks like); 杀掉 → 杀掉-01; 经过 调查 → `:manner (调查-01)`; write `have-location-91`, not have-place-91.
- 此 游戏 售出 N 套 游戏 → `(售出-01 :ARG1 (游戏 :quant N :unit (套)))` only: no second `:ARG1`, no `:ARG0` and no separate 此 游戏 node (gold doc 18 s78-s82). Genre words before 游戏 → one `:topic` each (冒险 解谜 游戏 → `:topic (冒险) :topic (解谜)`).
- Degree adverbs on a property or state become a node under `:degree`: 非常 有限 → `(有限-01 :degree (非常))`; 十分 痛苦 → `(痛苦-01 :degree (十分))`; 更 让 他 痛苦 → `:degree (更)`. Never write them as `:mod`, and never as bare `:degree intensifier`, except 最为 X → `(X :degree intensifier)`. Keep 只能 as one node, `:mod (只能)`, not `:mod (只)`.
- Senses from gold zh-t0008/zh-t0009: 授权 X 做 V → `(授权-01 :ARG0 X :ARG1 (V …))`, not 授权-02. The gold shifts the roles of 搭载 and 配有 up by one: 显示器 搭载 传感器 → `(搭载-01 :ARG1 显示器 :ARG2 传感器)`; 头盔 配有 处理器 → `(配有-01 :ARG1 头盔 :ARG2 处理器)`.
- A defining opening sentence "X 是 由 B 设计/制造 … 的 一种 N" → the root is the event: `(设计-01 :ARG0 B :ARG1 X …)`, with the other relative clauses as `:ARG0-of`/`:ARG1-of` on X; no identity-91 root and no second N node. Company 推出 首款 N “Name” → `(推出-01 :ARG1 (N :mod (首款) :ARG1-of (identity-91 :ARG2 (product :name …))))`: the common noun is the head and the name is ARG2.
- Never replace the written words with a verb that is not in the sentence. 气温 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`, never 跌-01 or 下降-02 (gold zh-t0015 s1; both runs invented the verb).
- Gold senses that override the lookup: 视 X 为 Y → `视-01` (ARG0, ARG1 X, ARG2 Y), never 视-02. A union of partners (同性 伴侣 结合, 民事 结合) → `(结合-01 :ARG1 (伴侣 …))`; keep 结合-02 only for combining things into a result. 半倒 → `半倒-01` (ARG1 the building, like 倒塌-01), never 半 + 倒. 做好 → `做好-01` as one predicate, never `(做-01 :mod (好))`.
- 这 referring to a clause earlier in the same sentence → reuse that clause's event variable: 神父 将 被 允许 …，这 对 … 具有 重要 意义 → `(允许-01 … :ARG0-of (具有-01 :ARG1 (意义 …)))` (gold zh-t0014 s3). A 这 with no such clause in the sentence → a plain `(这)` node, not `(thing :refer-person 3rd)` (gold s6, s11).
- A number of occurrences of an event (共 发生 7 次 地震) → `(发生-01 :ARG1 (地震 …) :mod (frequency-quantity :quant 7 :unit (次)))`, not `:quant 7 :unit (次)` on the noun.
- 全 台 (all of Taiwan) → `(region :name (name :op1 "全" :op2 "台"))` (gold zh-t0013 s3, s4), never `(台 :mod (全))` or `(全台)`. 宜 + V (it is advisable to V) → its own node `(宜-01 :ARG1 (V …))`, like 须-01.

## Edits so far (most recent last)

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
- applied add: Both runs wrote 跌/下降 where the text has 急骤 至
- applied modify: Both runs again split 只能 into 只
- applied add: Runs wrote 视-02, 结合-02, 半倒-00/倒-01, 做-01+好 against gold
- applied add: Runs wrote a new thing pronoun where gold re-enters the event or writes (这)
- applied add: Both runs put the count of occurrences on 地震
- applied modify: Run 2 turned 国民党 籍 into a nationality
- applied modify: Gold has no implicit-predicate for 另外/此外 in two news docs
- applied modify: Self-coref, coref inside one sentence and a dangling variable recurred
- applied modify: Run 2 chained the news sentences of zh-t0015
- applied add: Gold has a region name for 全台 and keeps 宜-01 as a node; the runs did neither

The practice material is given to you in 11 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 8 (zh-t0016)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年 一 遇 ” 。
2	受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。
3	邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 。
4	香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。
5	气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。
6	政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在 暴雨 中 受伤 送院 ， 四人 情况 严重 。
7	天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。
8	一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深圳 开往 多 地 的 列车 要 停驶 。
9	8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。
10	深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。
11	港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多区 水浸 似乎 和 排洪 没有 直接 关系 。
12	港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。
13	政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 我们 无法 如 应对 之前 的 台风 苏拉 般 大幅 提早 预告 。”
14	政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排 ， 直至 早上 七时 许 才 另发 指引 指 不 应 要求 必要 人员 外 的 雇员 返回 工作 地点 。 当局 解释 指引 是 “ 补充 资料 ” ， 又 指 机制 行之有效 ， 没有 正面 回应 为何 不 在 启动 极端 情况 时 一并 作出 要求 。
15	使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 都 知道 下 暴雨 ， 所以 没有 必要 用 紧急 短讯 系统 发信 告知 市民 如此 明显 的 情况 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1h / 重创-01
        :ARG0 (s1b / 暴雨)
        :ARG1 (s1c / and
            :op1 (s1d / city :name (s1n1 / name :op1 "香港"))
            :op2 (s1e / city :name (s1n2 / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1i / 出现-01
        :ARG0 (s1j / 地 :quant (s1k / 多))
        :ARG1 (s1l / and
            :op1 (s1m / 浸-01 :ARG2 (s1o / 水) :aspect performance)
            :op2 (s1p / 倾泻-01 :ARG1 (s1q / 山泥) :aspect performance))
        :aspect performance)
    :op3 (s1r / 启动-01
        :ARG0 s1d
        :ARG1 (s1s / 情况 :mod (s1t / 极端)
            :duration (s1u / temporal-quantity :quant 16 :unit (s1v / 小时)))
        :aspect performance)
    :op4 (s1w / 形容-01
        :ARG0 (s1x / 当局)
        :ARG1 (s1y / 雨势)
        :manner (s1z / 五百年一遇)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 降-01
    :ARG1 (s2b / 暴雨)
    :place (s2c / 区 :mod (s2d / 各) :part-of (s2e / city :name (s2n / name :op1 "香港")))
    :temporal (s2f / 起 :op1 (s2g / date-entity :day 7))
    :manner (s2h / 普遍)
    :cause (s2i / 影响-01
        :ARG0 (s2j / 云带 :ARG1-of (s2k / 残留-01)
            :possessor (s2l / natural-disaster :name (s2n2 / name :op1 "海葵")))
        :ARG1 s2c
        :aspect state)
    :aspect performance
    :ARG0-of (s2m / and
        :op1 (s2o / 涌入-01
            :ARG0 (s2p / 洪水)
            :ARG1 (s2q / and
                :op1 (s2r / 大堂 :part-of (s2s / station :name (s2n3 / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
                :op2 (s2t / 月台 :part-of s2s))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building :name (s3n / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3d / 邻近-01 :ARG1 (s3e / 地铁站) :aspect state))
        :ARG2 (s3f / 区 :quant 1 :unit (s3g / 个) :mod (s3h / 另) :mod (s3i / 重灾))
        :aspect state)
    :op2 (s3j / 淹没-01
        :ARG1 (s3k / 餐厅 :place (s3l / 底层 :place (s3m / 地下)))
        :temporal (s3o / date-entity :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3q / 洪水)
        :ARG1 (s3r / 电梯 :mod (s3s / 扶手))
        :aspect process)
    :op4 (s3t / 漂浮-01
        :ARG0 (s3u / 杂物 :example (s3v / and :op1 (s3w / 桌椅) :op2 (s3x / 等)))
        :aspect process))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务 :mod (s4d / and :op1 (s4e / 巴士) :op2 (s4f / 电车))
            :quant (s4g / 几乎所有)
            :place (s4h / city :name (s4n / name :op1 "香港")))
        :mod (s4i / 都)
        :duration (s4j / temporal-quantity :quant (s4k / 数) :unit (s4l / 小时))
        :temporal (s4m / 直至 :op1 (s4o / 下午))
        :aspect performance)
    :op2 (s4p / 恢复-01
        :ARG0 s4c
        :temporal (s4q / 下午)
        :aspect performance)
    :op3 (s4r / 需要-02
        :ARG0 (s4s / 站点 :quant (s4t / 多个) :part-of (s4u / company :name (s4n2 / name :op1 "港铁")))
        :ARG2 (s4v / 关闭-01 :ARG1 s4s :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / organization :name (s5n / name :op1 "天文台")
            :ARG1-of (s5d / identity-91 :ARG2 (s5e / 机构 :mod (s5f / 气象))))
        :ARG1 (s5g / 信号 :mod (s5h / 警告 :mod (s5i / 暴雨))
            :mod (s5j / and :op1 (s5k / 黄色) :op2 (s5l / 红色)
                :op3 (s5m / 黑色 :ARG1-of (s5o / have-degree-91 :ARG2 (s5p / 高) :ARG3 (s5q / 最)))))
        :temporal (s5r / 内 :op1 (s5s / temporal-quantity :quant 2 :unit (s5t / 小时)))
        :manner (s5u / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5w / 黑雨)
        :duration (s5x / 超过-01 :ARG1 (s5y / temporal-quantity :quant 16 :unit (s5z / 小时)))
        :mod (s5z2 / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6b / 启动-01
        :ARG0 (s6c / government-organization :name (s6n / name :op1 "政府"))
        :ARG1 (s6d / 情况 :mod (s6e / 极端))
        :mod (s6f / 又)
        :ord (s6g / ordinal-entity :value 1)
        :aspect performance)
    :op2 (s6h / 停课-01
        :ARG0 (s6i / 学校 :place (s6j / 港 :mod (s6k / 全)))
        :aspect performance)
    :op3 (s6l / 上班-01
        :ARG0 (s6m / 族 :mod (s6o / 上班) :quant (s6p / 大部分))
        :polarity -
        :aspect state)
    :op4 (s6q / 指-02
        :ARG0 (s6r / organization :name (s6n2 / name :op1 "医管局")
            :ARG1-of (s6s / identity-91 :ARG2 (s6t / 机构 :mod (s6u / 公立) :mod (s6v / 医疗))))
        :ARG1 (s6w / and
            :op1 (s6x / 受伤-01
                :ARG0 (s6y / 人 :quant 110)
                :place (s6z / 暴雨)
                :temporal (s6a2 / date-entity :weekday (s6b2 / 星期五) :dayperiod (s6c2 / 下午))
                :aspect performance)
            :op2 (s6d2 / 送院-00 :ARG0 s6y :aspect performance)
            :op3 (s6e2 / 严重-01
                :ARG0 (s6f2 / 情况 :possessor (s6g2 / 人 :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / organization :name (s7n / name :op1 "天文台"))
        :ARG1 (s7d / 雨量 :quant 158.1 :unit (s7e / 毫米) :mod (s7f / 每小时))
        :temporal (s7g / date-entity :weekday (s7h / 星期四) :dayperiod (s7i / 晚) :time (s7j / h23m00))
        :temporal (s7k / 至 :op1 (s7l / 午夜))
        :aspect performance)
    :op2 (s7m / 创下-01
        :ARG0 s7d
        :ARG1 (s7o / 高 :mod (s7p / 最))
        :temporal (s7q / 以来 :op1 (s7r / date-entity :year 1884) :mod (s7s / 纪录))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city :name (s8n / name :op1 "深圳")
            :ARG0-of (s8e / 隔-01 :ARG1 (s8f / 河 :quant 1)))
        :mod (s8g / 同样)
        :aspect state)
    :op2 (s8h / 遭遇-01
        :ARG0 (s8i / 出入口 :part-of (s8j / station :name (s8n2 / name :op1 "深圳" :op2 "火车站")
            :ARG0-of (s8k / 位于-01 :ARG1 (s8l / city-district :name (s8n3 / name :op1 "罗湖")) :aspect state)))
        :ARG1 (s8m / 浸-01 :ARG2 (s8o / 水))
        :mod (s8p / 同样)
        :aspect performance)
    :op3 (s8q / 困-01
        :ARG1 (s8r / 人 :quant (s8s / 左右 :op1 100))
        :ARG2 (s8t / 内 :op1 s8j)
        :aspect state)
    :op4 (s8u / 停驶-00
        :ARG1 (s8v / 列车 :source s8d :goal (s8w / 地 :quant (s8x / 多)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG0 (s9c / implicit-argument)
        :ARG1 (s9d / 降雨量 :quant 465.5 :unit (s9e / 毫米)
            :duration (s9f / temporal-quantity :quant 12 :unit (s9g / 小时)))
        :temporal (s9h / date-entity :day 8)
        :aspect performance)
    :op2 (s9i / 创下-01
        :ARG0 s9d
        :ARG1 (s9j / 高 :mod (s9k / 新))
        :place (s9l / 当地)
        :mod (s9m / 同样)
        :temporal (s9o / 以来 :op1 (s9p / 纪录))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city :name (s10n / name :op1 "深圳"))
    :ARG1 (s10c / and
        :op1 (s10d / 排洪-00
            :ARG0 s10b
            :ARG1-of (s10e / 开始-01)
            :temporal (s10f / date-entity :time (s10g / h00m15))
            :aspect performance)
        :op2 (s10h / 加大-01
            :ARG0 s10b
            :ARG1 (s10i / 流量 :topic (s10j / 排洪-00))
            :temporal (s10k / 后 :op1 (s10l / temporal-quantity :quant 3 :unit (s10m / 小时)))
            :aspect performance))
    :temporal (s10o / date-entity :weekday (s10p / 星期五) :dayperiod (s10q / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization :name (s11n / name :op1 "港府"))
        :ARG1 (s11d / 排洪-00 :temporal (s11e / 零时))
        :temporal (s11f / date-entity :day 7 :time (s11g / h23m44))
        :aspect performance)
    :op2 (s11h / 指-02
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 接获-01
                :ARG0 (s11l / implicit-argument)
                :ARG1 (s11m / 通知-01 :ARG0 (s11o / city :name (s11n2 / name :op1 "深圳")))
                :manner (s11p / 提早-01 :extent (s11q / temporal-quantity :quant 45 :unit (s11r / 分钟)))
                :aspect performance)
            :op2 (s11s / 联络-01
                :ARG0 s11l
                :ARG1 (s11t / 部门 :mod (s11u / 各))
                :purpose (s11v / 准备-01 :aspect performance)
                :aspect performance))
        :aspect performance)
    :op3 (s11w / 表示-01
        :ARG0 s11i
        :ARG1 (s11x / 有-03
            :ARG0 (s11y / and
                :op1 (s11z / 浸-01 :ARG2 (s11a2 / 水) :place (s11b2 / 区 :quant (s11c2 / 多)))
                :op2 (s11d2 / 排洪-00))
            :ARG1 (s11e2 / 关系 :mod (s11f2 / 直接))
            :polarity -
            :mod (s11g2 / 似乎)
            :aspect state)
        :mod (s11h2 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-01
        :ARG0 (s12c / government-organization :name (s12n / name :op1 "港府"))
        :ARG1 (s12d / 雨势 :possessor (s12e / city :name (s12n2 / name :op1 "香港")))
        :manner (s12f / 五百年一遇)
        :aspect performance)
    :op2 (s12g / identity-91
        :ARG1 s12d
        :ARG2 (s12h / 概率
            :topic (s12i / 达到-01
                :ARG0 (s12j / 雨量 :mod (s12k / 记载 :mod (s12l / 过往)))
                :ARG1 (s12m / 雨势 :mod (s12o / 如此))
                :frequency (s12p / 每年)
                :aspect performance)
            :ARG1-of (s12q / identity-91 :ARG2 (s12r / percentage-entity :value 0.2)))
        :aspect state)
    :op3 (s12s / 应对-01
        :ARG0 s12c
        :polarity -
        :manner (s12t / 提早-01 :degree (s12u / 大幅))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13c / have-org-role-91
            :ARG2 (s13d / government-organization :name (s13n2 / name :op1 "政务司"))
            :ARG3 (s13e / 司长)))
    :ARG1 (s13f / and
        :op1 (s13g / 大-01 :ARG0 (s13h / 雨势) :degree intensifier :aspect state)
        :op2 (s13i / 提及-01 :ARG0 (s13j / 同事) :ARG1 (s13k / identity-91 :ARG1 (s13l / thing :refer-person 3rd :refer-number singular) :ARG2 (s13m / 五百年一遇) :aspect state) :aspect performance)
        :op3 (s13o / and
            :op1 (s13p / 大-01 :ARG0 (s13q / 雨) :aspect state)
            :op2 (s13r / 突然-01 :ARG0 s13q :aspect state))
        :op4 (s13s / have-cause-91
            :ARG1 (s13t / 预告-01
                :ARG0 (s13u / person :refer-person 1st :refer-number plural)
                :polarity -
                :manner (s13v / 提早-01 :degree (s13w / 大幅))
                :compared-to (s13x / 应对-01 :ARG0 s13u :ARG1 (s13y / natural-disaster :name (s13n3 / name :op1 "台风" :op2 "苏拉")) :temporal (s13z / 之前))
                :aspect performance)
            :ARG2 (s13a2 / 低
                :ARG0 (s13b2 / 程度 :mod (s13c2 / 可预测))
                :degree intensifier
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 宣布-01
        :ARG0 (s14c / government-organization :name (s14n / name :op1 "政府"))
        :ARG1 (s14d / 启动-01 :ARG0 s14c :ARG1 (s14e / 状况 :mod (s14f / 极端)) :aspect performance)
        :temporal (s14g / date-entity :dayperiod (s14h / 清晨) :time (s14i / h05m30))
        :aspect performance)
    :op2 (s14j / but-91
        :ARG1 (s14k / 要求-03
            :ARG0 s14c
            :ARG1 (s14l / 停课-01 :ARG0 (s14m / 学校 :quant (s14o / 所有)) :aspect performance)
            :aspect performance)
        :ARG2 (s14p / 呼吁-01
            :ARG0 s14c
            :ARG1 (s14q / 雇主)
            :ARG2 (s14r / 参考-01 :ARG0 s14q :ARG1 (s14s / 情况 :mod (s14t / 台风)) :purpose (s14u / 安排-01 :mod (s14v / 工作) :mod (s14w / 弹性)) :aspect performance)
            :mod (s14x / 只)
            :aspect performance))
    :op3 (s14y / 发出-01
        :ARG0 s14c
        :ARG1 (s14z / 指引 :ARG1-of (s14a2 / 指-02
            :ARG1 (s14b2 / 要求-03
                :polarity -
                :ARG1 (s14c2 / 返回-01
                    :ARG0 (s14d2 / 雇员 :ARG1-of (s14e2 / subtract-91 :ARG2 (s14f2 / 人员 :mod (s14g2 / 必要))))
                    :ARG1 (s14h2 / 地点 :mod (s14i2 / 工作))
                    :aspect performance)
                :aspect habitual)))
        :mod (s14j2 / 另)
        :mod (s14k2 / 才)
        :temporal (s14l2 / 直至 :op1 (s14m2 / date-entity :dayperiod (s14n2 / 早上) :time (s14o2 / h07m00)))
        :aspect performance)
    :op4 (s14p2 / 解释-01
        :ARG0 (s14q2 / 当局)
        :ARG1 (s14r2 / identity-91 :ARG1 s14z :ARG2 (s14s2 / 资料 :mod (s14t2 / 补充)) :aspect state)
        :aspect performance)
    :op5 (s14u2 / 指-02
        :ARG0 s14q2
        :ARG1 (s14v2 / 行之有效-00 :ARG0 (s14w2 / 机制) :aspect state)
        :mod (s14x2 / 又)
        :aspect performance)
    :op6 (s14y2 / 回应-01
        :ARG0 s14q2
        :polarity -
        :ARG1 (s14z2 / 作出-01
            :polarity -
            :ARG0 s14c
            :ARG1 (s14a3 / 要求-03)
            :cause (s14b3 / umr-unknown)
            :temporal (s14c3 / 启动-01 :ARG1 (s14d3 / 情况 :mod (s14e3 / 极端)))
            :aspect performance)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :ARG1 (s15c / 系统 :mod (s15d / 短讯) :mod (s15e / 紧急)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / monetary-quantity :quant 150000000 :unit (s15h / 港元))
                :aspect performance))
        :polarity -
        :place (s15i / 中 :op1 (s15j / 暴雨))
        :aspect performance)
    :op2 (s15k / 说-01
        :ARG0 (s15l / individual-person :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15o / have-org-role-91
                :ARG2 (s15p / government-organization :name (s15n2 / name :op1 "政务司"))
                :ARG3 (s15q / 司长 :mod (s15r / 副))))
        :ARG1 (s15s / have-cause-91
            :ARG1 (s15t / 必要-01
                :polarity -
                :ARG0 (s15u / 发信-01 :instrument s15c
                    :purpose (s15v / 告知-01 :ARG1 (s15w / 市民) :ARG2 (s15x / 情况 :mod (s15y / 明显) :mod (s15z / 如此)) :aspect performance)
                    :aspect performance)
                :aspect state)
            :ARG2 (s15a2 / 认为-01
                :ARG0 (s15b2 / person :refer-person 1st :refer-number singular)
                :ARG1 (s15c2 / 知道-01
                    :ARG0 (s15d2 / 公众 :mod (s15e2 / 清醒) :quant (s15f2 / 所有))
                    :ARG1 (s15g2 / 降-01 :ARG1 (s15h2 / 暴雨))
                    :mod (s15i2 / 都)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1h)
               (s1h :overlap s1i)
               (s1i :before s1r)
               (s1r :overlap s1w)
               (document-creation-time :before s2a)
               (s2a :overlap s2o)
               (document-creation-time :before s3j)
               (s3j :overlap s3p)
               (s3j :overlap s3t)
               (document-creation-time :before s4b)
               (s4b :before s4p)
               (document-creation-time :overlap s4r)
               (document-creation-time :before s5b)
               (s5b :overlap s5v)
               (document-creation-time :before s6b)
               (s6b :before s6h)
               (s6b :overlap s6l)
               (document-creation-time :before s6q)
               (s6q :after s6x)
               (s6x :overlap s6d2)
               (document-creation-time :before s7b)
               (s7b :overlap s7m)
               (document-creation-time :before s8b)
               (s8b :overlap s8h)
               (s8h :overlap s8q)
               (s8h :overlap s8u)
               (document-creation-time :before s9b)
               (s9b :overlap s9i)
               (document-creation-time :before s10a)
               (s10a :after s10d)
               (s10d :before s10h)
               (document-creation-time :before s11b)
               (s11b :overlap s11h)
               (s11h :overlap s11k)
               (s11k :after s11s)
               (s11h :overlap s11w)
               (document-creation-time :before s12b)
               (s12b :overlap s12g)
               (s12b :overlap s12s)
               (document-creation-time :before s13a)
               (s13a :overlap s13g)
               (document-creation-time :before s14b)
               (s14b :after s14d)
               (s14b :overlap s14j)
               (s14j :before s14y)
               (document-creation-time :before s14p2)
               (s14p2 :overlap s14u2)
               (s14u2 :overlap s14y2)
               (document-creation-time :before s15k)
               (s15k :overlap s15b)
               (s15k :overlap s15a2))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s1i)
            (author :full-affirmative s1m)
            (author :full-affirmative s1p)
            (author :full-affirmative s1r)
            (author :full-affirmative s1w)
            (author :full-affirmative s2a)
            (author :full-affirmative s2i)
            (author :full-affirmative s2o)
            (author :full-affirmative s3b)
            (author :full-affirmative s3j)
            (author :full-affirmative s3p)
            (author :full-affirmative s3t)
            (author :full-affirmative s3d)
            (author :full-affirmative s4b)
            (author :full-affirmative s4p)
            (author :full-affirmative s4r)
            (author :full-affirmative s4v)
            (author :full-affirmative s5b)
            (author :full-affirmative s5v)
            (author :full-affirmative s6b)
            (author :full-affirmative s6h)
            (author :full-negative s6l)
            (author :full-affirmative s6q)
            (author :full-affirmative s6x)
            (author :full-affirmative s6d2)
            (author :full-affirmative s6e2)
            (author :full-affirmative s7b)
            (author :full-affirmative s7m)
            (author :full-affirmative s8b)
            (author :full-affirmative s8h)
            (author :full-affirmative s8q)
            (author :full-affirmative s8k)
            (author :full-affirmative s8u)
            (author :full-affirmative s9b)
            (author :full-affirmative s9i)
            (author :full-affirmative s10a)
            (author :full-affirmative s10d)
            (author :full-affirmative s10h)
            (author :full-affirmative s11b)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11s)
            (author :full-affirmative s11v)
            (author :full-affirmative s11w)
            (author :neutral-affirmative s11x)
            (author :full-affirmative s12b)
            (author :full-affirmative s12g)
            (author :full-affirmative s12i)
            (author :full-negative s12s)
            (author :full-affirmative s13a)
            (author :full-affirmative s13g)
            (author :full-affirmative s13i)
            (author :full-affirmative s13k)
            (author :full-affirmative s13p)
            (author :full-affirmative s13r)
            (author :full-affirmative s13a2)
            (author :full-negative s13t)
            (author :full-affirmative s13x)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s14k)
            (author :full-affirmative s14l)
            (author :full-affirmative s14p)
            (author :full-affirmative s14r)
            (author :full-affirmative s14y)
            (author :full-negative s14b2)
            (author :full-negative s14c2)
            (author :full-affirmative s14p2)
            (author :full-affirmative s14r2)
            (author :full-affirmative s14u2)
            (author :full-affirmative s14v2)
            (author :full-affirmative s14y2)
            (author :full-negative s14z2)
            (author :full-affirmative s14c3)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15k)
            (author :full-affirmative s15a2)
            (author :full-affirmative s15c2)
            (author :full-negative s15t)
            (author :full-negative s15u)
            (author :full-negative s15v))
    :coref ((s1d :same-entity s2e)
            (s2e :same-entity s4h)
            (s1e :same-entity s8d)
            (s8d :same-entity s10b)
            (s10b :same-entity s11o)
            (s1b :same-entity s2b)
            (s2b :same-entity s6z)
            (s5c :same-entity s7c)
            (s6c :same-entity s14c)
            (s1x :same-entity s14q2)
            (s1w :same-event s12b)
            (s1y :same-entity s12d)
            (s1c :same-entity s1c)
            (s11c :same-entity s12c)
            (s12d :same-entity s13h)
            (s14d :same-event s6b)))

Correction to the coref group: the triple `(s1c :same-entity s1c)` links a node to itself, so drop it. The remaining coref triples stand as written.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 重创-01
        :ARG0 (s1c / 暴雨)
        :ARG1 (s1d / and
            :op1 (s1e / city
                :name (s1f / name :op1 "香港"))
            :op2 (s1g / city
                :name (s1h / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1i / 出现-01
        :ARG0 (s1j / 地
            :quant (s1k / 多))
        :ARG1 (s1l / and
            :op1 (s1m / 浸-01
                :ARG2 (s1n / 水)
                :aspect performance)
            :op2 (s1o / 倾泻-01
                :ARG1 (s1p / 泥
                    :mod (s1q / 山))
                :aspect performance))
        :aspect performance)
    :op3 (s1r / 启动-01
        :ARG0 s1e
        :ARG1 (s1s / 情况
            :mod (s1t / 极端))
        :duration (s1u / temporal-quantity
            :quant 16
            :unit (s1v / 小时))
        :aspect performance)
    :op4 (s1w / 形容-03
        :ARG0 (s1x / 当局)
        :ARG1 (s1y / 雨势)
        :ARG2 (s1z / 遇-01
            :ARG1 s1y
            :frequency (s1a2 / rate-entity-91
                :ARG1 1
                :ARG2 (s1b2 / temporal-quantity
                    :quant 500
                    :unit (s1c2 / 年)))
            :aspect state)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-03
        :ARG1 (s2c / 暴雨)
        :place (s2d / 区
            :quant (s2e / 各)
            :part-of (s2f / city
                :name (s2g / name :op1 "香港")))
        :manner (s2h / 普遍)
        :temporal (s2i / date-entity
            :day 7)
        :cause (s2j / 影响-01
            :ARG0 (s2k / 云带
                :ARG1-of (s2l / 残留-00
                    :aspect state)
                :part-of (s2m / natural-disaster
                    :name (s2n / name :op1 "风暴" :op2 "海葵")))
            :ARG1 s2d
            :aspect process)
        :aspect process)
    :op2 (s2o / 涌入-01
        :ARG0 (s2p / 洪水)
        :ARG1 (s2q / and
            :op1 (s2r / 大堂)
            :op2 (s2s / 月台)
            :part-of (s2t / station
                :name (s2u / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :place (s3e / 邻近
                :op1 (s3f / 地铁站)))
        :ARG2 (s3g / 区
            :mod (s3h / 重灾)
            :mod (s3i / 另)
            :quant 1
            :unit (s3j / 个))
        :aspect state)
    :op2 (s3k / 淹没-01
        :ARG1 (s3l / 餐厅
            :place (s3m / 底层
                :mod (s3n / 地下)))
        :temporal (s3o / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3q / 洪水)
        :ARG1 (s3r / 电梯
            :mod (s3s / 扶手))
        :aspect process)
    :op4 (s3t / 漂浮-01
        :ARG0 (s3u / 杂物
            :example (s3v / and
                :op1 (s3w / 桌椅)
                :op2 (s3x / 等)))
        :aspect process))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有))
        :place (s4h / city
            :name (s4i / name :op1 "香港"))
        :mod (s4j / 几乎)
        :mod (s4k / 都)
        :duration (s4l / temporal-quantity
            :quant (s4m / 数)
            :unit (s4n / 小时))
        :aspect performance)
    :op2 (s4o / 恢复-01
        :ARG0 s4c
        :temporal (s4p / 直至
            :op1 (s4q / 下午))
        :aspect performance)
    :op3 (s4r / 需要-02
        :ARG0 (s4s / 站点
            :quant (s4t / 多个)
            :part-of (s4u / company
                :name (s4v / name :op1 "港铁")))
        :ARG2 (s4w / 关闭-01
            :ARG1 s4s
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / 机构
            :mod (s5d / 气象)
            :ARG1-of (s5e / identity-91
                :ARG2 (s5f / organization
                    :name (s5g / name :op1 "天文台"))))
        :ARG1 (s5h / 信号
            :mod (s5i / 警告)
            :topic (s5j / 暴雨)
            :mod (s5k / and
                :op1 (s5l / 黄色)
                :op2 (s5m / 红色)
                :op3 (s5n / 黑色
                    :mod (s5o / 级别
                        :ARG1-of (s5p / have-degree-91
                            :ARG2 (s5q / 高)
                            :ARG3 (s5r / 最))))))
        :temporal (s5s / 内
            :op1 (s5t / temporal-quantity
                :quant 2
                :unit (s5u / 小时)))
        :manner (s5v / 相继)
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5x / 雨
            :mod (s5y / 黑))
        :duration (s5z / 超过-01
            :ARG1 (s5a2 / temporal-quantity
                :quant 16
                :unit (s5b2 / 小时)))
        :mod (s5c2 / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6b / 启动-01
        :ARG0 (s6c / government-organization
            :name (s6d / name :op1 "政府"))
        :ARG1 (s6e / 情况
            :mod (s6f / 极端))
        :mod (s6g / 又)
        :ord (s6h / ordinal-entity :value 1)
        :aspect performance)
    :op2 (s6i / 停课-01
        :ARG0 (s6j / 学校
            :quant (s6k / 全)
            :place (s6l / 港))
        :aspect performance)
    :op3 (s6m / 上班-01
        :polarity -
        :ARG0 (s6n / 上班族
            :quant (s6o / 大部分))
        :aspect state)
    :op4 (s6p / 指-02
        :ARG0 (s6q / 机构
            :mod (s6r / 公立)
            :mod (s6s / 医疗)
            :ARG1-of (s6t / identity-91
                :ARG2 (s6u / government-organization
                    :name (s6v / name :op1 "医管局"))))
        :ARG1 (s6w / and
            :op1 (s6x / consecutive
                :op1 (s6y / 受伤-01
                    :ARG0 (s6z / 人
                        :quant 110)
                    :place (s6a2 / 暴雨)
                    :temporal (s6b2 / date-entity
                        :weekday (s6c2 / 星期五)
                        :dayperiod (s6d2 / 下午))
                    :aspect performance)
                :op2 (s6e2 / 送院-00
                    :ARG1 s6z
                    :aspect performance))
            :op2 (s6f2 / 严重-01
                :ARG0 (s6g2 / 情况
                    :possessor (s6h2 / 人
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / organization
            :name (s7d / name :op1 "天文台"))
        :ARG1 (s7e / 雨量
            :quant 158.1
            :unit (s7f / 毫米)
            :frequency (s7g / rate-entity-91
                :ARG2 (s7h / temporal-quantity
                    :quant 1
                    :unit (s7i / 小时))))
        :temporal (s7j / between
            :op1 (s7k / date-entity
                :weekday (s7l / 星期四)
                :dayperiod (s7m / 晚)
                :time (s7n / h23m00))
            :op2 (s7o / date-entity
                :dayperiod (s7p / 午夜)))
        :aspect performance)
    :op2 (s7q / 创下-01
        :ARG0 s7e
        :ARG1 (s7r / 高
            :mod (s7s / 最)
            :temporal (s7t / 以来
                :op1 (s7u / 纪录
                    :temporal (s7v / date-entity
                        :year 1884))))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :mod (s8f / 一河之隔))
        :mod (s8g / 同样)
        :aspect performance)
    :op2 (s8h / 遭遇-01
        :ARG0 (s8i / 出入口
            :part-of (s8j / station
                :name (s8k / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8l / 位于-01
                    :ARG1 (s8m / city-district
                        :name (s8n / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8o / 浸-01
            :ARG2 (s8p / 水)
            :aspect performance)
        :mod (s8q / 同样)
        :aspect performance)
    :op3 (s8r / 困-01
        :ARG1 (s8s / 人
            :quant (s8t / 左右
                :op1 100))
        :ARG2 (s8u / 内
            :op1 (s8v / 站))
        :aspect state)
    :op4 (s8w / 须-01
        :ARG0 (s8x / 列车
            :ARG0-of (s8y / 开往-01
                :ARG1 s8d
                :ARG2 (s8z / 地
                    :quant (s8a2 / 多))
                :aspect habitual))
        :ARG1 (s8b2 / 停驶-00
            :ARG1 s8x
            :aspect performance)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant 465.5
            :unit (s9d / 毫米)
            :duration (s9e / temporal-quantity
                :quant 12
                :unit (s9f / 小时)))
        :temporal (s9g / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9h / 创下-01
        :ARG0 s9c
        :ARG1 (s9i / 高
            :mod (s9j / 新)
            :temporal (s9k / 以来
                :op1 (s9l / 纪录)))
        :place (s9m / 当地)
        :mod (s9n / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / and
        :op1 (s10e / 排洪-01
            :ARG0 s10b
            :ARG1-of (s10f / 开始-01)
            :temporal (s10g / date-entity
                :time (s10h / h00m15))
            :aspect performance)
        :op2 (s10i / 加大-01
            :ARG0 s10b
            :ARG1 (s10j / 流量
                :mod (s10k / 排洪-01
                    :aspect performance))
            :temporal (s10l / 后
                :op1 (s10m / temporal-quantity
                    :quant 3
                    :unit (s10n / 小时)))
            :aspect performance))
    :temporal (s10o / date-entity
        :weekday (s10p / 星期五)
        :dayperiod (s10q / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-01
            :temporal (s11f / date-entity
                :time (s11g / h00m00))
            :aspect performance)
        :temporal (s11h / date-entity
            :day 7
            :time (s11i / h23m44))
        :aspect performance)
    :op2 (s11j / 指-02
        :ARG0 (s11k / 官员)
        :ARG1 (s11l / and
            :op1 (s11m / 提早-01
                :ARG1 (s11n / 接获-01
                    :ARG0 (s11o / implicit-argument)
                    :ARG1 (s11p / 通知
                        :possessor (s11q / city
                            :name (s11r / name :op1 "深圳")))
                    :aspect performance)
                :ARG2 (s11s / temporal-quantity
                    :quant 45
                    :unit (s11t / 分钟))
                :aspect performance)
            :op2 (s11u / 联络-01
                :ARG0 (s11v / implicit-argument)
                :ARG1 (s11w / 部门
                    :quant (s11x / 各))
                :purpose (s11y / 准备-01
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op3 (s11z / 表示-01
        :ARG0 s11k
        :ARG1 (s11a2 / 有-03
            :polarity -
            :ARG0 (s11b2 / and
                :op1 (s11c2 / 浸-01
                    :ARG2 (s11d2 / 水)
                    :place (s11e2 / 区
                        :quant (s11f2 / 多))
                    :aspect state)
                :op2 (s11g2 / 排洪-01
                    :aspect performance))
            :ARG1 (s11h2 / 关系
                :mod (s11i2 / 直接))
            :aspect state)
        :mod (s11j2 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 势
            :mod (s12f / 雨)
            :possessor (s12g / city
                :name (s12h / name :op1 "香港")))
        :ARG2 (s12i / 遇-01
            :ARG1 s12e
            :frequency (s12j / rate-entity-91
                :ARG1 1
                :ARG2 (s12k / temporal-quantity
                    :quant 500
                    :unit (s12l / 年)))
            :aspect state)
        :aspect performance)
    :op2 (s12m / identity-91
        :ARG1 s12i
        :ARG2 (s12n / 概率
            :quant 0.002
            :topic (s12o / 达到-01
                :ARG0 (s12p / 雨量
                    :ARG1-of (s12q / 记载-01
                        :temporal (s12r / 过往)))
                :ARG1 (s12s / 势
                    :mod (s12t / 如此))
                :frequency (s12u / 每年)
                :aspect habitual))
        :aspect state)
    :op3 (s12v / 提早-01
        :polarity -
        :ARG1 (s12w / 应对-01
            :aspect performance)
        :manner (s12x / 大幅)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-91
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / have-cause-91
        :ARG1 (s13i / 提早-01
            :polarity -
            :ARG1 (s13j / 预告-01
                :ARG0 (s13k / person
                    :refer-person 1st
                    :refer-number plural)
                :aspect performance)
            :manner (s13l / 大幅)
            :aspect performance)
        :ARG2 (s13m / and
            :op1 (s13n / have-mod-91
                :ARG1 (s13o / 雨势)
                :ARG2 (s13p / 大
                    :degree intensifier)
                :topic (s13q / 雨
                    :mod (s13r / 大)
                    :mod (s13s / 这场))
                :aspect state)
            :op2 (s13t / 提及-01
                :ARG0 (s13u / 同事)
                :ARG1 (s13v / identity-91
                    :ARG1 (s13w / thing
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG2 (s13x / 遇-01
                        :ARG1 s13o
                        :frequency (s13y / rate-entity-91
                            :ARG1 1
                            :ARG2 (s13z / temporal-quantity
                                :quant 500
                                :unit (s13a2 / 年)))
                        :aspect state)
                    :aspect state)
                :aspect performance)
            :op3 (s13b2 / and
                :op1 (s13c2 / have-mod-91
                    :ARG1 (s13d2 / 雨)
                    :ARG2 (s13e2 / 大)
                    :aspect state)
                :op2 (s13f2 / have-mod-91
                    :ARG1 s13d2
                    :ARG2 (s13g2 / 突然)
                    :aspect state))
            :op4 (s13h2 / have-mod-91
                :ARG1 (s13i2 / 程度
                    :mod (s13j2 / 可预测))
                :ARG2 (s13k2 / 低
                    :degree intensifier)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / but-91
        :ARG1 (s14c / 宣布-01
            :ARG0 (s14d / government-organization
                :name (s14e / name :op1 "政府"))
            :ARG1 (s14f / and
                :op1 (s14g / 启动-01
                    :ARG0 s14d
                    :ARG1 (s14h / 状况
                        :mod (s14i / 极端))
                    :aspect performance)
                :op2 (s14j / 要求-02
                    :ARG0 s14d
                    :ARG1 (s14k / 学校
                        :quant (s14l / 所有))
                    :ARG2 (s14m / 停课-01
                        :ARG0 s14k
                        :aspect performance)
                    :aspect performance))
            :temporal (s14n / date-entity
                :dayperiod (s14o / 清晨)
                :time (s14p / h05m30))
            :aspect performance)
        :ARG2 (s14q / and
            :op1 (s14r / 呼吁-01
                :ARG0 s14d
                :ARG1 (s14s / 雇主)
                :ARG2 (s14t / 参考-01
                    :ARG0 s14s
                    :ARG1 (s14u / 情况
                        :mod (s14v / 台风))
                    :purpose (s14w / 安排-01
                        :mod (s14x / 弹性)
                        :topic (s14y / 工作)
                        :aspect performance)
                    :aspect performance)
                :mod (s14z / 只)
                :aspect performance)
            :op2 (s14a2 / 发出-01
                :ARG0 s14d
                :ARG1 (s14b2 / 指引
                    :ARG0-of (s14c2 / 指-02
                        :ARG1 (s14d2 / 要求-02
                            :polarity -
                            :ARG1 (s14e2 / 雇员
                                :ARG1-of (s14f2 / subtract-91
                                    :ARG2 (s14g2 / 人员
                                        :mod (s14h2 / 必要))))
                            :ARG2 (s14i2 / 返回-01
                                :ARG0 s14e2
                                :ARG1 (s14j2 / 地点
                                    :mod (s14k2 / 工作))
                                :aspect performance)
                            :aspect habitual)
                        :aspect performance))
                :temporal (s14l2 / 直至
                    :op1 (s14m2 / date-entity
                        :dayperiod (s14n2 / 早上)
                        :time (s14o2 / h07m00)))
                :mod (s14p2 / 才)
                :mod (s14q2 / 另)
                :aspect performance)))
    :op2 (s14r2 / 解释-01
        :ARG0 (s14s2 / 当局)
        :ARG3 (s14t2 / identity-91
            :ARG1 s14b2
            :ARG2 (s14u2 / 资料
                :mod (s14v2 / 补充))
            :aspect state)
        :aspect performance)
    :op3 (s14w2 / 指-02
        :ARG0 s14s2
        :ARG1 (s14x2 / 行之有效-01
            :ARG0 (s14y2 / 机制)
            :aspect state)
        :mod (s14z2 / 又)
        :aspect performance)
    :op4 (s14a3 / 回应-01
        :polarity -
        :ARG0 s14s2
        :ARG1 (s14b3 / 作出-01
            :polarity -
            :ARG0 s14d
            :ARG1 (s14c3 / 要求-01)
            :reason (s14d3 / umr-unknown)
            :temporal (s14e3 / 启动-01
                :ARG1 (s14f3 / 情况
                    :mod (s14g3 / 极端))
                :aspect performance)
            :manner (s14h3 / 一并)
            :aspect performance)
        :manner (s14i3 / 正面)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 紧急)
            :mod (s15e / 短讯)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / 使用-01
                    :ARG1 (s15h / monetary-quantity
                        :quant 150000000
                        :unit (s15i / 港元))
                    :aspect performance)
                :aspect performance))
        :place (s15j / 暴雨)
        :aspect performance)
    :op2 (s15k / 说-01
        :ARG0 (s15l / individual-person
            :name (s15m / name :op1 "卓永兴")
            :ARG1-of (s15n / have-org-role-91
                :ARG2 (s15o / government-organization
                    :name (s15p / name :op1 "政务司"))
                :ARG3 (s15q / 司长
                    :mod (s15r / 副))))
        :ARG1 (s15s / 认为-01
            :ARG0 (s15t / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15u / have-cause-91
                :ARG1 (s15v / 需要-02
                    :polarity -
                    :ARG2 (s15w / 发信-01
                        :ARG0 (s15x / implicit-argument)
                        :ARG1 (s15y / 市民)
                        :instrument s15c
                        :purpose (s15z / 告知-01
                            :ARG1 (s15a2 / 情况
                                :mod (s15b2 / 明显)
                                :mod (s15c2 / 如此))
                            :ARG2 s15y
                            :aspect performance)
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15d2 / 知道-01
                    :ARG0 (s15e2 / 公众
                        :quant (s15f2 / 所有)
                        :mod (s15g2 / 清醒))
                    :ARG1 (s15h2 / 降-03
                        :ARG1 (s15i2 / 暴雨)
                        :aspect process)
                    :mod (s15j2 / 都)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1i)
               (s1b :overlap s1r)
               (s1b :after s1w)
               (document-creation-time :before s2b)
               (s2b :overlap s2o)
               (document-creation-time :before s3k)
               (s3k :overlap s3p)
               (s3k :overlap s3t)
               (document-creation-time :before s4b)
               (s4b :after s4o)
               (document-creation-time :before s5b)
               (s5b :overlap s5w)
               (document-creation-time :before s6b)
               (s6b :overlap s6i)
               (s6b :overlap s6m)
               (document-creation-time :before s6p)
               (s6p :before s6y)
               (s6y :before s6e2)
               (document-creation-time :before s7b)
               (s7b :overlap s7q)
               (document-creation-time :before s8b)
               (s8b :overlap s8h)
               (s8b :overlap s8r)
               (s8b :after s8w)
               (document-creation-time :before s9b)
               (s9b :overlap s9h)
               (document-creation-time :before s10a)
               (s10a :after s10e)
               (s10e :after s10i)
               (document-creation-time :before s11b)
               (s11b :after s11e)
               (document-creation-time :before s11j)
               (s11m :before s11u)
               (document-creation-time :before s11z)
               (document-creation-time :before s12b)
               (document-creation-time :overlap s12m)
               (document-creation-time :before s13a)
               (document-creation-time :before s14c)
               (s14c :overlap s14g)
               (s14c :overlap s14j)
               (s14c :after s14r)
               (s14c :after s14a2)
               (document-creation-time :before s14r2)
               (document-creation-time :before s14w2)
               (document-creation-time :before s14a3)
               (document-creation-time :before s15b)
               (document-creation-time :before s15k))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s1m)
            (author :full-affirmative s1o)
            (author :full-affirmative s1r)
            (author :full-affirmative s1w)
            (author :full-affirmative s1z)
            (author :full-affirmative s2b)
            (author :full-affirmative s2j)
            (author :full-affirmative s2l)
            (author :full-affirmative s2o)
            (author :full-affirmative s3b)
            (author :full-affirmative s3k)
            (author :full-affirmative s3p)
            (author :full-affirmative s3t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4o)
            (author :full-affirmative s4r)
            (author :full-affirmative s4w)
            (author :full-affirmative s5b)
            (author :full-affirmative s5w)
            (author :full-affirmative s6b)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s6y)
            (author :full-affirmative s6e2)
            (author :full-affirmative s6f2)
            (author :full-affirmative s7b)
            (author :full-affirmative s7q)
            (author :full-affirmative s8b)
            (author :full-affirmative s8h)
            (author :full-affirmative s8l)
            (author :full-affirmative s8r)
            (author :full-affirmative s8w)
            (s8w :unspecified s8b2)
            (author :full-affirmative s8y)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11j)
            (author :full-affirmative s11m)
            (author :full-affirmative s11n)
            (author :full-affirmative s11u)
            (author :full-affirmative s11y)
            (author :full-affirmative s11z)
            (author :neutral-negative s11a2)
            (author :full-affirmative s11c2)
            (author :full-affirmative s11g2)
            (author :full-affirmative s12b)
            (author :full-affirmative s12i)
            (author :full-affirmative s12m)
            (author :full-affirmative s12o)
            (author :full-negative s12v)
            (author :full-affirmative s12w)
            (author :full-affirmative s13a)
            (author :full-negative s13i)
            (author :full-negative s13j)
            (author :full-affirmative s13n)
            (author :full-affirmative s13t)
            (author :full-affirmative s13v)
            (author :full-affirmative s13x)
            (author :full-affirmative s13c2)
            (author :full-affirmative s13f2)
            (author :full-affirmative s13h2)
            (author :full-affirmative s14c)
            (author :full-affirmative s14g)
            (author :full-affirmative s14j)
            (author :full-affirmative s14m)
            (author :full-affirmative s14r)
            (author :full-affirmative s14t)
            (author :full-affirmative s14w)
            (author :full-affirmative s14a2)
            (author :full-affirmative s14c2)
            (author :full-negative s14d2)
            (author :full-negative s14i2)
            (author :full-affirmative s14r2)
            (author :full-affirmative s14t2)
            (author :full-affirmative s14w2)
            (author :full-affirmative s14x2)
            (author :full-negative s14a3)
            (author :full-negative s14b3)
            (author :full-affirmative s14e3)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15g)
            (author :full-affirmative s15k)
            (author :full-affirmative s15s)
            (author :full-negative s15v)
            (author :full-negative s15w)
            (author :full-negative s15z)
            (author :full-affirmative s15d2)
            (author :full-affirmative s15h2))
    :coref ((s1e :same-entity s2f)
            (s2f :same-entity s4i)
            (s1g :same-entity s8d)
            (s8d :same-entity s10b)
            (s10b :same-entity s11q)
            (s1e :same-entity s12g)
            (s1c :same-entity s2c)
            (s2c :same-entity s6a2)
            (s5f :same-entity s7c)
            (s6c :same-entity s14d)
            (s11c :same-entity s12c)
            (s1y :same-entity s12e)
            (s1z :same-event s12i)
            (s12i :same-event s13x)
            (s6e :same-event s14f3)
            (s6b :same-event s14g)
            (s7e :same-entity s9c)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1m2 / and
    :snt1 (s1a / and
        :op1 (s1x15 / 重创-01
            :ARG0 (s1x16 / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1c2 / city
                    :name (s1n2 / name
                        :op1 "香港"))
                :op2 (s1c / city
                    :name (s1n / name
                        :op1 "深圳")))
            :aspect performance)
        :op2 (s1x10 / 出现-01
            :ARG0 (s1x13 / 地
                :part s1a2
                :mod (s1x14 / 多))
            :ARG1 (s1a2 / and
                :op1 (s1x12 / 浸-01
                    :ARG2 (s1x18 / 水)
                    :aspect process)
                :op2 (s1x11 / 倾泻-01
                    :ARG1 (s1x17 / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a4 / and
        :op1 (s1x6 / 启动-01
            :ARG0 (s1s / s1c)
            :ARG1 (s1x7 / 情况
                :duration (s1t2 / temporal-quantity
                    :unit (s1x8 / 小时)
                    :quant 16)
                :mod (s1x9 / 极端))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1x5 / 当局)
            :ARG1 (s1x4 / 雨势)
            :ARG2 (s1x2 / 遇-01
                :aspect habitual
                :frequency (s1t / temporal-quantity
                    :unit (s1x3 / 年)
                    :quant 500))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and-91
    :op1 (s2x / 降-01
        :ARG1 (s2x2 / 暴雨)
        :place (s2x3 / 各区
            :part (s2c / city
                :name (s2n4 / name
                    :op1 "香港")))
        :manner (s2x5 / 普遍)
        :cause (s2x6 / 影响-01
            :ARG0 (s2x7 / 云带
                :ARG0-of (s2x4 / 残留-01
                    :cause (s2n2 / natural-disaster
                        :name (s2n3 / name
                            :op1 (s2x9 / 海葵))
                        :ARG1-of (s2i2 / identity-91
                            :ARG2 (s2x8 / 风暴)))))
            :aspect performance)
        :aspect state
        :temporal (s2x10 / 起
            :op1 (s2d / date-entity
                :day 7)))
    :op2 (s2x11 / 涌入-01
        :ARG0 (s2x12 / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2x13 / 大堂)
            :op2 (s2x15 / 月台)
            :part (s2s / station
                :name (s2n / name
                    :op1 "黄大仙"
                    :op2 "站")
                :part (s2x14 / 港铁)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and-91
    :op1 (s3i2 / identity-91
        :ARG1 (s3b / building
            :name (s3n / name
                :op1 "黄大仙"
                :op2 "中心")
            :ARG0-of (s3x / 邻近-01
                :ARG1 (s3x2 / 地铁站)
                :aspect state))
        :ARG2 (s3x6 / 重灾区
            :mod (s3x7 / 另)
            :quant 1
            :unit (s3x8 / 个))
        :aspect state)
    :op2 (s3x9 / 淹没-01
        :ARG1 (s3x10 / 餐厅
            :place (s3x11 / 底层
                :mod (s3x12 / 地下)))
        :aspect performance
        :temporal (s3d / date-entity
            :day 8))
    :op3 (s3x13 / 浸泡-01
        :ARG1 (s3x14 / 电梯
            :mod (s3x15 / 扶手))
        :ARG2 (s3x16 / 洪水)
        :aspect state)
    :op4 (s3x17 / 漂浮-01
        :ARG0 (s3x18 / 杂物
            :ARG2-of (s3i3 / include-91
                :ARG1 (s3a2 / and
                    :op1 (s3x3 / 桌椅)
                    :op2 (s3x4 / 等))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and-91
    :op1 (s4x / 暂停-01
        :ARG1 (s4x2 / 服务-01
            :mod (s4a2 / and
                :op1 (s4x11 / 巴士)
                :op2 (s4x10 / 电车)
                :quant (s4x3 / 所有
                    :mod (s4x4 / 几乎))
                :place (s4c / city
                    :name (s4n / name
                        :op1 "香港"))))
        :duration (s4t / temporal-quantity
            :quant "数"
            :unit (s4u / 小时))
        :mod (s4m / 都)
        :aspect performance)
    :op2 (s4x5 / 恢复-01
        :ARG1 s4x2
        :temporal (s4x6 / 直至
            :op1 (s4t2 / 下午))
        :aspect performance)
    :op3 (s4x7 / 需要-01
        :ARG1 (s4x8 / 关闭-01
            :ARG1 (s4x9 / 站点
                :quant "多"
                :unit (s4x12 / 个)
                :part (s4x13 / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name
                :op1 "天文台")
            :mod (s5x3 / 气象))
        :ARG1 (s5x5 / 信号
            :mod (s5x6 / 警告)
            :mod (s5x7 / 暴雨)
            :mod (s5a2 / and
                :op1 (s5x8 / 黄色)
                :op2 (s5x9 / 红色)
                :op3 (s5x10 / 黑色
                    :ARG1-of (s5i2 / identity-91
                        :ARG2 (s5x11 / 级别
                            :ARG1-of (s5h / have-degree-91
                                :ARG2 (s5x15 / 高)
                                :ARG3 (s5x17 / 最)))))))
        :temporal (s5x12 / 内
            :quant 2
            :unit (s5x13 / 小时))
        :aspect performance
        :manner (s5x16 / 相继))
    :op2 (s5x14 / 维持-01
        :ARG1 (s5n4 / natural-disaster
            :name (s5n5 / name
                :op1 "黑雨"))
        :duration (s5x2 / 超过-01
            :ARG1 (s5t / temporal-quantity
                :unit (s5x4 / 小时)
                :quant 16)
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6s / 情况
            :mod (s6e / 极端))
        :mod (s6a2 / 又)
        :aspect performance
        :cause-of (s6a3 / and
            :op1 (s6x2 / 停课-01
                :ARG0 (s6s2 / 学校
                    :possessor-of (s6x7 / 港
                        :mod (s6x8 / 全)))
                :aspect performance)
            :op2 (s6x3 / 上班-01
                :ARG0 (s6w / 上班族
                    :mod (s6m / 大部分))
                :polarity -
                :aspect state))
        :ord (s6o / ordinal-entity
            :unit (s6x19 / 次)
            :value 1))
    :op2 (s6x4 / 指-02
        :ARG0 (s6g3 / government-organization
            :name (s6n2 / name
                :op1 "医管局")
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x9 / 机构
                    :mod (s6x10 / 公立)
                    :mod (s6x11 / 医疗))))
        :ARG1 (s6a4 / and
            :op1 (s6c / consecutive
                :op1 (s6x5 / 受伤-01
                    :ARG0 (s6x21 / 人
                        :quant 110)
                    :aspect performance
                    :temporal (s6x13 / 暴雨))
                :op2 (s6x6 / 送院-00
                    :ARG0 (s6x14 / 人)
                    :aspect performance))
            :op2 (s6x15 / 严重-01
                :ARG0 (s6x16 / 情况
                    :possessor-of (s6x17 / 人
                        :quant 4))
                :aspect state)
            :temporal (s6d / date-entity
                :weekday (s6x12 / 星期五)
                :dayperiod (s6x20 / 下午)))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name
            :op1 "天文台"))
    :ARG1 (s7x4 / 雨量
        :quant 158.1
        :unit (s7x5 / 毫米)
        :frequency (s7x3 / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7x11 / 高)
            :ARG3 (s7x12 / 最)
            :range (s7x13 / 以来
                :op1 (s7x14 / 纪录
                    :ARG1-of (s7h2 / have-start-91
                        :ARG2 (s7d2 / date-entity
                            :year 1884))))))
    :aspect performance
    :duration (s7r / range-91
        :ARG1 (s7d3 / date-entity
            :time (s7x7 / 23h00m))
        :ARG2 (s7d4 / date-entity
            :dayperiod (s7x2 / 午夜))
        :temporal (s7d / date-entity
            :weekday (s7x6 / 星期四)
            :dayperiod (s7x16 / 晚))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 影响-01
        :ARG0 (s8x5 / 暴雨)
        :ARG1 (s8c / city
            :name (s8n / name
                :op1 "深圳")
            :ARG0-of (s8x3 / 隔-01
                :ARG1 (s8x16 / 河
                    :quant 1)
                :aspect state))
        :mod (s8x6 / 同样)
        :aspect performance)
    :op2 (s8x7 / 遭遇-01
        :ARG0 (s8x8 / 出入口
            :part (s8s / station
                :name (s8n2 / name
                    :op1 "深圳"
                    :op2 "火车站")
                :ARG0-of (s8x2 / 位于-01
                    :ARG1 (s8c2 / city-district
                        :name (s8n3 / name
                            :op1 "罗湖")))))
        :ARG1 (s8x11 / 浸-01
            :ARG2 (s8x19 / 水)
            :aspect process)
        :mod (s8x12 / 同样)
        :aspect performance
        :cause-of (s8a2 / and
            :op1 (s8x17 / 困-01
                :ARG1 (s8x20 / 人
                    :quant (s8x21 / 约
                        :quant 100))
                :ARG2 (s8x18 / 站内
                    :part s8s)
                :aspect state)
            :op2 (s8x4 / 停驶-00
                :ARG1 (s8x9 / 列车
                    :ARG0-of (s8x10 / 开往-01
                        :ARG1 (s8x15 / 深圳)
                        :ARG2 (s8x13 / 地
                            :mod (s8x14 / 多))))
                :aspect state))))

# ::snt 9
# sentence level graph:
(s9x / 录得-01
    :ARG1 (s9x2 / 降雨量
        :quant 465.5
        :unit (s9x3 / 毫米)
        :duration (s9x4 / 小时
            :quant 12)
        :ARG1-of (s9h / have-degree-91
            :ARG2 (s9x5 / 高)
            :ARG3 (s9x6 / 新)
            :range (s9x7 / 以来
                :op1 (s9x8 / 纪录
                    :ARG2-of (s9e / exist-91
                        :ARG1 (s9x9 / 当地))))))
    :temporal (s9d / date-entity
        :day 8)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c2 / city
        :name (s10n / name
            :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10x2 / 排洪-01
            :aspect activity
            :temporal (s10d2 / date-entity
                :time (s10x8 / 00h15m)))
        :op2 (s10x3 / 加大-01
            :ARG1 (s10x4 / 流量
                :mod (s10x5 / 排洪-01)
                :aspect performance)
            :aspect performance
            :temporal (s10x7 / 后
                :op1 (s10t / temporal-quantity
                    :unit (s10x9 / 小时)
                    :quant 3))))
    :temporal (s10d3 / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10x6 / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name
                :op1 "港府"))
        :ARG1 (s11x2 / 排洪-01
            :temporal (s11d / date-entity
                :time (s11x19 / 00h00m))
            :aspect activity)
        :aspect performance
        :temporal (s11d3 / date-entity
            :day 7
            :time (s11x21 / 23h44m)))
    :op2 (s11x3 / 指-02
        :ARG0 (s11x12 / 官员)
        :ARG1 (s11a3 / and
            :op1 (s11x4 / 接获-01
                :ARG0 s11g
                :ARG1 (s11x13 / 通知
                    :source (s11c / city
                        :name (s11n2 / name
                            :op1 "深圳")))
                :temporal (s11x5 / 提早-01
                    :ARG2 (s11t / temporal-quantity
                        :unit (s11x9 / 分钟)
                        :quant 45))
                :aspect performance)
            :op2 (s11x6 / 联络-01
                :ARG0 s11g
                :ARG1 (s11x14 / 部门
                    :mod (s11x15 / 各))
                :ARG2 (s11x7 / 准备-02
                    :ARG0 (s11s / s11x15)
                    :aspect process)
                :aspect performance))
        :aspect state)
    :op3 (s11x8 / 表示-01
        :ARG0 s11g
        :ARG1 (s11e / exist-91
            :ARG1 (s11a2 / and
                :op1 (s11x10 / 浸-01
                    :ARG2 (s11x16 / 水)
                    :aspect process
                    :place (s11x17 / 区
                        :mod (s11x18 / 多)))
                :op2 s11x2)
            :ARG2 (s11x20 / 关系
                :mod (s11x11 / 直接))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / 形容-01
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "港府"))
    :ARG1 (s12r / 雨势
        :possessor-of (s12l2 / city
            :name (s12n2 / name
                :op1 "香港")))
    :ARG2 (s12e / 遇-01
        :frequency (s12r3 / rate-entity-91
            :ARG1 1
            :ARG3 (s12t / temporal-quantity
                :quant 500
                :unit (s12x3 / 年)))
        :aspect habitual)
    :aspect state
    :ARG1-of (s12h2 / have-reason-91
        :ARG2 (s12h3 / have-value-91
            :ARG1 (s12x4 / 概率
                :mod (s12x6 / 达到-01
                    :ARG1 (s12x8 / 雨势
                        :mod (s12x9 / 如此))
                    :frequency (s12r5 / rate-entity-91
                        :ARG3 (s12t2 / temporal-quantity
                            :quant 1
                            :unit (s12x7 / 年)))))
            :ARG2 (s12r2 / rate-entity-91
                :ARG1 (s12x5 / 千分之二))
            :source (s12x10 / 雨量
                :ARG1-of (s12x11 / 记载-01
                    :aspect performance
                    :temporal (s12x12 / 过往)))
            :ARG2-of (s12h4 / have-reason-91
                :ARG1 (s12x2 / 应对-01
                    :aspect state
                    :ARG1-of (s12x13 / 提早-01
                        :ARG2 (s12x14 / 大幅))
                    :polarity -)))))

# ::snt 13
# sentence level graph:
(s13x / 说-01
    :ARG0 (s13i2 / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13n2 / name
                    :op1 "政务司"))
            :ARG3 (s13r / 司长)))
    :ARG1 (s13a2 / and
        :op1 (s13x2 / 大-01
            :ARG0 (s13x17 / 雨势
                :possessor-of (s13x20 / 大雨
                    :mod (s13x15 / 这场))
                :ARG1-of (s13h3 / have-degree-92
                    :ARG2 (s13x14 / 非常)))
            :aspect state)
        :op2 (s13x13 / 提及-01
            :ARG0 (s13x22 / 同事
                :ARG2-of (s13h2 / have-rel-role-91
                    :ARG1 s13i2))
            :ARG1 (s13x23 / 遇-01
                :ARG1 s13x20
                :aspect habitual
                :frequency (s13r2 / rate-entity
                    :ARG1 1
                    :ARG3 (s13t / temporal-quantity
                        :quant 500
                        :unit (s13x12 / 年))))
            :aspect performance
            :mod (s13x5 / 正如))
        :op3 (s13a3 / and
            :op1 (s13x26 / 大-01
                :ARG0 s13x20
                :aspect state)
            :op2 (s13x28 / 突然-01
                :ARG0 s13x20
                :aspect state)
            :ARG2-of (s13h4 / have-reason-91
                :ARG1 (s13x3 / 低-01
                    :ARG0 (s13x16 / 程度
                        :possessor s13x20
                        :mod (s13x18 / 可预测))
                    :aspect state
                    :mod (s13x4 / 很)
                    :ARG2-of (s13h5 / have-reason-91
                        :ARG1 (s13x6 / 预告-01
                            :ARG0 (s13p / person
                                :refer-person 2nd
                                :refer-number plural)
                            :ARG1 s13x20
                            :ARG1-of (s13x7 / 提早-01
                                :ARG2 (s13x8 / 大幅))
                            :example (s13x9 / 应对-01
                                :ARG0 (s13s / s13p)
                                :ARG1 (s13n3 / natural-disaster
                                    :name (s13n4 / name
                                        :op1 "台风"
                                        :op2 "苏拉"))
                                :aspect performance)
                            :polarity -
                            :aspect performance)))))
        :quote s13x)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / and
    :snt1 (s14a3 / and
        :op1 (s14x / 宣布-01
            :ARG0 (s14x9 / 政府)
            :ARG1 (s14x4 / 启动-01
                :ARG1 (s14x7 / 状况
                    :mod (s14x8 / 极端))
                :aspect performance)
            :temporal (s14d / date-entity
                :dayperiod (s14x2 / 清晨)
                :time (s14x3 / 05h30m))
            :aspect performance)
        :op2 (s14b / but-91
            :ARG1 (s14x5 / 要求-01
                :ARG0 s14x9
                :ARG1 (s14x6 / 停课-01
                    :ARG0 (s14x10 / 学校
                        :mod (s14x11 / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14x12 / 呼吁-01
                :ARG0 s14x9
                :ARG1 (s14x47 / 雇主)
                :ARG2 (s14x17 / 参考-01
                    :ARG0 (s14x16 / 雇主)
                    :ARG1 (s14x22 / 情况
                        :possessor-of (s14x23 / 台风))
                    :ARG2 (s14x18 / 作-01
                        :ARG0 s14x16
                        :ARG1 (s14x19 / 安排-01
                            :ARG1 (s14x20 / 工作-01
                                :aspect process)
                            :mod (s14x21 / 弹性)
                            :aspect process)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :op3 (s14x24 / 发-01
            :ARG0 s14x9
            :ARG1 (s14x25 / 指引
                :ARG1-of (s14i3 / identity-91
                    :ARG1 (s14x27 / 要求-02
                        :ARG1 (s14x31 / 雇员
                            :subtraction (s14x32 / 人员
                                :mod (s14x33 / 必要)))
                        :ARG2 (s14x28 / 返回-01
                            :ARG1 (s14x29 / 地点
                                :place-of (s14x26 / 工作-01
                                    :aspect habitual))
                            :aspect performance)
                        :polarity -
                        :aspect state)))
            :aspect performance
            :mod (s14x30 / 另)
            :temporal (s14x48 / 直至
                :op1 (s14d2 / date-entity
                    :time (s14x49 / 许
                        :op1 (s14x50 / 07h00m))
                    :dayperiod (s14x51 / 早上)))))
    :snt2 (s14a4 / and
        :op1 (s14x13 / 解释-01
            :ARG0 (s14x34 / 当局)
            :ARG3 (s14i2 / identity-91
                :ARG1 s14x25
                :ARG2 (s14x36 / 资料
                    :mod (s14x37 / 补充))
                :aspect state)
            :aspect state)
        :op2 (s14x14 / 指-02
            :ARG0 s14x34
            :ARG1 (s14x38 / 行之有效-01
                :ARG0 (s14x39 / 机制)
                :aspect state)
            :aspect state)
        :op3 (s14x15 / 回应-01
            :ARG0 s14x34
            :ARG2 (s14u / umr-unknown
                :ARG2-of (s14h / have-reason-91
                    :ARG1 (s14x35 / 作出-01
                        :ARG1 (s14x45 / 要求-02)
                        :aspect performance
                        :polarity -
                        :temporal (s14x41 / 启动-01
                            :ARG0 s14x34
                            :ARG1 (s14x42 / 情况
                                :mod (s14x43 / 极端))
                            :aspect performance)
                        :manner (s14x44 / 一并))))
            :manner (s14x40 / 正面)
            :polarity -
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a2 / and
    :op1 (s15x / 使用-01
        :ARG1 (s15x6 / 系统
            :mod (s15x8 / 短讯
                :mod (s15x7 / 紧急))
            :ARG1-of (s15x2 / 搭建-01
                :aspect performance
                :manner (s15x12 / 使用-01
                    :ARG1 (s15m / monetary-quantity
                        :unit (s15x3 / 港元)
                        :quant "一亿五千万"))))
        :temporal (s15x4 / 暴雨)
        :polarity -
        :aspect performance)
    :op2 (s15x5 / 说-01
        :ARG0 (s15i3 / individual-person
            :name (s15n2 / name
                :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15n / name
                        :op1 "政务司"))
                :ARG3 (s15x9 / 副司长)))
        :ARG1 (s15x10 / 认为-01
            :ARG0 (s15p / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15x28 / 必要-01
                :ARG0 (s15x29 / 告知-01
                    :ARG1 (s15x18 / 情况
                        :mod (s15x19 / 明显
                            :mod (s15x20 / 如此)))
                    :ARG2 (s15x21 / 市民)
                    :instrument s15x6
                    :aspect performance)
                :polarity -
                :aspect state
                :ARG1-of (s15h2 / have-reason-91
                    :ARG2 (s15x11 / 知道-01
                        :ARG0 (s15x25 / 公众
                            :mod (s15x26 / 所有)
                            :mod (s15x27 / 清醒))
                        :ARG1 (s15x23 / 下-05
                            :ARG0 (s15x24 / 暴雨)
                            :aspect performance)
                        :aspect state))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x15)
        (s1x15 :overlap s1x10)
        (s1x15 :after s1x6)
        (s1x15 :after s1x)
        (s1x10 :overlap s1x12)
        (s1x10 :overlap s1x11)
        (present-reference :overlap s1x2)
        (document-creation-time :before s2x4)
        (s2x4 :overlap s2x)
        (s2x :overlap s2x11)
        (s2x :overlap s2x10)
        (s2x4 :overlap s2x6)
        (s3d :contained s3x9)
        (s3x9 :overlap s3x13)
        (s3x13 :overlap s3x17)
        (s2x11 :after s3d)
        (s4x :after s4x5)
        (document-creation-time :overlap s4x2)
        (s4x2 :overlap s4x)
        (s4x :overlap s4x7)
        (s4x7 :overlap s4x8)
        (document-creation-time :before s5x12)
        (s5x12 :contained s5x)
        (s5x12 :overlap s5x14)
        (s5x14 :overlap s5x2)
        (document-creation-time :before s6x)
        (s6x :after s6x2)
        (s6x :after s6x3)
        (document-creation-time :before s6x4)
        (s6x4 :before s6d)
        (s6d :contained s6x5)
        (s6x5 :after s6x6)
        (s6d :contained s6x6)
        (s6d :overlap s6x15)
        (document-creation-time :before s7r)
        (s7r :contained s7x)
        (s7x :before s7h2)
        (document-creation-time :before s8x)
        (s8x :overlap s8x7)
        (s8x7 :overlap s8x17)
        (s8x7 :overlap s8x10)
        (s8x7 :overlap s8x11)
        (s8x10 :overlap s8x4)
        (present-reference :overlap s8x3)
        (present-reference :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :contained s9x)
        (s9x :before s9e)
        (document-creation-time :before s10d3)
        (s10d3 :contained s10x)
        (s10d3 :after s10d2)
        (s10d2 :overlap s10x2)
        (s10d2 :after s10x7)
        (s10x7 :contained s10x3)
        (s10x2 :overlap s10x7)
        (document-creation-time :before s11d3)
        (s11d3 :after s11d)
        (s11d :overlap s11x2)
        (s11d3 :contained s11x)
        (s11x :overlap s11x3)
        (s11d3 :before s11x5)
        (s11x5 :contained s11x4)
        (s11x4 :after s11x6)
        (s11x6 :after s11x7)
        (s11x3 :after s11x8)
        (s11x8 :after s11x10)
        (s11x8 :after s11e)
        (document-creation-time :before s12x)
        (present-reference :overlap s12e)
        (present-reference :overlap s12x6)
        (s12x :overlap s12x11)
        (s12x :before s12x13)
        (s12x13 :before s12x2)
        (document-creation-time :before s13x)
        (s13x :overlap s13x2)
        (s13x :before s13x13)
        (present-reference :overlap s13x23)
        (s13x :overlap s13x26)
        (s13x :overlap s13x28)
        (s13x :overlap s13x3)
        (s13x13 :before s13x9)
        (s13x13 :before s13x7)
        (s13x7 :overlap s13x6)
        (document-creation-time :before s14d)
        (s14d :contained s14x)
        (s14x :after s14x4)
        (s14x :overlap s14x5)
        (s14x5 :after s14x6)
        (s14x5 :overlap s14x12)
        (s14x12 :after s14x17)
        (s14x17 :after s14x18)
        (s14x18 :after s14x20)
        (s14x18 :overlap s14x19)
        (s14d :after s14d2)
        (s14d2 :contained s14x24)
        (s14x24 :overlap s14x27)
        (s14x27 :overlap s14x26)
        (s14x24 :after s14x28)
        (s14x24 :after s14x13)
        (s14x13 :overlap s14x14)
        (s14x14 :overlap s14x38)
        (s14x14 :overlap s14x15)
        (s14x15 :before s14x41)
        (s14x41 :overlap s14x35)
        (s14x35 :overlap s14x45)
        (document-creation-time :before s15x12)
        (s15x12 :overlap s15x2)
        (s15x2 :after s15x4)
        (s15x4 :contained s15x)
        (s15x :after s15x5)
        (s15x5 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (s15x10 :overlap s15x28)
        (s15x28 :overlap s15x29))
    :modal ((root :modal author)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x17)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4x7)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x14)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-negative s6x3)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x15)
        (author :full-affirmative s6x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x17)
        (author :full-affirmative s8x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x3)
        (author :full-affirmative s10x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x6)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x10)
        (author :neutral-affirmative s11e)
        (author :full-affirmative s11x8)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12e)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x11)
        (author :full-negative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x23)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x26)
        (author :full-affirmative s13x28)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x9)
        (author :full-negative s13x6)
        (author :full-affirmative s13x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x20)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x18)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x12)
        (author :full-affirmative s14x26)
        (author :full-affirmative s14x28)
        (author :full-negative s14x27)
        (author :full-affirmative s14x24)
        (author :full-affirmative s14i2)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x38)
        (author :full-affirmative s14x14)
        (author :full-affirmative s14x35)
        (author :full-negative s14x35)
        (author :full-affirmative s14x41)
        (author :full-negative s14x15)
        (root :modal author)
        (s15i3 :full-affirmative s15x11)
        (root :modal author)
        (author :full-affirmative s15x2)
        (author :full-negative s15x)
        (author :full-affirmative s15x29)
        (author :full-negative s15x28)
        (author :full-affirmative s15x23)
        (author :full-affirmative s15x11)
        (s15i3 :full-negative s15x28))
    :coref ((s8c :same-entity s9x9)
        (s8x5 :same-event s13x20)))

### Differences between run 1 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 地 :part and; 地 :mod 多; and; 浸-01 :aspect process; 倾泻-01 :aspect process; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; and :op2 形容-03; 形容-03; 形容-03 :ARG0 当局 ... (10 more)
  you have, the gold does not: 地 :quant 多; 浸-01 :aspect performance; 倾泻-01 :aspect performance; and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势; 形容-01 :manner 五百年一遇; 五百年一遇; 形容-01 :aspect performance
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴; 风暴; 影响-01 :aspect performance ... (7 more)
  you have, the gold does not: 降-01 :place 区; 区; 区 :mod 各; 各; city :part 区; 残留-01 :ARG1 云带; 云带 :possessor natural-disaster; name :op1 "海葵"; 影响-01 :ARG1 区; 影响-01 :aspect state; 降-01 :aspect performance; and :ARG0 降-01; and :op1 涌入-01; and ... (5 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG2 重灾区; 重灾区; 重灾区 :mod 另; 重灾区 :quant 1; 重灾区 :unit 个; and-91 :op2 淹没-01; 底层 :mod 地下; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物 ... (3 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG2 区; 区; 区 :quant 1; 区 :unit 个; 区 :mod 另; 区 :mod 重灾; 重灾; and :op2 淹没-01; 底层 :place 地下; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect process; and :op4 漂浮-01 ... (3 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至 ... (9 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 几乎所有; 几乎所有; 服务 :place city; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; and :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 下午 ... (13 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; 内 :quant 2; 内 :unit 小时; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name; name; name :op1 "黑雨"; 超过-01 :aspect state ... (1 more)
  you have, the gold does not: identity-91 :ARG1 organization; identity-91 :ARG2 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; have-degree-91 :ARG1 黑色; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 黑雨; 黑雨; temporal-quantity; temporal-quantity :unit 小时; 维持-01 :mod 一共; 一共 ... (1 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :op1 启动-01; 启动-01 :ARG0 政府; 政府; and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班-01 :ARG0 上班族; 上班族; 上班族 :mod 大部分; ordinal-entity :unit 次; 次; and :op2 指-02 ... (11 more)
  you have, the gold does not: consecutive :op1 启动-01; 启动-01 :ARG0 government-organization; name :op1 "政府"; consecutive :op2 停课-01; 学校 :place 港; consecutive :op3 上班-01; 上班-01 :ARG0 族; 族; 族 :mod 上班; 上班; 族 :quant 大部分; consecutive :op4 指-02; 指-02 :ARG0 organization; organization ... (9 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; date-entity :time 23h00m ... (6 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :mod 每小时; 录得-01 :temporal date-entity; date-entity :time h23m00; h23m00; 录得-01 :temporal 至; 至; 至 :op1 午夜; and :op2 创下-01; 创下-01; 创下-01 :ARG0 雨量; 创下-01 :ARG1 高; 高 :mod 最 ... (4 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :aspect state; 影响-01 :aspect performance; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 人 :quant 约; 约; 约 :quant 100; 困-01 :ARG2 站内; 站内; 站内 :part station; and :op2 停驶-00 ... (7 more)
  you have, the gold does not: 影响-01 :aspect state; station :part 出入口; 位于-01 :aspect state; and :op3 困-01; 人 :quant 左右; 左右; 左右 :op1 100; 困-01 :ARG2 内; 内; 内 :op1 station; and :op4 停驶-00; 列车 :source city; 列车 :goal 地; 地 :quant 多 ... (1 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 implicit-argument; implicit-argument; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 高; 高 :mod 新; 创下-01 :place 当地 ... (4 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance
  you have, the gold does not: and :op1 排洪-00; 排洪-00; 排洪-00 :ARG0 city; 开始-01 :ARG1 排洪-00; 开始-01; 排洪-00 :temporal date-entity; date-entity :time h00m15; h00m15; 排洪-00 :aspect performance; 加大-01 :ARG0 city; 流量 :topic 排洪-00; 排洪-00
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG1 排洪-01; 排洪-01; 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity; date-entity :time 23h44m; 23h44m; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01 ... (18 more)
  you have, the gold does not: 预告-01 :ARG1 排洪-00; 排洪-00; 排洪-00 :temporal 零时; 零时; date-entity :time h23m44; h23m44; 接获-01 :ARG0 implicit-argument; implicit-argument; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 接获-01 :manner 提早-01; 提早-01 :extent temporal-quantity; 联络-01 :ARG0 implicit-argument ... (18 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 500; temporal-quantity :unit 年; 年; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01 ... (27 more)
  you have, the gold does not: and; and :op1 形容-01; 雨势 :possessor city; 形容-01 :manner 五百年一遇; 五百年一遇; 形容-01 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 雨势; identity-91 :ARG2 概率; 概率 :topic 达到-01; 达到-01 :ARG0 雨量; 雨量 :mod 记载; 记载 ... (15 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; 提及-01 :ARG1 遇-01; 遇-01; 遇-01 :ARG1 大雨 ... (34 more)
  you have, the gold does not: 大-01 :degree intensifier; 提及-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 五百年一遇; 五百年一遇; identity-91 :aspect state; 大-01 :ARG0 雨; 雨; 突然-01 :ARG0 雨; and :op4 have-cause-91 ... (14 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; 宣布-01 :ARG0 政府; 政府; date-entity :time 05h30m; 05h30m; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; 呼吁-01 :ARG0 政府; 雇主 ... (57 more)
  you have, the gold does not: 宣布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; 启动-01 :ARG0 government-organization; date-entity :time h05m30; h05m30; but-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 government-organization; 要求-03 :ARG1 停课-01; 学校 :quant 所有; 要求-03 :aspect performance ... (48 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 告知-01 :ARG1 情况; 明显 :mod 如此; 告知-01 :ARG2 市民 ... (9 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :place 中; 中; 中 :op1 暴雨; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 必要-01; 必要-01 :ARG0 发信-01 ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)) ... (115 more)
  you have, the gold does not: (出现-01(s1) :before 启动-01(s1)); (启动-01(s1) :overlap 形容-01(s1)); (author :full-affirmative 形容-01(s1)); (and(s1) :same-entity and(s1)); (document-creation-time :before 降-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (document-creation-time :overlap 需要-02(s4)); (author :full-affirmative 需要-02(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :before 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (指-02(s6) :after 受伤-01(s6)); (受伤-01(s6) :overlap 送院-00(s6)); (暴雨(s2) :same-entity 暴雨(s6)); (document-creation-time :before 录得-01(s7)); (录得-01(s7) :overlap 创下-01(s7)); (author :full-affirmative 创下-01(s7)); (organization(s5) :same-entity organization(s7)); (遭遇-01(s8) :overlap 停驶-00(s8)); (author :full-affirmative 位于-01(s8)); (city(s1) :same-entity city(s8)) ... (43 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 地 :part and; 地 :mod 多; and; 浸-01 :aspect process; 倾泻-01 :ARG1 山泥; 山泥; 倾泻-01 :aspect process; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity ... (3 more)
  you have, the gold does not: 地 :quant 多; 浸-01 :aspect performance; 倾泻-01 :ARG1 泥; 泥; 泥 :mod 山; 山; 倾泻-01 :aspect performance; and :op3 启动-01; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; and :op4 形容-03; 遇-01 :ARG1 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91 ... (3 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵 ... (15 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :quant 各; 各; city :part 区; 降-03 :manner 普遍; 降-03 :temporal date-entity; 降-03 :cause 影响-01; 残留-00 :ARG1 云带; 残留-00; 残留-00 :aspect state ... (12 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; identity-91 :ARG2 重灾区; 重灾区; 重灾区 :mod 另; 重灾区 :quant 1; 重灾区 :unit 个; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水 ... (6 more)
  you have, the gold does not: and :op1 identity-91; building :place 邻近; 邻近; 邻近 :op1 地铁站; identity-91 :ARG2 区; 区; 区 :mod 重灾; 重灾; 区 :mod 另; 区 :quant 1; 区 :unit 个; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水 ... (5 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; and-91 :op3 需要-01; 需要-01; 需要-01 :ARG1 关闭-01 ... (6 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 暂停-01 :place city; 暂停-01 :mod 几乎; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; and :op3 需要-02; 需要-02 ... (10 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name; name; name :op1 "黑雨"; 超过-01 :aspect state; 维持-01 :aspect state
  you have, the gold does not: 发出-01 :ARG0 机构; 机构; 机构 :mod 气象; identity-91 :ARG1 机构; identity-91 :ARG2 organization; 信号 :topic 暴雨; 黑色 :mod 级别; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 雨; 雨; 雨 :mod 黑; 黑; temporal-quantity ... (4 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :op1 启动-01; 启动-01 :ARG0 政府; 政府; and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班族 :mod 大部分; ordinal-entity :unit 次; 次; and :op2 指-02; 指-02 :ARG0 government-organization ... (8 more)
  you have, the gold does not: consecutive :op1 启动-01; 启动-01 :ARG0 government-organization; name :op1 "政府"; consecutive :op2 停课-01; 学校 :quant 全; 学校 :place 港; consecutive :op3 上班-01; 上班族 :quant 大部分; consecutive :op4 指-02; 指-02 :ARG0 机构; identity-91 :ARG1 机构; identity-91 :ARG2 government-organization; government-organization; government-organization :name name ... (6 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 最; have-degree-91 :range 以来; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; date-entity :time 23h00m ... (4 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时; 录得-01 :temporal between; between; between :op1 date-entity; date-entity :time h23m00; h23m00 ... (9 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 人 :quant 约; 约; 约 :quant 100 ... (8 more)
  you have, the gold does not: city :mod 一河之隔; 一河之隔; station :part 出入口; 位于-01 :aspect state; 浸-01 :aspect performance; and :op3 困-01; 人 :quant 左右; 左右; 左右 :op1 100; 困-01 :ARG2 内; 内; 内 :op1 站; 站; and :op4 须-01 ... (8 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 高; 高 :mod 新; 高 :temporal 以来; 创下-01 :place 当地; 创下-01 :mod 同样 ... (2 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 排洪-01 :aspect activity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance
  you have, the gold does not: 排洪-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 开始-01; date-entity :time h00m15; h00m15; 排洪-01 :aspect performance; 加大-01 :ARG0 city; 排洪-01 :aspect performance
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; and :op1 接获-01; 接获-01 :ARG0 government-organization; 通知 :source city; 接获-01 :temporal 提早-01; 联络-01 :ARG0 government-organization; 部门 :mod 各; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15 ... (12 more)
  you have, the gold does not: date-entity :time h00m00; h00m00; 排洪-01 :aspect performance; date-entity :time h23m44; h23m44; and :op1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 implicit-argument; implicit-argument; 通知 :possessor city; 提早-01 :aspect performance; 联络-01 :ARG0 implicit-argument; implicit-argument; 部门 :quant 各 ... (17 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; rate-entity-91 :ARG3 temporal-quantity; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率 ... (23 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 势; 势; 势 :mod 雨; 雨; 势 :possessor city; 形容-03 :ARG2 遇-01; 遇-01 :ARG1 势; rate-entity-91 :ARG2 temporal-quantity; 遇-01 :aspect state; 形容-03 :aspect performance ... (19 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG1 and; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; 大-01 :aspect state; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (46 more)
  you have, the gold does not: 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 提早-01; 提早-01 :polarity -; person :refer-person 1st; 提早-01 :manner 大幅; 提早-01 :aspect performance; have-cause-91 :ARG2 and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree intensifier ... (40 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and :op1 宣布-01; 宣布-01 :ARG0 政府; 政府; 宣布-01 :ARG1 启动-01; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01 ... (43 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 宣布-01; 宣布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; 宣布-01 :ARG1 and; and :op1 启动-01; 启动-01 :ARG0 government-organization; and :op2 要求-02; 要求-02 :ARG0 government-organization; 要求-02 :ARG1 学校; 学校 :quant 所有 ... (47 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG3 副司长; 副司长; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 必要-01 :polarity -; 必要-01 :aspect state; have-reason-91 :ARG1 必要-01 ... (7 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument 使用-01; monetary-quantity :quant 150000000; 使用-01 :place 暴雨; 使用-01 :aspect performance; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 认为-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 需要-02; 需要-02; 需要-02 :polarity - ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)) ... (121 more)
  you have, the gold does not: (重创-01(s1) :overlap 启动-01(s1)); (document-creation-time :before 降-03(s2)); (降-03(s2) :overlap 涌入-01(s2)); (author :full-affirmative 降-03(s2)); (author :full-affirmative 残留-00(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (author :full-affirmative 需要-02(s4)); (city(s2) :same-entity name(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (指-02(s6) :before 受伤-01(s6)); (受伤-01(s6) :before 送院-00(s6)); (暴雨(s2) :same-entity 暴雨(s6)); (document-creation-time :before 录得-01(s7)); (录得-01(s7) :overlap 创下-01(s7)); (author :full-affirmative 创下-01(s7)); (organization(s5) :same-entity organization(s7)); (影响-01(s8) :overlap 困-01(s8)); (影响-01(s8) :after 须-01(s8)); (author :full-affirmative 位于-01(s8)); (author :full-affirmative 须-01(s8)); (须-01(s8) :unspecified 停驶-00(s8)) ... (61 more)

## Practice document 9 (zh-t0017)

The document, one sentence per line: the sentence number, a tab, its words.

1	2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 因 2021 年 军事 政变 和 随后 对 反 政变 抗议 活动 的 暴力 镇压 而 大幅 升级 。
2	截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。
3	一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。
4	截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 160 万 人 在 境内 流离失所 ， 超过 55,000 座 民用 建筑 被 摧毁 。
5	联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。
6	政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。
7	到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。
8	在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。
9	2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。
10	独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 主要 人口 中心 。
11	截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分之二 。
12	2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。
13	2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 联盟 在 该 国 西部 发动 大规模 叛军 攻势 ， 即 1027 行动 ； 在 2023 年 11 月 28 日 之前 ， 该 行动 成功 占领 了 80 个 基地 、 220 个 军政府 阵地 和 几个 城镇 。
14	2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 钦 邦 北部 重新 爆发 冲突 。
15	起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 收复 ）， 并 于 2024 年 1 月 上旬 占领 了 果敢 自治区 首府 老街 。
16	1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1w / 内战
            :place (s1c / country
                :name (s1n / name :op1 "缅甸"))
            :temporal (s1z / 至今
                :op1 (s1d / date-entity :year 2021))
            :ARG1-of (s1h / 称为-01
                :ARG2 (s1b / and
                    :op1 (s1e / event
                        :name (s1n2 / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
                    :op2 (s1e2 / event
                        :name (s1n3 / name :op1 "人民" :op2 "保卫战")))
                :mod (s1y / 也)
                :aspect state))
        :ARG2 (s1w2 / 内战
            :quant 1
            :unit (s1u / 场)
            :ARG0-of (s1k / 持续-01
                :aspect state)
            :ARG0-of (s1p / 伴随-01
                :ARG1 (s1l / 内乱
                    :mod (s1q / 长期)
                    :place (s1c2 / country
                        :name (s1n4 / name :op1 "缅甸")))
                :aspect state))
        :aspect state)
    :op2 (s1g / 升级-01
        :ARG0 s1l
        :cause (s1o / and
            :op1 (s1x / 政变
                :mod (s1j / 军事)
                :temporal (s1d2 / date-entity :year 2021))
            :op2 (s1r / 镇压-01
                :ARG1 (s1v / 活动
                    :mod (s1t / 抗议-01
                        :ARG1 s1x))
                :manner (s1m2 / 暴力)
                :temporal (s1s / 随后)
                :aspect performance))
        :manner (s1m / 大幅)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 不战而降-01
    :ARG0 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :ARG0-of (s2i / 包括-01
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :part-of (s2m / military
                    :name (s2n / name :op1 "缅甸国防军")
                    :ARG1-of (s2y / identity-91
                        :ARG2 (s2r / 政权
                            :mod (s2h / 该)))))
            :aspect state))
    :temporal (s2t / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3g / 观察家
        :quant 1
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3n / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3z / 精良-01
            :ARG0 (s3e / 装备)
            :aspect state)
        :op3 (s3y / 拥有-01
            :ARG0 s3j
            :ARG1 (s3b / and
                :op1 (s3al / 盟友
                    :mod (s3o / 外部))
                :op2 (s3zy / 资源
                    :mod (s3jj / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4g / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国")
        :ARG1-of (s4y / identity-91
            :ARG2 (s4u2 / international-organization
                :name (s4n2 / name :op1 "UN"))))
    :ARG1 (s4a / and
        :op1 (s4r / 需要-01
            :ARG0 (s4p / 人 :quant 17600000)
            :ARG1 (s4h / 援助-01
                :mod (s4m / 人道)
                :aspect process)
            :place (s4c / country
                :name (s4n3 / name :op1 "缅甸"))
            :temporal (s4i / 以来
                :op1 (s4z / 政变
                    :temporal (s4d2 / date-entity :year 2021 :month 2)))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4p2 / 人 :quant 1600000)
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4x / 摧毁-01
            :ARG1 (s4b / 建筑
                :quant (s4o / 超过-01 :ARG1 55000)
                :unit (s4u3 / 座)
                :mod (s4mm / 民用))
            :aspect performance))
    :temporal (s4t / 截至
        :op1 (s4d / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :ARG1-of (s5y / identity-91
            :ARG2 (s5u2 / international-organization
                :name (s5n2 / name :op1 "UNOCHA"))))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / 人
            :quant 40000
            :mod (s5d / 多))
        :ARG1 (s5c / 国
            :mod (s5l / 邻)
            :example (s5a / and
                :op1 (s5c1 / country
                    :name (s5n3 / name :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n4 / name :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n5 / name :op1 "泰国"))
                :op4 (s5e / 等)))
        :mod (s5y2 / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / and
    :op1 (s6u / 联合-03
        :ARG1 (s6p / 反对派)
        :ARG1-of (s6k / 开始-01
            :aspect performance)
        :place (s6z / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :temporal (s6m / 月
            :quant (s6q / 几)
            :unit (s6u2 / 个)
            :duration-of (s6h / 后
                :op1 (s6x / 政变)))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6p
        :ARG1 (s6a / 进攻-01
            :ARG0 s6p
            :ARG1 (s6j / 军政府)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7p / 反对派)
    :ARG1 (s7t / 领土
        :quant (s7d / 大片)
        :mod (s7x / 稀少-01
            :ARG0 (s7r / 人口
                :part-of s7t)
            :aspect state))
    :temporal (s7e / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8q / 驱逐-01
        :ARG1 (s8p / 人
            :quant (s8n / 数万))
        :aspect performance)
    :ARG2 (s8r / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance)
    :place (s8a / and
        :op1 (s8v / 村庄
            :quant (s8m / 许多))
        :op2 (s8t / 城镇))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9o / have-org-role-91
            :ARG2 (s9g / government-organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9m / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG0 s9p
            :ARG1 (s9t / 镇区
                :quant (s9c / 超过-01
                    :ARG1 (s9f / 三分之一)))
            :manner (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9z / 之际
        :op1 (s9j / 周年
            :quant 2
            :possessor (s9x / 政变)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-01
            :ARG0 (s10s / 数字
                :mod (s10r / 实际))
            :extent (s10m / 多)
            :aspect state)
        :op2 (s10k / 控制-01
            :ARG0 (s10j / military
                :name (s10n / name :op1 "缅军"))
            :ARG1 (s10t / 镇区
                :quant 72
                :unit (s10u / 个)
                :part-of (s10t3 / 镇区
                    :quant 330
                    :unit (s10u2 / 个)
                    :mod (s10w / 这些)))
            :mod (s10x / 只)
            :mod (s10y / 仍)
            :concession (s10b / 包括-01
                :ARG0 s10t3
                :ARG1 (s10c / 中心
                    :mod (s10p / 人口)
                    :mod (s10v / 主要)
                    :quant (s10q / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / 控制-01
    :ARG0 (s11m / military
        :name (s11n / name :op1 "缅军"))
    :ARG1 (s11t / 领土
        :possessor (s11g / 国
            :mod (s11h / 该))
        :quant (s11q / 不到
            :op1 (s11p / percentage-entity :value 40)))
    :concession (s11k / 坚称-01
        :ARG0 s11m
        :ARG1 (s11c2 / 控制-01
            :ARG0 s11m
            :ARG1 (s11f / 三分之二
                :mod (s11y / 约)
                :part (s11x / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :possessor s11g))
            :aspect state)
        :aspect performance)
    :temporal (s11t2 / 截至
        :op1 (s11d / date-entity :year 2023 :month 10))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12s / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :quant (s12q / 大部分)
            :part-of (s12b / 邦
                :mod (s12h / 该)))
        :temporal (s12t / 下半年
            :part-of (s12y / date-entity :year 2023))
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12p / and
            :op1 (s12c / 地区
                :mod (s12u / 城市))
            :op2 (s12z / 沿线
                :op1 (s12r / 边境
                    :mod (s12v / 印缅))))
        :ARG2 (s12k / 分子
            :quant (s12w / 少数)
            :ARG0-of (s12x / 顽固-01
                :aspect state))
        :mod (s12j / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13f / 面临-01
        :ARG0 (s13m / military
            :name (s13n / name :op1 "缅军"))
        :ARG1 (s13p / 问题
            :mod (s13r / 人力))
        :ARG1-of (s13k / 开始-01
            :aspect performance)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect state)
    :op2 (s13h / 普遍-01
        :ARG0 (s13q / 情况
            :ARG1-of (s13i / identity-91
                :ARG2 (s13b / and
                    :op1 (s13l / 开小差-01
                        :aspect state)
                    :op2 (s13dd / 低落-01
                        :ARG0 (s13s / 士气)
                        :aspect state))))
        :mod (s13j / 极为)
        :aspect state)
    :op3 (s13o / 发动-01
        :ARG0 (s13c / and
            :op1 (s13g / military
                :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                :ARG1-of (s13y / identity-91
                    :ARG2 (s13g2 / military
                        :name (s13n3 / name :op1 "PDF"))))
            :op2 (s13g3 / military
                :name (s13n4 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13w / 攻势
            :mod (s13z / 大规模)
            :mod (s13x / 叛军)
            :ARG1-of (s13i2 / identity-91
                :ARG2 (s13e / event
                    :name (s13n5 / name :op1 "1027" :op2 "行动"))))
        :place (s13v / 西部
            :part-of (s13u / 国
                :mod (s13h2 / 该)))
        :mod (s13t / 恰逢)
        :aspect performance)
    :op4 (s13z2 / 占领-01
        :ARG0 s13e
        :ARG1 (s13bb / and
            :op1 (s13c1 / 基地
                :quant 80
                :unit (s13u1 / 个))
            :op2 (s13c2 / 阵地
                :quant 220
                :unit (s13u2 / 个)
                :mod (s13j2 / 军政府))
            :op3 (s13c3 / 城镇
                :quant (s13q3 / 几)))
        :mod (s13s2 / 成功)
        :temporal (s13t2 / 前
            :op1 (s13d3 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG1 (s14r / 反攻-01
        :quant (s14q / 一系列)
        :ARG0-of (s14i / 包括-01
            :ARG1 (s14a / and
                :op1 (s14e / event
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14w / 围困-01
                        :ARG1 (s14c / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14y / identity-91
                                :ARG2 (s14h / 首府
                                    :mod (s14z / 州))))
                        :aspect performance))
                :op2 (s14b / 爆发-01
                    :ARG1 (s14k / 冲突-01
                        :ARG0 (s14u / 部队
                            :mod (s14v / 反-01
                                :ARG1 (s14j / 军政府)))
                        :aspect performance)
                    :place (s14p / and
                        :op1 (s14s / state
                            :name (s14n3 / name :op1 "若开" :op2 "邦"))
                        :op2 (s14t / 北部
                            :part-of (s14s2 / state
                                :name (s14n4 / name :op1 "钦" :op2 "邦"))))
                    :mod (s14m / 重新)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :temporal (s14d / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15f / 反-01
                :ARG1 (s15j / 军政府)))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :ARG1-of (s15y / identity-91
                :ARG2 (s15x / 城镇
                    :mod (s15m / 县级)
                    :part-of (s15r / local-region
                        :name (s15n2 / name :op1 "实皆" :op2 "地区"))))
            :ARG1-of (s15v / 收复-01
                :ARG0 (s15b / 部队
                    :mod (s15j2 / 军政府))
                :temporal (s15h / 后)
                :aspect performance))
        :temporal (s15t / 上旬
            :part-of (s15d / date-entity :year 2023 :month 11))
        :place (s15u / 下
            :op1 (s15p / 攻势
                :ARG0-of (s15q / 起自-01
                    :ARG1 (s15e / event
                        :name (s15n3 / name :op1 "1027" :op2 "行动"))
                    :aspect state)))
        :aspect performance)
    :op2 (s15o / 占领-01
        :ARG0 s15w
        :ARG1 (s15k / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15z / identity-91
                :ARG2 (s15s / 首府
                    :part-of (s15l / local-region
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15t2 / 上旬
            :part-of (s15d2 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :ARG1 (s16p / 进行-02
            :ARG1 (s16e / event
                :name (s16n / name :op1 "1027" :op2 "行动"))
            :aspect process)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :ARG0 (s16i / implicit-argument)
                :place (s16b / 北部
                    :part-of (s16s / state
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect process)
    :op2 (s16l / 落入-01
        :ARG0 (s16g / 地区
            :example (s16x / and
                :op1 (s16m / city
                    :name (s16n3 / name :op1 "谬杭"))
                :op2 (s16d / 等)))
        :ARG1 (s16o / 手
            :possessor (s16u / 部队
                :mod (s16r / military
                    :name (s16n4 / name :op1 "若开军"))))
        :temporal (s16y / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1z)
               (s1i :overlap s1h)
               (s1i :overlap s1p)
               (s1i :overlap s1k)
               (document-creation-time :before s1g)
               (document-creation-time :before s1r)
               (s1r :before s1t)
               (s1r :after s1g)
               (document-creation-time :before s1d)
               (document-creation-time :before s1d2)
               (document-creation-time :before s2d)
               (s2d :overlap s2b)
               (s2b :overlap s2i)
               (document-creation-time :before s3w)
               (s3w :overlap s3q)
               (s3w :overlap s3z)
               (s3w :overlap s3y)
               (document-creation-time :before s4d)
               (s4d :overlap s4g)
               (s4g :overlap s4r)
               (s4g :overlap s4l)
               (s4g :overlap s4x)
               (s4r :overlap s4h)
               (document-creation-time :before s4d2)
               (s4d2 :overlap s4r)
               (document-creation-time :before s5b)
               (s5b :before s5f)
               (document-creation-time :before s6u)
               (s6u :overlap s6f)
               (s6u :overlap s6k)
               (s6f :overlap s6a)
               (document-creation-time :before s7y)
               (s7y :overlap s7k)
               (s7k :overlap s7x)
               (document-creation-time :before s8h)
               (s8h :overlap s8r)
               (s8h :overlap s8q)
               (document-creation-time :before s9d)
               (s9d :overlap s9a)
               (s9a :overlap s9l)
               (s9l :overlap s9k)
               (document-creation-time :before s10z)
               (s10z :overlap s10h)
               (s10z :overlap s10k)
               (s10k :overlap s10b)
               (document-creation-time :before s11d)
               (s11d :overlap s11c)
               (s11c :overlap s11k)
               (s11k :overlap s11c2)
               (document-creation-time :before s12y)
               (s12y :overlap s12t)
               (s12y :overlap s12o)
               (s12o :overlap s12e)
               (s12e :overlap s12x)
               (document-creation-time :before s13d)
               (s13d :overlap s13f)
               (s13f :overlap s13h)
               (s13f :overlap s13o)
               (s13f :overlap s13k)
               (s13h :overlap s13l)
               (s13h :overlap s13dd)
               (document-creation-time :before s13d3)
               (s13d3 :before s13z2)
               (s13o :after s13z2)
               (document-creation-time :before s14d1)
               (document-creation-time :before s14d2)
               (s14d1 :overlap s14f)
               (s14d2 :overlap s14f)
               (s14f :overlap s14r)
               (s14r :overlap s14i)
               (s14r :overlap s14w)
               (s14r :overlap s14b)
               (s14b :overlap s14k)
               (document-creation-time :before s15d)
               (document-creation-time :before s15d2)
               (s15d :overlap s15t)
               (s15d2 :overlap s15t2)
               (s15d :overlap s15a)
               (s15d2 :overlap s15o)
               (s15a :after s15o)
               (s15a :after s15v)
               (s15a :overlap s15q)
               (document-creation-time :before s16y)
               (s16y :overlap s16l)
               (document-creation-time :before s16c)
               (s16c :overlap s16p)
               (s16c :before s16t))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1h)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s1g)
            (author :full-affirmative s1r)
            (author :full-affirmative s1t)
            (author :full-affirmative s2b)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3z)
            (author :full-affirmative s3y)
            (author :full-affirmative s4g)
            (author :full-affirmative s4r)
            (author :full-affirmative s4h)
            (author :full-affirmative s4l)
            (author :full-affirmative s4x)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s6u)
            (author :full-affirmative s6k)
            (author :full-affirmative s6f)
            (author :full-affirmative s6a)
            (author :full-affirmative s7k)
            (author :full-affirmative s7x)
            (author :full-affirmative s8h)
            (author :full-affirmative s8q)
            (author :full-affirmative s8r)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s10z)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s11c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c2)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s12x)
            (author :full-affirmative s13f)
            (author :full-affirmative s13k)
            (author :full-affirmative s13h)
            (author :full-affirmative s13l)
            (author :full-affirmative s13dd)
            (author :full-affirmative s13o)
            (author :full-affirmative s13z2)
            (author :full-affirmative s14f)
            (author :full-affirmative s14r)
            (author :full-affirmative s14i)
            (author :full-affirmative s14w)
            (author :full-affirmative s14b)
            (author :full-affirmative s14k)
            (author :full-affirmative s15a)
            (author :full-affirmative s15v)
            (author :full-affirmative s15q)
            (author :full-affirmative s15o)
            (author :full-affirmative s16c)
            (author :full-affirmative s16p)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1c :same-entity s4c)
            (s1x :same-entity s4z)
            (s4z :same-entity s6x)
            (s6x :same-entity s9x)
            (s3m :same-entity s10j)
            (s10j :same-entity s11m)
            (s11m :same-entity s13m)
            (s6p :same-entity s7p)
            (s6j :same-entity s8j)
            (s8j :same-entity s14j)
            (s14j :same-entity s15j)
            (s13e :same-entity s15e)
            (s15e :same-entity s16e)
            (s13w :same-event s15p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :temporal (s1u / 至今
                :op1 (s1y / date-entity :year 2021))
            :place (s1k / country
                :name (s1n / name :op1 "缅甸")))
        :ARG2 (s1g / and
            :op1 (s1r / event
                :name (s1n2 / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
            :op2 (s1r2 / event
                :name (s1n3 / name :op1 "人民" :op2 "保卫战")))
        :mod (s1m / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1z / 内战
            :quant 1
            :unit (s1f / 场)
            :mod (s1h / 持续)
            :ARG0-of (s1b / 伴随-01
                :ARG1 (s1l / 内乱
                    :mod (s1q / 长期)
                    :place (s1k2 / country
                        :name (s1n4 / name :op1 "缅甸")))
                :aspect state))
        :aspect state)
    :op3 (s1e / 升级-01
        :ARG0 s1l
        :cause (s1x / and
            :op1 (s1p / 政变
                :mod (s1j / 军事)
                :temporal (s1d / date-entity :year 2021))
            :op2 (s1v / 镇压-01
                :ARG1 (s1t / 活动
                    :mod (s1t2 / 抗议)
                    :mod (s1t3 / 反政变))
                :manner (s1o / 暴力)
                :temporal (s1s / 随后)
                :aspect performance))
        :mod (s1y2 / 大幅)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 不战而降-01
        :ARG0 (s2s / 士兵
            :quant (s2q / 数千)
            :unit (s2u / 名))
        :temporal (s2c / 截至
            :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :op2 (s2i / 包括-01
        :ARG0 s2s
        :ARG1 (s2g / 将军
            :quant 6
            :unit (s2u2 / 名)
            :part-of (s2m / military
                :name (s2n / name :op1 "缅甸国防军")
                :ARG1-of (s2j / identity-91
                    :ARG2 (s2r / 政权
                        :mod (s2h / 该))
                    :aspect state)))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3g / 观察家
        :quant 1
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3n / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3z / 装备-01
            :ARG1 s3j
            :manner (s3y / 精良)
            :aspect state)
        :op3 (s3h / 拥有-01
            :ARG0 s3j
            :ARG1 (s3x / and
                :op1 (s3p / 盟友
                    :mod (s3o / 外部))
                :op2 (s3e / 资源
                    :mod (s3k / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4g / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国")
        :ARG1-of (s4i / identity-91
            :ARG2 (s4o / international-organization
                :name (s4n2 / name :op1 "UN"))))
    :ARG1 (s4a / and
        :op1 (s4d / 需要-01
            :ARG0 (s4p / 人
                :quant 17600000
                :place (s4k / country
                    :name (s4n3 / name :op1 "缅甸")))
            :ARG1 (s4y / 援助-01
                :mod (s4h / 人道))
            :temporal (s4t / 以来
                :op1 (s4x / 政变
                    :temporal (s4e / date-entity :year 2021 :month 2)))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4p2 / 人 :quant 1600000)
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4c / 摧毁-01
            :ARG1 (s4b / 建筑
                :quant (s4w / 超过-01 :ARG1 55000)
                :unit (s4z / 座)
                :mod (s4m / 民用))
            :aspect performance))
    :temporal (s4s / 截至
        :op1 (s4d2 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :ARG1-of (s5i / identity-91
            :ARG2 (s5o / international-organization
                :name (s5n2 / name :op1 "UNOCHA"))))
    :ARG1 (s5t / 逃往-01
        :ARG0 (s5p / 人
            :quant 40000
            :mod (s5d / 多))
        :ARG1 (s5c / 国
            :mod (s5l / 邻)
            :example (s5a / and
                :op1 (s5k / country
                    :name (s5n3 / name :op1 "孟加拉"))
                :op2 (s5k2 / country
                    :name (s5n4 / name :op1 "印度"))
                :op3 (s5k3 / country
                    :name (s5n5 / name :op1 "泰国"))
                :op4 (s5e / 等)))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6u / 联合-03
        :ARG1 (s6o / 反对派)
        :place (s6z / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :ARG1-of (s6k / 开始-01
            :aspect performance)
        :temporal (s6y / 月
            :quant (s6q / 几个)
            :temporal (s6h / 后
                :op1 (s6p / 政变)))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6j / 进攻-01
            :ARG0 s6o
            :ARG1 (s6m / 军政府)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :quant (s7d / 大片)
        :ARG0-of (s7x / 稀少-01
            :ARG0 (s7r / 人口)
            :aspect state))
    :temporal (s7e / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8d / 驱逐-01
        :ARG1 (s8p / 人
            :quant (s8q / 数万))
        :place (s8a / and
            :op1 (s8v / 村庄
                :quant (s8m / 许多))
            :op2 (s8t / 城镇))
        :aspect performance)
    :ARG2 (s8x / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-91
            :ARG2 (s9g / government-organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG0 s9p
            :ARG1 (s9t / 镇区
                :quant (s9o / 超过-01 :ARG1 (s9f / 三分之一)))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9j / 之际
        :op1 (s9y / 周年
            :quant 2
            :possessor (s9x / 政变)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / have-degree-91
            :ARG1 (s10n / 数字
                :mod (s10r / 实际))
            :ARG2 (s10g / 高)
            :ARG3 (s10m / 多)
            :aspect state)
        :op2 (s10k / 控制-01
            :ARG0 (s10j / military
                :name (s10n2 / name :op1 "缅军"))
            :ARG1 (s10t / 镇区
                :quant 72
                :ARG1-of (s10i / include-91
                    :ARG2 (s10t2 / 镇区
                        :quant 330
                        :unit (s10u / 个))))
            :mod (s10y / 只)
            :mod (s10x / 仍)
            :concession (s10c / 包括-01
                :ARG0 (s10q / 镇区
                    :mod (s10p / 这些))
                :ARG1 (s10w / 中心
                    :mod (s10v / 人口)
                    :mod (s10e / 主要)
                    :quant (s10s / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11k / 控制-01
    :ARG0 (s11a / military
        :name (s11n / name :op1 "缅军"))
    :ARG1 (s11t / 领土
        :quant (s11p / percentage-entity :value 40)
        :mod (s11b / 不到)
        :part-of (s11g / 国
            :mod (s11h / 该)))
    :temporal (s11d / 截至
        :op1 (s11e / date-entity :year 2023 :month 10))
    :concession (s11c / 坚称-01
        :ARG0 s11a
        :ARG1 (s11x / 控制-01
            :ARG0 s11a
            :ARG1 (s11z / 三分之二
                :mod (s11y / 约)
                :part (s11w / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :part-of s11g))
            :aspect state)
        :aspect performance)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12b / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12r / 地区
            :quant (s12q / 大部分)
            :part-of s12b)
        :temporal (s12y / 下半年
            :part-of (s12d / date-entity :year 2023))
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12l / and
            :op1 (s12c / 地区
                :mod (s12u / 城市))
            :op2 (s12v / 沿线
                :op1 (s12w / 边境
                    :mod (s12x / 印缅))))
        :ARG2 (s12f / 分子
            :mod (s12g / 顽固)
            :quant (s12h / 少数))
        :mod (s12i / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13f / 面临-01
        :ARG0 (s13m / military
            :name (s13n / name :op1 "缅军"))
        :ARG1 (s13p / 问题
            :mod (s13l / 人力))
        :ARG1-of (s13k / 开始-01
            :aspect performance)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect state)
    :op2 (s13h / have-mod-91
        :ARG1 (s13q / 情况
            :ARG1-of (s13i / identity-91
                :ARG2 (s13b / and
                    :op1 (s13c / 开小差-00
                        :aspect habitual)
                    :op2 (s13e / 低落-01
                        :ARG0 (s13s / 士气)
                        :aspect state))))
        :ARG2 (s13t / 普遍
            :degree intensifier)
        :aspect state)
    :op3 (s13g / 发动-01
        :ARG0 (s13u / and
            :op1 (s13v / military
                :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                :ARG1-of (s13w / identity-91
                    :ARG2 (s13o / organization
                        :name (s13n3 / name :op1 "PDF"))))
            :op2 (s13y / organization
                :name (s13n4 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13z / 攻势
            :mod (s13x1 / 大规模)
            :mod (s13x2 / 叛军)
            :ARG1-of (s13x3 / identity-91
                :ARG2 (s13r / event
                    :name (s13n5 / name :op1 "1027" :op2 "行动"))))
        :place (s13x5 / 西部
            :part-of (s13x6 / 国
                :mod (s13x7 / 该)))
        :aspect performance)
    :op4 (s13h2 / 占领-01
        :ARG0 s13r
        :ARG1 (s13i2 / and
            :op1 (s13j / 基地
                :quant 80
                :unit (s13k2 / 个))
            :op2 (s13l2 / 阵地
                :quant 220
                :unit (s13m2 / 个)
                :mod (s13n6 / 军政府))
            :op3 (s13o2 / 城镇
                :quant (s13p2 / 几个)))
        :mod (s13q2 / 成功)
        :temporal (s13r2 / 前
            :op1 (s13s2 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG0 (s14a / 反攻-01
        :quant (s14q / 一系列)
        :ARG0-of (s14i / 包括-01
            :ARG1 (s14c / and
                :op1 (s14x / event
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14w / 围困-01
                        :ARG1 (s14k / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14y / identity-91
                                :ARG2 (s14h / 首府
                                    :part-of (s14s / 州))))
                        :aspect performance))
                :op2 (s14b / 爆发-01
                    :ARG0 (s14u / 部队
                        :mod (s14z / 反-01
                            :ARG1 (s14j / 军政府)))
                    :ARG1 (s14d / 冲突)
                    :place (s14l / and
                        :op1 (s14r / state
                            :name (s14n3 / name :op1 "若开" :op2 "邦"))
                        :op2 (s14p / 北部
                            :part-of (s14t / state
                                :name (s14n4 / name :op1 "钦" :op2 "邦"))))
                    :mod (s14m / 重新)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :temporal (s14e / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15f / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15z / 反-01
                :ARG1 (s15j / 军政府)))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :ARG1-of (s15i / identity-91
                :ARG2 (s15t / 城镇
                    :mod (s15x / 县级)
                    :part-of (s15r / local-region
                        :name (s15n2 / name :op1 "实皆" :op2 "地区"))))
            :ARG1-of (s15s / 收复-01
                :ARG0 (s15b / 部队
                    :mod (s15j2 / 军政府))
                :temporal (s15h / 后)
                :aspect performance))
        :temporal (s15y / 上旬
            :part-of (s15d / date-entity :year 2023 :month 11))
        :cause (s15a / 攻势
            :source (s15e / event
                :name (s15n3 / name :op1 "1027" :op2 "行动")))
        :aspect performance)
    :op2 (s15o / 占领-01
        :ARG0 s15w
        :ARG1 (s15l / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15k / identity-91
                :ARG2 (s15m / 首府
                    :part-of (s15p / local-region
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15q / 上旬
            :part-of (s15d2 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :ARG1 (s16j / 进行-02
            :ARG1 (s16e / event
                :name (s16n / name :op1 "1027" :op2 "行动"))
            :aspect process)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16b / 北部
                    :part-of (s16s / state
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect process)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16x / and
                :op1 (s16m / city
                    :name (s16n3 / name :op1 "谬杭"))
                :op2 (s16g / 等)))
        :ARG1 (s16o / 手
            :possessor (s16u / 部队
                :part-of (s16r / military
                    :name (s16n4 / name :op1 "若开军"))))
        :temporal (s16y / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s1e)
               (s1e :after s1v)
               (document-creation-time :before s2b)
               (s2b :overlap s2i)
               (document-creation-time :before s3w)
               (document-creation-time :before s4g)
               (s4g :overlap s4d)
               (s4g :overlap s4l)
               (s4g :overlap s4c)
               (document-creation-time :before s5b)
               (s5b :after s5t)
               (document-creation-time :before s6u)
               (s6u :after s6f)
               (document-creation-time :before s7k)
               (document-creation-time :before s8h)
               (s8h :overlap s8d)
               (s8h :overlap s8x)
               (document-creation-time :before s9c)
               (s9c :overlap s9l)
               (document-creation-time :before s10z)
               (s10z :overlap s10h)
               (s10z :overlap s10k)
               (document-creation-time :before s11k)
               (document-creation-time :before s12o)
               (s12o :overlap s12e)
               (document-creation-time :before s13f)
               (s13f :overlap s13h)
               (s13f :overlap s13g)
               (s13g :after s13h2)
               (document-creation-time :before s14f)
               (s14f :overlap s14w)
               (s14f :overlap s14b)
               (document-creation-time :before s15f)
               (s15f :after s15o)
               (s15f :after s15s)
               (document-creation-time :before s16c)
               (s16c :before s16t)
               (s16c :overlap s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s1v)
            (author :full-affirmative s2b)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3z)
            (author :full-affirmative s3h)
            (author :full-affirmative s4g)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4c)
            (author :full-affirmative s5b)
            (author :full-affirmative s5t)
            (author :full-affirmative s6u)
            (author :full-affirmative s6f)
            (author :full-affirmative s6j)
            (author :full-affirmative s7k)
            (author :full-affirmative s7x)
            (author :full-affirmative s8h)
            (author :full-affirmative s8d)
            (author :full-affirmative s8x)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s10z)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10k)
            (author :full-affirmative s10c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c)
            (author :full-affirmative s11x)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s13f)
            (author :full-affirmative s13h)
            (author :full-affirmative s13c)
            (author :full-affirmative s13e)
            (author :full-affirmative s13g)
            (author :full-affirmative s13h2)
            (author :full-affirmative s14f)
            (author :full-affirmative s14i)
            (author :full-affirmative s14w)
            (author :full-affirmative s14b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15s)
            (author :full-affirmative s15o)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s3m :same-entity s10j)
            (s10j :same-entity s11a)
            (s11a :same-entity s13m)
            (s6o :same-entity s7o)
            (s6m :same-entity s8j)
            (s8j :same-entity s14j)
            (s14j :same-entity s15j)
            (s1p :same-entity s4x)
            (s4x :same-entity s6p)
            (s6p :same-entity s9x)
            (s1k :same-entity s4k)
            (s13r :same-entity s15e)
            (s15e :same-entity s16e)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1w / war
            :name (s1n4 / name
                :op1 "缅甸"
                :op2 "内战")
            :ARG1-of (s1x10 / 称为-01
                :ARG2 (s1a2 / and
                    :op1 (s1x19 / 缅甸春季革命)
                    :op2 (s1x4 / 人民保卫战))
                :aspect state
                :mod (s1x / 也))
            :temporal (s1x7 / 至今-01
                :op1 (s1d / date-entity
                    :year 2021)))
        :ARG2 (s1x2 / 内战
            :ARG0-of (s1x3 / 持续-01
                :aspect activity)
            :unit (s1x8 / 场)
            :quant 1
            :ARG1-of (s1x5 / 伴随-01
                :ARG0 (s1x14 / 内乱
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "缅甸"))
                    :mod (s1x17 / 长期))
                :aspect activity)))
    :ARG2 (s1h / have-cause-91
        :ARG1 (s1x24 / 升级-02
            :ARG0 (s1x18 / 内乱
                :place (s1c2 / country
                    :name (s1n2 / name
                        :op1 "缅甸")))
            :extent (s1x25 / 大幅)
            :aspect performance)
        :ARG2 (s1a5 / and
            :op1 (s1x15 / 政变-01
                :mod (s1x16 / 军事)
                :year 2021
                :aspect performance)
            :op2 (s1x11 / 镇压-01
                :ARG1 (s1x13 / 活动
                    :mod (s1x21 / 抗议)
                    :topic (s1x26 / 反政变))
                :manner (s1x12 / 暴力)
                :aspect performance
                :mod (s1x9 / 随后)))))

# ::snt 2
# sentence level graph:
(s2x / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2x2 / 士兵
            :unit (s2x3 / 名)
            :quant (s2x4 / 数千))
        :op2 (s2h / have-org-role-91
            :ARG1 (s2o / organization
                :name (s2n / name
                    :op1 "缅甸"
                    :op2 "国防军")
                :possessor-of (s2x9 / 政权
                    :mod (s2x6 / 该
                        :refer-person 3rd
                        :refer-number singular)))
            :ARG2 (s2x8 / 将军
                :quant 6
                :unit (s2x7 / 名)))
        :mod (s2x5 / 包括))
    :aspect performance
    :temporal (s2x11 / 截至
        :op1 (s2d2 / date-entity
            :year 2024
            :month 2)))

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3x2 / 观察家
        :unit (s3x3 / 群)
        :quant 1)
    :ARG1 (s3a / and
        :op1 (s3a3 / and
            :op1 (s3x13 / 强大-01
                :ARG0 (s3x5 / 军队
                    :part (s3m2 / military
                        :name (s3n2 / name
                            :op1 "缅军")))
                :aspect state)
            :op2 (s3x14 / 精良-01
                :ARG0-of (s3x15 / 装备)
                :aspect state)
            :mod (s3x4 / 仍然))
        :op2 (s3h2 / have-91
            :ARG0 s3x5
            :ARG1 (s3a2 / and
                :op1 (s3x8 / 盟友
                    :mod (s3x9 / 外部))
                :op2 (s3x10 / 资源
                    :mod (s3x11 / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (s4i2 / international-organization
        :name (s4n / name
            :op1 "联合国"
            :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x2 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4x20 / 1760万)
                :unit (s4x21 / 人))
            :ARG1 (s4x11 / 援助
                :mod (s4x12 / 人道))
            :aspect state)
        :op2 (s4x3 / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4x9 / 160万)
                :unit (s4x10 / 人))
            :place (s4x15 / 境内)
            :aspect state)
        :op3 (s4x4 / 摧毁-01
            :ARG1 (s4x16 / 建筑
                :mod (s4x17 / 民用)
                :unit (s4x18 / 座)
                :quant (s4x5 / 55000
                    :mod (s4x6 / 超过)))
            :aspect performance))
    :temporal (s4x7 / 自
        :time (s4d / date-entity
            :year 2021
            :month 2)
        :temporal-of (s4x8 / 政变-01))
    :temporal (s4x19 / 截至
        :time (s4d2 / date-entity
            :year 2023
            :month 3))
    :aspect performance
    :place (s4c2 / country
        :name (s4n2 / name
            :op1 "缅甸")))

# ::snt 5
# sentence level graph:
(s5x / 表示-01
    :ARG0 (s5i2 / international-organization
        :name (s5n / name
            :op1 "联合国"
            :op2 "人道"
            :op3 "事务"
            :op4 "协调"
            :op5 "厅"
            :op6 "（"
            :op7 "UNOCHA"
            :op8 "）"))
    :ARG1 (s5x2 / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5x4 / 4万多)
            :unit (s5x3 / 人)
            :mod (s5x6 / 已)
            :aspect performance)
        :ARG1 (s5x5 / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name
                        :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name
                        :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name
                        :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

# ::snt 7
# sentence level graph:
(s7x / 控制-01
    :ARG0 (s7x2 / 反对派)
    :ARG1 (s7x3 / 领土
        :mod (s7b / but-91
            :op1 (s7x7 / 大片)
            :op2 (s7x8 / 稀少-01
                :ARG0-of (s7x9 / 人口))))
    :aspect performance
    :temporal (s7x4 / 到
        :op1 (s7d / date-entity
            :year 2022)))

# ::snt 8
# sentence level graph:
(s8x / 导致-01
    :ARG1 (s8x2 / 袭击-01
        :ARG0 (s8x9 / 军政府)
        :place (s8a / and
            :op1 (s8x4 / 村庄)
            :op2 (s8x5 / 城镇)
            :quant (s8x3 / 许多))
        :aspect performance)
    :ARG2 (s8x6 / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8x10 / 数万)
            :unit (s8x11 / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9i / individual-person
        :name (s9n / name
            :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / organization
                :name (s9n2 / name
                    :op1 "国家"
                    :op2 "行政"
                    :op3 "委员会"))
            :ARG3 (s9x2 / 主席)))
    :ARG1 (s9x6 / 失去-01
        :ARG1 (s9x3 / 控制-01
            :ARG1 (s9x7 / 镇区
                :quant (s9x11 / 三分之一
                    :mod (s9x12 / 超过)))
            :aspect performance
            :manner (s9x5 / 稳定))
        :aspect performance)
    :temporal (s9d / date-entity
        :year 2023
        :month 2
        :temporal-of (s9x8 / 政变-01
            :quant 2
            :unit (s9x13 / 周年)
            :mod (s9x4 / 际)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 观察员
        :mod (s10x3 / 独立))
    :ARG1 (s10a / and
        :op1 (s10x4 / 高-02
            :ARG1 (s10x5 / 数字
                :mod (s10x6 / 实际))
            :degree (s10x9 / 得多)
            :aspect state
            :mod (s10x8 / 要)
            :mod (s10x7 / 可能))
        :op2 (s10x10 / 控制-01
            :ARG0 (s10x11 / 缅军)
            :ARG1 (s10x12 / 镇区
                :quant 72
                :unit (s10x13 / 个)
                :mod (s10x16 / 只有)
                :part (s10i2 / implicit-argument
                    :quant 330
                    :unit (s10x14 / 个)))
            :concession (s10x17 / 包括-01
                :ARG1 (s10x18 / 镇区
                    :quant (s10x19 / 这些))
                :ARG2 (s10x20 / 中心
                    :quant (s10x21 / 所有)
                    :mod (s10x22 / 主要)
                    :mod (s10x23 / 人口))
                :aspect state)
            :aspect activity
            :mod (s10x15 / 仍))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11x / 控制-01
        :ARG0 (s11x4 / 缅军)
        :ARG1 (s11x10 / 领土
            :quant (s11x11 / 不到-01
                :ARG0 (s11p / percentage-entity
                    :value 40))
            :possessor-of (s11x12 / 该国
                :refer-number singular))
        :aspect performance
        :temporal (s11x9 / 截至
            :op1 (s11d2 / date-entity
                :year 2023
                :month 10)))
    :ARG2 (s11x2 / 坚称-01
        :ARG0 (s11p2 / person
            :refer-person 3rd
            :refer-number plural
            :mod (s11x7 / 自己))
        :ARG1 (s11x3 / 控制-02
            :ARG1 (s11x5 / 乡镇
                :unit (s11x13 / 个)
                :possessor s11x12
                :quant (s11x6 / 三分之二
                    :ratio-of 330))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name
                :op1 "钦兰"
                :op2 "国防军")
            :possessor-of (s12x4 / 钦邦))
        :ARG1 (s12x5 / 地区
            :quant (s12x6 / 大部分)
            :possessor-of (s12x7 / 该邦
                :refer-number singular))
        :temporal (s12x17 / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x14 / 分子
            :mod (s12x15 / 顽固)
            :quant (s12x16 / 少数))
        :place (s12a2 / and
            :op1 (s12x3 / 城市
                :mod (s12x8 / 地区))
            :op2 (s12x11 / 边境
                :mod (s12x13 / 沿线)
                :possessor-of (s12c2 / country-region
                    :name (s12n3 / name
                        :op1 "印缅"))))
        :aspect state
        :mod (s12x2 / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13a2 / and
        :op1 (s13x / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name
                    :op1 "缅军"))
            :ARG1 (s13x2 / 问题
                :mod (s13x3 / 人力))
            :ARG1-of (s13x4 / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity
                :year 2023
                :month 10)
            :aspect state)
        :op2 (s13x5 / 普遍-01
            :degree (s13x6 / 极为)
            :ARG0-of (s13x7 / 情况
                :mod (s13a3 / and
                    :op1 (s13x8 / 开小差-00)
                    :op2 (s13x9 / 低落-01
                        :ARG0 (s13x10 / 士气))))
            :aspect state)
        :temporal (s13x29 / 恰逢
            :op1 (s13x11 / 发动-01
                :ARG0 (s13a4 / and
                    :op1 (s13m3 / military
                        :name (s13n4 / name
                            :op1 "人民"
                            :op2 "防卫军"
                            :op3 "PDF"))
                    :op2 (s13m2 / military
                        :name (s13n3 / name
                            :op1 "三兄弟"
                            :op2 "联盟")))
                :ARG1 (s13x15 / 攻势
                    :mod (s13x16 / 大规模)
                    :mod (s13x30 / 叛军)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n2 / name
                                :op1 "1027"
                                :op2 "行动"))))
                :aspect activity
                :place (s13x13 / 该国
                    :part-of (s13x14 / 西部)
                    :refer-number singular))))
    :op2 (s13x17 / 占领-01
        :ARG1 (s13a5 / and
            :op1 (s13x23 / 基地
                :quant 80
                :unit (s13x24 / 个))
            :op2 (s13x21 / 阵地
                :quant 220
                :unit (s13x22 / 个)
                :possessor-of (s13x28 / 军政府))
            :op3 (s13x25 / 城镇
                :unit (s13x26 / 个)
                :quant (s13x27 / 几)))
        :duration (s13x18 / 行动
            :mod (s13x19 / 该
                :refer-number singular))
        :manner (s13x20 / 成功)
        :temporal (s13x12 / 之前
            :op1 (s13d3 / date-entity
                :year 2023
                :month 11
                :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14x4 / 一系列)
        :place (s14a3 / and
            :op1 (s14m2 / military
                :name (s14n5 / name
                    :op1 "若开"
                    :op2 "邦"))
            :op2 (s14s2 / state
                :name (s14n6 / name
                    :op1 "钦"
                    :op2 "邦")))
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14a2 / and
                :op1 (s14w / war
                    :name (s14n4 / name
                        :op1 "1111"
                        :op2 "行动")
                    :place (s14c / city
                        :name (s14n2 / name
                            :op1 "垒固")
                        :mod (s14x8 / 首府)
                        :part (s14s3 / state
                            :name (s14n7 / name
                                :op1 "围困"
                                :op2 "州"))))
                :op2 (s14x2 / 爆发-01
                    :ARG0 (s14x6 / 部队
                        :mod (s14x7 / 反军政府))
                    :ARG1 (s14x5 / 冲突)
                    :aspect performance
                    :ARG0-of (s14x3 / 重新-01)))))
    :aspect performance
    :temporal (s14d / date-entity
        :year 2023
        :month (s14a4 / and
            :op1 10
            :op2 11)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15m / military
            :name (s15n4 / name
                :op1 "反"
                :op2 "军政府"
                :op3 "武装"))
        :ARG1 (s15l / 城镇
            :name (s15n / name
                :op1 "高林")
            :place (s15d / 地区
                :name (s15x4 / 实皆))
            :level (s15x3 / 县级)
            :ARG1-of (s15x5 / 收复-01
                :ARG0 (s15x7 / 部队
                    :possessor-of (s15m2 / military
                        :name (s15n2 / name
                            :op1 "军政府")))
                :temporal (s15x6 / 后)))
        :temporal (s15t / date-entity
            :year 2023
            :month 11
            :part-of (s15x8 / 上旬))
        :aspect performance
        :start (s15o / 攻势
            :mod (s15w / war
                :name (s15n5 / name
                    :op1 "1027"
                    :op2 "行动"))
            :mod (s15x9 / 起自)))
    :op2 (s15x2 / 占领-01
        :ARG1 (s15c / 首府
            :name (s15n3 / name
                :op1 "老街")
            :place (s15z / 自治区
                :name (s15x10 / 果敢)))
        :time (s15t2 / date-entity
            :year 2024
            :month 1
            :part-of (s15x11 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i2)
        (document-creation-time :before s1x15)
        (s1x15 :after s1x11)
        (document-creation-time :overlap s2x)
        (document-creation-time :before s3x)
        (document-creation-time :overlap s3x13)
        (document-creation-time :overlap s3x14)
        (document-creation-time :before s4x)
        (document-creation-time :before s4x2)
        (document-creation-time :before s4x3)
        (document-creation-time :before s4x4)
        (document-creation-time :before s5x)
        (document-creation-time :before s5x2)
        (document-creation-time :before s7x)
        (document-creation-time :before s8x)
        (document-creation-time :before s8x2)
        (document-creation-time :before s8x6)
        (s8x2 :after s8x6)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x6)
        (s6x13 :before s9x8)
        (document-creation-time :before s10x)
        (document-creation-time :overlap s10x4)
        (document-creation-time :overlap s10x17)
        (document-creation-time :before s11x2)
        (document-creation-time :before s11x)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x8)
        (document-creation-time :before s13x)
        (document-creation-time :before s13x5)
        (document-creation-time :before s13x11)
        (document-creation-time :before s13x17)
        (s13d :after s13x17)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x2)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x2)
        (s15x :after s15x2)
        (document-creation-time :before s16x2)
        (document-creation-time :before s16x7)
        (s15x2 :after s16x7))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x21)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x5)
        (root :modal author)
        (author :full-negative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :neutral-affirmative s10x4)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x10)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x3)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x8)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x5)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x17)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x2)
        (root :modal author)
        (author :full-affirmative s16x2)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x9))
    :coref ((s6x2 :same-entity s7x2)
        (s8x9 :same-entity s6x16)
        (s4c2 :same-entity s11x9)
        (s4c2 :same-entity s11x12)
        (s11p2 :subset-of s11x7)))

### Differences between run 1 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :aspect activity ... (23 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 内战; 内战 :place country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; 称为-01 :ARG1 内战; and :op1 event; event; event :name name; name :op2 "春季"; name :op3 "革命"; and :op2 event; event ... (26 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op1 "缅甸"; name :op2 "国防军"; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军 ... (2 more)
  you have, the gold does not: 不战而降-01 :ARG0 士兵; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; military :part 将军; military; military :name name; name :op1 "缅甸国防军"; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权; 包括-01 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; 装备 :ARG0 精良-01; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; 精良-01 :ARG0 装备; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (11 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UN"; 需要-01 :ARG0 人; 人 :quant 17600000; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect process; 需要-01 :place country; name ... (11 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 逃往-01 :ARG1 邻国; 邻国; 邻国 :example and
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UNOCHA"; 逃往-01 :ARG0 人; 人 :quant 40000; 人 :mod 多; 多; 逃往-01 :ARG1 国; 国; 国 :mod 邻; 邻 ... (5 more)
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; 后 :op1 政变-01; 政变-01 ... (5 more)
  you have, the gold does not: and; and :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 开始-01 :ARG1 联合-03; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :temporal 月; 月; 月 :quant 几; 月 :unit 个; 个; 后 :duration 月; 后 :op1 政变 ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 领土 :quant 大片; 领土 :mod 稀少-01; 稀少-01 :ARG0 人口; 领土 :part 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; have-cause-91 :ARG2 袭击-01; have-cause-91 :place and; 村庄 :quant 许多; have-cause-91 :aspect state
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 镇区 :quant 超过-01; 超过-01; 超过-01 :ARG1 三分之一; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 2; 周年 :possessor 政变 ... (1 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有 ... (8 more)
  you have, the gold does not: and :op1 高-01; 高-01; 高-01 :ARG0 数字; 高-01 :extent 多; 多; 高-01 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个 ... (7 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person; person :refer-person 3rd ... (11 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 国; 国; 国 :mod 该; 该; 领土 :quant 不到; 不到; 不到 :op1 percentage-entity; 控制-01 :concession 坚称-01; 坚称-01 :ARG0 military ... (11 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; 分子 :mod 顽固; 顽固; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线 ... (4 more)
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; 邦 :part 地区; 邦; 邦 :mod 该; 该; date-entity :part 下半年; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市 ... (8 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; 普遍-01 :degree 极为; 情况 :ARG0 普遍-01; 情况 :mod and; and :op1 开小差-00; 开小差-00; and :temporal 恰逢; 恰逢 :op1 发动-01; name :op3 "PDF"; identity-91 :ARG2 war; war; war :name name; 发动-01 :aspect activity; 发动-01 :place 该国 ... (16 more)
  you have, the gold does not: 普遍-01 :ARG0 情况; identity-91 :ARG1 情况; identity-91 :ARG2 and; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect state; 低落-01 :aspect state; 普遍-01 :mod 极为; and :op3 发动-01; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 military; name :op1 "PDF"; military ... (19 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war; war; war :name name ... (17 more)
  you have, the gold does not: 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 一系列; 包括-01 :ARG0 反攻-01; 包括-01; 包括-01 :ARG1 and; and :op1 event; event; event :name name; 围困-01 :ARG0 event; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91 ... (28 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: and; and :op1 夺取-01; 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆 ... (23 more)
  you have, the gold does not: consecutive; consecutive :op1 夺取-01; 夺取-01 :ARG0 武装; 武装; 武装 :mod 反-01; 反-01; 反-01 :ARG1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 城镇 ... (36 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county ... (6 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 event; event; event :name name; 进行-02 :aspect process; 继续-01 :temporal 后; 停火-01 :ARG0 implicit-argument; implicit-argument; 停火-01 :place 北部; state :part 北部; state ... (19 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)) ... (22 more)
  you have, the gold does not: (document-creation-time :overlap 至今(s1)); (identity-91(s1) :overlap 称为-01(s1)); (identity-91(s1) :overlap 伴随-01(s1)); (identity-91(s1) :overlap 持续-01(s1)); (document-creation-time :before 升级-01(s1)); (document-creation-time :before 镇压-01(s1)); (镇压-01(s1) :before 抗议-01(s1)); (镇压-01(s1) :after 升级-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 抗议-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 不战而降-01(s2)); (不战而降-01(s2) :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 精良-01(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-01(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (需要-01(s4) :overlap 援助-01(s4)); (document-creation-time :before date-entity(s4)) ... (95 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战 ... (22 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; 内战 :place country; and :op1 event; event; event :name name; name :op2 "春季"; name :op3 "革命"; and :op2 event; event; event :name name ... (26 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op1 "缅甸"; name :op2 "国防军"; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括 ... (1 more)
  you have, the gold does not: and :op1 不战而降-01; 不战而降-01 :ARG0 士兵; and :op2 包括-01; 包括-01; 包括-01 :ARG0 士兵; 包括-01 :ARG1 将军; military :part 将军; military; military :name name; name :op1 "缅甸国防军"; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权; identity-91 :aspect state ... (1 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; and :op2 装备-01; 装备-01; 装备-01 :ARG1 军队; 装备-01 :manner 精良; 精良; 装备-01 :aspect state; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (11 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UN"; 需要-01 :ARG0 人; 人 :quant 17600000; 人 :place country; name; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 需要-01 :temporal 以来 ... (10 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 逃往-01 :ARG1 邻国; 邻国; 邻国 :example and
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UNOCHA"; 逃往-01 :ARG0 人; 人 :quant 40000; 人 :mod 多; 多; 逃往-01 :ARG1 国; 国; 国 :mod 邻; 邻 ... (5 more)
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; 后 :op1 政变-01; 政变-01; temporal-quantity :mod 里; 里 ... (4 more)
  you have, the gold does not: consecutive :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 开始-01 :ARG1 联合-03; 联合-03 :temporal 月; 月; 月 :quant 几个; 几个; 月 :temporal 后; 后 :op1 政变; 政变; 联合-03 :aspect performance ... (1 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 领土 :quant 大片; 稀少-01 :ARG0 领土; 稀少-01 :ARG0 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; 驱逐-01 :place and; 村庄 :quant 许多; have-cause-91 :ARG2 袭击-01
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 镇区 :quant 超过-01; 超过-01; 超过-01 :ARG1 三分之一; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 2 ... (2 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有 ... (9 more)
  you have, the gold does not: and :op1 have-degree-91; have-degree-91; have-degree-91 :ARG1 数字; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 多; 多; have-degree-91 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; include-91 :ARG1 镇区 ... (11 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person; person :refer-person 3rd ... (11 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :quant percentage-entity; 领土 :mod 不到; 不到; 国 :part 领土; 国; 国 :mod 该; 该; 国 :part 乡镇; 控制-01 :concession 坚称-01 ... (11 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境; country-region ... (2 more)
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; state :part 地区; date-entity :part 下半年; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :op1 边境; 边境 :mod 印缅 ... (2 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op2 普遍-01; 普遍-01; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; 情况 :mod and; 普遍-01 :aspect state; and :temporal 恰逢; 恰逢; 恰逢 :op1 发动-01; name :op3 "PDF"; and :op2 military; military ... (24 more)
  you have, the gold does not: and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 情况; identity-91 :ARG1 情况; identity-91 :ARG2 and; 开小差-00 :aspect habitual; 低落-01 :aspect state; have-mod-91 :ARG2 普遍; 普遍; 普遍 :degree intensifier; have-mod-91 :aspect state; and :op3 发动-01; identity-91 :ARG1 military; identity-91 ... (26 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war; war; war :name name ... (14 more)
  you have, the gold does not: 发生-01 :ARG0 反攻-01; 反攻-01; 反攻-01 :quant 一系列; 包括-01 :ARG0 反攻-01; 包括-01; 包括-01 :ARG1 and; and :op1 event; event; event :name name; 围困-01 :ARG0 event; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91 ... (24 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: and; and :op1 夺取-01; 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆 ... (23 more)
  you have, the gold does not: consecutive; consecutive :op1 夺取-01; 夺取-01 :ARG0 武装; 武装; 武装 :mod 反-01; 反-01; 反-01 :ARG1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 城镇 ... (31 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county ... (6 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 event; event; event :name name; 进行-02 :aspect process; 继续-01 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦" ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)); (document-creation-time :before 坚称-01(s11)) ... (17 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :before 升级-01(s1)); (升级-01(s1) :after 镇压-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before 不战而降-01(s2)); (不战而降-01(s2) :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative 拥有-01(s3)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-01(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (政变(s1) :same-entity 政变(s4)); (country(s1) :same-entity country(s4)); (表示-01(s5) :after 逃往-01(s5)); (document-creation-time :before 联合-03(s6)); (联合-03(s6) :after 发起-01(s6)); (author :full-affirmative 联合-03(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻-01(s6)); (政变(s4) :same-entity 政变(s6)); (author :full-affirmative 稀少-01(s7)); (document-creation-time :before have-cause-91(s8)); (have-cause-91(s8) :overlap 驱逐-01(s8)); (have-cause-91(s8) :overlap 袭击-01(s8)); (author :full-affirmative have-cause-91(s8)); (军政府(s6) :same-entity 军政府(s8)) ... (32 more)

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
