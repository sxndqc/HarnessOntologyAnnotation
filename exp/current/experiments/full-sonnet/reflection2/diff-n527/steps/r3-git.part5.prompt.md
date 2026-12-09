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

## Edits so far (most recent last)

- applied add: Both runs wrote have-cause-91 roots where gold has have-reason-91
- applied add: Both runs flattened cause-consequence into consecutive/and
- applied add: Both runs created 创下-01 events for records
- applied add: Run 1 kept 五百年一遇 bare with 形容-01 :manner
- applied modify: Both runs wrote 需要-02 with the stations as needer
- applied modify: Both runs turned 导致 into have-cause-91; gold keeps 导致-01
- applied add: Both runs wrote event for operations and a bare noun for 政变
- applied modify: Gold zh-t0016 writes bare 政府 as a plain node
- applied add: Both runs turned character numerals into digits; gold keeps them as nodes in two docs
- applied add: Both runs used :temporal where gold uses :era
- applied add: Gold zh-t0011 s17 and zh-t0018 s8 have no 须-01; both runs wrote one
- applied add: Both runs invented 北纬/东经 structures; gold uses geographical-coordinate-entity
- applied add: Both runs split subset statements into separate clauses; gold uses include-91
- applied add: Both runs wrote :quant on the event
- applied modify: Both runs wrote :mod (非常) on the verb 看重
- applied add: Both runs typed Hamas as political-organization and dropped 缘故
- applied add: Both runs used have-org-role-92 for 工作 人员
- applied add: Runs split 大饥荒/营养不良 and named 去 冲突 地带
- applied add: Run 2 invented a concept; both runs mishandled dual nationality
- applied add: Run 1 wrote 认为-02 for a clause complement; recurring role and sense slips in zh-t0018

The practice material is given to you in 11 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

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
            :mod (s1m / 收费)
            :place (s1y / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :temporal (s1s / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1d / 设-01
        :ARG1 (s1e / 时段
            :mod (s1f / 节目)
            :medium (s1g / and
                :op1 (s1h / language
                    :name (s1n4 / name :op1 "韩语"))
                :op2 (s1j / language
                    :name (s1n5 / name :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :possessor (s2c / 台
                :mod (s2m / 该))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2d / 大)
                :ARG3 (s2e / 最)))
        :ARG2 (s2k / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2j / identity-91
                :ARG2 (s2p / 子公司
                    :possessor (s2q / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))
                :aspect state))
        :aspect state)
    :op2 (s2s / 设-01
        :ARG1 (s2t / 总部)
        :ARG3 (s2r / city
            :name (s2n3 / name :op1 "列治文")
            :place (s2x / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :place (s2y / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2u / 设-01
        :ARG1 (s2v / 分部)
        :ARG3 (s2w / city
            :name (s2n6 / name :op1 "列治文山")
            :place (s2z / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :place (s2z2 / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / exist-91
        :ARG1 (s3c / 台
            :mod (s3g / 该))
        :ARG2 (s3p / 频道
            :quant 2
            :unit (s3u / 条)
            :ARG1-of (s3i / identity-91
                :ARG2 (s3d / and
                    :op1 (s3m / 频道
                        :mod (s3z / 主)
                        :ARG1-of (s3b / 播放-01
                            :manner (s3h / 标清)
                            :aspect state)
                        :ARG1-of (s3i2 / identity-91
                            :ARG2 (s3t / 台
                                :quant 1)
                            :aspect state))
                    :op2 (s3k / broadcast-program
                        :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG1-of (s3b2 / 播放-01
                            :manner (s3h2 / 高清)
                            :aspect state)))
                :mod (s3f / 分别)
                :aspect state))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3r / 接收-01
        :ARG1 s3m
        :place (s3q / 全国)
        :medium (s3w / and
            :op1 (s3y / 有线电视)
            :op2 (s3y2 / 宽带电视)
            :op3 (s3y3 / 卫星电视))
        :aspect state)
    :op3 (s3v / 播放-01
        :ARG1 s3k
        :place (s3s / 系统
            :mod (s3o / 宽带电视)
            :possessor (s3j / company
                :name (s3n2 / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3l / 初期
            :part-of (s3l2 / 启-01
                :ARG1 (s3l3 / 播-01
                    :aspect performance)
                :aspect performance))
        :mod (s3z2 / 则)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4f / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4c / company
                :name (s4n / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4g / 频道
            :mod (s4h / 主)
            :possessor (s4j / company
                :name (s4n2 / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4k / identity-91
                    :ARG2 (s4l / 姊妹台
                        :possessor s4c)
                    :aspect state)))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4f
        :place (s4q / 全国)
        :manner (s4r / 各自)
        :instrument (s4s / 讯号
            :mod (s4t / 同一))
        :aspect habitual)
    :op3 (s4v / 设-01
        :polarity -
        :ARG1 (s4w / and
            :op1 (s4x / 版
                :mod (s4y / 加东))
            :op2 (s4z / 版
                :mod (s4z2 / 加西)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5z / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5y / city
            :name (s5n3 / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6f / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6c / 台
            :mod (s6m / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6c
        :ARG1 (s6i / 发放-01
            :ARG0 (s6o / government-organization
                :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                :ARG1-of (s6j / identity-91
                    :ARG2 (s6k / organization
                        :name (s6n3 / name :op1 "CRTC"))))
            :ARG1 (s6l / 牌照
                :mod (s6q / 电视)
                :mod (s6r / 收费)
                :mod (s6s / 地区性))
            :aspect performance)
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6h / 启-01
        :ARG0 s6c
        :ARG1 (s6h2 / 播-01
            :aspect performance)
        :temporal (s6d2 / date-entity :year 1982)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7f / 范围
            :mod (s7g / 广播-01
                :ARG0 (s7w / company
                    :name (s7n / name :op1 "世界" :op2 "电视"))
                :aspect state))
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7q / 社群
            :mod (s7r / 少数族裔)
            :place (s7t / 内
                :op1 s7p))
        :medium (s7y / 语言
            :example (s7e / and
                :op1 (s7y1 / language
                    :name (s7n3 / name :op1 "粤语"))
                :op2 (s7y2 / language
                    :name (s7n4 / name :op1 "国语"))
                :op3 (s7y3 / language
                    :name (s7n5 / name :op1 "旁遮普语"))
                :op4 (s7y4 / 等)))
        :aspect habitual)
    :op3 (s7d / 设-01
        :ARG1 (s7h / 总部)
        :ARG3 (s7k / road
            :name (s7n6 / name :op1 "市甘比街")
            :place (s7c / city
                :name (s7n7 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :polarity -
        :ARG0 (s8x / implicit-argument)
        :ARG1 (s8c / 台
            :mod (s8m / 该))
        :ARG2 (s8p / 播放-01
            :ARG0 s8c
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d / 当年)
        :aspect habitual)
    :op2 (s8l / 来自-01
        :ARG1 (s8r / 收入)
        :ARG2 (s8s / 收费
            :mod (s8t / 定义户))
        :aspect state)
    :op3 (s8u / 取消-01
        :ARG1 (s8v / 限制
            :mod (s8w / 此))
        :temporal (s8e / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9m / 电视)
            :mod (s9o / 收费)
            :mod (s9q / 中文)
            :mod (s9r / 全国性))
        :ARG2 (s9c / government-organization
            :name (s9n2 / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9b / 批予-00
        :ARG0 (s9g / 当局)
        :ARG1 s9l
        :ARG2 (s9k / company
            :name (s9n3 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
            :ARG1-of (s9j / 简称-01
                :ARG2 (s9n4 / name :op1 "中文" :op2 "电视"))
            :ARG1-of (s9h / 创办-01
                :ARG0 (s9p / individual-person
                    :name (s9n5 / name :op1 "章建国")
                    :ARG1-of (s9i / identity-91
                        :ARG2 (s9f / 父亲
                            :ARG3-of (s9r2 / have-rel-role-91
                                :ARG2 (s9p2 / individual-person
                                    :name (s9n6 / name :op1 "章小蕙")))))
                    )
                :place (s9y / city
                    :name (s9n7 / name :op1 "多伦多"))
                :aspect performance))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10r / 认为-01
        :ARG0 (s10g / 当局)
        :ARG1 (s10s / 支持-01
            :polarity -
            :ARG0 (s10d / 地区
                :mod (s10c / city
                    :name (s10n / name :op1 "温哥华")))
            :ARG1 (s10t / 电视台
                :quant 2
                :unit (s10u / 间)
                :mod (s10v / 中文)
                :ARG0-of (s10w / 竞争-01
                    :manner (s10x / 相互)
                    :aspect state))
            :aspect state)
        :cause (s10k / 处于-01
            :ARG0 (s10l / 业
                :mod (s10m / 广播)
                :mod (s10m2 / 电视)
                :mod (s10m3 / company
                    :name (s10n2 / name :op1 "加拿大" :op2 "中文")))
            :ARG1 (s10q / 阶段
                :mod (s10q2 / 起步))
            :temporal (s10y / 当年)
            :aspect state)
        :aspect state)
    :op2 (s10j / 加入-01
        :ARG0 s10g
        :ARG1 (s10o / 条款
            :ARG0-of (s10p / 限制-02
                :ARG1 (s10e / 台
                    :mod (s10f / 该))
                :ARG2 (s10h / 落地-00
                    :polarity -
                    :ARG0 s10e
                    :place (s10z / province
                        :name (s10n3 / name :op1 "卑诗省"))
                    :temporal (s10i / 内
                        :op1 (s10i2 / temporal-quantity
                            :quant 2
                            :unit (s10i3 / 年)
                            :mod (s10i4 / 后
                                :op1 (s10i5 / 启-01
                                    :ARG0 s10e
                                    :ARG1 (s10i6 / 播-01)
                                    :aspect performance))))
                    :aspect performance)
                :aspect state))
        :place (s10b / 牌照
            :possessor (s10z2 / company
                :name (s10n4 / name :op1 "中文" :op2 "电视")))
        :reason (s10th / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op3 (s10l2 / 令-01
        :ARG1 (s10w2 / company
            :name (s10n5 / name :op1 "世界" :op2 "电视"))
        :ARG2 (s10m4 / 维持-01
            :ARG0 s10w2
            :ARG1 (s10d2 / 地位
                :possessor s10w2
                :mod (s10e2 / 电视台
                    :mod (s10f2 / 唯一)
                    :mod (s10g2 / 中文)
                    :place (s10h2 / 内
                        :op1 (s10i7 / 省))))
            :aspect state)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 宣布-01
        :ARG0 (s11g / and
            :op1 (s11c / company
                :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
                :possessor (s11p / individual-person
                    :name (s11n2 / name :op1 "冯永发")
                    :ARG1-of (s11i / identity-91
                        :ARG2 (s11b / 商人
                            :mod (s11h / 华裔)
                            :place (s11t / city
                                :name (s11n3 / name :op1 "温哥华"))))))
            :op2 (s11d / company
                :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11s / 收购-01
            :ARG0 s11g
            :ARG1 (s11z / 资产
                :possessor (s11y / company
                    :name (s11n5 / name :op1 "中文" :op2 "电视")))
            :instrument (s11m / monetary-quantity
                :quant 9250000
                :unit (s11u / 加元))
            :aspect performance)
        :temporal (s11e / date-entity :year 1992)
        :aspect performance)
    :op2 (s11w / 收购-01
        :ARG0 s11g
        :ARG1 (s11k / company
            :name (s11n6 / name :op1 "国泰" :op2 "电视"))
        :instrument (s11m2 / monetary-quantity
            :quant 3800000
            :unit (s11u2 / 元))
        :temporal (s11q / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12p / 批准-01
        :ARG0 (s12c / government-organization
            :name (s12n / name :op1 "CRTC"))
        :ARG1 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :temporal (s12d / and
            :op1 (s12e / date-entity :year 1993 :month 10)
            :op2 (s12f / date-entity :year 1993 :month 12))
        :mod (s12m / 分别)
        :aspect performance)
    :op2 (s12g / 改组-01
        :ARG1 (s12k / 台
            :quant 2)
        :temporal (s12t / 随后)
        :mod (s12y / 亦)
        :aspect performance)
    :op3 (s12x / contrast-91
        :op1 (s12h / 改组-01
            :ARG1 (s12l / 牌照
                :mod (s12o / 电视)
                :mod (s12q / 地区性)
                :ARG1-of (s12r / 属-01
                    :ARG0 (s12s / company
                        :name (s12n2 / name :op1 "国泰" :op2 "电视"))
                    :aspect state))
            :goal (s12w / company
                :name (s12n3 / name :op1 "城市" :op2 "电视"))
            :aspect performance)
        :op2 (s12i / 改组-01
            :ARG1 (s12l2 / 牌照
                :mod (s12o2 / 电视)
                :mod (s12q2 / 全国性)
                :ARG1-of (s12r2 / 属-01
                    :ARG0 (s12s2 / company
                        :name (s12n4 / name :op1 "中文" :op2 "电视"))
                    :aspect state))
            :goal (s12w2 / company
                :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :mod (s12z / 则)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13j / 继续-01
            :ARG1 (s13l / 限于-01
                :ARG0 (s13c / company
                    :name (s13n / name :op1 "城市" :op2 "电视"))
                :ARG1 (s13p / 以内
                    :op1 (s13q / province
                        :name (s13n2 / name :op1 "卑诗省")))
                :aspect state)
            :temporal (s13t / 后
                :op1 (s13r / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13y / 语言
                :mod (s13z / 主要)
                :ARG1-of (s13s / 服务-01
                    :aspect state))
            :ARG2 (s13e / and
                :op1 (s13f / language
                    :name (s13n3 / name :op1 "粤语"))
                :op2 (s13g / language
                    :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13k / 播放-01
            :ARG0 s13c
            :ARG1 (s13d / 节目
                :possessor (s13h / company
                    :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13o / 开始-01)
            :aspect performance))
    :ARG2 (s13m / 制作-01
        :ARG0 s13c
        :ARG1 (s13u / 节目
            :quant (s13v / 一些)
            :mod (s13w / 本地))
        :mod (s13x / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14j / 计划-01
    :ARG0 (s14c / company
        :name (s14n / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售予-00
        :ARG0 s14c
        :ARG1 (s14t / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14f / 发展-01
            :ARG0 s14c
            :ARG1 (s14x / company
                :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :manner (s14z / 集中)
            :aspect performance)
        :aspect performance)
    :temporal (s14d / date-entity :year 1995)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15j / 计划-01
    :ARG0 (s15r / company
        :name (s15n / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15t / 转型-03
            :ARG0 s15r
            :ARG1 (s15z / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG2 (s15p / 频道
                :mod (s15q / 地面)
                :mod (s15q2 / 广播))
            :ARG3 (s15y / 台
                :mod (s15y2 / 有线)
                :mod (s15y3 / 电视))
            :aspect performance)
        :op2 (s15g / 加入-01
            :ARG0 s15r
            :ARG1 (s15d / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15u / 种)))
            :aspect performance))
    :temporal (s15w / 当时)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG1 (s16b0 / consecutive
        :op1 (s16g / 改变-01
            :ARG0 (s16c / company
                :name (s16n / name :op1 "新" :op2 "时代"))
            :ARG1 (s16d / 初衷)
            :temporal (s16e / 后来)
            :aspect performance)
        :op2 (s16b / 表示-01
            :ARG0 s16c
            :ARG1 (s16f / 放弃-01
                :polarity -
                :ARG0 s16c
                :ARG1 (s16l / 牌照
                    :possessor (s16t / company
                        :name (s16n2 / name :op1 "城市" :op2 "电视")))
                :aspect state)
            :place (s16h / 听证会
                :mod (s16i / government-organization
                    :name (s16n3 / name :op1 "CRTC")))
            :aspect performance)
        :op3 (s16k / 告吹-01
            :ARG0 (s16p / 计划)
            :reason (s16r / thing
                :refer-person 3rd
                :refer-number singular)
            :aspect performance))
    )

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17g / 改革-01
        :ARG1 (s17c / company
            :name (s17n / name :op1 "城市" :op2 "电视"))
        :mod (s17z / 再度)
        :reason (s17i / 增加-01
            :ARG1 (s17m / 移民
                :ARG0-of (s17s / 来自-01
                    :ARG2 (s17x / and
                        :op1 (s17y / country
                            :name (s17n2 / name :op1 "中国"))
                        :op2 (s17y2 / country
                            :name (s17n3 / name :op1 "台湾"))))
                :ARG0-of (s17v / 操-01
                    :ARG1 (s17l / language
                        :name (s17n4 / name :op1 "普通话"))))
            :manner (s17w / 逐渐)
            :aspect process)
        :aspect performance)
    :op2 (s17h / 转型-03
        :ARG1 s17c
        :ARG2 (s17p / 频道
            :quant 1
            :unit (s17u / 个)
            :mod (s17q / 全)
            :medium (s17l2 / language
                :name (s17n5 / name :op1 "普通话")))
        :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
        :aspect performance)
    :op3 (s17t / 转移-00
        :ARG1 (s17o / 对象)
        :ARG3 (s17r / and
            :op1 (s17r1 / 移民
                :mod (s17r2 / country
                    :name (s17n6 / name :op1 "中国"))
                :ARG0-of (s17r3 / 讲-01
                    :medium (s17l3 / language
                        :name (s17n7 / name :op1 "普通话"))))
            :op2 (s17r4 / 移民
                :mod (s17r5 / country
                    :name (s17n8 / name :op1 "台湾"))))
        :source (s17k / 移民
            :mod (s17k2 / city
                :name (s17n9 / name :op1 "香港"))
            :ARG0-of (s17k3 / 讲-01
                :medium (s17l4 / language
                    :name (s17n10 / name :op1 "粤语"))))
        :aspect performance)
    :op4 (s17b / 改为-00
        :ARG1 (s17f / 播放-01
            :ARG0 s17c
            :ARG1 (s17j / 节目
                :ARG1-of (s17j2 / 制作-01
                    :ARG0 (s17j3 / and
                        :op1 (s17j4 / 电视台
                            :place (s17j5 / country-region
                                :name (s17n11 / name :op1 "中国" :op2 "大陆")))
                        :op2 (s17j6 / 电视台
                            :place (s17j7 / country-region
                                :name (s17n12 / name :op1 "台湾"))))
                    :aspect performance))
            :aspect habitual)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18c / company
            :name (s18n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18e / 电视)
            :possessor (s18i / 移民
                :mod (s18h / city
                    :name (s18n2 / name :op1 "香港"))
                :medium (s18l / language
                    :name (s18n3 / name :op1 "粤语"))))
        :mod (s18z / 则)
        :aspect performance)
    :op2 (s18p / 播放-01
        :ARG0 s18c
        :ARG1 (s18j / 节目
            :quant (s18q / 小部分)
            :possessor (s18k / company
                :name (s18n4 / name :op1 "亚洲" :op2 "电视")
                :place (s18y / city
                    :name (s18n5 / name :op1 "香港"))))
        :mod (s18x / 亦)
        :manner (s18w / 掉-00)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改变-01
        :ARG0 s19c
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :ARG2 (s19t / 电视
            :mod (s19u / 全国性)
            :mod (s19v / 收费))
        :source (s19s / 电视
            :mod (s19q / 地区性)
            :mod (s19r / 收费))
        :aspect performance)
    :ARG2 (s19p / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20b / 播放-01
        :ARG0 (s20c / company
            :name (s20n / name :op1 "城市" :op2 "电视"))
        :manner (s20m / 全国)
        :ARG1-of (s20k / 开始-01)
        :mod (s20y / 亦)
        :temporal (s20e / date-entity :year 2001 :season (s20z / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21b / and
            :op1 (s21h / 总部
                :mod (s21i / city
                    :name (s21n / name :op1 "加西" :op2 "温哥华"))
                :possessor (s21c / 台
                    :mod (s21d / 该)))
            :op2 (s21e / company
                :name (s21n2 / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG2 (s21f / building
            :name (s21n3 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :possessor (s21g / company
                :name (s21n4 / name :op1 "新" :op2 "时代" :op3 "集团")))
        :source (s21j / 旧址
            :place (s21k / road
                :name (s21n5 / name :op1 "百老汇" :op2 "西街")
                :place (s21l / city
                    :name (s21n6 / name :op1 "温哥华"))))
        :temporal (s21t / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21p / 采用-01
        :ARG0 s21b
        :ARG1 (s21q / 用具
            :mod (s21r / 摄影)
            :mod (s21s / 数码制式))
        :manner (s21w / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 申请-01
    :ARG0 (s22c / company
        :name (s22n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22b / 创办-01
        :ARG0 s22c
        :ARG1 (s22p / 频道
            :quant 1
            :unit (s22u / 条)
            :mod (s22q / 另)
            :mod (s22r / 全国性)
            :mod (s22s / 收费)
            :mod (s22t / 电视)
            :ARG0-of (s22d / 播放-01
                :ARG1 (s22e / 节目
                    :medium (s22l / language
                        :name (s22n2 / name :op1 "普通话")))
                :mod (s22m / 主要)
                :aspect habitual))
        :aspect performance)
    :ARG2 (s22g / government-organization
        :name (s22n3 / name :op1 "CRTC"))
    :manner (s22h / 名义
        :possessor (s22i / broadcast-program
            :name (s22n4 / name :op1 "Talentvision" :op2 "II")))
    :temporal (s22x / date-entity :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :mod (s23m / 曾)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :polarity -
        :ARG0 (s23c / 台
            :mod (s23e / 该))
        :ARG1 (s23f / 播-01)
        :mod (s23g / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24p / 申请-01
        :ARG0 (s24c / company
            :name (s24n / name :op1 "新" :op2 "时代"))
        :ARG1 (s24b / 创办-01
            :ARG0 s24c
            :ARG1 (s24t / broadcast-program
                :name (s24n2 / name :op1 "Talentvision" :op2 "II"))
            :aspect performance)
        :mod (s24z / 重新)
        :mod (s24y / 遂)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24q / 批-01
        :ARG1 s24p
        :mod (s24x / 再次)
        :temporal (s24e / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24r / 启-01
        :ARG0 s24c
        :ARG1 (s24s / 播-01)
        :manner (s24m / 名义
            :possessor (s24k / broadcast-program
                :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :mod (s24w / 再)
        :temporal (s24f / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01
        :ARG0 (s25f / 频道
            :mod (s25g / 主)
            :possessor (s25c / company
                :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25d / 电视剧
            :quant 3
            :unit (s25u / 套))
        :temporal (s25t / 现时)
        :frequency (s25r / rate-entity-91
            :ARG2 (s25q / temporal-quantity
                :quant 1
                :unit (s25v / 天)))
        :manner (s25m / 重点)
        :aspect habitual)
    :op2 (s25h / 购-01
        :ARG1 s25d
        :source (s25i / and
            :op1 (s25j / country-region
                :name (s25n2 / name :op1 "中国" :op2 "大陆"))
            :op2 (s25k / country-region
                :name (s25n3 / name :op1 "台湾")))
        :mod (s25w / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26b / 播放-01
    :ARG0 (s26x / implicit-argument)
    :ARG1 (s26d / 电视剧
        :mod (s26e / 该)
        :quant 3
        :unit (s26f / 文件))
    :mod (s26y / 亦)
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26q / temporal-quantity
            :quant 1
            :unit (s26u / 天)))
    :purpose (s26a / and
        :op1 (s26p / 配合-01
            :ARG1 (s26g / 覆盖-01
                :ARG0 (s26c / 台
                    :mod (s26h / 该))
                :ARG1 (s26i / 两岸
                    :mod (s26j / 东西))
                :instrument (s26k / 讯号
                    :mod (s26l / 单一))
                :aspect state)
            :aspect state)
        :op2 (s26m / 迎合-01
            :ARG0 s26d
            :ARG1 (s26n / 观众
                :mod (s26o / 时区
                    :mod (s26o2 / 不同)))
            :aspect state))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27h / have-91
    :ARG1 (s27c / company
        :name (s27n / name :op1 "城市" :op2 "电视"))
    :ARG2 (s27d / 电视节目
        :mod (s27e / 自制))
    :mod (s27y / 亦)
    :purpose (s27s / 满足-01
        :ARG0 s27c
        :ARG2 (s27t / 条款
            :mod (s27u / 制作-01
                :mod (s27v / 本地)
                :aspect state)
            :ARG1-of (s27w / 定下-01
                :ARG0 (s27x / government-organization
                    :name (s27n2 / name :op1 "CRTC"))
                :aspect performance))
        :aspect state)
    :ARG1-of (s27a / subtract-91
        :ARG2 (s27p / 购入-01
            :ARG0 s27c
            :ARG1 (s27q / 电视节目)
            :source (s27r / 海外)
            :aspect habitual))
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28d / 节目
            :mod (s28e / 新闻)
            :mod (s28f / 自制)
            :possessor (s28c / company
                :name (s28n / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28g / identity-91
                :ARG2 (s28h / broadcast-program
                    :name (s28n2 / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》"))))
        :temporal (s28t / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28q / date-entity
                :time (s28i / h19m30)))
        :aspect habitual)
    :op2 (s28j / identity-91
        :ARG1 (s28k / 长度
            :mod (s28l / 节目)
            :temporal (s28m / 工作日))
        :ARG2 (s28o / temporal-quantity
            :quant 1
            :unit (s28p / 小时))
        :aspect state)
    :op3 (s28s / identity-91
        :ARG1 (s28u / 长度
            :mod (s28v / 节目)
            :temporal (s28w / 周末))
        :ARG2 (s28x / temporal-quantity
            :quant 0.5
            :unit (s28y / 小时))
        :mod (s28z / 则)
        :aspect state)
    :op4 (s28aa / 回放-00
        :ARG1 s28d
        :temporal (s28ab / and
            :op1 (s28ac / date-entity
                :day (s28ad / 当晚)
                :time (s28ae / h23m30))
            :op2 (s28af / date-entity
                :weekday (s28ag / 星期六)
                :time (s28ah / h23m40))
            :op3 (s28ai / date-entity
                :weekday (s28aj / 星期日)
                :time (s28ak / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29c / 节目)
        :place (s29d / 直播室
            :part-of (s29e / building
                :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29q / 担任-01
        :ARG0 (s29g / and
            :op1 (s29h / individual-person
                :name (s29n2 / name :op1 "邱荣"))
            :op2 (s29i / individual-person
                :name (s29n3 / name :op1 "叶一滔"))
            :op3 (s29j / individual-person
                :name (s29n4 / name :op1 "成松子")))
        :ARG1 (s29k / 主播)
        :manner (s29l / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / implicit-predicate)
    :op2 (s30b / and
        :op1 (s30j / 引入-01
            :ARG0 (s30c / company
                :name (s30n / name :op1 "城市" :op2 "电视"))
            :ARG1 (s30d / 节目
                :mod (s30e / 新闻)
                :possessor (s30f / and
                    :op1 (s30g / company
                        :name (s30n2 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                    :op2 (s30h / company
                        :name (s30n3 / name :op1 "TVBS")
                        :place (s30k / country-region
                            :name (s30n4 / name :op1 "台湾")))))
            :instrument (s30l / 技术
                :mod (s30m / 卫星))
            :mod (s30z / 亦)
            :aspect habitual)
        :op2 (s30o / 播出-01
            :ARG1 s30d
            :temporal (s30p / 时间
                :mod (s30q / 下列))
            :aspect habitual)
        :op3 (s30r / 制作-01
            :ARG0 s30c
            :ARG1 (s30s / 节目
                :mod (s30t / 种类
                    :mod (s30u / 其它))
                :mod (s30v / 自制)
                :ARG0-of (s30w / 包括-01
                    :ARG1 (s30x / and
                        :op1 (s30x1 / broadcast-program
                            :name (s30m1 / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"))
                        :op2 (s30x2 / broadcast-program
                            :name (s30m2 / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》"))
                        :op3 (s30x3 / broadcast-program
                            :name (s30m3 / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》"))
                        :op4 (s30x4 / broadcast-program
                            :name (s30m4 / name :op1 "《" :op2 "枫华" :op3 "博览" :op4 "》"))
                        :op5 (s30x5 / broadcast-program
                            :name (s30m5 / name :op1 "《" :op2 "都市" :op3 "有约" :op4 "》"))
                        :op6 (s30x6 / broadcast-program
                            :name (s30m6 / name :op1 "《" :op2 "新" :op3 "枫采" :op4 "》"))
                        :op7 (s30x7 / broadcast-program
                            :name (s30m7 / name :op1 "《" :op2 "家国" :op3 "纵横" :op4 "》"))
                        :op8 (s30x8 / broadcast-program
                            :name (s30m8 / name :op1 "《" :op2 "两岸" :op3 "三地" :op4 "加国" :op5 "情" :op6 "》"))))
                )
            :mod (s30y / 亦)
            :aspect habitual)))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 介乎-00
        :ARG0 (s31c / 时段
            :mod (s31d / 节目)
            :medium (s31e / language
                :name (s31n / name :op1 "韩语"))
            :possessor (s31f / company
                :name (s31n2 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31g / between
            :op1 (s31h / date-entity
                :time (s31i / h10m00))
            :op2 (s31j / date-entity
                :time (s31k / h12m00)))
        :aspect state)
    :op2 (s31p / 播放-01
        :ARG1 (s31q / 节目
            :medium (s31r / language
                :name (s31n3 / name :op1 "越南语")))
        :temporal (s31s / between
            :op1 (s31t / date-entity
                :time (s31u / h01m30))
            :op2 (s31v / date-entity
                :time (s31w / h04m00)))
        :mod (s31x / 则)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s5z)
               (document-creation-time :before s6f)
               (s6f :after s6g)
               (s6g :after s6h)
               (document-creation-time :before s6d)
               (s6d :overlap s6g)
               (document-creation-time :before s6d2)
               (s6d2 :overlap s6h)
               (document-creation-time :overlap s7l)
               (document-creation-time :before s8y)
               (document-creation-time :before s8u)
               (document-creation-time :before s8e)
               (s8e :overlap s8u)
               (document-creation-time :before s9s)
               (s9s :after s9b)
               (document-creation-time :before s9d)
               (s9d :overlap s9s)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9b)
               (document-creation-time :before s10r)
               (document-creation-time :before s10j)
               (s10j :after s10l2)
               (document-creation-time :before s11x)
               (s11x :overlap s11w)
               (document-creation-time :before s11e)
               (s11e :overlap s11x)
               (document-creation-time :before s12p)
               (s12p :after s12g)
               (s12g :overlap s12x)
               (document-creation-time :before s12e)
               (s12e :overlap s12p)
               (document-creation-time :before s12f)
               (s12f :overlap s12p)
               (document-creation-time :before s13j)
               (s13j :before s13r)
               (s13j :overlap s13k)
               (document-creation-time :before s13m)
               (document-creation-time :before s14j)
               (s14j :after s14s)
               (document-creation-time :before s14d)
               (s14d :overlap s14j)
               (document-creation-time :before s15j)
               (document-creation-time :before s16g)
               (s16g :after s16b)
               (s16b :after s16k)
               (document-creation-time :before s17g)
               (s17g :after s17h)
               (s17h :overlap s17b)
               (document-creation-time :before s17d)
               (s17d :overlap s17h)
               (document-creation-time :before s18d)
               (s18d :overlap s18p)
               (document-creation-time :before s19a)
               (document-creation-time :before s19d)
               (s19d :overlap s19a)
               (document-creation-time :before s20p)
               (s20p :after s20b)
               (document-creation-time :before s20d)
               (s20d :overlap s20p)
               (document-creation-time :before s20e)
               (s20e :overlap s20b)
               (document-creation-time :before s21m)
               (s21m :overlap s21p)
               (document-creation-time :before s21t)
               (s21t :overlap s21m)
               (document-creation-time :before s22a)
               (document-creation-time :before s22x)
               (s22x :overlap s22a)
               (document-creation-time :before s23p)
               (s23p :overlap s23q)
               (document-creation-time :before s23d)
               (s23d :overlap s23p)
               (document-creation-time :before s24p)
               (s24p :after s24q)
               (s24q :after s24r)
               (document-creation-time :before s24d)
               (s24d :overlap s24p)
               (document-creation-time :before s24e)
               (s24e :overlap s24q)
               (document-creation-time :before s24f)
               (s24f :overlap s24r)
               (document-creation-time :overlap s25b)
               (document-creation-time :overlap s26b)
               (document-creation-time :overlap s27h)
               (document-creation-time :overlap s28b)
               (document-creation-time :overlap s28j)
               (document-creation-time :overlap s28s)
               (document-creation-time :overlap s28aa)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29q)
               (document-creation-time :overlap s30j)
               (document-creation-time :overlap s30o)
               (document-creation-time :overlap s30r)
               (document-creation-time :overlap s31b)
               (document-creation-time :overlap s31p))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2s)
            (author :full-affirmative s2u)
            (author :full-affirmative s3e)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3v)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4v)
            (author :neutral-affirmative s5z)
            (author :full-affirmative s6f)
            (author :full-affirmative s6g)
            (author :full-affirmative s6h)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7d)
            (author :full-negative s8y)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8u)
            (author :full-affirmative s9s)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s10r)
            (author :full-negative s10s)
            (author :full-affirmative s10k)
            (author :full-affirmative s10j)
            (author :full-affirmative s10p)
            (author :full-negative s10h)
            (author :full-affirmative s10l2)
            (s10l2 :unspecified s10m4)
            (author :full-affirmative s11x)
            (author :full-affirmative s11s)
            (author :full-affirmative s11w)
            (author :full-affirmative s12p)
            (author :full-affirmative s12g)
            (author :full-affirmative s12h)
            (author :full-affirmative s12i)
            (author :full-affirmative s13j)
            (author :full-affirmative s13l)
            (author :full-affirmative s13i)
            (author :full-affirmative s13k)
            (author :full-affirmative s13m)
            (author :full-affirmative s14j)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15j)
            (author :full-affirmative s15t)
            (author :full-affirmative s15g)
            (author :full-affirmative s16g)
            (author :full-affirmative s16b)
            (author :full-negative s16f)
            (author :full-affirmative s16k)
            (author :full-affirmative s17g)
            (author :full-affirmative s17i)
            (author :full-affirmative s17h)
            (author :full-affirmative s17t)
            (author :full-affirmative s17b)
            (author :full-affirmative s17f)
            (author :full-affirmative s18d)
            (author :full-affirmative s18p)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20p)
            (author :full-affirmative s20b)
            (author :full-affirmative s21m)
            (author :full-affirmative s21p)
            (author :full-affirmative s22a)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s23p)
            (author :full-negative s23q)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s24r)
            (author :full-affirmative s25b)
            (author :full-affirmative s25h)
            (author :full-affirmative s26b)
            (author :full-affirmative s26p)
            (author :full-affirmative s26m)
            (author :full-affirmative s27h)
            (author :full-affirmative s27s)
            (author :full-affirmative s27p)
            (author :full-affirmative s28b)
            (author :full-affirmative s28j)
            (author :full-affirmative s28s)
            (author :full-affirmative s28aa)
            (author :full-affirmative s29p)
            (author :full-affirmative s29q)
            (author :full-affirmative s30j)
            (author :full-affirmative s30o)
            (author :full-affirmative s30r)
            (author :full-affirmative s31b)
            (author :full-affirmative s31p))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10w2)
            (s6c :same-entity s8c)
            (s9z :same-entity s10z2)
            (s9l :same-entity s9l)
            (s9s :same-event s20s)
            (s20s :same-event s23s)
            (s20s :same-event s24p)
            (s14t :same-entity s16t)
            (s14c :same-entity s16c)
            (s22i :same-entity s24t)
            (s24t :same-entity s24k)
            (s28c :same-entity s30c)))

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
            :mod (s1s / 收费)
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :temporal (s1d / 时段
            :quant (s1q / 大部分))
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1e / 设-01
        :ARG1 (s1m / 时段
            :mod (s1j / 节目)
            :medium (s1a2 / and
                :op1 (s1l2 / language
                    :name (s1n4 / name :op1 "韩语"))
                :op2 (s1l3 / language
                    :name (s1n5 / name :op1 "越南语"))))
        :mod (s1x / 并)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :possessor (s2t / 台
                :mod (s2h / 该))
            :ARG1-of (s2d / have-degree-91
                :ARG2 (s2b / 大)
                :ARG3 (s2z / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2j / identity-91
                :ARG2 (s2s / 子公司
                    :part-of (s2c2 / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2q / 总部
            :possessor s2c)
        :ARG3 (s2y / city
            :name (s2n3 / name :op1 "列治文")
            :place (s2r / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :place (s2p / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设有-01
        :ARG0 s2c
        :ARG1 (s2w / 分部)
        :ARG2 (s2v / city
            :name (s2n6 / name :op1 "列治文山")
            :place (s2u / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :place (s2o / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :mod (s2x / 并)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设有-01
        :ARG0 (s3t / 台
            :mod (s3h / 该))
        :ARG1 (s3p / 频道
            :quant 2
            :unit (s3u / 条)
            :ARG1-of (s3i / identity-91
                :ARG2 (s3an / and
                    :op1 (s3m / 频道
                        :mod (s3z / 主)
                        :mod (s3o / 1台)
                        :ARG1-of (s3b / 播放-01
                            :medium (s3d / 标清)
                            :aspect habitual))
                    :op2 (s3k / broadcast-program
                        :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG1-of (s3b2 / 播放-01
                            :medium (s3g / 高清)
                            :aspect habitual)))
                :mod (s3f / 分别)))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3r / 接收-01
        :ARG1 s3m
        :place (s3q / 全国)
        :medium (s3e / and
            :op1 (s3v / 有线电视)
            :op2 (s3w / 宽带电视)
            :op3 (s3c / 卫星电视))
        :aspect state)
    :op3 (s3y / 播放-01
        :ARG1 s3k
        :temporal (s3j / 初期
            :op1 (s3l / 启-01
                :ARG0 s3k
                :ARG1 (s3l2 / 播-01)
                :aspect performance))
        :place (s3sy / 系统
            :mod (s3kd / 宽带电视)
            :possessor (s3co / company
                :name (s3n2 / name :op1 "贝尔" :op2 "公司")))
        :mod (s3ze / 则)
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4c / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4n / company
                :name (s4m / name :op1 "城市" :op2 "电视")))
        :ARG1 (s4f / 频道
            :mod (s4z / 主)
            :possessor (s4x / company
                :name (s4m2 / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4j / identity-91
                    :ARG2 (s4s / 姊妹台
                        :possessor s4n))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4n
        :ARG1 s4c
        :place (s4q / 全国)
        :manner (s4g / 各自)
        :medium (s4h / 讯号
            :mod (s4t / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :polarity -
        :ARG1 (s4b / and
            :op1 (s4v / 版
                :mod (s4w / 加东))
            :op2 (s4v2 / 版
                :mod (s4w2 / 加西)))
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
            :mod (s6h / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6f / 发放-01
            :ARG0 (s6o / government-organization
                :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                :ARG1-of (s6j / identity-91
                    :ARG2 (s6r / organization
                        :name (s6n3 / name :op1 "CRTC"))))
            :ARG1 (s6l / 牌照
                :mod (s6d / 地区性)
                :mod (s6s / 收费)
                :mod (s6v / 电视))
            :aspect performance)
        :temporal (s6y / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG0 s6t
        :ARG1 (s6b / 播-01)
        :temporal (s6y2 / date-entity :year 1982)
        :mod (s6x / 并)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :topic (s7b / 广播-01
                :ARG0 (s7w / company
                    :name (s7n / name :op1 "世界" :op2 "电视"))
                :aspect habitual))
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7q / 社群
            :mod (s7z / 少数)
            :mod (s7z2 / 族裔)
            :place (s7y / 省内))
        :medium (s7g / 语言
            :example (s7e / and
                :op1 (s7g1 / language
                    :name (s7n3 / name :op1 "粤语"))
                :op2 (s7g2 / language
                    :name (s7n4 / name :op1 "国语"))
                :op3 (s7g3 / language
                    :name (s7n5 / name :op1 "旁遮普语"))
                :op4 (s7d / 等)))
        :aspect habitual)
    :op3 (s7m / 设-01
        :ARG1 (s7h / 总部
            :possessor s7w)
        :ARG3 (s7k / road
            :name (s7n6 / name :op1 "市甘比街")
            :place (s7c / city
                :name (s7n7 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8t / 台
            :mod (s8h / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d / 当年)
        :mod (s8x / 并)
        :aspect habitual)
    :op2 (s8c / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8f / 收费
            :mod (s8z / 定义户))
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8l / 限制
            :mod (s8m / 此))
        :temporal (s8y / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9q / 全国性)
            :mod (s9z / 中文)
            :mod (s9f / 收费)
            :mod (s9v / 电视))
        :ARG2 (s9r / government-organization
            :name (s9n2 / name :op1 "CRTC"))
        :temporal (s9y / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批予-00
        :ARG0 (s9d / 当局)
        :ARG1 (s9l2 / 牌照
            :mod (s9m / 此))
        :ARG2 (s9c / company
            :name (s9n3 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
            :ARG1-of (s9b / 创办-01
                :ARG0 (s9g / individual-person
                    :name (s9n4 / name :op1 "章建国")
                    :ARG1-of (s9j / identity-91
                        :ARG2 (s9o / 父
                            :ARG3-of (s9h / have-rel-role-91
                                :ARG2 (s9k / individual-person
                                    :name (s9n5 / name :op1 "章小蕙"))))))
                :place (s9t / city
                    :name (s9n6 / name :op1 "多伦多"))
                :aspect performance)
            :ARG1-of (s9e / 简称-01
                :ARG2 (s9n7 / name :op1 "中文" :op2 "电视")))
        :temporal (s9y2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10r / 认为-01
        :ARG0 (s10d / 当局)
        :ARG1 (s10s / 支持-01
            :polarity -
            :ARG0 (s10q / local-region
                :name (s10n / name :op1 "温哥华" :op2 "地区"))
            :ARG1 (s10t / 电视台
                :quant 2
                :unit (s10u / 间)
                :mod (s10z / 中文)
                :ARG0-of (s10k / 竞争-01
                    :manner (s10x / 相互)
                    :aspect activity))
            :aspect state)
        :cause (s10c / 处于-01
            :ARG0 (s10y / 业
                :mod (s10m / 广播)
                :mod (s10m2 / 电视)
                :place (s10co / company
                    :name (s10n2 / name :op1 "加拿大" :op2 "中文" :op3 "电视")))
            :ARG1 (s10j / 阶段
                :mod (s10i / 起步))
            :temporal (s10dn / 当年)
            :aspect state)
        :aspect state)
    :op2 (s10b / 加入-01
        :ARG0 s10d
        :ARG1 (s10tk / 条款
            :ARG0-of (s10l / 限制-02
                :ARG1 (s10tt / 台
                    :mod (s10h / 该))
                :ARG2 (s10lu / 落地-01
                    :polarity -
                    :ARG0 s10tt
                    :place (s10p / province
                        :name (s10n3 / name :op1 "卑诗省"))
                    :temporal (s10nei / 内
                        :op1 (s10tq / temporal-quantity
                            :quant 2
                            :unit (s10un / 年)
                            :mod (s10ho / 后
                                :op1 (s10qb / 启-01
                                    :ARG0 s10tt
                                    :aspect performance))))
                    :aspect state)
                :aspect habitual))
        :place (s10pz / 牌照
            :possessor (s10zw / company
                :name (s10n4 / name :op1 "中文" :op2 "电视")))
        :reason (s10rs / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op3 (s10w / 令-01
        :ARG0 s10tk
        :ARG1 (s10sj / company
            :name (s10n5 / name :op1 "世界" :op2 "电视"))
        :ARG2 (s10v / 维持-01
            :ARG0 s10sj
            :ARG1 (s10dw / 地位
                :possessor (s10dv / 电视台
                    :mod (s10zh / 中文)
                    :mod (s10wy / 唯一)
                    :place (s10sn / 省内)))
            :mod (s10dy / 得以)
            :aspect state)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11b / and
        :op1 (s11g / company
            :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
            :part-of (s11p / individual-person
                :name (s11n2 / name :op1 "冯永发")
                :ARG1-of (s11j / identity-91
                    :ARG2 (s11s / 商人
                        :mod (s11h / 华裔)
                        :place (s11c / city
                            :name (s11n3 / name :op1 "温哥华"))))))
        :op2 (s11t / company
            :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11k / and
        :op1 (s11o / 收购-01
            :ARG0 s11b
            :ARG1 (s11z / 资产
                :possessor (s11y / company
                    :name (s11n5 / name :op1 "中文" :op2 "电视")))
            :manner (s11m / 斥资-00
                :ARG1 (s11q / monetary-quantity
                    :quant 9250000
                    :unit (s11u / 加元)))
            :aspect performance)
        :op2 (s11o2 / 收购-01
            :ARG0 s11b
            :ARG1 (s11gt / company
                :name (s11n6 / name :op1 "国泰" :op2 "电视"))
            :instrument (s11q2 / monetary-quantity
                :quant 3800000
                :unit (s11u2 / 元))
            :temporal (s11tg / 同时)
            :mod (s11x / 并)
            :aspect performance))
    :temporal (s11d / date-entity :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12g / 获-01
        :ARG0 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :ARG1 (s12p / 批准-01
            :ARG0 (s12c / government-organization
                :name (s12n / name :op1 "CRTC"))
            :ARG1 s12j
            :aspect performance)
        :temporal (s12d / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12f / 分别)
        :aspect performance)
    :op2 (s12r / 改组-01
        :ARG1 (s12t / 台
            :quant 2)
        :temporal (s12s / 随后)
        :mod (s12y / 亦)
        :aspect performance)
    :op3 (s12r2 / 改组-01
        :ARG1 (s12l / 牌照
            :mod (s12m / 地区性)
            :mod (s12v / 电视)
            :ARG1-of (s12o / 属-01
                :ARG0 (s12gt / company
                    :name (s12n2 / name :op1 "国泰" :op2 "电视"))))
        :ARG2 (s12cs / company
            :name (s12n3 / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12r3 / 改组-01
        :ARG1 (s12l2 / 牌照
            :mod (s12q / 全国性)
            :mod (s12v2 / 电视)
            :ARG1-of (s12o2 / 属-01
                :ARG0 (s12zw / company
                    :name (s12n4 / name :op1 "中文" :op2 "电视"))))
        :ARG2 (s12xs / company
            :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :mod (s12z / 则)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13k / 继续-01
            :ARG1 (s13g / 广播-01
                :ARG0 (s13c / company
                    :name (s13n / name :op1 "城市" :op2 "电视"))
                :place (s13y / 以内
                    :op1 (s13p / province
                        :name (s13n2 / name :op1 "卑诗省")))
                :aspect habitual)
            :temporal (s13h / 后
                :op1 (s13r / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13l / 语言
                :mod (s13f / 服务)
                :mod (s13z / 主要))
            :ARG2 (s13e / and
                :op1 (s13l1 / language
                    :name (s13n3 / name :op1 "粤语"))
                :op2 (s13l2 / language
                    :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13d / 播放-01
            :ARG0 s13c
            :ARG1 (s13j / 节目
                :possessor (s13a2 / company
                    :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13s / 开始-01)
            :mod (s13x / 并)
            :aspect performance))
    :ARG2 (s13m / 制作-01
        :ARG0 s13c
        :ARG1 (s13o / 节目
            :quant (s13q / 一些)
            :mod (s13bd / 本地))
        :mod (s13ye / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14x / company
        :name (s14n / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14s / 售予-01
        :ARG0 s14x
        :ARG1 (s14c / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14j / 集中-01
            :ARG0 s14x
            :ARG1 (s14f / 发展-01
                :ARG1 (s14t / company
                    :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect process)
            :aspect performance)
        :aspect performance)
    :temporal (s14d / date-entity :year 1995)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15n / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15t / 转型-03
            :ARG0 s15r
            :ARG1 (s15z / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG2 (s15g / 频道
                :mod (s15d / 地面)
                :mod (s15b / 广播))
            :ARG3 (s15y / 电视台
                :mod (s15c / 有线))
            :aspect performance)
        :op2 (s15j / 加入-01
            :ARG0 s15r
            :ARG1 (s15s / 电视节目
                :medium (s15l / 语言
                    :quant 11
                    :unit (s15u / 种)))
            :mod (s15x / 并)
            :aspect performance))
    :temporal (s15w / 当时)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG1 (s16b / and
        :op1 (s16c / 改变-01
            :ARG0 (s16x / company
                :name (s16n / name :op1 "新" :op2 "时代"))
            :ARG1 (s16i / 初衷)
            :temporal (s16h / 后来)
            :aspect performance)
        :op2 (s16s / 表示-01
            :ARG0 s16x
            :ARG1 (s16f / 放弃-01
                :polarity -
                :ARG0 s16x
                :ARG1 (s16l / 牌照
                    :possessor (s16t / company
                        :name (s16n2 / name :op1 "城市" :op2 "电视")))
                :mod (s16w / 无意)
                :aspect state)
            :place (s16g / 听证会
                :mod (s16o / organization
                    :name (s16n3 / name :op1 "CRTC")))
            :mod (s16y / 并)
            :aspect performance)
        :op3 (s16k / 告吹-01
            :ARG0 (s16p / 计划)
            :reason (s16r / thing
                :refer-person 3rd
                :refer-number singular)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17g / 改革-01
        :ARG1 (s17c / company
            :name (s17n / name :op1 "城市" :op2 "电视"))
        :mod (s17z / 再度)
        :cause (s17i / 增加-01
            :ARG1 (s17m / 移民
                :ARG0-of (s17l / 来自-01
                    :ARG1 (s17e / and
                        :op1 (s17k1 / country
                            :name (s17n2 / name :op1 "中国"))
                        :op2 (s17k2 / country
                            :name (s17n3 / name :op1 "台湾"))))
                :ARG0-of (s17ca / 操-01
                    :ARG1 (s17pt / language
                        :name (s17n4 / name :op1 "普通话"))))
            :manner (s17y / 逐渐)
            :aspect process)
        :aspect performance)
    :op2 (s17t / 转型-03
        :ARG1 s17c
        :ARG2 (s17p / 频道
            :quant 1
            :unit (s17u / 个)
            :mod (s17q / 全)
            :medium (s17pu / language
                :name (s17n5 / name :op1 "普通话")))
        :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
        :aspect performance)
    :op3 (s17r / 转移-01
        :ARG1 (s17o / 对象)
        :ARG2 (s17b / and
            :op1 (s17m2 / 移民
                :mod (s17z2 / 中国)
                :ARG0-of (s17j / 讲-01
                    :ARG1 (s17pt2 / language
                        :name (s17n6 / name :op1 "普通话"))))
            :op2 (s17m3 / 移民
                :mod (s17z3 / 台湾)))
        :ARG3 (s17m4 / 移民
            :mod (s17hk / city
                :name (s17n7 / name :op1 "香港"))
            :ARG0-of (s17j2 / 讲-01
                :ARG1 (s17pt3 / language
                    :name (s17n8 / name :op1 "粤语"))))
        :aspect performance)
    :op4 (s17s / 播放-01
        :ARG0 s17c
        :ARG1 (s17f / 节目
            :ARG1-of (s17zz / 制作-01
                :ARG0 (s17v / and
                    :op1 (s17v1 / 电视台
                        :place (s17cd / 中国大陆))
                    :op2 (s17v2 / 电视台
                        :place (s17tw / 台湾)))
                :aspect performance))
        :mod (s17x / 并)
        :mod (s17gw / 改为)
        :aspect habitual))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18x / company
            :name (s18n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18v / 电视)
            :possessor (s18y / 移民
                :mod (s18h / city
                    :name (s18n2 / name :op1 "香港"))
                :medium (s18l / language
                    :name (s18n3 / name :op1 "粤语"))))
        :mod (s18z / 则)
        :aspect performance)
    :op2 (s18p / 播放-01
        :ARG0 s18x
        :ARG1 (s18j / 节目
            :quant (s18q / 部分
                :mod (s18s / 小))
            :possessor (s18c / company
                :name (s18n4 / name :op1 "亚洲" :op2 "电视")
                :place (s18k / city
                    :name (s18n5 / name :op1 "香港"))))
        :ARG1-of (s18o / 掉-00
            :ARG2 s18x
            :aspect performance)
        :mod (s18w / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :ARG2 (s19q / 电视
            :mod (s19z / 全国性)
            :mod (s19f / 收费))
        :ARG3 (s19d / 电视
            :mod (s19y / 地区性)
            :mod (s19f2 / 收费))
        :aspect performance)
    :ARG2 (s19r / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19t / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20b / 播放-01
        :ARG0 (s20c / company
            :name (s20n / name :op1 "城市" :op2 "电视"))
        :place (s20q / 全国)
        :ARG1-of (s20k / 开始-01)
        :mod (s20y / 亦)
        :temporal (s20d2 / date-entity :year 2001 :season (s20z / 秋季))
        :aspect habitual))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21b / and
            :op1 (s21h / 总部
                :mod (s21j / 加西温哥华)
                :possessor (s21t / 台
                    :mod (s21g / 该)))
            :op2 (s21x / company
                :name (s21n / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG2 (s21m / building
            :name (s21n2 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :part-of (s21z / company
                :name (s21n3 / name :op1 "新" :op2 "时代" :op3 "集团")))
        :source (s21o / 旧址
            :place (s21r / road
                :name (s21n4 / name :op1 "百老汇" :op2 "西街")
                :place (s21c / city
                    :name (s21n5 / name :op1 "温哥华"))))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21e / 采用-01
        :ARG0 s21h
        :ARG1 (s21y / 用具
            :mod (s21s / 摄影)
            :mod (s21k / 数码制式))
        :manner (s21f / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 申请-01
    :ARG0 (s22c / company
        :name (s22n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22b / 创办-01
        :ARG0 s22c
        :ARG1 (s22p / 频道
            :quant 1
            :unit (s22u / 条)
            :mod (s22l / 另)
            :mod (s22q / 全国性)
            :mod (s22s / 收费)
            :mod (s22v / 电视)
            :ARG0-of (s22d / 播放-01
                :ARG1 (s22j / 节目
                    :medium (s22g / language
                        :name (s22n2 / name :op1 "普通话")))
                :mod (s22z / 主要)
                :aspect habitual))
        :aspect performance)
    :ARG2 (s22r / government-organization
        :name (s22n3 / name :op1 "CRTC"))
    :manner (s22m / 名义
        :ARG1-of (s22i / identity-91
            :ARG2 (s22t / broadcast-program
                :name (s22n4 / name :op1 "Talentvision" :op2 "II"))))
    :temporal (s22y / date-entity :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :temporal (s23d / date-entity :year 2009)
        :mod (s23z / 曾)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :polarity -
        :ARG0 (s23t / 台
            :mod (s23h / 该))
        :ARG1 (s23b / 播-01)
        :temporal (s23y / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24c / company
            :name (s24n / name :op1 "新" :op2 "时代"))
        :ARG1 (s24b / 创办-01
            :ARG0 s24c
            :ARG1 (s24t / broadcast-program
                :name (s24n2 / name :op1 "Talentvision" :op2 "II"))
            :aspect performance)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :mod (s24x / 重新)
        :mod (s24y / 遂)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 s24s
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :mod (s24z / 再次)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG0 s24t
        :ARG1 (s24g / 播-01)
        :manner (s24m / 名义
            :ARG1-of (s24i / identity-91
                :ARG2 (s24k / broadcast-program
                    :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))))
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :mod (s24w / 再)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25f / 频道
            :mod (s25z / 主)
            :possessor (s25c / company
                :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25d / 电视剧
            :quant 3
            :unit (s25u / 套))
        :temporal (s25x / 现时)
        :frequency (s25r / rate-entity-91
            :ARG2 (s25q / temporal-quantity
                :quant 1
                :unit (s25t / 天)))
        :manner (s25m / 重点)
        :aspect habitual)
    :op2 (s25g / 购-01
        :ARG1 s25d
        :source (s25e / and
            :op1 (s25k / 中国大陆)
            :op2 (s25tw / 台湾))
        :mod (s25y / 主要)
        :aspect habitual))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧
        :quant 3
        :unit (s26u / 文件)
        :mod (s26h / 该))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26q / temporal-quantity
            :quant 1
            :unit (s26t / 天)))
    :mod (s26y / 亦)
    :purpose (s26i / 迎合-01
        :ARG0 s26d
        :ARG1 (s26g / 观众
            :mod (s26z / 时区
                :mod (s26b / 不同)))
        :aspect habitual)
    :purpose (s26m / 配合-01
        :ARG1 (s26f / 覆盖-01
            :ARG0 (s26c / 台
                :mod (s26h2 / 该))
            :ARG1 (s26l / 两岸
                :mod (s26o / 东西))
            :instrument (s26x / 讯号
                :mod (s26s / 单一))
            :aspect state)
        :aspect state)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / 制作-01
    :ARG0 (s27c / company
        :name (s27n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s27d / 电视节目)
    :mod (s27z / 自)
    :mod (s27y / 亦)
    :ARG1-of (s27s / subtract-91
        :ARG2 (s27b / 购入-01
            :ARG0 s27c
            :ARG1 (s27e / 电视节目)
            :source (s27h / 海外)
            :aspect habitual))
    :purpose (s27m / 满足-01
        :ARG0 s27d
        :ARG1 (s27t / 条款
            :mod (s27k / 制作
                :mod (s27l / 本地))
            :ARG1-of (s27g / 定下-01
                :ARG0 (s27r / government-organization
                    :name (s27n2 / name :op1 "CRTC"))
                :aspect performance))
        :aspect state)
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28p / 节目
            :mod (s28x / 新闻)
            :mod (s28z / 自制)
            :possessor (s28c / company
                :name (s28n / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28i / identity-91
                :ARG2 (s28w / broadcast-program
                    :name (s28n2 / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》"))))
        :temporal (s28t / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d / date-entity :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28e / identity-91
        :ARG1 (s28l / 长度
            :possessor s28p
            :temporal (s28g / 工作日))
        :ARG2 (s28q / temporal-quantity
            :quant 1
            :unit (s28u / 小时))
        :aspect state)
    :op3 (s28f / identity-91
        :ARG1 (s28l2 / 长度
            :possessor s28p
            :temporal (s28k / 周末))
        :ARG2 (s28q2 / temporal-quantity
            :quant 0.5
            :unit (s28u2 / 小时))
        :mod (s28y / 则)
        :aspect state)
    :op4 (s28m / 回放-00
        :ARG1 s28p
        :temporal (s28o / and
            :op1 (s28d1 / date-entity :day (s28dd / 当晚) :time (s28t1 / h23m30))
            :op2 (s28d2 / date-entity :weekday (s28w2 / 星期六) :time (s28t2 / h23m40))
            :op3 (s28d3 / date-entity :weekday (s28w3 / 星期日) :time (s28t3 / h23m50)))
        :mod (s28v / 并)
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29m / 制作-01
        :ARG1 (s29p / 节目)
        :place (s29z / 直播室
            :place (s29b / building
                :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29e / and
            :op1 (s29q1 / individual-person
                :name (s29n2 / name :op1 "邱荣"))
            :op2 (s29q2 / individual-person
                :name (s29n3 / name :op1 "叶一滔"))
            :op3 (s29q3 / individual-person
                :name (s29n4 / name :op1 "成松子")))
        :ARG1 (s29h / 主播)
        :manner (s29l / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / implicit-predicate)
    :op2 (s30y / 引入-01
        :ARG0 (s30c / company
            :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 新闻节目
            :possessor (s30e / and
                :op1 (s30d1 / company
                    :name (s30n2 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30d2 / company
                    :name (s30n3 / name :op1 "TVBS")
                    :place (s30tw / country
                        :name (s30n4 / name :op1 "台湾")))))
        :instrument (s30k / 技术
            :mod (s30w / 卫星))
        :mod (s30x / 亦)
        :aspect habitual)
    :op3 (s30b / 播出-01
        :ARG1 s30j
        :temporal (s30t / 时间
            :mod (s30xl / 下列))
        :aspect habitual)
    :op4 (s30z / 制作-01
        :ARG0 s30c
        :ARG1 (s30g / 节目
            :mod (s30m / 种类
                :mod (s30o / 其它))
            :ARG0-of (s30h / 包括-01
                :ARG1 (s30f / and
                    :op1 (s30p1 / broadcast-program
                        :name (s30n5 / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"))
                    :op2 (s30p2 / broadcast-program
                        :name (s30n6 / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》"))
                    :op3 (s30p3 / broadcast-program
                        :name (s30n7 / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》"))
                    :op4 (s30p4 / broadcast-program
                        :name (s30n8 / name :op1 "《" :op2 "枫华" :op3 "博览" :op4 "》"))
                    :op5 (s30p5 / broadcast-program
                        :name (s30n9 / name :op1 "《" :op2 "都市" :op3 "有约" :op4 "》"))
                    :op6 (s30p6 / broadcast-program
                        :name (s30n10 / name :op1 "《" :op2 "新" :op3 "枫采" :op4 "》"))
                    :op7 (s30p7 / broadcast-program
                        :name (s30n11 / name :op1 "《" :op2 "家国" :op3 "纵横" :op4 "》"))
                    :op8 (s30p8 / broadcast-program
                        :name (s30n12 / name :op1 "《" :op2 "两岸" :op3 "三地" :op4 "加国" :op5 "情" :op6 "》")))))
        :mod (s30x2 / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j / 介乎-01
        :ARG0 (s31t / 时段
            :mod (s31p / 节目)
            :medium (s31l / language
                :name (s31n / name :op1 "韩语"))
            :possessor (s31c / company
                :name (s31n2 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31b / between
            :op1 (s31d1 / date-entity :time (s31h1 / h10m00))
            :op2 (s31d2 / date-entity :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31k / 介乎-01
        :ARG0 (s31t2 / 时段
            :mod (s31p2 / 节目)
            :medium (s31l2 / language
                :name (s31n3 / name :op1 "越南语")))
        :ARG1 (s31b2 / between
            :op1 (s31d3 / date-entity :time (s31h3 / h01m30))
            :op2 (s31d4 / date-entity :time (s31h4 / h04m00)))
        :mod (s31z / 则)
        :aspect state)
    :op3 (s31p3 / 播放-01
        :ARG1 s31t2
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1e)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2f)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3y)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4p)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6c)
               (s6c :after s6g)
               (s6g :overlap s6y)
               (s6g :after s6q)
               (s6q :overlap s6y2)
               (document-creation-time :before s7l)
               (document-creation-time :before s7s)
               (document-creation-time :before s7m)
               (document-creation-time :before s8p)
               (document-creation-time :before s8c)
               (document-creation-time :before s8q)
               (s8q :overlap s8y)
               (document-creation-time :before s9s)
               (s9s :overlap s9y)
               (s9s :after s9p)
               (s9p :overlap s9y2)
               (document-creation-time :before s10r)
               (document-creation-time :before s10c)
               (document-creation-time :before s10b)
               (document-creation-time :before s10w)
               (s10lu :after s10qb)
               (document-creation-time :before s11a)
               (s11a :overlap s11d)
               (s11a :after s11o)
               (s11a :after s11o2)
               (document-creation-time :before s12g)
               (s12g :overlap s12d1)
               (s12g :overlap s12d2)
               (s12g :after s12r)
               (s12r :overlap s12r2)
               (s12r :overlap s12r3)
               (document-creation-time :before s13k)
               (s13k :before s13r)
               (s13k :overlap s13i)
               (s13k :overlap s13d)
               (s13k :overlap s13m)
               (document-creation-time :before s14p)
               (s14p :overlap s14d)
               (s14p :after s14s)
               (document-creation-time :before s15p)
               (s15p :after s15t)
               (s15p :after s15j)
               (document-creation-time :before s16c)
               (s16c :after s16s)
               (s16s :after s16k)
               (document-creation-time :before s17g)
               (s17g :before s17i)
               (s17g :after s17t)
               (s17t :overlap s17d)
               (s17t :overlap s17r)
               (s17t :overlap s17s)
               (document-creation-time :before s18d)
               (s18d :overlap s18p)
               (document-creation-time :before s19a)
               (s19a :overlap s19t)
               (s19a :after s19g)
               (document-creation-time :before s20p)
               (s20p :overlap s20d)
               (s20p :after s20b)
               (s20b :overlap s20d2)
               (document-creation-time :before s21q)
               (s21q :overlap s21d)
               (s21q :after s21e)
               (document-creation-time :before s22a)
               (s22a :overlap s22y)
               (s22a :after s22b)
               (s22a :overlap s22d)
               (document-creation-time :before s23p)
               (s23p :overlap s23d)
               (s23p :after s23q)
               (document-creation-time :before s24s)
               (s24s :overlap s24d)
               (s24s :after s24p)
               (s24p :overlap s24d2)
               (s24p :after s24q)
               (s24q :overlap s24d3)
               (document-creation-time :overlap s25p)
               (document-creation-time :overlap s25g)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s27a)
               (document-creation-time :overlap s28b)
               (document-creation-time :overlap s28e)
               (document-creation-time :overlap s28f)
               (document-creation-time :overlap s28m)
               (document-creation-time :overlap s29m)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30y)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31j)
               (document-creation-time :overlap s31k)
               (document-creation-time :overlap s31p3))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3b)
            (author :full-affirmative s3b2)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3y)
            (author :full-affirmative s3l)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4e)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7b)
            (author :full-affirmative s7s)
            (author :full-affirmative s7m)
            (author :full-negative s8p)
            (author :full-negative s8b)
            (author :full-affirmative s8c)
            (author :full-affirmative s8q)
            (author :full-affirmative s9s)
            (author :full-affirmative s9p)
            (author :full-affirmative s9b)
            (author :full-affirmative s10r)
            (author :full-negative s10s)
            (author :full-affirmative s10k)
            (author :full-affirmative s10c)
            (author :full-affirmative s10b)
            (author :full-negative s10lu)
            (author :full-affirmative s10l)
            (author :full-affirmative s10w)
            (author :full-affirmative s10v)
            (author :full-affirmative s11a)
            (author :full-affirmative s11o)
            (author :full-affirmative s11o2)
            (author :full-affirmative s11m)
            (author :full-affirmative s12g)
            (author :full-affirmative s12p)
            (author :full-affirmative s12r)
            (author :full-affirmative s12r2)
            (author :full-affirmative s12r3)
            (author :full-affirmative s13k)
            (author :full-affirmative s13g)
            (author :full-affirmative s13i)
            (author :full-affirmative s13d)
            (author :full-affirmative s13m)
            (author :full-affirmative s13r)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14j)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16s)
            (author :full-negative s16f)
            (author :full-affirmative s16k)
            (author :full-affirmative s17g)
            (author :full-affirmative s17i)
            (author :full-affirmative s17t)
            (author :full-affirmative s17r)
            (author :full-affirmative s17s)
            (author :full-affirmative s17zz)
            (author :full-affirmative s18d)
            (author :full-affirmative s18p)
            (author :full-affirmative s18o)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20p)
            (author :full-affirmative s20s)
            (author :full-affirmative s20b)
            (author :full-affirmative s21q)
            (author :full-affirmative s21e)
            (author :full-affirmative s22a)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s23p)
            (author :full-negative s23q)
            (author :full-affirmative s24s)
            (author :full-affirmative s24b)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26i)
            (author :full-affirmative s26m)
            (author :full-affirmative s26f)
            (author :full-affirmative s27a)
            (author :full-affirmative s27b)
            (author :full-affirmative s27m)
            (author :full-affirmative s27g)
            (author :full-affirmative s28b)
            (author :full-affirmative s28e)
            (author :full-affirmative s28f)
            (author :full-affirmative s28m)
            (author :full-affirmative s29m)
            (author :full-affirmative s29d)
            (author :full-affirmative s30y)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s30h)
            (author :full-affirmative s31j)
            (author :full-affirmative s31k)
            (author :full-affirmative s31p3))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4n)
            (s4n :same-entity s5c)
            (s5c :same-entity s6t)
            (s5w :same-entity s7w)
            (s6t :same-entity s8t)
            (s7w :same-entity s9w)
            (s8t :same-entity s9w)
            (s2c :same-entity s11g)
            (s4x :same-entity s12xs)
            (s5c :same-entity s13c)
            (s9c :same-entity s10co)
            (s10sj :same-entity s7w)
            (s11gt :same-entity s12gt)
            (s12cs :same-entity s13c)
            (s13c :same-entity s14c)
            (s14c :same-entity s15z)
            (s14x :same-entity s16x)
            (s16t :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s22c)
            (s22c :same-entity s23t)
            (s22t :same-entity s24t)
            (s24t :same-entity s24k)
            (s20s :same-event s20p)
            (s19a :same-event s20s)
            (s22a :same-event s23s)
            (s23s :same-event s24s)
            (s24k :same-entity s25f)
            (s25c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28p :same-entity s29p)
            (s29p :same-entity s30c)
            (s30c :same-entity s31c)))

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
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; 设-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; local-region :part city; province :part local-region; 设-01 :aspect performance; local-region :part city; province :part local-region; 设-01 :aspect performance
  you have, the gold does not: 股东 :possessor 台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; identity-91 :aspect state; city :place local-region; local-region :place province; 设-01 :aspect state; city :place local-region; local-region :place province; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 频道; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :aspect habitual; 播放-01 :ARG0 broadcast-program; 播放-01 :aspect habitual; 设有-01 :temporal 现时; 设有-01 :aspect state; 接收-01 :medium or ... (25 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 台; exist-91 :ARG2 频道; 播放-01 :ARG1 频道; 播放-01 :aspect state; 台 :quant 1; 播放-01 :aspect state; identity-91 :mod 分别; 分别; identity-91 :aspect state; exist-91 :temporal 现时; exist-91 :aspect state; 接收-01 :medium and ... (21 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; and :op2 频道; company :part 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region; country-region :name name; name; name :op1 "加东" ... (5 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; identity-91 :ARG1 company; identity-91 :aspect state; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号; 版 :mod 加东; 加东; 版 :mod 加西; 加西
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; and :op2 获-01; 获-01 :ARG1 牌照; 电视 :mod 收费; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 创办-01; consecutive :op2 获-01; 获-01 :ARG1 发放-01; 牌照 :mod 收费; consecutive :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播-01; 播-01 :aspect performance; 启-01 :temporal date-entity; date-entity; date-entity :year 1982; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01 :aspect habitual; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; name :op1 "甘比街"; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播-01; 广播-01 :aspect state; 社群 :mod 少数族裔; 少数族裔; 社群 :place 内; 内; 内 :op1 province; 语言 :example and; name :op1 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 允许-01 :aspect state; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户
  you have, the gold does not: 允许-01 :ARG0 implicit-argument; implicit-argument; 播放-01 :aspect habitual; 允许-01 :aspect habitual; 来自-01 :ARG1 收入; 来自-01 :ARG2 收费; 收费; 收费 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; but-91 :ARG2 批-01; 批-01; 批-01 :ARG0 当局; 批-01 :ARG1 予-01; 予-01; 予-01 :ARG0 当局; 予-01 :ARG1 牌照; 牌照; 牌照 :mod 此 ... (17 more)
  you have, the gold does not: 牌照 :mod 收费; 收费; 牌照 :mod 中文; but-91 :ARG2 批予-00; 批予-00; 批予-00 :ARG0 当局; 批予-00 :ARG1 牌照; 批予-00 :ARG2 company; name :op2 "电视"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 父亲; 父亲; have-rel-role-91 :ARG3 父亲 ... (5 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 加入-02; 加入-02; 加入-02 :ARG0 当局; 加入-02 :ARG1 条款; 加入-02 :ARG2 牌照; 牌照 :mod 电视; 电视 :medium language; language; language :name name; 加入-02 :aspect performance; and :op2 限制-02 ... (47 more)
  you have, the gold does not: consecutive; consecutive :op1 认为-01; 支持-01 :polarity -; 支持-01 :ARG0 地区; 地区; 地区 :mod city; city; city :name name; 电视台 :mod 中文; 中文; 竞争-01 :manner 相互; 竞争-01 :aspect state; 认为-01 :cause 处于-01; 处于-01 :ARG0 业 ... (57 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :mod 旗下; 旗下; 宣布-01 :ARG1 and; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 斥资-01 :ARG2 monetary-quantity; 斥资-01 :aspect performance
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 and; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 and; 收购-01 :instrument monetary-quantity; monetary-quantity :unit 元; 元; 收购-01 :aspect performance
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; and; and :op2 改组-01; 改组-01 :ARG0 台; and :op3 改组-01; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company; 属-02 :mod 原; 原; 属-02 :aspect state; 改组-01 :end-state company; and :op4 改组-01; 属-02 :ARG0 牌照 ... (6 more)
  you have, the gold does not: consecutive; consecutive :op1 批准-01; consecutive :op2 改组-01; 改组-01 :ARG1 台; consecutive :op3 contrast-91; contrast-91; contrast-91 :op1 改组-01; 属-01 :ARG1 牌照; 属-01; 属-01 :ARG0 company; 属-01 :aspect state; 改组-01 :goal company; contrast-91 :op2 改组-01; 属-01 :ARG1 牌照 ... (6 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 限于-02 :aspect state; 服务-01 :medium 语言; 服务-01 :aspect habitual; and :op3 开始-01; 开始-01 :ARG0 company; company ... (6 more)
  you have, the gold does not: but-91 :ARG1 and; 继续-01 :ARG1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 以内; 限于-01 :aspect state; 服务-01 :ARG1 语言; 服务-01 :aspect state; and :op3 播放-01; 播放-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; 售-01 :ARG2 company; 售-01 :aspect process; 计划-01 :aspect endeavor; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中
  you have, the gold does not: 计划-01 :ARG1 售予-00; 售予-00; 售予-00 :ARG0 company; 售予-00 :ARG1 company; 售予-00 :ARG2 company; 售予-00 :purpose 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; 发展-01 :manner 集中; 发展-01 :aspect performance; 售予-00 :aspect performance; 计划-01 :aspect performance
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 转型-01 :end-state 频道; 广播 :mod 地面; 转型-01 :aspect process; and :op2 加入-02; 加入-02; 加入-02 :ARG0 company ... (6 more)
  you have, the gold does not: and :op1 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG1 thing; 转型-03 :ARG2 频道; 频道 :mod 地面; 转型-03 :ARG3 台; 台; 台 :mod 有线; 台 :mod 电视; 转型-03 :aspect performance; and :op2 加入-01; 加入-01; 加入-01 :ARG0 company ... (5 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; and :op2 表示-01; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 consecutive; consecutive; consecutive :op1 改变-01; consecutive :op2 表示-01; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :aspect state; 听证会 :mod government-organization; consecutive :op3 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; 告吹-01 :reason thing; thing ... (3 more)
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 改革-01; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 转型-01 :aspect performance; and :op3 转移-01; 转移-01; 转移-01 :ARG1 对象; 转移-01 :ARG2 移民; 移民 :mod country-region ... (28 more)
  you have, the gold does not: consecutive; consecutive :op1 改革-01; 改革-01 :reason 增加-01; 来自-01 :ARG2 and; and :op2 country; 增加-01 :aspect process; consecutive :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 转型-03 :temporal date-entity; 转型-03 :aspect performance; consecutive :op3 转移-00; 转移-00 ... (20 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name :op2 "亚洲"; name :op3 "电视"; 调往-01 :ARG2 company; company; company :name name; name :op1 "新" ... (5 more)
  you have, the gold does not: 市场 :possessor 移民; 顶替-01 :mod 则; 则; and :op2 播放-01; 节目 :quant 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视"; company :place city; city; city :name name; 播放-01 :mod 亦; 播放-01 :manner 掉-00; 掉-00 ... (1 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 申请-01 :ARG1 改变-01; 改变-01; 改变-01 :ARG0 company; 改变-01 :ARG1 牌照; 改变-01 :ARG2 电视; 电视 :mod 全国性; 改变-01 :source 电视; 电视 :mod 地区性; 改变-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; and :op2 开始-01; 开始-01 :ARG0 company; 播放-01 :place 全国; 播放-01 :aspect habitual; 开始-01 :mod 亦; 开始-01 :temporal date-entity; 开始-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; and :op2 播放-01; 播放-01 :manner 全国; 播放-01 :mod 亦; 播放-01 :temporal date-entity; 播放-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 迁至-01 :ARG1 总部; 总部 :place city; city :place country-region; country-region; country-region :name name; 总部 :possessor 该台; 该台; 迁至-01 :companion company; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同 ... (5 more)
  you have, the gold does not: 迁至-01 :ARG1 and; and; and :op1 总部; 总部 :mod city; name :op2 "温哥华"; 总部 :possessor 台; 台; 台 :mod 该; 该; and :op2 company; building :possessor company; 采用-01 :ARG0 and; 用具 :mod 摄影; 采用-01 :manner 全面
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 频道 :mod 另一条; 另一条; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 频道 :mod 收费; 创办-01 :aspect performance; 申请-01 :manner 名义; 名义 :possessor broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 台; 台; 台 :mod 该; 该; 启-01 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :aspect process; and :op2 批-01; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: consecutive; consecutive :op1 申请-01; 创办-01 :aspect performance; consecutive :op2 批-01; 批-01 :ARG1 申请-01; consecutive :op3 启-01; 启-01 :ARG0 company; 启-01 :manner 名义; 名义 :possessor broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清" ... (3 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; 购自-01 :aspect performance; 购自-01 :mod 主要; 播放-01 :frequency 每天; 每天; 播放-01 :mod 重点
  you have, the gold does not: and :op1 播放-01; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :manner 重点; and :op2 购-01; 购-01; 购-01 :ARG1 电视剧; 购-01 :source and; and ... (2 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西 ... (6 more)
  you have, the gold does not: 播放-01 :ARG0 implicit-argument; implicit-argument; 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该 ... (10 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :mod 亦; 自制-01 :aspect performance; 购入-01 :ARG1 节目 ... (5 more)
  you have, the gold does not: have-91; have-91 :ARG1 company; have-91 :ARG2 电视节目; 电视节目; 电视节目 :mod 自制; 自制; have-91 :mod 亦; have-91 :purpose 满足-01; 满足-01 :ARG0 company; 制作-01 :mod 本地; 制作-01 :aspect state; 满足-01 :aspect state; subtract-91 :ARG1 have-91; 购入-01 :ARG0 company ... (5 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 节目 :duration 长度; identity-91 :temporal 工作日; identity-91 :temporal 周末 ... (1 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :possessor company; identity-91 :ARG1 节目; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《"; name :op2 "晚间"; name :op3 "新闻"; name :op4 "》"; 长度 :mod 节目; 长度 :temporal 工作日 ... (9 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; 引入-01 :aspect performance; and :op2 自制-01 ... (8 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 and; 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 节目; 播出-01 :temporal 时间 ... (13 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and :op1 介乎-01; 介乎-01; 介乎-01 :ARG0 时段; 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; range :op2 date-entity; 介乎-01 :aspect state; and :op2 介乎-01; 介乎-01; 介乎-01 :ARG0 节目; 节目 :medium language ... (5 more)
  you have, the gold does not: and :op1 介乎-00; 介乎-00; 介乎-00 :ARG0 时段; 时段 :mod 节目; 时段 :medium language; 时段 :possessor company; 介乎-00 :ARG1 between; between; between :op1 date-entity; between :op2 date-entity; 介乎-00 :aspect state; and :op2 播放-01; 播放-01 :temporal between; between ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)) ... (216 more)
  you have, the gold does not: (document-creation-time :overlap exist-91(s3)); (author :full-affirmative exist-91(s3)); (获-01(s6) :after 启-01(s6)); (document-creation-time :before date-entity(s6)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 启-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 取消-01(s8)); (author :full-negative 播放-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (申请-01(s9) :after 批予-00(s9)); (document-creation-time :before date-entity(s9)); (date-entity(s9) :overlap 批予-00(s9)); (author :full-affirmative 批予-00(s9)); (company(s7) :same-entity company(s9)); (document-creation-time :before 认为-01(s10)); (document-creation-time :before 加入-01(s10)); (加入-01(s10) :after 令-01(s10)); (author :full-negative 支持-01(s10)); (author :full-affirmative 加入-01(s10)); (author :full-affirmative 限制-02(s10)); (author :full-negative 落地-00(s10)); (author :full-affirmative 令-01(s10)); (令-01(s10) :unspecified 维持-01(s10)) ... (83 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; 设-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language; 设-01 :mod 并; 并
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; local-region :part city; province :part local-region; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部 ... (4 more)
  you have, the gold does not: 股东 :possessor 台; identity-91 :ARG2 子公司; 子公司; company :part 子公司; 总部 :possessor company; city :place local-region; local-region :place province; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; city :place local-region ... (4 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :manner 标清; 播放-01 :ARG0 broadcast-program; 播放-01 :manner 高清; identity-91 :aspect state; 接收-01 :medium or; or ... (22 more)
  you have, the gold does not: 频道 :mod 1台; 1台; 播放-01 :ARG1 频道; 播放-01 :medium 标清; 播放-01 :medium 高清; identity-91 :mod 分别; 分别; 接收-01 :medium and; and; and :op1 有线电视; 有线电视; and :op2 宽带电视; 宽带电视; and :op3 卫星电视 ... (13 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; and :op2 频道; company :part 频道; 播放-01 :ARG0 频道; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region; country-region :name name; name; name :op1 "加东" ... (5 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 频道 :possessor company; 不同-01 :ARG1 频道; 频道 :possessor company; identity-91 :ARG1 company; 播放-01 :ARG0 company; 播放-01 :ARG1 频道; 播放-01 :manner 各自; 各自; 版 :mod 加东; 加东; 版 :mod 加西; 加西
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; and :op2 获-01; 获-01 :ARG1 牌照; 电视 :mod 收费; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 创办-01; consecutive :op2 获-01; 获-01 :ARG1 发放-01; 牌照 :mod 收费; consecutive :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播-01; 启-01 :temporal date-entity; date-entity; date-entity :year 1982; 启-01 :mod 并; 并 ... (1 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 社群 :part 族裔; 族裔 :mod 少数; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; name :op1 "甘比街"; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :topic 广播-01; 社群 :mod 少数; 社群 :mod 族裔; 语言 :example and; 总部 :possessor company; name :op1 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 允许-01 :aspect state; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户
  you have, the gold does not: 播放-01 :aspect habitual; 允许-01 :mod 并; 并; 允许-01 :aspect habitual; 来自-01 :ARG1 收费; 收费; 收费 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; but-91 :ARG2 批-01; 批-01; 批-01 :ARG0 当局; 批-01 :ARG1 予-01; 予-01; 予-01 :ARG0 当局; 予-01 :ARG1 牌照; 予-01 :ARG2 company; have-rel-role-91 :ARG1 individual-person ... (12 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费; 收费; but-91 :ARG2 批予-00; 批予-00; 批予-00 :ARG0 当局; 批予-00 :ARG1 牌照; 批予-00 :ARG2 company; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 父; 创办-01 :place city; city; city :name name ... (3 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02; 加入-02 :ARG0 当局; 加入-02 :ARG1 条款; 加入-02 :ARG2 牌照; 牌照 :mod 电视; 电视 :medium language; language; language :name name; 加入-02 :aspect performance; and :op2 限制-02; 限制-02 :ARG0 当局 ... (39 more)
  you have, the gold does not: and :op1 认为-01; 支持-01 :polarity -; 电视台 :mod 中文; 中文; 竞争-01 :manner 相互; 竞争-01 :aspect activity; 认为-01 :cause 处于-01; 处于-01 :ARG0 业; 业; 业 :mod 广播; 广播; 业 :mod 电视; 业 :place company; 阶段 :mod 起步 ... (47 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :mod 旗下; 旗下; company :possessor individual-person; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 斥资-01 :ARG2 monetary-quantity; 斥资-01 :aspect performance
  you have, the gold does not: individual-person :part company; and :op1 收购-01; 收购-01 :ARG0 and; 收购-01 :manner 斥资-00; 斥资-00; 斥资-00 :ARG1 monetary-quantity; 收购-01 :ARG0 and; monetary-quantity :unit 元; 元; 收购-01 :mod 并; 并; 收购-01 :aspect performance; 宣布-01 :temporal date-entity; date-entity ... (1 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01 :mod 分别; 批准-01 :temporal and; 改组-01 :ARG0 台; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company; 属-02 :mod 原; 原; 属-02 :aspect state; 改组-01 :end-state company; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company ... (4 more)
  you have, the gold does not: and :op1 获-01; 获-01; 获-01 :ARG0 交易; 获-01 :ARG1 批准-01; 获-01 :temporal and; 获-01 :mod 分别; 获-01 :aspect performance; 改组-01 :ARG1 台; 属-01 :ARG1 牌照; 属-01; 属-01 :ARG0 company; 改组-01 :ARG2 company; 属-01 :ARG1 牌照; 属-01 ... (4 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; and :op3 开始-01; 开始-01 :ARG0 company; company; 播放-01 :aspect habitual; 开始-01 :aspect state ... (4 more)
  you have, the gold does not: but-91 :ARG1 and; 继续-01 :ARG1 广播-01; 广播-01 :place 以内; 语言 :mod 服务; 服务; and :op3 播放-01; 播放-01 :mod 并; 并; 播放-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; 售-01 :ARG2 company; 售-01 :aspect process; 计划-01 :aspect endeavor; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中 ... (1 more)
  you have, the gold does not: 计划-01 :ARG1 售予-01; 售予-01; 售予-01 :ARG0 company; 售予-01 :ARG1 company; 售予-01 :ARG2 company; name :op3 "集团"; 售予-01 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG1 发展-01; 发展-01; 发展-01 :ARG1 company; name :op2 "时代"; 发展-01 :aspect process ... (3 more)
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 转型-01 :end-state 频道; 广播 :mod 地面; 转型-01 :aspect process; and :op2 加入-02; 加入-02; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 节目 ... (5 more)
  you have, the gold does not: and :op1 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG1 thing; 转型-03 :ARG2 频道; 频道 :mod 地面; 转型-03 :ARG3 电视台; 转型-03 :aspect performance; and :op2 加入-01; 加入-01; 加入-01 :ARG0 company; 加入-01 :ARG1 电视节目; 电视节目; 电视节目 :medium 语言 ... (4 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process; 无意-01 :aspect state; 听证会 :place government-organization; government-organization ... (1 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :mod 无意; 无意; 放弃-01 :aspect state; 听证会 :mod organization; organization; organization :name name; 表示-01 :mod 并; 并; and :op3 告吹-01; 告吹-01 ... (6 more)
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 转型-01 :aspect performance; 转移-01 :ARG2 移民; 移民 :mod country-region; country-region; country-region :name name; 讲-01 :aspect state; 转移-01 :ARG3 and ... (35 more)
  you have, the gold does not: 改革-01 :cause 增加-01; and :op2 country; 增加-01 :aspect process; and :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 转型-03 :temporal date-entity; 转型-03 :aspect performance; 转移-01 :ARG2 and; 移民 :mod 中国; 中国; 移民 :mod 台湾; 台湾 ... (15 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; name :op2 "亚洲"; name :op3 "电视"; 调往-01 :ARG2 company; company; company :name name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"; 播放-01 :aspect habitual; 调往-01 :mod 亦 ... (1 more)
  you have, the gold does not: 市场 :possessor 移民; 顶替-01 :mod 则; 则; and :op2 播放-01; name :op1 "亚洲"; name :op2 "电视"; company :place city; city; city :name name; 掉-00 :ARG1 播放-01; 掉-00; 掉-00 :ARG2 company; 掉-00 :aspect performance; 播放-01 :mod 亦 ... (1 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 申请-01 :ARG1 改-01; 改-01; 改-01 :ARG1 牌照; 改-01 :ARG2 电视; 电视 :mod 全国性; 改-01 :ARG3 电视; 电视 :mod 地区性; 改-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and; and :op1 批-01; 批-01 :ARG1 申请; 申请; and :op2 开始-01; 开始-01 :ARG0 company; 开始-01 :mod 亦; 开始-01 :temporal date-entity; 开始-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 批-01; 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; consecutive :op2 播放-01; 播放-01 :mod 亦; 播放-01 :temporal date-entity
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 迁至-01 :ARG1 总部; 总部 :place city; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :companion company; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同 ... (9 more)
  you have, the gold does not: 迁至-01 :ARG1 and; and; and :op1 总部; 总部 :mod 加西温哥华; 加西温哥华; 总部 :possessor 台; 台; 台 :mod 该; 该; and :op2 company; company :part building; 采用-01 :ARG0 总部; 用具 :mod 摄影; 采用-01 :manner 全面
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 频道 :mod 另一条; 另一条; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 频道 :mod 收费; 创办-01 :aspect performance; 申请-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name ... (2 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :mod 一直; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 台; 台; 台 :mod 该; 该; 启-01 :temporal 一直; 启-01 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :aspect process; and :op2 批-01; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: consecutive; consecutive :op1 申请-01; 创办-01 :aspect performance; consecutive :op2 批-01; 批-01 :ARG1 申请-01; consecutive :op3 启-01; 启-01 :ARG0 broadcast-program; 启-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市" ... (5 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; and :op1 country-region; country-region; country-region :name name; name; name :op1 "中国"; name :op2 "大陆"; and :op2 country-region; country-region; country-region :name name; name; name :op1 "台湾" ... (5 more)
  you have, the gold does not: and :op1 播放-01; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :manner 重点; and :op2 购-01; 购-01; 购-01 :ARG1 电视剧; 购-01 :source and; and ... (6 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东; and :op2 西 ... (5 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :unit 文件; 文件; 电视剧 :mod 该; 该; 迎合-01 :ARG0 电视剧; 观众 :mod 时区; 迎合-01 :aspect habitual; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸 ... (5 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :mod 亦 ... (7 more)
  you have, the gold does not: 制作-01 :ARG0 company; 制作-01 :ARG1 电视节目; 电视节目; 制作-01 :mod 自; 自; 制作-01 :mod 亦; subtract-91 :ARG1 制作-01; 购入-01 :ARG0 company; 购入-01 :ARG1 电视节目; 电视节目; 购入-01 :source 海外; 购入-01 :aspect habitual; 制作-01 :purpose 满足-01; 满足-01 :ARG0 电视节目 ... (6 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 节目 :duration 长度; 节目; identity-91 :temporal 工作日 ... (2 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :possessor company; identity-91 :ARG1 节目; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《"; name :op2 "晚间"; name :op3 "新闻"; name :op4 "》"; 长度 :possessor 节目; 长度 :temporal 工作日 ... (10 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: and :op1 引入-01; 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; and :op2 节目; 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; company :place country-region ... (12 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 引入-01; 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; 引入-01 :aspect habitual; and :op3 播出-01; 播出-01; 播出-01 :ARG1 新闻节目 ... (11 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; range :op2 date-entity; 介乎-01 :ARG0 节目; 播放-01 :ARG1 节目; 节目 :medium language; 介乎-01 :ARG1 range; range; range :op1 date-entity; range :op2 date-entity ... (1 more)
  you have, the gold does not: 时段 :mod 节目; 时段 :medium language; 时段 :possessor company; 介乎-01 :ARG1 between; between; between :op1 date-entity; between :op2 date-entity; 介乎-01 :ARG0 时段; 时段; 时段 :mod 节目; 时段 :medium language; 介乎-01 :ARG1 between; between; between :op1 date-entity ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative identity-91(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 播-01(s6)) ... (217 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (获-01(s6) :overlap date-entity(s6)); (获-01(s6) :after 启-01(s6)); (启-01(s6) :overlap date-entity(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :before 服务-01(s7)); (document-creation-time :before 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 来自-01(s8)); (document-creation-time :before 取消-01(s8)); (取消-01(s8) :overlap date-entity(s8)); (author :full-negative 播放-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (申请-01(s9) :overlap date-entity(s9)); (申请-01(s9) :after 批予-00(s9)); (批予-00(s9) :overlap date-entity(s9)); (author :full-affirmative 批予-00(s9)) ... (125 more)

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
