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
- Recorded words from news gold: 水浸 → `(浸-01 :ARG2 (水))`; 超过 N → `(超过-01 :ARG1 N)`, not 逾-01; 无需 上班 → `(上班-01 :polarity -)`; 不战而降 → `不战而降-01` (one predicate); 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 开始 + V in news → `(V :ARG1-of (开始-01))`. In wiki text, 开始 + V is the head instead: `(开始-01 :ARG0 subject :ARG1 (V-01 :ARG0 subject))` (gold zh-t0003 s13, s20).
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
- X ，因此 Y, where 因此 points back to clauses earlier in the same sentence, and 有见于/见 X ，Y → `(have-reason-91 :ARG1 Y :ARG2 X)` at the root, with several clauses joined by `and` on either side. Do not write `:reason (thing :refer-person 3rd)` here and do not wrap the sentence in but-91 (gold zh-t0003 s10, s16, s17: 新时代 改变 初衷 ， 表示 无意 … ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 :ARG0 (计划)) :ARG2 (and :op1 (改变-01 …) :op2 (表示-01 …)))`).
- Senses from gold zh-t0003: - 售予 X → `售-01` (ARG2 the buyer). 批予 → `(批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient))`. - 申请 获批 → `(批-01 :ARG1 (申请))`, with 申请 a bare noun. - 购自 → `购自-01` (ARG2 the source), as a relative clause on the bought thing. - 无意 V → `(无意-01 :ARG0 X :ARG1 V)`, never `:mod` or `:polarity -`. - 告吹 → `告吹-00`. - 自制 / 有 自制 节目 → `(自制-01 :ARG0 X :ARG1 (节目))`, with no have-91. - 改为 → `改为-01` (ARG1 the thing changed, ARG2 the new thing). - 加入 节目 → `加入-02`.
- 转型 为 X / 改组 为 X → `转型-01`/`改组-01` with the new form as `:end-state X` and the old form (从 Y) as `:source Y` (gold zh-t0003 s12, s15, s17). Never 转型-03 with ARG2/ARG3, and never `:goal`.
- Station-description words from zh-t0003: - 收费 before a noun → `(电视台 :mod (收费-01))`. - 每天 alone → `:frequency (每天)`; use rate-entity-91 only with a count (每天 两次). - 起步 阶段 → `(阶段 :temporal-of (起步-01))`. - 台湾, 中国 大陆, 加东 and 加西 → `country-region`, never country or a bare noun.

## Edits so far (most recent last)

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
- applied modify: Both runs wrote consecutive in a wiki company history where gold has and
- applied add: Both runs used :reason thing / but-91 / consecutive where gold has have-reason-91 root
- applied modify: Wiki gold makes 开始-01 the head, contrary to the news-only note
- applied add: Both runs guessed -00 or wrong senses for these verbs
- applied add: Both runs wrote 转型-03 ARG2/ARG3 or :goal; gold uses :end-state/:source
- applied add: Both runs left these bare or mistyped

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
        :ARG2 (s1g / 指挥
            :mod (s1g1 / 国家)
            :mod (s1g2 / 一级))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1x / 军衔
            :mod (s1s / 少将
                :mod (s1l / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1h / and
            :op1 (s1u1 / school
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / school
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1e / 考入-01
        :ARG0 s1p
        :ARG1 (s1m / armed-organization
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / consecutive
    :op1 (s2t / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2h / and
            :op1 (s2r1 / 演奏员
                :ARG3-of (s2o1 / have-org-role-91
                    :ARG2 (s2m / armed-organization
                        :name (s2n / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s2r2 / 指挥)
            :op3 (s2r3 / 队长
                :mod (s2z / 乐队))
            :op4 (s2r4 / 团长
                :mod (s2y / 副))
            :op5 (s2r5 / 团长))
        :duration (s2b / between
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2u / 任-01
        :ARG0 s2i
        :ARG1 (s2r6 / 总监
            :mod (s2x / 音乐)
            :ARG3-of (s2o2 / have-org-role-91
                :ARG2 s2m))
        :temporal (s2w / 现)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3r1 / have-org-role-91
        :ARG1 (s3p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3o1 / political-organization
            :name (s3n1 / name :op1 "全国" :op2 "政协")
            :ord (s3d / and
                :op1 (s3q1 / ordinal-entity :value 11 :unit (s3u1 / 届))
                :op2 (s3q2 / ordinal-entity :value 12 :unit (s3u2 / 届))))
        :ARG3 (s3t1 / 委员)
        :temporal (s3w / 同时)
        :mod (s3m / 也)
        :aspect state)
    :op2 (s3r2 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o2 / organization
            :name (s3n2 / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3t2 / 委员)
        :aspect state)
    :op3 (s3r3 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o3 / association
            :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3t3 / 主席)
        :aspect state)
    :op4 (s3r4 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o4 / association
            :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3t4 / 理事)
        :aspect state)
    :op5 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3j1 / 政府)
            :mod (s3j2 / 特殊)
            :ARG1-of (s3f / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :cause (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥
            :topic (s4y / 演奏-01
                :ARG1 (s4g / 国歌)
                :aspect performance)
            :place (s4h / 活动
                :mod (s4h1 / 庆典)
                :mod (s4h2 / 重大)
                :mod (s4h3 / 国家)))
        :mod (s4m / 曾)
        :frequency (s4f / 次
            :quant (s4q / 多))
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5t / 提出-01
        :ARG0 (s5p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5x / 提案-01
            :ARG1 (s5l / 立法-01
                :affectee (s5g / 国歌)
                :aspect performance))
        :temporal (s5h / 后
            :op1 (s5c / 当选-01
                :ARG0 s5p
                :ARG1 (s5r / 委员
                    :ARG3-of (s5o / have-org-role-91
                        :ARG2 (s5z / political-organization
                            :name (s5n / name :op1 "全国" :op2 "政协"))))
                :temporal (s5d / date-entity :year 2008)
                :aspect performance))
        :duration (s5u / temporal-quantity :quant 10 :unit (s5y / 年))
        :mod (s5m1 / 连续)
        :mod (s5m2 / 都)
        :place (s5k / 会议
            :mod (s5k1 / 全国)
            :mod (s5k2 / 政协))
        :aspect performance)
    :op2 (s5v / 成为-01
        :ARG0 s5p
        :ARG1 (s5w / 人
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :affectee (s5g2 / 国歌)
                    :aspect performance)
                :aspect state)
            :mod (s5q / 主要))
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
        :place (s6h / city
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
        :ARG0 (s7p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s7d / 宣传队
            :mod (s7e / 学校))
        :temporal (s7g / and
            :op1 (s7y1 / 年级
                :ord (s7o1 / ordinal-entity :value 3)
                :mod (s7x / 小学))
            :op2 (s7y2 / 年级
                :ord (s7o2 / ordinal-entity :value 4)))
        :aspect performance)
    :op2 (s7z / 自学-01
        :ARG0 s7p
        :ARG1 (s7q / 乐器
            :mod (s7r / 民族)
            :example (s7h / and
                :op1 (s7h1 / 竹笛)
                :op2 (s7h2 / 口琴)
                :op3 (s7h3 / 二胡)
                :op4 (s7h4 / 等)))
        :ARG1-of (s7k / 开始-01
            :aspect performance)
        :aspect performance)
    :op3 (s7y / 演奏-01
        :ARG0 s7p
        :ARG1 (s7s / and
            :op1 (s7s1 / 歌
                :mod (s7s2 / 语录))
            :op2 (s7s3 / 片段
                :mod (s7s4 / 样板戏)))
        :instrument (s7u / 乐器
            :quant (s7v / 一些))
        :mod (s7m / 已经)
        :temporal (s7t / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8w / 为主-01
        :ARG0 (s8h / and
            :op1 (s8x1 / 学习-01
                :ARG0 (s8p / individual-person :refer-person 3rd :refer-number singular)
                :ARG1 (s8m / 音乐)
                :aspect state)
            :op2 (s8x2 / 了解-02
                :ARG0 s8p
                :ARG1 s8m
                :aspect state))
        :ARG1 (s8y / 摸索-02
            :ARG0 s8p
            :aspect state)
        :temporal (s8t / 幼年)
        :mod (s8z / 主要)
        :aspect state)
    :op2 (s8j / 尽显-00
        :ARG0 (s8k / 天赋
            :mod s8m
            :possessor s8p)
        :temporal (s8u / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9x / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age 13)
        :ARG1 (s9y / 年龄)
        :temporal (s9b / 底
            :part-of (s9d / date-entity :year 1968))
        :aspect performance)
    :op2 (s9z / 报名-01
        :ARG0 s9p
        :purpose (s9w / 参加-01
            :ARG0 s9p
            :ARG1 (s9g / 工程兵)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s10h / and
            :op1 (s10x1 / 体检)
            :op2 (s10x2 / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10p
        :polarity -
        :cause (s10m / 满-01
            :polarity -
            :ARG0 s10p
            :ARG1 (s10y / 要求
                :mod (s10z / 年龄))
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 招生-01
        :ARG0 (s11j / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11v / province
            :name (s11n2 / name :op1 "山东"))
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n3 / name :op1 "高密")
            :mod (s11z / 整个))
        :ARG2 (s11m / 名额
            :quant 8
            :unit (s11u / 个))
        :mod (s11o / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12r / 入选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "于海"))
        :polarity -
        :cause (s12d / 导致-01
            :ARG0 (s12k / 咳嗽-01
                :ARG0 s12p
                :aspect process)
            :ARG1 (s12h / have-91
                :ARG1 (s12f / 肺部
                    :part-of s12p)
                :ARG2 (s12g / 钙化点)
                :aspect state)
            :aspect state)
        :aspect performance)
    :ARG2 (s12j / 接到-01
        :ARG0 s12p
        :ARG1 (s12t / 通知-01
            :ARG2 s12p
            :ARG1 (s12x / 体检-01
                :ARG0 s12p
                :mod (s12y / 再次)
                :aspect performance)
            :aspect performance)
        :temporal (s12h2 / 后
            :op1 (s12q / temporal-quantity
                :quant (s12q2 / 数)
                :unit (s12u / 天)))
        :cause (s12c / 空缺-01
            :ARG0 (s12m / 名额
                :quant 1
                :unit (s12u2 / 个)
                :place (s12l / 临县))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / consecutive
    :op1 (s13t / 通过-03
        :ARG0 (s13p / individual-person :refer-person 3rd :refer-number singular
            :ARG0-of (s13m / 满-01
                :polarity -
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :aspect state))
        :ARG1 (s13x / 体检-01
            :ARG0 s13p
            :aspect performance)
        :manner (s13s / 顺利)
        :temporal (s13w / 后来)
        :temporal (s13d / 当时)
        :aspect performance)
    :op2 (s13e / 考入-01
        :ARG0 s13p
        :ARG1 (s13j / armed-organization
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :mod (s13c / 成功)
        :reason (s13r / 凭借-01
            :ARG0 s13p
            :ARG1 (s13h / and
                :op1 (s13y1 / 努力
                    :possessor s13p)
                :op2 (s13y2 / 天赋
                    :possessor s13p))
            :aspect state)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 学习-01
    :ARG0 (s14p / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14m / 音乐)
    :ARG1-of (s14k / 开始-01
        :aspect performance)
    :mod (s14c / 才)
    :manner (s14z / 正式)
    :temporal (s14h / 后
        :op1 (s14e / 考入-01
            :ARG0 s14p
            :ARG1 (s14j / armed-organization
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect activity)

# ::snt 15
# sentence level graph:
(s15x / 接触-00
    :ARG0 (s15p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s15y / 乐器
        :mod (s15z / 西洋))
    :polarity -
    :manner (s15m / 完全)
    :temporal (s15h / 前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15j / 家乡)
            :aspect performance))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16x / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16p / individual-person :refer-person 3rd :refer-number singular)
    :ARG2 (s16c / 吹奏-01
        :ARG0 s16p
        :ARG1 (s16d / 单簧管)
        :aspect performance)
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16m / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17h / have-91
        :ARG1 (s17x / 学员
            :part-of (s17j / armed-organization
                :name (s17n / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :mod (s17z / 专业)
            :topic (s17s / 学习-01)
            :ARG1-of (s17i / identity-91
                :ARG2 (s17q / temporal-quantity
                    :quant 1
                    :unit (s17u / 小时)
                    :mod (s17b / 不到))))
        :frequency (s17r / rate-entity-91
            :ARG1 1
            :ARG2 (s17r2 / temporal-quantity :quant 1 :unit (s17d / 天)))
        :mod (s17o / 只)
        :cause (s17c / 处于-01
            :ARG0 (s17e / implicit-argument)
            :ARG1 (s17k / 时期
                :temporal-of (s17v / event
                    :name (s17n2 / name :op1 "文化" :op2 "大革命")))
            :temporal (s17y / 当年)
            :aspect state)
        :aspect state)
    :ARG2 (s17f / and
        :op1 (s17g / 练习-01
            :ARG0 (s17p / individual-person :refer-person 3rd :refer-number singular)
            :ARG1 (s17w / 单簧管)
            :manner (s17m / 偷偷)
            :mod (s17y2 / 也)
            :temporal (s17ti / 时间
                :temporal-of (s17xx / 休息-01
                    :ARG0 (s17ren / 人
                        :mod (s17bie / 别))
                    :aspect activity))
            :aspect habitual)
        :op2 (s17l / 学习-01
            :ARG0 s17p
            :ARG1 (s17h2 / and
                :op1 (s17c1 / 视唱练耳)
                :op2 (s17c2 / 理论
                    :mod (s17c3 / 音乐)))
            :aspect habitual)))

# ::snt 18
# sentence level graph:
(s18x / 掌握-01
    :ARG0 (s18p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :part-of (s18z / 乐器
            :mod (s18w / 西洋)))
    :reason (s18r / 凭借-01
        :ARG0 s18p
        :ARG1 (s18h / and
            :op1 (s18q1 / 勤奋)
            :op2 (s18q2 / 悟性))
        :aspect state)
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19x / 脱颖而出-01
        :ARG0 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :place (s19k / 考核
            :mod (s19t / 之后))
        :aspect performance)
    :op2 (s19y / 进入-01
        :ARG0 s19p
        :ARG1 (s19j / 阶段
            :topic (s19s / 学习-01
                :place (s19h / 院校))
            :mod (s19m1 / 正规)
            :mod (s19m2 / 紧张))
        :temporal (s19u / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20t / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20h / and
            :op1 (s20r1 / 演奏员
                :ARG3-of (s20o / have-org-role-91
                    :ARG2 (s20m / armed-organization
                        :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s20r2 / 指挥)
            :op3 (s20r3 / 队长
                :mod (s20z / 乐队))
            :op4 (s20r4 / 团长
                :mod (s20y / 副)))
        :duration (s20b / between
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :temporal (s20w / 先后)
        :aspect state)
    :op2 (s20e / 出任-01
        :ARG0 s20p
        :ARG1 (s20r5 / 团长
            :ARG3-of (s20o2 / have-org-role-91
                :ARG2 (s20m2 / armed-organization
                    :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20u / 不再-01
        :ARG0 (s20q / 担任-01
            :ARG0 s20p
            :ARG1 s20r5
            :aspect state)
        :temporal (s20x / 至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21x / 办-01
        :ARG0 (s21i / implicit-argument)
        :ARG1 (s21j / association
            :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :manner (s21m / 自)
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21y / 推举-01
        :ARG1 s21i
        :ARG2 (s21z / 主席
            :mod (s21w / 首任)
            :ARG3-of (s21o / have-org-role-91
                :ARG2 s21j))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 举办-01
    :ARG0 (s22i / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22t / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / consecutive
    :op1 (s23x / 放到-01
        :ARG0 (s23p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力
            :quant (s23q / 更多))
        :ARG2 (s23h / and
            :op1 (s23t1 / 推广-01
                :ARG1 (s23g / 管乐)
                :aspect process)
            :op2 (s23t2 / 普及-01
                :ARG1 s23g
                :aspect process))
        :temporal (s23b / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23y / 举办-01
        :ARG0 s23p
        :ARG1 (s23k / 讲座
            :mod (s23k1 / 音乐)
            :mod (s23k2 / 普及))
        :place (s23l / 高校
            :mod (s23l1 / 各大))
        :temporal (s23w / 先后)
        :aspect habitual)
    :op3 (s23z / 演出-01
        :ARG0 s23p
        :place (s23m / and
            :op1 (s23m1 / 部队)
            :op2 (s23m2 / 学校)
            :op3 (s23m3 / 机关)
            :op4 (s23m4 / 厂矿)
            :mod (s23m5 / 各地
                :mod (s23m6 / 全国)))
        :manner (s23o / 带-01
            :ARG0 s23p
            :ARG1 (s23r / 队)
            :aspect performance)
        :frequency (s23f / 经常)
        :mod (s23c / 还)
        :aspect habitual)
    :op4 (s23v / 欢迎-01
        :ARG1 s23p
        :manner (s23e / 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 担任-01
        :ARG0 (s24p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24h / and
            :op1 (s24r1 / 执委
                :mod (s24g / 评审-01
                    :ARG1 (s24z / 资格
                        :mod (s24y / 系列
                            :mod (s24y1 / 艺术)
                            :mod (s24y2 / 专业
                                :mod (s24y3 / 音乐))
                            :part-of (s24j / armed-organization
                                :name (s24n / name :op1 "解放军"))))))
            :op2 (s24r2 / 主任
                :mod (s24m / 副)))
        :mod (s24c / 还)
        :aspect state)
    :op2 (s24w / 担任-01
        :ARG0 s24p
        :ARG1 (s24r3 / 评委
            :mod (s24b / 比赛
                :quant (s24q / 许多)
                :mod (s24b1 / 全国性)
                :mod (s24b2 / 音乐)))
        :aspect state)
    :op3 (s24v / 担任-01
        :ARG0 s24p
        :ARG1 (s24r4 / 评委
            :mod (s24d / 大赛
                :mod (s24d1 / 国际)
                :mod (s24d2 / 管乐)))
        :place (s24k / 国外)
        :frequency (s24f / 次
            :quant (s24f1 / 多))
        :aspect habitual)
    :op4 (s24u / 聘-01
        :ARG0 (s24e / government-organization
            :name (s24n2 / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24r5 / 常委
            :ARG3-of (s24o / have-org-role-91
                :ARG2 (s24t / organization
                    :name (s24n3 / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24d3 / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i / implicit-predicate)
    :op2 (s25b / identity-91
        :ARG1 (s25p / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25c / 教授
            :mod (s25d / 兼职)
            :ARG3-of (s25o / have-org-role-91
                :ARG2 (s25u / school
                    :quant (s25q / 十余)
                    :unit (s25w / 所)
                    :example (s25e / and
                        :op1 (s25s1 / school
                            :name (s25n1 / name :op1 "北京" :op2 "大学"))
                        :op2 (s25s2 / school
                            :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                        :op3 (s25s3 / school
                            :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                        :op4 (s25s4 / 等)))))
        :mod (s25m / 也)
        :aspect state)
    :op3 (s25x / 策划-01
        :ARG0 s25p
        :ARG1 (s25h / 活动
            :mod (s25h1 / 大型)
            :example (s25f / and
                :op1 (s25f1 / festival
                    :name (s25n4 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25n5 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                :op3 (s25f3 / event
                    :name (s25n6 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                :op4 (s25f4 / 等)))
        :aspect performance)
    :op4 (s25y / 担任-01
        :ARG0 s25p
        :ARG1 (s25r / 总监
            :mod (s25z / 艺术))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26x / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26r / 委员
            :ARG3-of (s26o / have-org-role-91
                :ARG2 (s26z / political-organization
                    :name (s26n2 / name :op1 "全国" :op2 "政协")
                    :ord (s26q / ordinal-entity :value 11 :unit (s26u / 届)))))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26y / 进入-01
        :ARG0 s26p
        :ARG1 (s26j / 政界)
        :purpose (s26c / 参政-00
            :ARG0 s26p
            :aspect performance)
        :temporal (s26t / 从此)
        :aspect performance)
    :op3 (s26w / 连任-01
        :ARG0 s26p
        :temporal (s26d2 / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s27x / 提案-01
        :ARG1 (s27l / 立法-01
            :affectee (s27g / 国歌)
            :aspect performance))
    :temporal (s27h / 后
        :op1 (s27c / 当选-01
            :ARG0 s27p
            :ARG1 (s27r / 委员
                :ARG3-of (s27o / have-org-role-91
                    :ARG2 (s27z / political-organization
                        :name (s27n / name :op1 "全国" :op2 "政协"))))
            :temporal (s27d / date-entity :year 2008)
            :aspect performance))
    :duration (s27u / temporal-quantity :quant 10 :unit (s27y / 年))
    :mod (s27m1 / 连续)
    :mod (s27m2 / 都)
    :place (s27k / 会议
        :mod (s27k1 / 全国)
        :mod (s27k2 / 政协))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28x / 表示-01
    :ARG0 (s28p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG0 (s28u / 使用-01
            :ARG1 (s28g / 国歌)
            :aspect state)
        :ARG1 (s28l / 乱象
            :quant (s28q / 一些)
            :example (s28h / and
                :op1 (s28d / 改变-01
                    :ARG0 (s28i / implicit-argument)
                    :ARG1 (s28e / and
                        :op1 (s28e1 / 速度
                            :part-of s28g)
                        :op2 (s28e2 / 情绪
                            :part-of s28g))
                    :manner (s28m / 随意)
                    :aspect habitual)
                :op2 (s28f / and
                    :op1 (s28f1 / 嬉笑-00
                        :ARG0 (s28i2 / implicit-argument)
                        :aspect habitual)
                    :op2 (s28f2 / 打闹-00
                        :ARG0 s28i2
                        :aspect habitual)
                    :temporal (s28y / 演唱-01
                        :ARG1 s28g
                        :aspect process))
                :op3 (s28k / 播放-01
                    :ARG1 s28g
                    :place (s28z / and
                        :op1 (s28z1 / 婚丧)
                        :op2 (s28z2 / 活动
                            :mod (s28z3 / 商业)))
                    :aspect habitual)))
        :temporal (s28t / 近年来)
        :aspect performance)
    :place (s28w / 会)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29x / 行为-01
    :ARG0 (s29p / 人
        :quant (s29q / 有))
    :ARG2 (s29g / 国歌)
    :manner (s29h / and
        :op1 (s29h1 / 不尊重-01
            :ARG1 s29g
            :aspect state)
        :op2 (s29h2 / 亵渎-01
            :ARG1 s29g
            :aspect state)
        :op3 (s29h3 / 侮辱-01
            :ARG1 s29g
            :mod (s29m / 甚至)
            :aspect state))
    :example (s29y / 篡改-01
        :ARG0 (s29r / 人
            :quant (s29s / 一些))
        :ARG1 s29g
        :ARG2 (s29e / and
            :op1 (s29e1 / 二奶歌)
            :op2 (s29e2 / 炒股歌)
            :op3 (s29e3 / 等))
        :aspect performance)
    :mod (s29o / 还)
    :aspect habitual)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30x / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30y / 变动-00
            :ARG1 s30g
            :quant (s30q / 几)
            :unit (s30u / 次))
        :temporal (s30t / 历史)
        :aspect performance)
    :op2 (s30z / 统一-01
        :ARG1 (s30v / 版本
            :mod (s30v1 / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30h / have-91
        :ARG1 s30g
        :ARG2 (s30b / 标准
            :mod (s30c / 统一)
            :polarity -)
        :topic (s30d / and
            :op1 (s30d1 / 速度
                :mod (s30d3 / 唱奏))
            :op2 (s30d2 / 力度)
            :op3 (s30d4 / 等))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / consecutive
    :op1 (s31x / 看到-01
        :ARG0 (s31p / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31j / 新闻
            :topic (s31f / 发现-01
                :ARG0 (s31m / 音乐家
                    :age 70
                    :mod (s31m1 / 老))
                :ARG1 (s31h / have-91
                    :ARG1 (s31v / 版本
                        :mod (s31v1 / 曲谱
                            :mod (s31v2 / 国歌))
                        :ARG1-of (s31y / 引用-01
                            :place (s31b / 报道
                                :mod (s31b1 / 媒体))
                            :aspect performance))
                    :ARG2 (s31e / 错误
                        :quant (s31q / 几十)
                        :unit (s31u / 处))
                    :aspect state)
                :aspect performance))
        :temporal (s31d / date-entity :year 2017 :month 6)
        :temporal (s31t / 提交-01
            :ARG1 (s31c / 草案
                :mod (s31l / law
                    :name (s31n2 / name :op1 "国歌法")))
            :ARG2 (s31g / government-organization
                :name (s31n3 / name :op1 "全国" :op2 "人大" :op3 "常委会"))
            :purpose (s31i / 初审)
            :aspect performance)
        :aspect performance)
    :op2 (s31w / 表示-01
        :ARG0 s31p
        :ARG1 (s31z / 应该-01
            :polarity -
            :ARG1 (s31k / 现象
                :mod (s31k1 / 这些))
            :degree intensifier
            :aspect state)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32x / 表示-01
    :ARG0 (s32p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s32h / have-91
        :ARG1 (s32y / 意识
            :mod (s32y1 / 教育)
            :possessor (s32g / 国歌))
        :ARG2 (s32q / 问题)
        :mod (s32m / 也)
        :temporal (s32t / 当时)
        :aspect state)
    :temporal (s32f / 发表-01
        :ARG0 s32p
        :ARG1 (s32w / 文章)
        :medium (s32n / newspaper
            :name (s32n2 / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :mod (s32c / 还)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33x / 认为-01
    :ARG0 (s33p / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33h / have-cause-91
        :ARG1 (s33b / 须-01
            :ARG0 (s33i / implicit-argument)
            :ARG1 (s33l / 立法-01
                :affectee (s33g / 国歌)
                :purpose (s33y / 保护-01
                    :ARG1 s33g
                    :aspect state)
                :aspect performance)
            :aspect state)
        :ARG2 (s33a / and
            :op1 (s33d / identity-91
                :ARG1 s33g
                :ARG2 (s33e / and
                    :op1 (s33e1 / 声音
                        :ord (s33o / ordinal-entity :value 1)
                        :possessor (s33c / 国家))
                    :op2 (s33e2 / 标志
                        :possessor (s33e3 / 声音
                            :possessor s33c)))
                :aspect state)
            :op2 (s33z / 保护-01
                :ARG0 (s33f / 法律)
                :ARG1 s33g
                :mod (s33m / 理应)
                :aspect state)))
    :reason (s33r / thing :refer-person 3rd :refer-number singular)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s34f / 反映-02
        :ARG1 (s34h / and
            :op1 (s34h1 / 精神
                :mod (s34h4 / 民族))
            :op2 (s34h2 / 情结
                :mod (s34h5 / 爱国主义))
            :op3 (s34h3 / 故事
                :mod (s34c / country
                    :name (s34n / name :op1 "中国")))
            :ARG1-of (s34s / 渗透-00
                :place (s34g / 国歌)))
        :manner (s34l / 立法-01
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 表决-01
    :ARG0 (s35h / 会议
        :ord (s35o1 / ordinal-entity :value 3 :unit (s35u1 / 次))
        :mod (s35m / 全体)
        :part-of (s35h2 / 会议
            :ord (s35o2 / ordinal-entity :value 29 :unit (s35u2 / 次))
            :part-of (s35g / government-organization
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35o3 / ordinal-entity :value 12 :unit (s35u3 / 届)))))
    :ARG1 (s35y / 通过-01
        :ARG1 (s35l / law
            :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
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
                :op1 (s36e1 / exist-91
                    :ARG1 (s36g1 / 国歌)
                    :ARG2 (s36s1 / 故事
                        :mod (s36c / country
                            :name (s36n2 / name :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36g1
                    :ARG2 (s36s2 / 精神
                        :mod (s36m / 民族))
                    :aspect state)
                :op3 (s36h / 喝彩-00
                    :ARG0 (s36w / person :refer-person 1st :refer-number plural)
                    :ARG1 (s36l / 立法-01
                        :affectee s36g1
                        :mod (s36z / 终于)
                        :aspect performance)
                    :aspect performance))))
    :temporal (s36t / 后
        :op1 (s36d / 宣布-01
            :ARG1 (s36y / 通过-01
                :aspect performance)
            :aspect performance))
    :mod (s36u / 也)
    :reason (s36r / thing :refer-person 3rd :refer-number singular)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37i / implicit-predicate)
    :op2 (s37x / 呼吁-01
        :ARG0 (s37p / individual-person
            :name (s37n / name :op1 "于海"))
        :ARG2 (s37y / 让-02
            :ARG0 (s37e / implicit-argument)
            :ARG1 (s37k / 孩子
                :quant (s37q / 更多))
            :ARG2 (s37l / 喜欢-01
                :ARG0 s37k
                :ARG1 (s37z / 艺术
                    :mod (s37m / 管乐))
                :aspect state)
            :aspect state)
        :place (s37h / 会)
        :mod (s37o / 也)
        :mod (s37c / 曾)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x / 获评-00
        :ARG0 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG1 (s38w / award
            :name (s38n2 / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年")
            :ord (s38o / ordinal-entity :value 4 :unit (s38u / 届)))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38y / 评选-01
        :ARG0 (s38z / newspaper
            :name (s38n3 / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38r / 人物
            :mod (s38r1 / 年度)
            :mod (s38r2 / 音乐)
            :mod (s38c / country
                :name (s38n4 / name :op1 "中国"))
            :temporal (s38d2 / date-entity :year 2009))
        :ARG2 s38p
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39x / 授予-01
    :ARG0 (s39z / 政治部
        :mod (s39m / 总)
        :part (s39j / armed-organization
            :name (s39n / name :op1 "解放军")))
    :ARG1 (s39t / 名师名家
        :mod (s39t1 / 德艺双馨))
    :ARG2 (s39i / implicit-argument)
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40x / 评价-01
        :ARG0 (s40n / newspaper
            :name (s40n2 / name :op1 "解放军报")
            :ARG1-of (s40c / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40p / individual-person
            :name (s40n3 / name :op1 "于海"))
        :manner (s40t / publication
            :name (s40n4 / name :op1 "军中" :op2 "第一" :op3 "青年" :op4 "指挥"))
        :mod (s40m / 曾)
        :aspect performance)
    :op2 (s40y / 称-02
        :ARG0 s40n
        :ARG1 (s40h / and
            :op1 (s40d1 / 动作
                :mod (s40d2 / 指挥)
                :ARG0-of (s40e1 / 朴实-01)
                :ARG0-of (s40e2 / 大方-01)
                :ARG0-of (s40e3 / 严谨-01
                    :manner (s40e4 / 适度)))
            :op2 (s40f1 / exist-91
                :ARG1 (s40f2 / 柔)
                :ARG2 (s40f3 / 刚)
                :aspect state)
            :op3 (s40g1 / exist-91
                :ARG1 s40f3
                :ARG2 s40f2
                :aspect state)
            :op4 (s40s / 闪烁-01
                :ARG0 (s40l / and
                    :op1 (s40l1 / 活力
                        :mod (s40l3 / 生命))
                    :op2 (s40l2 / 光彩
                        :mod s40l3))
                :place (s40z / 之间
                    :op1 (s40q / and
                        :op1 (s40q1 / 点)
                        :op2 (s40q2 / 线)
                        :ARG1-of (s40r / 运行-01
                            :ARG0 (s40b / 指挥棒
                                :possessor s40p)
                            :aspect process)))
                :aspect process))
        :aspect performance)
    :op3 (s40w / 誉为-01
        :ARG0 (s40k / 乐评界)
        :ARG1 s40p
        :ARG2 (s40j / 指挥家
            :mod (s40j1 / 军旅)
            :place (s40j2 / 国内)
            :ARG0-of (s40v / 具-01
                :ARG1 (s40u / and
                    :op1 (s40u1 / 人气)
                    :op2 (s40u2 / 影响力)))
            :ARG1-of (s40o / have-degree-91
                :ARG2 s40v
                :ARG3 (s40o2 / 最)))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s1i3)
               (document-creation-time :overlap s1i4)
               (document-creation-time :before s1b)
               (document-creation-time :before s1d)
               (s1d :overlap s1e)
               (s1b :before s1e)
               (document-creation-time :before s2d1)
               (document-creation-time :before s2d2)
               (document-creation-time :before s2t)
               (s2d1 :overlap s2t)
               (document-creation-time :overlap s2u)
               (document-creation-time :overlap s3r1)
               (document-creation-time :overlap s3r2)
               (document-creation-time :overlap s3r3)
               (document-creation-time :overlap s3r4)
               (document-creation-time :overlap s3e)
               (document-creation-time :before s4k)
               (s4k :overlap s4d)
               (s4d :overlap s4y)
               (document-creation-time :before s5t)
               (s5t :before s5c)
               (s5t :overlap s5v)
               (document-creation-time :before s5d)
               (s5d :overlap s5c)
               (document-creation-time :before s6d)
               (s6d :overlap s6b)
               (s6b :after s6g)
               (s6g :after s6x)
               (document-creation-time :before s7c)
               (s7c :after s7z)
               (s7c :overlap s7y)
               (s8w :after s8j)
               (document-creation-time :before s8w)
               (document-creation-time :before s9d)
               (s9d :overlap s9x)
               (s9x :after s9z)
               (s9z :overlap s9w)
               (document-creation-time :before s10t)
               (s10t :overlap s10l)
               (s10l :overlap s10m)
               (document-creation-time :before s11d)
               (s11d :overlap s11b)
               (s11b :overlap s11e)
               (document-creation-time :before s12r)
               (s12r :overlap s12d)
               (s12r :after s12j)
               (s12j :overlap s12x)
               (s12j :before s12c)
               (document-creation-time :before s13t)
               (s13t :after s13e)
               (s14x :before s14e)
               (document-creation-time :before s14x)
               (document-creation-time :before s15x)
               (s15x :before s15l)
               (document-creation-time :before s16x)
               (s16x :before s16j)
               (s16x :after s16c)
               (document-creation-time :before s17h)
               (s17h :overlap s17c)
               (s17h :overlap s17g)
               (s17g :overlap s17l)
               (document-creation-time :before s18x)
               (document-creation-time :before s19x)
               (s19x :after s19y)
               (document-creation-time :before s20d1)
               (document-creation-time :before s20d2)
               (document-creation-time :before s20d3)
               (document-creation-time :before s20d4)
               (s20d1 :overlap s20t)
               (s20d3 :overlap s20e)
               (s20t :after s20e)
               (s20e :after s20u)
               (s20d4 :overlap s20u)
               (document-creation-time :before s21d)
               (s21d :overlap s21x)
               (s21x :after s21y)
               (document-creation-time :before s22x)
               (s22x :overlap s22t)
               (document-creation-time :before s23d)
               (s23d :overlap s23x)
               (s23x :after s23y)
               (s23y :overlap s23z)
               (s23z :after s23v)
               (document-creation-time :before s24x)
               (s24x :overlap s24w)
               (s24w :overlap s24v)
               (document-creation-time :before s24d3)
               (s24d3 :overlap s24u)
               (document-creation-time :overlap s25b)
               (document-creation-time :before s25x)
               (document-creation-time :overlap s25y)
               (document-creation-time :before s26d)
               (s26d :overlap s26x)
               (s26x :after s26y)
               (document-creation-time :before s26d2)
               (s26d2 :overlap s26w)
               (document-creation-time :before s27d)
               (s27d :overlap s27c)
               (s27c :before s27t)
               (document-creation-time :before s28x)
               (s28x :overlap s28c)
               (s28c :overlap s28u)
               (document-creation-time :before s28t)
               (document-creation-time :before s29x)
               (s29x :overlap s29y)
               (document-creation-time :before s30x)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s30h)
               (document-creation-time :before s31d)
               (s31d :overlap s31x)
               (s31x :after s31w)
               (s31x :overlap s31t)
               (s31x :after s31f)
               (document-creation-time :before s32x)
               (s32x :overlap s32f)
               (document-creation-time :before s33x)
               (document-creation-time :overlap s33b)
               (document-creation-time :before s34x)
               (document-creation-time :before s35d)
               (s35d :overlap s35x)
               (s35x :after s36d)
               (s36d :before s36x)
               (document-creation-time :before s36x)
               (document-creation-time :before s37x)
               (document-creation-time :before s38d)
               (s38d :overlap s38x)
               (document-creation-time :before s38d2)
               (s38d2 :overlap s38y)
               (document-creation-time :before s39d)
               (s39d :overlap s39x)
               (document-creation-time :before s40d)
               (s40d :overlap s40c)
               (s40c :before s40x)
               (s40x :overlap s40y)
               (s40x :overlap s40w))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2t)
            (author :full-affirmative s2u)
            (author :full-affirmative s3r1)
            (author :full-affirmative s3r2)
            (author :full-affirmative s3r3)
            (author :full-affirmative s3r4)
            (author :full-affirmative s3e)
            (author :full-affirmative s3f)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4y)
            (author :full-affirmative s5t)
            (author :full-affirmative s5x)
            (author :full-affirmative s5l)
            (author :full-affirmative s5c)
            (author :full-affirmative s5v)
            (author :full-affirmative s5j)
            (author :full-affirmative s5l2)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :full-affirmative s7k)
            (author :neutral-affirmative s7y)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x1)
            (author :full-affirmative s8x2)
            (author :full-affirmative s8y)
            (author :full-affirmative s8j)
            (author :full-affirmative s9x)
            (author :full-affirmative s9z)
            (author :full-affirmative s9w)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s10m)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-negative s12r)
            (author :full-affirmative s12d)
            (author :full-affirmative s12k)
            (author :full-affirmative s12h)
            (author :full-affirmative s12j)
            (author :full-affirmative s12t)
            (author :full-affirmative s12x)
            (author :full-affirmative s12c)
            (author :full-affirmative s13t)
            (author :full-negative s13m)
            (author :full-affirmative s13x)
            (author :full-affirmative s13e)
            (author :full-affirmative s13r)
            (author :full-affirmative s14x)
            (author :full-affirmative s14k)
            (author :full-affirmative s14e)
            (author :full-negative s15x)
            (author :full-affirmative s15l)
            (author :full-affirmative s16x)
            (s16x :unspecified s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17h)
            (author :full-affirmative s17c)
            (author :full-affirmative s17xx)
            (author :full-affirmative s17g)
            (author :full-affirmative s17l)
            (author :full-affirmative s18x)
            (author :full-affirmative s18r)
            (author :full-affirmative s19x)
            (author :full-affirmative s19y)
            (author :full-affirmative s20t)
            (author :full-affirmative s20e)
            (author :full-negative s20u)
            (author :full-affirmative s20q)
            (author :full-affirmative s21x)
            (author :full-affirmative s21y)
            (author :full-affirmative s22x)
            (author :full-affirmative s23x)
            (author :full-affirmative s23t1)
            (author :full-affirmative s23t2)
            (author :full-affirmative s23y)
            (author :full-affirmative s23z)
            (author :full-affirmative s23o)
            (author :full-affirmative s23v)
            (author :full-affirmative s24x)
            (author :full-affirmative s24g)
            (author :full-affirmative s24w)
            (author :full-affirmative s24v)
            (author :full-affirmative s24u)
            (author :full-affirmative s25b)
            (author :full-affirmative s25x)
            (author :full-affirmative s25y)
            (author :full-affirmative s26x)
            (author :full-affirmative s26y)
            (author :full-affirmative s26c)
            (author :full-affirmative s26w)
            (author :full-affirmative s27t)
            (author :full-affirmative s27x)
            (author :full-affirmative s27l)
            (author :full-affirmative s27c)
            (author :full-affirmative s28x)
            (author :full-affirmative s28c)
            (author :full-affirmative s28u)
            (author :full-affirmative s28d)
            (author :full-affirmative s28f1)
            (author :full-affirmative s28f2)
            (author :full-affirmative s28y)
            (author :full-affirmative s28k)
            (author :full-affirmative s29x)
            (author :full-affirmative s29h1)
            (author :full-affirmative s29h2)
            (author :full-affirmative s29h3)
            (author :full-affirmative s29y)
            (author :full-affirmative s30x)
            (author :full-affirmative s30y)
            (author :full-negative s30z)
            (author :full-negative s30h)
            (author :full-affirmative s31x)
            (author :full-affirmative s31f)
            (author :full-affirmative s31h)
            (author :full-affirmative s31y)
            (author :full-affirmative s31t)
            (author :full-affirmative s31w)
            (author :full-negative s31z)
            (author :full-affirmative s32x)
            (author :full-affirmative s32h)
            (author :full-affirmative s32f)
            (author :full-affirmative s33x)
            (author :full-affirmative s33b)
            (s33b :unspecified s33l)
            (author :full-affirmative s33y)
            (author :full-affirmative s33d)
            (author :partial-affirmative s33z)
            (author :full-affirmative s34x)
            (s34x :neutral-affirmative s34f)
            (author :full-affirmative s34l)
            (author :full-affirmative s35x)
            (author :full-affirmative s35y)
            (author :full-affirmative s36x)
            (author :full-affirmative s36e1)
            (author :full-affirmative s36e2)
            (author :full-affirmative s36h)
            (author :full-affirmative s36l)
            (author :full-affirmative s36d)
            (author :full-affirmative s36y)
            (author :full-affirmative s37x)
            (author :full-affirmative s37y)
            (s37y :unspecified s37l)
            (author :full-affirmative s38x)
            (author :full-affirmative s38y)
            (author :full-affirmative s39x)
            (author :full-affirmative s40x)
            (author :full-affirmative s40c)
            (author :full-affirmative s40y)
            (author :full-affirmative s40e1)
            (author :full-affirmative s40e2)
            (author :full-affirmative s40e3)
            (author :full-affirmative s40f1)
            (author :full-affirmative s40g1)
            (author :full-affirmative s40s)
            (author :full-affirmative s40r)
            (author :full-affirmative s40w))
    :coref ((s1p :same-entity s2i)
            (s2i :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s21i)
            (s21i :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s31p)
            (s31p :same-entity s32p)
            (s32p :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s39i)
            (s39i :same-entity s40p)
            (s4g :same-entity s5g)
            (s5g :same-entity s27g)
            (s27g :same-entity s28g)
            (s28g :same-entity s29g)
            (s29g :same-entity s30g)
            (s30g :same-entity s32g)
            (s32g :same-entity s33g)
            (s33g :same-entity s34g)
            (s34g :same-entity s36g1)
            (s1m :same-entity s2m)
            (s2m :same-entity s11j)
            (s11j :same-entity s13j)
            (s13j :same-entity s14j)
            (s14j :same-entity s17j)
            (s5x :same-event s27x)
            (s5l :same-event s27l)
            (s5c :same-event s27c)
            (s5c :same-event s26x)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1y / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "日照")
                :place (s1p / province
                    :name (s1n3 / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1y
        :ARG2 (s1z / 指挥家
            :mod (s1m / 军旅)
            :place (s1c2 / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1y
        :ARG2 (s1h / 指挥
            :mod (s1j / 国家)
            :mod (s1k / 一级))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1y
        :ARG2 (s1x / 军衔
            :mod (s1s / 少将)
            :mod (s1l / 陆军))
        :aspect state)
    :op5 (s1g / 毕业-01
        :ARG0 s1y
        :ARG1 (s1u / and
            :op1 (s1u1 / school
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / school
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1e / 考入-01
        :ARG0 s1y
        :ARG1 (s1o / armed-organization
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2p / implicit-argument)
        :ARG1 (s2l / and
            :op1 (s2e1 / 演奏员)
            :op2 (s2e2 / 指挥)
            :op3 (s2e3 / 队长
                :mod (s2e4 / 乐队))
            :op4 (s2e5 / 团长
                :mod (s2e6 / 副))
            :op5 (s2e7 / 团长)
            :ARG3-of (s2h / have-org-role-91
                :ARG2 (s2o / armed-organization
                    :name (s2n / name :op1 "解放军" :op2 "军乐团"))))
        :duration (s2b / between
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2r2 / 任-01
        :ARG0 s2p
        :ARG1 (s2m / 总监
            :mod (s2m2 / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2o))
        :temporal (s2t / 现)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h1 / have-org-role-91
        :ARG1 (s3p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3o1 / political-organization
            :name (s3n1 / name :op1 "全国" :op2 "政协"))
        :ARG3 (s3w1 / 委员
            :ord (s3r1 / ordinal-entity :value 11 :unit (s3u1 / 届))
            :ord (s3r2 / ordinal-entity :value 12 :unit (s3u2 / 届)))
        :temporal (s3t / 同时)
        :mod (s3m / 也)
        :aspect state)
    :op2 (s3h2 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o2 / organization
            :name (s3n2 / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3w2 / 委员)
        :aspect state)
    :op3 (s3h3 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o3 / association
            :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3w3 / 主席)
        :aspect state)
    :op4 (s3h4 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o4 / association
            :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3w4 / 理事)
        :aspect state)
    :op5 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3j1 / 政府)
            :mod (s3j2 / 特殊)
            :ARG1-of (s3d / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4z / 知名-01
    :ARG0 (s4y / individual-person
        :name (s4n / name :op1 "于海"))
    :cause (s4d / 担任-01
        :ARG0 s4y
        :ARG1 (s4g / 指挥
            :topic (s4j / 演奏-01
                :ARG1 (s4k / 国歌)
                :aspect performance)
            :mod (s4h / 活动
                :mod (s4q / 庆典)
                :mod (s4r / 重大)
                :mod (s4s / 国家)))
        :mod (s4c / 曾)
        :frequency (s4f / 多次)
        :aspect habitual)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5h / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5q / 提案
            :ARG1-of (s5l / 立法-01
                :affectee (s5k / 国歌)
                :aspect performance))
        :temporal (s5b / 后
            :op1 (s5d / 当选-01
                :ARG0 s5h
                :ARG1 (s5w / 委员
                    :ARG3-of (s5r / have-org-role-91
                        :ARG2 (s5o / political-organization
                            :name (s5n / name :op1 "全国" :op2 "政协"))))
                :temporal (s5y / date-entity :year 2008)
                :aspect performance))
        :duration (s5u / temporal-quantity :quant 10 :unit (s5u2 / 年))
        :mod (s5m / 连续)
        :mod (s5m2 / 都)
        :place (s5c / 会议
            :mod (s5g / political-organization
                :name (s5n2 / name :op1 "全国" :op2 "政协")))
        :aspect habitual)
    :op2 (s5e / 成为-01
        :ARG0 s5h
        :ARG1 (s5p / 人
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :affectee s5k
                    :aspect performance)
                :aspect state)
            :mod (s5x / 主要))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6b / 出生-01
        :ARG0 (s6y / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6n2 / name :op1 "日照")
            :place (s6p / province
                :name (s6n3 / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6y
        :place (s6c2 / city
            :name (s6n4 / name :op1 "高密"))
        :aspect process)
    :op3 (s6l / 喜欢-01
        :ARG0 s6y
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7c / 参加-01
        :ARG0 (s7p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s7d / 队
            :mod (s7d2 / 宣传)
            :possessor (s7x / 学校))
        :temporal (s7t / and
            :op1 (s7g1 / 年级
                :mod (s7s / 小学)
                :ord (s7r1 / ordinal-entity :value 3))
            :op2 (s7g2 / 年级
                :mod s7s
                :ord (s7r2 / ordinal-entity :value 4)))
        :aspect performance)
    :op2 (s7z / 自学-01
        :ARG0 s7p
        :ARG1 (s7y / 乐器
            :mod (s7m / 民族)
            :example (s7e / and
                :op1 (s7y1 / 竹笛)
                :op2 (s7y2 / 口琴)
                :op3 (s7y3 / 二胡)
                :op4 (s7y4 / 等)))
        :ARG1-of (s7k / 开始-01)
        :aspect process)
    :op3 (s7q / 演奏-01
        :ARG0 s7p
        :ARG1 (s7f / and
            :op1 (s7f1 / 语录歌)
            :op2 (s7f2 / 片段
                :mod (s7f3 / 样板戏)))
        :instrument (s7i / 乐器
            :quant (s7i2 / 一些))
        :temporal (s7t2 / 当时)
        :mod (s7m2 / 已经)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8w / 为主-01
        :ARG0 (s8c / and
            :op1 (s8x / 学习-01
                :ARG0 (s8p / individual-person :refer-person 3rd :refer-number singular)
                :ARG1 (s8m / 音乐)
                :temporal (s8y / 幼年)
                :aspect state)
            :op2 (s8l / 了解-02
                :ARG0 s8p
                :ARG1 s8m
                :aspect state))
        :ARG1 (s8g / 摸索-02
            :ARG0 s8p
            :aspect process)
        :mod (s8z / 主要)
        :aspect state)
    :op2 (s8t / 尽显-00
        :ARG1 (s8v / 天赋
            :mod (s8m2 / 音乐)
            :possessor s8p)
        :temporal (s8t2 / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9x / 虚报-01
        :ARG0 (s9y / individual-person
            :name (s9n / name :op1 "于海")
            :age 13)
        :ARG1 (s9g / 年龄
            :possessor s9y)
        :temporal (s9d / 底
            :part-of (s9d2 / date-entity :year 1968))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9y
        :purpose (s9c / 参加-01
            :ARG0 s9y
            :ARG1 (s9e / 工程兵)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10a / and
            :op1 (s10t1 / 体检
                :possessor (s10p / individual-person :refer-person 3rd :refer-number singular))
            :op2 (s10t2 / 政审
                :possessor s10p))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10p
        :polarity -
        :cause (s10m / 满-01
            :ARG0 s10p
            :polarity -
            :ARG1 (s10y / 要求
                :mod (s10g / 年龄))
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 到-01
        :ARG0 (s11o / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n2 / name :op1 "山东"))
        :purpose (s11z / 招生-01
            :ARG0 s11o
            :aspect habitual)
        :temporal (s11t / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n3 / name :op1 "高密")
            :mod (s11m / 整个))
        :ARG2 (s11q / 名额
            :quant 8
            :unit (s11u / 个)
            :mod (s11m2 / 只))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / 入选-01
        :ARG0 (s12y / individual-person
            :name (s12n / name :op1 "于海"))
        :polarity -
        :cause (s12d / 导致-01
            :ARG0 (s12k / 咳嗽-01
                :ARG0 s12y
                :aspect state)
            :ARG1 (s12e / exist-91
                :ARG1 (s12f / 肺部)
                :ARG2 (s12g / 钙化点)
                :aspect state)
            :aspect state)
        :aspect performance)
    :ARG2 (s12j / 接到-01
        :ARG0 (s12p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s12t / 通知
            :ARG0-of (s12l / 让-02
                :ARG1 s12p
                :ARG2 (s12x / 体检-01
                    :ARG0 s12p
                    :mod (s12m / 再次)
                    :aspect performance)
                :aspect state))
        :temporal (s12h / 后
            :op1 (s12w / temporal-quantity :quant (s12q / 数) :unit (s12u / 天)))
        :cause (s12c / 空缺-01
            :ARG1 (s12z / 名额 :quant 1 :unit (s12u2 / 个))
            :place (s12v / 县 :mod (s12v2 / 临))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 通过-03
        :ARG0 (s13p / individual-person :refer-person 3rd :refer-number singular
            :ARG0-of (s13m / 满-01
                :polarity -
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :temporal (s13d / 当时)
                :aspect state))
        :ARG1 (s13c / 体检)
        :mod (s13s / 顺利)
        :temporal (s13h / 后来)
        :aspect performance)
    :op2 (s13e / 考入-01
        :ARG0 s13p
        :ARG1 (s13o / armed-organization
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :reason (s13r / 凭借-01
            :ARG0 s13p
            :ARG1 (s13g / and
                :op1 (s13g1 / 努力 :possessor s13p)
                :op2 (s13g2 / 天赋 :possessor s13p)))
        :mod (s13x / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14l / 学习-01
    :ARG0 (s14y / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14m / 音乐)
    :ARG1-of (s14k / 开始-01)
    :manner (s14z / 正式)
    :mod (s14c / 才)
    :temporal (s14h / 后
        :op1 (s14e / 考入-01
            :ARG0 s14y
            :ARG1 (s14o / armed-organization
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect process)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :ARG0 (s15a / and
        :op1 (s15p / individual-person :refer-person 3rd :refer-number singular)
        :op2 (s15y / 乐器
            :mod (s15x / 西洋)))
    :polarity -
    :mod (s15m / 完全)
    :temporal (s15b / 前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15h / 家乡)
            :aspect performance))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16f / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16p / individual-person :refer-person 3rd :refer-number singular)
    :ARG2 (s16c / 吹奏-01
        :ARG0 s16p
        :ARG1 (s16d / 单簧管)
        :aspect performance)
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16o / armed-organization
                :name (s16n / name :op1 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-91
        :ARG1 (s17x / 学员
            :part-of (s17o / armed-organization
                :name (s17n / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :mod (s17z / 专业)
            :mod (s17z2 / 学习-01)
            :ARG1-of (s17i / identity-91
                :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17u / 小时) :mod (s17m / 不到))))
        :frequency (s17f / 每天)
        :mod (s17m2 / 只)
        :cause (s17c / 处于-01
            :ARG0 s17o
            :ARG1 (s17s / 时期
                :temporal-of (s17v / event
                    :name (s17n2 / name :op1 "文化" :op2 "大革命")))
            :temporal (s17y / 当年)
            :aspect state)
        :aspect state)
    :ARG2 (s17a / and
        :op1 (s17l / 练习-01
            :ARG0 (s17p / individual-person :refer-person 3rd :refer-number singular)
            :ARG1 (s17d / 单簧管)
            :manner (s17k / 偷偷)
            :temporal (s17e / 时间
                :ARG1-of (s17r / 利用-01
                    :ARG0 s17p
                    :aspect performance)
                :place-of (s17w / 休息-01
                    :ARG0 (s17g / 人 :mod (s17g2 / 别))
                    :aspect state))
            :mod (s17m3 / 也)
            :aspect habitual)
        :op2 (s17l2 / 学习-01
            :ARG0 s17p
            :ARG1 (s17j / and
                :op1 (s17j1 / 视唱练耳)
                :op2 (s17j2 / 理论 :mod (s17j3 / 音乐)))
            :aspect habitual)))

# ::snt 18
# sentence level graph:
(s18z / 掌握-01
    :ARG0 (s18p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :part-of (s18x / 乐器 :mod (s18w / 西洋)))
    :reason (s18r / 凭借-01
        :ARG0 s18p
        :ARG1 (s18a / and
            :op1 (s18a1 / 勤奋)
            :op2 (s18a2 / 悟性)))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19y / individual-person
            :name (s19n / name :op1 "于海"))
        :place (s19k / 考核
            :temporal (s19h / 之后))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19y
        :ARG1 (s19s / 阶段
            :topic (s19x / 学习-01
                :place (s19w / 院校)
                :aspect process)
            :mod (s19m / and
                :op1 (s19m1 / 正规)
                :op2 (s19m2 / 紧张)))
        :temporal (s19h2 / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20r / 任-01
        :ARG0 (s20y / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20l / and
            :op1 (s20e1 / 演奏员)
            :op2 (s20e2 / 指挥)
            :op3 (s20e3 / 队长 :mod (s20e4 / 乐队))
            :op4 (s20e5 / 团长 :mod (s20e6 / 副))
            :ARG3-of (s20h / have-org-role-91
                :ARG2 (s20o / armed-organization
                    :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))))
        :duration (s20b / between
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :temporal (s20t / 先后)
        :aspect state)
    :op2 (s20c / 出任-01
        :ARG0 s20y
        :ARG1 (s20w / 团长
            :ARG3-of (s20h2 / have-org-role-91
                :ARG2 (s20o2 / armed-organization
                    :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20u / 不再-01
        :ARG0 (s20g / 担任-01
            :ARG0 s20y
            :ARG1 s20w
            :aspect state)
        :temporal (s20z / 至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21b / 办-01
        :ARG0 (s21p / implicit-argument)
        :ARG1 (s21o / association
            :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :manner (s21m / 自)
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21p
        :ARG2 (s21w / 主席
            :mod (s21x / 首任)
            :ARG3-of (s21h / have-org-role-91
                :ARG2 s21o))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG0 (s22p / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22t / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23f / 放到-01
        :ARG0 (s23p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力 :quant (s23q / 更多))
        :ARG2 (s23c / and
            :op1 (s23c1 / 推广-01
                :ARG1 (s23g / 管乐)
                :aspect process)
            :op2 (s23c2 / 普及-01
                :ARG1 s23g
                :aspect process))
        :temporal (s23h / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect process)
    :op2 (s23l / 举办-01
        :ARG0 s23p
        :ARG1 (s23k / 讲座
            :mod (s23k1 / 音乐)
            :mod (s23k2 / 普及))
        :place (s23g2 / 高校 :mod (s23g3 / 各大))
        :temporal (s23t / 先后)
        :aspect habitual)
    :op3 (s23y / 演出-01
        :ARG0 s23p
        :manner (s23b / 带-01
            :ARG0 s23p
            :ARG1 (s23b2 / 队))
        :place (s23u / and
            :op1 (s23u1 / 部队)
            :op2 (s23u2 / 学校)
            :op3 (s23u3 / 机关)
            :op4 (s23u4 / 厂矿)
            :mod (s23u5 / 全国各地))
        :frequency (s23r / 经常)
        :mod (s23m / 还)
        :aspect habitual)
    :op4 (s23e / 受到-01
        :ARG0 s23p
        :ARG1 (s23w / 欢迎 :mod (s23w2 / 热烈))
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24t1 / 担任-01
        :ARG0 (s24p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24c / and
            :op1 (s24c1 / 执委
                :mod (s24c2 / 评审)
                :mod (s24c3 / 资格))
            :op2 (s24c4 / 主任 :mod (s24c5 / 副))
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24x / 系列
                    :mod (s24x1 / 艺术)
                    :mod (s24x2 / 专业 :mod (s24x3 / 音乐))
                    :part (s24o / armed-organization
                        :name (s24n / name :op1 "解放军")))))
        :mod (s24m / 还)
        :aspect state)
    :op2 (s24t2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24w / 评委
            :ARG3-of (s24h2 / have-org-role-91
                :ARG2 (s24b / 比赛
                    :mod (s24b1 / 音乐)
                    :mod (s24b2 / 全国性)
                    :quant (s24b3 / 许多))))
        :aspect state)
    :op3 (s24g / 赴-01
        :ARG0 s24p
        :ARG1 (s24k / 国外)
        :frequency (s24f / 多次)
        :purpose (s24t3 / 担任-01
            :ARG0 s24p
            :ARG1 (s24w2 / 评委
                :ARG3-of (s24h3 / have-org-role-91
                    :ARG2 (s24d / 大赛
                        :mod (s24d1 / 国际)
                        :mod (s24d2 / 管乐))))
            :aspect state)
        :aspect habitual)
    :op4 (s24j / 聘-01
        :ARG0 (s24e / government-organization
            :name (s24n2 / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24y / 常委
            :ARG3-of (s24h4 / have-org-role-91
                :ARG2 (s24o2 / organization
                    :name (s24n3 / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24d3 / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i / implicit-predicate)
    :op2 (s25b / and
        :op1 (s25h / have-org-role-91
            :ARG1 (s25y / individual-person
                :name (s25n / name :op1 "于海"))
            :ARG2 (s25u / 大学
                :quant (s25q / 十余)
                :unit (s25q2 / 所)
                :example (s25e / and
                    :op1 (s25u1 / school
                        :name (s25n1 / name :op1 "北京" :op2 "大学"))
                    :op2 (s25u2 / school
                        :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                    :op3 (s25u3 / school
                        :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                    :op4 (s25u4 / 等)))
            :ARG3 (s25j / 教授 :mod (s25j2 / 兼职))
            :mod (s25m / 也)
            :aspect state)
        :op2 (s25c / 策划-01
            :ARG0 s25y
            :ARG1 (s25v / 活动
                :mod (s25v1 / 大型)
                :example (s25f / and
                    :op1 (s25f1 / festival
                        :name (s25n4 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                    :op2 (s25f2 / festival
                        :name (s25n5 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                    :op3 (s25f3 / event
                        :name (s25n6 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                    :op4 (s25f4 / 等)))
            :aspect performance)
        :op3 (s25d / 担任-01
            :ARG0 s25y
            :ARG1 (s25g / 总监 :mod (s25g2 / 艺术))
            :aspect state)))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26c / 当选-01
        :ARG0 (s26y / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26o / political-organization
                    :name (s26n2 / name :op1 "全国" :op2 "政协")
                    :ord (s26r / ordinal-entity :value 11 :unit (s26u / 届)))))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26y
        :ARG1 (s26g / 政界)
        :purpose (s26p / 参政-01
            :ARG0 s26y
            :aspect process)
        :temporal (s26t / 从此)
        :aspect performance)
    :op3 (s26l / 连任-01
        :ARG0 s26y
        :temporal (s26d2 / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27h / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s27q / 提案
        :ARG1-of (s27l / 立法-01
            :affectee (s27k / 国歌)
            :aspect performance))
    :temporal (s27b / 后
        :op1 (s27d / 当选-01
            :ARG0 s27h
            :ARG1 (s27w / 委员
                :ARG3-of (s27r / have-org-role-91
                    :ARG2 (s27o / political-organization
                        :name (s27n / name :op1 "全国" :op2 "政协"))))
            :temporal (s27y / date-entity :year 2008)
            :aspect performance))
    :duration (s27u / temporal-quantity :quant 10 :unit (s27u2 / 年))
    :mod (s27m / 连续)
    :mod (s27m2 / 都)
    :place (s27c / 会议
        :mod (s27g / political-organization
            :name (s27n2 / name :op1 "全国" :op2 "政协")))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG0 (s28u / 使用-01
            :ARG1 (s28k / 国歌)
            :aspect process)
        :ARG1 (s28l / 乱象
            :quant (s28q / 一些)
            :example (s28e / and
                :op1 (s28e1 / 改变-01
                    :ARG0 (s28i1 / implicit-argument)
                    :ARG1 (s28s / and
                        :op1 (s28s1 / 速度 :possessor s28k)
                        :op2 (s28s2 / 情绪 :possessor s28k))
                    :manner (s28m / 随意)
                    :aspect habitual)
                :op2 (s28e2 / and
                    :op1 (s28x1 / 嬉笑-01
                        :ARG0 (s28i2 / implicit-argument)
                        :aspect habitual)
                    :op2 (s28x2 / 打闹-01
                        :ARG0 s28i2
                        :aspect habitual)
                    :temporal (s28y / 演唱-01
                        :ARG0 s28i2
                        :ARG1 s28k
                        :aspect performance))
                :op3 (s28e3 / 播放-01
                    :ARG0 (s28i3 / implicit-argument)
                    :ARG1 s28k
                    :place (s28w / and
                        :op1 (s28w1 / 活动 :mod (s28w2 / 婚丧))
                        :op2 (s28w3 / 活动 :mod (s28w4 / 商业)))
                    :aspect habitual)))
        :temporal (s28t / 近年来)
        :aspect performance)
    :place (s28h / 会)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29z / 作出-01
    :ARG0 (s29p / 人
        :quant (s29q / 有)
        :mod (s29q2 / 一些)
        :mod (s29m / 还))
    :ARG1 (s29x / 行为
        :mod (s29a / 不尊重)
        :mod (s29b / 亵渎)
        :mod (s29c / 侮辱)
        :topic (s29k / 国歌)
        :example (s29e / 篡改-01
            :ARG0 (s29p2 / 人 :quant (s29q3 / 一些))
            :ARG1 s29k
            :ARG2 (s29f / and
                :op1 (s29f1 / 歌 :mod (s29f2 / 二奶))
                :op2 (s29f3 / 歌 :mod (s29f4 / 炒股))
                :op3 (s29f5 / 等))
            :aspect performance))
    :aspect habitual)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30j / 经历-01
        :ARG0 (s30k / 国歌)
        :ARG1 (s30b / 变动 :quant (s30q / 几) :unit (s30u / 次))
        :temporal (s30h / 历史)
        :aspect performance)
    :op2 (s30t / 统一-01
        :ARG1 (s30v / 版本 :mod (s30v2 / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30e / exist-91
        :ARG1 (s30f / 方面
            :mod (s30g / and
                :op1 (s30g1 / 速度 :mod (s30g3 / 唱奏))
                :op2 (s30g2 / 力度)
                :op3 (s30g4 / 等)))
        :ARG2 (s30s / 标准 :mod (s30s2 / 统一))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31k / 看到-01
        :ARG0 (s31y / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31x / 新闻
            :topic (s31f / 发现-01
                :ARG0 (s31m / 音乐家
                    :mod (s31m2 / 老)
                    :quant 1
                    :unit (s31u / 位)
                    :age (s31g / 多 :op1 70))
                :ARG1 (s31h / have-91
                    :ARG1 (s31b / 版本
                        :mod (s31b2 / 曲谱)
                        :mod (s31b3 / 国歌)
                        :quant 1
                        :unit (s31u2 / 个)
                        :ARG1-of (s31r / 引用-01
                            :place (s31p / 报道 :mod (s31p2 / 媒体))
                            :aspect performance))
                    :ARG2 (s31c / 错误 :quant (s31q / 几十) :unit (s31u3 / 处))
                    :aspect state)
                :aspect performance))
        :temporal (s31d / date-entity :year 2017 :month 6)
        :temporal (s31t / 草案
            :mod (s31l / law
                :name (s31n2 / name :op1 "国歌法"))
            :ARG1-of (s31v / 提交-01
                :ARG2 (s31o / government-organization
                    :name (s31n3 / name :op1 "全国" :op2 "人大" :op3 "常委会"))
                :purpose (s31w / 初审-01
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op2 (s31e / 表示-01
        :ARG0 s31y
        :ARG1 (s31z / 应该-01
            :ARG1 (s31j / 现象 :mod (s31j2 / 这些))
            :polarity -
            :mod (s31t2 / 太)
            :aspect state)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s32h / have-91
        :ARG1 (s32y / 意识
            :mod (s32y2 / 教育)
            :part-of (s32k / 国歌))
        :ARG2 (s32q / 问题)
        :mod (s32m / 也)
        :temporal (s32t / 当时)
        :aspect state)
    :temporal (s32f / 发表-01
        :ARG0 s32p
        :ARG1 (s32w / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :mod (s32m2 / 还)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33r / 认为-01
    :ARG0 (s33y / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33c / have-cause-91
        :ARG1 (s33b / 须-01
            :ARG0 (s33i / implicit-argument)
            :ARG1 (s33l / 立法-01
                :ARG0 s33i
                :purpose (s33p / 保护-01
                    :ARG1 (s33k / 国歌)
                    :aspect state)
                :aspect performance)
            :aspect state)
        :ARG2 (s33a / and
            :op1 (s33a1 / identity-91
                :ARG1 s33k
                :ARG2 (s33s / 声音
                    :ord (s33o / ordinal-entity :value 1)
                    :possessor (s33g / 国家))
                :aspect state)
            :op2 (s33a2 / identity-91
                :ARG1 s33k
                :ARG2 (s33t / 标志
                    :topic (s33s2 / 声音 :possessor s33g))
                :aspect state)
            :op3 (s33e / 受到-01
                :ARG0 s33k
                :ARG1 (s33f / 保护-01
                    :ARG0 (s33w / 法律)
                    :ARG1 s33k
                    :aspect state)
                :mod (s33m / 理应)
                :aspect state)))
    :reason (s33x / thing :refer-person 3rd :refer-number singular)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s34f / 反映-02
        :ARG0 (s34i / implicit-argument)
        :ARG1 (s34a / and
            :op1 (s34a1 / 精神 :mod (s34a2 / 民族))
            :op2 (s34a3 / 情结 :mod (s34a4 / 爱国主义))
            :op3 (s34a5 / 故事 :mod (s34c / country
                :name (s34n / name :op1 "中国")))
            :ARG1-of (s34s / 渗透-01
                :place (s34k / 国歌)
                :aspect state))
        :medium (s34l / 立法-01
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35t / 通过-01
    :ARG0 (s35m / 会议
        :ord (s35r1 / ordinal-entity :value 3 :unit (s35u1 / 次))
        :mod (s35m1 / 全体)
        :part-of (s35m2 / 会议
            :ord (s35r2 / ordinal-entity :value 29 :unit (s35u2 / 次))
            :part-of (s35o / government-organization
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35r3 / ordinal-entity :value 12 :unit (s35u3 / 届)))))
    :ARG1 (s35l / law
        :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :manner (s35b / 表决-01
        :aspect performance)
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36w / 写下-01
    :ARG0 (s36y / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :ARG1-of (s36i / identity-91
            :ARG2 (s36a / and
                :op1 (s36e1 / exist-91
                    :ARG1 (s36k / 国歌)
                    :ARG2 (s36s1 / 故事 :mod (s36c / country
                        :name (s36n2 / name :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36k
                    :ARG2 (s36s2 / 精神 :mod (s36s3 / 民族))
                    :aspect state)
                :op3 (s36h / 喝彩-01
                    :ARG0 (s36p / person :refer-person 1st :refer-number plural)
                    :ARG1 (s36l / 立法-01
                        :affectee s36k
                        :temporal (s36z / 终于)
                        :aspect performance)
                    :aspect performance))))
    :temporal (s36t / 后
        :op1 (s36x / 宣布-01
            :ARG1 (s36d / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36r / thing :refer-person 3rd :refer-number singular)
    :mod (s36m / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37i / implicit-predicate)
    :op2 (s37h / 呼吁-01
        :ARG0 (s37y / individual-person
            :name (s37n / name :op1 "于海"))
        :ARG2 (s37r / 让-02
            :ARG1 (s37c / 孩子 :quant (s37q / 更多))
            :ARG2 (s37l / 喜欢-01
                :ARG0 s37c
                :ARG1 (s37g / 艺术 :mod (s37g2 / 管乐))
                :aspect state)
            :aspect state)
        :place (s37k / 会)
        :mod (s37m / 也)
        :mod (s37m2 / 曾)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38h / 获-01
        :ARG0 (s38y / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG1 (s38p / 评-01
            :ARG1 s38y
            :ARG2 (s38w / award
                :name (s38n2 / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年")
                :ord (s38r / ordinal-entity :value 4 :unit (s38u / 届)))
            :aspect performance)
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38e / 评选-01
        :ARG0 (s38z / newspaper
            :name (s38n3 / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38x / 人物
            :mod (s38x1 / 年度)
            :topic (s38x2 / 音乐)
            :place (s38c / country
                :name (s38n4 / name :op1 "中国"))
            :temporal (s38d2 / date-entity :year 2009))
        :ARG2 s38y
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39s / 授予-01
    :ARG0 (s39z / 政治部
        :mod (s39m / 总)
        :part (s39o / armed-organization
            :name (s39n / name :op1 "解放军")))
    :ARG1 (s39a / and
        :op1 (s39a1 / 名师)
        :op2 (s39a2 / 名家)
        :mod (s39d / 德艺双馨))
    :ARG2 (s39y / implicit-argument)
    :temporal (s39t / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40e / 评价-01
        :ARG0 (s40p / newspaper
            :name (s40n / name :op1 "解放军报")
            :ARG1-of (s40c / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40y / individual-person
            :name (s40n2 / name :op1 "于海"))
        :manner (s40t / 题
            :ARG1-of (s40i / identity-91
                :ARG2 (s40b / publication
                    :name (s40n3 / name :op1 "军中" :op2 "第一" :op3 "青年" :op4 "指挥"))))
        :mod (s40m / 曾)
        :aspect performance)
    :op2 (s40f / 称-02
        :ARG0 s40p
        :ARG1 (s40g / and
            :op1 (s40h1 / have-mod-91
                :ARG1 (s40k / 动作 :mod (s40k2 / 指挥))
                :ARG2 (s40l / and
                    :op1 (s40l1 / 朴实)
                    :op2 (s40l2 / 大方)
                    :op3 (s40l3 / 适度)
                    :op4 (s40l4 / 严谨))
                :aspect state)
            :op2 (s40h2 / exist-91
                :ARG1 (s40r / 柔 :mod (s40r2 / 中))
                :ARG2 (s40s / 刚)
                :aspect state)
            :op3 (s40h3 / exist-91
                :ARG1 (s40s2 / 刚 :mod (s40s3 / 中))
                :ARG2 (s40r3 / 柔)
                :aspect state)
            :op4 (s40x / 闪烁-01
                :ARG1 (s40v / and
                    :op1 (s40v1 / 活力 :mod (s40v2 / 生命))
                    :op2 (s40v3 / 光彩 :mod (s40v4 / 生命)))
                :place (s40w / 之间
                    :op1 (s40z / and
                        :op1 (s40z1 / 点)
                        :op2 (s40z2 / 线)
                        :ARG1-of (s40z3 / 运行-01
                            :ARG0 (s40q / 指挥棒 :possessor s40y)
                            :aspect process)))
                :aspect process))
        :aspect state)
    :op3 (s40u / 誉为-01
        :ARG0 (s40j / 界 :mod (s40j2 / 乐评))
        :ARG1 s40y
        :ARG2 (s40o / 指挥家
            :mod (s40o2 / 军旅)
            :place (s40o3 / 国内)
            :ARG1-of (s40hd / have-degree-91
                :ARG2 (s40ju / 具-01
                    :ARG1 (s40ja / and
                        :op1 (s40ja1 / 人气)
                        :op2 (s40ja2 / 影响力))
                    :aspect state)
                :ARG3 (s40mx / 最)))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1e)
               (document-creation-time :before s1g)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s1i3)
               (document-creation-time :overlap s1i4)
               (document-creation-time :before s2b)
               (s2b :overlap s2r)
               (document-creation-time :overlap s2r2)
               (document-creation-time :overlap s3h1)
               (document-creation-time :overlap s3h2)
               (document-creation-time :overlap s3h3)
               (document-creation-time :overlap s3h4)
               (document-creation-time :overlap s3e)
               (document-creation-time :before s4d)
               (document-creation-time :overlap s4z)
               (document-creation-time :before s5t)
               (s5t :after s5d)
               (document-creation-time :before s5y)
               (s5y :overlap s5d)
               (document-creation-time :overlap s5e)
               (document-creation-time :before s6d)
               (s6d :overlap s6b)
               (document-creation-time :before s6g)
               (s6b :before s6g)
               (document-creation-time :overlap s6l)
               (document-creation-time :before s7c)
               (document-creation-time :before s7z)
               (document-creation-time :before s7q)
               (s7c :overlap s7q)
               (s6g :after s7c)
               (document-creation-time :before s8w)
               (document-creation-time :before s8t)
               (s8w :before s8t)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9x)
               (s9x :before s9b)
               (document-creation-time :before s9c)
               (s8t :after s9x)
               (document-creation-time :before s10t)
               (document-creation-time :before s10l)
               (s9b :after s10l)
               (document-creation-time :before s11t)
               (s11t :overlap s11d)
               (document-creation-time :before s11z)
               (document-creation-time :overlap s11e)
               (document-creation-time :before s12r)
               (document-creation-time :before s12j)
               (document-creation-time :before s12c)
               (document-creation-time :before s12d)
               (document-creation-time :overlap s12e)
               (s12j :after s12r)
               (document-creation-time :before s13t)
               (document-creation-time :before s13e)
               (s13t :before s13e)
               (s12j :after s13t)
               (document-creation-time :before s14e)
               (s14l :after s14e)
               (document-creation-time :before s14l)
               (document-creation-time :before s15j)
               (document-creation-time :before s15l)
               (s15l :before s15j)
               (document-creation-time :before s16f)
               (document-creation-time :before s16j)
               (s16f :before s16j)
               (document-creation-time :before s16c)
               (document-creation-time :before s17h)
               (document-creation-time :before s17c)
               (document-creation-time :before s17l)
               (document-creation-time :before s17l2)
               (s17l :overlap s17l2)
               (document-creation-time :overlap s17w)
               (document-creation-time :before s17r)
               (document-creation-time :before s18z)
               (document-creation-time :before s18r)
               (document-creation-time :before s19t)
               (s19t :after s19j)
               (document-creation-time :before s19x)
               (document-creation-time :before s20b)
               (s20b :overlap s20r)
               (document-creation-time :before s20d3)
               (s20d3 :overlap s20c)
               (document-creation-time :before s20d4)
               (s20d4 :overlap s20u)
               (document-creation-time :before s20g)
               (document-creation-time :before s21d)
               (s21d :overlap s21b)
               (s21b :after s21t)
               (document-creation-time :before s22j)
               (s21b :after s22j)
               (document-creation-time :before s23d)
               (s23d :before s23f)
               (document-creation-time :before s23l)
               (document-creation-time :before s23y)
               (document-creation-time :before s23e)
               (document-creation-time :before s23c1)
               (document-creation-time :before s23c2)
               (document-creation-time :overlap s24t1)
               (document-creation-time :overlap s24t2)
               (document-creation-time :before s24g)
               (document-creation-time :before s24t3)
               (document-creation-time :before s24d3)
               (s24d3 :overlap s24j)
               (document-creation-time :overlap s25h)
               (document-creation-time :before s25c)
               (document-creation-time :overlap s25d)
               (document-creation-time :before s26d)
               (s26d :overlap s26c)
               (document-creation-time :before s26j)
               (document-creation-time :before s26d2)
               (s26d2 :overlap s26l)
               (document-creation-time :before s26p)
               (document-creation-time :before s27t)
               (document-creation-time :before s27d)
               (document-creation-time :before s27y)
               (s27y :overlap s27d)
               (document-creation-time :before s27l)
               (document-creation-time :before s28b)
               (document-creation-time :before s28t)
               (s28b :overlap s28c)
               (s28c :overlap s28u)
               (document-creation-time :before s28y)
               (document-creation-time :before s28e1)
               (document-creation-time :before s28e3)
               (document-creation-time :before s29z)
               (document-creation-time :before s29e)
               (document-creation-time :before s30j)
               (document-creation-time :overlap s30t)
               (document-creation-time :overlap s30e)
               (document-creation-time :before s31d)
               (s31d :overlap s31k)
               (document-creation-time :before s31e)
               (document-creation-time :before s31f)
               (document-creation-time :before s31v)
               (document-creation-time :before s31r)
               (document-creation-time :overlap s31h)
               (document-creation-time :overlap s31z)
               (document-creation-time :before s32f)
               (s32b :overlap s32f)
               (document-creation-time :before s32b)
               (document-creation-time :overlap s32h)
               (document-creation-time :before s33r)
               (document-creation-time :overlap s33b)
               (document-creation-time :overlap s33a1)
               (document-creation-time :overlap s33a2)
               (document-creation-time :overlap s33e)
               (document-creation-time :before s34h)
               (document-creation-time :before s34f)
               (document-creation-time :before s34l)
               (document-creation-time :before s35d)
               (s35d :overlap s35t)
               (document-creation-time :before s35b)
               (document-creation-time :before s36w)
               (s36x :before s36w)
               (document-creation-time :before s36x)
               (document-creation-time :before s36d)
               (document-creation-time :overlap s36e1)
               (document-creation-time :overlap s36e2)
               (document-creation-time :before s36h)
               (document-creation-time :before s36l)
               (document-creation-time :before s37h)
               (document-creation-time :before s37r)
               (document-creation-time :before s37l)
               (document-creation-time :before s38d)
               (s38d :overlap s38h)
               (document-creation-time :before s38d2)
               (s38d2 :overlap s38e)
               (document-creation-time :before s38p)
               (document-creation-time :before s39t)
               (s39t :overlap s39s)
               (document-creation-time :before s40d)
               (s40d :overlap s40c)
               (document-creation-time :before s40e)
               (document-creation-time :before s40f)
               (document-creation-time :before s40u)
               (document-creation-time :overlap s40h1)
               (document-creation-time :overlap s40h2)
               (document-creation-time :overlap s40h3)
               (document-creation-time :overlap s40x)
               (document-creation-time :overlap s40z3))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1g)
            (author :full-affirmative s1e)
            (author :full-affirmative s2r)
            (author :full-affirmative s2r2)
            (author :full-affirmative s3h1)
            (author :full-affirmative s3h2)
            (author :full-affirmative s3h3)
            (author :full-affirmative s3h4)
            (author :full-affirmative s3e)
            (author :full-affirmative s3d)
            (author :full-affirmative s4z)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s5t)
            (author :full-affirmative s5d)
            (author :full-affirmative s5l)
            (author :full-affirmative s5e)
            (author :full-affirmative s5j)
            (author :full-affirmative s5l2)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6l)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :neutral-affirmative s7q)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x)
            (author :full-affirmative s8l)
            (author :full-affirmative s8g)
            (author :full-affirmative s8t)
            (author :full-affirmative s9x)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s10m)
            (author :full-affirmative s11d)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12r)
            (author :full-affirmative s12d)
            (author :full-affirmative s12k)
            (author :full-affirmative s12e)
            (author :full-affirmative s12j)
            (author :full-affirmative s12l)
            (s12l :unspecified s12x)
            (author :full-affirmative s12c)
            (author :full-affirmative s13t)
            (author :full-negative s13m)
            (author :full-affirmative s13e)
            (author :full-affirmative s14l)
            (author :full-affirmative s14e)
            (author :full-negative s15j)
            (author :full-affirmative s15l)
            (author :full-affirmative s16f)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17h)
            (author :full-affirmative s17c)
            (author :full-affirmative s17l)
            (author :full-affirmative s17l2)
            (author :full-affirmative s17w)
            (author :full-affirmative s17r)
            (author :full-affirmative s18z)
            (author :full-affirmative s18r)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s19x)
            (author :full-affirmative s20r)
            (author :full-affirmative s20c)
            (author :full-affirmative s20u)
            (author :full-affirmative s20g)
            (author :full-affirmative s21b)
            (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f)
            (author :full-affirmative s23c1)
            (author :full-affirmative s23c2)
            (author :full-affirmative s23l)
            (author :full-affirmative s23y)
            (author :full-affirmative s23b)
            (author :full-affirmative s23e)
            (author :full-affirmative s24t1)
            (author :full-affirmative s24t2)
            (author :full-affirmative s24g)
            (author :full-affirmative s24t3)
            (author :full-affirmative s24j)
            (author :full-affirmative s25h)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s26c)
            (author :full-affirmative s26j)
            (author :full-affirmative s26p)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s27d)
            (author :full-affirmative s27l)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28u)
            (author :full-affirmative s28e1)
            (author :full-affirmative s28x1)
            (author :full-affirmative s28x2)
            (author :full-affirmative s28y)
            (author :full-affirmative s28e3)
            (author :full-affirmative s29z)
            (author :full-affirmative s29e)
            (author :full-affirmative s30j)
            (author :full-negative s30t)
            (author :full-negative s30e)
            (author :full-affirmative s31k)
            (author :full-affirmative s31f)
            (author :full-affirmative s31h)
            (author :full-affirmative s31r)
            (author :full-affirmative s31v)
            (author :full-affirmative s31w)
            (author :full-affirmative s31e)
            (author :full-negative s31z)
            (author :full-affirmative s32b)
            (author :full-affirmative s32f)
            (author :full-affirmative s32h)
            (author :full-affirmative s33r)
            (author :full-affirmative s33b)
            (s33b :unspecified s33l)
            (author :full-affirmative s33p)
            (author :full-affirmative s33a1)
            (author :full-affirmative s33a2)
            (author :full-affirmative s33e)
            (author :full-affirmative s33f)
            (author :full-affirmative s34p)
            (s34p :full-affirmative s34h)
            (s34h :unspecified s34f)
            (author :full-affirmative s34s)
            (author :full-affirmative s34l)
            (author :full-affirmative s35t)
            (author :full-affirmative s35b)
            (author :full-affirmative s36w)
            (author :full-affirmative s36x)
            (author :full-affirmative s36d)
            (author :full-affirmative s36e1)
            (author :full-affirmative s36e2)
            (author :full-affirmative s36h)
            (author :full-affirmative s36l)
            (author :full-affirmative s37h)
            (author :full-affirmative s37r)
            (s37r :unspecified s37l)
            (author :full-affirmative s38h)
            (author :full-affirmative s38p)
            (author :full-affirmative s38e)
            (author :full-affirmative s39s)
            (author :full-affirmative s40e)
            (author :full-affirmative s40c)
            (author :full-affirmative s40f)
            (author :full-affirmative s40h1)
            (author :full-affirmative s40h2)
            (author :full-affirmative s40h3)
            (author :full-affirmative s40x)
            (author :full-affirmative s40z3)
            (author :full-affirmative s40u)
            (author :full-affirmative s40ju))
    :coref ((s1y :same-entity s3p)
            (s3p :same-entity s4y)
            (s4y :same-entity s5h)
            (s5h :same-entity s6y)
            (s6y :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s9y)
            (s9y :same-entity s10p)
            (s10p :same-entity s12y)
            (s12y :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14y)
            (s14y :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19y)
            (s19y :same-entity s20y)
            (s20y :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25y)
            (s25y :same-entity s26y)
            (s26y :same-entity s27h)
            (s27h :same-entity s28p)
            (s28p :same-entity s31y)
            (s31y :same-entity s32p)
            (s32p :same-entity s33y)
            (s33y :same-entity s34p)
            (s34p :same-entity s36y)
            (s36y :same-entity s37y)
            (s37y :same-entity s38y)
            (s38y :same-entity s40y)
            (s4k :same-entity s5k)
            (s5k :same-entity s27k)
            (s27k :same-entity s28k)
            (s28k :same-entity s29k)
            (s29k :same-entity s30k)
            (s30k :same-entity s32k)
            (s32k :same-entity s33k)
            (s33k :same-entity s34k)
            (s34k :same-entity s36k)
            (s34k :same-entity s35l)
            (s1o :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s16o)
            (s16o :same-entity s17o)
            (s17o :same-entity s20o)
            (s5d :same-event s26c)
            (s26c :same-event s27d)
            (s5t :same-event s27t)
            (s5l :same-event s27l)
            (s13e :same-event s14e)
            (s5o :same-entity s27o)
            (s27o :same-entity s26o)
            (s20h :same-entity s21h)
            (s19t :same-event s38h)
            (s5l :same-event s33l)))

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
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; and :op1 school; school; school :name name; and :op2 school; school; school :name name; 考入-01 :ARG1 armed-organization ... (2 more)
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: and :op1 任-01; 任-01 :ARG1 consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长; consecutive :op5 团长; have-org-role-91 :ARG3 团长; 任-01 :duration 间; 间; 间 :op1 date-entity ... (6 more)
  you have, the gold does not: consecutive :op1 任-01; 任-01 :ARG1 and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity; consecutive :op2 任-01; 任-01; 任-01 :ARG0 implicit-argument ... (4 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 and; and :op1 委员; and; and :op2 委员; and :op3 主席; have-org-role-91 :ARG2 organization; organization; organization :name name; and :op4 理事; have-org-role-91 :ARG2 organization; organization ... (4 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :temporal 同时; 同时; have-org-role-91 :mod 也; 也; have-org-role-91 :aspect state; and :op2 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :aspect state; and :op3 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 association; association ... (10 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 活动 :topic 庆典; 庆典 :mod 重大; 庆典 :mod 国家; 担任-01 :frequency 多次; 多次
  you have, the gold does not: 知名-01 :cause 担任-01; 指挥 :topic 演奏-01; 活动 :mod 庆典; 活动 :mod 重大; 活动 :mod 国家; 担任-01 :frequency 次; 次; 次 :quant 多; 多
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :frequency 连续; 提出-01 :aspect habitual ... (2 more)
  you have, the gold does not: 立法-01 :aspect performance; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; 提出-01 :mod 连续; 提出-01 :mod 都; 都; 会议 :mod 全国; 全国; 会议 :mod 政协; 政协; 提出-01 :aspect performance; 立法-01 :aspect performance; 建议-01 :aspect state
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: and; and :op1 出生-01; and :op2 成长-01; 成长-01 :ARG0 出生-01; 成长-01 :aspect performance; and :op3 喜欢-01
  you have, the gold does not: consecutive; consecutive :op1 出生-01; consecutive :op2 成长-01; 成长-01 :ARG0 individual-person; 成长-01 :aspect process; consecutive :op3 喜欢-01
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and :op1 参加-01; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :temporal 小学; between :op2 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor; and :op2 开始-01; 开始-01 :ARG0 individual-person; 自学-01 :aspect endeavor; and :op3 演奏-01 ... (5 more)
  you have, the gold does not: consecutive; consecutive :op1 参加-01; 宣传队 :mod 学校; 参加-01 :temporal and; and :op1 年级; 年级 :mod 小学; and :op2 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 4; 参加-01 :aspect performance; consecutive :op2 自学-01; 自学-01 :aspect performance; consecutive :op3 演奏-01 ... (5 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; individual-person :mod 幼年; 学习-01 :aspect performance; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 摸索-02 :aspect performance; consecutive :op2 尽显-00; 音乐; 尽显-00 :aspect state
  you have, the gold does not: and :op1 为主-01; and; 学习-01 :aspect state; 了解-02 :ARG1 音乐; 了解-02 :aspect state; 摸索-02 :aspect state; 为主-01 :temporal 幼年; 为主-01 :mod 主要; 主要; and :op2 尽显-00; 尽显-00 :aspect performance
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程
  you have, the gold does not: consecutive; consecutive :op1 虚报-01; individual-person :age 13; consecutive :op2 报名-01; 报名-01 :ARG0 individual-person; 参加-01 :ARG1 工程兵; 工程兵
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 录取-01 :reason 满-02; 满-02; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 满-02 :aspect state; 满-02 :polarity -
  you have, the gold does not: 录取-01 :cause 满-01; 满-01; 满-01 :polarity -; 满-01 :ARG0 individual-person; 满-01 :ARG1 要求; 要求 :mod 年龄; 满-01 :aspect state
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01
  you have, the gold does not: and :op1 招生-01; 招生-01 :ARG1 province; 招生-01 :temporal date-entity
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; have-reason-91 :ARG2 空缺-01; 空缺-01 :place 县 ... (14 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :cause 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-01; 咳嗽-01 :aspect process; 导致-01 :ARG1 have-91; have-91; have-91 :ARG1 肺部; individual-person :part 肺部; have-91 :ARG2 钙化点; have-91 :aspect state; 导致-01 :aspect state; but-91 :ARG2 接到-01 ... (15 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; 满-02 :temporal 当时; 满-02 :aspect state; 满-02 :polarity -; 通过-03 :ARG1 体检; 体检
  you have, the gold does not: 满-01 :ARG0 individual-person; 满-01; 满-01 :polarity -; 满-01 :ARG1 temporal-quantity; 满-01 :aspect state; 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 体检-01 :aspect performance; 通过-03 :temporal 后来; 后来; 通过-03 :temporal 当时
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :ARG0 individual-person; 学习-01 :aspect process; 开始-01 :mod 才; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 开始-01 :aspect performance; 学习-01 :mod 才; 学习-01 :manner 正式; 正式; 学习-01 :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person; 学习-01 :aspect activity
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00 :temporal 之前; 之前; 之前 :op1 离开-01; 接触-00 :aspect performance
  you have, the gold does not: 接触-00 :manner 完全; 完全; 接触-00 :temporal 前; 前; 前 :op1 离开-01; 接触-00 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person
  you have, the gold does not: 分配-01 :ARG1 individual-person; 分配-01 :ARG2 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 individual-person; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect performance
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; 到-01 :aspect state ... (19 more)
  you have, the gold does not: but-91 :ARG1 have-91; have-91 :ARG1 学员; armed-organization :part 学员; have-91 :ARG2 时间; 时间 :mod 专业; 时间 :topic 学习-01; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity :mod 不到; 不到; have-91 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1 ... (27 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 要领 :mod 乐器; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 乐器 :part 要领; 掌握-01 :reason 凭借-01; 凭借-01 :aspect state; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 考核 :temporal 之后; 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person; 学习-01 :aspect process
  you have, the gold does not: 脱颖而出-01 :place 考核; 考核 :mod 之后; 阶段 :topic 学习-01; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; have-org-role-91; 出任-01 :aspect state
  you have, the gold does not: 队长 :mod 乐队; 任-01 :temporal 先后; 出任-01 :aspect performance
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; 自办-01 :ARG1 association; 自办-01 :temporal date-entity; 自办-01 :aspect performance; 推举-01 :temporal date-entity
  you have, the gold does not: consecutive :op1 办-01; 办-01; 办-01 :ARG0 implicit-argument; 办-01 :ARG1 association; 办-01 :manner 自; 自; 办-01 :temporal date-entity; 办-01 :aspect performance; have-org-role-91 :ARG3 主席; have-org-role-91; have-org-role-91 :ARG2 association
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; and :op2 举办-01; 普及-01 :cause 讲座; 普及-01; 普及-01 :ARG0 individual-person; 普及-01 :ARG1 音乐; 普及-01 :aspect performance; 举办-01 :aspect performance ... (20 more)
  you have, the gold does not: consecutive; consecutive :op1 放到-01; 精力 :quant 更多; 更多; 推广-01 :aspect process; 普及-01 :aspect process; 放到-01 :temporal 后; consecutive :op2 举办-01; 讲座 :mod 音乐; 讲座 :mod 普及; 普及; 举办-01 :aspect habitual; consecutive :op3 演出-01; and :mod 各地 ... (16 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: have-org-role-91 :ARG3 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; have-org-role-91 :ARG3 主任; 担任-01 :aspect performance; 评委 :place 比赛 ... (20 more)
  you have, the gold does not: 执委 :mod 评审-01; 评审-01; 评审-01 :ARG1 资格; 资格; 资格 :mod 系列; 系列; 系列 :mod 艺术; 艺术; 系列 :mod 专业; 专业; 专业 :mod 音乐; armed-organization :part 系列; armed-organization; armed-organization :name name ... (22 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; 教授 :place 大学; 大学; 大学 :unit 所; 大学 :example and; 大学 :quant 十余; and :op2 策划-01; and :op3 festival; festival; festival :name name; and :op3 担任-01; 担任-01 :place 活动
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 identity-91; have-org-role-91 :ARG3 教授; have-org-role-91; have-org-role-91 :ARG2 school; school :quant 十余; school :unit 所; school :example and; school; identity-91 :mod 也; 也; and :op3 策划-01; and :op3 event ... (3 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; 进入-01 :purpose 参政-01; 参政-01; 参政-01 :ARG0 individual-person; 参政-01 :aspect activity; 连任-01 :aspect state
  you have, the gold does not: have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; political-organization :ord ordinal-entity; 进入-01 :purpose 参政-00; 参政-00; 参政-00 :ARG0 individual-person; 参政-00 :aspect performance; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提案-01 :aspect performance; have-org-role-91 :ARG2 政协; 政协 :mod 全国
  you have, the gold does not: 立法-01 :aspect performance; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :mod 都; 都; 提出-01 :place 会议; 会议; 会议 :mod 全国; 会议 :mod 政协
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 使用-01 :aspect performance; 速度 :mod 国歌; 情绪 :mod 国歌; 改变-01 :aspect performance; 嬉笑-00 :aspect performance; 打闹-00 :aspect performance; 演唱-01 :aspect performance; 播放-01 :aspect performance; 播放-01 :place or; or; or :op1 婚丧; or :op2 活动; 活动 :topic 商业; 出现-01 :aspect state ... (3 more)
  you have, the gold does not: 使用-01 :aspect state; 改变-01 :ARG0 implicit-argument; implicit-argument; 国歌 :part 速度; 国歌 :part 情绪; 改变-01 :aspect habitual; 嬉笑-00 :ARG0 implicit-argument; implicit-argument; 嬉笑-00 :aspect habitual; 打闹-00 :ARG0 implicit-argument; 打闹-00 :aspect habitual; 演唱-01 :aspect process; 播放-01 :place and; and ... (6 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01; 作出-01 :ARG0 人; 作出-01 :ARG1 行为; 行为; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至 ... (16 more)
  you have, the gold does not: 行为-01; 行为-01 :ARG0 人; 人 :quant 有; 有; 行为-01 :ARG2 国歌; 行为-01 :manner and; and :op1 不尊重-01; 不尊重-01; 不尊重-01 :ARG1 国歌; 不尊重-01 :aspect state; and :op2 亵渎-01; 亵渎-01; 亵渎-01 :ARG1 国歌; 亵渎-01 :aspect state ... (15 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 经历-01 :ARG1 变动; 变动; 变动 :quant 几; 变动 :unit 次; 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; and :op3 exist-91; exist-91; exist-91 :ARG1 方面 ... (7 more)
  you have, the gold does not: 经历-01 :ARG1 变动-00; 变动-00; 变动-00 :ARG1 国歌; 变动-00 :quant 几; 变动-00 :unit 次; 经历-01 :temporal 历史; and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state; and :op3 have-91; have-91; have-91 :ARG1 国歌 ... (4 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位; 音乐家 :quant 1; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本 ... (24 more)
  you have, the gold does not: consecutive; consecutive :op1 看到-01; 新闻 :topic 发现-01; 音乐家 :age 70; 发现-01 :ARG1 have-91; have-91; have-91 :ARG1 版本; 曲谱 :mod 国歌; 引用-01 :place 报道; 报道; 报道 :mod 媒体; have-91 :ARG2 错误; have-91 :aspect state; 发现-01 :aspect performance ... (12 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 存在-01 :temporal 当时; 存在-01 :aspect state; 发表-01 :place newspaper; 表示-01 :aspect state
  you have, the gold does not: 表示-01 :ARG1 have-91; have-91; have-91 :ARG1 意识; 意识 :possessor 国歌; have-91 :ARG2 问题; have-91 :mod 也; have-91 :temporal 当时; have-91 :aspect state; 发表-01 :medium newspaper; 表示-01 :mod 还; 还; 表示-01 :aspect performance
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01 ... (17 more)
  you have, the gold does not: 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 须-01; 须-01; 须-01 :ARG0 implicit-argument; implicit-argument; 须-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 保护-01 :aspect state; 立法-01 :aspect performance; 须-01 :aspect state; have-cause-91 :ARG2 and ... (13 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; 故事 :topic country; 渗透-01 :ARG0 and; 渗透-01; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01; 立法-01 :aspect process
  you have, the gold does not: 情结 :mod 爱国主义; 爱国主义; 故事 :mod country; 渗透-00 :ARG1 and; 渗透-00; 渗透-00 :place 国歌; 反映-02 :manner 立法-01; 立法-01 :aspect performance
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; government-organization :part 会议; government-organization; government-organization :name name; government-organization :ord ordinal-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: exist-91 :ARG1 中; 中; 中 :op1 国歌; 故事 :topic country; exist-91 :ARG1 中; and :op3 喝彩-01; 喝彩-01; 喝彩-01 :ARG1 立法-01; 立法-01 :temporal 终于; 国歌; 国歌 :possessor person; 喝彩-01 :aspect performance; identity-91 :aspect state
  you have, the gold does not: exist-91 :ARG1 国歌; 故事 :mod country; exist-91 :ARG1 国歌; and :op3 喝彩-00; 喝彩-00; 喝彩-00 :ARG0 person; 喝彩-00 :ARG1 立法-01; 立法-01 :mod 终于; 喝彩-00 :aspect performance; 写下-01 :mod 也; 也
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上
  you have, the gold does not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 呼吁-01; 让-02 :ARG0 implicit-argument; implicit-argument; 让-02 :aspect state; 呼吁-01 :place 会; 会; 呼吁-01 :mod 也; 也; 呼吁-01 :mod 曾; 曾
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; 评为-01 :aspect performance; 评为-01 :temporal date-entity; 评选-01 :ARG0 magazine; magazine; magazine :name name; 人物 :topic 音乐; 人物 :place country
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :ARG0 individual-person; 获评-00 :ARG1 award; 获评-00 :temporal date-entity; 获评-00 :aspect performance; 评选-01 :ARG0 newspaper; newspaper; newspaper :name name; 人物 :mod 音乐; 人物 :mod country
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; and :op2 名家; 名家; 名家 :mod 德艺双馨
  you have, the gold does not: 授予-01 :ARG1 名师名家; 名师名家; 名师名家 :mod 德艺双馨
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 军中 ... (42 more)
  you have, the gold does not: and :op1 评价-01; 评价-01; 评价-01 :ARG0 newspaper; 评价-01 :ARG1 individual-person; 评价-01 :manner publication; publication; publication :name name; name; name :op1 "军中"; name :op2 "第一"; name :op3 "青年"; name :op4 "指挥"; 评价-01 :mod 曾; 评价-01 :aspect performance ... (31 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative 届(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (成长-01(s6) :overlap 喜欢-01(s6)); (city(s1) :same-entity city(s6)); (参加-01(s7) :overlap 开始-01(s7)); (开始-01(s7) :overlap 自学-01(s7)); (开始-01(s7) :overlap 演奏-01(s7)); (author :full-affirmative 演奏-01(s7)); (为主-01(s8) :overlap 学习-01(s8)); (为主-01(s8) :overlap 了解-02(s8)); (为主-01(s8) :overlap 摸索-02(s8)); (author :full-affirmative 音乐(s8)); (底(s9) :overlap 虚报-01(s9)) ... (166 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 毕业-01(s1)); (document-creation-time :before date-entity(s1)); (毕业-01(s1) :before 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before date-entity(s2)); (document-creation-time :before date-entity(s2)); (document-creation-time :before 任-01(s2)); (date-entity(s2) :overlap 任-01(s2)); (document-creation-time :overlap 任-01(s2)); (author :full-affirmative 任-01(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap 享受-01(s3)); (author :full-affirmative have-org-role-91(s3)); (document-creation-time :before 知名-01(s4)); (知名-01(s4) :overlap 担任-01(s4)); (document-creation-time :before 提出-01(s5)); (提出-01(s5) :overlap 成为-01(s5)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 当选-01(s5)) ... (142 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; 少将 :mod 陆军; implicit-predicate :aspect state; and :op1 university; university ... (7 more)
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; 军衔 :mod 陆军; identity-91 :aspect state; and :op1 school; school; school :name name; and :op2 school; school; school :name name ... (3 more)
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长; consecutive :op5 团长; have-org-role-91 :ARG3 团长; 任-01 :duration 间; 间 ... (7 more)
  you have, the gold does not: 任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; have-org-role-91 :ARG3 and; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity; and :op2 任-01; 任-01 ... (5 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 and; and; and :op1 委员; political-organization :ord and; and; and :op1 ordinal-entity; and :op2 ordinal-entity; and :op2 委员; and :op3 主席; have-org-role-91 :ARG2 organization; organization ... (7 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91 :ARG1 individual-person; 委员 :ord ordinal-entity; 委员 :ord ordinal-entity; have-org-role-91 :temporal 同时; 同时; have-org-role-91 :mod 也; 也; have-org-role-91 :aspect state; and :op2 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :aspect state; and :op3 have-org-role-91; have-org-role-91 :ARG1 individual-person ... (11 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 指挥 :place 活动; 活动 :topic 庆典; 庆典 :mod 重大; 庆典 :mod 国家; 担任-01 :aspect performance
  you have, the gold does not: 知名-01 :cause 担任-01; 指挥 :topic 演奏-01; 指挥 :mod 活动; 活动 :mod 庆典; 活动 :mod 重大; 活动 :mod 国家; 担任-01 :aspect habitual
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :aspect process; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name ... (6 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG1 提案; 提案; 立法-01 :ARG1 提案; 立法-01 :aspect performance; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; 提出-01 :mod 连续; 提出-01 :mod 都; 都; 会议 :mod political-organization; political-organization ... (5 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: and; and :op1 出生-01; and :op2 成长-01; 成长-01 :ARG0 出生-01; 成长-01 :aspect performance; and :op3 喜欢-01
  you have, the gold does not: consecutive; consecutive :op1 出生-01; consecutive :op2 成长-01; 成长-01 :ARG0 individual-person; 成长-01 :aspect process; consecutive :op3 喜欢-01
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and :op1 参加-01; 参加-01 :ARG1 宣传队; 宣传队; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :temporal 小学; between :op2 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor; and :op2 开始-01; 开始-01 :ARG0 individual-person ... (12 more)
  you have, the gold does not: consecutive; consecutive :op1 参加-01; 参加-01 :ARG1 队; 队; 队 :mod 宣传; 宣传; 队 :possessor 学校; 参加-01 :temporal and; and :op1 年级; 年级 :mod 小学; and :op2 年级; 年级 :mod 小学; 年级 :ord ordinal-entity; ordinal-entity ... (12 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: individual-person :mod 幼年; 学习-01 :aspect performance; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 摸索-02 :aspect performance; 尽显-00 :ARG0 天赋; 尽显-00 :aspect state
  you have, the gold does not: 学习-01 :temporal 幼年; 学习-01 :aspect state; 了解-02 :ARG1 音乐; 了解-02 :aspect state; 摸索-02 :aspect process; 为主-01 :mod 主要; 主要; 尽显-00 :ARG1 天赋; 尽显-00 :aspect performance
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程
  you have, the gold does not: consecutive; consecutive :op1 虚报-01; individual-person :age 13; 年龄 :possessor individual-person; consecutive :op2 报名-01; 报名-01 :ARG0 individual-person; 参加-01 :ARG1 工程兵; 工程兵
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; 通过-03 :ARG1 and; 录取-01 :reason 满-02; 满-02; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 满-02 :aspect state; 满-02 :polarity -
  you have, the gold does not: 通过-03 :ARG0 and; 体检 :possessor individual-person; 政审 :possessor individual-person; 录取-01 :cause 满-01; 满-01; 满-01 :ARG0 individual-person; 满-01 :polarity -; 满-01 :ARG1 要求; 要求 :mod 年龄; 满-01 :aspect state
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: 招生-01 :aspect performance; exist-91 :mod 只
  you have, the gold does not: 招生-01 :aspect habitual; 名额 :mod 只
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; have-reason-91 :ARG2 空缺-01; but-01 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 入选-01; have-reason-91 :ARG2 exist-91; exist-91 :ARG0 肺部; exist-91 :ARG1 钙化点; exist-91 :reason 咳嗽-01 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :cause 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-01; 咳嗽-01 :aspect state; 导致-01 :ARG1 exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; 导致-01 :aspect state; but-91 :ARG2 接到-01; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular ... (9 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; 满-02 :temporal 当时; 满-02 :aspect state; 满-02 :polarity -; 通过-03 :manner 顺利; consecutive :op2 考入-01; 凭借-01 :aspect state
  you have, the gold does not: and :op1 通过-03; 满-01 :ARG0 individual-person; 满-01; 满-01 :polarity -; 满-01 :ARG1 temporal-quantity; 满-01 :temporal 当时; 满-01 :aspect state; 通过-03 :mod 顺利; 通过-03 :temporal 后来; 后来; and :op2 考入-01; and
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :ARG0 individual-person; 开始-01 :mod 才; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 学习-01 :mod 才; 学习-01 :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 之前; 之前 :op1 离开-01; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 and; and; and :op1 individual-person; and :op2 乐器; 接触-01 :polarity -; 接触-01 :mod 完全; 完全; 接触-01 :temporal 前; 前; 前 :op1 离开-01; 接触-01 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: 分配-01 :ARG1 individual-person; 分配-01 :ARG2 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 individual-person; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect performance; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "军乐团"
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; 到-01 :aspect state ... (12 more)
  you have, the gold does not: but-91 :ARG1 have-91; have-91 :ARG1 学员; armed-organization :part 学员; have-91 :ARG2 时间; 时间 :mod 专业; 时间 :mod 学习-01; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity :mod 不到; 不到; have-91 :mod 只; 只; have-91 :cause 处于-01 ... (17 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 要领 :mod 乐器; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 乐器 :part 要领; 掌握-01 :reason 凭借-01; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: 脱颖而出-01 :place 考核; 阶段 :topic 学习-01; 阶段 :mod and; and; and :op1 正规; and :op2 紧张; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: have-org-role-91 :ARG3 演奏员; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; have-org-role-91; 出任-01 :aspect state
  you have, the gold does not: 队长 :mod 乐队; have-org-role-91 :ARG3 and; 任-01 :temporal 先后; 出任-01 :aspect performance
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; 自办-01 :ARG1 association; 自办-01 :temporal date-entity; 自办-01 :aspect performance; 推举-01 :temporal date-entity
  you have, the gold does not: consecutive :op1 办-01; 办-01; 办-01 :ARG0 implicit-argument; 办-01 :ARG1 association; 办-01 :manner 自; 自; 办-01 :temporal date-entity; 办-01 :aspect performance; have-org-role-91 :ARG3 主席; have-org-role-91; have-org-role-91 :ARG2 association
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; 放到-01 :aspect performance; 普及-01 :cause 讲座; 普及-01; 普及-01 :ARG0 individual-person; 普及-01 :ARG1 音乐; 普及-01 :aspect performance; 举办-01 :aspect performance; and :op3 带队-01 ... (18 more)
  you have, the gold does not: 精力 :quant 更多; 更多; 推广-01 :aspect process; 普及-01 :aspect process; 放到-01 :temporal 后; 放到-01 :aspect process; 讲座 :mod 音乐; 讲座 :mod 普及; 普及; 举办-01 :aspect habitual; and :op3 演出-01; 演出-01 :manner 带-01; 带-01; 带-01 :ARG0 individual-person ... (13 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: have-org-role-91 :ARG3 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; have-org-role-91 :ARG3 主任; 担任-01 :aspect performance; 评委 :place 比赛 ... (9 more)
  you have, the gold does not: 执委 :mod 评审; 评审; 执委 :mod 资格; 资格; have-org-role-91 :ARG3 and; have-org-role-91 :ARG2 系列; 系列; 系列 :mod 艺术; 艺术; 系列 :mod 专业; 专业; 专业 :mod 音乐; 系列 :part armed-organization; armed-organization ... (19 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授 :place 大学; identity-91 :aspect state; and :op3 festival; festival; festival :name name; 担任-01 :place 活动
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 and; and :op1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 大学; have-org-role-91 :ARG3 教授; have-org-role-91 :mod 也; 也; have-org-role-91 :aspect state; and; and :op3 event; event ... (1 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; 参政-01 :aspect activity; 连任-01 :aspect state
  you have, the gold does not: have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; political-organization :ord ordinal-entity; 参政-01 :aspect process; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :aspect process; 提案-01 :aspect performance; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 提出-01 :aspect performance
  you have, the gold does not: 提出-01 :ARG1 提案; 提案; 立法-01 :ARG1 提案; 立法-01 :aspect performance; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :mod 都; 都; 提出-01 :place 会议; 会议 ... (7 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 使用-01 :aspect performance; 速度 :mod 国歌; 情绪 :mod 国歌; 改变-01 :aspect performance; and :op1 嬉笑-00; 嬉笑-00; 嬉笑-00 :aspect performance; and :op2 打闹-00; 打闹-00; 打闹-00 :aspect performance; 播放-01 :aspect performance; 播放-01 :place or; or; or :op1 婚丧 ... (6 more)
  you have, the gold does not: 使用-01 :aspect process; 改变-01 :ARG0 implicit-argument; implicit-argument; 速度 :possessor 国歌; 情绪 :possessor 国歌; 改变-01 :aspect habitual; and :op1 嬉笑-01; 嬉笑-01; 嬉笑-01 :ARG0 implicit-argument; implicit-argument; 嬉笑-01 :aspect habitual; and :op2 打闹-01; 打闹-01; 打闹-01 :ARG0 implicit-argument ... (14 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; or :op3 侮辱; 侮辱 :mod 甚至; 甚至; 人 :quant 一些; 篡改-01 :end-state have-example-91; have-example-91; have-example-91 :ARG2 and; 歌 :topic 二奶 ... (3 more)
  you have, the gold does not: 人 :quant 有; 有; 人 :mod 一些; 人 :mod 还; 还; 行为 :mod 不尊重; 不尊重; 行为 :mod 亵渎; 行为 :mod 侮辱; 行为 :topic 国歌; 篡改-01 :ARG2 and; 歌 :mod 二奶; 歌 :mod 炒股; 作出-01 :aspect habitual
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; 方面 :example and; 力度 :mod 唱奏; 统一
  you have, the gold does not: 经历-01 :temporal 历史; and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state; 方面 :mod and
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本; 引用-01 :ARG0 报道-01; 报道-01; 报道-01 :ARG0 媒体; 报道-01 :aspect performance; 曲谱 :part 国歌; exist-91 :ARG2 错误; 发现-01 :aspect state; 看到-01 :temporal 提交-01 ... (13 more)
  you have, the gold does not: 新闻 :topic 发现-01; 发现-01 :ARG1 have-91; have-91; have-91 :ARG1 版本; 版本 :mod 国歌; 引用-01 :place 报道; 报道; 报道 :mod 媒体; have-91 :ARG2 错误; have-91 :aspect state; 发现-01 :aspect performance; 看到-01 :temporal date-entity; 看到-01 :temporal 草案; 提交-01 :purpose 初审-01 ... (11 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 存在-01 :temporal 当时; 存在-01 :aspect state; 表示-01 :aspect state
  you have, the gold does not: 表示-01 :ARG1 have-91; have-91; have-91 :ARG1 意识; 国歌 :part 意识; have-91 :ARG2 问题; have-91 :mod 也; have-91 :temporal 当时; have-91 :aspect state; 表示-01 :mod 还; 还; 表示-01 :aspect performance
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 保护-01 :aspect process; 受到-01 :aspect performance ... (9 more)
  you have, the gold does not: 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 须-01; 须-01; 须-01 :ARG0 implicit-argument; implicit-argument; 须-01 :ARG1 立法-01; 立法-01 :ARG0 implicit-argument; 保护-01 :aspect state; 立法-01 :aspect performance; 须-01 :aspect state; have-cause-91 :ARG2 and ... (11 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; 故事 :topic country; 渗透-01 :ARG0 and; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 立法-01 :aspect process
  you have, the gold does not: 反映-02 :ARG0 implicit-argument; implicit-argument; 情结 :mod 爱国主义; 爱国主义; 故事 :mod country; 渗透-01 :ARG1 and; 渗透-01 :place 国歌; 渗透-01 :aspect state; 立法-01 :aspect performance
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; 表决-01 :ARG1 通过-01; 表决-01 :temporal date-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 通过-01 :ARG0 会议; 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; government-organization :part 会议; government-organization; government-organization :name name; government-organization :ord ordinal-entity; 通过-01 :manner 表决-01; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: exist-91 :ARG1 中; 中; 中 :op1 国歌; 故事 :topic country; exist-91 :ARG1 中; 国歌; 国歌 :possessor person; identity-91 :aspect state
  you have, the gold does not: exist-91 :ARG1 国歌; 故事 :mod country; exist-91 :ARG1 国歌; 喝彩-01 :ARG0 person; 写下-01 :mod 也; 也
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上
  you have, the gold does not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 呼吁-01; 让-02 :aspect state; 呼吁-01 :place 会; 会; 呼吁-01 :mod 也; 也; 呼吁-01 :mod 曾; 曾
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; 评为-01 :aspect performance; 评为-01 :temporal date-entity; 评选-01 :ARG0 magazine; magazine; magazine :name name
  you have, the gold does not: and :op1 获-01; 获-01; 获-01 :ARG0 individual-person; 获-01 :ARG1 评-01; 评-01; 评-01 :ARG1 individual-person; 评-01 :ARG2 award; 评-01 :aspect performance; 获-01 :temporal date-entity; 获-01 :aspect performance; 评选-01 :ARG0 newspaper; newspaper; newspaper :name name
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 名师 :mod 德艺双馨; 名家 :mod 德艺双馨
  you have, the gold does not: and :mod 德艺双馨
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 军中; 指挥 :ord ordinal-entity ... (41 more)
  you have, the gold does not: and :op1 评价-01; 评价-01; 评价-01 :ARG0 newspaper; 评价-01 :ARG1 individual-person; 评价-01 :manner 题; identity-91 :ARG1 题; identity-91 :ARG2 publication; publication; publication :name name; name; name :op1 "军中"; name :op2 "第一"; name :op3 "青年"; name :op4 "指挥" ... (48 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (author :full-affirmative 提案-01(s5)); (出生-01(s6) :after 成长-01(s6)); (成长-01(s6) :overlap 喜欢-01(s6)); (city(s1) :same-entity city(s6)); (参加-01(s7) :overlap 开始-01(s7)); (开始-01(s7) :overlap 自学-01(s7)); (开始-01(s7) :overlap 演奏-01(s7)); (author :full-affirmative 开始-01(s7)) ... (173 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before 毕业-01(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before between(s2)); (between(s2) :overlap 任-01(s2)); (document-creation-time :overlap 任-01(s2)); (author :full-affirmative 任-01(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap 享受-01(s3)); (author :full-affirmative have-org-role-91(s3)); (individual-person(s1) :same-entity individual-person(s3)); (document-creation-time :before 担任-01(s4)); (document-creation-time :before 提出-01(s5)); (提出-01(s5) :after 当选-01(s5)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 当选-01(s5)); (document-creation-time :overlap 成为-01(s5)); (国歌(s4) :same-entity 国歌(s5)); (document-creation-time :before date-entity(s6)) ... (198 more)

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
