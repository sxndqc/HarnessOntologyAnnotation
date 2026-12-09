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
- 尽管 X standing alone, with no 但 after it (Y ， 尽管 X) → `(Y :concession X)` or `(have-concession-91 :ARG1 Y :ARG2 X)`, not but-91 (gold doc 9 s10, s11).
- Recorded words from news gold: 水浸 → `(浸-01 :ARG2 (水))`; 超过 N → `(超过-01 :ARG1 N)`, not 逾-01; 无需 上班 → `(上班-01 :polarity -)`; 不战而降 → `不战而降-01` (one predicate); 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 开始 + V → `(V :ARG1-of (开始-01))`, with V as the main event.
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
- X ，所以/因此 Y with no 因为 before X → `(Y … :ARG1-of (have-reason-91 :ARG2 X))`, nested for chains (雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 无法 提早 预告 → 低-01 has-reason the 大/突然 clauses, and 预告-01 has-reason 低-01). Never have-cause-91 at the root for these (gold zh-t0016 s12, s13, s15).
- In news, a clause followed by its direct consequences (政府 启动 极端 情况 ， 学校 停课 ， 上班族 无需 上班; 出入口 遭遇 水浸 ， 人 被 困 ， 列车 停驶) → `(X … :cause-of (and :op1 Y :op2 Z))`, not consecutive or a flat and (gold zh-t0016 s6, s8).
- X 创下 (有) 纪录 以来 的 最高 / 新高 → no 创下-01 node: `(X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最) :range (以来 :op1 (纪录 :ARG1-of (have-start-91 :ARG2 (date-entity :year 1884))))))`; for 新高 write `:ARG3 (新)` (gold zh-t0016 s7, s9).
- 形容 X 为 / 是 Y → `形容-03` (ARG2 the description). 五百年一遇 → `(遇-01 :aspect habitual :frequency (temporal-quantity :quant 500 :unit (年)))` with `(present-reference :overlap 遇-01)`; never a single bare node `(五百年一遇)`.
- Wars and named military operations → `war`: 缅甸 内战 → `(war :name (name :op1 "缅甸" :op2 "内战"))`; 1027 行动, 1111 行动 → `(war :name (name :op1 "1027" :op2 "行动"))`. Never `event`. 政变 is an event: `(政变-01 :mod (军事) :aspect performance)`, never a bare noun.

## Edits so far (most recent last)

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
- applied modify: Gold and guidelines link events to their time expression with :contained
- applied modify: Runs used h23m44 format; news gold uses 23h44m
- applied add: Both runs wrote have-cause-91 roots where gold has have-reason-91
- applied add: Both runs flattened cause-consequence into consecutive/and
- applied add: Both runs created 创下-01 events for records
- applied add: Run 1 kept 五百年一遇 bare with 形容-01 :manner
- applied modify: Both runs wrote 需要-02 with the stations as needer
- applied modify: Both runs turned 导致 into have-cause-91; gold keeps 导致-01
- applied add: Both runs wrote event for operations and a bare noun for 政变
- applied modify: Gold zh-t0016 writes bare 政府 as a plain node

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
(s1i / identity-91
    :ARG1 (s1c / 案
        :topic (s1y / 遇袭-00
            :ARG0 (s1v / 车队
                :possessor (s1o / international-organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                    :ARG1-of (s1j / identity-91
                        :ARG2 (s1z / 组织 :mod (s1h / 人道主义))
                        :aspect state)))
            :place (s1g / local-region :name (s1n2 / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1e / 空袭-01
        :ARG0 (s1m / armed-organization
            :name (s1n3 / name :op1 "国防军")
            :possessor-of (s1k / country :name (s1n4 / name :op1 "以色列")))
        :ARG1 s1v
        :mod (s1x / 连续)
        :quant 3
        :unit (s1u / 次)
        :instrument (s1w / 无人机)
        :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1q / 晚))
        :temporal (s1t / 当时)
        :aspect performance)
    :temporal s1p
    :aspect state)

Note: the graph above has an error, because `s1p` is used before it is defined. This is the corrected graph.

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 案
        :topic (s1y / 遇袭-00
            :ARG0 (s1v / 车队
                :possessor (s1o / international-organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                    :ARG1-of (s1j / identity-91
                        :ARG2 (s1z / 组织 :mod (s1h / 人道主义))
                        :aspect state)))
            :place (s1g / local-region :name (s1n2 / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1e / 空袭-01
        :ARG0 (s1m / armed-organization
            :name (s1n3 / name :op1 "国防军")
            :possessor-of (s1k / country :name (s1n4 / name :op1 "以色列")))
        :ARG1 s1v
        :mod (s1x / 连续)
        :quant 3
        :unit (s1u / 次)
        :instrument (s1w / 无人机)
        :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1q / 晚))
        :temporal (s1t / 当时)
        :temporal (s1p / 提供-01
            :ARG0 s1v
            :ARG1 (s1a / 援助-01
                :ARG1 (s1f / 粮食 :mod (s1r / 人道))
                :aspect process)
            :place (s1c2 / city
                :name (s1n5 / name :op1 "代尔拜莱赫")
                :part-of (s1z2 / 中部
                    :part-of (s1l / local-region :name (s1n6 / name :op1 "加沙" :op2 "地带"))))
            :aspect process)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2c / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2h / 人道)
            :part-of (s2v / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :mod (s2z / 这场)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3a / 宣布-01
        :ARG0 (s3o / international-organization :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3x / 行动-01
                :ARG0 s3o
                :mod (s3h / 人道)
                :topic (s3y / 援助-01
                    :place (s3g / local-region :name (s3n2 / name :op1 "加沙" :op2 "地带"))
                    :aspect process)
                :aspect process)
            :aspect performance)
        :temporal (s3b / 后
            :op1 (s3f / 发生-01 :ARG1 (s3e / 事件) :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3o
        :ARG1 (s3i / 饶恕-01
            :polarity -
            :ARG1 (s3r / 行为
                :ARG1-of (s3d / identity-91
                    :ARG2 (s3k / and
                        :op1 (s3m / 作为-02
                            :ARG0 (s3s / 粮食)
                            :ARG1 (s3w / 武器 :mod (s3t / 战争))
                            :aspect state)
                        :op2 (s3v / 袭击-01
                            :ARG1 (s3j / 援助者 :mod (s3h2 / 人道))
                            :aspect performance)))
                :aspect state)
            :aspect state)
        :aspect performance)
    :op3 (s3y2 / and
        :op1 (s3l2 / 表示-01
            :ARG0 (s3l / 领袖
                :possessor (s3q / 国 :quant (s3q2 / 各) :mod (s3m2 / 世界)))
            :ARG1 (s3zz / 震惊)
            :aspect performance)
        :op2 (s3z2 / 谴责-01
            :ARG0 s3l
            :ARG1 (s3e2 / 空袭-01 :aspect performance)
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4c / consecutive
        :op1 (s4a / 承认-01
            :ARG0 (s4i / country :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 (s4f / 方 :mod (s4i2 / country :name (s4n2 / name :op1 "以色列")))
        :ARG1 (s4j / identity-91
            :ARG1 (s4e / 空袭-01 :mod (s4z / 这次) :aspect performance)
            :ARG2 (s4u / 意外
                :mod (s4x / 不幸)
                :ARG1-of (s4g / 导致-01
                    :ARG0 (s4y / 以为-01
                        :ARG0 s4f
                        :ARG1 (s4m / 混入-01
                            :ARG0 (s4w / 成员
                                :mod (s4q / 武装)
                                :part-of (s4h / political-organization :name (s4n3 / name :op1 "哈马斯")))
                            :ARG1 (s4p / 中 :op1 (s4v / 车队))
                            :aspect performance)
                        :manner (s4o / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5a / 发动-01
        :ARG0 (s5h / political-organization :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5x / event :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5k / and
        :op1 (s5y / 予以-01
            :ARG0 (s5i / country :name (s5n3 / name :op1 "以色列"))
            :ARG1 (s5r / 反击-01 :ARG0 s5i :aspect performance)
            :temporal (s5l / 随即)
            :aspect performance)
        :op2 (s5w / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5b / 爆发-01
        :ARG1 (s5z / war :name (s5n4 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region :name (s6n / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒 :mod (s6a / 大) :mod (s6h / 人为))
    :temporal (s6t / 后 :op1 (s6s / 此))
    :cause (s6b / 封锁-01
        :ARG0 (s6i / country :name (s6n2 / name :op1 "以色列"))
        :ARG1 s6g
        :aspect process)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7q / 名)
        :ARG0-of (s7w / 工作-01 :aspect activity)
        :ARG3-of (s7r / have-org-role-92
            :ARG2 (s7u / international-organization
                :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7j / 简称-01 :ARG2 (s7n2 / name :op1 "UNRWA") :aspect state)
                :ARG0-of (s7a / 提供-01
                    :ARG1 (s7e / 援助-01 :mod (s7h / 人道主义) :aspect process)
                    :ARG2 (s7m / 平民 :possessor (s7g / local-region :name (s7n3 / name :op1 "加沙")))
                    :aspect process))
            :aspect state))
    :place (s7x / 行动-01 :aspect process)
    :mod (s7y / 已)
    :temporal (s7t / 至 :op1 (s7dd / date-entity :year 2024 :month 4 :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 通过-01
        :ARG0 (s8j / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8o / international-organization :name (s8n / name :op1 "联合国" :op2 "国际法院"))
                :aspect state)
            :ARG0-of (s8r / 审理-01
                :ARG1 (s8s / 诉-01
                    :ARG0 (s8c2 / country :name (s8n2 / name :op1 "南非"))
                    :ARG1 (s8i / country
                        :name (s8n3 / name :op1 "以色列")
                        :ARG0-of (s8f / 犯下-01
                            :ARG1 (s8z / 罪 :mod (s8m / 种族灭绝))
                            :aspect performance))
                    :aspect performance)
                :aspect process))
        :ARG1 (s8c / 裁决-01 :mod (s8t2 / 临时) :aspect performance)
        :manner (s8y / 一致)
        :temporal (s8t / temporal-quantity
            :quant 3
            :unit (s8u / 天)
            :mod (s8b / 前 :op1 (s8v / 事发-01 :ARG0 (s8x / implicit-argument) :aspect performance)))
        :aspect performance)
    :op2 (s8q / 要求-02
        :ARG0 s8j
        :ARG1 s8i
        :ARG2 (s8k / 须-01
            :ARG0 s8i
            :ARG1 (s8e / and
                :op1 (s8u2 / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8w / 进入-01
                        :ARG0 (s8wu / 物资 :mod (s8jy / 救援))
                        :ARG1 (s8g / local-region :name (s8n4 / name :op1 "加沙"))
                        :manner (s8zu / 阻碍-01 :polarity - :ARG1 s8wu :mod (s8r2 / 任何) :aspect process)
                        :aspect performance)
                    :aspect performance)
                :op2 (s8u3 / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8gy / 供应-01
                        :ARG1 (s8sd / 水电 :mod (s8jb / 基本) :purpose (s8sh / 生活))
                        :ARG2 (s8g2 / local-region :name (s8n5 / name :op1 "加沙" :op2 "地带"))
                        :aspect process)
                    :aspect performance)
                :op3 (s8zk / 展开-01
                    :ARG0 s8i
                    :ARG1 (s8jj / 救援-01 :mod (s8rd / 人道主义) :aspect process)
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG2 (s9c / 裁决-01 :mod (s9t / 临时) :aspect performance)
    :ARG1 (s9a / and-but
        :op1 (s9m / 面临-01
            :polarity -
            :ARG0 (s9g / local-region :name (s9n / name :op1 "加沙"))
            :ARG1 (s9k / 危机 :topic (s9f / 饥荒 :mod (s9d / 大)))
            :aspect state)
        :op2 (s9e / 发生-01
            :ARG1 (s9f2 / 饥荒 :mod (s9d2 / 大))
            :aspect process))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10r / 报告-01
        :ARG0 (s10o / 观察员
            :ARG3-of (s10h / have-org-role-92
                :ARG2 (s10u / international-organization :name (s10n / name :op1 "联合国"))
                :aspect state))
        :ARG1 (s10d / 死亡-01
            :ARG1 (s10p / 人 :quant 31)
            :place (s10g / local-region :name (s10n2 / name :op1 "加沙"))
            :mod (s10y / 已经)
            :cause (s10c / or
                :op1 (s10m / 营养 :mod (s10b / 不良))
                :op2 (s10t / 脱水-00 :aspect process))
            :aspect performance)
        :aspect performance)
    :op2 (s10i / identity-91
        :ARG1 (s10q / 人 :quant 27 :mod (s10z / 其中))
        :ARG2 (s10k / 儿童)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / international-organization :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11z / 组织
            :mod (s11h / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11n2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11j / identity-91
                        :ARG2 (s11x / and
                            :op1 (s11k / 厨师 :mod (s11w / 著名))
                            :op2 (s11l / 餐馆老板))
                        :aspect state))
                :aspect performance))
        :aspect state)
    :op2 (s11t / 致力于-01
        :ARG0 s11o
        :ARG1 (s11v / 提供-01
            :ARG0 s11o
            :ARG1 (s11e / 援助-01 :topic (s11f / 食品) :aspect process)
            :ARG2 (s11m / and
                :op1 (s11d / 灾民)
                :op2 (s11r / 难民)
                :ARG1-of (s11y / 影响-01
                    :ARG0 (s11q / or
                        :op1 (s11s / 灾害 :mod (s11u / 自然))
                        :op2 (s11b / 冲突 :mod (s11g / 武装)))
                    :aspect state)
                :place (s11dd / 地 :quant (s11qq / 各) :mod (s11ww / 世界)))
            :aspect habitual)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :part-of (s12m / armed-organization
                :name (s12n / name :op1 "国防军")
                :possessor-of (s12i2 / country :name (s12n2 / name :op1 "以色列"))))
        :ARG1 (s12c / 汽车
            :possessor (s12o / international-organization :name (s12n3 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12z / 曾)
        :temporal (s12t / temporal-quantity
            :quant 2
            :unit (s12u / 天)
            :mod (s12b / 前 :op1 (s12v / 事发-01 :ARG0 (s12x / implicit-argument) :aspect performance)))
        :aspect performance)
    :op2 (s12r / 投诉-01
        :ARG0 s12o
        :ARG2 (s12i / country :name (s12n4 / name :op1 "以色列"))
        :temporal (s12l / 立刻)
        :aspect performance)
    :op3 (s12q / 要求-02
        :ARG0 s12o
        :ARG1 s12i
        :ARG2 (s12e / 保障-01
            :ARG0 s12i
            :ARG1 (s12f / 安全
                :possessor (s12p / 人员 :mod (s12h / 人道) :ARG0-of (s12w / 工作-01 :aspect activity)))
            :aspect habitual)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13d / 卸下-01
    :ARG0 (s13o / international-organization :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13y / 约 :op1 100)
        :unit (s13u / 公吨)
        :purpose (s13j / 救援-01 :mod (s13h / 人道主义) :aspect process))
    :source (s13c / 货船
        :place (s13p / 港口
            :part (s13b / 北部
                :part (s13g / local-region :name (s13n2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13t / temporal-quantity
        :quant 1
        :unit (s13x / 小时)
        :mod (s13q / 前 :op1 (s13r / 发生-01 :ARG1 (s13e / 空袭-01 :aspect performance) :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14g / 组织 :mod (s14m / 该))
        :ARG0-of (s14y / 运送-01 :ARG1 (s14w / 物资 :mod (s14j / 救援)) :aspect process))
    :ARG1 (s14c / 仓库
        :ARG0-of (s14l / 位于-01 :ARG1 (s14d / city :name (s14n / name :op1 "代尔拜莱赫")) :aspect state)
        :ARG0-of (s14s / 存放-01 :ARG1 (s14f / 粮食 :mod (s14k / 救援)) :aspect state))
    :manner (s14e / 护送-01
        :ARG0 (s14v / 车队
            :quant 1
            :unit (s14u2 / 个)
            :ARG0-of (s14z / 组成-01
                :ARG1 (s14a / 汽车 :quant 3 :unit (s14u3 / 辆))
                :aspect state))
        :ARG1 s14h
        :aspect process)
    :temporal (s14t / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15h / 命中-01
        :ARG0 (s15m / 导弹
            :mod (s15z / 制导)
            :mod (s15j / 精确)
            :mod (s15x / 小型)
            :possessor (s15w / 无人机
                :possessor (s15r / 军队 :possessor-of (s15i / country :name (s15n / name :op1 "以色列")))))
        :ARG1 (s15a / 汽车 :ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆)))
        :mod (s15f / 首先)
        :temporal (s15t / 后
            :op1 (s15d / and
                :op1 (s15e / 卸下-01 :ARG0 (s15v / 车队) :ARG1 (s15g / 粮食) :aspect performance)
                :op2 (s15l / 离开-01 :ARG0 s15v :ARG1 (s15k / 仓库) :aspect performance)))
        :aspect performance)
    :op2 (s15y / and
        :op1 (s15mv / 移动-01
            :ARG0 (s15p / 人员 :ARG0-of (s15s / 存活-01 :aspect performance))
            :ARG1 (s15q / 车 :ord (s15o2 / ordinal-entity :value 2 :unit (s15u2 / 辆)))
            :aspect performance)
        :op2 (s15tz / 逃跑-01 :ARG0 s15p :aspect performance)
        :op3 (s15hj / 呼救-01
            :ARG0 s15p
            :ARG1 (s15sj / 上级)
            :instrument (s15wx / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / 命中-01
        :ARG0 (s16m / 导弹)
        :ARG1 (s16c / 车 :ord (s16o / ordinal-entity :value 2 :unit (s16u / 辆)))
        :mod (s16y / 也)
        :temporal (s16t / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16d / temporal-quantity :quant (s16q / 数十) :unit (s16w / 秒钟))
                :aspect process))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16p / 位置
            :place-of (s16j / 击毁-01
                :ARG1 (s16z / 汽车 :ord (s16o2 / ordinal-entity :value 1 :unit (s16u2 / 辆)))
                :aspect performance))
        :ARG2 (s16k / distance-quantity :quant (s16r / 约 :op1 900) :unit (s16v / 米))
        :mod (s16f / 仅)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17m / 移动-01
        :ARG0 (s17s / 幸存者)
        :ARG1 (s17c / 汽车 :ord (s17o / ordinal-entity :value 3 :unit (s17u / 辆)))
        :purpose (s17k / 继续-01
            :ARG1 (s17e / 逃命-01 :ARG0 s17s :aspect process)
            :aspect performance)
        :aspect performance)
    :ARG2 (s17z / consecutive
        :op1 (s17r / 袭击-01
            :instrument (s17w / 无人机)
            :ord (s17o2 / ordinal-entity :value 3 :unit (s17u2 / 次))
            :temporal (s17t / 后
                :op1 (s17l / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17p / 地点
                        :place-of (s17q / 袭击-01
                            :ARG1 (s17c2 / 车 :ord (s17o3 / ordinal-entity :value 2 :unit (s17u3 / 辆)))
                            :aspect performance))
                    :extent (s17d / distance-quantity :quant (s17y / 约 :op1 1.6) :unit (s17g / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17x / 身亡-01
            :ARG0 (s17h / 工作者
                :quant 7
                :unit (s17u4 / 名)
                :mod (s17j / 人道)
                :part-of (s17v / 车队))
            :mod (s17f / 全员)
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18z / 整个)
            :topic (s18e / 逃离-01 :ARG1 (s18q / 追杀-01 :aspect process) :aspect process))
        :ARG1 (s18k / distance-quantity :quant 2.43 :unit (s18u / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18c / 车 :mod (s18m / 几乎) :mod (s18n / 每) :quant 1 :unit (s18u2 / 辆))
        :manner (s18j / 精确)
        :mod (s18y / 都)
        :temporal (s18t / 过程)
        :aspect performance)
    :op3 (s18i / 命中-01
        :ARG1 (s18c2 / 车
            :ord (s18o / ordinal-entity :value 2 :unit (s18u3 / 辆))
            :mod (s18w / 其中))
        :mod (s18g / 更)
        :manner (s18x / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19d / 得到-01
            :ARG0 (s19p / person :refer-person 3rd :refer-number plural)
            :ARG1 (s19i / 情报
                :ARG0-of (s19c / 称-02
                    :ARG1 (s19e / 发现-01
                        :ARG1 (s19g / 人员
                            :quant 1
                            :unit (s19u / 名)
                            :mod (s19m / 武装)
                            :ARG0-of (s19h / 持有-01 :ARG1 (s19q / 枪械) :aspect state)
                            :ARG0-of (s19x / 混入-01
                                :ARG1 (s19y / 中 :op1 (s19t2 / 货车 :mod (s19z / 该)))
                                :aspect state))
                        :temporal (s19t / 当时)
                        :aspect performance)
                    :aspect state))
            :ARG1-of (s19s / have-source-91
                :ARG2 (s19j / 军队 :possessor-of (s19k / country :name (s19n / name :op1 "以色列"))))
            :aspect performance)
        :op2 (s19o / contrast-91
            :op1 (s19w / 停留-01
                :ARG0 (s19r / and :op1 s19g :op2 s19t2)
                :ARG1 (s19v / 中 :op1 (s19c2 / 仓库))
                :aspect state)
            :op2 (s19l / 离开-01
                :ARG0 (s19v2 / 车队
                    :possessor (s19f / international-organization :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19c2
                :manner (s19ro / 路线
                    :ARG1-of (s19pp / 批准-01 :ARG0 (s19jj / 军队 :possessor-of (s19kk / country :name (s19n3 / name :op1 "以色列"))) :aspect performance)
                    :mod (s19ss / 事先))
                :aspect performance)))
    :ARG2 (s19xx / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19qq / 确保-01
                    :ARG1 (s19aq / 安全
                        :topic (s19rr / 路线 :mod (s19cc / 行驶) :possessor v19)))
                :aspect state))
        :ARG1 (s19ml / 命令 :topic (s19gg / 攻击-01 :aspect performance))
        :ARG2 (s19yy / 操作员 :mod (s19tt / 无人机))
        :purpose (s19zz / 确保-01
            :ARG1 (s19ee / 安全 :topic (s19ff / 路线 :mod (s19hh / 交通)))
            :aspect state)
        :mod (s19vv / 还是)
        :aspect performance))

Replace `v19` in the graph above with `s19v2`. This is the corrected sentence 19.

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19d / 得到-01
            :ARG0 (s19p / person :refer-person 3rd :refer-number plural)
            :ARG1 (s19i / 情报
                :ARG0-of (s19c / 称-02
                    :ARG1 (s19e / 发现-01
                        :ARG1 (s19g / 人员
                            :quant 1
                            :unit (s19u / 名)
                            :mod (s19m / 武装)
                            :ARG0-of (s19h / 持有-01 :ARG1 (s19q / 枪械) :aspect state)
                            :ARG0-of (s19x / 混入-01
                                :ARG1 (s19y / 中 :op1 (s19t2 / 货车 :mod (s19z / 该)))
                                :aspect state))
                        :temporal (s19t / 当时)
                        :aspect performance)
                    :aspect state))
            :ARG1-of (s19s / have-source-91
                :ARG2 (s19j / 军队 :possessor-of (s19k / country :name (s19n / name :op1 "以色列"))))
            :aspect performance)
        :op2 (s19o / contrast-91
            :op1 (s19w / 停留-01
                :ARG0 (s19r / and :op1 s19g :op2 s19t2)
                :ARG1 (s19v / 中 :op1 (s19c2 / 仓库))
                :aspect state)
            :op2 (s19l / 离开-01
                :ARG0 (s19v2 / 车队
                    :possessor (s19f / international-organization :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19c2
                :manner (s19ro / 路线
                    :ARG1-of (s19pp / 批准-01 :ARG0 (s19jj / 军队 :possessor-of (s19kk / country :name (s19n3 / name :op1 "以色列"))) :aspect performance)
                    :mod (s19ss / 事先))
                :aspect performance)))
    :ARG2 (s19xx / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19qq / 确保-01
                    :ARG1 (s19aq / 安全
                        :topic (s19rr / 路线 :mod (s19cc / 行驶) :possessor s19v2)))
                :aspect state))
        :ARG1 (s19ml / 命令 :topic (s19gg / 攻击-01 :aspect performance))
        :ARG2 (s19yy / 操作员 :mod (s19tt / 无人机))
        :purpose (s19zz / 确保-01
            :ARG1 (s19ee / 安全 :topic (s19ff / 路线 :mod (s19hh / 交通)))
            :aspect state)
        :mod (s19vv / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / international-organization :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20f / 发动-01
        :ARG0 (s20j / 军队 :possessor-of (s20i / country :name (s20n2 / name :op1 "以色列")))
        :ARG1 (s20r / 袭击-01
            :ARG1 (s20v / 车队)
            :place (s20d / 地带
                :mod (s20q / 去冲突)
                :ARG1-of (s20k / 控制-01 :ARG0 (s20p / person :refer-person 3rd :refer-number plural) :aspect state))
            :aspect performance)
        :concession (s20y / 印有-01
            :ARG0 (s20b / 标志 :possessor (s20t / 团体 :mod (s20m / 该)))
            :ARG1 (s20c / and
                :op1 (s20e / 车顶 :part-of (s20a / 汽车 :part-of s20v))
                :op2 (s20g / 侧面 :part-of s20a))
            :manner (s20h / 清楚)
            :aspect state)
        :mod (s20w / 还是)
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21n / name :op1 "啤令猫")
            :ARG1-of (s21j / identity-91
                :ARG2 (s21z / 组织 :mod (s21m / 调查) :mod (s21q / 报导))
                :aspect state))
        :ARG1 (s21y / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21h / 具有-01
            :ARG0 (s21e / 空袭-01 :mod (s21t / 这次) :aspect performance)
            :ARG1 (s21c / 特征 :possessor (s21d / 空袭-01 :mod (s21u / 精准) :possessor (s21i / country :name (s21n2 / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (s21i1 / identity-91
        :ARG1 (s21k / 坐标 :mod (s21l / 全球定位) :possessor (s21e1 / 空袭-01 :ord (s21o1 / ordinal-entity :value 1 :unit (s21u1 / 次)) :aspect performance))
        :ARG2 (s21g / and
            :op1 (s21w / 北纬 :quant 31.4118 :unit (s21x / °))
            :op2 (s21v / 东经 :quant 34.3231 :unit (s21x2 / °)))
        :aspect state)
    :op4 (s21i2 / identity-91
        :ARG1 (s21k2 / 坐标 :possessor (s21e2 / 空袭-01 :ord (s21o2 / ordinal-entity :value 2 :unit (s21u2 / 次)) :aspect performance))
        :ARG2 (s21g2 / and
            :op1 (s21w2 / 北纬 :quant 31.4168 :unit (s21x3 / °))
            :op2 (s21v2 / 东经 :quant 34.3290 :unit (s21x4 / °)))
        :aspect state)
    :op5 (s21i3 / identity-91
        :ARG1 (s21k3 / 坐标 :possessor (s21e3 / 空袭-01 :ord (s21o3 / ordinal-entity :value 3 :unit (s21u3 / 次)) :aspect performance))
        :ARG2 (s21g3 / and
            :op1 (s21w3 / 北纬 :quant 31.4005 :unit (s21x5 / °))
            :op2 (s21v3 / 东经 :quant 34.3115 :unit (s21x6 / °)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-01
        :ARG0 (s22p / 位置
            :place-of (s22f / 发生-01
                :ARG1 (s22e / 空袭-01 :ord (s22o / ordinal-entity :value 2 :unit (s22u / 次)) :aspect performance)
                :aspect performance))
        :ARG1 (s22d / distance-quantity :quant 800 :unit (s22m / 米))
        :source (s22e1 / 空袭-01 :ord (s22o1 / ordinal-entity :value 1 :unit (s22u1 / 次)) :aspect performance)
        :aspect state)
    :op2 (s22y / 隔-01
        :ARG0 (s22e3 / 空袭-01 :ord (s22o3 / ordinal-entity :value 3 :unit (s22u3 / 次)) :aspect performance)
        :ARG1 (s22d2 / distance-quantity :quant 1.6 :unit (s22k / 公里))
        :source (s22p2 / 位置 :possessor (s22e2 / 空袭-01 :ord (s22o2 / ordinal-entity :value 2 :unit (s22u2 / 次)) :aspect performance))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23g / 获-01
        :ARG0 (s23r / 道路
            :place-of (s23s / 遇袭-00 :mod (s23t / 头) :quant 2 :unit (s23u / 次) :aspect performance))
        :ARG1 (s23z / 指定-01
            :ARG0 (s23i / country :name (s23n / name :op1 "以色列"))
            :ARG1 s23r
            :ARG2 (s23d / 道路
                :mod (s23k / 可用)
                :purpose (s23e / 援助-01 :mod (s23h / 人道主义) :aspect process))
            :aspect performance)
        :aspect performance)
    :op2 (s23l / have-location-91
        :ARG1 (s23p / 地点
            :place-of (s23s2 / 遇袭-00 :ord (s23o / ordinal-entity :value 3 :unit (s23u2 / 次)) :aspect performance))
        :ARG2 (s23b / 旁边 :op1 (s23c / 公路 :mod (s23m / 这条)))
        :mod (s23y / 则)
        :aspect state)
    :ARG1-of (s23h2 / have-source-91
        :ARG2 (s23q / international-organization
            :name (s23n2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (s23j / identity-91 :ARG2 (s23q2 / organization :name (s23n3 / name :op1 "OCHA")) :aspect state))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24o / organization :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24h / 人道)
            :part-of (s24f / international-organization :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24c / 穿着-01 :ARG1 (s24z / 装备 :mod (s24y / 保护)) :aspect state))
        :ARG2 (s24k / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24d / city :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (s24q / 抢救-01 :ARG1 s24w :aspect process)
        :aspect performance)
    :ARG2 (s24x / 不治身亡-01
        :ARG0 s24w
        :mod (s24v / 全员)
        :temporal (s24t / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25z / 遗体)
    :ARG2 (s25h / 医院
        :part (s25b / 南部
            :part (s25g / local-region :name (s25n / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :op1 (s26y / 运-02
        :ARG1 (s26z / 遗体
            :possessor (s26p / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26w / 外籍)
                :ARG0-of (s26k / 工作-01 :aspect activity)))
        :ARG2 (s26o / 原居国)
        :path (s26e / country :name (s26n / name :op1 "埃及"))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (s26g / 葬-00
        :ARG1 (s26q / 雇员 :mod (s26r / country :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26l / local-region :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / identity-91
        :ARG1 (s27p / 人
            :quant 1
            :ARG1-of (s27h / include-91 :ARG2 (s27z / 者 :ARG0-of (s27y / 遇难-01 :aspect performance))))
        :ARG2 (s27r / 人
            :mod (s27n / nationality :name (s27n1 / name :op1 "巴勒斯坦"))
            :ARG0-of (s27j / 居住-01
                :mod (s27o / 原)
                :place (s27c / city
                    :name (s27n2 / name :op1 "拉法")
                    :part-of (s27b / 南部 :part-of (s27g / local-region :name (s27n3 / name :op1 "加沙"))))
                :aspect state))
        :aspect state)
    :op2 (s27k / 来自-01
        :ARG0 (s27p2 / 人 :quant 1)
        :ARG1 (s27d / country :name (s27n4 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27l / 来自-01
        :ARG0 (s27p3 / 人 :quant 1)
        :ARG1 (s27e / country :name (s27n5 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27m / 具有-01
        :ARG0 (s27p4 / 人 :quant 1)
        :ARG1 (s27t / 国籍
            :mod (s27w / 双重)
            :ARG1-of (s27q / identity-91
                :ARG2 (s27f / and
                    :op1 (s27v / nationality :name (s27n6 / name :op1 "美国"))
                    :op2 (s27u / nationality :name (s27n7 / name :op1 "加拿大")))
                :aspect state))
        :aspect state)
    :op5 (s27x / 来自-01
        :ARG0 (s27p5 / 人 :quant 3 :mod (s27ll / 另外))
        :ARG1 (s27uk / country :name (s27n8 / name :op1 "英国"))
        :aspect state)
    :op6 (s27s / 服役-01
        :ARG0 (s27gz / 工作者
            :quant 2
            :unit (s27un / 名)
            :mod (s27rd / 人道)
            :mod (s27gb / nationality :name (s27n9 / name :op1 "英国"))
            :ARG0-of (s27yy / 遇难-01 :aspect performance)
            :mod (s27qq / 其中))
        :place (s27mm / military :name (s27n10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27zz / 曾)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28q / 要求-02
        :ARG0 (s28f / 家属
            :possessor (s28w / 工作者 :mod (s28h / 人道) :mod (s28n / nationality :name (s28n1 / name :op1 "澳大利亚"))))
        :ARG2 (s28d / 调查-01
            :ARG1 (s28e / 事件
                :ARG0-of (s28t / truth-value
                    :polarity-of (s28s / 涉及-01
                        :ARG0 s28e
                        :ARG1 (s28z / 罪行 :mod (s28g / 战争))
                        :aspect state)))
            :aspect process)
        :aspect performance)
    :op2 (s28r / 拒绝-01
        :ARG0 (s28f2 / 家属
            :possessor (s28w2 / 工作者 :mod (s28h2 / 人道) :mod (s28n2 / nationality :name (s28n3 / name :op1 "美加"))))
        :ARG1 (s28j / 接受-01
            :ARG0 s28f2
            :ARG1 (s28y / 道歉-01
                :ARG0 (s28i / country :name (s28n4 / name :op1 "以色列"))
                :aspect performance)
            :aspect performance)
        :mod (s28m / 则)
        :aspect performance)
    :op3 (s28u / 要求-02
        :ARG0 (s28p / person :refer-person 3rd :refer-number plural)
        :ARG2 (s28k / 展开-01
            :ARG1 (s28l / 调查-01 :mod (s28o / 独立) :aspect process)
            :aspect performance)
        :aspect performance)
    :op4 (s28v / 要求-02
        :ARG0 s28p
        :ARG1 (s28c / country :name (s28n5 / name :op1 "美国"))
        :ARG2 (s28x / 停止-01
            :ARG0 s28c
            :ARG1 (s28b / 提供-01
                :ARG0 s28c
                :ARG1 (s28ww / 武器)
                :ARG2 (s28ii / country :name (s28n6 / name :op1 "以色列"))
                :aspect habitual)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29o / international-organization :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29x / 协调-01
            :ARG0 s29o
            :ARG1 (s29s / 供应-01
                :ARG1 (s29f / 粮食 :quant 340 :unit (s29u / 公吨))
                :ARG2 (s29m / 平民 :possessor (s29g / local-region :name (s29n2 / name :op1 "加沙")))
                :aspect process)
            :aspect process)
        :mod (s29y / 原本)
        :aspect state)
    :ARG2 (s29a / and
        :op1 (s29z / 折返-01
            :ARG0 (s29c / 船队
                :ord (s29o2 / ordinal-entity :value 2 :unit (s29u2 / 队))
                :ARG0-of (s29q / 前往-01
                    :ARG1 s29g
                    :purpose (s29r / 运送-01 :ARG1 (s29j / 粮食 :mod (s29k / 救援)) :aspect process)
                    :aspect performance))
            :ARG1 (s29e / country :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29d / date-entity :month 4 :day 3)
            :temporal (s29t / 后
                :op1 (s29w / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29v / 暂停-01
                        :ARG0 s29o
                        :ARG1 (s29h / 行动-01 :mod (s29i / 人道主义) :place (s29g2 / local-region :name (s29n4 / name :op1 "加沙")) :aspect process)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29l / identity-91
            :ARG1 (s29ff / 粮食
                :quant (s29yy / 约 :op1 240)
                :unit (s29uu / 公吨)
                :ARG1-of (s29yz / 运载-01 :ARG0 (s29cc / 船队 :mod (s29mm / 该)) :aspect process))
            :ARG2 (s29pc / 批 :ord (s29oo / ordinal-entity :value 2) :part-of (s29fz / 粮 :mod (s29yj / 援助)))
            :aspect state)
        :op3 (s29l2 / identity-91
            :ARG1 (s29pb / 批次 :ord (s29o3 / ordinal-entity :value 1) :quant 100 :unit (s29u3 / 公吨))
            :ARG2 (s29pd / 批
                :mod (s29na / 那)
                :ARG1-of (s29xz / 卸下-01
                    :temporal (s29tq / 前 :op1 (s29sk / 空袭-01 :mod (s29bc / 本次) :aspect performance))
                    :path (s29hb / 港口
                        :part (s29bb / 北部 :part (s29gn / local-region :name (s29n5 / name :op1 "加沙"))))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s1d)
               (s1d :overlap s1e)
               (s1e :overlap s1y)
               (s1e :overlap s1p)
               (s1e :overlap s1t)
               (document-creation-time :before s2d)
               (s2d :overlap s2a)
               (document-creation-time :before s3a)
               (s3a :overlap s3p)
               (s3a :before s3f)
               (s3a :after s3z)
               (s3z :after s3l2)
               (document-creation-time :before s4a)
               (s4a :after s4d)
               (document-creation-time :before s4k)
               (document-creation-time :before s5a)
               (s5d :overlap s5a)
               (s5a :after s5y)
               (s5y :overlap s5w)
               (s5y :after s5b)
               (document-creation-time :overlap s6m)
               (s6m :overlap s6b)
               (document-creation-time :before s7d)
               (s7dd :overlap s7d)
               (s7d :overlap s7a)
               (document-creation-time :before s8p)
               (s8p :overlap s8q)
               (s8p :after s8v)
               (document-creation-time :before s9w)
               (s9w :overlap s9e)
               (document-creation-time :before s10r)
               (s10r :after s10d)
               (document-creation-time :overlap s11i)
               (document-creation-time :before s11c)
               (document-creation-time :overlap s11t)
               (document-creation-time :before s12k)
               (s12k :after s12r)
               (s12r :after s12q)
               (document-creation-time :before s13d)
               (s13r :before s13d)
               (document-creation-time :before s14q)
               (s14q :overlap s14e)
               (document-creation-time :before s15h)
               (s15h :after s15mv)
               (s15mv :overlap s15tz)
               (document-creation-time :before s16h)
               (s16h :after s16x)
               (document-creation-time :before s17m)
               (s17m :after s17r)
               (s17r :after s17x)
               (document-creation-time :before s18h)
               (s18h :overlap s18i)
               (document-creation-time :before s19d)
               (s19d :overlap s19e)
               (s19d :after s19xx)
               (document-creation-time :before s20z)
               (s20z :overlap s20f)
               (document-creation-time :before s21f)
               (s21f :after s21b)
               (document-creation-time :before s22f)
               (document-creation-time :before s23g)
               (document-creation-time :before s24m)
               (s24m :after s24x)
               (document-creation-time :before s25y)
               (document-creation-time :before s26d)
               (s26d :overlap s26y)
               (s26y :overlap s26g)
               (document-creation-time :before s27s)
               (document-creation-time :before s28q)
               (s28q :overlap s28r)
               (document-creation-time :before s29p)
               (s29d :overlap s29z)
               (s29z :after s29w))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1y)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s1a)
            (author :full-affirmative s2c)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3a)
            (author :full-affirmative s3p)
            (author :full-affirmative s3x)
            (author :full-affirmative s3y)
            (author :full-affirmative s3f)
            (author :full-affirmative s3z)
            (author :full-negative s3i)
            (author :full-affirmative s3m)
            (author :full-affirmative s3v)
            (author :full-affirmative s3l2)
            (author :full-affirmative s3z2)
            (author :full-affirmative s3e2)
            (author :full-affirmative s4a)
            (author :full-affirmative s4d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4j)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4y)
            (author :full-affirmative s4m)
            (author :full-affirmative s5a)
            (author :full-affirmative s5y)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d)
            (author :full-affirmative s7w)
            (author :full-affirmative s7a)
            (author :full-affirmative s7e)
            (author :full-affirmative s7x)
            (author :full-affirmative s7j)
            (author :full-affirmative s7r)
            (author :full-affirmative s8p)
            (author :full-affirmative s8r)
            (author :full-affirmative s8s)
            (author :full-affirmative s8f)
            (author :full-affirmative s8c)
            (author :full-affirmative s8v)
            (author :full-affirmative s8q)
            (author :full-affirmative s8k)
            (author :full-affirmative s8u2)
            (author :neutral-affirmative s8w)
            (author :full-negative s8zu)
            (author :full-affirmative s8u3)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8jj)
            (author :full-affirmative s9w)
            (author :full-negative s9m)
            (author :full-affirmative s9e)
            (author :full-affirmative s9c)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s10t)
            (author :full-affirmative s10i)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11t)
            (author :full-affirmative s11v)
            (author :full-affirmative s11e)
            (author :full-affirmative s11y)
            (author :full-affirmative s11j)
            (author :full-affirmative s12k)
            (author :full-affirmative s12v)
            (author :full-affirmative s12r)
            (author :full-affirmative s12q)
            (author :full-affirmative s12e)
            (author :full-affirmative s13d)
            (author :full-affirmative s13j)
            (author :full-affirmative s13r)
            (author :full-affirmative s13e)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14l)
            (author :full-affirmative s14s)
            (author :full-affirmative s14e)
            (author :full-affirmative s14z)
            (author :full-affirmative s15h)
            (author :full-affirmative s15e)
            (author :full-affirmative s15l)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15s)
            (author :full-affirmative s15tz)
            (author :full-affirmative s15hj)
            (author :full-affirmative s16h)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16j)
            (author :full-affirmative s17m)
            (author :full-affirmative s17k)
            (author :full-affirmative s17e)
            (author :full-affirmative s17r)
            (author :full-affirmative s17l)
            (author :full-affirmative s17q)
            (author :full-affirmative s17x)
            (author :full-affirmative s18l)
            (author :full-affirmative s18e)
            (author :full-affirmative s18q)
            (author :full-affirmative s18h)
            (author :full-affirmative s18i)
            (author :full-affirmative s19j)
            (s19j :full-affirmative s19d)
            (s19j :full-affirmative s19c)
            (s19j :partial-affirmative s19e)
            (s19j :partial-affirmative s19h)
            (s19j :partial-affirmative s19x)
            (s19j :partial-affirmative s19w)
            (author :full-affirmative s19l)
            (author :full-affirmative s19pp)
            (author :full-affirmative s19xx)
            (author :full-affirmative s19fz)
            (author :full-affirmative s19qq)
            (author :full-affirmative s19gg)
            (author :full-affirmative s19zz)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s20r)
            (author :full-affirmative s20k)
            (author :full-affirmative s20y)
            (author :full-affirmative s21f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21h)
            (author :full-affirmative s21e)
            (author :full-affirmative s21d)
            (author :full-affirmative s21j)
            (author :full-affirmative s21i1)
            (author :full-affirmative s21e1)
            (author :full-affirmative s21i2)
            (author :full-affirmative s21e2)
            (author :full-affirmative s21i3)
            (author :full-affirmative s21e3)
            (author :full-affirmative s22x)
            (author :full-affirmative s22f)
            (author :full-affirmative s22e)
            (author :full-affirmative s22e1)
            (author :full-affirmative s22y)
            (author :full-affirmative s22e3)
            (author :full-affirmative s22e2)
            (author :full-affirmative s23g)
            (author :full-affirmative s23s)
            (author :full-affirmative s23z)
            (author :full-affirmative s23e)
            (author :full-affirmative s23l)
            (author :full-affirmative s23s2)
            (author :full-affirmative s24m)
            (author :full-affirmative s24c)
            (author :full-affirmative s24q)
            (author :full-affirmative s24x)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26k)
            (author :full-affirmative s26g)
            (author :full-affirmative s27i)
            (author :full-affirmative s27y)
            (author :full-affirmative s27j)
            (author :full-affirmative s27k)
            (author :full-affirmative s27l)
            (author :full-affirmative s27m)
            (author :full-affirmative s27q)
            (author :full-affirmative s27x)
            (author :full-affirmative s27s)
            (author :full-affirmative s27yy)
            (author :full-affirmative s28q)
            (author :full-affirmative s28d)
            (author :full-affirmative s28s)
            (author :full-affirmative s28r)
            (author :full-affirmative s28j)
            (author :full-affirmative s28y)
            (author :full-affirmative s28u)
            (author :full-affirmative s28k)
            (author :full-affirmative s28l)
            (author :full-affirmative s28v)
            (author :full-affirmative s28x)
            (author :full-affirmative s28b)
            (author :full-affirmative s29p)
            (author :full-affirmative s29x)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29q)
            (author :full-affirmative s29r)
            (author :full-affirmative s29w)
            (author :full-affirmative s29v)
            (author :full-affirmative s29h)
            (author :full-affirmative s29l)
            (author :full-affirmative s29yz)
            (author :full-affirmative s29l2)
            (author :full-affirmative s29xz)
            (author :full-affirmative s29sk))
    :coref ((s1v :same-entity s2v)
            (s2v :same-entity s4v)
            (s4v :same-entity s15v)
            (s15v :same-entity s17v)
            (s17v :same-entity s19v2)
            (s19v2 :same-entity s20v)
            (s1e :same-event s2a)
            (s2a :same-event s3e)
            (s3e :same-event s4e)
            (s4e :same-event s13e)
            (s13e :same-event s21e)
            (s21e :same-event s29sk)
            (s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14g)
            (s14g :same-entity s19f)
            (s19f :same-entity s20o)
            (s20o :same-entity s24f)
            (s24f :same-entity s29o)
            (s2w :same-entity s17h)
            (s17h :same-entity s24w)
            (s1g :same-entity s3g)
            (s3g :same-entity s6g)
            (s6g :same-entity s7g)
            (s7g :same-entity s8g)
            (s8g :same-entity s9g)
            (s9g :same-entity s10g)
            (s10g :same-entity s13g)
            (s13g :same-entity s25g)
            (s25g :same-entity s26l)
            (s26l :same-entity s29g)
            (s1k :same-entity s4i)
            (s4i :same-entity s5i)
            (s5i :same-entity s6i)
            (s6i :same-entity s8i)
            (s8i :same-entity s12i)
            (s12i :same-entity s23i)
            (s23i :same-entity s28i)
            (s1m :same-entity s12m)
            (s3a :same-event s29w)
            (s3p :same-event s29v)
            (s8c :same-event s9c)
            (s8v :same-event s12v)
            (s13f :same-entity s29pd)
            (s24w :same-entity s26p)
            (s28w :subset-of s24w)
            (s28w2 :subset-of s24w))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 案
        :ARG1-of (s1y / 遇袭-00
            :ARG0 (s1c / 车队
                :possessor (s1o / international-organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :place (s1g / local-region
                :name (s1n2 / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1k / 空袭-01
        :ARG0 (s1m / armed-organization
            :name (s1n3 / name :op1 "国防军")
            :possessor-of (s1u / country
                :name (s1n4 / name :op1 "以色列")))
        :ARG1 s1c
        :quant 3
        :unit (s1q / 次)
        :instrument (s1w / 无人机)
        :manner (s1l / 连续)
        :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1v / 晚))
        :temporal (s1t / 当时
            :ARG1-of (s1p / 提供-01
                :ARG0 s1c
                :ARG1 (s1y2 / 援助-01
                    :ARG1 (s1f / 粮食 :mod (s1r / 人道)))
                :place (s1z / 城市
                    :name (s1n5 / name :op1 "代尔拜莱赫")
                    :part-of (s1b / 中部 :part-of (s1g2 / local-region :name (s1n6 / name :op1 "加沙" :op2 "地带"))))
                :aspect process))
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2s / 身亡-01
        :ARG0 (s2r / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2m / 人道)
            :possessor (s2c / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :mod (s2z / 这场)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3h / 行动-01
                :mod (s3m / 人道)
                :ARG1 (s3y / 援助-01)
                :place (s3g / local-region :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3t / 后
            :op1 (s3e / 事件 :ARG1-of (s3f / 发生-01 :aspect performance)))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3o
        :ARG1 (s3r / 饶恕-01
            :polarity -
            :ARG1 (s3b / 行为
                :topic (s3d / and
                    :op1 (s3w / 作为-01
                        :ARG0 (s3i / implicit-argument)
                        :ARG1 (s3l / 粮食)
                        :ARG2 (s3k / 武器 :mod (s3q / 战争))
                        :aspect state)
                    :op2 (s3v / 袭击-01
                        :ARG1 (s3j / 援助者 :mod (s3m2 / 人道))
                        :aspect performance)))
            :aspect state)
        :aspect performance)
    :op3 (s3c / and
        :op1 (s3s / 表示-01
            :ARG0 (s3e2 / 领袖 :mod (s3g2 / 各国 :place (s3w2 / 世界)))
            :ARG1 (s3j2 / 震惊-01 :ARG0 s3e2 :aspect state)
            :aspect performance)
        :op2 (s3q2 / 谴责-01
            :ARG0 s3e2
            :ARG1 (s3k2 / 空袭-01 :mod (s3u / 事件) :aspect performance)
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 (s4f / 以方)
        :ARG1 (s4k / 空袭-01
            :mod (s4z / 这次)
            :ARG1-of (s4y / identity-91
                :ARG2 (s4e / 意外
                    :mod (s4x / 不幸)
                    :ARG1-of (s4g / 导致-01
                        :ARG0 (s4h / 以为-01
                            :ARG0 s4f
                            :mod (s4w / 误)
                            :ARG1 (s4m / 混入-01
                                :ARG1 (s4o / 成员
                                    :mod (s4p / 武装)
                                    :ARG1-of (s4q / have-org-role-92
                                        :ARG2 (s4t / political-organization :name (s4n2 / name :op1 "哈马斯"))))
                                :place (s4u / 中 :op1 (s4v / 车队)))
                            :aspect state))))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / political-organization :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5a / event :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5a2 / and
        :op1 (s5y / 予以-01
            :ARG0 (s5i / country :name (s5n3 / name :op1 "以色列"))
            :ARG1 (s5r / 反击-01 :ARG0 s5i :ARG1 s5f :aspect performance)
            :temporal (s5s / 随即)
            :aspect performance)
        :op3 (s5w / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5b / 爆发-01
        :ARG1 (s5z / war :name (s5n4 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region :name (s6n / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6e / 饥荒 :mod (s6d / 大) :mod (s6r / 人为))
    :temporal (s6t / 后 :op1 (s6h / 此))
    :cause (s6f / 封锁-01
        :ARG0 (s6i / country :name (s6n2 / name :op1 "以色列"))
        :ARG1 s6g
        :example (s6x / 等)
        :aspect performance)
    :mod (s6z / 正)
    :aspect process)

# ::snt 7
# sentence level graph:
(s7s / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7u / 名)
        :ARG0-of (s7w / 工作-01)
        :ARG1-of (s7x / have-org-role-92
            :ARG2 (s7o / international-organization
                :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7j / 简称-01 :ARG2 (s7n2 / name :op1 "UNRWA"))
                :ARG0-of (s7t / 提供-01
                    :ARG1 (s7y / 援助-01 :mod (s7z / 人道主义))
                    :ARG2 (s7c / 平民 :place (s7g / local-region :name (s7n3 / name :op1 "加沙")))
                    :aspect habitual))))
    :place (s7a / 行动-01)
    :temporal (s7d / 至 :op1 (s7e / date-entity :year 2024 :month 4 :day 2))
    :mod (s7h / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8y / 要求-02
    :ARG0 (s8f / 法官
        :ARG3-of (s8r / have-org-role-92
            :ARG2 (s8o / international-organization :name (s8n / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8c / 参与-01
            :ARG1 (s8s / 审理-01
                :ARG1 (s8z / 诉-01
                    :ARG0 (s8a / country :name (s8n2 / name :op1 "南非"))
                    :ARG1 (s8i / country :name (s8n3 / name :op1 "以色列"))
                    :ARG2 (s8g / 犯下-01
                        :ARG0 s8i
                        :ARG1 (s8k / 罪 :mod (s8l / 种族) :mod (s8m / 灭绝))))
                :aspect process)
            :aspect performance))
    :ARG1 s8i
    :ARG2 (s8b / and
        :op1 (s8d / 保证-01
            :ARG0 s8i
            :ARG1 (s8e / 进入-01
                :ARG1 (s8w / 物资 :mod (s8x / 救援))
                :ARG2 (s8h / local-region :name (s8n4 / name :op1 "加沙"))
                :manner (s8q / 受-01 :polarity - :ARG1 (s8j / 阻碍 :quant (s8v / 任何))))
            :mod (s8u / 须-01))
        :op2 (s8p / 保证-01
            :ARG0 s8i
            :ARG1 (s8t / 供应-01
                :ARG1 (s8aa / 水电 :ARG1-of (s8ab / 需要-02) :mod (s8ac / 基本生活))
                :place (s8ad / local-region :name (s8n5 / name :op1 "加沙" :op2 "地带"))))
        :op3 (s8ae / 展开-01
            :ARG0 s8i
            :ARG1 (s8af / 救援-01 :mod (s8ag / 人道主义))))
    :manner (s8ah / 一致)
    :ARG1-of (s8ai / 通过-02
        :ARG0 s8f
        :ARG1 (s8aj / 裁决-01 :mod (s8ak / 临时) :aspect performance)
        :aspect performance)
    :temporal (s8al / 前
        :op1 (s8am / temporal-quantity :quant 3 :unit (s8an / 天) :mod (s8ao / 事发-01 :ARG0 (s8ap / implicit-argument))))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9r / 裁决-01 :mod (s9l / 临时))
    :ARG1 (s9b / and-but
        :op1 (s9c / 面临-01
            :polarity -
            :ARG0 (s9g / local-region :name (s9n / name :op1 "加沙"))
            :ARG1 (s9d / 危机 :topic (s9e / 饥荒 :mod (s9f / 大)))
            :aspect process)
        :op2 (s9h / 发生-01
            :ARG1 (s9i / 饥荒 :mod (s9j / 大))
            :place s9g
            :aspect process))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10o / 观察员
        :ARG3-of (s10r / have-org-role-92
            :ARG2 (s10u / international-organization :name (s10n / name :op1 "联合国"))))
    :ARG1 (s10s / 死亡-01
        :ARG0 (s10p / 人
            :quant 31
            :ARG1-of (s10i / include-91 :ARG2 (s10z / 人 :place (s10g / local-region :name (s10n2 / name :op1 "加沙")))))
        :cause (s10d / or
            :op1 (s10y / 营养不良)
            :op2 (s10t / 脱水))
        :mod (s10h / 已经)
        :aspect performance)
    :ARG1 (s10c / identity-91
        :ARG1 (s10q / 人 :quant 27 :mod (s10w / 其中))
        :ARG2 (s10k / 儿童)
        :aspect state)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / international-organization :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11z / 组织
            :mod (s11m / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11n2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11j / identity-91 :ARG2 (s11k / and :op1 (s11l / 厨师 :mod (s11q / 著名)) :op2 (s11r / 老板 :mod (s11s / 餐馆)))))
                :aspect performance))
        :aspect state)
    :op2 (s11t / 致力于-01
        :ARG0 s11o
        :ARG1 (s11u / 提供-01
            :ARG0 s11o
            :ARG1 (s11v / 援助-01 :mod (s11w / 食品))
            :ARG2 (s11x / and
                :op1 (s11y / 灾民)
                :op2 (s11b / 难民))
            :place (s11d / 各地 :part-of (s11e / 世界))
            :cause (s11f / 影响-01
                :ARG0 (s11g / or :op1 (s11h / 灾害 :mod (s11aa / 自然)) :op2 (s11ab / 冲突 :mod (s11ac / 武装)))
                :ARG1 s11x))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手 :possessor (s12m / armed-organization :name (s12n / name :op1 "国防军") :possessor-of (s12i / country :name (s12n2 / name :op1 "以色列"))))
        :ARG1 (s12c / 汽车 :possessor (s12o / international-organization :name (s12n3 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12z / 曾)
        :temporal (s12t / 前 :op1 (s12q / temporal-quantity :quant 2 :unit (s12u / 天) :mod (s12e / 事发-01 :ARG0 (s12x / implicit-argument))))
        :aspect performance)
    :op2 (s12v / and
        :op1 (s12w / 投诉-01
            :ARG0 s12o
            :ARG1 s12i
            :temporal (s12l / 立刻)
            :aspect performance)
        :op2 (s12y / 要求-02
            :ARG0 s12o
            :ARG1 s12i
            :ARG2 (s12b / 保障-01
                :ARG0 s12i
                :ARG1 (s12d / 安全 :possessor (s12r / 人员 :mod (s12f / 人道) :ARG0-of (s12g / 工作-01)))
                :aspect performance)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13o / international-organization :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant 100
        :unit (s13u / 公吨)
        :mod (s13z / 约)
        :ARG1-of (s13y / 用以-01
            :ARG0 s13f
            :ARG1 (s13r / 救援-01 :mod (s13m / 人道主义))))
    :source (s13c / 货船 :place (s13h / 港口 :part-of (s13b / 北部 :part-of (s13g / local-region :name (s13n2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13t / 前
        :op1 (s13q / temporal-quantity :quant 1 :unit (s13w / 小时) :mod (s13k / 空袭-01 :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / 组织 :mod (s14m / 该))
        :ARG0-of (s14y / 运送-01 :ARG1 (s14w / 物资 :mod (s14x / 救援))))
    :ARG1 (s14c / 仓库
        :ARG0-of (s14d / 位于-01 :ARG1 (s14e / city :name (s14n / name :op1 "代尔拜莱赫")))
        :ARG1-of (s14f / 用以-01
            :ARG1 (s14g / 存放-01 :ARG1 (s14i / 粮食 :mod (s14j / 救援)))))
    :manner (s14p / 护送-01
        :ARG0 (s14k / 车队
            :quant 1
            :unit (s14l / 个)
            :ARG1-of (s14r / 组成-01 :ARG0 (s14s / 汽车 :quant 3 :unit (s14t / 辆))))
        :ARG1 s14h
        :aspect process)
    :temporal (s14z / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / and
        :op1 (s15k / 卸下-01
            :ARG0 (s15v / 车队)
            :ARG1 (s15f / 粮食)
            :aspect performance)
        :op2 (s15l / 离开-01
            :ARG0 s15v
            :ARG1 (s15w / 仓库)
            :aspect performance))
    :op2 (s15m / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15j / 小型) :mod (s15i / 精确制导)
            :possessor (s15u / 无人机 :possessor (s15n / 军队 :possessor-of (s15y / country :name (s15n2 / name :op1 "以色列")))))
        :ARG1 (s15q / 汽车 :ord (s15o / ordinal-entity :value 1 :unit (s15p / 辆)))
        :temporal (s15e / 首先)
        :aspect performance)
    :op3 (s15g / and
        :op1 (s15h / 移动-01
            :ARG0 (s15r / 人员 :ARG0-of (s15s / 存活-01))
            :ARG1 (s15t / 车 :ord (s15z / ordinal-entity :value 2 :unit (s15aa / 辆)))
            :aspect performance)
        :op2 (s15ab / 逃跑-01 :ARG0 s15r :aspect performance)
        :op3 (s15ac / 呼救-01
            :ARG0 s15r
            :ARG2 (s15ad / 上级)
            :instrument (s15ae / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16m / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车 :ord (s16o / ordinal-entity :value 2 :unit (s16p / 辆)))
        :mod (s16y / 也)
        :temporal (s16h / 后 :op1 (s16x / 行驶-01 :ARG0 s16c :duration (s16t / temporal-quantity :quant (s16q / 数十) :unit (s16u / 秒钟))))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16w / 位置
            :ARG1-of (s16z / 击毁-01
                :ARG1 (s16e / 汽车 :ord (s16f / ordinal-entity :value 1 :unit (s16g / 辆)))))
        :ARG2 (s16k / distance-quantity :quant 900 :unit (s16i / 米) :mod (s16j / 约) :mod (s16r / 仅有))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17c / 移动-01
        :ARG0 (s17s / 幸存者)
        :ARG1 (s17t / 汽车 :ord (s17o / ordinal-entity :value 3 :unit (s17p / 辆)))
        :purpose (s17e / 逃命-01 :ARG0 s17s :aspect process)
        :aspect performance)
    :ARG2 (s17h / 遭到-01
        :ARG0 s17s
        :ARG1 (s17r / 袭击-01
            :instrument (s17w / 无人机)
            :ord (s17q / ordinal-entity :value 3 :unit (s17u / 次)))
        :temporal (s17k / 后
            :op1 (s17d / 驶离-01
                :ARG0 s17s
                :ARG1 (s17g / 地点 :place-of (s17i / 袭击-01 :ARG1 (s17j / 车 :ord (s17l / ordinal-entity :value 2 :unit (s17m / 辆)))))
                :extent (s17x / distance-quantity :quant 1.6 :unit (s17y / 公里) :mod (s17z / 约))))
        :aspect performance)
    :ARG2 (s17f / 身亡-01
        :ARG0 (s17v / 工作者 :quant 7 :unit (s17n / 名) :mod (s17a / 人道) :possessor (s17cc / 车队))
        :mod (s17dd / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离 :ARG1-of (s18e / 逃离-01 :ARG1 (s18f / 追杀-01)))
        :ARG1 (s18q / distance-quantity :quant 2.43 :unit (s18u / 公里))
        :mod (s18z / 整个)
        :aspect state)
    :op2 (s18m / 命中-01
        :ARG1 (s18c / 车 :mod (s18v / 几乎) :mod (s18w / 每) :quant 1 :unit (s18x / 辆) :mod (s18y / 都))
        :manner (s18j / 精确)
        :temporal (s18p / 过程)
        :aspect performance)
    :op3 (s18n / 命中-01
        :ARG1 (s18r / 车 :ord (s18o / ordinal-entity :value 2 :unit (s18t / 辆)) :mod (s18k / 其中))
        :manner (s18s / 直接)
        :mod (s18g / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19t / 得到-01
            :ARG0 (s19p / person :refer-person 3rd :refer-number plural)
            :ARG1 (s19q / 情报
                :ARG1-of (s19r / 称-02
                    :ARG1 (s19f / 发现-01
                        :ARG1 (s19w / 混-01
                            :ARG1 (s19y / 人员 :quant 1 :unit (s19u / 名) :mod (s19z / 武装) :ARG0-of (s19x / 持有-01 :ARG1 (s19e / 枪械)))
                            :place (s19h / 中 :op1 (s19i / 货车 :mod (s19j / 该)))
                            :aspect process)
                        :temporal (s19k / 当时)
                        :aspect performance)))
            :source (s19s / 说法 :possessor (s19m / 军队 :possessor-of (s19g / country :name (s19n / name :op1 "以色列"))))
            :aspect performance)
        :op2 (s19c / contrast-91
            :op1 (s19d / 停留-01
                :ARG0 (s19v / and :op1 (s19ab / 人员 :mod (s19ac / 该名)) :op2 s19i)
                :place (s19ad / 仓库)
                :aspect process)
            :op2 (s19l / 离开-01
                :ARG0 (s19o / 车队 :possessor (s19oo / international-organization :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19ad
                :manner (s19af / 按照-01
                    :ARG1 (s19ag / 路线 :ARG1-of (s19ah / 批准-02 :ARG0 s19m :temporal (s19ai / 事先)))
                    :aspect state)
                :aspect performance)))
    :ARG2 (s19ak / 下达-01
        :ARG0 (s19al / 部门
            :ARG0-of (s19am / 负责-01
                :ARG1 (s19an / 确保-01
                    :ARG0 s19al
                    :ARG1 (s19ao / 安全 :topic (s19ap / 路线 :mod (s19aq / 行驶) :possessor s19o)))))
        :ARG1 (s19ar / 命令 :ARG1-of (s19as / 攻击-01))
        :ARG2 (s19at / 操作员 :mod (s19au / 无人机))
        :mod (s19av / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / international-organization :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20f / 发动-01
        :ARG0 (s20m / 军队 :possessor-of (s20i / country :name (s20n2 / name :op1 "以色列")))
        :ARG1 (s20r / 袭击-01 :ARG1 (s20c / 车队) :aspect performance)
        :place (s20d / 地带 :name (s20n3 / name :op1 "去" :op2 "冲突" :op3 "地带") :ARG1-of (s20e / 控制-01 :ARG0 s20m))
        :mod (s20h / 还是)
        :concession (s20p / 印有-01
            :ARG0 (s20g / 标志 :possessor (s20t / 团体 :mod (s20u / 该)))
            :ARG1 (s20v / and :op1 (s20w / 车顶 :part-of (s20x / 汽车 :part-of s20c)) :op2 (s20y / 侧面 :part-of s20x))
            :manner (s20q / 清楚)
            :aspect state)
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / and
        :op1 (s21f / 进行-01
            :ARG0 (s21o / organization :name (s21n / name :op1 "啤令猫") :ARG1-of (s21i / identity-91 :ARG2 (s21j / 组织 :mod (s21k / 调查) :mod (s21l / 报导))))
            :ARG1 (s21g / 分析-01 :ARG1 (s21h / 影像) :aspect performance)
            :aspect performance)
        :op2 (s21r / 报导-01
            :ARG0 s21o
            :ARG1 (s21t / 具有-01
                :ARG0 (s21s / 空袭-01 :mod (s21u / 这次))
                :ARG1 (s21v / 特征 :possessor (s21w / 空袭-01 :mod (s21x / 精准) :possessor (s21y / country :name (s21n2 / name :op1 "以色列")))))
            :aspect performance))
    :op2 (s21c / identity-91
        :ARG1 (s21d / 坐标 :mod (s21e / 全球定位) :possessor (s21aa / 空袭-01 :ord (s21ab / ordinal-entity :value 1 :unit (s21ac / 次))))
        :ARG2 (s21ad / and :op1 (s21ae / 北纬 :value 31.4118) :op2 (s21af / 东经 :value 34.3231))
        :aspect state)
    :op3 (s21ag / identity-91
        :ARG1 (s21ah / 空袭-01 :ord (s21ai / ordinal-entity :value 2 :unit (s21aj / 次)))
        :ARG2 (s21ak / and :op1 (s21al / 北纬 :value 31.4168) :op2 (s21am / 东经 :value 34.3290))
        :aspect state)
    :op4 (s21an / identity-91
        :ARG1 (s21ao / 空袭-01 :ord (s21ap / ordinal-entity :value 3 :unit (s21aq / 次)))
        :ARG2 (s21ar / and :op1 (s21as / 北纬 :value 31.4005) :op2 (s21at / 东经 :value 34.3115))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-01
        :ARG0 (s22c / 位置 :place-of (s22d / 发生-01 :ARG1 (s22e / 空袭-01 :ord (s22f / ordinal-entity :value 2 :unit (s22g / 次)))))
        :ARG1 (s22h / 位置 :possessor (s22i / 空袭-01 :ord (s22j / ordinal-entity :value 1 :unit (s22k / 次))))
        :ARG2 (s22l / distance-quantity :quant 800 :unit (s22m / 米))
        :aspect state)
    :op2 (s22n / 隔-01
        :ARG0 (s22o / 空袭-01 :ord (s22p / ordinal-entity :value 3 :unit (s22q / 次)))
        :ARG1 (s22r / 位置 :possessor (s22s / 空袭-01 :ord (s22t / ordinal-entity :value 2 :unit (s22u / 次))))
        :ARG2 (s22v / distance-quantity :quant 1.6 :unit (s22w / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23z / 指定-01
        :ARG0 (s23i / country :name (s23n / name :op1 "以色列"))
        :ARG1 (s23d / 道路 :place-of (s23e / 地点 :ARG1-of (s23f / 遇袭-00 :ord (s23g / ordinal-entity :value 2 :range (s23r / 头))))))
        :ARG2 (s23h / 道路 :name (s23n2 / name :op1 "人道主义" :op2 "援助" :op3 "可用" :op4 "道路") :ARG1-of (s23j / identity-91 :ARG2 (s23k / 道路 :mod (s23l / 可用-01))))
        :source (s23o / international-organization :name (s23n3 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅") :ARG1-of (s23p / identity-91 :ARG2 (s23q / organization :name (s23n4 / name :op1 "OCHA"))))
        :aspect performance)
    :op2 (s23u / have-location-91
        :ARG1 (s23v / 地点 :place-of (s23w / 遇袭-00 :ord (s23x / ordinal-entity :value 3 :unit (s23y / 次))))
        :ARG2 (s23aa / 旁边 :op1 (s23ab / 公路 :mod (s23ac / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24c / 移送-01
        :ARG0 (s24o / organization :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者 :quant 7 :unit (s24u / 名) :mod (s24m / 人道) :possessor (s24x / international-organization :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")) :ARG0-of (s24y / 穿着-01 :ARG1 (s24z / 装备 :mod (s24aa / 保护))))
        :ARG2 (s24h / facility :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院") :place (s24d / city :name (s24n4 / name :op1 "代尔拜莱赫")))
        :purpose (s24p / 抢救-01 :ARG1 s24w :aspect process)
        :aspect performance)
    :ARG2 (s24q / 不治身亡-01
        :ARG0 s24w
        :mod (s24r / 全员)
        :temporal (s24s / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25i / 遗体)
    :ARG2 (s25h / 医院 :part-of (s25b / 南部 :part-of (s25g / local-region :name (s25n / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :op1 (s26y / 运回-01
        :ARG1 (s26i / 遗体 :possessor (s26w / 人员 :quant 6 :unit (s26u / 名) :mod (s26m / 外籍) :ARG0-of (s26v / 工作-01)))
        :ARG2 (s26o / 原居国)
        :path (s26e / country :name (s26n / name :op1 "埃及"))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (s26g / 葬-00
        :ARG1 (s26k / 雇员 :mod (s26l / nationality :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26p / local-region :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / identity-91
        :ARG1 (s27c / 人 :quant 1 :ARG1-of (s27d / include-91 :ARG2 (s27e / 者 :ARG0-of (s27f / 遇难-01))))
        :ARG2 (s27g / 人 :mod (s27h / nationality :name (s27n / name :op1 "巴勒斯坦")) :ARG1-of (s27i / 原居-01 :place (s27j / city :name (s27n2 / name :op1 "拉法") :part-of (s27k / 南部 :part-of (s27l / local-region :name (s27n3 / name :op1 "加沙"))))))
        :aspect state)
    :op2 (s27m / 来自-01
        :ARG0 (s27o / 人 :quant 1)
        :ARG1 (s27p / country :name (s27n4 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27q / 来自-01
        :ARG0 (s27r / 人 :quant 1)
        :ARG1 (s27s / country :name (s27n5 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27t / 具有-01
        :ARG0 (s27u / 人 :quant 1)
        :ARG1 (s27v / 国籍 :mod (s27w / 双重) :mod (s27x / and :op1 (s27y / nationality :name (s27n6 / name :op1 "美国")) :op2 (s27z / nationality :name (s27n7 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27aa / 来自-01
        :ARG0 (s27ab / 人 :quant 3 :mod (s27ac / 另外))
        :ARG1 (s27ad / country :name (s27n8 / name :op1 "英国"))
        :aspect state)
    :op6 (s27ae / 服役-01
        :ARG0 (s27af / 工作者 :quant 2 :unit (s27ag / 名) :mod (s27ah / 人道) :ARG1-of (s27ai / 遇难-01) :mod (s27aj / 其中) :place (s27ak / country :name (s27n9 / name :op1 "英国")))
        :ARG1 (s27al / armed-organization :name (s27n10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27am / 曾)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :op1 (s28d / 要求-02
        :ARG0 (s28e / 家属 :possessor (s28f / 工作者 :mod (s28g / 人道) :mod (s28h / nationality :name (s28n / name :op1 "澳大利亚"))))
        :ARG1 s28e
        :ARG2 (s28i / 调查-01
            :ARG1 (s28j / 事件
                :ARG1-of (s28k / 涉及-01 :ARG2 (s28l / 罪行 :mod (s28m / 战争)) :ARG1-of (s28o / truth-value-placeholder)))
            :aspect process)
        :aspect performance)
    :op2 (s28p / and
        :op1 (s28q / 拒绝-01
            :ARG0 (s28r / 家属 :possessor (s28s / 工作者 :mod (s28t / 人道) :mod (s28u / nationality :name (s28n2 / name :op1 "美加"))))
            :ARG1 (s28v / 接受-01 :ARG0 s28r :ARG1 (s28w / 道歉-01 :ARG0 (s28x / country :name (s28n3 / name :op1 "以色列"))))
            :aspect performance)
        :op2 (s28y / 要求-02
            :ARG0 (s28z / person :refer-person 3rd :refer-number plural)
            :ARG1 s28r
            :ARG2 (s28aa / 展开-01 :ARG1 (s28ab / 调查-01 :mod (s28ac / 独立)))
            :aspect performance)
        :op3 (s28ad / 要求-02
            :ARG0 s28z
            :ARG1 (s28ae / country :name (s28n4 / name :op1 "美国"))
            :ARG2 (s28af / 停止-01 :ARG0 s28ae :ARG1 (s28ag / 提供-01 :ARG0 s28ae :ARG1 (s28ah / 武器) :ARG2 (s28ai / country :name (s28n5 / name :op1 "以色列"))))
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29c / 计划-01
        :ARG0 (s29o / international-organization :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29d / 协调-01
            :ARG0 s29o
            :ARG1 (s29e / 供应-01 :ARG1 (s29f / 粮食 :quant 340 :unit (s29g / 公吨)) :ARG2 (s29h / 平民 :place (s29i / local-region :name (s29n2 / name :op1 "加沙")))))
        :mod (s29j / 原本)
        :aspect state)
    :ARG2 (s29k / and
        :op1 (s29l / 折返-01
            :ARG0 (s29m / 船队 :mod (s29p / 货船) :ord (s29q / ordinal-entity :value 2 :unit (s29r / 队)) :ARG0-of (s29s / 前往-01 :ARG1 s29i :purpose (s29t / 运送-01 :ARG1 (s29u / 粮食 :mod (s29v / 救援)))))
            :ARG2 (s29w / country :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29x / date-entity :month 4 :day 3)
            :temporal (s29y / 后 :op1 (s29z / 宣布-01 :ARG0 s29o :ARG1 (s29aa / 暂停-01 :ARG0 s29o :ARG1 (s29ab / 行动 :mod (s29ac / 人道主义) :place s29i))))
            :aspect performance)
        :op2 (s29ad / identity-91
            :ARG1 (s29ae / 粮食 :quant 240 :unit (s29af / 公吨) :mod (s29ag / 约) :ARG1-of (s29ah / 运载-01 :ARG0 (s29ai / 船队 :mod (s29aj / 该))))
            :ARG2 (s29ak / 批 :ord (s29al / ordinal-entity :value 2) :part-of (s29am / 粮 :mod (s29an / 援助)))
            :aspect state)
        :op3 (s29ao / identity-91
            :ARG1 (s29ap / 批次 :ord (s29aq / ordinal-entity :value 1) :quant 100 :unit (s29ar / 公吨))
            :ARG2 (s29as / 批 :ARG1-of (s29at / 卸下-01 :path (s29au / 港口 :part-of (s29av / 北部 :part-of (s29aw / local-region :name (s29n4 / name :op1 "加沙")))) :temporal (s29ax / 前 :op1 (s29ay / 空袭-01 :mod (s29az / 本次) :mod (s29ba / 事件)))))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
               (s1k :overlap s1p)
               (document-creation-time :before s2s)
               (document-creation-time :before s3x)
               (s3x :before s3f)
               (s3x :overlap s3z)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (s4c :overlap s4j)
               (document-creation-time :before s5f)
               (s5f :after s5y)
               (s5y :overlap s5w)
               (s5y :after s5b)
               (document-creation-time :overlap s6m)
               (document-creation-time :before s7s)
               (document-creation-time :before s8y)
               (s8y :before s8s)
               (document-creation-time :before s9w)
               (document-creation-time :before s10b)
               (s10b :overlap s10s)
               (document-creation-time :overlap s11i)
               (document-creation-time :before s12k)
               (s12k :after s12w)
               (s12w :overlap s12y)
               (document-creation-time :before s13x)
               (document-creation-time :before s14q)
               (s13x :after s14q)
               (document-creation-time :before s15m)
               (s15m :before s15k)
               (s15m :after s15h)
               (s15h :overlap s15ab)
               (s15ab :overlap s15ac)
               (document-creation-time :before s16m)
               (s16m :before s16x)
               (s15m :after s16m)
               (document-creation-time :before s17c)
               (s17c :after s17h)
               (s17h :before s17d)
               (s17h :overlap s17f)
               (document-creation-time :before s18m)
               (s18m :overlap s18n)
               (document-creation-time :before s19t)
               (s19t :overlap s19d)
               (s19t :overlap s19l)
               (s19t :after s19ak)
               (document-creation-time :before s20z)
               (s20z :after s20f)
               (document-creation-time :before s21f)
               (s21f :overlap s21r)
               (document-creation-time :before s22b)
               (document-creation-time :before s22d)
               (document-creation-time :before s23z)
               (document-creation-time :before s24c)
               (s24c :after s24q)
               (document-creation-time :before s25y)
               (document-creation-time :before s26y)
               (s26y :overlap s26g)
               (document-creation-time :before s27ae)
               (document-creation-time :before s28d)
               (s28d :overlap s28q)
               (document-creation-time :before s29c)
               (s29c :before s29l)
               (s29l :after s29z)
               (document-creation-time :before s29at))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s1y)
            (author :full-affirmative s2h)
            (author :full-affirmative s2s)
            (author :full-affirmative s3x)
            (author :full-affirmative s3p)
            (author :full-affirmative s3f)
            (author :full-affirmative s3z)
            (author :full-negative s3r)
            (author :full-affirmative s3w)
            (author :full-affirmative s3v)
            (author :full-affirmative s3s)
            (author :full-affirmative s3j2)
            (author :full-affirmative s3q2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s4h)
            (author :full-affirmative s4m)
            (author :full-affirmative s5f)
            (author :full-affirmative s5y)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6f)
            (author :full-affirmative s7s)
            (author :full-affirmative s7t)
            (author :full-affirmative s8y)
            (author :full-affirmative s8c)
            (author :full-affirmative s8s)
            (author :full-affirmative s8z)
            (author :full-affirmative s8g)
            (author :full-affirmative s8d)
            (author :full-affirmative s8p)
            (author :full-affirmative s8ae)
            (author :full-affirmative s8e)
            (author :full-affirmative s8t)
            (author :full-affirmative s9w)
            (author :full-negative s9c)
            (author :full-affirmative s9h)
            (author :full-affirmative s10b)
            (author :full-affirmative s10s)
            (author :full-affirmative s10c)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11t)
            (author :full-affirmative s11u)
            (author :full-affirmative s11f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12w)
            (author :full-affirmative s12y)
            (author :full-affirmative s12b)
            (author :full-affirmative s13x)
            (author :full-affirmative s13y)
            (author :full-affirmative s14q)
            (author :full-affirmative s14p)
            (author :full-affirmative s14g)
            (author :full-affirmative s15k)
            (author :full-affirmative s15l)
            (author :full-affirmative s15m)
            (author :full-affirmative s15h)
            (author :full-affirmative s15ab)
            (author :full-affirmative s15ac)
            (author :full-affirmative s16m)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16z)
            (author :full-affirmative s17c)
            (author :full-affirmative s17e)
            (author :full-affirmative s17h)
            (author :full-affirmative s17d)
            (author :full-affirmative s17f)
            (author :full-affirmative s18l)
            (author :full-affirmative s18m)
            (author :full-affirmative s18n)
            (author :full-affirmative s18e)
            (author :full-affirmative s19t)
            (author :full-affirmative s19r)
            (author :full-affirmative s19f)
            (author :full-affirmative s19w)
            (author :full-affirmative s19d)
            (author :full-affirmative s19l)
            (author :full-affirmative s19ah)
            (author :full-affirmative s19ak)
            (author :full-affirmative s19an)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s20p)
            (author :full-affirmative s20e)
            (author :full-affirmative s21f)
            (author :full-affirmative s21g)
            (author :full-affirmative s21r)
            (author :full-affirmative s21t)
            (author :full-affirmative s21c)
            (author :full-affirmative s21ag)
            (author :full-affirmative s21an)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s22n)
            (author :full-affirmative s23z)
            (author :full-affirmative s23f)
            (author :full-affirmative s23u)
            (author :full-affirmative s23w)
            (author :full-affirmative s24c)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s24y)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26g)
            (author :full-affirmative s27b)
            (author :full-affirmative s27f)
            (author :full-affirmative s27i)
            (author :full-affirmative s27m)
            (author :full-affirmative s27q)
            (author :full-affirmative s27t)
            (author :full-affirmative s27aa)
            (author :full-affirmative s27ae)
            (author :full-affirmative s27ai)
            (author :full-affirmative s28d)
            (author :full-affirmative s28i)
            (author :full-affirmative s28q)
            (author :full-affirmative s28v)
            (author :full-affirmative s28y)
            (author :full-affirmative s28aa)
            (author :full-affirmative s28ad)
            (author :full-affirmative s28af)
            (author :full-affirmative s29c)
            (author :full-affirmative s29d)
            (author :full-affirmative s29l)
            (author :full-affirmative s29z)
            (author :full-affirmative s29aa)
            (author :full-affirmative s29ad)
            (author :full-affirmative s29ah)
            (author :full-affirmative s29ao)
            (author :full-affirmative s29at))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s7o)
            (s1c :same-entity s2c)
            (s1k :same-event s2a)
            (s2a :same-event s3k2)
            (s1g :same-entity s3g)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s20o)
            (s20o :same-entity s24x)
            (s24x :same-entity s29o)
            (s1i :same-entity s4i)
            (s4i :same-entity s5i)
            (s5h :same-entity s19m)
            (s1k :same-event s4k)
            (s4k :same-event s13k)
            (s13k :same-event s29ay)
            (s2r :same-entity s17cc)
            (s17cc :same-entity s24w)
            (s2s :same-event s17f)
            (s17f :same-event s24q)
            (s15d :same-entity s16d)
            (s15q :same-entity s16e)
            (s15t :same-entity s16c)
            (s16c :same-entity s17j)
            (s15m :same-event s16m)
            (s15u :same-entity s19m)
            (s17s :same-entity s15r)
            (s17r :same-event s21ao)
            (s21ae :same-event s22e)
            (s13x :same-event s29at)
            (s14e :same-entity s24d)
            (s1b :same-entity s6g)
            (s6g :same-entity s7g)
            (s7g :same-entity s8h)
            (s8h :same-entity s9g)
            (s9g :same-entity s10g)
            (s10g :same-entity s29i)
            (s24w :same-entity s28f)
            (s28f :same-entity s28s))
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
  the gold has, you do not: identity-91 :ARG1 案; identity-91 :ARG2 遇袭-00; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; identity-91 ... (14 more)
  you have, the gold does not: 案 :topic 遇袭-00; 车队 :possessor international-organization; identity-91 :ARG2 空袭-01; 空袭-01 :mod 连续; 空袭-01 :quant 3; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 空袭-01 :temporal 当时; 当时; 提供-01 :ARG0 车队 ... (5 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队
  you have, the gold does not: 工作者 :unit 名; 名; 车队 :part 工作者; 身亡-01 :mod 全员; 全员; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: and :op1 宣布-01; international-organization :polarity -; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; and :op2 指出-01; and :op3 and; and; 国 :possessor 领袖; 国 :mod 各; 国 :part 世界; 谴责-01 :ARG1 事件; identity-91 :ARG1 事件; identity-91 ... (3 more)
  you have, the gold does not: consecutive; consecutive :op1 宣布-01; 暂停-01 :ARG0 international-organization; 行动-01 :ARG0 international-organization; 行动-01 :topic 援助-01; 援助-01 :place local-region; 援助-01 :aspect process; 行动-01 :aspect process; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; consecutive :op2 指出-01; 行为 :aspect state; consecutive :op3 and; 领袖 :possessor 国 ... (5 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; and; and :op1 承认-01; and :op2 道歉-01; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 以为-01 :ARG0 country; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 consecutive; consecutive; consecutive :op1 承认-01; consecutive :op2 道歉-01; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 方; 方; 方 :mod country; country; country :name name; name; name :op1 "以色列"; 以为-01 :ARG0 方 ... (10 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 宣战-01 :ARG1 and
  you have, the gold does not: 发动-01 :ARG0 political-organization; political-organization; political-organization :name name; 反击-01 :ARG0 country; 予以-01 :temporal 随即; 随即; 宣战-01 :ARG1 political-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: 面临-01 :cause 封锁-01; 封锁-01 :aspect process
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 工作-01 :aspect activity; have-org-role-92 :ARG3 人员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 简称-01 :ARG2 name; name :op1 "UNRWA"; 援助-01 :aspect process; 平民 :possessor local-region; name; 提供-01 :aspect process; have-org-role-92 :aspect state; 身亡-01 :place 行动-01; 行动-01 :aspect process
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 种族; 灭绝-01 :aspect performance; 诉-00 :aspect performance ... (20 more)
  you have, the gold does not: have-org-role-92 :aspect state; 审理-01 :ARG0 法官; 审理-01 :ARG1 诉-01; 诉-01; 诉-01 :ARG0 country; 诉-01 :ARG1 country; 罪 :mod 种族灭绝; 种族灭绝; 诉-01 :aspect performance; 审理-01 :aspect process; 裁决-01 :mod 临时; 临时; 通过-01 :manner 一致; 通过-01 :temporal temporal-quantity ... (28 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; 发生-01 :aspect activity; and-but :quote 写道-01; 写道-01 :aspect state
  you have, the gold does not: 面临-01 :polarity -; 危机 :topic 饥荒; 饥荒; 饥荒 :mod 大; 大; 面临-01 :aspect state; 发生-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 发生-01 :aspect process; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; include-91 :ARG2 人; include-91; include-91 :ARG1 人
  you have, the gold does not: and; and :op1 报告-01; have-org-role-92 :aspect state; 死亡-01 :mod 已经; 已经; 死亡-01 :cause or; or :op1 营养; 营养; 营养 :mod 不良; 不良; or :op2 脱水-00; 脱水-00; 脱水-00 :aspect process; and :op2 identity-91 ... (2 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and :op2 老板; 老板; 老板 :possessor 餐馆; 餐馆; and :mod 著名; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民 ... (9 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; and :op2 餐馆老板; 餐馆老板; identity-91 :aspect state; 提供-01 :ARG0 international-organization; 援助-01 :topic 食品; 援助-01 :aspect process; and :op1 灾民 ... (11 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 狙击手 :part armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; and :op2 要求-01; 要求-01; 要求-01 :ARG0 international-organization; 要求-01 :ARG1 country; 要求-01 :ARG2 保障-01 ... (5 more)
  you have, the gold does not: consecutive; consecutive :op1 开火-01; armed-organization :part 狙击手; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; temporal-quantity :quant 2; 事发-01 :ARG0 implicit-argument; implicit-argument; consecutive :op2 投诉-01; 投诉-01 :temporal 立刻; 立刻; consecutive :op3 要求-02; 要求-02 ... (9 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01; temporal-quantity :quant 一 ... (1 more)
  you have, the gold does not: 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity ... (3 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 运送-01 :aspect process; 存放-01 :ARG0 仓库; 粮食 :mod 救援; 救援; 存放-01 :aspect state; 护送-01 :ARG1 货车; 护送-01 :aspect process; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; 汽车 :part 车队; consecutive :op3 and; 存活-01 :aspect state; 移动-01 :goal 车; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; and :op2 呼救-01
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :mod 精确; 导弹 :possessor 无人机; 无人机 :possessor 军队; 命中-01 :mod 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 and; 存活-01 :aspect performance; 移动-01 :ARG1 车; and :op2 逃跑-01; 逃跑-01 :ARG0 人员 ... (2 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :aspect process; 离-02 :mod 仅; 仅
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01; 袭击-01 :ARG0 无人机; 遭到-01 :temporal 后; 驶离-01 :ARG2 地点; 遭到-01 :aspect performance ... (1 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 汽车; 逃命-01 :ARG0 幸存者; 逃命-01 :aspect process; 继续-01 :aspect performance; but-91 :ARG2 consecutive; consecutive :op1 袭击-01; 袭击-01 :instrument 无人机; 袭击-01 :temporal 后; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点; 车队 :part 工作者; 身亡-01 :mod 全员 ... (1 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; 命中-01 :mode expressive
  you have, the gold does not: 距离 :topic 逃离-01; 追杀-01 :aspect process; 逃离-01 :aspect process; 车 :mod 几乎; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 命中-01 :mod 都; 都; 命中-01 :temporal 过程; 辆; 车 :mod 其中; 其中 ... (2 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车; 混-03 :aspect state ... (37 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 称-02 :ARG0 情报; 称-02; 称-02 :ARG1 发现-01; 发现-01 :ARG1 人员; 人员 :mod 武装; 武装; 混入-01 :ARG0 人员; 混入-01 ... (37 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 汽车 :possessor and; but-91 :ARG2 发动-01; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; 控制-01 :ARG0 军队; identity-91 :ARG1 去冲突地带; identity-91; identity-91 :ARG2 deconflicted-zone ... (1 more)
  you have, the gold does not: 指出-01 :ARG1 发动-01; 袭击-01 :place 地带; 地带; 地带 :mod 去冲突; 去冲突; 控制-01 :ARG1 地带; 控制-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 发动-01 :concession 印有-01; 标志 :possessor 团体; 汽车 :part 车顶; 汽车 :part 侧面 ... (2 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and; and :op1 空袭-01 ... (26 more)
  you have, the gold does not: 组织 :mod 调查; 调查; 组织 :mod 报导; 报导; identity-91 :aspect state; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :possessor 空袭-01; 空袭-01 :mod 精准; 空袭-01 :possessor country; 具有-01 :aspect state; and :op3 identity-91 ... (64 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument ... (4 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 发生-01 :place 位置; 发生-01; 发生-01 :ARG1 空袭-01; ordinal-entity :unit 次; 次; 发生-01 :aspect performance; 相隔-01 :ARG1 distance-quantity; distance-quantity :unit 米; 米; 相隔-01 :source 空袭-01; ordinal-entity :unit 次 ... (22 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 地点 :place 道路; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; identity-91 :ARG1 道路; identity-91 :ARG2 accessible-road-for-humanitarian-aid; accessible-road-for-humanitarian-aid; 可用-01 :ARG0 道路; 可用-01; 可用-01 :purpose 援助-01; 援助-01 :aspect performance ... (14 more)
  you have, the gold does not: 遇袭-00 :place 道路; 遇袭-00 :mod 头; 头; 遇袭-00 :quant 2; 遇袭-00 :unit 次; 次; 道路 :mod 可用; 可用; 道路 :purpose 援助-01; 援助-01 :aspect process; and :op2 have-location-91; have-location-91; have-location-91 :ARG1 地点; ordinal-entity :unit 次 ... (15 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01; 不治身亡-01 :mod 最终
  you have, the gold does not: but-91 :ARG1 移送-01; international-organization :part 工作者; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; facility :place city; name :op1 "代尔"; name :op2 "拜莱赫"; 抢救-01 :ARG1 工作者; 抢救-01 :aspect process; but-91 :ARG2 不治身亡-01 ... (1 more)
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 运回-01 :path country; 运回-01 :time date-entity; 运回-01 :aspect performance; 葬-00 :ARG0 雇员
  you have, the gold does not: contrast-91 :op1 运-02; 运-02; 运-02 :ARG1 遗体; 遗体 :possessor 人员; 工作-01 :aspect activity; 运-02 :ARG2 原居国; 运-02 :path country; 运-02 :temporal date-entity; 运-02 :aspect performance; 葬-00 :ARG1 雇员
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 居-02 :aspect state; and :op2 person; person ... (32 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; include-91 :ARG1 人; include-91 :ARG2 者; 者; 遇难-01 :ARG0 者; 遇难-01; 遇难-01 :aspect performance; identity-91 :ARG2 人; 人; 人 :mod nationality ... (53 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; 调查-01 :aspect performance; 要求-01 :aspect performance; and :op2 and; and; and :op1 拒绝-01; 工作者 :possessor 家属; 工作者 :mod and; and ... (13 more)
  you have, the gold does not: 家属 :possessor 工作者; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 事件; truth-value :ARG0 事件; 调查-01 :aspect process; and :op2 拒绝-01; 家属 :possessor 工作者; 工作者 :mod nationality; name :op1 "美加"; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; 拒绝-01 :mod 则; 则; and :op3 要求-02 ... (11 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance; but-91 :ARG2 折返-01; 船队 :mod 货船 ... (42 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :possessor local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队 ... (40 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)) ... (223 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (空袭-01(s1) :overlap 当时(s1)); (document-creation-time :before 身亡-01(s2)); (身亡-01(s2) :overlap 袭击-01(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (宣布-01(s3) :after 指出-01(s3)); (指出-01(s3) :after 表示-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (袭击-01(s2) :same-event 事件(s3)); (international-organization(s1) :same-entity international-organization(s3)); (local-region(s1) :same-entity local-region(s3)); (承认-01(s4) :after 道歉-01(s4)); (document-creation-time :before 坚持-01(s4)); (车队(s2) :same-entity 车队(s4)); (事件(s3) :same-event 空袭-01(s4)); (country(s1) :same-entity country(s4)); (document-creation-time :before 发动-01(s5)); (date-entity(s5) :overlap 发动-01(s5)); (予以-01(s5) :overlap 宣战-01(s5)); (予以-01(s5) :after 爆发-01(s5)) ... (119 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房" ... (24 more)
  you have, the gold does not: 遇袭-00 :ARG1 案; 车队 :possessor international-organization; identity-91 :ARG2 空袭-01; 空袭-01 :quant 3; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 空袭-01 :temporal 当时; 当时; 提供-01 :ARG1 当时; 提供-01 :ARG0 车队 ... (7 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队
  you have, the gold does not: 工作者 :unit 名; 名; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 援助-01; 行动-01 :possessor international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 作为-02 :aspect state; 国 :possessor 领袖; 国; 国 :mod 各 ... (9 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 行动-01 :ARG1 援助-01; 宣布-01 :temporal 后; 后 :op1 事件; 发生-01 :ARG1 事件; 行为 :topic and; and :op1 作为-01; 作为-01; 作为-01 :ARG0 implicit-argument; implicit-argument; 作为-01 :ARG1 粮食; 作为-01 :ARG2 武器; 作为-01 :aspect state; 领袖 :mod 各国 ... (9 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 坚持-01 :ARG1 identity-91; 空袭-01 :aspect performance; 以为-01 :ARG0 country; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队 ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; 坚持-01 :ARG1 空袭-01; 以为-01 :ARG0 以方; 以为-01 :mod 误; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; have-org-role-92 :ARG2 political-organization; political-organization; political-organization :name name ... (6 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; and :op2 宣战-01; 宣战-01 :ARG1 and
  you have, the gold does not: 发动-01 :ARG0 political-organization; political-organization; political-organization :name name; 反击-01 :ARG0 country; 反击-01 :ARG1 发动-01; 予以-01 :temporal 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG1 political-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01
  you have, the gold does not: 面临-01 :cause 封锁-01; 封锁-01 :example 等; 等; 面临-01 :mod 正; 正; 面临-01 :aspect process
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :aspect activity; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: have-org-role-92 :ARG1 人员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 简称-01 :ARG2 name; name :op1 "UNRWA"; name; 提供-01 :aspect habitual; 身亡-01 :place 行动-01
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 通过-01; 通过-01 :ARG0 法官; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 灭绝-01 :aspect performance; 犯下-01 :aspect performance; 诉-00 :aspect performance ... (33 more)
  you have, the gold does not: 审理-01 :ARG1 诉-01; 诉-01; 诉-01 :ARG0 country; 诉-01 :ARG1 country; 诉-01 :ARG2 犯下-01; 罪 :mod 种族; 罪 :mod 灭绝; 灭绝; 审理-01 :aspect process; 保证-01 :ARG0 country; 进入-01 :ARG1 物资; 物资 :mod 救援; 救援; 进入-01 :ARG2 local-region ... (33 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; 发生-01 :aspect activity; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决-01; 面临-01 :polarity -; 危机 :topic 饥荒; 饥荒; 饥荒 :mod 大; 大; 面临-01 :aspect process; 发生-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 发生-01 :place local-region; 发生-01 :aspect process; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; 死亡-01 :ARG1 人; 死亡-01 :place local-region
  you have, the gold does not: 死亡-01 :ARG0 人; 人 :place local-region; 死亡-01 :cause or; or :op1 营养不良; 营养不良; or :op2 脱水; 脱水; 死亡-01 :mod 已经; 已经; 报告-01 :ARG1 identity-91; 人; 人 :mod 其中; 其中
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and ... (6 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 提供-01 :place 各地; 世界 :part 各地 ... (5 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and :op1 开火-01; 狙击手 :part armed-organization; international-organization :possessor 汽车; 开火-01 :temporal temporal-quantity; temporal-quantity :mod 前; 前 :op1 事发-01; 事发-01 :aspect performance; temporal-quantity :quant 两; 两; and :op2 and; and; 投诉-01 :ARG2 country; country; country :name name ... (12 more)
  you have, the gold does not: consecutive; consecutive :op1 开火-01; 狙击手 :possessor armed-organization; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; 开火-01 :temporal 前; 前 :op1 temporal-quantity; temporal-quantity :quant 2; temporal-quantity :mod 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; consecutive :op2 and; 投诉-01 :ARG1 country ... (12 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 粮食 :quant 约; 约 :op1 100; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region ... (9 more)
  you have, the gold does not: 粮食 :quant 100; 粮食 :mod 约; 用以-01 :ARG1 粮食; 用以-01; 用以-01 :ARG0 粮食; 用以-01 :ARG1 救援-01; 救援-01 :mod 人道主义; 人道主义; 北部 :part 港口; local-region :part 北部; local-region; local-region :name name; 卸下-01 :temporal 前; 前 :op1 temporal-quantity ... (2 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :aspect state; 用以-01 :ARG0 仓库; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity; 用以-01 :aspect state ... (5 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 用以-01 :ARG1 仓库; 粮食 :mod 救援; 救援; 组成-01 :ARG1 车队; 组成-01 :ARG0 汽车; 护送-01 :ARG1 货车; 护送-01 :aspect process; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: 导弹 :mod 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确; 军队 :possessor 导弹; 汽车 :part 车队; 存活-01 :aspect state; 移动-01 :goal 车; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; and :op2 呼救-01; 呼救-01 :ARG1 上级
  you have, the gold does not: 导弹 :mod 精确制导; 精确制导; 导弹 :possessor 无人机; 无人机 :possessor 军队; 命中-01 :temporal 首先; 首先; 移动-01 :ARG1 车; and :op2 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect performance; and :op3 呼救-01; 呼救-01 :ARG2 上级
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor; 击毁-01 :place 位置; 击毁-01 :aspect performance; distance-quantity :quant 约; 约 :op1 900
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 击毁-01 :ARG1 位置; distance-quantity :quant 900; distance-quantity :mod 约; distance-quantity :mod 仅有; 仅有
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 袭击-01 :ARG0 无人机; 袭击-01 :aspect performance ... (7 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 汽车; 移动-01 :purpose 逃命-01; 逃命-01 :ARG0 幸存者; 逃命-01 :aspect process; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 袭击-01 :instrument 无人机; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点; distance-quantity :quant 1.6; distance-quantity :mod 约; but-91 :ARG2 身亡-01 ... (3 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 距离 :mod 整个; 逃离-01 :extent 距离; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; 命中-01 :mode expressive
  you have, the gold does not: 逃离-01 :ARG1 距离; 长达-01 :mod 整个; 车 :mod 几乎; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 车 :mod 都; 都; 命中-01 :temporal 过程; 辆; 车 :mod 其中; 其中; 命中-01 :mod 更 ... (1 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 持有-01 :aspect state; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车 ... (46 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 称-02 :ARG1 情报; 称-02; 称-02 :ARG1 发现-01; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG1 人员; 人员 :mod 武装; 武装 ... (31 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 汽车 :possessor and; but-91 :ARG2 发动-01; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; 控制-01 :aspect state; identity-91 :ARG1 去冲突地带; identity-91; identity-91 :ARG2 deconflicted-zone ... (1 more)
  you have, the gold does not: 指出-01 :ARG1 发动-01; 发动-01 :place 地带; 地带; 地带 :name name; name; name :op1 "去"; name :op2 "冲突"; name :op3 "地带"; 控制-01 :ARG1 地带; 发动-01 :mod 还是; 还是; 发动-01 :concession 印有-01; 标志 :possessor 团体; 汽车 :part 车顶 ... (1 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01 :ARG0 organization; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91 ... (30 more)
  you have, the gold does not: and :op1 and; and :op1 进行-01; 进行-01; 进行-01 :ARG0 organization; 组织 :mod 调查; 调查; 组织 :mod 报导; 报导; 进行-01 :ARG1 分析-01; 进行-01 :aspect performance; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征 ... (51 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :aspect performance; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument ... (6 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 发生-01 :place 位置; 发生-01; 发生-01 :ARG1 空袭-01; ordinal-entity :unit 次; 次; 相隔-01 :ARG1 位置; 位置; 位置 :possessor 空袭-01; ordinal-entity :unit 次; 次; 相隔-01 :ARG2 distance-quantity ... (21 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 遇袭-00 :aspect performance; 获-01 :ARG1 指定-01; 指定-01 :ARG2 道路; identity-91 :ARG2 accessible-road-for-humanitarian-aid; accessible-road-for-humanitarian-aid ... (28 more)
  you have, the gold does not: and :op1 指定-01; 遇袭-00 :ARG1 地点; ordinal-entity :value 2; ordinal-entity :range 头; 头; and :ARG2 道路; 道路 :name name; name :op1 "人道主义"; name :op2 "援助"; name :op3 "可用"; name :op4 "道路"; identity-91 :ARG2 道路; 道路 :mod 可用-01; and :source international-organization ... (7 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; facility :part city; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01; 不治身亡-01 :mod 最终
  you have, the gold does not: but-91 :ARG1 移送-01; 工作者 :possessor international-organization; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; facility :place city; 抢救-01 :ARG1 工作者; 抢救-01 :aspect process; but-91 :ARG2 不治身亡-01; 不治身亡-01 :temporal 最终
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 南部 :part 医院; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :time date-entity; 葬-00 :ARG0 雇员; 雇员 :mod country; country; country :name name
  you have, the gold does not: 遗体 :possessor 人员; 运回-01 :temporal date-entity; 葬-00 :ARG1 雇员; 雇员 :mod nationality; nationality; nationality :name name
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person ... (29 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; include-91 :ARG1 人; include-91 :ARG2 者; 者; 遇难-01 :ARG0 者; 遇难-01; identity-91 :ARG2 人; 人; 人 :mod nationality; 原居-01 :ARG1 人 ... (42 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :ARG0 事件; 涉及-01 :ARG1 罪行; 涉及-01 :aspect state; 调查-01 :aspect performance; 要求-01 :aspect performance; and :op2 and ... (21 more)
  you have, the gold does not: contrast-91; contrast-91 :op1 要求-02; 家属 :possessor 工作者; 要求-02 :ARG1 家属; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 事件; 涉及-01 :ARG1 事件; 涉及-01 :ARG2 罪行; truth-value-placeholder :ARG1 涉及-01; truth-value-placeholder; 调查-01 :aspect process; contrast-91 :op2 and; 家属 :possessor 工作者; 工作者 :mod nationality ... (13 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance; but-91 :ARG2 折返-01; 运送-01 :ARG0 船队 ... (52 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :place local-region; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01; 前往-01 :ARG1 local-region ... (38 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 空袭-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)) ... (269 more)
  you have, the gold does not: (document-creation-time :before 空袭-01(s1)); (document-creation-time :before 身亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 震惊-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (袭击-01(s2) :same-event 空袭-01(s3)); (local-region(s1) :same-entity local-region(s3)); (承认-01(s4) :overlap 坚持-01(s4)); (identity-91(s1) :same-entity country(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (document-creation-time :before 发动-01(s5)); (予以-01(s5) :overlap 宣战-01(s5)); (予以-01(s5) :after 爆发-01(s5)); (country(s4) :same-entity country(s5)); (document-creation-time :overlap 面临-01(s6)); (中部(s1) :same-entity local-region(s6)); (document-creation-time :before 身亡-01(s7)); (international-organization(s3) :same-entity international-organization(s7)); (local-region(s6) :same-entity local-region(s7)); (document-creation-time :before 要求-02(s8)); (要求-02(s8) :before 审理-01(s8)); (author :full-affirmative 诉-01(s8)); (local-region(s7) :same-entity local-region(s8)); (local-region(s8) :same-entity local-region(s9)) ... (86 more)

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
            :mod (s1m / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1q / 牌坊
            :quant 1
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :temporal (s1t / 古代)
            :place (s1o / country
                :name (s1n / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :cause (s2z / 制度
                :mod (s2y / 旌表)
                :mod (s2x / 贞节)
                :possessor (s2s / 社会
                    :mod (s2f / 封建)
                    :place (s2o / country
                        :name (s2n / name :op1 "中国"))))
            :aspect state))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3r / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3y / 守节)
                    :mod (s3y2 / 守孝)
                    :possessor (s3w / 女性))
                :aspect habitual))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3o / country
                :name (s3n / name :op1 "中国"))
            :temporal (s3e / 时代
                :mod (s3f / 封建)))
        :ARG1 (s3a / and
            :op1 (s3c / 贞操
                :possessor (s3w2 / 妇女))
            :op2 (s3d / 孝义))
        :mod (s3v / 非常)
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG2 (s4t / 牌坊
            :example (s4a / and
                :op1 (s4a1 / 贞节)
                :op2 (s4a2 / 贞寿)
                :op3 (s4a3 / 贞烈)
                :op4 (s4a4 / 节孝)
                :op5 (s4a5 / 节烈)
                :op6 (s4a6 / 等)))
        :mod (s4y / 亦)
        :aspect performance)
    :ARG2 (s4d / 不同-01
        :ARG0 (s4s / 事迹
            :mod (s4g / 生平)
            :possessor (s4r / 人士
                :mod (s4e / 每个)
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
            :mod (s5y / 旌表)
            :mod (s5x / 贞节))
        :temporal (s5q / 早于
            :op1 (s5qin / 秦代))
        :mod (s5j / 就)
        :mod (s5k / 已经)
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5t / 追溯-02
            :ARG0 (s5r / 记载
                :ARG0-of (s5v / 有关-01
                    :ARG2 (s5p / 牌坊
                        :mod (s5m / 贞孝)
                        :mod (s5m2 / 节烈)))
                :ARG1-of (s5d / have-degree-91
                    :ARG2 (s5zao / 早)
                    :ARG3 (s5zui / 最)))
            :ARG1 (s5ming / 明代)
            :mod (s5ze / 则)
            :aspect state)
        :op2 (s5g / 得到-01
            :ARG0 s5p
            :ARG1 (s5f / 保证-01
                :mod (s5fa / 法制)
                :aspect state)
            :temporal (s5n / 年间
                :op1 (s5ming2 / 明代))
            :mod (s5y2 / 亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6d / 代
        :mod (s6e / 明清)
        :quant 2)
    :place (s6o / country
        :name (s6n / name :op1 "中国"))
    :place (s6g / 各地)
    :manner (s6a / 大肆)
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
    :ARG2 (s7f / 方法
        :quant 1
        :unit (s7u / 种)
        :mod (s7w / 其中)
        :part-of (s7f2 / 方法
            :quant 3
            :unit (s7u2 / 种)
            :purpose (s7e / 表扬-01
                :ARG0 (s7c / 朝廷)
                :ARG1 (s7j / 旌表
                    :mod (s7k / 贞节))
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :mod (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8o / country
            :name (s8n / name :op1 "中国"))
        :place (s8g / 各地)
        :aspect performance)
    :ARG2 (s8a / 达不到-01
        :ARG0 s8d
        :ARG1 (s8e / 效果
            :mod (s8f / 彰显-01
                :ARG1 (s8y / and
                    :op1 (s8y1 / 守节)
                    :op2 (s8y2 / 守孝))
                :aspect state))
        :cause (s8l / 有限-01
            :ARG0 (s8c / 数目
                :possessor (s8b / 银两
                    :ARG1-of (s8k / 拨发-01
                        :purpose (s8m / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :temporal (s8z / 最后)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9y / 旌表
        :mod (s9x / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9c / country
                :name (s9m / name :op1 "中华民国"))
            :aspect performance))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10c / 冲击-01
        :ARG1 (s10x / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10y / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10e / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10z / 贞节)
                    :aspect habitual)
                :aspect habitual)
            :mod (s10j / 即))
        :cause (s10d / 倡议
            :ARG1 (s10a / and
                :op1 (s10l / 解放-01
                    :ARG1 (s10w2 / 女性)
                    :aspect performance)
                :op2 (s10p / 平等
                    :ARG0 (s10nn / 男女)))
            :ARG1-of (s10h / 引发-01
                :ARG0 (s10k / 运动
                    :mod (s10m / 新文化))
                :aspect performance))
        :temporal (s10t / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11y / 旌表
        :mod (s11x / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12g / government-organization
        :name (s12n / name :op1 "湖南省" :op2 "衡阳县" :op3 "文物局")
        :place (s12c / country
            :name (s12cn / name :op1 "中华" :op2 "人民" :op3 "共和国")))
    :ARG1 (s12p / 牌坊
        :quant 1
        :unit (s12u / 座)
        :mod (s12z / 最后)
        :mod (s12x / 现存)
        :ARG1-of (s12k / 考证-01
            :ARG1 (s12t / 时间)
            :aspect state)
        :mod (s12m / 贞孝)
        :mod (s12m2 / 节烈)
        :place (s12o / country
            :name (s12on / name :op1 "中国")))
    :manner (s12a / 考查-01
        :aspect performance)
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :mod (s13z / 这座))
        :ARG1 (s13v / city-district
            :name (s13vn / name :op1 "柳树" :op2 "村")
            :part-of (s13t / city-district
                :name (s13tn / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13g / 该))))
        :aspect state)
    :op2 (s13b / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13h / 寡妇
            :mod (s13s / 守节)
            :ARG1-of (s13i / identity-91
                :ARG2 (s13r / individual-person
                    :name (s13rn / name :op1 "廖黄氏"))
                :aspect state))
        :temporal (s13y / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14u / 上
            :op1 (s14p / 牌坊))
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :mod (s14j / 节励)
            :mod (s14j2 / 松筠)
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-91
                        :ARG2 (s14c / country
                            :name (s14cn / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14e / 大)
                            :ord (s14o / ordinal-entity :value 2))))
                :aspect performance))
        :ARG2 (s14v / 上
            :op1 s14s)
        :mod (s14y / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01
        :ARG0 (s15x / 形式
            :mod (s15j / 建筑))
        :cause (s15q / 地区
            :quant (s15g / 各))
        :mod (s15l / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 (s15im / implicit-argument)
            :ARG2 (s15f / 形式
                :mod (s15p / 牌楼))
            :frequency (s15y / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15f2 / 形式
                :mod (s15m / 墓碑))
            :mod (s15z / 则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :ARG1-of (s16y / 用-01
                :frequency (s16c / 常)
                :place (s16s / 上面)
                :aspect habitual))
        :ARG2 (s16e / and
            :op1 (s16w / 钦旌节孝)
            :op2 (s16x / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG0 (s16q / 其下)
            :ARG1 (s16r / 事迹
                :mod (s16t / 资料)
                :possessor (s16f / 节妇))
            :aspect state)
        :op2 (s16k / 附-01
            :ARG1 (s16l / 诗句
                :mod (s16m / 对联)
                :mod (s16n / 相关))
            :ARG2 (s16v / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17m / 须-01
    :ARG0 (s17p / 牌坊
        :mod (s17q / 贞孝节烈))
    :ARG1 (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17z / 准许-01
            :ARG0 (s17g / 官方)
            :aspect performance)
        :purpose (s17x / 兴建-01
            :ARG1 s17p
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18d / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造-01
                :aspect process))
        :aspect state)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18t / 督抚
            :mod (s18z / 直省))
        :temporal (s18h / 后
            :op1 (s18c2 / 查访-01
                :ARG0 s18g
                :aspect performance))
        :aspect performance)
    :op3 (s18q / 奏请-01
        :ARG0 s18g
        :ARG1 (s18y / 旌表)
        :temporal (s18h2 / 后
            :op1 (s18s / 上报-01
                :ARG0 s18g
                :ARG2 (s18l / government-organization
                    :name (s18ln / name :op1 "礼部"))
                :aspect performance))
        :temporal (s18r / 然后)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19z / 政府)
        :ARG1 (s19b / and
            :op1 (s19j / 建-01
                :ARG0 (s19w / and
                    :op1 (s19r / 人
                        :ARG1-of (s19f / 褒扬-01
                            :ARG0 (s19x / 旌表
                                :mod (s19t / 贞节))
                            :aspect performance))
                    :op2 (s19k / 家属)
                    :op3 (s19h / 同乡))
                :ARG1 (s19p / 坊)
                :affectee (s19i / thing
                    :refer-person 3rd
                    :refer-number singular)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19w
                :ARG1 (s19c / 碑)
                :aspect performance))
        :temporal (s19e / 时期
            :op1 (s19g / government-organization
                :name (s19n / name :op1 "北洋" :op2 "政府")))
        :aspect habitual)
    :op2 (s19m / 撰-00
        :ARG0 (s19o / 官员
            :mod (s19d / 地方))
        :ARG1 (s19q / 碑文)
        :manner (s19v / 亲)
        :mod (s19u / 亦)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20e / have-example-91
    :ARG1 (s20ip / implicit-predicate)
    :ARG2 (s20w / 撰写-01
        :ARG0 (s20h / individual-person
            :name (s20hn / name :op1 "黄绶")
            :ARG1-of (s20r / have-org-role-91
                :ARG2 (s20g / government-organization
                    :name (s20gn / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20z / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20k / 寡妇
            :ARG1-of (s20i / identity-91
                :ARG2 (s20n / individual-person
                    :name (s20nn / name :op1 "牛萧福贞"))
                :aspect state)
            :ARG0-of (s20s / 死-01
                :manner (s20c / 惨)
                :place (s20d / city
                    :name (s20dn / name :op1 "成都"))
                :aspect performance))
        :temporal (s20t / date-entity
            :year 13
            :month 11
            :era (s20m / 民国))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21l / local-region
            :name (s21ln / name :op1 "台金" :op2 "地区"))
        :ARG2 (s21p / 牌坊
            :quant (s21q / 至少 :op1 10)
            :unit (s21u / 座)
            :mod (s21m / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21b / 列为-01
        :ARG1 (s21j / building
            :name (s21jn / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :mod (s21w / 其中)
            :ARG0-of (s21y / 位于-01
                :ARG1 (s21c / county
                    :name (s21cn / name :op1 "金门"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21d / 国定))
        :mod (s21k / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22o / 其他)
        :mod (s22y / 有名)
        :mod (s22m / 贞孝)
        :mod (s22m2 / 节烈))
    :ARG1 (s22a / and
        :op1 (s22j / building
            :name (s22jn / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22dn / name :op1 "大甲区")
                    :part-of (s22c / city
                        :name (s22cn / name :op1 "台中市")))
                :aspect state))
        :op2 (s22k / building
            :name (s22kn / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22x / 位于-01
                :ARG1 (s22q / park
                    :name (s22qn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :place (s22t / city
                        :name (s22tn / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23b / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23nn / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23c / contrast-91
        :op1 (s23e / exist-91
            :ARG1 (s23x / city
                :name (s23xn / name :op1 "厦门")
                :place (s23f / province
                    :name (s23fn / name :op1 "福建省")))
            :ARG2 (s23p / 牌坊
                :quant 11
                :unit (s23u / 座)
                :mod (s23z / 总共)
                :mod (s23m / 贞孝)
                :mod (s23m2 / 节烈))
            :temporal (s23w / 现在)
            :mod (s23h / 还)
            :aspect state)
        :op2 (s23e2 / exist-91
            :ARG1 (s23y / province
                :name (s23yn / name :op1 "湖南省"))
            :ARG2 (s23p2 / 牌坊
                :quant (s23q / 至少 :op1 1)
                :unit (s23u2 / 座))
            :mod (s23g / 则)
            :aspect state))
    :temporal (s23d / date-entity :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-02
    :ARG0 (s24s / 社会
        :mod (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24m / 贞节))
            :ARG1 (s24z / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24f / 社会
                    :mod (s24g / 封建)))
            :aspect state))
    :manner (s24u / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-02
    :ARG0 (s25x / 学者
        :mod (s25m / 现代)
        :quant (s25y / 有))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 牌坊
                :mod (s25q / 贞节))
            :ARG2 (s25g / 工具
                :purpose (s25c / 炫耀-01
                    :ARG0 (s25d / 人家
                        :mod (s25e / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25h / 地位
                        :mod (s25j / 显赫)
                        :possessor s25d)
                    :aspect habitual))
            :mod (s25k / 其实)
            :aspect state)
        :op2 (s25n / 关怀-01
            :ARG0 s25d
            :ARG1 (s25w / 妇女
                :ARG0-of (s25s / 守节-01
                    :aspect state))
            :mod (s25z / 真正)
            :polarity -
            :aspect state))
    :mod (s25t / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s4q)
               (document-creation-time :before s5e)
               (s5e :after s5t)
               (s5t :overlap s5g)
               (document-creation-time :before s6b)
               (document-creation-time :before s7b)
               (document-creation-time :before s8s)
               (s8a :before s8s)
               (document-creation-time :before s9b)
               (s9b :after s9s)
               (s9s :after s10c)
               (s10c :after s11z)
               (s11z :after s11f)
               (s11f :after s12f)
               (document-creation-time :before s13b)
               (document-creation-time :overlap s13w)
               (document-creation-time :before s14f)
               (s14f :overlap s14k)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s17m)
               (document-creation-time :overlap s18k)
               (s18k :after s18c2)
               (s18c2 :after s18b)
               (s18b :after s18s)
               (s18s :after s18q)
               (document-creation-time :before s19y)
               (s19y :overlap s19m)
               (document-creation-time :before s20w)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21b)
               (document-creation-time :overlap s22b)
               (document-creation-time :before s23b)
               (s23b :contained s23d)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s25r))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3b)
            (author :full-affirmative s4q)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5g)
            (author :full-affirmative s6b)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7e)
            (author :full-affirmative s8s)
            (author :full-affirmative s8a)
            (author :full-affirmative s8l)
            (author :full-affirmative s8k)
            (author :full-affirmative s8m)
            (author :full-affirmative s9s)
            (author :full-affirmative s9b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10y)
            (author :full-affirmative s10e)
            (author :full-affirmative s10l)
            (author :full-affirmative s10h)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12a)
            (author :full-affirmative s13w)
            (author :full-affirmative s13b)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :full-affirmative s16y)
            (author :neutral-affirmative s16j)
            (author :neutral-affirmative s16k)
            (author :full-affirmative s17p)
            (s17p :full-affirmative s17m)
            (s17m :unspecified s17d)
            (s17d :unspecified s17x)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18c2)
            (author :full-affirmative s18q)
            (author :full-affirmative s18s)
            (author :full-affirmative s19y)
            (author :full-affirmative s19j)
            (author :full-affirmative s19l)
            (author :full-affirmative s19m)
            (author :full-affirmative s19f)
            (author :full-affirmative s20w)
            (author :full-affirmative s20s)
            (author :full-affirmative s21e)
            (author :full-affirmative s21y)
            (author :full-affirmative s21b)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w)
            (author :full-affirmative s22x)
            (author :full-affirmative s23b)
            (author :full-affirmative s23e)
            (author :full-affirmative s23e2)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-affirmative s25c)
            (author :full-negative s25n)
            (author :full-affirmative s25s))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s17p)
            (s5y :same-entity s7j)
            (s7j :same-entity s9y)
            (s9y :same-entity s11y)
            (s7d :same-entity s8d)
            (s9g :same-entity s19g)
            (s24p :same-entity s25p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1m1 / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1z / 牌坊
            :quant 1
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :temporal (s1o / 古代)
            :place (s1k / country
                :name (s1n / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m1 / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :cause (s2z / 制度
                :mod (s2m3 / 贞节)
                :mod (s2m4 / 旌表)
                :possessor (s2s / 社会
                    :mod (s2f / 封建)
                    :place (s2k / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m1 / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3m3 / 守节)
                    :mod (s3m4 / 守孝)
                    :possessor (s3w / 女性))
                :aspect habitual))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :mod (s3m5 / 中国)
            :temporal (s3t / 时代
                :mod (s3f / 封建)))
        :ARG1 (s3a / and
            :op1 (s3c / 贞操
                :possessor (s3w2 / 妇女))
            :op2 (s3y / 孝义))
        :mod (s3e / 非常)
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m1 / 贞孝节烈))
        :ARG2 (s4r / 牌坊
            :example (s4a / and
                :op1 (s4e1 / 贞节)
                :op2 (s4e2 / 贞寿)
                :op3 (s4e3 / 贞烈)
                :op4 (s4e4 / 节孝)
                :op5 (s4e5 / 节烈)
                :op6 (s4e6 / 等)))
        :mod (s4y / 亦)
        :aspect state)
    :ARG2 (s4d / 不同-01
        :ARG0 (s4s / 事迹
            :mod (s4g / 生平)
            :possessor (s4o / 人士
                :mod (s4m / 每个)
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
            :mod (s5m1 / 旌表)
            :mod (s5m2 / 贞节))
        :temporal (s5t / 早于
            :op1 (s5q / 秦代))
        :mod (s5j / 就)
        :mod (s5y / 已经)
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5c / 追溯-02
            :ARG0 (s5r / 记载
                :ARG0-of (s5v / 有关-01
                    :ARG2 (s5p / 牌坊
                        :mod (s5m3 / 贞孝)
                        :mod (s5m4 / 节烈)))
                :ARG1-of (s5h / have-degree-91
                    :ARG2 (s5w / 早)
                    :ARG3 (s5u / 最)))
            :ARG1 (s5m / 明代)
            :mod (s5x / 则)
            :aspect state)
        :op2 (s5d / 得到-01
            :ARG0 s5p
            :ARG1 (s5g / 保证-01
                :ARG0 (s5f / 法制)
                :aspect state)
            :temporal (s5n / 年间
                :op1 (s5k / 明代))
            :mod (s5y2 / 亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 代
        :quant 2
        :mod (s6q / 明清))
    :place (s6g / 各地
        :place (s6c / country
            :name (s6n / name :op1 "中国")))
    :manner (s6d / 大肆)
    :aspect process)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod (s7m1 / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m2 / 贞孝)
                :mod (s7m3 / 节烈)))
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7f / 方法
        :quant 3
        :unit (s7u / 种)
        :mod (s7o / 其中)
        :purpose (s7c / 表扬-01
            :ARG0 (s7h / 朝廷)
            :ARG1 (s7z / 旌表
                :mod (s7m4 / 贞节))
            :aspect habitual))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8g / 当局
            :mod (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8d / 各地
            :place (s8c / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8a / 达不到-00
        :ARG0 s8g
        :ARG1 (s8e / 效果
            :ARG0-of (s8f / 彰显-01
                :ARG1 (s8k / and
                    :op1 (s8m1 / 守节)
                    :op2 (s8m2 / 守孝))))
        :cause (s8y / 有限-01
            :ARG0 (s8z / 数目
                :mod (s8x / 银两
                    :ARG1-of (s8b / 拨发-01
                        :purpose (s8r / 建-01
                            :ARG1 (s8p / 牌坊))))))
        :temporal (s8t / 最后)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9z / 旌表
        :mod (s9m / 贞节))
    :mod (s9r / 仍)
    :temporal (s9t / 后
        :op1 (s9j / 建立-01
            :ARG1 (s9c / country
                :name (s9n2 / name :op1 "中华民国"))))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10c / 冲击-01
        :ARG1 (s10x / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10y / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10h / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10z / 贞节))))
        :cause (s10q / 倡议
            :topic (s10a / and
                :op1 (s10j / 解放
                    :mod (s10w2 / 女性))
                :op2 (s10p / 平等
                    :mod (s10m / 男女)))
            :ARG1-of (s10i / 引发-01
                :ARG0 (s10e / event
                    :name (s10n / name :op1 "新文化" :op2 "运动"))))
        :mod (s10k / 即)
        :temporal (s10t / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11z / 旌表
        :mod (s11m / 贞节))
    :temporal (s11t / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect process))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12o / organization
        :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
    :ARG1 (s12p / 牌坊
        :quant 1
        :unit (s12u / 座)
        :mod (s12m1 / 贞孝)
        :mod (s12m2 / 节烈)
        :mod (s12x / 现存)
        :ARG1-of (s12k / 考证-01
            :ARG2 (s12s / 时间))
        :ARG1-of (s12h / have-degree-91
            :ARG2 (s12w / 后)
            :ARG3 (s12z / 最))
        :place (s12c / country
            :name (s12n2 / name :op1 "中国")))
    :manner (s12q / 考查-01
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :mod (s13m / 这座))
        :ARG1 (s13c / city-district
            :name (s13n / name :op1 "柳树" :op2 "村")
            :place (s13d / city-district
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :place (s13x / 县
                    :mod (s13y / 该))))
        :aspect state)
    :op2 (s13b / 建-01
        :ARG0 (s13v / 村民
            :mod (s13l / 当地))
        :ARG1 s13p
        :affectee (s13o / individual-person
            :name (s13n3 / name :op1 "廖黄氏")
            :ARG1-of (s13i / identity-91
                :ARG2 (s13k / 寡妇
                    :ARG0-of (s13s / 守节-00))))
        :temporal (s13t / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14j / 石匾)
        :ARG2 (s14u / 上
            :op1 (s14p / 牌坊))
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :ARG1-of (s14i / identity-91
                :ARG2 (s14e / string-entity
                    :value "节励松筠"))
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-91
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14g / 总统
                            :mod (s14d / 大)
                            :ord (s14o / ordinal-entity :value 2))))))
        :ARG2 (s14u2 / 上
            :op1 s14j)
        :mod (s14m / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01
        :ARG0 (s15x / 形式
            :mod (s15j / 建筑))
        :cause (s15g / 地区
            :mod (s15m / 各))
        :mod (s15l / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15x
            :ARG2 (s15p / 形式
                :mod (s15q / 牌楼))
            :frequency (s15y / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15z / 牌坊
                :quant (s15s / 少数))
            :ARG2 (s15k / 形式
                :mod (s15u / 墓碑))
            :mod (s15w / 则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :mod (s16c / 常用)
            :place (s16s / 上面))
        :ARG2 (s16e / and
            :op1 (s16t / string-entity
                :value "钦旌节孝")
            :op2 (s16u / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16y / and
                :op1 (s16f / 节妇)
                :op2 (s16r / 资料)
                :op3 (s16q / 事迹))
            :place (s16x / 其下)
            :aspect state)
        :op2 (s16k / 附-01
            :ARG1 (s16w / and
                :op1 (s16h / 对联
                    :mod (s16m / 相关))
                :op2 (s16g / 诗句))
            :place (s16l / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17x / 须-01
    :ARG0 (s17p / 牌坊
        :mod (s17m / 贞孝节烈))
    :ARG1 (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17z / 准许-01
            :ARG0 (s17g / 官方))
        :purpose (s17b / 兴建-01
            :ARG1 s17p
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18m / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造-01))
        :aspect habitual)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18d / 督抚
            :mod (s18z / 直省))
        :temporal (s18t / 后
            :op1 (s18q / 查访-01
                :ARG0 s18g
                :aspect performance))
        :aspect habitual)
    :op3 (s18f / 奏请-00
        :ARG0 s18g
        :ARG1 (s18x / 旌表)
        :ARG2 (s18l / government-organization
            :name (s18n / name :op1 "礼部"))
        :manner (s18s / 上报-01
            :ARG0 s18g
            :aspect performance)
        :temporal (s18r / 然后)
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19a2 / and
            :op1 (s19r / 人
                :ARG1-of (s19b / 褒扬-01)
                :mod (s19z / 旌表
                    :mod (s19m / 贞节)))
            :op2 (s19j / 家属)
            :op3 (s19t / 同乡))
        :ARG2 (s19e / and
            :op1 (s19f / 建-01
                :ARG0 s19a2
                :ARG1 (s19k / 坊))
            :op2 (s19h / 立-01
                :ARG0 s19a2
                :ARG1 (s19i / 碑)))
        :temporal (s19s / 时期
            :mod (s19n / government-organization
                :name (s19n2 / name :op1 "北洋" :op2 "政府")))
        :aspect habitual)
    :op2 (s19u / 撰-00
        :ARG0 (s19o / 官员
            :mod (s19d / 地方))
        :ARG1 (s19w / 碑文)
        :manner (s19q / 亲)
        :mod (s19c / 亦)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20e / have-example-91
    :ARG1 (s20p / implicit-predicate)
    :ARG2 (s20w / 撰写-01
        :ARG0 (s20h / individual-person
            :name (s20n / name :op1 "黄绶")
            :ARG1-of (s20r / have-org-role-91
                :ARG2 (s20o / organization
                    :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20j / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20k / individual-person
            :name (s20n3 / name :op1 "牛萧福贞")
            :ARG1-of (s20i / identity-91
                :ARG2 (s20d / 寡妇
                    :ARG0-of (s20s / 死-01
                        :place (s20c / city
                            :name (s20n4 / name :op1 "成都"))
                        :manner (s20m / 惨)))))
        :temporal (s20t / date-entity
            :era (s20q / 民国)
            :year 13
            :month 11)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21l / local-region
            :name (s21n / name :op1 "台金"))
        :ARG2 (s21p / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21m1 / 至少)
            :mod (s21m2 / 贞孝)
            :mod (s21m3 / 节烈))
        :aspect state)
    :op2 (s21b / 列为-01
        :ARG1 (s21x / building
            :name (s21n2 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :mod (s21o / 其中)
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n3 / name :op1 "金门"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21d / 国定))
        :mod (s21y / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22o / 其他)
        :mod (s22y / 有名)
        :mod (s22m1 / 贞孝)
        :mod (s22m2 / 节烈))
    :ARG1 (s22a / and
        :op1 (s22x / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22n2 / name :op1 "大甲区")
                    :place (s22c / city
                        :name (s22n3 / name :op1 "台中")))
                :aspect state))
        :op2 (s22z / building
            :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22v / 位于-01
                :ARG1 (s22k / park
                    :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :place (s22t / city
                        :name (s22n6 / name :op1 "台北")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :op1 (s23e / exist-91
        :ARG1 (s23x / city
            :name (s23n / name :op1 "厦门")
            :place (s23f / province
                :name (s23n2 / name :op1 "福建")))
        :ARG2 (s23p / 牌坊
            :quant 11
            :unit (s23u / 座)
            :mod (s23m / 总共)
            :mod (s23m1 / 贞孝)
            :mod (s23m2 / 节烈))
        :temporal (s23t / 现在)
        :mod (s23j / 还)
        :source (s23r / 报道-01
            :ARG0 (s23w / newspaper
                :name (s23n3 / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity
                :year 2013)
            :aspect performance)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23h / province
            :name (s23n4 / name :op1 "湖南"))
        :ARG2 (s23q / 牌坊
            :quant 1
            :unit (s23u2 / 座)
            :mod (s23m3 / 至少))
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
                :mod (s24m2 / 贞节))
            :ARG1 (s24f / 自由
                :possessor (s24w / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24z / 糟粕
                :possessor (s24k / 社会
                    :mod (s24g / 封建)))
            :aspect state))
    :manner (s24u / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代)
        :quant (s25y / 有))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 牌坊
                :mod (s25m2 / 贞节))
            :ARG2 (s25g / 工具
                :purpose (s25c / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25d / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25t / 地位
                        :mod (s25n / 显赫)
                        :possessor s25h)))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25k / 关怀-01
            :ARG0 s25h
            :ARG1 (s25w / 妇女
                :ARG0-of (s25j / 守节-00))
            :polarity -
            :mod (s25z / 真正)
            :aspect state))
    :mod (s25v / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s4q)
               (document-creation-time :before s5e)
               (s5e :before s5c)
               (s5c :after s5d)
               (document-creation-time :before s6x)
               (s5d :after s6x)
               (document-creation-time :before s7b)
               (s6x :after s7b)
               (document-creation-time :before s8s)
               (s7b :after s8s)
               (document-creation-time :before s9s)
               (s8s :after s9s)
               (s9s :before s9j)
               (document-creation-time :before s10c)
               (s9s :after s10c)
               (document-creation-time :before s11f)
               (s11f :before s11e)
               (s10c :after s11f)
               (document-creation-time :before s12f)
               (s12f :overlap s12q)
               (s12d :contained s12f)
               (document-creation-time :before s12d)
               (s11f :after s12f)
               (document-creation-time :before s13b)
               (s13t :contained s13b)
               (document-creation-time :before s13t)
               (document-creation-time :overlap s13w)
               (document-creation-time :overlap s14f)
               (document-creation-time :overlap s14k)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16k)
               (document-creation-time :overlap s17x)
               (document-creation-time :overlap s18k)
               (document-creation-time :overlap s18b)
               (document-creation-time :overlap s18f)
               (document-creation-time :before s19y)
               (document-creation-time :before s19u)
               (document-creation-time :before s20w)
               (s20t :contained s20w)
               (document-creation-time :before s20t)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21b)
               (document-creation-time :overlap s22b)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23e2)
               (document-creation-time :before s23r)
               (s23d :contained s23r)
               (document-creation-time :before s23d)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s24i)
               (document-creation-time :overlap s25r)
               (document-creation-time :overlap s25i)
               (document-creation-time :overlap s25k))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3b)
            (author :full-affirmative s4q)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5c)
            (author :full-affirmative s5d)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7c)
            (author :full-affirmative s8s)
            (author :full-affirmative s8a)
            (author :full-affirmative s8y)
            (author :full-affirmative s8f)
            (author :full-affirmative s9s)
            (author :full-affirmative s9j)
            (author :full-affirmative s10c)
            (author :full-affirmative s10y)
            (author :full-affirmative s10h)
            (author :full-affirmative s10i)
            (author :full-affirmative s11f)
            (author :full-affirmative s11e)
            (author :full-affirmative s12f)
            (author :full-affirmative s12q)
            (author :full-affirmative s13w)
            (author :full-affirmative s13b)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :neutral-affirmative s16k)
            (author :full-affirmative s17x)
            (s17x :unspecified s17d)
            (s17d :unspecified s17b)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s18f)
            (author :full-affirmative s18s)
            (author :full-affirmative s19y)
            (author :full-affirmative s19f)
            (author :full-affirmative s19h)
            (author :full-affirmative s19u)
            (author :full-affirmative s20w)
            (author :full-affirmative s20s)
            (author :full-affirmative s21e)
            (author :full-affirmative s21b)
            (author :full-affirmative s21w)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w)
            (author :full-affirmative s22v)
            (author :full-affirmative s23e)
            (author :full-affirmative s23e2)
            (author :full-affirmative s23r)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-negative s25k)
            (author :full-affirmative s25c))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s13p)
            (s13p :same-entity s17p)
            (s9z :same-entity s11z)
            (s9g :same-entity s19n)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :possessor 社会; 衍生-01 :aspect state; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 守节; 行为 :mod 守孝; 行为 :possessor 女性; 表扬-01 :aspect habitual; identity-91 :mod 则; 则; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 社会 :temporal 时代 ... (3 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个 ... (4 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; and :op6 等; 等; 区分-02 :mod 亦; 区分-02 :aspect performance; have-cause-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :mod 每个 ... (4 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早 ... (10 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 有关-01 :ARG0 记载; 有关-01 ... (23 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 代; 代 :mod 明清; 代 :quant 2; 兴建-01 :place country
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三" ... (1 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 1; 方法 :unit 种; 种; 方法 :mod 其中 ... (6 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01; 达到-01 :ARG1 效果 ... (4 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 各地; 各地; have-cause-91 :ARG2 达不到-01; 达不到-01; 达不到-01 :ARG0 当局; 达不到-01 :ARG1 效果; 效果 :mod 彰显-01; 彰显-01 :aspect state; 达不到-01 :cause 有限-01; 数目 :possessor 银两; 建-01 :aspect performance; 达不到-01 :temporal 最后; 达不到-01 :aspect performance ... (1 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect process
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; 引发-01 :ARG1 解放-01; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and; and :op1 平等-01 ... (6 more)
  you have, the gold does not: but-91 :ARG1 冲击-01; 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 恪守-01 :aspect habitual; 要求-02 :aspect habitual; 习惯 :mod 即; 即; 冲击-01 :cause 倡议; 倡议; 倡议 :ARG1 and; and :op2 平等; 平等; 平等 :ARG0 男女; 引发-01 :ARG1 倡议 ... (1 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod and; and ... (10 more)
  you have, the gold does not: name :op1 "湖南省"; name :op2 "衡阳县"; name :op3 "文物局"; government-organization :place country; country; country :name name; name; 牌坊 :quant 1; 牌坊 :mod 现存; 现存; 考证-01 :ARG1 牌坊; 考证-01 :aspect state; 牌坊 :mod 贞孝; 贞孝 ... (14 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇 ... (9 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这座; 这座; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "柳树"; name :op2 "村"; city-district :part city-district; city-district; city-district :name name; name :op1 "台源"; name :op2 "镇"; 县 :part city-district ... (13 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二 ... (8 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 上; 上 :op1 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :mod 节励; 节励; 字 :mod 松筠; 松筠; 题写-01 :ARG1 字 ... (14 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 地区; 不同-01 :mod 略; 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :frequency 一般 ... (3 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or ... (17 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 用-01 :ARG1 字; 用-01; 用-01 :frequency 常; 常; 用-01 :place 上面; 用-01 :aspect habitual; identity-91 :ARG2 and; and :op1 钦旌节孝; and :op2 等; 等; and :op2 or; or :op1 记载-01 ... (10 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能
  you have, the gold does not: 须-01; 须-01 :ARG0 牌坊; 须-01 :ARG1 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 得到-01 :purpose 兴建-01; 须-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00; 奏请-00 :ARG1 旌表; 奏请-00 :aspect performance ... (2 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect process; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 奏请-01; 奏请-01; 奏请-01 :ARG0 官; 奏请-01 :ARG1 旌表; 奏请-01 :temporal 后; 后; 后 :op1 上报-01 ... (4 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 建坊-00 :affectee 人 ... (10 more)
  you have, the gold does not: and :op1 允许-01; and :op1 建-01; 建-01; 建-01 :ARG0 and; 褒扬-01 :ARG0 旌表; 建-01 :ARG1 坊; 坊; 建-01 :affectee thing; thing; thing :refer-person 3rd; thing :refer-number singular; 建-01 :aspect performance; and :op2 立-01; 立-01 :ARG0 and ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国 ... (4 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; 撰写-01 :affectee 寡妇; identity-91 :ARG1 寡妇; identity-91; identity-91 :ARG2 individual-person; identity-91 :aspect state; 死-01 :ARG0 寡妇; 死-01; 死-01 :manner 惨 ... (8 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name ... (1 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; 牌坊 :quant 至少; 至少 :op1 10; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; building :mod 其中 ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (9 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (10 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; name :op1 "厦门市"; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03 ... (11 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 contrast-91; contrast-91; contrast-91 :op1 exist-91; exist-91; exist-91 :ARG1 city; name :op1 "厦门"; city :place province; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; contrast-91 :op2 exist-91 ... (12 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01; 认为-01 :ARG0 社会; 认为-01 :ARG1 and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍; 认为-01 :aspect state
  you have, the gold does not: 认为-02; 认为-02 :ARG0 社会; 认为-02 :ARG1 and; and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建; 认为-02 :manner 普遍; 认为-02 :aspect state
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01; 认为-01 :ARG0 学者; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01 ... (6 more)
  you have, the gold does not: 认为-02; 认为-02 :ARG0 学者; 学者 :quant 有; 有; 认为-02 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect habitual ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (115 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :after 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (牌坊(s4) :same-entity 牌坊(s6)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (旌表(s5) :same-entity 旌表(s7)); (document-creation-time :before 设立-01(s8)); (达不到-01(s8) :before 设立-01(s8)); (author :full-affirmative 达不到-01(s8)); (author :full-affirmative 拨发-01(s8)); (author :full-affirmative 建-01(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (当局(s7) :same-entity 当局(s8)); (document-creation-time :before 建立-01(s9)); (旌表(s7) :same-entity 旌表(s9)); (实行-01(s9) :after 冲击-01(s10)); (冲击-01(s10) :after 执政-01(s11)) ... (49 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :possessor 社会; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; country; country :name name; name; name :op1 "中国"; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and ... (4 more)
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 守节; 行为 :mod 守孝; 行为 :possessor 女性; 表扬-01 :aspect habitual; identity-91 :mod 则; 则; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 社会 :mod 中国 ... (5 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个 ... (4 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; and :op6 等; 等; 区分-02 :mod 亦; 区分-02 :aspect state; have-cause-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :mod 每个 ... (4 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早 ... (10 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 有关-01 :ARG0 记载; 有关-01 ... (23 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 各地 :part country; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 2; 代 :mod 明清; 各地 :place country; 兴建-01 :aspect process
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 3; 方法 :unit 种; 种; 方法 :mod 其中 ... (2 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 建-01 :aspect process; 拨发-01 :aspect performance; 有限-01 :temporal 最后; 有限-01 :aspect state; consecutive :ARG2 达到-01 ... (6 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 各地; 各地; 各地 :place country; have-cause-91 :ARG2 达不到-00; 达不到-00; 达不到-00 :ARG0 当局; 达不到-00 :ARG1 效果; 彰显-01 :ARG0 效果; 达不到-00 :cause 有限-01; 达不到-00 :temporal 最后; 达不到-00 :aspect performance; have-cause-91 :aspect state
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :aspect performance; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect process
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 引发-01 :ARG0 运动; 运动 ... (15 more)
  you have, the gold does not: but-91 :ARG1 冲击-01; 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 冲击-01 :cause 倡议; 倡议; 倡议 :topic and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议; 引发-01 :ARG0 event ... (8 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect process
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod 最后; 最后 ... (13 more)
  you have, the gold does not: 发现-01 :ARG0 organization; organization; organization :name name; 牌坊 :quant 1; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 现存; 现存; 考证-01 :ARG1 牌坊; 考证-01 :ARG2 时间; have-degree-91 :ARG1 牌坊; have-degree-91 ... (16 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇 ... (10 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这座; 这座; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "柳树"; name :op2 "村"; city-district :place city-district; city-district; city-district :name name; name :op1 "台源"; name :op2 "镇"; city-district :place 县 ... (13 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二 ... (9 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 上; 上 :op1 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; identity-91 :ARG1 字; identity-91; identity-91 :ARG2 string-entity; string-entity; string-entity :value "节励松筠" ... (15 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 地区; 地区 :mod 各; 不同-01 :mod 略; 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :frequency 一般 ... (6 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (18 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 and; and :op1 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 等; 等; and :op2 or; or :op1 记载-01; and ... (13 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: 须-01; 须-01 :ARG0 牌坊; 须-01 :ARG1 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 得到-01 :purpose 兴建-01; 须-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; 上报-01 :purpose 奏请-00 ... (3 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 报告-01 :aspect habitual; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG2 government-organization; 奏请-00 :manner 上报-01; 上报-01 :ARG0 官; 奏请-00 :temporal 然后 ... (2 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01 ... (11 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; and :op2 立-01; 立-01 :ARG0 and; 立-01 :ARG1 碑; 碑; 允许-01 :temporal 时期; 时期 ... (5 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国; 民国 :year 十三; 十三; 民国 :month 十一 ... (1 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; have-org-role-91 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 死-01 :ARG0 寡妇; 死-01; 死-01 :place city; 死-01 :manner 惨; 惨; 撰写-01 :temporal date-entity; date-entity ... (3 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; building :mod 其中; 其中; 位于-01 :ARG0 building; name ... (2 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; name :op1 "台中市" ... (11 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city-district :place city; name :op1 "台中"; 位于-01 :aspect state; and :op2 building; building ... (12 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op1 "福建省"; name :op2 city; name :op1 "厦门市"; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state ... (11 more)
  you have, the gold does not: contrast-91; contrast-91 :op1 exist-91; exist-91; exist-91 :ARG1 city; city :place province; name :op1 "福建"; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; name :op1 "厦门"; 报道-01 :temporal date-entity ... (12 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建; 认为-01 :manner 普遍
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process ... (2 more)
  you have, the gold does not: 学者 :quant 有; 有; 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家 ... (3 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (101 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :before 追溯-02(s5)); (追溯-02(s5) :after 得到-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (得到-01(s5) :after 兴建-01(s6)); (牌坊(s5) :same-entity 牌坊(s6)); (兴建-01(s6) :after 拨发-01(s7)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (拨发-01(s7) :after 设立-01(s8)); (author :full-affirmative 达不到-00(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (设立-01(s8) :after 实行-01(s9)); (实行-01(s9) :before 建立-01(s9)); (实行-01(s9) :after 冲击-01(s10)); (废除-01(s11) :before 执政-01(s11)); (冲击-01(s10) :after 废除-01(s11)) ... (45 more)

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
