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
- 然后 opening a sentence → `(and :op1 (implicit-predicate) :op2 clause)`. 另外/此外 in news, wiki and biographies → no implicit-predicate: drop it at the start of a sentence (gold zh-t0013 s5, doc 13 s25, s37), and inside a sentence join the two clauses with `(and :op1 X :op2 Y)` (gold zh-t0015 s12).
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
- A post in a named body (X 的 委员/主席/理事/团长/演奏员/总监/执委/评委, 任 X 团长) → `(委员 :ARG3-of (have-org-role-91 :ARG2 org))`, never `:part-of org` or `:place org`. Several posts in the same body share one have-org-role-91 node, and EVERY title points to it: 任 解放军 军乐团 演奏员 、 指挥 、 团长 → `(and :op1 (演奏员 :ARG3-of (s2h / have-org-role-91 :ARG2 org)) :op2 (指挥 :ARG3-of s2h) :op3 (团长 :ARG3-of s2h))`. Never put :ARG3-of on the `and`, and never only on the first title. 第十一届 全国 政协 委员 → `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization "全国" "政协" :ord (ordinal-entity :value 11 :unit (届)))))`.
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
- The token 必须 (outside show-rule texts) → `必须-01` with the required action as :ARG0, no 须-01 node and no implicit person: 所以 必须 要 立法 保护 国歌 → `(必须-01 :ARG0 (立法-01 :purpose (保护-01 :ARG1 国歌)))`. 理应 V → `(理应-00 :ARG0 (V …))` as its own head (gold doc 13 s33: 理应 受到 法律 的 保护 → `(理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 (法律))))`).
- "他 (也) 是 A 委员 ， B 委员 ， C 主席" or "X 是 Y 的 兼职 教授" → `(identity-91 :ARG1 he :ARG2 (and :op1 (委员 :ARG3-of (have-org-role-91 :ARG2 A)) :op2 … ))`, with the titles as the ARG2 of identity-91, not have-org-role-91 with :ARG1 he (gold doc 13 s3; s25: `(教授 :mod (兼职) :place (大学 …))`).
- Senses from gold doc 13: 自办 → 自办-01 (never 办-01 :manner 自); 现任 → 现任-01; 获评 为 / 被 评为 → 评为-01 (ARG1 the person, ARG2 the title); 被 老师 分配 吹奏 X → `(分配-01 :ARG0 老师 :ARG1 (吹奏-00 :ARG0 he :ARG1 X) :ARG2 he)`; the token 存在 → 存在-01 (ARG0 the thing, ARG1 问题), not have-91; 带队 → 带队-01; 评价 → 评价-02, not -01. 多次 is one node `:frequency (多次)`; 名师 名家 → `(and 名师 名家)`; 工程兵 → `(兵 :topic (工程))`. 音乐 周报 → `magazine`; 中央 音乐 学院 and 北京 大学 → `university`.

## Edits so far (most recent last)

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
- applied modify: Doc 13 gold uses have-reason-91/:reason for 因…而 and 由于; both runs wrote :cause
- applied add: Both runs wrote 须-01 and put 理应 under :mod; gold has 必须-01 and 理应-00
- applied modify: Gold doc 13 wrote temporal-quantity for ages and 满-02; both runs wrote a bare :age and 满-01
- applied modify: Both runs wrote implicit-predicate for 此外/另外 in the biography
- applied modify: Runs attached the shared role node only to the first title or to the and
- applied add: Both runs wrote have-org-role-91 :ARG1 for 是 + titles; gold uses identity-91
- applied modify: Both runs wrote :ARG1-of 开始-01 in the biography
- applied add: Both runs guessed these senses, split or merged these nodes, and mistyped them

The practice material is given to you in 11 parts; this is part 7. The current notes already hold what you wrote from the earlier parts.

## Practice document 14 (zh-t0006)

The document, one sentence per line: the sentence number, a tab, its words.

1	天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播
2	本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行
3	本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取代 迈可·寇斯 在 常座 评审 的 位置 ， 而 提姆·冈恩 却 为 设计师 的 指导 顾问
4	本季 有 16 位 设计师 争取 冠军 的 头衔
5	而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 科技 和 设备 、 由 欧莱雅 提供 的 十万美元 创业金 ， 以及 获得 在 罗德与泰勒 销售 其 设计 的 成衣 的 机会
6	而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元
7	16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队
8	本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装
9	每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
10	每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ， 而 本次 挑战 并 会 采用 3名 女模特儿 和 2名 男模特儿
11	每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计 并会 作为 SPiN 的 工作 制服
12	两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍摄 电视广告 的 礼服 和 2 款 用作 出席 香水 发布会 的 礼服
13	每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 海迪 并 分别 会 穿着 两款 优胜 设计 拍摄 电视广告 和 出席 香水 发布会
14	每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列
15	每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
16	鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layana 和 Stanley
17	而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle
18	剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙
19	本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并 会 以 投票 方式 投选 其 心爱 设计
20	而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权
21	设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， 并 运用 其 布料 设计 一款 前卫派 时装 和 一款 成衣
22	每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品
23	而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元
24	剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战 会 有 缝纫 助手 协助 设计师 完成 作品 ， 而 缝纫 助手 却 为 早前 被 淘汰 的 设计师
25	本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品
26	而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上
27	设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装
28	而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 纽约市 找寻 灵感
29	而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品
30	本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师
31	剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲自 拜访 和 指导 四强 设计师 ， 而 设计师 回到 纽约 后 并 会 有 缝纫 助手 协助 设计师 完成 设计
32	但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选出 能够 晋身 时装周 的 设计师
33	三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ， 最后 在 时装周 展示 其 时装 系列
34	最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军
35	本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1s / show
            :name (s1n / name :op1 "天桥" :op2 "骄子")
            :ord (s1o / ordinal-entity :value 11 :unit (s1u / 季)))
        :ARG2 (s1j / 节目
            :quant 1
            :unit (s1u2 / 个)
            :mod (s1m / 实境)
            :mod (s1m2 / 竞赛-01
                :aspect state)
            :ARG0-of (s1y / 有关-01
                :ARG2 (s1d / 设计-01
                    :ARG1 (s1f / 时装)
                    :aspect activity)
                :aspect state))
        :aspect state)
    :op2 (s1p / 首播-01
        :ARG0 (s1c / country
            :name (s1n2 / name :op1 "美国"))
        :ARG1 s1s
        :temporal (s1t / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2d / 有别-01
        :ARG0 (s2b / and
            :op1 (s2s / 本季)
            :op2 (s2s2 / 季
                :quant (s2q / 各)
                :mod (s2m / 以往)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2s
        :ARG2 (s2z / 赛季
            :mod (s2t / 团体))
        :aspect state)
    :op3 (s2p / 进行-04
        :ARG0 (s2c / 挑战赛
            :quant (s2q2 / 所有))
        :manner (s2f / 形式
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2x / 队制)
                :aspect state))
        :mod (s2m2 / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人
            :possessor (s3b / 本季))
        :ARG2 (s3p / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3i0 / identity-91
                :ARG2 (s3m / 名模
                    :mod (s3m2 / 超级))
                :aspect state))
        :mod (s3m3 / 同样)
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 (s3r / person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s3j / 评审
            :mod (s3m4 / 常座))
        :companion (s3z / 总监
            :mod (s3m5 / 时尚)
            :mod (s3m6 / 专栏)
            :ARG3-of (s3o / have-org-role-91
                :ARG2 (s3g / magazine
                    :name (s3n2 / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
        :aspect performance)
    :op3 (s3q / 取代-01
        :ARG0 (s3e / 设计师)
        :ARG1 (s3k / individual-person
            :name (s3n3 / name :op1 "迈可·寇斯"))
        :place (s3w / 位置
            :part-of s3j)
        :temporal (s3y / 起
            :op1 s3b)
        :aspect performance)
    :op4 (s3i2 / identity-91
        :ARG1 (s3t / individual-person
            :name (s3n4 / name :op1 "提姆·冈恩"))
        :ARG2 (s3c / 顾问
            :ARG0-of (s3g2 / 指导-01
                :ARG1 s3e
                :aspect state))
        :mod (s3m7 / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 争取-01
    :ARG0 (s4d / 设计师
        :quant 16
        :unit (s4u / 位))
    :ARG1 (s4t / 头衔
        :mod (s4g / 冠军))
    :temporal (s4b / 本季)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5d / 得到-01
        :ARG0 (s5s / 设计师
            :mod (s5g / 冠军))
        :ARG1 (s5b / and
            :op1 (s5z / 专访-01
                :ARG0 (s5m / magazine
                    :name (s5n / name :op1 "美丽佳人"))
                :mod (s5m2 / 特别)
                :medium (s5y / 内页
                    :mod (s5m3 / 杂志))
                :aspect performance)
            :op2 (s5c / vehicle
                :name (s5n2 / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
                :quant 1
                :unit (s5u / 辆)
                :mod (s5x / 型
                    :temporal (s5t / date-entity :year 2013)))
            :op3 (s5e / and
                :op1 (s5k / 科技)
                :op2 (s5q / 设备)
                :ARG1-of (s5v / 提供-01
                    :ARG0 (s5h / company
                        :name (s5n3 / name :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5w / 价值-01
                    :ARG1 (s5r / monetary-quantity
                        :quant 50000
                        :unit (s5u2 / 美元))
                    :aspect state))
            :op4 (s5f / 创业金
                :ARG1-of (s5v2 / 提供-01
                    :ARG0 (s5h2 / company
                        :name (s5n4 / name :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i / identity-91
                    :ARG2 (s5r2 / monetary-quantity
                        :quant 100000
                        :unit (s5u3 / 美元))
                    :aspect state)))
        :aspect performance)
    :op2 (s5o / 获得-01
        :ARG0 s5s
        :ARG1 (s5j / 机会
            :ARG1-of (s5i2 / identity-91
                :ARG2 (s5l / 销售-01
                    :ARG0 s5s
                    :ARG1 (s5ch / 成衣
                        :ARG1-of (s5de / 设计-01
                            :ARG0 s5s
                            :aspect performance))
                    :place (s5p / company
                        :name (s5n5 / name :op1 "罗德与泰勒"))
                    :aspect habitual)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (s6d / 设计师
                :mod (s6g / 冠军))
            :aspect performance))
    :ARG1 (s6b / and
        :op1 (s6j / 机会
            :ARG1-of (s6i / identity-91
                :ARG2 (s6k / 刊登-01
                    :ARG1 (s6z / magazine
                        :name (s6n / name :op1 "美丽佳人"))
                    :aspect performance)
                :aspect state))
        :op2 (s6r / monetary-quantity
            :quant 25000
            :unit (s6u / 美元)
            :ARG1-of (s6t / 提供-01
                :ARG0 (s6h / company
                    :name (s6n2 / name :op1 "欧莱雅"))
                :aspect performance)))
    :mod (s6m2 / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7l / 来到-01
        :ARG0 (s7d / 设计师
            :quant 16
            :unit (s7u / 位))
        :ARG1 (s7c / city
            :name (s7n / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG1 s7d
        :ARG2 (s7i / identity-91
            :ARG1 (s7b / 本季)
            :ARG2 (s7z / 赛季
                :mod (s7t / 团体))
            :aspect state)
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (s7j / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队
            :quant 2)
        :mod (s7m / 并)
        :temporal (s7s / 事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 须-01
    :ARG0 (s8d / 设计师
        :mod (s8m / 每位))
    :ARG1 (s8s / 设计-01
        :ARG0 s8d
        :ARG1 (s8f / 时装
            :quant 1
            :unit (s8u / 款)
            :ARG0-of (s8r / 代表-01
                :ARG1 (s8y / 风格
                    :mod (s8g / 设计)
                    :possessor s8d)
                :aspect state))
        :manner (s8w / 为-02
            :ARG0 (s8c / city
                :name (s8n / name :op1 "纽约"))
            :ARG1 (s8l / 灵感)
            :aspect state)
        :aspect performance)
    :place (s8t / 挑战
        :mod (s8m2 / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师
            :mod (s9m / 每队))
        :ARG2 (s9b / and
            :op1 (s9y / 预算
                :ARG1-of (s9i / identity-91
                    :ARG2 (s9r / monetary-quantity
                        :quant 1000
                        :unit (s9u / 美元))
                    :aspect state))
            :op2 (s9t / 时间
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9r2 / temporal-quantity
                        :quant 1
                        :unit (s9u2 / 天))
                    :aspect state)))
        :purpose (s9c / 完成-01
            :ARG0 s9d
            :ARG1 (s9z / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9w / 优胜者)
        :ARG1 (s9q / 权
            :mod (s9x / 豁免-01
                :ARG1 (s9e / 淘汰-01
                    :place (s9f / 挑战
                        :mod (s9m2 / 下一场))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10r / 须-01
        :ARG0 (s10d / 设计师
            :mod (s10m / 每队))
        :ARG1 (s10s / 设计-01
            :ARG0 s10d
            :ARG1 (s10z / 制服
                :quant 5
                :unit (s10u / 款)
                :mod (s10m2 / 工作)
                :ARG0-of (s10i / 包含-01
                    :ARG1 (s10b / and
                        :op1 (s10f / 服
                            :mod (s10m3 / 侍应)
                            :mod (s10m4 / 男))
                        :op2 (s10f2 / 服
                            :mod s10m3
                            :mod (s10m5 / 女))
                        :op3 (s10f3 / 服
                            :mod (s10m6 / 球童)))
                    :aspect state))
            :affectee (s10c / 俱乐部
                :mod (s10m7 / 乒乓)
                :mod (s10m8 / 社交)
                :ARG1-of (s10v / 创办-01
                    :ARG0 (s10p / individual-person
                        :name (s10n / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i2 / identity-91
                            :ARG2 (s10y / 演员
                                :mod (s10m9 / 知名))
                            :aspect state))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10t / 采用-01
        :ARG0 (s10h / 挑战
            :mod (s10m10 / 本次))
        :ARG1 (s10e / and
            :op1 (s10g / 女模特儿
                :quant 3
                :unit (s10u2 / 名))
            :op2 (s10g2 / 男模特儿
                :quant 2
                :unit (s10u3 / 名)))
        :mod (s10m11 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师
            :mod (s11m / 每队))
        :ARG2 (s11b / and
            :op1 (s11y / 预算
                :ARG1-of (s11i / identity-91
                    :ARG2 (s11r / monetary-quantity
                        :quant 500
                        :unit (s11u / 美元))
                    :aspect state))
            :op2 (s11t / 时间
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11r2 / temporal-quantity
                        :quant 1
                        :unit (s11u2 / 天))
                    :aspect state)))
        :purpose (s11c / 完成-01
            :ARG0 s11d
            :ARG1 (s11z / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11w / 优胜者)
        :ARG1 (s11q / 权
            :mod (s11x / 豁免-01
                :ARG1 (s11e / 淘汰-01
                    :place (s11f / 挑战
                        :mod (s11m2 / 下一场))
                    :aspect performance)
                :aspect state))
        :mod (s11m3 / 不仅)
        :aspect performance)
    :op3 (s11o / 作为-01
        :ARG1 (s11s / 设计
            :mod (s11m4 / 优胜)
            :possessor s11w)
        :ARG2 (s11k / 制服
            :mod (s11m5 / 工作)
            :possessor (s11p / organization
                :name (s11n / name :op1 "SPiN")))
        :mod (s11m6 / 并会)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12r / 须-01
        :ARG0 (s12d / 设计师
            :mod (s12m / 两队))
        :ARG1 (s12s / 设计-01
            :ARG0 s12d
            :ARG1 (s12l / 礼服
                :quant 2
                :unit (s12u / 款)
                :ARG1-of (s12y / 用作-01
                    :ARG2 (s12x / 宣传-01
                        :ARG1 (s12b / product
                            :name (s12n / name :op1 "「" :op2 "Surprise" :op3 "」")
                            :mod (s12m2 / 香水)
                            :possessor (s12p / individual-person
                                :name (s12n2 / name :op1 "海蒂" :op2 "·" :op3 "克隆")))
                        :aspect performance)
                    :aspect state))
            :affectee s12p
            :aspect performance)
        :aspect state)
    :op2 (s12r2 / 须-01
        :ARG0 (s12d2 / 设计师
            :mod (s12m3 / 每队))
        :ARG1 (s12s2 / 设计-01
            :ARG0 s12d2
            :ARG1 (s12e / and
                :op1 (s12l2 / 礼服
                    :quant 4
                    :unit (s12u2 / 款)
                    :ARG1-of (s12y2 / 用作-01
                        :ARG2 (s12z / 拍摄-01
                            :ARG1 (s12t / 电视广告)
                            :aspect performance)
                        :aspect state))
                :op2 (s12l3 / 礼服
                    :quant 2
                    :unit (s12u3 / 款)
                    :ARG1-of (s12y3 / 用作-01
                        :ARG2 (s12c / 出席-01
                            :ARG1 (s12f / 发布会
                                :mod s12m2)
                            :aspect performance)
                        :aspect state)))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13d / 设计师
            :mod (s13m / 每队))
        :ARG2 (s13b / and
            :op1 (s13y / 预算
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13r / monetary-quantity
                        :quant 1200
                        :unit (s13u / 美元))
                    :aspect state))
            :op2 (s13t / 时间
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13r2 / temporal-quantity
                        :quant 1
                        :unit (s13u2 / 天))
                    :aspect state)))
        :purpose (s13c / 完成-01
            :ARG0 s13d
            :ARG1 (s13z / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13w / 设计师
            :quant 2
            :unit (s13u3 / 位)
            :mod (s13m2 / 优胜))
        :ARG1 (s13q / 权
            :mod (s13x / 豁免-01
                :ARG1 (s13e / 淘汰-01
                    :place (s13f / 挑战
                        :mod (s13m3 / 下一场))
                    :aspect performance)
                :aspect state))
        :mod (s13m4 / 不仅)
        :aspect performance)
    :op3 (s13o / 穿-01
        :ARG0 (s13p / individual-person
            :name (s13n / name :op1 "海迪"))
        :ARG1 (s13s / 设计
            :quant 2
            :unit (s13u4 / 款)
            :mod (s13m5 / 优胜))
        :purpose (s13k / and
            :op1 (s13l / 拍摄-01
                :ARG0 s13p
                :ARG1 (s13v / 电视广告)
                :aspect performance)
            :op2 (s13l2 / 出席-01
                :ARG0 s13p
                :ARG1 (s13fa / 发布会
                    :mod (s13m6 / 香水))
                :aspect performance))
        :mod (s13m7 / 并)
        :manner (s13m8 / 分别)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 须-01
    :ARG0 (s14d / 设计师
        :mod (s14m / 每队))
    :ARG1 (s14s / 设计-01
        :ARG0 s14d
        :ARG1 (s14x / 系列
            :quant 1
            :unit (s14u / 个)
            :ARG0-of (s14b / 包含-01
                :ARG1 (s14e / 设计
                    :quant 6
                    :unit (s14u2 / 款))
                :aspect state))
        :manner (s14z / 作为-01
            :ARG1 (s14c / 素材
                :mod (s14a2 / and
                    :op1 (s14h / 花)
                    :op2 (s14w / 五金)))
            :ARG2 (s14t / 材料
                :mod (s14g / 挑战
                    :mod (s14m2 / 本次)))
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师
            :mod (s15m / 每队))
        :ARG2 (s15b / and
            :op1 (s15y / 预算
                :ARG1-of (s15i / identity-91
                    :ARG2 (s15r / monetary-quantity
                        :quant 2500
                        :unit (s15u / 美元))
                    :aspect state))
            :op2 (s15t / 时间
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15r2 / temporal-quantity
                        :quant 2
                        :unit (s15u2 / 天))
                    :aspect state)))
        :purpose (s15c / 完成-01
            :ARG0 s15d
            :ARG1 (s15z / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15w / 优胜者)
        :ARG1 (s15q / 权
            :mod (s15x / 豁免-01
                :ARG1 (s15e / 淘汰-01
                    :place (s15f / 挑战
                        :mod (s15m2 / 下一场))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16s / 选择-01
        :ARG0 (s16d / 设计师
            :possessor (s16t / organization
                :name (s16n / name :op1 "梦之队")))
        :ARG1 (s16j / 加入-01
            :ARG0 (s16y / 队员
                :quant 2
                :unit (s16u / 名)
                :part-of (s16b / organization
                    :name (s16n2 / name :op1 "保持真我队")))
            :ARG1 s16t
            :aspect performance)
        :reason (s16r / 不均-00
            :ARG0 (s16h / 人数
                :possessor (s16v / 队
                    :quant 2))
            :aspect state)
        :place (s16c / 挑战
            :mod (s16m / 本次))
        :aspect performance)
    :op2 (s16x / 选择-01
        :ARG0 s16t
        :ARG1 (s16e / and
            :op1 (s16p / individual-person
                :name (s16n3 / name :op1 "Layana"))
            :op2 (s16p2 / individual-person
                :name (s16n4 / name :op1 "Stanley")))
        :mod (s16m2 / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17s / 选择-01
        :ARG0 (s17t / organization
            :name (s17n / name :op1 "保持真我队"))
        :ARG1 (s17j / 加入-01
            :ARG0 (s17y / 队员
                :quant 1
                :unit (s17u / 名)
                :part-of (s17b / organization
                    :name (s17n2 / name :op1 "梦之队")))
            :ARG1 s17t
            :aspect performance)
        :mod (s17m / 同样)
        :aspect performance)
    :op2 (s17x / 选择-01
        :ARG0 (s17h / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s17p / individual-person
            :name (s17n3 / name :op1 "Michelle"))
        :mod (s17m2 / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 须-01
    :ARG0 (s18d / 设计师
        :mod (s18m / 每队)
        :mod (s18m2 / 十强)
        :ARG1-of (s18r / 剩下-01
            :aspect state))
    :ARG1 (s18s / 设计-01
        :ARG0 s18d
        :ARG1 (s18l / 礼裙
            :quant 1
            :unit (s18u / 款)
            :mod (s18w / 晚会
                :mod (s18m3 / 毕业)))
        :manner (s18z / 作为-01
            :ARG1 (s18j / 胶带)
            :ARG2 (s18t / 材料
                :mod (s18g / 挑战
                    :mod (s18m4 / 本次)))
            :aspect performance)
        :aspect performance)
    :temporal (s18h / 后
        :op1 (s18c / 选择-01
            :ARG0 s18d
            :ARG1 (s18p / 拍档
                :possessor s18d)
            :mod (s18m5 / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师)
        :ARG2 (s19t / 时间
            :ARG0-of (s19b / 不足-01
                :ARG1 (s19r / temporal-quantity
                    :quant 1
                    :unit (s19u / 天))
                :aspect state))
        :place (s19g / 挑战
            :mod (s19m / 本次))
        :purpose (s19c / 完成-01
            :ARG0 s19d
            :ARG1 (s19z / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s19f / 前往-01
        :ARG0 s19d
        :ARG1 (s19w / 晚会
            :mod (s19m2 / 毕业)
            :place (s19x / 学校
                :mod (s19m3 / 某)))
        :purpose (s19s / 展示-01
            :ARG0 s19d
            :ARG1 (s19e / 设计
                :possessor s19d)
            :recipient (s19k / 高中生)
            :aspect performance)
        :temporal (s19y / 晚上)
        :mod (s19m4 / 更)
        :aspect performance)
    :op3 (s19v / 投选-00
        :ARG0 s19k
        :ARG1 (s19q / 设计
            :mod (s19m5 / 心爱)
            :possessor s19k)
        :manner (s19o / 方式
            :ARG1-of (s19i / identity-91
                :ARG2 (s19p / 投票-01
                    :aspect performance)
                :aspect state))
        :mod (s19m6 / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20w / 优胜者
        :possessor (s20g / 挑战
            :mod (s20m / 本次)))
    :ARG1 (s20q / 权
        :mod (s20x / 豁免-01
            :ARG1 (s20e / 淘汰-01
                :place (s20f / 挑战
                    :quant 1
                    :unit (s20u / 个)
                    :mod (s20m2 / 下一场)
                    :mod (s20m3 / 最后)
                    :temporal (s20b / 本季))
                :aspect performance)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21r / 须-01
        :ARG0 (s21d / 设计师)
        :ARG1 (s21t / rate-entity-91
            :ARG1 (s21p / 人
                :quant 2)
            :ARG2 (s21q / 队
                :quant 1))
        :aspect state)
    :op2 (s21r2 / 须-01
        :ARG0 (s21d2 / 设计师
            :mod (s21m / 每队))
        :ARG1 (s21c / consecutive
            :op1 (s21s / 设计-01
                :ARG0 s21d2
                :ARG1 (s21b / 布料
                    :mod (s21m2 / 花纹))
                :instrument (s21f / 软件
                    :mod (s21z / 设计-01
                        :ARG1 (s21b2 / 布料)
                        :aspect process)
                    :ARG1-of (s21v / 提供-01
                        :ARG0 (s21h / company
                            :name (s21n / name :op1 "惠普公司"))
                        :aspect performance))
                :manner (s21w / 为-02
                    :ARG0 (s21g / museum
                        :name (s21n2 / name :op1 "所罗门·R·古根汉美术馆"))
                    :ARG1 (s21l / 灵感)
                    :aspect state)
                :aspect performance)
            :op2 (s21y / 运用-01
                :ARG0 s21d2
                :ARG1 (s21b3 / 布料
                    :possessor s21d2)
                :purpose (s21x / 设计-01
                    :ARG0 s21d2
                    :ARG1 (s21e / and
                        :op1 (s21sh / 时装
                            :quant 1
                            :unit (s21u / 款)
                            :mod (s21m3 / 前卫派))
                        :op2 (s21ch / 成衣
                            :quant 1
                            :unit (s21u2 / 款)))
                    :aspect performance)
                :mod (s21m4 / 并)
                :aspect performance))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / have-91
    :ARG1 (s22d / 设计师
        :mod (s22m / 每队))
    :ARG2 (s22b / and
        :op1 (s22y / 预算
            :ARG1-of (s22i / identity-91
                :ARG2 (s22r / monetary-quantity
                    :quant 200
                    :unit (s22u / 美元))
                :aspect state)
            :purpose (s22p / 购买-01
                :ARG0 s22d
                :ARG1 (s22c / 布料
                    :mod (s22m2 / 其他))
                :aspect performance))
        :op2 (s22t / 时间
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22r2 / temporal-quantity
                    :quant 2
                    :unit (s22u2 / 天))
                :aspect state)))
    :purpose (s22w / 完成-01
        :ARG0 s22d
        :ARG1 (s22z / 作品)
        :aspect performance)
    :mod (s22m3 / 并会)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23w / 优胜者)
    :ARG1 (s23b / and
        :op1 (s23c / 计算机
            :quant 1
            :unit (s23u / 部)
            :mod (s23m / 笔记本))
        :op2 (s23r / monetary-quantity
            :quant 10000
            :unit (s23u2 / 美元)
            :ARG1-of (s23t / 提供-01
                :ARG0 (s23h / company
                    :name (s23n / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / but-91
        :ARG1 (s24g / 告知-01
            :ARG1 (s24d / 设计师
                :mod (s24m / 五强)
                :ARG1-of (s24r / 剩下-01
                    :aspect state))
            :ARG2 (s24p / 进行-04
                :ARG0 (s24c / 挑战
                    :quant (s24q / 所有))
                :manner (s24f / 形式
                    :ARG1-of (s24i / identity-91
                        :ARG2 (s24x / 队制)
                        :aspect state))
                :temporal (s24y / 起
                    :op1 (s24c2 / 挑战
                        :mod (s24m2 / 本次)))
                :polarity -
                :aspect performance)
            :aspect performance)
        :ARG2 (s24h / 协助-02
            :ARG0 (s24z / 助手
                :mod (s24m3 / 缝纫))
            :ARG1 s24d
            :ARG2 (s24w / 完成-01
                :ARG0 s24d
                :ARG1 (s24k / 作品)
                :aspect performance)
            :place (s24c3 / 挑战
                :mod (s24m4 / 其后))
            :reason (s24i2 / identity-91
                :ARG1 (s24b2 / 本季)
                :ARG2 (s24t / 赛季
                    :mod (s24m5 / 团体))
                :aspect state)
            :aspect state))
    :op2 (s24i3 / identity-91
        :ARG1 s24z
        :ARG2 (s24e / 设计师
            :ARG1-of (s24v / 淘汰-01
                :temporal (s24e2 / 早前)
                :aspect performance))
        :mod (s24m6 / 却)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25r / 须-01
        :ARG0 (s25d / 设计师
            :mod (s25m / 本次 :ARG1-of (s25g / 挑战-00)))
        :ARG1 (s25s / 设计-01
            :ARG0 s25d
            :ARG1 (s25z / 时装
                :quant 1
                :unit (s25u / 套)
                :mod (s25f / 封面
                    :mod (s25m2 / 杂志)))
            :affectee (s25p / magazine
                :name (s25n / name :op1 "美丽佳人"))
            :aspect performance)
        :aspect state)
    :op2 (s25h / have-91
        :ARG1 (s25d2 / 设计师
            :mod (s25m3 / 每位))
        :ARG2 (s25b / and
            :op1 (s25y / 预算
                :ARG1-of (s25i / identity-91
                    :ARG2 (s25q / monetary-quantity
                        :quant 250
                        :unit (s25u2 / 美元))
                    :aspect state))
            :op2 (s25t / 时间
                :ARG1-of (s25i2 / identity-91
                    :ARG2 (s25q2 / temporal-quantity
                        :quant 1
                        :unit (s25u3 / 天))
                    :aspect state)))
        :purpose (s25c / 完成-01
            :ARG0 s25d2
            :ARG1 (s25w / 作品)
            :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26w / 穿-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26s / 设计
            :mod (s26m / 优胜))
        :aspect performance)
    :op2 (s26k / 刊登-01
        :ARG1 (s26f / 封面
            :part-of (s26g / magazine
                :name (s26n2 / name :op1 "美丽佳人")
                :mod (s26m2 / 美国版)
                :mod (s26h / 号
                    :temporal (s26t / date-entity :year 2013 :month 5))))
        :ARG2 s26s
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 须-01
    :ARG0 (s27d / 设计师)
    :ARG1 (s27f / 前往-01
        :ARG0 s27d
        :companion (s27z / 助手
            :mod (s27m / 缝纫)
            :possessor s27d)
        :ARG1 (s27c / 时尚之都
            :place (s27e / continent
                :name (s27n / name :op1 "欧洲"))
            :ARG1-of (s27i / identity-91
                :ARG2 (s27b / and
                    :op1 (s27c1 / city
                        :name (s27n1 / name :op1 "伦敦"))
                    :op2 (s27c2 / city
                        :name (s27n2 / name :op1 "巴黎"))
                    :op3 (s27c3 / city
                        :name (s27n3 / name :op1 "柏林"))
                    :op4 (s27c4 / city
                        :name (s27n4 / name :op1 "巴塞罗那")))
                :aspect state))
        :purpose (s27q / 汲取-01
            :ARG0 s27d
            :ARG1 (s27l / 灵感)
            :purpose (s27s / 设计-01
                :ARG0 s27d
                :ARG1 (s27t / 时装
                    :quant 1
                    :unit (s27u / 款)
                    :mod (s27m2 / 高级)
                    :mod (s27m3 / 定制))
                :aspect performance)
            :aspect performance)
        :manner (s27m4 / 分别)
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28y / 运用-01
        :ARG0 (s28p / individual-person
            :name (s28n / name :op1 "Michelle")
            :ARG1-of (s28v / 淘汰-01
                :mod (s28m / 险)
                :temporal (s28c / 挑战
                    :mod (s28m2 / 上场))
                :aspect performance))
        :ARG1 (s28j / 机会
            :ord (s28o / ordinal-entity :value 2 :unit (s28u / 次))
            :ARG1-of (s28g / 给予-01
                :ARG0 (s28r / 评审
                    :refer-number plural)
                :ARG2 s28p
                :aspect performance)
            :ARG1-of (s28i / identity-91
                :ARG2 (s28z / 生死战)
                :aspect state))
        :temporal (s28t / 挑战
            :mod (s28m3 / 本次))
        :mod (s28m4 / 同样)
        :aspect performance)
    :op2 (s28x / 须-01
        :ARG0 s28p
        :ARG1 (s28l / 留-01
            :ARG0 s28p
            :ARG1 (s28c2 / city
                :name (s28n2 / name :op1 "纽约"))
            :purpose (s28f / 找寻-01
                :ARG0 s28p
                :ARG1 (s28k / 灵感)
                :aspect performance)
            :aspect performance)
        :mod (s28m5 / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / have-91
    :ARG1 (s29d / 设计师
        :mod (s29m / 每位))
    :ARG2 (s29b / and
        :op1 (s29y / 预算
            :ARG1-of (s29i / identity-91
                :ARG2 (s29r / monetary-quantity
                    :quant 1000
                    :unit (s29u / 美元))
                :aspect state))
        :op2 (s29t / 时间
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29r2 / temporal-quantity
                    :quant 2
                    :unit (s29u2 / 天))
                :aspect state)))
    :purpose (s29c / 完成-01
        :ARG0 s29d
        :ARG1 (s29z / 作品)
        :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / identity-91
        :ARG1 (s30g / 挑战
            :mod (s30m / 本次))
        :ARG2 (s30h / 挑战
            :quant 1
            :unit (s30u / 场)
            :mod (s30m2 / 最后)
            :temporal (s30b / 本季))
        :mod (s30m3 / 同样)
        :aspect state)
    :op2 (s30s / 选出-01
        :ARG0 (s30r / 评审
            :refer-number plural)
        :ARG1 (s30d / 设计师
            :ARG0-of (s30j / 晋身-00
                :ARG1 (s30w / 时装周)
                :aspect performance))
        :place s30g
        :mod (s30m4 / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31r / 须-01
        :ARG0 (s31d / 设计师
            :mod (s31m / 四强)
            :ARG1-of (s31s / 剩下-01
                :aspect state))
        :ARG1 (s31y / 运用-01
            :ARG0 s31d
            :ARG1 (s31b / 预算
                :ARG1-of (s31i / identity-91
                    :ARG2 (s31q / monetary-quantity
                        :quant 10000
                        :unit (s31u / 美元))
                    :aspect state))
            :purpose (s31z / 设计-01
                :ARG0 s31d
                :ARG1 (s31x / 系列
                    :quant 1
                    :unit (s31u2 / 个)
                    :mod (s31c / 秋装)
                    :ARG0-of (s31v / 包含-01
                        :ARG1 (s31e / 设计
                            :quant 12
                            :unit (s31u3 / 款))
                        :aspect state))
                :aspect performance)
            :temporal (s31n / 内
                :op1 (s31t / temporal-quantity
                    :quant 4
                    :unit (s31u4 / 个月)))
            :aspect performance)
        :aspect state)
    :op2 (s31f / and
        :op1 (s31g / 拜访-01
            :ARG0 (s31p / individual-person
                :name (s31n2 / name :op1 "提姆·冈恩"))
            :ARG1 s31d
            :manner (s31m2 / 亲自)
            :aspect performance)
        :op2 (s31h / 指导-02
            :ARG0 s31p
            :ARG1 s31d
            :aspect performance)
        :temporal (s31w / 期间
            :op1 (s31k / 工作-01
                :aspect activity))
        :mod (s31m3 / 并))
    :op3 (s31j / 协助-02
        :ARG0 (s31l / 助手
            :mod (s31m4 / 缝纫))
        :ARG1 (s31d2 / 设计师)
        :ARG2 (s31o / 完成-01
            :ARG0 s31d2
            :ARG1 (s31sh / 设计)
            :aspect performance)
        :temporal (s31h2 / 后
            :op1 (s31t2 / 回到-01
                :ARG0 s31d2
                :ARG1 (s31c2 / city
                    :name (s31n3 / name :op1 "纽约"))
                :aspect performance))
        :mod (s31m5 / 并)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / but-91
    :ARG1 (s32b / and
        :op1 (s32r / 须-01
            :ARG0 (s32d / 设计师
                :mod (s32m / 四强))
            :ARG1 (s32s / 展示-01
                :ARG0 s32d
                :ARG1 (s32e / 设计
                    :quant 3
                    :unit (s32u / 款)
                    :part-of (s32x / 系列
                        :possessor s32d))
                :recipient (s32p / 评审
                    :refer-number plural)
                :aspect performance)
            :temporal (s32h / 后
                :op1 (s32t / 回到-01
                    :ARG0 s32d
                    :ARG1 (s32c / city
                        :name (s32n / name :op1 "纽约"))
                    :aspect performance))
            :reason (s32j / 晋身-00
                :ARG0 (s32q / 人
                    :quant 3)
                :ARG1 (s32w / 时装周)
                :mod (s32m2 / 只)
                :aspect performance)
            :aspect state)
        :op2 (s32o / 选出-01
            :ARG0 s32p
            :ARG1 (s32d2 / 设计师
                :ARG0-of (s32j2 / 晋身-00
                    :ARG1 s32w
                    :aspect performance))
            :mod (s32m3 / 并)
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33a / 须-01
    :ARG0 (s33d / 设计师
        :mod (s33m / 三强))
    :ARG1 (s33c / consecutive
        :op1 (s33y / 运用-01
            :ARG0 s33d
            :ARG1 (s33t / 时间
                :ARG1-of (s33s / 剩下-01
                    :aspect state))
            :purpose (s33j / 继续-01
                :ARG0 s33d
                :ARG1 (s33w / 完成-01
                    :ARG0 s33d
                    :ARG1 (s33g / 工作
                        :mod (s33m2 / 准备)
                        :topic (s33x / 系列
                            :mod (s33sh / 时装周)
                            :mod (s33m3 / 最后)))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s33f / 试衣-00
            :ARG0 s33d
            :affectee (s33p / 模特儿)
            :aspect performance)
        :op3 (s33h / 讨论-01
            :ARG0 s33d
            :companion (s33q / 造型师)
            :ARG1 (s33e / 设计
                :topic (s33b / and
                    :op1 (s33k / 发型)
                    :op2 (s33l / 化妆)))
            :aspect performance)
        :op4 (s33z / 展示-01
            :ARG0 s33d
            :ARG1 (s33v / 系列
                :mod (s33o / 时装)
                :possessor s33d)
            :place s33sh
            :temporal (s33u / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / 选出-01
    :ARG0 (s34r / 评审
        :refer-number plural)
    :ARG1 (s34g / 冠军
        :temporal (s34b / 本季))
    :medium (s34d / 点出-01
        :ARG0 s34r
        :ARG1 (s34y / 优缺点
            :part-of (s34x / 系列
                :possessor (s34i / implicit-argument)))
        :aspect performance)
    :temporal (s34t / 最后)
    :mod (s34m / 并)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91
        :ARG1 (s35b / 本集)
        :ARG2 (s35h / 回顾-01
            :ARG1 (s35s / 季
                :ord (s35o / ordinal-entity :value 11))
            :aspect performance)
        :aspect state)
    :op2 (s35r / 回顾-01
        :ARG0 (s35d / 设计师
            :quant (s35q / 所有)
            :part-of s35s)
        :companion (s35e / 编辑
            :mod (s35m / 高级)
            :mod (s35m2 / 时尚)
            :ARG3-of (s35v / have-org-role-91
                :ARG2 (s35g / magazine
                    :name (s35n / name :op1 "美丽佳人"))))
        :ARG1 (s35w / 往事
            :mod (s35c / 本季))
        :manner (s35z / 一同)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1t :contained s1p)
               (s1p :overlap s1i)
               (document-creation-time :before s2p)
               (s2p :overlap s2d)
               (s2p :overlap s2i)
               (document-creation-time :before s3i)
               (s3i :overlap s3d)
               (s3i :overlap s3q)
               (s3i :overlap s3i2)
               (document-creation-time :before s4a)
               (document-creation-time :before s5d)
               (s5d :overlap s5o)
               (document-creation-time :before s6a)
               (document-creation-time :before s7l)
               (s7l :before s7g)
               (s7g :before s7f)
               (document-creation-time :before s8a)
               (s8a :overlap s8s)
               (document-creation-time :before s9h)
               (s9h :overlap s9g)
               (document-creation-time :before s10r)
               (s10r :overlap s10t)
               (document-creation-time :before s11h)
               (s11h :overlap s11g)
               (s11h :overlap s11o)
               (document-creation-time :before s12r)
               (s12r :overlap s12r2)
               (document-creation-time :before s13h)
               (s13h :overlap s13g)
               (s13h :overlap s13o)
               (document-creation-time :before s14a)
               (document-creation-time :before s15h)
               (s15h :overlap s15g)
               (document-creation-time :before s16s)
               (s16s :before s16x)
               (document-creation-time :before s17s)
               (s17s :before s17x)
               (document-creation-time :before s18a)
               (s18a :after s18c)
               (document-creation-time :before s19h)
               (s19h :overlap s19f)
               (s19h :overlap s19v)
               (document-creation-time :before s20a)
               (document-creation-time :before s21r)
               (s21r :overlap s21r2)
               (document-creation-time :before s22a)
               (document-creation-time :before s23a)
               (document-creation-time :before s24b)
               (s24b :overlap s24i3)
               (document-creation-time :before s25r)
               (s25r :overlap s25h)
               (document-creation-time :before s26w)
               (s26w :overlap s26k)
               (document-creation-time :before s27a)
               (document-creation-time :before s28y)
               (s28y :overlap s28x)
               (document-creation-time :before s29a)
               (document-creation-time :before s30i)
               (s30i :overlap s30s)
               (document-creation-time :before s31r)
               (s31r :overlap s31f)
               (s31r :overlap s31j)
               (s31j :after s31t2)
               (document-creation-time :before s32r)
               (s32r :overlap s32o)
               (s32r :after s32t)
               (document-creation-time :before s33a)
               (document-creation-time :before s34a)
               (document-creation-time :before s35i)
               (s35i :overlap s35r))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2p)
            (author :full-affirmative s3i)
            (author :full-affirmative s3d)
            (author :full-affirmative s3q)
            (author :full-affirmative s3i2)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s5d)
            (author :neutral-affirmative s5o)
            (author :full-affirmative s5z)
            (author :full-affirmative s5l)
            (author :full-affirmative s6a)
            (author :full-affirmative s7l)
            (author :full-affirmative s7g)
            (author :full-affirmative s7f)
            (author :full-affirmative s8d)
            (s8d :full-affirmative s8a)
            (s8a :unspecified s8s)
            (author :neutral-affirmative s8r)
            (author :full-affirmative s9h)
            (author :full-affirmative s9g)
            (author :full-affirmative s10d)
            (s10d :full-affirmative s10r)
            (s10r :unspecified s10s)
            (author :full-affirmative s10t)
            (author :full-affirmative s11h)
            (author :full-affirmative s11g)
            (author :full-affirmative s11o)
            (author :full-affirmative s12d)
            (s12d :full-affirmative s12r)
            (s12r :unspecified s12s)
            (author :full-affirmative s12d2)
            (s12d2 :full-affirmative s12r2)
            (s12r2 :unspecified s12s2)
            (author :full-affirmative s13h)
            (author :full-affirmative s13g)
            (author :full-affirmative s13o)
            (author :full-affirmative s14d)
            (s14d :full-affirmative s14a)
            (s14a :unspecified s14s)
            (author :full-affirmative s15h)
            (author :full-affirmative s15g)
            (author :neutral-affirmative s16s)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16x)
            (author :neutral-affirmative s17s)
            (author :neutral-affirmative s17j)
            (author :full-affirmative s17x)
            (author :full-affirmative s18d)
            (s18d :full-affirmative s18a)
            (s18a :unspecified s18s)
            (author :full-affirmative s18c)
            (author :full-affirmative s19h)
            (author :full-affirmative s19f)
            (author :full-affirmative s19v)
            (author :full-affirmative s20a)
            (author :full-affirmative s21d)
            (s21d :full-affirmative s21r)
            (author :full-affirmative s21d2)
            (s21d2 :full-affirmative s21r2)
            (s21r2 :unspecified s21s)
            (s21r2 :unspecified s21y)
            (author :full-affirmative s22a)
            (author :full-affirmative s23a)
            (author :full-affirmative s24g)
            (author :full-negative s24p)
            (author :full-affirmative s24h)
            (author :full-affirmative s24i3)
            (author :full-affirmative s25d)
            (s25d :full-affirmative s25r)
            (s25r :unspecified s25s)
            (author :full-affirmative s25h)
            (author :full-affirmative s26w)
            (author :full-affirmative s26k)
            (author :full-affirmative s27d)
            (s27d :full-affirmative s27a)
            (s27a :unspecified s27f)
            (author :full-affirmative s28y)
            (author :full-affirmative s28p)
            (s28p :full-affirmative s28x)
            (s28x :unspecified s28l)
            (author :full-affirmative s29a)
            (author :full-affirmative s30i)
            (author :full-affirmative s30s)
            (author :neutral-affirmative s30j)
            (author :full-affirmative s31d)
            (s31d :full-affirmative s31r)
            (s31r :unspecified s31y)
            (author :full-affirmative s31g)
            (author :full-affirmative s31h)
            (author :full-affirmative s31j)
            (author :full-affirmative s32d)
            (s32d :full-affirmative s32r)
            (s32r :unspecified s32s)
            (author :full-affirmative s32o)
            (author :neutral-affirmative s32j2)
            (author :full-affirmative s33d)
            (s33d :full-affirmative s33a)
            (s33a :unspecified s33y)
            (author :full-affirmative s34a)
            (author :full-affirmative s35i)
            (author :full-affirmative s35r))
    :coref ((s1s :same-entity s2s)
            (s2s :same-entity s3b)
            (s3b :same-entity s4b)
            (s3e :same-entity s4d)
            (s4d :same-entity s7d)
            (s5s :same-entity s6d)
            (s7d :same-entity s8d)
            (s8d :same-entity s9d)
            (s9d :same-entity s10d)
            (s10d :same-entity s11d)
            (s11d :same-entity s12d)
            (s12p :same-entity s13p)
            (s12d :same-entity s13d)
            (s16t :same-entity s17b)
            (s16b :same-entity s17t)
            (s19d :same-entity s21d)
            (s28p :same-entity s17p)
            (s31p :same-entity s3t)
            (s33p :same-entity s30d)
            (s35s :same-entity s1s)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / identity-91
        :ARG1 (s1c / show
            :name (s1n / name :op1 "天桥" :op2 "骄子")
            :ord (s1o / ordinal-entity :value 11 :unit (s1u / 季)))
        :ARG2 (s1d / 节目
            :quant 1
            :unit (s1e / 个)
            :mod (s1f / 实境)
            :mod (s1g / 竞赛-01 :aspect state)
            :ARG0-of (s1h / 有关-01
                :ARG2 (s1i / 设计-01
                    :ARG1 (s1j / 时装)
                    :aspect process)
                :aspect state))
        :aspect state)
    :op2 (s1k / 首播-01
        :ARG0 (s1l / country :name (s1m / name :op1 "美国"))
        :ARG1 s1c
        :temporal (s1p / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 有别-01
        :ARG0 (s2c / 季 :mod (s2d / 本))
        :companion (s2e / 季 :mod (s2f / 以往) :quant (s2g / 各))
        :aspect state)
    :op2 (s2h / identity-91
        :ARG1 s2c
        :ARG2 (s2i / 赛季 :mod (s2j / 团体))
        :aspect state)
    :op3 (s2k / 进行-04
        :ARG0 (s2l / 挑战赛 :quant (s2m / 所有))
        :manner (s2n / 形式 :ARG1-of (s2o / identity-91 :ARG2 (s2p / 队制) :aspect state))
        :mod (s2q / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / 主持人 :possessor (s3d / 季 :mod (s3e / 本)))
        :ARG2 (s3f / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3g / identity-91 :ARG2 (s3h / 名模 :mod (s3i / 超级)) :aspect state))
        :mod (s3j / 同样)
        :aspect state)
    :op2 (s3k / 担任-01
        :ARG0 (s3l / person :refer-person 3rd :refer-number singular)
        :ARG1 (s3m / 评审 :mod (s3o / 常座))
        :companion (s3p / 总监
            :mod (s3q / 时尚)
            :mod (s3r / 专栏)
            :ARG3-of (s3s / have-org-role-91
                :ARG2 (s3t / magazine :name (s3u / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
        :aspect state)
    :op3 (s3v / 取代-01
        :ARG1 (s3w / individual-person :name (s3x / name :op1 "迈可·寇斯"))
        :ARG2 (s3y / 设计师)
        :place (s3z / 位置 :part (s3a2 / 评审 :mod (s3a3 / 常座)))
        :temporal (s3a4 / 起 :op1 s3d)
        :aspect performance)
    :op4 (s3a5 / identity-91
        :ARG1 (s3a6 / individual-person :name (s3a7 / name :op1 "提姆·冈恩"))
        :ARG2 (s3a8 / 顾问 :mod (s3a9 / 指导) :possessor s3y)
        :mod (s3b1 / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 争取-01
    :ARG0 (s4b / 设计师 :quant 16 :unit (s4c / 位))
    :ARG1 (s4d / 头衔 :possessor (s4e / 冠军))
    :temporal (s4f / 季 :mod (s4g / 本))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 得到-01
    :ARG0 (s5b / 设计师 :mod (s5c / 冠军))
    :ARG1 (s5d / and
        :op1 (s5e / 专访-01
            :ARG0 (s5f / magazine :name (s5g / name :op1 "美丽佳人"))
            :ARG1 s5b
            :mod (s5h / 特别)
            :place (s5i / 内页)
            :aspect performance)
        :op2 (s5j / vehicle
            :name (s5k / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
            :quant 1
            :unit (s5l / 辆)
            :mod (s5m / 型 :temporal (s5n / date-entity :year 2013)))
        :op3 (s5o / and
            :op1 (s5p / 科技)
            :op2 (s5q / 设备)
            :ARG1-of (s5r / 提供-01
                :ARG0 (s5s / company :name (s5t / name :op1 "惠普公司"))
                :aspect performance)
            :ARG1-of (s5u / have-value-91
                :ARG2 (s5v / monetary-quantity :quant 50000 :unit (s5w / 美元))))
        :op4 (s5x / 创业金
            :ARG1-of (s5y / 提供-01
                :ARG0 (s5z / company :name (s5a2 / name :op1 "欧莱雅"))
                :aspect performance)
            :ARG1-of (s5b2 / have-value-91
                :ARG2 (s5c2 / monetary-quantity :quant 100000 :unit (s5d2 / 美元))))
        :op5 (s5e2 / 获得-01
            :ARG0 s5b
            :ARG1 (s5f2 / 机会
                :ARG1-of (s5g2 / identity-91
                    :ARG2 (s5h2 / 销售-01
                        :ARG0 s5b
                        :ARG1 (s5i2 / 成衣 :ARG1-of (s5j2 / 设计-01 :ARG0 s5b :aspect performance))
                        :place (s5k2 / company :name (s5l2 / name :op1 "罗德与泰勒"))
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6b / 模特儿
        :ARG0-of (s6c / 胜出-00
            :companion (s6d / 设计师 :mod (s6e / 冠军))
            :aspect performance))
    :ARG1 (s6f / and
        :op1 (s6g / 机会
            :ARG1-of (s6h / identity-91
                :ARG2 (s6i / 刊登-01
                    :ARG1 (s6j / magazine :name (s6k / name :op1 "美丽佳人"))
                    :aspect performance)
                :aspect state))
        :op2 (s6l / monetary-quantity
            :quant 25000
            :unit (s6m / 美元)
            :ARG1-of (s6n / 提供-01
                :ARG0 (s6o / company :name (s6p / name :op1 "欧莱雅"))
                :aspect performance)))
    :mod (s6q / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7b / 来到-01
        :ARG0 (s7c / 设计师 :quant 16 :unit (s7d / 位))
        :ARG1 (s7e / city :name (s7f / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG1 s7c
        :ARG2 (s7h / identity-91
            :ARG1 (s7i / 季 :mod (s7j / 本))
            :ARG2 (s7k / 赛季 :mod (s7l / 团体))
            :aspect state)
        :aspect performance)
    :op3 (s7m / 分为-01
        :ARG0 (s7n / 节目组)
        :ARG1 s7c
        :ARG2 (s7o / 队 :quant 2)
        :temporal (s7p / 事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 须-01
    :ARG0 (s8b / 设计师 :mod (s8c / 每位))
    :ARG1 (s8d / 设计-01
        :ARG0 s8b
        :ARG1 (s8e / 时装
            :quant 1
            :unit (s8f / 款)
            :ARG0-of (s8g / 代表-01
                :ARG1 (s8h / 风格 :mod (s8i / 设计) :possessor s8b)
                :aspect state))
        :manner (s8j / 为-02
            :ARG0 (s8k / city :name (s8l / name :op1 "纽约"))
            :ARG1 (s8m / 灵感)
            :aspect state)
        :aspect performance)
    :place (s8n / 挑战 :mod (s8o / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / have-91
        :ARG1 (s9c / 设计师 :mod (s9d / 每队))
        :ARG2 (s9e / and
            :op1 (s9f / 预算 :ARG1-of (s9g / identity-91 :ARG2 (s9h / monetary-quantity :quant 1000 :unit (s9i / 美元)) :aspect state))
            :op2 (s9j / 时间 :ARG1-of (s9k / identity-91 :ARG2 (s9l / temporal-quantity :quant 1 :unit (s9m / 天)) :aspect state)))
        :purpose (s9n / 完成-01 :ARG0 s9c :ARG1 (s9o / 作品) :aspect performance)
        :aspect state)
    :op2 (s9p / 获得-01
        :ARG0 (s9q / 优胜者)
        :ARG1 (s9r / 权 :mod (s9s / 豁免-01 :ARG1 (s9t / 淘汰-01 :place (s9u / 挑战 :mod (s9v / 下一场)) :aspect performance) :aspect state))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 须-01
        :ARG0 (s10c / 设计师 :mod (s10d / 每队))
        :ARG1 (s10e / 设计-01
            :ARG0 s10c
            :ARG1 (s10f / 制服 :quant 5 :unit (s10g / 款) :mod (s10h / 工作))
            :affectee (s10i / 俱乐部
                :mod (s10j / 乒乓)
                :mod (s10k / 社交)
                :ARG1-of (s10l / 创办-01
                    :ARG0 (s10m / individual-person
                        :name (s10n / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10o / identity-91 :ARG2 (s10p / 演员 :mod (s10q / 知名)) :aspect state))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10r / 包含-01
        :ARG0 s10f
        :ARG1 (s10s / and
            :op1 (s10t / 服 :mod (s10u / 男) :mod (s10v / 女) :mod (s10w / 侍应))
            :op2 (s10x / 服 :mod (s10y / 球童)))
        :aspect state)
    :op3 (s10z / 采用-01
        :ARG0 (s10a2 / 挑战 :mod (s10b2 / 本次))
        :ARG1 (s10c2 / and
            :op1 (s10d2 / 模特儿 :mod (s10e2 / 女) :quant 3 :unit (s10f2 / 名))
            :op2 (s10g2 / 模特儿 :mod (s10h2 / 男) :quant 2 :unit (s10i2 / 名)))
        :mod (s10j2 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / have-91
        :ARG1 (s11c / 设计师 :mod (s11d / 每队))
        :ARG2 (s11e / and
            :op1 (s11f / 预算 :ARG1-of (s11g / identity-91 :ARG2 (s11h / monetary-quantity :quant 500 :unit (s11i / 美元)) :aspect state))
            :op2 (s11j / 时间 :ARG1-of (s11k / identity-91 :ARG2 (s11l / temporal-quantity :quant 1 :unit (s11m / 天)) :aspect state)))
        :purpose (s11n / 完成-01 :ARG0 s11c :ARG1 (s11o / 作品) :aspect performance)
        :aspect state)
    :op2 (s11p / 获得-01
        :ARG0 (s11q / 优胜者)
        :ARG1 (s11r / 权 :mod (s11s / 豁免-01 :ARG1 (s11t / 淘汰-01 :place (s11u / 挑战 :mod (s11v / 下一场)) :aspect performance) :aspect state))
        :mod (s11w / 不仅)
        :aspect performance)
    :op3 (s11x / 作为-01
        :ARG1 (s11y / 设计 :mod (s11z / 优胜) :possessor s11q)
        :ARG2 (s11a2 / 制服
            :mod (s11b2 / 工作)
            :possessor (s11c2 / organization :name (s11d2 / name :op1 "SPiN")))
        :mod (s11e2 / 并)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 须-01
        :ARG0 (s12c / 设计师 :mod (s12d / 队 :quant 2))
        :ARG1 (s12e / 设计-01
            :ARG0 s12c
            :ARG1 (s12f / 礼服
                :quant 2
                :unit (s12g / 款)
                :ARG1-of (s12h / 用作-01
                    :ARG2 (s12i / 宣传-01
                        :ARG1 (s12j / product
                            :name (s12k / name :op1 "Surprise")
                            :mod (s12l / 香水品牌))
                        :aspect performance)))
            :affectee (s12m / individual-person :name (s12n / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
            :aspect performance)
        :aspect state)
    :op2 (s12o / 须-01
        :ARG0 (s12p / 设计师 :mod (s12q / 每队))
        :ARG1 (s12r / 设计-01
            :ARG0 s12p
            :ARG1 (s12s / and
                :op1 (s12t / 礼服
                    :quant 4
                    :unit (s12u / 款)
                    :ARG1-of (s12v / 用作-01 :ARG2 (s12w / 拍摄-01 :ARG1 (s12x / 电视广告) :aspect performance)))
                :op2 (s12y / 礼服
                    :quant 2
                    :unit (s12z / 款)
                    :ARG1-of (s12a2 / 用作-01 :ARG2 (s12b2 / 出席-01 :ARG1 (s12c2 / 发布会 :mod (s12d2 / 香水)) :aspect performance))))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / have-91
        :ARG1 (s13c / 设计师 :mod (s13d / 每队))
        :ARG2 (s13e / and
            :op1 (s13f / 预算 :ARG1-of (s13g / identity-91 :ARG2 (s13h / monetary-quantity :quant 1200 :unit (s13i / 美元)) :aspect state))
            :op2 (s13j / 时间 :ARG1-of (s13k / identity-91 :ARG2 (s13l / temporal-quantity :quant 1 :unit (s13m / 天)) :aspect state)))
        :purpose (s13n / 完成-01 :ARG0 s13c :ARG1 (s13o / 作品) :aspect performance)
        :aspect state)
    :op2 (s13p / 获得-01
        :ARG0 (s13q / 设计师 :quant 2 :unit (s13r / 位) :mod (s13s / 优胜))
        :ARG1 (s13t / 权 :mod (s13u / 豁免-01 :ARG1 (s13v / 淘汰-01 :place (s13w / 挑战 :mod (s13x / 下一场)) :aspect performance) :aspect state))
        :mod (s13y / 不仅)
        :aspect performance)
    :op3 (s13z / 穿-01
        :ARG0 (s13a2 / individual-person :name (s13b2 / name :op1 "海迪"))
        :ARG1 (s13c2 / 设计 :quant 2 :unit (s13d2 / 款) :mod (s13e2 / 优胜))
        :purpose (s13f2 / and
            :op1 (s13g2 / 拍摄-01 :ARG0 s13a2 :ARG1 (s13h2 / 电视广告) :aspect performance)
            :op2 (s13i2 / 出席-01 :ARG0 s13a2 :ARG1 (s13j2 / 发布会 :mod (s13k2 / 香水)) :aspect performance))
        :mod (s13l2 / 并)
        :mod (s13m2 / 分别)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 须-01
    :ARG0 (s14b / 设计师 :mod (s14c / 每队))
    :ARG1 (s14d / 设计-01
        :ARG0 s14b
        :ARG1 (s14e / 系列
            :quant 1
            :unit (s14f / 个)
            :ARG0-of (s14g / 包含-01 :ARG1 (s14h / 设计 :quant 6 :unit (s14i / 款)) :aspect state))
        :manner (s14j / 作为-01
            :ARG0 s14b
            :ARG1 (s14k / and :op1 (s14l / 花) :op2 (s14m / 素材 :mod (s14n / 五金)))
            :ARG2 (s14o / 材料 :possessor (s14p / 挑战 :mod (s14q / 本次)))
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / have-91
        :ARG1 (s15c / 设计师 :mod (s15d / 每队))
        :ARG2 (s15e / and
            :op1 (s15f / 预算 :ARG1-of (s15g / identity-91 :ARG2 (s15h / monetary-quantity :quant 2500 :unit (s15i / 美元)) :aspect state))
            :op2 (s15j / 时间 :ARG1-of (s15k / identity-91 :ARG2 (s15l / temporal-quantity :quant 2 :unit (s15m / 天)) :aspect state)))
        :purpose (s15n / 完成-01 :ARG0 s15c :ARG1 (s15o / 作品) :aspect performance)
        :aspect state)
    :op2 (s15p / 获得-01
        :ARG0 (s15q / 优胜者)
        :ARG1 (s15r / 权 :mod (s15s / 豁免-01 :ARG1 (s15t / 淘汰-01 :place (s15u / 挑战 :mod (s15v / 下一场)) :aspect performance) :aspect state))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 选择-01
        :ARG0 (s16c / 设计师 :part-of (s16d / social-group :name (s16e / name :op1 "梦之队")))
        :ARG1 (s16f / 加入-01
            :ARG0 (s16g / 队员 :quant 2 :unit (s16h / 名) :part-of (s16i / social-group :name (s16j / name :op1 "保持真我队")))
            :ARG1 s16d
            :aspect performance)
        :ARG1-of (s16k / have-reason-91
            :ARG2 (s16l / 不均-01 :ARG0 (s16m / 人数 :possessor (s16n / 队 :quant 2)) :aspect state))
        :place (s16o / 挑战 :mod (s16p / 本次))
        :aspect performance)
    :op2 (s16q / 选择-01
        :ARG0 s16d
        :ARG1 (s16r / and
            :op1 (s16s / individual-person :name (s16t / name :op1 "Layana"))
            :op2 (s16u / individual-person :name (s16v / name :op1 "Stanley")))
        :mod (s16w / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 选择-01
        :ARG0 (s17c / social-group :name (s17d / name :op1 "保持真我队"))
        :ARG1 (s17e / 加入-01
            :ARG0 (s17f / 队员 :quant 1 :unit (s17g / 名) :part-of (s17h / social-group :name (s17i / name :op1 "梦之队")))
            :ARG1 s17c
            :aspect performance)
        :mod (s17j / 同样)
        :aspect performance)
    :op2 (s17k / 选择-01
        :ARG0 (s17l / person :refer-person 3rd :refer-number plural)
        :ARG1 (s17m / individual-person :name (s17n / name :op1 "Michelle"))
        :mod (s17o / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 须-01
    :ARG0 (s18b / 设计师 :mod (s18c / 每队))
    :ARG1 (s18d / 设计-01
        :ARG0 s18b
        :ARG1 (s18e / 礼裙 :quant 1 :unit (s18f / 款) :mod (s18g / 毕业) :mod (s18h / 晚会))
        :manner (s18i / 作为-01
            :ARG0 s18b
            :ARG1 (s18j / 胶带)
            :ARG2 (s18k / 材料 :possessor (s18l / 挑战 :mod (s18m / 本次)))
            :aspect performance)
        :aspect performance)
    :temporal (s18n / 后
        :op1 (s18o / 选择-01
            :ARG0 (s18p / 设计师 :mod (s18q / 十强) :ARG1-of (s18r / 剩下-01 :aspect state))
            :ARG1 (s18s / 拍档)
            :mod (s18t / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / have-91
        :ARG1 (s19c / 设计师)
        :ARG2 (s19d / 时间 :ARG0-of (s19e / 不足-01 :ARG1 (s19f / temporal-quantity :quant 1 :unit (s19g / 天)) :aspect state))
        :purpose (s19h / 完成-01 :ARG0 s19c :ARG1 (s19i / 作品) :aspect performance)
        :place (s19j / 挑战 :mod (s19k / 本次))
        :aspect state)
    :op2 (s19l / 前往-01
        :ARG0 s19c
        :ARG1 (s19m / 晚会 :mod (s19n / 毕业) :place (s19o / school :name (s19p / name :op1 "某学校")))
        :purpose (s19q / 展示-01 :ARG0 s19c :ARG1 (s19r / 设计 :possessor s19c) :recipient (s19s / 高中生) :aspect performance)
        :temporal (s19t / 晚上)
        :mod (s19u / 更)
        :aspect performance)
    :op3 (s19v / 投选-01
        :ARG0 (s19w / 高中生)
        :ARG1 (s19x / 设计 :mod (s19y / 心爱) :possessor s19w)
        :manner (s19z / 方式 :ARG1-of (s19a2 / identity-91 :ARG2 (s19b2 / 投票-01 :aspect performance) :aspect state))
        :mod (s19c2 / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20b / 优胜者 :possessor (s20c / 挑战 :mod (s20d / 本次)))
    :ARG1 (s20e / 权
        :mod (s20f / 豁免-01
            :ARG1 (s20g / 淘汰-01
                :place (s20h / 挑战 :mod (s20i / 下一场) :mod (s20j / 最后) :quant 1 :unit (s20k / 个) :part-of (s20l / 季 :mod (s20m / 本)))
                :aspect performance)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 须-01
        :ARG0 (s21c / 设计师)
        :ARG1 (s21d / 设计-01
            :ARG0 s21c
            :ARG1 (s21e / 布料 :mod (s21f / 花纹))
            :manner (s21g / 队 :quant 1 :mod (s21h / 人 :quant 2))
            :manner (s21i / 为-02
                :ARG0 (s21j / museum :name (s21k / name :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21l / 灵感)
                :aspect state)
            :manner (s21m / 运用-01
                :ARG0 s21c
                :ARG1 (s21n / 软件 :mod (s21o / 布料) :mod (s21p / 设计) :ARG1-of (s21q / 提供-01 :ARG0 (s21r / company :name (s21s / name :op1 "惠普公司")) :aspect performance))
                :aspect performance)
            :aspect performance)
        :aspect state)
    :op2 (s21t / 运用-01
        :ARG0 s21c
        :ARG1 (s21u / 布料 :possessor s21c)
        :purpose (s21v / 设计-01
            :ARG0 s21c
            :ARG1 (s21w / and
                :op1 (s21x / 时装 :quant 1 :unit (s21y / 款) :mod (s21z / 前卫派))
                :op2 (s21a2 / 成衣 :quant 1 :unit (s21b2 / 款)))
            :aspect performance)
        :mod (s21c2 / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / have-91
    :ARG1 (s22b / 设计师 :mod (s22c / 每队))
    :ARG2 (s22d / and
        :op1 (s22e / 预算
            :ARG1-of (s22f / identity-91 :ARG2 (s22g / monetary-quantity :quant 200 :unit (s22h / 美元)) :aspect state)
            :purpose (s22i / 购买-01 :ARG0 s22b :ARG1 (s22j / 布料 :mod (s22k / 其他)) :aspect performance))
        :op2 (s22l / 时间 :ARG1-of (s22m / identity-91 :ARG2 (s22n / temporal-quantity :quant 2 :unit (s22o / 天)) :aspect state)))
    :purpose (s22p / 完成-01 :ARG0 s22b :ARG1 (s22q / 作品) :aspect performance)
    :mod (s22r / 并)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23b / 优胜者)
    :ARG1 (s23c / and
        :op1 (s23d / 笔记本 :quant 1 :unit (s23e / 部) :mod (s23f / 计算机))
        :op2 (s23g / monetary-quantity
            :quant 10000
            :unit (s23h / 美元)
            :ARG1-of (s23i / 提供-01 :ARG0 (s23j / company :name (s23k / name :op1 "惠普公司")) :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 告知-01
        :ARG1 (s24c / 设计师 :mod (s24d / 五强) :ARG1-of (s24e / 剩下-01 :aspect state))
        :ARG2 (s24f / 进行-04
            :ARG0 (s24g / 挑战 :quant (s24h / 所有))
            :polarity -
            :temporal (s24i / 起 :op1 (s24j / 挑战 :mod (s24k / 本次)))
            :manner (s24l / 形式 :ARG1-of (s24m / identity-91 :ARG2 (s24n / 队制) :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s24o / have-91
        :ARG1 (s24p / 设计师)
        :ARG2 (s24q / 助手
            :mod (s24r / 缝纫)
            :ARG0-of (s24s / 协助-02
                :ARG1 s24p
                :ARG2 (s24t / 完成-01 :ARG0 s24p :ARG1 (s24u / 作品) :aspect performance)
                :aspect state))
        :ARG1-of (s24v / have-reason-91
            :ARG2 (s24w / identity-91 :ARG1 (s24x / 季 :mod (s24y / 本)) :ARG2 (s24z / 赛季 :mod (s24a2 / 团体)) :aspect state))
        :temporal (s24b2 / 挑战 :mod (s24c2 / 其后))
        :aspect state)
    :op3 (s24d2 / identity-91
        :ARG1 (s24e2 / 助手 :mod (s24f2 / 缝纫))
        :ARG2 (s24g2 / 设计师 :ARG1-of (s24h2 / 淘汰-01 :temporal (s24i2 / 早前) :aspect performance))
        :mod (s24j2 / 却)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 须-01
        :ARG0 (s25c / 设计师)
        :ARG1 (s25d / 设计-01
            :ARG0 s25c
            :ARG1 (s25e / 时装 :quant 1 :unit (s25f / 套) :mod (s25g / 杂志) :mod (s25h / 封面))
            :affectee (s25i / magazine :name (s25j / name :op1 "美丽佳人"))
            :aspect performance)
        :place (s25k / 挑战 :mod (s25l / 本次))
        :aspect state)
    :op2 (s25m / have-91
        :ARG1 (s25n / 设计师 :mod (s25o / 每位))
        :ARG2 (s25p / and
            :op1 (s25q / 预算 :ARG1-of (s25r / identity-91 :ARG2 (s25s / monetary-quantity :quant 250 :unit (s25t / 美元)) :aspect state))
            :op2 (s25u / 时间 :ARG1-of (s25v / identity-91 :ARG2 (s25w / temporal-quantity :quant 1 :unit (s25x / 天)) :aspect state)))
        :purpose (s25y / 完成-01 :ARG0 s25n :ARG1 (s25z / 作品) :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿-01
        :ARG0 (s26c / individual-person :name (s26d / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26e / 设计 :mod (s26f / 优胜))
        :aspect performance)
    :op2 (s26g / 刊登-01
        :ARG1 (s26h / 封面
            :part-of (s26i / magazine
                :name (s26j / name :op1 "美丽佳人")
                :mod (s26k / 美国版)
                :mod (s26l / 号 :temporal (s26m / date-entity :year 2013 :month 5))))
        :ARG2 s26e
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 须-01
    :ARG0 (s27b / 设计师)
    :ARG1 (s27c / 前往-01
        :ARG0 s27b
        :companion (s27d / 助手 :mod (s27e / 缝纫) :possessor s27b)
        :ARG1 (s27f / 时尚之都
            :place (s27g / continent :name (s27h / name :op1 "欧洲"))
            :ARG1-of (s27i / identity-91
                :ARG2 (s27j / and
                    :op1 (s27k / city :name (s27l / name :op1 "伦敦"))
                    :op2 (s27m / city :name (s27n / name :op1 "巴黎"))
                    :op3 (s27o / city :name (s27p / name :op1 "柏林"))
                    :op4 (s27q / city :name (s27r / name :op1 "巴塞罗那")))
                :aspect state))
        :purpose (s27s / 汲取-01
            :ARG0 s27b
            :ARG1 (s27t / 灵感)
            :purpose (s27u / 设计-01
                :ARG0 s27b
                :ARG1 (s27v / 时装 :quant 1 :unit (s27w / 款) :mod (s27x / 高级) :mod (s27y / 定制))
                :aspect performance)
            :aspect performance)
        :mod (s27z / 分别)
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 运用-01
        :ARG0 (s28c / individual-person
            :name (s28d / name :op1 "Michelle")
            :ARG1-of (s28e / 淘汰-01 :mod (s28f / 险) :temporal (s28g / 挑战 :mod (s28h / 上场)) :aspect performance))
        :ARG1 (s28i / 机会
            :ord (s28j / ordinal-entity :value 2 :unit (s28k / 次))
            :ARG1-of (s28l / 给予-01 :ARG0 (s28m / 评审 :refer-number plural) :ARG2 s28c :aspect performance)
            :ARG1-of (s28n / identity-91 :ARG2 (s28o / 生死战) :aspect state))
        :place (s28p / 挑战 :mod (s28q / 本次))
        :mod (s28r / 同样)
        :aspect performance)
    :op2 (s28s / 须-01
        :ARG0 (s28t / person :refer-person 3rd :refer-number singular)
        :ARG1 (s28u / 留在-01
            :ARG1 s28t
            :ARG2 (s28v / city :name (s28w / name :op1 "纽约市"))
            :purpose (s28x / 找寻-01 :ARG0 s28t :ARG1 (s28y / 灵感) :aspect performance)
            :aspect performance)
        :mod (s28z / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / have-91
    :ARG1 (s29b / 设计师 :mod (s29c / 每位))
    :ARG2 (s29d / and
        :op1 (s29e / 预算 :ARG1-of (s29f / identity-91 :ARG2 (s29g / monetary-quantity :quant 1000 :unit (s29h / 美元)) :aspect state))
        :op2 (s29i / 时间 :ARG1-of (s29j / identity-91 :ARG2 (s29k / temporal-quantity :quant 2 :unit (s29l / 天)) :aspect state)))
    :purpose (s29m / 完成-01 :ARG0 s29b :ARG1 (s29n / 作品) :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / identity-91
        :ARG1 (s30c / 挑战 :mod (s30d / 本次))
        :ARG2 (s30e / 挑战 :quant 1 :unit (s30f / 场) :mod (s30g / 最后) :part-of (s30h / 季 :mod (s30i / 本)))
        :mod (s30j / 同样)
        :aspect state)
    :op2 (s30k / 选出-01
        :ARG0 (s30l / 评审 :refer-number plural)
        :ARG1 (s30m / 设计师
            :ARG0-of (s30n / 晋身-00 :ARG1 (s30o / 时装周) :aspect performance))
        :place s30c
        :mod (s30p / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 须-01
        :ARG0 (s31c / 设计师 :mod (s31d / 四强) :ARG1-of (s31e / 剩下-01 :aspect state))
        :ARG1 (s31f / 设计-01
            :ARG0 s31c
            :ARG1 (s31g / 系列
                :quant 1
                :unit (s31h / 个)
                :mod (s31i / 秋装)
                :ARG0-of (s31j / 包含-01 :ARG1 (s31k / 设计 :quant 12 :unit (s31l / 款)) :aspect state))
            :manner (s31m / 运用-01
                :ARG0 s31c
                :ARG1 (s31n / 预算 :ARG1-of (s31o / identity-91 :ARG2 (s31p / monetary-quantity :quant 10000 :unit (s31q / 美元)) :aspect state))
                :aspect performance)
            :duration (s31r / temporal-quantity :quant 4 :unit (s31s / 个月))
            :aspect performance)
        :aspect state)
    :op2 (s31t / and
        :op1 (s31u / 拜访-01
            :ARG0 (s31v / individual-person :name (s31w / name :op1 "提姆·冈恩"))
            :ARG1 s31c
            :manner (s31x / 亲自)
            :temporal (s31y / 期间 :op1 (s31z / 工作))
            :mod (s31a2 / 并)
            :aspect habitual)
        :op2 (s31b2 / 指导-01
            :ARG0 s31v
            :ARG1 s31c
            :aspect habitual))
    :op3 (s31c2 / have-91
        :ARG1 (s31d2 / 设计师)
        :ARG2 (s31e2 / 助手
            :mod (s31f2 / 缝纫)
            :ARG0-of (s31g2 / 协助-02
                :ARG1 s31d2
                :ARG2 (s31h2 / 完成-01 :ARG0 s31d2 :ARG1 (s31i2 / 设计) :aspect performance)
                :aspect state))
        :temporal (s31j2 / 后 :op1 (s31k2 / 回到-01 :ARG0 s31d2 :ARG1 (s31l2 / city :name (s31m2 / name :op1 "纽约")) :aspect performance))
        :mod (s31n2 / 并)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 须-01
        :ARG0 (s32c / 设计师 :mod (s32d / 四强))
        :ARG1 (s32e / 展示-01
            :ARG0 s32c
            :ARG1 (s32f / 设计 :quant 3 :unit (s32g / 款) :part-of (s32h / 系列 :possessor s32c))
            :recipient (s32i / 评审 :refer-number plural)
            :temporal (s32j / 后 :op1 (s32k / 回到-01 :ARG0 s32c :ARG1 (s32l / city :name (s32m / name :op1 "纽约")) :aspect performance))
            :aspect performance)
        :ARG1-of (s32n / have-reason-91
            :ARG2 (s32o / 晋身-00 :ARG0 (s32p / 人 :quant 3) :ARG1 (s32q / 时装周) :mod (s32r / 只有) :aspect state))
        :aspect state)
    :op2 (s32s / 选出-01
        :ARG0 s32i
        :ARG1 (s32t / 设计师 :ARG0-of (s32u / 晋身-00 :ARG1 s32q :aspect performance))
        :mod (s32v / 并)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / 须-01
    :ARG0 (s33b / 设计师 :mod (s33c / 三强))
    :ARG1 (s33d / consecutive
        :op1 (s33e / 运用-01
            :ARG0 s33b
            :ARG1 (s33f / 时间 :ARG1-of (s33g / 剩下-01 :aspect state))
            :purpose (s33h / 继续-01
                :ARG0 s33b
                :ARG1 (s33i / 完成-01
                    :ARG0 s33b
                    :ARG1 (s33j / 工作 :mod (s33k / 准备) :topic (s33l / 系列 :mod (s33m / 最后) :mod (s33n / 时装周)))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s33o / 试衣-00 :ARG0 s33b :affectee (s33p / 模特儿) :aspect performance)
        :op3 (s33q / 讨论-01
            :ARG0 s33b
            :companion (s33r / 造型师)
            :ARG1 (s33s / 设计 :topic (s33t / and :op1 (s33u / 发型) :op2 (s33v / 化妆)))
            :aspect performance)
        :op4 (s33w / 展示-01
            :ARG0 s33b
            :ARG1 (s33x / 系列 :mod (s33y / 时装) :possessor s33b)
            :place (s33z / 时装周)
            :temporal (s33a2 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 点出-01
        :ARG0 (s34c / 评审 :refer-number plural)
        :ARG1 (s34d / 优缺点 :possessor (s34e / 系列))
        :temporal (s34f / 最后)
        :aspect performance)
    :op2 (s34g / 选出-01
        :ARG0 s34c
        :ARG1 (s34h / 冠军 :mod (s34i / 季 :mod (s34j / 本)))
        :mod (s34k / 并)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / identity-91
        :ARG1 (s35c / 本集)
        :ARG2 (s35d / 回顾-01
            :ARG1 (s35e / 季 :ord (s35f / ordinal-entity :value 11 :unit (s35g / 季)))
            :aspect state)
        :aspect state)
    :op2 (s35h / 回顾-01
        :ARG0 (s35i / and
            :op1 (s35j / 设计师 :quant (s35k / 所有) :part-of s35e)
            :op2 (s35l / 编辑
                :mod (s35m / 高级)
                :mod (s35n / 时尚)
                :ARG3-of (s35o / have-org-role-91 :ARG2 (s35p / magazine :name (s35q / name :op1 "美丽佳人")))))
        :ARG1 (s35r / 往事 :mod (s35s / 季 :mod (s35t / 本)))
        :manner (s35u / 一同)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
               (document-creation-time :before s1p)
               (s1p :overlap s1k)
               (s1k :overlap s1b)
               (document-creation-time :before s2k)
               (s2k :overlap s2b)
               (s2k :overlap s2h)
               (document-creation-time :before s3k)
               (s3k :overlap s3b)
               (s3k :overlap s3v)
               (s3k :overlap s3a5)
               (document-creation-time :before s4a)
               (document-creation-time :before s5a)
               (s5a :overlap s5e)
               (s5a :overlap s5e2)
               (document-creation-time :before s6a)
               (document-creation-time :before s7b)
               (s7b :before s7g)
               (s7g :before s7m)
               (document-creation-time :before s8a)
               (s8a :overlap s8d)
               (document-creation-time :before s9b)
               (s9b :overlap s9p)
               (document-creation-time :before s10b)
               (s10b :overlap s10r)
               (s10b :overlap s10z)
               (document-creation-time :before s11b)
               (s11b :overlap s11p)
               (document-creation-time :before s12b)
               (s12b :overlap s12o)
               (document-creation-time :before s13b)
               (s13b :overlap s13p)
               (s13b :overlap s13z)
               (document-creation-time :before s14a)
               (s14a :overlap s14d)
               (document-creation-time :before s15b)
               (s15b :overlap s15p)
               (document-creation-time :before s16b)
               (s16b :overlap s16q)
               (document-creation-time :before s17b)
               (s17b :overlap s17k)
               (document-creation-time :before s18a)
               (s18a :before s18o)
               (document-creation-time :before s19b)
               (s19b :overlap s19l)
               (s19b :overlap s19v)
               (document-creation-time :before s20a)
               (document-creation-time :before s21b)
               (s21b :overlap s21t)
               (document-creation-time :before s22a)
               (document-creation-time :before s23a)
               (document-creation-time :before s24b)
               (s24b :overlap s24o)
               (s24b :overlap s24d2)
               (document-creation-time :before s25b)
               (s25b :overlap s25m)
               (document-creation-time :before s26b)
               (document-creation-time :before s26m)
               (s26m :overlap s26g)
               (s26b :overlap s26g)
               (document-creation-time :before s27a)
               (document-creation-time :before s28b)
               (s28b :overlap s28s)
               (document-creation-time :before s29a)
               (document-creation-time :before s30b)
               (s30b :overlap s30k)
               (document-creation-time :before s31b)
               (s31b :overlap s31u)
               (s31b :overlap s31b2)
               (s31k2 :before s31c2)
               (document-creation-time :before s32b)
               (s32k :before s32e)
               (s32b :overlap s32s)
               (document-creation-time :before s33a)
               (s33e :before s33o)
               (s33o :before s33q)
               (s33q :before s33w)
               (document-creation-time :before s34b)
               (s34b :before s34g)
               (document-creation-time :before s35b)
               (s35b :overlap s35h))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s1h)
            (author :full-affirmative s1i)
            (author :full-affirmative s1g)
            (author :full-affirmative s2b)
            (author :full-affirmative s2h)
            (author :full-affirmative s2k)
            (author :full-affirmative s3b)
            (author :full-affirmative s3k)
            (author :full-affirmative s3v)
            (author :full-affirmative s3a5)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s5a)
            (author :neutral-affirmative s5e)
            (author :neutral-affirmative s5e2)
            (author :neutral-affirmative s5h2)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5j2)
            (author :full-affirmative s6a)
            (author :full-affirmative s6h)
            (author :full-affirmative s6i)
            (author :full-affirmative s6c)
            (author :full-affirmative s6n)
            (author :full-affirmative s7b)
            (author :full-affirmative s7g)
            (author :full-affirmative s7h)
            (author :full-affirmative s7m)
            (author :full-affirmative s8b)
            (s8b :full-affirmative s8a)
            (s8a :unspecified s8d)
            (author :neutral-affirmative s8g)
            (author :full-affirmative s8j)
            (author :full-affirmative s9b)
            (s9b :unspecified s9n)
            (author :full-affirmative s9p)
            (author :full-affirmative s9s)
            (author :full-affirmative s9t)
            (author :full-affirmative s10c)
            (s10c :full-affirmative s10b)
            (s10b :unspecified s10e)
            (author :full-affirmative s10l)
            (author :full-affirmative s10r)
            (author :full-affirmative s10z)
            (author :full-affirmative s11b)
            (s11b :unspecified s11n)
            (author :full-affirmative s11p)
            (author :full-affirmative s11s)
            (author :full-affirmative s11x)
            (author :full-affirmative s12c)
            (s12c :full-affirmative s12b)
            (s12b :unspecified s12e)
            (author :full-affirmative s12p)
            (s12p :full-affirmative s12o)
            (s12o :unspecified s12r)
            (author :full-affirmative s12h)
            (author :full-affirmative s12v)
            (author :full-affirmative s12a2)
            (author :full-affirmative s12i)
            (author :full-affirmative s12w)
            (author :full-affirmative s12b2)
            (author :full-affirmative s13b)
            (s13b :unspecified s13n)
            (author :full-affirmative s13p)
            (author :full-affirmative s13s)
            (author :full-affirmative s13v)
            (author :full-affirmative s13z)
            (author :full-affirmative s13g2)
            (author :full-affirmative s13i2)
            (author :full-affirmative s14b)
            (s14b :full-affirmative s14a)
            (s14a :unspecified s14d)
            (author :full-affirmative s14g)
            (author :full-affirmative s14j)
            (author :full-affirmative s15b)
            (s15b :unspecified s15n)
            (author :full-affirmative s15p)
            (author :full-affirmative s15s)
            (author :full-affirmative s15t)
            (author :full-affirmative s16b)
            (author :full-affirmative s16f)
            (author :full-affirmative s16l)
            (author :full-affirmative s16q)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s17k)
            (author :full-affirmative s18b)
            (s18b :full-affirmative s18a)
            (s18a :unspecified s18d)
            (author :full-affirmative s18o)
            (author :full-affirmative s18i)
            (author :full-affirmative s18r)
            (author :full-affirmative s19b)
            (s19b :unspecified s19h)
            (author :full-affirmative s19l)
            (author :full-affirmative s19q)
            (author :full-affirmative s19v)
            (author :full-affirmative s19e)
            (author :full-affirmative s19b2)
            (author :full-affirmative s20a)
            (author :full-affirmative s20f)
            (author :full-affirmative s20g)
            (author :full-affirmative s21c)
            (s21c :full-affirmative s21b)
            (s21b :unspecified s21d)
            (author :full-affirmative s21i)
            (author :full-affirmative s21m)
            (author :full-affirmative s21t)
            (author :full-affirmative s21v)
            (author :full-affirmative s22a)
            (s22a :unspecified s22p)
            (author :full-affirmative s22i)
            (author :full-affirmative s23a)
            (author :full-affirmative s23i)
            (author :full-affirmative s24b)
            (author :full-negative s24f)
            (author :full-affirmative s24o)
            (author :full-affirmative s24v)
            (author :full-affirmative s24s)
            (author :full-affirmative s24d2)
            (author :full-affirmative s24h2)
            (author :full-affirmative s25c)
            (s25c :full-affirmative s25b)
            (s25b :unspecified s25d)
            (author :full-affirmative s25m)
            (s25m :unspecified s25y)
            (author :full-affirmative s26b)
            (author :full-affirmative s26g)
            (author :full-affirmative s27b)
            (s27b :full-affirmative s27a)
            (s27a :unspecified s27c)
            (author :full-affirmative s27s)
            (author :full-affirmative s27u)
            (author :full-affirmative s28b)
            (author :full-affirmative s28e)
            (author :full-affirmative s28l)
            (author :full-affirmative s28n)
            (author :full-affirmative s28t)
            (s28t :full-affirmative s28s)
            (s28s :unspecified s28u)
            (author :full-affirmative s28x)
            (author :full-affirmative s29a)
            (s29a :unspecified s29m)
            (author :full-affirmative s30b)
            (author :full-affirmative s30k)
            (author :neutral-affirmative s30n)
            (author :full-affirmative s31c)
            (s31c :full-affirmative s31b)
            (s31b :unspecified s31f)
            (author :full-affirmative s31m)
            (author :full-affirmative s31j)
            (author :full-affirmative s31u)
            (author :full-affirmative s31b2)
            (author :full-affirmative s31c2)
            (author :full-affirmative s31g2)
            (author :full-affirmative s31k2)
            (author :full-affirmative s32c)
            (s32c :full-affirmative s32b)
            (s32b :unspecified s32e)
            (author :full-affirmative s32k)
            (author :full-affirmative s32o)
            (author :full-affirmative s32s)
            (author :neutral-affirmative s32u)
            (author :full-affirmative s33b)
            (s33b :full-affirmative s33a)
            (s33a :unspecified s33e)
            (s33a :unspecified s33o)
            (s33a :unspecified s33q)
            (s33a :unspecified s33w)
            (author :full-affirmative s34b)
            (author :full-affirmative s34g)
            (author :full-affirmative s35b)
            (author :full-affirmative s35d)
            (author :full-affirmative s35h))
    :coref ((s1c :same-entity s35e)
            (s4b :same-entity s7c)
            (s7c :same-entity s8b)
            (s8b :same-entity s9c)
            (s3a6 :same-entity s31v)
            (s3f :same-entity s12m)
            (s12m :same-entity s13a2)
            (s16d :same-entity s17h)
            (s16i :same-entity s17c)
            (s17m :same-entity s28c)
            (s5s :same-entity s21r)
            (s21r :same-entity s23j)
            (s5z :same-entity s6o)
            (s5f :same-entity s6j)
            (s6j :same-entity s25i)
            (s25i :same-entity s26i)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1s / show
        :name (s1n / name
            :op1 "天桥"
            :op2 "骄子")
        :ARG0-of (s1x / 首播-01
            :place (s1c / country
                :name (s1n2 / name
                    :op1 "美国"))
            :temporal (s1d / date-entity
                :year 2013
                :month 1
                :day 24)
            :aspect performance)
        :ord (s1o / ordinal-entity
            :value 11
            :unit (s1x9 / 季)))
    :ARG2 (s1x2 / 节目
        :mod (s1x3 / 竞赛-01
            :aspect performance)
        :mod (s1x4 / 实境)
        :quant 1
        :unit (s1x5 / 个)
        :ARG0-of (s1x6 / 有关-01
            :ARG2 (s1x7 / 设计-01
                :ARG1 (s1x8 / 时装)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 有别-01
        :ARG0 (s2x2 / 本季)
        :ARG1 (s2x3 / 各季
            :temporal (s2x4 / 以往))
        :aspect state)
    :op2 (s2i2 / identity-91
        :ARG1 s2x2
        :ARG2 (s2x5 / 赛季
            :mod (s2x7 / 团体)))
    :op3 (s2x6 / 进行-04
        :ARG0 (s2x17 / 挑战赛
            :quant (s2x9 / 所有))
        :manner (s2x19 / 形式
            :mod (s2x20 / 队制))
        :mod (s2x8 / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3x / 主持人
            :mod (s3x2 / 本季))
        :ARG2 (s3i4 / individual-person
            :name (s3n2 / name
                :op1 "海蒂·克隆")
            :ARG1-of (s3i3 / identity-91
                :ARG2 (s3x4 / 名模
                    :mod (s3x5 / 超级))))
        :mod (s3x3 / 同样)
        :aspect state)
    :op2 (s3x23 / 担任-01
        :ARG0 s3i4
        :ARG1 (s3x6 / 评审
            :mod (s3x25 / 常座))
        :companion (s3x8 / 总监
            :mod (s3x10 / 专栏
                :mod (s3x11 / 时尚))
            :ARG3-of (s3h / have-org-role-91
                :ARG2 (s3m / magazine
                    :name (s3n / name
                        :op1 "美丽"
                        :op2 "佳人"
                        :op3 "杂志"))))
        :aspect performance)
    :op3 (s3x15 / 取代-01
        :ARG0 (s3x16 / 设计师)
        :ARG1 (s3p4 / person
            :name (s3n3 / name
                :op1 "迈可·寇斯"))
        :ARG2 (s3x17 / 位置
            :ARG1-of (s3i6 / identity-91
                :ARG2 (s3x12 / 评审
                    :mod (s3x13 / 常座))
                :aspect state))
        :aspect performance)
    :op4 (s3i7 / identity-91
        :ARG1 (s3i8 / individual-person
            :name (s3n4 / name
                :op1 "提姆·冈恩"))
        :ARG2 (s3x9 / 顾问
            :ARG0-of (s3x14 / 指导-02
                :ARG1 (s3x18 / 设计师)
                :aspect performance))
        :aspect state
        :mod (s3x7 / 却)))

# ::snt 4
# sentence level graph:
(s4x / 争取-01
    :ARG0 (s4x2 / 设计师
        :quant 16
        :unit (s4x6 / 位))
    :ARG2 (s4x4 / 头衔
        :mod (s4x5 / 冠军))
    :aspect performance
    :temporal (s4x3 / 本季))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 得到-01
        :ARG0 (s5x2 / 设计师
            :mod (s5x3 / 冠军))
        :ARG1 (s5a2 / and
            :op1 (s5x4 / 专访-01
                :ARG0 (s5m3 / magazine
                    :name (s5n / name
                        :op1 "美丽佳人"))
                :ARG1 s5x2
                :mod (s5x5 / 内页
                    :part (s5x6 / 杂志))
                :mod (s5x8 / 特别)
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name
                    :op1 "Lexus"
                    :op2 "GS"
                    :op3 "汽车")
                :mod (s5x9 / 型
                    :temporal (s5d / date-entity
                        :year 2013))
                :quant 1
                :unit (s5x10 / 辆))
            :op3 (s5a3 / and
                :op1 (s5x11 / 科技)
                :op2 (s5x12 / 设备)
                :ARG1-of (s5x13 / 提供-01
                    :ARG0 (s5c / company
                        :name (s5n3 / name
                            :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5x14 / 价值-01
                    :ARG1 (s5m / monetary-quantity
                        :unit (s5x15 / 美元)
                        :quant (s5x7 / 50000))
                    :aspect state))
            :op4 (s5x17 / 创业金
                :ARG1-of (s5x20 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5n4 / name
                            :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i2 / identity-91
                    :ARG2 (s5m2 / monetary-quantity
                        :unit (s5x16 / 美元)
                        :quant (s5x18 / 100000))
                    :aspect state)))
        :aspect performance)
    :op2 (s5x27 / 获得-01
        :ARG0 s5x2
        :ARG1 (s5x21 / 机会
            :ARG1-of (s5i3 / identity-91
                :ARG1 (s5x22 / 销售-01
                    :ARG1 (s5x23 / 成衣
                        :ARG1-of (s5x24 / 设计-01
                            :ARG0 s5x2
                            :aspect performance))
                    :place (s5c3 / company
                        :name (s5n5 / name
                            :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 得到-01
    :ARG0 (s6x9 / 模特儿
        :ARG0-of (s6x10 / 胜出-01
            :companion (s6x11 / 设计师
                :mod (s6x12 / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6x4 / 机会
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x2 / 刊登-01
                    :ARG0 (s6m2 / magazine
                        :name (s6n / name
                            :op1 "美丽佳人"))
                    :aspect performance)))
        :op2 (s6m / monetary-quantity
            :quant (s6x3 / 25000)
            :unit (s6x7 / 美元)
            :ARG1-of (s6x8 / 提供-01
                :ARG0 (s6c / company
                    :name (s6n2 / name
                        :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 来到-01
        :ARG0 (s7x13 / 设计师
            :quant 16
            :unit (s7x14 / 位))
        :ARG1 (s7c / city
            :name (s7n / name
                :op1 "纽约"))
        :aspect performance)
    :op2 (s7x2 / 告知-01
        :ARG1 s7x13
        :ARG2 (s7i2 / identity-91
            :ARG1 (s7x6 / 本季)
            :ARG2 (s7x15 / 赛季
                :manner (s7x16 / 团体)))
        :aspect performance)
    :op3 (s7x3 / 分-01
        :ARG0 (s7x4 / 节目组)
        :ARG1 s7x13
        :ARG2 (s7x5 / 队
            :quant 2)
        :temporal (s7x8 / 事先)
        :mod (s7x10 / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8x15 / 设计师
        :mod (s8x16 / 每位))
    :ARG1 (s8x8 / 为-02
        :ARG0 (s8c / city
            :name (s8n / name
                :op1 "纽约"))
        :ARG1 (s8x7 / 灵感)
        :aspect state
        :purpose (s8x2 / 设计-01
            :ARG0 s8x15
            :ARG1 (s8x5 / 时装
                :ARG0-of (s8x6 / 代表-01
                    :ARG1 (s8x9 / 风格
                        :manner-of (s8x10 / 设计-01
                            :ARG0 s8x15
                            :aspect performance))
                    :aspect state)
                :unit (s8x3 / 款)
                :quant 1)
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9x14 / 设计师
            :part-of (s9x16 / 每队))
        :ARG1 (s9a2 / and
            :op1 (s9x8 / 预算
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9m / monetary-quantity
                        :unit (s9x9 / 美元)
                        :quant 1000)
                    :aspect state))
            :op2 (s9x6 / 时间
                :ARG1-of (s9i3 / identity-91
                    :ARG2 (s9t / temporal-quantity
                        :unit (s9x7 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s9x18 / 完成-01
            :ARG0 s9x14
            :ARG1 (s9x19 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s9x11 / 获得-01
        :ARG0 (s9x12 / 优胜者)
        :ARG1 (s9x13 / 权
            :mod (s9x4 / 豁免-01
                :ARG1 (s9x15 / 淘汰-01
                    :ARG1 s9x12
                    :aspect process
                    :place (s9x / 挑战
                        :mod (s9x2 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10x3 / 设计师
            :part (s10x31 / 队
                :mod (s10x32 / 每)))
        :ARG1 (s10x15 / 设计-01
            :ARG0 s10x3
            :ARG1 (s10x16 / 制服
                :ARG0-of (s10x19 / 包含-01
                    :ARG1 (s10a4 / and
                        :op1 (s10x17 / 侍应服
                            :mod (s10x21 / 男))
                        :op2 (s10x20 / 侍应服
                            :mod (s10x29 / 女))
                        :op3 (s10x18 / 球童服))
                    :aspect state)
                :unit (s10x23 / 款)
                :quant 5
                :mod (s10x24 / 工作))
            :affectee (s10x25 / 俱乐部
                :ARG1-of (s10x26 / 创办-01
                    :ARG0 (s10i2 / individual-person
                        :name (s10n / name
                            :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i3 / identity-91
                            :ARG2 (s10x22 / 演员
                                :mod (s10x30 / 知名))))
                    :aspect performance)
                :topic (s10x27 / 社交
                    :mod (s10x28 / 乒乓)))
            :aspect performance)
        :aspect state)
    :op2 (s10x2 / 采用-01
        :ARG0 (s10x12 / 挑战
            :mod (s10x13 / 本次))
        :ARG1 (s10a3 / and
            :op1 (s10x9 / 模特儿
                :mod (s10x10 / 女)
                :quant 3
                :unit (s10x11 / 名))
            :op2 (s10x6 / 模特儿
                :mod (s10x7 / 男)
                :quant 2
                :unit (s10x8 / 名)))
        :mod (s10x5 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11x31 / 设计师
            :part (s11x32 / 每队))
        :ARG1 (s11a5 / and
            :op1 (s11x33 / 预算
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11m2 / monetary-quantity
                        :unit (s11x34 / 美元)
                        :quant 500)
                    :aspect state))
            :op2 (s11x35 / 时间
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11t2 / temporal-quantity
                        :unit (s11x36 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s11x37 / 完成-01
            :ARG0 s11x31
            :ARG1 (s11x38 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s11x3 / 获得-01
        :ARG0 (s11x11 / 优胜者)
        :ARG1 (s11x4 / 权
            :mod (s11x6 / 豁免-01
                :ARG1 (s11x10 / 淘汰-01
                    :ARG0 s11x11
                    :aspect process
                    :place (s11x7 / 挑战
                        :mod (s11x8 / 下一场)))
                :aspect process))
        :aspect performance)
    :op3 (s11x5 / 作为-02
        :ARG0 (s11x / 设计-01
            :ARG0 s11x11
            :mod (s11x21 / 优胜)
            :aspect performance)
        :ARG1 (s11x2 / 制服
            :mod (s11x18 / 工作)
            :possessor (s11c / company
                :name (s11n / name
                    :op1 "SPiN")))
        :aspect state
        :mod (s11x9 / 并)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12x18 / 设计师
            :part (s12x19 / 队
                :quant 2))
        :ARG1 (s12x17 / 设计-01
            :ARG0 s12x18
            :ARG1 (s12x20 / 礼服
                :ARG1-of (s12x21 / 用作-01
                    :ARG2 (s12x22 / 宣传-01
                        :ARG1 (s12c2 / company
                            :name (s12n3 / name
                                :op1 "Surprise")
                            :ARG1-of (s12i3 / identity-91
                                :ARG2 (s12x23 / 品牌
                                    :name (s12n / name
                                        :op1 (s12s / surprise))
                                    :topic (s12x24 / 香水)
                                    :possessor s12i2)))
                        :aspect process)
                    :aspect state)
                :unit (s12x26 / 款)
                :quant 2)
            :affectee (s12i2 / individual-person
                :name (s12n2 / name
                    :op1 "海蒂"
                    :op2 "克隆"))
            :aspect performance))
    :op2 (s12x27 / 须-01
        :ARG0 (s12x15 / 设计师
            :mod (s12x16 / 每队))
        :ARG1 (s12x2 / 设计-01
            :ARG0 s12x15
            :ARG1 (s12a3 / and
                :op1 (s12x9 / 礼服
                    :ARG1-of (s12x10 / 用作-01
                        :ARG2 (s12x11 / 拍摄-01
                            :ARG1 (s12x12 / 广告
                                :mod (s12x13 / 电视))
                            :aspect process)
                        :aspect state)
                    :quant 4
                    :unit (s12x14 / 款))
                :op2 (s12x3 / 礼服
                    :unit (s12x4 / 款)
                    :quant 2
                    :ARG1-of (s12x5 / 用作-01
                        :ARG2 (s12x6 / 出席-01
                            :ARG1 (s12x7 / 发布会
                                :topic (s12x8 / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13x14 / 设计师
            :part (s13x15 / 每队))
        :ARG1 (s13a3 / and
            :op1 (s13x16 / 预算
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13m / monetary-quantity
                        :unit (s13x17 / 美元)
                        :quant 1200)
                    :aspect state))
            :op2 (s13x18 / 时间
                :ARG1-of (s13i3 / identity-91
                    :ARG2 (s13t / temporal-quantity
                        :unit (s13x19 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s13x20 / 完成-01
            :ARG0 s13x14
            :ARG1 (s13x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s13x7 / 获得-01
        :ARG0 (s13x8 / 优胜者
            :unit (s13x26 / 位)
            :quant 2)
        :ARG1 (s13x9 / 权
            :mod (s13x10 / 豁免-01
                :ARG1 (s13x11 / 淘汰-01
                    :aspect process
                    :place (s13x12 / 挑战
                        :mod (s13x13 / 下一场)))
                :aspect process))
        :aspect performance
        :mod (s13x49 / 不仅))
    :op3 (s13a2 / and
        :op1 (s13x / 穿-01
            :ARG0 (s13i4 / individual-person
                :name (s13n / name
                    :op1 "海迪"))
            :ARG1 (s13x4 / 设计-01
                :ARG0 s13x8
                :mod (s13x6 / 优胜)
                :aspect performance
                :unit (s13x27 / 款)
                :quant 2)
            :mod (s13x5 / 分别)
            :aspect performance)
        :op2 (s13x2 / 拍摄-00
            :ARG1 s13i4
            :ARG2 (s13x22 / 广告
                :mod (s13x23 / 电视))
            :aspect performance)
        :op3 (s13x3 / 出席-01
            :ARG0 s13i4
            :ARG1 (s13x24 / 发布会
                :topic (s13x25 / 香水))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14x15 / 设计师
        :part (s14x16 / 每队))
    :ARG1 (s14x8 / 作为-01
        :ARG1 (s14a2 / and
            :op1 (s14x11 / 花)
            :op2 (s14x12 / 素材
                :material (s14x13 / 五金)))
        :ARG2 (s14x14 / 材料
            :place (s14x17 / 挑战
                :mod (s14x18 / 本次)))
        :purpose (s14x2 / 设计-01
            :ARG0 s14x15
            :ARG1 (s14x3 / 系列
                :ARG0-of (s14x4 / 包含-01
                    :ARG1 (s14x5 / 设计
                        :quant 6
                        :unit (s14x6 / 款))
                    :aspect state)
                :quant 1
                :unit (s14x7 / 个))
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15x14 / 设计师
            :part (s15x15 / 每队))
        :ARG1 (s15a3 / and
            :op1 (s15x16 / 预算
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15m / monetary-quantity
                        :unit (s15x17 / 美元)
                        :quant 2500)
                    :aspect state))
            :op2 (s15x18 / 时间
                :ARG1-of (s15i3 / identity-91
                    :ARG2 (s15t / temporal-quantity
                        :unit (s15x19 / 天)
                        :quant 2)
                    :aspect state)))
        :purpose (s15x20 / 完成-01
            :ARG0 s15x14
            :ARG1 (s15x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15x7 / 获得-01
        :ARG0 (s15x8 / 优胜者)
        :ARG1 (s15x9 / 权
            :mod (s15x10 / 豁免-01
                :ARG1 (s15x11 / 淘汰-01
                    :ARG1 s15x8
                    :aspect process
                    :place (s15x12 / 挑战
                        :mod (s15x13 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 选择-01
        :ARG0 (s16x3 / 设计师
            :part (s16o2 / organization
                :name (s16n4 / name
                    :op1 "梦之队")))
        :ARG1 (s16x4 / 队员
            :quant 2
            :unit (s16x5 / 名)
            :part-of (s16o3 / organization
                :name (s16n5 / name
                    :op1 "保持真我队"))
            :ARG0-of (s16x6 / 加入-01
                :ARG1 s16o2
                :aspect performance))
        :place (s16x7 / 挑战
            :mod (s16x8 / 本次))
        :aspect performance
        :reason (s16h / have-mod-91
            :ARG0 (s16x10 / 人数
                :part (s16x11 / 队
                    :quant 2))
            :ARG2 (s16x12 / 不均)))
    :op2 (s16x / 选择-01
        :ARG0 s16o2
        :ARG1 (s16a / and
            :op1 (s16i2 / individual-person
                :name (s16n2 / name
                    :op1 "Layana"))
            :op2 (s16i3 / individual-person
                :name (s16n / name
                    :op1 "Stanley")))
        :aspect performance
        :mod (s16x9 / 结果)))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17x4 / 选择-01
        :ARG0 (s17o / organization
            :name (s17n2 / name
                :op1 "保持真我队"))
        :ARG1 (s17x5 / 队员
            :unit (s17x6 / 名)
            :quant 1
            :part (s17o2 / organization
                :name (s17n3 / name
                    :op1 "梦之队"))
            :ARG0-of (s17x3 / 加入-01
                :ARG1 s17o))
        :aspect performance
        :mod (s17x7 / 同样))
    :ARG2 (s17x / 选择-01
        :ARG0 s17o
        :ARG1 (s17i2 / individaul-person
            :name (s17n / name
                :op1 "Michelle"))
        :aspect performance
        :mod (s17x2 / 结果)))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18x8 / 设计师
        :part (s18x9 / 每队))
    :ARG1 (s18x7 / 作为-01
        :ARG1 (s18x10 / 胶带)
        :ARG2 (s18x11 / 材料
            :place (s18x12 / 挑战
                :mod (s18x13 / 本次)))
        :purpose (s18x2 / 设计-01
            :ARG0 s18x8
            :ARG1 (s18x3 / 礼裙
                :quant 1
                :unit (s18x4 / 款)
                :topic (s18x5 / 晚会
                    :mod (s18x6 / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18x21 / 后
        :op1 (s18x18 / 选择-01
            :ARG0 (s18x15 / 设计师
                :mod (s18x16 / 剩下)
                :mod (s18x17 / 十强))
            :ARG1 (s18x19 / 拍档
                :mod s18x15)
            :mod (s18x14 / 重新)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19x14 / 设计师)
        :ARG2 (s19x15 / 时间
            :ARG0-of (s19x16 / 不足-01
                :ARG2 (s19t / temporal-quantity
                    :unit (s19x17 / 天)
                    :quant 1)
                :aspect state))
        :purpose (s19x20 / 完成-01
            :ARG1 (s19x21 / 作品)
            :aspect performance)
        :aspect state
        :place (s19x18 / 挑战
            :mod (s19x19 / 本次)))
    :op2 (s19x / 前往-01
        :ARG0 s19x14
        :ARG1 (s19x7 / 晚会
            :topic (s19x8 / 毕业)
            :place (s19x9 / 学校
                :mod (s19x10 / 某)))
        :purpose (s19x3 / 展示-01
            :ARG1 (s19x2 / 设计-01
                :ARG0 s19x14)
            :ARG2 (s19x4 / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19x5 / 投选-00
        :ARG0 s19x4
        :ARG1 (s19x6 / 设计-01
            :ARG0 s19x14
            :ARG1-of (s19x11 / 心爱-01
                :ARG0 s19x4))
        :aspect performance
        :manner (s19x12 / 投票-01
            :ARG0 s19x4)))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 获得-01
        :ARG0 (s20x7 / 优胜者
            :place (s20x8 / 挑战
                :mod (s20x9 / 本次)))
        :ARG1 (s20x2 / 权
            :mod (s20x3 / 豁免-01
                :ARG1 (s20x6 / 淘汰-01
                    :aspect process)
                :ARG2 (s20x4 / 挑战
                    :mod (s20x5 / 下一场)
                    :ord (s20o / ordinal-entity
                        :quant 1
                        :unit (s20x10 / 个)
                        :range (s20x11 / 本季)
                        :mod (s20x12 / 最后)))
                :aspect process))
        :aspect state
        :modal-strength full-affirmative))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 须-01
        :ARG0 (s21x3 / 设计师)
        :ARG1 (s21i2 / implicit-predicate
            :ARG0 (s21x4 / 人
                :quant 2)
            :ARG2 (s21x5 / 队
                :quant 1)
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 须-01
        :ARG1 (s21a2 / and
            :op1 (s21x23 / 为-01
                :ARG0 (s21m / museum
                    :name (s21n2 / name
                        :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21x24 / 灵感)
                :aspect state)
            :op2 (s21x18 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x19 / 软件
                    :ARG1-of (s21x20 / 提供-01
                        :ARG0 (s21c / company
                            :name (s21n / name
                                :op1 "惠普公司"))
                        :aspect performance)
                    :topic (s21x21 / 设计-01
                        :ARG1 (s21x22 / 布料)
                        :aspect process))
                :purpose (s21x15 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21x28 / 布料
                        :mod (s21x29 / 花纹))
                    :aspect performance)
                :aspect performance)
            :op3 (s21x7 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x8 / 布料
                    :ARG1-of (s21i3 / implicit-predicate
                        :ARG0 s21x3
                        :aspect performance))
                :purpose (s21x6 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21a4 / and
                        :op1 (s21x10 / 时装
                            :mod (s21x11 / 前卫派)
                            :quant 1
                            :unit (s21x12 / 款))
                        :op2 (s21x13 / 成衣
                            :quant 1
                            :unit (s21x14 / 款)))
                    :aspect performance)
                :aspect performance))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22h / have-91
        :ARG1 (s22x27 / 设计师
            :part (s22x28 / 每队))
        :ARG2 (s22x8 / 预算
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22m / monetary-quantity
                    :quant 200
                    :unit (s22x9 / 美元))
                :aspect state))
        :aspect state
        :purpose (s22x4 / 购买-01
            :ARG0 s22x27
            :ARG1 (s22x6 / 布料
                :mod (s22x7 / 其他))
            :aspect performance))
    :op2 (s22h2 / have-91
        :ARG1 s22x27
        :ARG2 (s22x / 时间
            :ARG1-of (s22i3 / identity-91
                :ARG2 (s22t2 / temporal-quantity
                    :quant 2
                    :unit (s22x5 / 天))
                :aspect state))
        :purpose (s22x2 / 完成-01
            :ARG0 s22x27
            :ARG1 (s22x3 / 作品)
            :aspect performance)
        :aspect state))

# ::snt 23
# sentence level graph:
(s23x / 获得-01
    :ARG0 (s23x2 / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23x3 / 计算机
            :mod (s23x5 / 笔记本)
            :quant 1
            :unit (s23x6 / 部))
        :op2 (s23m / monetary-quantity
            :value 10000
            :unit (s23x4 / 美元)
            :ARG1-of (s23x7 / 提供-01
                :ARG0 (s23c / company
                    :name (s23n / name
                        :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 告知-01
    :ARG1 (s24a / and
        :op1 (s24x5 / 进行-04
            :ARG0 (s24x10 / 挑战
                :quant (s24x11 / 所有))
            :ARG1-of (s24h / have-manner-91
                :ARG2 (s24x12 / 队制)
                :polarity -
                :aspect state)
            :range (s24x7 / 起
                :op1 (s24x8 / 挑战
                    :mod (s24x9 / 本次)))
            :aspect performance)
        :op2 (s24x6 / 协助-02
            :ARG0 (s24x13 / 助手
                :topic (s24x14 / 缝纫))
            :ARG1 (s24x15 / 设计师)
            :ARG2 (s24x16 / 完成-01
                :ARG1 (s24x17 / 作品)
                :aspect performance)
            :place (s24x18 / 挑战
                :mod (s24x19 / 其后))
            :ARG1-of (s24h2 / have-reason-91
                :ARG2 (s24i3 / identity-91
                    :ARG1 (s24x20 / 本季)
                    :ARG2 (s24x21 / 赛季
                        :manner (s24x22 / 团体)))
                :aspect state)
            :aspect performance)
        :op3 (s24i2 / identity-91
            :ARG1 s24x13
            :ARG2 (s24x23 / 设计师
                :ARG1 (s24x24 / 淘汰-01
                    :temporal (s24x25 / 早前)
                    :aspect performance))
            :aspect state
            :mod (s24x26 / 却)))
    :ARG2 (s24x2 / 设计师
        :mod (s24x3 / 五强)
        :ARG0-of (s24x4 / 剩下-01
            :aspect state))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25x / 设计-01
        :ARG0 (s25x13 / 设计师)
        :ARG1 (s25x2 / 时装
            :unit (s25x5 / 套)
            :quant 1
            :mod (s25x11 / 封面
                :part (s25x12 / 杂志)))
        :affectee (s25p / publication
            :name (s25n / name
                :op1 "美丽佳人"))
        :place (s25x3 / 挑战
            :mod (s25x4 / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25x10 / 设计师
            :mod (s25x14 / 每位))
        :ARG2 (s25a2 / and
            :op1 (s25x8 / 预算
                :mod (s25m / monetary-quantity
                    :unit (s25x9 / 美元)
                    :quant 250))
            :op2 (s25x6 / 时间
                :mod (s25t / temporal-quantity
                    :unit (s25x7 / 天)
                    :quant 1)))
        :aspect state
        :purpose (s25x15 / 完成-01
            :ARG0 s25x10
            :ARG1 (s25x16 / 作品)
            :aspect performance)))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 穿-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26x2 / 设计
            :mod (s26x3 / 优胜))
        :aspect performance)
    :op2 (s26x4 / 刊载-01
        :ARG0 (s26x5 / 封面
            :part (s26m / magazine
                :name (s26n2 / name
                    :op1 "美丽佳人"
                    :op2 "美国版")
                :time (s26d / date-entity
                    :year 2013
                    :month 5)))
        :ARG1 s26x
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27x14 / 设计师)
    :ARG1 (s27x7 / 前往-01
        :ARG0 s27x14
        :ARG1 (s27x9 / 时尚之都
            :place (s27c / continent
                :name (s27n / name
                    :op1 "欧洲"))
            :ARG1-of (s27i2 / include-91
                :ARG2 (s27a2 / and
                    :op1 (s27c2 / city
                        :name (s27n2 / name
                            :op1 "伦敦"))
                    :op2 (s27c3 / city
                        :name (s27n3 / name
                            :op1 "巴黎"))
                    :op3 (s27c4 / city
                        :name (s27n4 / name
                            :op1 "柏林"))
                    :op4 (s27c5 / city
                        :name (s27n5 / name
                            :op1 "巴塞罗那")))))
        :companion (s27x10 / 助手
            :topic (s27x11 / 缝纫)
            :ARG1-of (s27i3 / implicit-predicate
                :ARG0 s27x14))
        :purpose (s27a3 / and
            :op1 (s27x8 / 汲取-01
                :ARG0 s27x14
                :ARG1 (s27x12 / 灵感)
                :aspect performance)
            :op2 (s27x2 / 设计-01
                :ARG0 s27x14
                :ARG1 (s27x3 / 时装
                    :manner (s27x4 / 定制)
                    :quant 1
                    :unit (s27x6 / 款)
                    :mod (s27x5 / 高级))
                :aspect performance))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28i2 / identity-91
    :ARG1 (s28x / 挑战
        :mod (s28x4 / 本次))
    :ARG2 (s28x3 / 生死战
        :ARG1-of (s28i3 / identity-91
            :ARG2 (s28a / and
                :op1 (s28x5 / 运用-01
                    :ARG0 (s28i4 / individual-person
                        :name (s28n / name
                            :op1 "Michelle")
                        :ARG1-of (s28x7 / 淘汰-01
                            :mod (s28x8 / 险)
                            :aspect performance))
                    :ARG1 (s28x9 / 机会
                        :ord (s28o / ordinal-entity
                            :value 2
                            :unit (s28x10 / 次))
                        :ARG1-of (s28x11 / 给予-01
                            :ARG0 (s28x12 / 评审
                                :refer-number plural)
                            :ARG2 s28i4))
                    :aspect performance)
                :op2 (s28x6 / 须-01
                    :ARG0 s28i4
                    :ARG1 (s28x13 / 留-01
                        :ARG0 s28i4
                        :ARG1 (s28c / city
                            :name (s28n2 / name
                                :op1 "纽约市"))
                        :mod (s28x14 / 却)
                        :purpose (s28x15 / 找寻-01
                            :ARG0 s28i4
                            :ARG1 (s28x16 / 灵感)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect state))
    :mod (s28x2 / 同样))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG0 (s29x8 / 设计师
        :mod (s29x9 / 每位))
    :ARG1 (s29a / and
        :op1 (s29x3 / 预算
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29m / monetary-quantity
                    :quant 1000
                    :unit (s29x4 / 美元))
                :aspect state))
        :op2 (s29x5 / 时间
            :ARG1-of (s29i3 / identity-91
                :ARG2 (s29t / temporal-quantity
                    :quant 2
                    :unit (s29x6 / 天))
                :aspect state)))
    :purpose (s29x / 完成-01
        :ARG0 s29x8
        :ARG1 (s29x7 / 作品)
        :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i2 / identity-91
        :ARG1 (s30x2 / 挑战
            :mod (s30x3 / 本次))
        :ARG2 (s30x / 挑战
            :ord (s30o / ordinal-entity
                :range (s30x11 / 本季)
                :value 1
                :mod (s30x12 / 最后)
                :unit (s30x13 / 场)))
        :mod (s30x14 / 同样)
        :aspect state)
    :op2 (s30x4 / 选出-01
        :ARG0 (s30x10 / 评审
            :refer-number plural)
        :ARG1 (s30x5 / 设计师
            :ARG1 (s30x6 / 晋身-00
                :ARG1 (s30x7 / 时装周)
                :aspect performance))
        :place (s30x8 / 挑战
            :mod (s30x9 / 本次))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x30 / 须-01
        :ARG0 (s31x2 / 设计师
            :mod (s31x3 / 四强)
            :ARG0-of (s31x4 / 剩下-01
                :aspect state))
        :ARG1 (s31x5 / 运用-01
            :ARG0 s31x2
            :ARG1 (s31x6 / 预算
                :ARG1-of (s31i2 / identity-91
                    :ARG2 (s31m / monetary-quantity
                        :unit (s31x8 / 美元)
                        :quant 10000)
                    :aspect state))
            :purpose (s31x / 设计-01
                :ARG0 s31x2
                :ARG1 (s31x13 / 系列
                    :ARG0-of (s31x14 / 包含-01
                        :ARG1 (s31x31 / 设计
                            :unit (s31x32 / 款)
                            :quant 12)
                        :aspect state)
                    :unit (s31x33 / 个)
                    :quant 1
                    :topic (s31x34 / 秋装))
                :aspect performance
                :range (s31x7 / 内
                    :op1 (s31t2 / temporal-quantity
                        :quant 4
                        :unit (s31x9 / 月))))
            :aspect performance))
    :op2 (s31x10 / 拜访-01
        :ARG0 (s31i3 / individual-person
            :name (s31n / name
                :op1 "提姆·冈恩"))
        :ARG1 s31x2
        :aspect performance
        :manner (s31x12 / 亲自)
        :temporal (s31x11 / 期间
            :op1 (s31x15 / 工作-01
                :ARG0 s31x2)))
    :op3 (s31x16 / 指导-01
        :ARG0 s31i3
        :ARG1 s31x2
        :temporal s31x11
        :manner s31x12
        :aspect performance)
    :op4 (s31x19 / 协助-02
        :ARG0 (s31x26 / 助手
            :topic (s31x27 / 缝纫))
        :ARG1 s31x2
        :ARG2 (s31x20 / 完成-01
            :ARG1 (s31x22 / 设计)
            :aspect performance)
        :temporal (s31x17 / 后
            :op1 (s31x18 / 回到-01
                :ARG0 s31x2
                :ARG1 (s31c / city
                    :name (s31n2 / name
                        :op1 "纽约"))
                :aspect performance))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32x16 / 设计师
            :mod (s32x17 / 四强))
        :ARG2 (s32x9 / 展示-00
            :ARG0 s32x16
            :ARG1 (s32x2 / 设计-01
                :ARG0 s32x16
                :quant 3
                :unit (s32x11 / 款)
                :ARG1-of (s32i2 / include-91
                    :ARG2 (s32x3 / 系列
                        :possessor s32x16)
                    :aspect state)
                :aspect performance)
            :ARG2 (s32x19 / 评审
                :refer-number plural)
            :aspect performance)
        :temporal (s32x18 / 后
            :op1 (s32x15 / 回到-01
                :ARG0 s32x16
                :ARG1 (s32c / city
                    :name (s32n / name
                        :op1 "纽约"))
                :aspect performance))
        :ARG1-of (s32h / have-reason-91
            :ARG2 (s32x10 / 晋身-00
                :ARG0 (s32x12 / 人
                    :quant 3
                    :mod (s32x14 / 只有))
                :ARG1 (s32x13 / 时装周)
                :aspect performance)
            :aspect state))
    :op2 (s32x5 / 选出-01
        :ARG0 (s32x4 / 评审)
        :ARG1 (s32x6 / 设计师
            :ARG0-of (s32x7 / 晋身-00
                :ARG1 (s32x8 / 时装周)
                :aspect performance))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33x24 / 设计师
        :mod (s33x25 / 三强))
    :ARG1 (s33a3 / and
        :op1 (s33x9 / 运用-01
            :ARG0 s33x24
            :ARG1 (s33x10 / 时间
                :mod (s33x11 / 剩下))
            :purpose (s33x4 / 完成-01
                :ARG0 s33x24
                :ARG1 (s33x8 / 工作
                    :ARG1-of (s33i2 / include-91
                        :ARG2 (s33a / and
                            :op1 (s33x17 / 试-01
                                :ARG0 (s33x18 / 模特儿)
                                :ARG1 (s33x22 / 衣)
                                :aspect performance)
                            :op2 (s33x12 / 讨论-01
                                :ARG0 s33x24
                                :ARG1 (s33x14 / 设计-01
                                    :topic (s33x16 / 发型)
                                    :topic (s33x15 / 化妆)
                                    :aspect performance)
                                :companion (s33x13 / 造型师)
                                :aspect performance))
                        :aspect state)
                    :ARG1-of (s33i3 / identity-91
                        :ARG2 (s33x7 / 准备-01
                            :ARG0 s33x24
                            :ARG1 (s33x19 / 系列
                                :part-of (s33x20 / 时装周
                                    :mod (s33x21 / 最后)))
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s33x2 / 展示-01
            :ARG0 s33x24
            :ARG1 (s33x3 / 系列
                :topic (s33x5 / 时装)
                :possessor s33x24)
            :place (s33x6 / 时装周)
            :temporal (s33x23 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34x11 / 评审
        :refer-number plural)
    :ARG1 (s34x3 / 冠军
        :mod (s34x4 / 本季))
    :aspect performance
    :purpose-of (s34x2 / 点出-01
        :ARG0 s34x11
        :ARG1 (s34a2 / and
            :op1 (s34x6 / 优点)
            :op2 (s34x7 / 缺点)
            :part (s34x8 / 系列
                :mod (s34x9 / 其)))
        :aspect performance)
    :temporal (s34x5 / 最后))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i2 / identity-91
        :ARG1 (s35x2 / 本集)
        :ARG2 (s35x / 回顾-01
            :ARG1 (s35i3 / implicit-argument
                :ord (s35o2 / ordinal-entity
                    :value 11
                    :unit (s35x11 / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35x3 / 回顾-01
        :ARG0 (s35x6 / 设计师
            :quant (s35x7 / 所有)
            :part s35i3)
        :ARG1 (s35x4 / 往事
            :mod (s35x5 / 本季))
        :manner (s35x12 / 一同)
        :companion (s35x8 / 编辑
            :topic (s35x9 / 时尚)
            :ARG3-of (s35h / have-org-role-91
                :ARG2 (s35m / magazine
                    :name (s35n / name
                        :op1 "美丽佳人")))
            :mod (s35x10 / 高级))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :overlap s1i2)
        (document-creation-time :before s2x)
        (s2x :overlap s2i2)
        (s2i2 :overlap s2x6)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x23)
        (s3x23 :overlap s3x15)
        (s3x15 :overlap s3i7)
        (document-creation-time :before s4x)
        (document-creation-time :before s5x)
        (s5x :overlap s5x4)
        (s5x :overlap s5x13)
        (s5x :overlap s5x14)
        (s5x :overlap s5x20)
        (s5x :overlap s5x27)
        (s5x27 :overlap s5x22)
        (s5x22 :before s5x24)
        (document-creation-time :before s6x)
        (s6x :overlap s6x2)
        (s6x :overlap s6x8)
        (document-creation-time :before s7x)
        (s7x :overlap s7x2)
        (s7x2 :before s7x3)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x8 :overlap s8x2)
        (s8x2 :overlap s8x6)
        (s8x6 :overlap s8x10)
        (document-creation-time :before s9h)
        (s9h :overlap s9x18)
        (s9h :after s9x11)
        (s9x11 :overlap s9x4)
        (s9x4 :overlap s9x15)
        (document-creation-time :before s10x)
        (s10x :overlap s10x15)
        (s10x15 :overlap s10x19)
        (s10x15 :before s10x26)
        (s10x :overlap s10x2)
        (document-creation-time :before s11h)
        (s11h :overlap s11x37)
        (s11h :after s11x3)
        (s11x3 :overlap s11x6)
        (s11x6 :overlap s11x10)
        (s11x3 :overlap s11x5)
        (s11x5 :before s11x)
        (document-creation-time :before s12x)
        (s12x :overlap s12x17)
        (s12x17 :overlap s12x21)
        (s12x21 :overlap s12x22)
        (s12x :overlap s12x27)
        (s12x27 :overlap s12x2)
        (s12x10 :overlap s12x11)
        (s12x2 :overlap s12x6)
        (s12x2 :after s12x5)
        (s12x2 :after s12x5)
        (document-creation-time :before s13h)
        (s13h :overlap s13x20)
        (s13h :after s13x7)
        (s13x7 :overlap s13x10)
        (s13x10 :overlap s13x11)
        (s13x7 :after s13x)
        (s13x :before s13x4)
        (s13x :overlap s13x2)
        (s13x :overlap s13x3)
        (s14x8 :overlap s14x2)
        (document-creation-time :before s15h)
        (s15h :overlap s15x20)
        (s15h :after s15x7)
        (s15x7 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (document-creation-time :before s16x2)
        (s16x2 :overlap s16x6)
        (s16x2 :overlap s16x)
        (document-creation-time :before s17x4)
        (s17x4 :overlap s17x3)
        (s17x4 :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :overlap s18x7)
        (s18x7 :overlap s18x2)
        (s18x2 :before s18x18)
        (document-creation-time :before s19h)
        (s19h :overlap s19x16)
        (s19h :overlap s19x20)
        (s19x20 :after s19x)
        (s19x :overlap s19x3)
        (s19x3 :before s19x2)
        (s19x :after s19x5)
        (s19x5 :before s19x6)
        (s19x5 :overlap s19x11)
        (s19x5 :overlap s19x12)
        (document-creation-time :before s20x)
        (document-creation-time :overlap s21x)
        (s21x :overlap s21i2)
        (s21x :overlap s21x2)
        (s21x2 :overlap s21x23)
        (s21x2 :overlap s21x18)
        (s21x18 :overlap s21x20)
        (s21x18 :overlap s21x15)
        (s21x2 :overlap s21x7)
        (s21x7 :overlap s21i3)
        (s21x7 :overlap s21x6)
        (document-creation-time :before s22h)
        (s22h :overlap s22x4)
        (s22h :overlap s22h2)
        (s22h2 :overlap s22x2)
        (s22x2 :after s23x)
        (s23x :overlap s23x7)
        (document-creation-time :before s24x)
        (s24x :after s24x5)
        (s24x :after s24x6)
        (s24x6 :overlap s24x16)
        (s24x :after s24i2)
        (s24i2 :before s24x24)
        (s24x :overlap s24x4)
        (document-creation-time :before s25x)
        (s25x :overlap s25h)
        (s25h :overlap s25x15)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (document-creation-time :before s27x)
        (s27x :overlap s27x7)
        (s27x7 :overlap s27i2)
        (s27x7 :overlap s27x8)
        (s27x7 :overlap s27x2)
        (document-creation-time :before s28i2)
        (s28i2 :overlap s28x5)
        (s28x5 :before s28x7)
        (s28x7 :overlap s28x11)
        (s28x5 :overlap s28x6)
        (s28x6 :overlap s28x13)
        (s28x13 :overlap s28x15)
        (document-creation-time :before s29h)
        (s29h :overlap s29x)
        (document-creation-time :before s30i2)
        (s30i2 :overlap s30x4)
        (s30x4 :overlap s30x6)
        (document-creation-time :before s31x30)
        (s31x30 :overlap s31x4)
        (s31x30 :overlap s31x5)
        (s31x5 :overlap s31x)
        (s31x :overlap s31x14)
        (s31x30 :overlap s31x10)
        (s31x10 :overlap s31x15)
        (s31x10 :overlap s31x16)
        (s31x16 :overlap s31x19)
        (s31x19 :overlap s31x20)
        (s31x19 :before s31x18)
        (document-creation-time :before s32x)
        (s32x :overlap s32x9)
        (s32x9 :before s32x2)
        (s32x9 :overlap s32i2)
        (s32x9 :before s32x15)
        (s32x :overlap s32x5)
        (s32x :after s32x5)
        (s32x5 :overlap s32x7)
        (document-creation-time :before s33x)
        (s33x :overlap s33x9)
        (s33x9 :overlap s33x4)
        (s33x4 :overlap s33i2)
        (s33i2 :overlap s33x17)
        (s33x17 :overlap s33x12)
        (s33x12 :overlap s33x14)
        (s33i2 :overlap s33i3)
        (s33i3 :overlap s33x7)
        (s33x9 :after s33x2)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (document-creation-time :before s35i2)
        (s35i2 :overlap s35x)
        (s35x :overlap s35x3))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x6)
        (root :modal author)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x23)
        (author :full-affirmative s3i6)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3i7)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x20)
        (author :full-affirmative s5i2)
        (author :neutral-affirmative s5x)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x22)
        (author :full-affirmative s5i3)
        (author :neutral-affirmative s5x27)
        (root :modal author)
        (author :full-affirmative s6x10)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x3)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x10)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (s9x14 :full-affirmative s9x4)
        (s9x4 :unspecified s9x15)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (root :modal author)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x26)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x2)
        (root :modal author)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (s11x31 :full-affirmative s11x6)
        (s11x6 :unspecified s11x10)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (root :modal author)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x)
        (s12x :unspecified s12x17)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x27)
        (s12x27 :unspecified s12x2)
        (author :full-affirmative s12x18)
        (root :modal author)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (s13x14 :full-affirmative s13x10)
        (s13x10 :unspecified s13x11)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (root :modal author)
        (author :full-affirmative s14x15)
        (s14x15 :full-affirmative s14x)
        (s14x :unspecified s14x2)
        (author :full-affirmative s14x15)
        (root :modal author)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (s15x14 :full-affirmative s15x10)
        (s15x10 :unspecified s15x11)
        (s15x14 :full-affirmative s15x7)
        (s15x7 :unspecified s15x10)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :neutral-affirmative s16x2)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :neutral-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x2)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x7)
        (author :full-affirmative s18x8)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x20)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x5)
        (root :modal author)
        (s21x3 :full-affirmative s21x)
        (s21x :unspecified s21i2)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x23)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x15)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x18)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x6)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x7)
        (root :modal author)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22h)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22i3)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22h2)
        (root :modal author)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x16)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x6)
        (author :full-affirmative s24x24)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x4)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x15)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x4)
        (root :modal author)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x8)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x2)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x7)
        (root :modal author)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x15)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x13)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (author :full-negative s28i4)
        (root :modal author)
        (author :full-affirmative s29i2)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29h)
        (root :modal author)
        (author :full-affirmative s30i2)
        (author :neutral-affirmative s30x6)
        (author :full-affirmative s30x4)
        (root :modal author)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (s32x16 :full-affirmative s32x)
        (s32x :unspecified s32x9)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :partial-affirmative s32x16)
        (author :full-affirmative s32x16)
        (root :modal author)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x17)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x14)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x12)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x4)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x9)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x2)
        (author :full-affirmative s33x24)
        (root :modal author)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35i2)
        (author :full-affirmative s35x3))
    :coref ((s1s :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4x3)
        (s5x2 :same-entity s6x11)
        (s5m3 :same-entity s6m2)
        (s5c2 :same-entity s6c)
        (s4x3 :same-entity s7x6)
        (s4x2 :same-entity s7x13)
        (s7c :same-entity s8c)
        (s7x13 :same-entity s8x15)
        (s9x14 :same-entity s10x3)
        (s11x31 :same-entity s12x18)
        (s12x18 :same-entity s12x15)
        (s3i4 :same-entity s12i2)
        (s12x15 :same-entity s13x14)
        (s12i2 :same-entity s13i4)
        (s13x14 :same-entity s14x15)
        (s14x15 :same-entity s15x14)
        (s7x5 :same-entity s16x11)
        (s16o3 :same-entity s17o)
        (s16o2 :same-entity s17o2)
        (s18x8 :same-entity s19x14)
        (s7x6 :same-entity s20x11)
        (s21x3 :same-entity s22x27)
        (s21c :same-entity s23c)
        (s24x2 :same-entity s25x13)
        (s3m :same-entity s25p)
        (s25p :same-entity s26m)
        (s25x13 :same-entity s27x14)
        (s24x13 :same-entity s27x10)
        (s17i2 :same-entity s28i4)
        (s8c :same-entity s28c)
        (s27x14 :same-entity s29x8)
        (s1s :same-entity s30x13)
        (s24x20 :same-entity s30x11)
        (s28x12 :same-entity s30x10)
        (s3i8 :same-entity s31i3)
        (s28c :same-entity s31c)
        (s31x2 :same-entity s32x16)
        (s30x10 :same-entity s32x4)
        (s31c :same-entity s32c)
        (s32x12 :same-entity s33x24)
        (s32x4 :same-entity s34x11)
        (s33x3 :same-entity s34x8)
        (s1s :same-entity s35i3)
        (s4x2 :same-entity s35x6)
        (s26m :same-entity s35m)))

### Differences between run 1 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; 竞赛-01 :aspect performance; 设计-01 :aspect performance
  you have, the gold does not: and; and :op1 identity-91; 竞赛-01 :aspect state; 设计-01 :aspect activity; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 形式 :mod 队制
  you have, the gold does not: 有别-01 :ARG0 and; and; and :op1 本季; and :op2 季; 季; 季 :quant 各; 各; 季 :mod 以往; identity-91 :aspect state; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 队制; identity-91 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 担任-01 :ARG0 individual-person; 专栏 :mod 时尚; 取代-01 :ARG1 person; person :name name; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; 评审; 评审 :mod 常座; 常座; identity-91; 指导-02 :ARG0 顾问; 指导-02 ... (3 more)
  you have, the gold does not: 主持人 :possessor 本季; 担任-01 :ARG0 person; person :refer-person 3rd; person :refer-number singular; 总监 :mod 时尚; 取代-01 :ARG1 individual-person; 取代-01 :place 位置; 评审 :part 位置; 取代-01 :temporal 起; 起; 起 :op1 本季; individual-person; individual-person :name name; 指导-01 :ARG0 顾问 ... (3 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔
  you have, the gold does not: 争取-01 :ARG1 头衔
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 50000; 100000; identity-91 :ARG1 销售-01; 销售-01 :aspect performance
  you have, the gold does not: 专访-01 :medium 内页; 内页 :mod 杂志; identity-91 :ARG2 销售-01; 销售-01 :ARG0 设计师; 销售-01 :aspect habitual
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 刊登-01 :ARG0 magazine; 25000
  you have, the gold does not: 刊登-01 :ARG1 magazine; identity-91 :aspect state; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and; and :op1 来到-01; and :op2 告知-01; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 来到-01; consecutive :op2 告知-01; 赛季 :mod 团体; identity-91 :aspect state; consecutive :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :mod 并; 分为-01 :temporal 事先; 分为-01 :aspect performance
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01 :ARG1 为-02; 为-02 :purpose 设计-01; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance
  you have, the gold does not: 须-01 :ARG1 设计-01; 风格 :mod 设计; 设计; 风格 :possessor 设计师; 设计-01 :manner 为-02; 须-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 淘汰-01 :aspect performance; 豁免-01 :aspect state
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; and :op1 侍应服; 侍应服; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女; and :op3 球童服; 球童服; 俱乐部 :topic 社交; 社交 :mod 乒乓 ... (12 more)
  you have, the gold does not: 设计师 :mod 每队; 每队; and :op1 服; 服; 服 :mod 侍应; 侍应; 服 :mod 男; and :op2 服; 服; 服 :mod 侍应; 服 :mod 女; and :op3 服; 服; 服 :mod 球童 ... (12 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; 淘汰-01 :ARG0 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process; and :op3 作为-02; 作为-02; 作为-02 :ARG0 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜; 设计-01 :aspect performance; 作为-02 :ARG1 制服; 制服 :possessor company ... (5 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 淘汰-01 :aspect performance; 豁免-01 :aspect state; 获得-01 :mod 不仅; 不仅; and :op3 作为-01; 作为-01; 作为-01 :ARG1 设计; 设计; 设计 :mod 优胜; 设计 :possessor 优胜者; 作为-01 :ARG2 制服; 制服 :possessor organization ... (5 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 设计师 :part 队; 队; 队 :quant 2; 宣传-01 :ARG1 company; company; company :name name; name :op1 "Surprise"; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name :op1 surprise; surprise ... (14 more)
  you have, the gold does not: 设计师 :mod 两队; 两队; 宣传-01 :ARG1 product; product; product :name name; name :op1 "「"; name :op2 "Surprise"; name :op3 "」"; product :mod 香水; product :possessor individual-person; name :op2 "·"; name :op3 "克隆"; 宣传-01 :aspect performance; 拍摄-01 :ARG1 电视广告 ... (6 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :unit 位; 优胜者 :quant 2; 淘汰-01 :aspect process; 豁免-01 :aspect process; and :op3 and; and :op1 穿-01; 穿-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜 ... (14 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 获得-01 :ARG0 设计师; 设计师; 设计师 :quant 2; 设计师 :unit 位; 设计师 :mod 优胜; 淘汰-01 :aspect performance; 豁免-01 :aspect state; and :op3 穿-01; 穿-01 :ARG1 设计; 设计; 设计 :quant 2; 设计 :unit 款 ... (14 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 设计师 :part 每队; 须-01 :ARG1 作为-01; 作为-01 :ARG1 and; and :op2 素材; 素材 :material 五金; 材料 :place 挑战; 作为-01 :purpose 设计-01; 作为-01 :aspect state
  you have, the gold does not: 设计师 :mod 每队; 须-01 :ARG1 设计-01; 设计-01 :manner 作为-01; 作为-01 :ARG1 素材; 素材 :mod and; and :op2 五金; 材料 :mod 挑战; 作为-01 :aspect performance; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 淘汰-01 :aspect performance; 豁免-01 :aspect state
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; 选择-01 :ARG1 队员; 选择-01 :reason have-mod-91; have-mod-91; have-mod-91 :ARG0 人数; 人数 :part 队; have-mod-91 :ARG2 不均; 不均; consecutive :op2 选择-01
  you have, the gold does not: and :op1 选择-01; 设计师 :possessor organization; 选择-01 :ARG1 加入-01; 选择-01 :reason 不均-00; 不均-00; 不均-00 :ARG0 人数; 人数 :possessor 队; 不均-00 :aspect state; and :op2 选择-01; and
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG1 队员; 队员 :part organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name
  you have, the gold does not: and; and :op1 选择-01; 选择-01 :ARG1 加入-01; organization :part 队员; 加入-01 :aspect performance; and :op2 选择-01; 选择-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计师 :part 每队; 须-01 :ARG1 作为-01; 材料 :place 挑战; 作为-01 :purpose 设计-01; 礼裙 :topic 晚会; 作为-01 :aspect state; 设计师; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师
  you have, the gold does not: 设计师 :mod 每队; 剩下-01 :ARG1 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 设计-01; 礼裙 :mod 晚会; 设计-01 :manner 作为-01; 材料 :mod 挑战; 作为-01 :aspect performance; 拍档 :possessor 设计师; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 不足-01 :ARG2 temporal-quantity; 晚会 :topic 毕业; 展示-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 展示-01 :ARG2 高中生; 投选-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 心爱-01 :ARG1 设计-01; 心爱-01; 心爱-01 :ARG0 高中生; 投选-00 :manner 投票-01; 投票-01 :ARG0 高中生
  you have, the gold does not: 不足-01 :ARG1 temporal-quantity; 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :possessor 设计师; 展示-01 :recipient 高中生; 前往-01 :temporal 晚上; 晚上; 前往-01 :mod 更; 更; 投选-00 :ARG1 设计; 设计 ... (12 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1; ordinal-entity :unit 个; ordinal-entity :range 本季; ordinal-entity :mod 最后; 豁免-01 :aspect process; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 优胜者 :possessor 挑战; 淘汰-01 :place 挑战; 挑战 :quant 1; 挑战 :unit 个; 挑战 :mod 最后; 挑战 :temporal 本季; 淘汰-01 :aspect performance; 豁免-01 :aspect state; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; implicit-predicate :aspect state; 须-01 :ARG1 and; and :op1 为-01; 为-01; 为-01 :ARG0 museum; 为-01 :ARG1 灵感; 为-01 :aspect state; and :op2 运用-01; 运用-01 :ARG1 软件; 软件 :topic 设计-01 ... (10 more)
  you have, the gold does not: 须-01 :ARG1 rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 人; rate-entity-91 :ARG2 队; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 每队; 每队; 须-01 :ARG1 consecutive; consecutive; consecutive :op1 设计-01; 设计-01 :instrument 软件; 软件 :mod 设计-01; 设计-01 :manner 为-02 ... (9 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; 设计师 :part 每队; have-91 :ARG2 预算; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; have-91 :aspect state
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; and :op2 时间; have-91 :mod 并会; 并会
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: monetary-quantity :value 10000
  you have, the gold does not: monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; and :op2 协助-02; 助手 :topic 缝纫; have-reason-91 :ARG1 协助-02; have-reason-91; have-reason-91 :ARG2 identity-91; 赛季 :manner 团体 ... (7 more)
  you have, the gold does not: and :op1 but-91; but-91; but-91 :ARG1 告知-01; 告知-01 :ARG1 设计师; 剩下-01 :ARG1 设计师; 告知-01 :ARG2 进行-04; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式; identity-91 :ARG2 队制; 进行-04 :temporal 起; 进行-04 :polarity -; but-91 :ARG2 协助-02; 助手 :mod 缝纫 ... (9 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and :op1 设计-01; 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; 挑战; 挑战 :mod 本次; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity
  you have, the gold does not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :mod 本次; 挑战-00 :ARG1 本次; 挑战-00; 须-01 :ARG1 设计-01; 封面 :mod 杂志; 设计-01 :affectee magazine; magazine; magazine :name name; 须-01 :aspect state; identity-91 :ARG1 预算; identity-91 ... (6 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and :op2 刊载-01; 刊载-01; 刊载-01 :ARG0 封面; 封面 :part magazine; name :op2 "美国版"; magazine :time date-entity; 刊载-01 :ARG1 穿-01; 刊载-01 :aspect performance
  you have, the gold does not: and :op2 刊登-01; 刊登-01; 刊登-01 :ARG1 封面; magazine :part 封面; magazine :mod 美国版; 美国版; magazine :mod 号; 号; 号 :temporal date-entity; 刊登-01 :ARG2 设计; 刊登-01 :aspect performance
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; 助手 :topic 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and; and :op1 汲取-01; and :op2 设计-01; 时装 :manner 定制
  you have, the gold does not: 助手 :mod 缝纫; 助手 :possessor 设计师; identity-91 :ARG1 时尚之都; identity-91; identity-91 :ARG2 and; identity-91 :aspect state; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :mod 定制; 前往-01 :manner 分别; 分别; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 挑战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; name :op1 "纽约市"; 留-01 :mod 却; 留-01 :aspect state; identity-91 :mod 同样
  you have, the gold does not: 淘汰-01 :temporal 挑战; 挑战 :mod 上场; 上场; 给予-01 :aspect performance; identity-91 :ARG1 机会; 运用-01 :temporal 挑战; 挑战; 运用-01 :mod 同样; name :op1 "纽约"; 留-01 :aspect performance; 须-01 :mod 却
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; ordinal-entity :unit 场; 设计师 :ARG1 晋身-00; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 挑战 :quant 1; 挑战 :unit 场; 挑战 :mod 最后; 挑战 :temporal 本季; 晋身-00 :ARG0 设计师; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 剩下-01 :ARG0 设计师; 系列 :topic 秋装; 设计-01 :range 内; temporal-quantity :unit 月; 月; and :op2 拜访-01; 拜访-01 :temporal 期间; 工作-01 :ARG0 设计师; and :op3 指导-01; 指导-01; 指导-01 :ARG0 individual-person; 指导-01 :ARG1 设计师; 指导-01 :temporal 期间; 指导-01 :manner 亲自 ... (4 more)
  you have, the gold does not: 剩下-01 :ARG1 设计师; 系列 :mod 秋装; 运用-01 :temporal 内; temporal-quantity :unit 个月; 个月; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; and :op2 指导-02; 指导-02; 指导-02 :ARG0 individual-person; 指导-02 :ARG1 设计师; 指导-02 :aspect performance ... (11 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列; include-91 :aspect state; 设计-01 :aspect performance; 展示-00 :ARG2 评审 ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 系列 :part 设计; 展示-01 :recipient 评审; 展示-01 :aspect performance; 须-01 :reason 晋身-00; 晋身-00 :mod 只 ... (4 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01 :ARG1 and; and :op1 运用-01; 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣 ... (21 more)
  you have, the gold does not: 须-01 :ARG1 consecutive; consecutive; consecutive :op1 运用-01; 剩下-01 :ARG1 时间; 剩下-01; 剩下-01 :aspect state; 运用-01 :purpose 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :mod 准备; 准备; 工作 :topic 系列; 系列 :mod 时装周 ... (15 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 冠军 :mod 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其
  you have, the gold does not: 冠军 :temporal 本季; 选出-01 :medium 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 系列 :part 优缺点; 系列 :possessor implicit-argument; implicit-argument; 选出-01 :mod 并; 并
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity :unit 季; 设计师 :part implicit-argument; 编辑 :topic 时尚
  you have, the gold does not: 回顾-01 :ARG1 季; 季 :ord ordinal-entity; 季 :part 设计师; 编辑 :mod 时尚
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 首播-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 提供-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative 提供-01(s5)); (author :full-affirmative identity-91(s5)); (author :full-affirmative 设计-01(s5)); (author :full-affirmative identity-91(s5)); (得到-01(s6) :overlap 刊登-01(s6)); (得到-01(s6) :overlap 提供-01(s6)); (author :full-affirmative 胜出-01(s6)); (author :full-affirmative 刊登-01(s6)) ... (285 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (date-entity(s1) :contained 首播-01(s1)); (首播-01(s1) :overlap identity-91(s1)); (document-creation-time :before 进行-04(s2)); (进行-04(s2) :overlap 有别-01(s2)); (进行-04(s2) :overlap identity-91(s2)); (author :full-affirmative identity-91(s2)); (identity-91(s3) :overlap 取代-01(s3)); (identity-91(s3) :overlap identity-91(s3)); (设计师(s3) :same-entity 设计师(s4)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :before 分为-01(s7)); (author :full-affirmative 分为-01(s7)); (须-01(s8) :overlap 设计-01(s8)); (author :full-affirmative 设计师(s8)); (设计师(s8) :full-affirmative 须-01(s8)); (须-01(s8) :unspecified 设计-01(s8)); (author :neutral-affirmative 代表-01(s8)); (have-91(s9) :overlap 获得-01(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative 获得-01(s9)); (设计师(s8) :same-entity 设计师(s9)); (author :full-affirmative 设计师(s10)); (设计师(s10) :full-affirmative 须-01(s10)); (须-01(s10) :unspecified 设计-01(s10)); (have-91(s11) :overlap 获得-01(s11)); (have-91(s11) :overlap 作为-01(s11)); (author :full-affirmative have-91(s11)) ... (52 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; 竞赛-01 :aspect performance; 设计-01 :aspect performance
  you have, the gold does not: and; and :op1 identity-91; 竞赛-01 :aspect state; 设计-01 :aspect process; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: 有别-01 :ARG0 本季; 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; identity-91 :ARG1 本季; 形式 :mod 队制
  you have, the gold does not: 有别-01 :ARG0 季; 季; 季 :mod 本; 本; 有别-01 :companion 季; 季; 季 :mod 以往; 季 :quant 各; 各; identity-91 :ARG1 季; identity-91 :aspect state; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 队制 ... (1 more)
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 本季; 担任-01 :ARG0 individual-person; 专栏 :mod 时尚; 担任-01 :aspect performance; 取代-01 :ARG0 设计师; 取代-01 :ARG1 person; person :name name; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; identity-91; 指导-02 :ARG0 顾问; 指导-02 ... (3 more)
  you have, the gold does not: 主持人 :possessor 季; 季; 季 :mod 本; 本; 担任-01 :ARG0 person; person :refer-person 3rd; person :refer-number singular; 总监 :mod 时尚; 担任-01 :aspect state; 取代-01 :ARG1 individual-person; 取代-01 :ARG2 设计师; 取代-01 :place 位置; 位置 :part 评审; 取代-01 :temporal 起 ... (7 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔; 头衔 :mod 冠军; 争取-01 :temporal 本季; 本季
  you have, the gold does not: 争取-01 :ARG1 头衔; 头衔 :possessor 冠军; 争取-01 :temporal 季; 季; 季 :mod 本; 本
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 得到-01; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; and; 价值-01 :ARG0 and; 价值-01; 价值-01 :ARG1 monetary-quantity; 50000; 价值-01 :aspect state; identity-91 :ARG1 创业金; identity-91 :ARG2 monetary-quantity; 100000; and :op2 获得-01 ... (3 more)
  you have, the gold does not: 专访-01 :place 内页; have-value-91 :ARG1 and; have-value-91; have-value-91 :ARG2 monetary-quantity; have-value-91 :ARG1 创业金; have-value-91; have-value-91 :ARG2 monetary-quantity; and :op5 获得-01; identity-91 :ARG2 销售-01; 销售-01 :ARG0 设计师
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 胜出-01 :ARG0 模特儿; 胜出-01; 胜出-01 :companion 设计师; 胜出-01 :aspect performance; 刊登-01 :ARG0 magazine; 25000
  you have, the gold does not: 胜出-00 :ARG0 模特儿; 胜出-00; 胜出-00 :companion 设计师; 胜出-00 :aspect performance; 刊登-01 :ARG1 magazine; identity-91 :aspect state; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and; and :op1 来到-01; and :op2 告知-01; identity-91 :ARG1 本季; 本季; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 并 ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 来到-01; consecutive :op2 告知-01; identity-91 :ARG1 季; 季; 季 :mod 本; 本; 赛季 :mod 团体; identity-91 :aspect state; consecutive :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队 ... (2 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01 :ARG1 为-02; 为-02 :purpose 设计-01; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance
  you have, the gold does not: 须-01 :ARG1 设计-01; 风格 :mod 设计; 设计; 风格 :possessor 设计师; 设计-01 :manner 为-02; 须-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 淘汰-01 :aspect performance; 豁免-01 :aspect state
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; and :op1 侍应服; 侍应服; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女; and :op3 球童服; 球童服; 俱乐部 :topic 社交; 社交 :mod 乒乓 ... (1 more)
  you have, the gold does not: 设计师 :mod 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; identity-91 :aspect state; and :op2 包含-01; and :op1 服; 服; 服 :mod 男; 服 :mod 女; 服 :mod 侍应; 侍应; and :op2 服; 服 ... (3 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; 淘汰-01 :ARG0 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process; and :op3 作为-02; 作为-02; 作为-02 :ARG0 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜; 设计-01 :aspect performance; 作为-02 :ARG1 制服; 制服 :possessor company ... (4 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 淘汰-01 :aspect performance; 豁免-01 :aspect state; 获得-01 :mod 不仅; 不仅; and :op3 作为-01; 作为-01; 作为-01 :ARG1 设计; 设计; 设计 :mod 优胜; 设计 :possessor 优胜者; 作为-01 :ARG2 制服; 制服 :possessor organization ... (4 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 设计师 :part 队; 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name :op1 surprise; surprise; 品牌 :topic 香水; 品牌 :possessor individual-person; 宣传-01 :aspect process ... (14 more)
  you have, the gold does not: 设计师 :mod 队; 宣传-01 :ARG1 product; product; product :name name; product :mod 香水品牌; 香水品牌; 宣传-01 :aspect performance; name :op2 "·"; name :op3 "克隆"; 拍摄-01 :ARG1 电视广告; 电视广告; 拍摄-01 :aspect performance; 发布会 :mod 香水; 出席-01 :aspect performance ... (2 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :unit 位; 优胜者 :quant 2; 淘汰-01 :aspect process; 豁免-01 :aspect process; and :op3 and; and :op1 穿-01; 穿-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜 ... (13 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 获得-01 :ARG0 设计师; 设计师; 设计师 :quant 2; 设计师 :unit 位; 设计师 :mod 优胜; 淘汰-01 :aspect performance; 豁免-01 :aspect state; and :op3 穿-01; 穿-01 :ARG1 设计; 设计; 设计 :quant 2; 设计 :unit 款 ... (13 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 设计师 :part 每队; 须-01 :ARG1 作为-01; 素材 :material 五金; 材料 :place 挑战; 作为-01 :purpose 设计-01; 作为-01 :aspect state
  you have, the gold does not: 设计师 :mod 每队; 须-01 :ARG1 设计-01; 设计-01 :manner 作为-01; 作为-01 :ARG0 设计师; 素材 :mod 五金; 材料 :possessor 挑战; 作为-01 :aspect performance; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 设计师 :part 每队; have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; 淘汰-01 :aspect performance; 豁免-01 :aspect state
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; organization; organization :name name; 选择-01 :ARG1 队员; organization :part 队员; organization; organization :name name; 加入-01 :ARG1 organization; 选择-01 :reason have-mod-91; have-mod-91; have-mod-91 :ARG0 人数; 人数 :part 队 ... (4 more)
  you have, the gold does not: and :op1 选择-01; social-group :part 设计师; social-group; social-group :name name; 选择-01 :ARG1 加入-01; social-group :part 队员; social-group; social-group :name name; 加入-01 :ARG1 social-group; have-reason-91 :ARG1 选择-01; have-reason-91; have-reason-91 :ARG2 不均-01; 不均-01; 不均-01 :ARG0 人数 ... (5 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person ... (1 more)
  you have, the gold does not: and; and :op1 选择-01; 选择-01 :ARG0 social-group; social-group; social-group :name name; 选择-01 :ARG1 加入-01; social-group :part 队员; social-group; social-group :name name; 加入-01 :ARG1 social-group; 加入-01 :aspect performance; and :op2 选择-01; 选择-01 :ARG0 person; person ... (5 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计师 :part 每队; 须-01 :ARG1 作为-01; 材料 :place 挑战; 作为-01 :purpose 设计-01; 礼裙 :topic 晚会; 晚会 :mod 毕业; 作为-01 :aspect state; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师
  you have, the gold does not: 设计师 :mod 每队; 须-01 :ARG1 设计-01; 礼裙 :mod 毕业; 礼裙 :mod 晚会; 设计-01 :manner 作为-01; 作为-01 :ARG0 设计师; 材料 :possessor 挑战; 作为-01 :aspect performance; 剩下-01 :ARG1 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 不足-01 :ARG2 temporal-quantity; 晚会 :topic 毕业; 晚会 :place 学校; 学校; 学校 :mod 某; 某; 展示-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 展示-01 :ARG2 高中生; and :op3 投选-00; 投选-00; 投选-00 :ARG0 高中生; 投选-00 :ARG1 设计-01 ... (8 more)
  you have, the gold does not: 不足-01 :ARG1 temporal-quantity; 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 晚会 :place school; school; school :name name; name; name :op1 "某学校"; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :possessor 设计师; 展示-01 :recipient 高中生; 前往-01 :temporal 晚上 ... (22 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1; ordinal-entity :unit 个; ordinal-entity :range 本季; 本季; ordinal-entity :mod 最后; 豁免-01 :aspect process; 获得-01 :aspect state ... (1 more)
  you have, the gold does not: 优胜者 :possessor 挑战; 淘汰-01 :place 挑战; 挑战 :mod 最后; 挑战 :quant 1; 挑战 :unit 个; 季 :part 挑战; 季; 季 :mod 本; 本; 淘汰-01 :aspect performance; 豁免-01 :aspect state; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; implicit-predicate :aspect state; and :op2 须-01; 须-01; 须-01 :ARG1 and; and :op1 为-01; 为-01; 为-01 :ARG0 museum; 为-01 :ARG1 灵感; 为-01 :aspect state; 软件 :topic 设计-01 ... (10 more)
  you have, the gold does not: 须-01 :ARG1 设计-01; 设计-01 :manner 队; 队 :mod 人; 设计-01 :manner 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :aspect state; 设计-01 :manner 运用-01; 软件 :mod 布料; 软件 :mod 设计; 设计; 布料 :possessor 设计师; 运用-01 :mod 并 ... (1 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; 设计师 :part 每队; have-91 :ARG2 预算; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; have-91 :aspect state
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; and :op2 时间; have-91 :mod 并; 并
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: and :op1 计算机; 计算机 :mod 笔记本; 计算机 :quant 1; 计算机 :unit 部; monetary-quantity :value 10000
  you have, the gold does not: and :op1 笔记本; 笔记本 :quant 1; 笔记本 :unit 部; 笔记本 :mod 计算机; monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; and :op2 协助-02; 助手 :topic 缝纫; 协助-02 :place 挑战; have-reason-91 :ARG1 协助-02; identity-91 :ARG1 本季; 本季 ... (6 more)
  you have, the gold does not: and :op1 告知-01; 告知-01 :ARG1 设计师; 剩下-01 :ARG1 设计师; 告知-01 :ARG2 进行-04; 进行-04 :polarity -; 进行-04 :temporal 起; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式; identity-91 :ARG2 队制; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 助手 ... (18 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and :op1 设计-01; 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity
  you have, the gold does not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 设计-01; 时装 :mod 杂志; 设计-01 :affectee magazine; magazine; magazine :name name; 须-01 :place 挑战; 须-01 :aspect state; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state ... (4 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and :op2 刊载-01; 刊载-01; 刊载-01 :ARG0 封面; 封面 :part magazine; name :op2 "美国版"; magazine :time date-entity; 刊载-01 :ARG1 穿-01; 刊载-01 :aspect performance
  you have, the gold does not: and :op2 刊登-01; 刊登-01; 刊登-01 :ARG1 封面; magazine :part 封面; magazine :mod 美国版; 美国版; magazine :mod 号; 号; 号 :temporal date-entity; 刊登-01 :ARG2 设计; 刊登-01 :aspect performance
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; 助手 :topic 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and; and :op1 汲取-01; and :op2 设计-01; 时装 :manner 定制
  you have, the gold does not: 助手 :mod 缝纫; 助手 :possessor 设计师; identity-91 :ARG1 时尚之都; identity-91; identity-91 :ARG2 and; identity-91 :aspect state; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :mod 定制; 前往-01 :mod 分别; 分别; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 挑战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; 须-01 :ARG0 individual-person; 须-01 :ARG1 留-01; 留-01; 留-01 :ARG0 individual-person; 留-01 :ARG1 city; 留-01 :mod 却; 留-01 :purpose 找寻-01; 找寻-01 :ARG0 individual-person; 留-01 :aspect state; identity-91 :mod 同样
  you have, the gold does not: 淘汰-01 :temporal 挑战; 挑战 :mod 上场; 上场; 给予-01 :aspect performance; identity-91 :ARG1 机会; 运用-01 :place 挑战; 挑战; 运用-01 :mod 同样; 须-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 须-01 :ARG1 留在-01; 留在-01 ... (6 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; ordinal-entity :unit 场; 设计师 :ARG1 晋身-00; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 挑战 :quant 1; 挑战 :unit 场; 挑战 :mod 最后; 季 :part 挑战; 季; 季 :mod 本; 本; 晋身-00 :ARG0 设计师; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 剩下-01 :ARG0 设计师; 须-01 :ARG1 运用-01; 运用-01 :purpose 设计-01; 系列 :topic 秋装; 设计-01 :range 内; 内; 内 :op1 temporal-quantity; temporal-quantity :unit 月; 月; and :op2 拜访-01; 拜访-01 :aspect performance; 期间 :op1 工作-01; 工作-01; 工作-01 :ARG0 设计师 ... (8 more)
  you have, the gold does not: 剩下-01 :ARG1 设计师; 须-01 :ARG1 设计-01; 系列 :mod 秋装; 设计-01 :manner 运用-01; 设计-01 :duration temporal-quantity; temporal-quantity :unit 个月; 个月; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; 期间 :op1 工作; 工作; 拜访-01 :mod 并 ... (16 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列; include-91 :aspect state; 设计-01 :aspect performance; 展示-00 :ARG2 评审 ... (7 more)
  you have, the gold does not: 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 系列 :part 设计; 展示-01 :recipient 评审; 展示-01 :temporal 后; 展示-01 :aspect performance; 晋身-00 :mod 只有; 晋身-00 :aspect state; 须-01 :aspect state ... (2 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01 :ARG1 and; and :op1 运用-01; 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣 ... (20 more)
  you have, the gold does not: 须-01 :ARG1 consecutive; consecutive; consecutive :op1 运用-01; 剩下-01 :ARG1 时间; 剩下-01; 剩下-01 :aspect state; 运用-01 :purpose 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :mod 准备; 准备; 工作 :topic 系列; 系列 :mod 最后 ... (15 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 冠军 :mod 本季; 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 选出-01 :temporal 最后
  you have, the gold does not: and :op1 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :possessor 系列; 点出-01 :temporal 最后; and :op2 选出-01; 冠军 :mod 季; 季; 季 :mod 本; 本; 选出-01 :mod 并; 并
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 回顾-01 :ARG0 设计师; 设计师 :part implicit-argument; 往事 :mod 本季; 本季; 回顾-01 :companion 编辑; 编辑 :topic 时尚; 回顾-01 :aspect performance
  you have, the gold does not: 回顾-01 :ARG1 季; 季 :ord ordinal-entity; 季; 季 :part 设计师; 回顾-01 :aspect state; 回顾-01 :ARG0 and; and; and :op1 设计师; and :op2 编辑; 编辑 :mod 时尚; 往事 :mod 季; 季; 季 :mod 本; 本
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (本季(s3) :same-entity 本季(s4)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative identity-91(s5)); (author :full-affirmative 销售-01(s5)); (author :full-affirmative identity-91(s5)); (得到-01(s6) :overlap 刊登-01(s6)); (得到-01(s6) :overlap 提供-01(s6)); (author :full-affirmative 胜出-01(s6)); (设计师(s5) :same-entity 设计师(s6)); (来到-01(s7) :overlap 告知-01(s7)); (告知-01(s7) :before 分-01(s7)) ... (274 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (document-creation-time :before date-entity(s1)); (首播-01(s1) :overlap identity-91(s1)); (document-creation-time :before 进行-04(s2)); (进行-04(s2) :overlap 有别-01(s2)); (进行-04(s2) :overlap identity-91(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :before 担任-01(s3)); (担任-01(s3) :overlap identity-91(s3)); (担任-01(s3) :overlap identity-91(s3)); (author :neutral-affirmative 专访-01(s5)); (author :neutral-affirmative 销售-01(s5)); (author :full-affirmative identity-91(s6)); (author :full-affirmative 胜出-00(s6)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :before 分为-01(s7)); (author :full-affirmative identity-91(s7)); (author :full-affirmative 分为-01(s7)); (须-01(s8) :overlap 设计-01(s8)); (author :full-affirmative 设计师(s8)); (设计师(s8) :full-affirmative 须-01(s8)); (须-01(s8) :unspecified 设计-01(s8)); (author :neutral-affirmative 代表-01(s8)); (have-91(s9) :overlap 获得-01(s9)); (author :full-affirmative have-91(s9)); (have-91(s9) :unspecified 完成-01(s9)); (author :full-affirmative 获得-01(s9)); (author :full-affirmative 豁免-01(s9)) ... (117 more)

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
