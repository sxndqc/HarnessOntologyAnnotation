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

## Edits so far (most recent last)

- applied add: Both runs guessed these senses, split or merged these nodes, and mistyped them
- applied add: Both runs wrote :mod 每队 in every sentence; gold has :part
- applied add: Both runs inverted head and manner in s8, s14, s18
- applied add: Both runs used identity-91 for a plain modifier of 形式
- applied add: Both runs used quant/mod for last-in-range; run 2 split 本季
- applied add: Both runs made 加入-01 the ARG1 of 选择 in s16, s17
- applied modify: Both runs gave performance/state to 淘汰/豁免 and dropped 淘汰's ARG1
- applied add: Both runs used :mod where the gold has :topic
- applied add: Both runs swapped the verb and used identity-91 for an enumeration
- applied add: Both runs split s1 with and and made the country ARG0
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

The practice material is given to you in 11 parts; this is part 9. The current notes already hold what you wrote from the earlier parts.

## Practice document 16 (zh-t0004)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播放 。
2	在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有 很重 的 戏份 。
3	这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， 众人 成功 阻止 戴 立克 的 阴谋 。
4	这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。
5	上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。
6	然而 ， 中央公园 出现 大量 失踪人口 。
7	在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。
8	为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。
9	他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。
10	格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ， 故 极力 提倡 将 人类 与 戴 立克 二 合为 一 。
11	为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。
12	博士 不 同意 ， 利用 协助 众人 逃走 。
13	回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。
14	不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。
15	格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮 的 惯性 。
16	博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。
17	此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的 接收器 ， 以待 耀斑 最 活跃 之 时 ， 即 十多分钟 后 ， 这些 人类 能会 变成 戴 立克 人 。
18	这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。
19	原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了 手脚 ， 使得 人类 会 直接 变成 戴 立克 。
20	同时 ， 他们 还 制伏 格拉斯 。
21	另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。
22	博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。
23	此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。
24	不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。
25	博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。
26	戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。
27	戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。
28	原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。
29	戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。
30	在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。
31	这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。
32	而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。
33	这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对手 正是 戴 立克 。
34	另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次 相遇 之 事 。
35	《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。
36	同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与 过 凡 有关 的 剧集 能够 吸引 观众 的 目光 。
37	为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 萧条 为 时代背景 。
38	这集 的 初稿 与 最终 的 剧本 有 不少 出入 。
39	比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风格 与 剧情 不 相符 ， 故雷娜 最终 将 背景 改为 胡佛 村 。
40	此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。
41	这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。
42	尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。
43	其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。
44	虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。
45	比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是 错 的 。
46	此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。
47	这集 的 拍摄 过程 遇到 一些 障碍 。
48	首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自由 神像 之下 。
49	然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。
50	为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。
51	还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。
52	《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排行榜 名列 第 7 。
53	在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。
54	《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化学 反应 、 猪 奴隶 的 化妆 以及 戴 立克 的 人性 化 ， 但 同时 直言 这集 有 「 太 多 不合理 的 地方 」 ， 令 这集 打 大 折扣 。
55	娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， 他 对 戴 立克 为何 把 人们 变成 猪 奴隶 表示 不解 ， 并 认为 1930 年代 的 纽约 种族歧视 严重 ， 故 身为 黑人 的 罗所门 不太可能 成为 胡佛 村 的 领袖 。
56	《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。
57	在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员 是 一件 有趣 的 事 ， 又 赞许 。
58	尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 深度 不足 。
59	总括 而言 ， 他 不 太 满意 这集 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1e1 / and
    :op1 (s1e2 / identity-91
        :ARG1 (s1x1 / show
            :name (s1n1 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :ARG2 (s1x2 / 集
            :ord (s1x3 / ordinal-entity :value 5)
            :part (s1x4 / 系列
                :ord (s1x5 / ordinal-entity :value 3)
                :part (s1x6 / show
                    :name (s1n2 / name :op1 "异世" :op2 "奇人")
                    :ARG1-of (s1e3 / identity-91
                        :ARG2 (s1x7 / 电视剧
                            :topic (s1x8 / 科幻)
                            :place (s1x9 / country
                                :name (s1n3 / name :op1 "英国")))
                        :aspect state))))
        :aspect state)
    :op2 (s1e4 / 播放-01
        :ARG0 (s1x10 / broadcast-program
            :name (s1n4 / name :op1 "BBC" :op2 "One"))
        :ARG1 s1x1
        :temporal (s1x11 / date-entity :year 2007 :month 4 :day 28)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2e1 / have-91
    :ARG1 (s2x1 / 人
        :ARG0-of (s2e2 / 出演-00
            :ARG1 (s2x2 / individual-person
                :name (s2n1 / name :op1 "格拉斯")
                :ARG1-of (s2e3 / identity-91
                    :ARG2 (s2x3 / 人
                        :mod (s2x4 / ethnic-group
                            :name (s2n2 / name :op1 "戴" :op2 "立克"))
                    )
                    :aspect state))
            :aspect performance))
    :ARG2 (s2x5 / 戏份
        :mod (s2x6 / 很重))
    :mod (s2x7 / 也)
    :topic (s2x8 / 演员)
    :ARG1-of (s2e4 / subtract-91
        :ARG2 (s2e5 / and
            :op1 (s2e6 / 饰演-01
                :ARG0 (s2x9 / individual-person
                    :name (s2n3 / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
                :ARG1 (s2x10 / 博士)
                :mod (s2x11 / 固有)
                :aspect state)
            :op2 (s2e7 / 扮演-01
                :ARG0 (s2x12 / individual-person
                    :name (s2n4 / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
                :ARG1 (s2x13 / individual-person
                    :name (s2n5 / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
                :aspect state))
        :aspect state)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3e1 / and
    :op1 (s3e2 / 继承-01
        :ARG0 (s3x1 / 集
            :mod (s3x2 / 这))
        :ARG1 (s3x3 / show
            :name (s3n1 / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿"))
        :aspect state)
    :op2 (s3e3 / 讲述-01
        :ARG0 s3x1
        :ARG1 (s3e4 / consecutive
            :op1 (s3e5 / 试图-01
                :ARG0 (s3x4 / ethnic-group
                    :name (s3n2 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s3e6 / 改造-01
                    :ARG0 s3x4
                    :ARG1 (s3x5 / 人类
                        :quant (s3x6 / 所有))
                    :ARG2 (s3x7 / 同类
                        :possessor s3x4)
                    :path (s3x8 / building
                        :name (s3n3 / name :op1 "帝国大厦"))
                    :aspect performance)
                :aspect performance)
            :op2 (s3e7 / 阻止-01
                :ARG0 (s3x9 / 人
                    :quant (s3x10 / 众))
                :ARG1 (s3x11 / 阴谋
                    :possessor s3x4)
                :mod (s3x12 / 成功)
                :manner (s3e8 / 合作-01
                    :ARG0 (s3x13 / and
                        :op1 (s3x14 / 博士)
                        :op2 (s3x15 / individual-person
                            :name (s3n4 / name :op1 "琼斯")))
                    :aspect performance)
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4e1 / and
    :op1 (s4e2 / 吸引-02
        :ARG0 (s4x1 / 集
            :mod (s4x2 / 这))
        :ARG1 (s4x3 / 人
            :quant 6970000)
        :ARG2 (s4e3 / 收看-01
            :ARG0 s4x3
            :ARG1 s4x1
            :aspect performance)
        :temporal (s4x4 / 最终)
        :mod (s4x5 / 共)
        :aspect performance)
    :op2 (s4e4 / 为主-01
        :ARG0 (s4x6 / 评价-02
            :aspect state)
        :ARG1 (s4x7 / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5e1 / 提到-01
    :ARG0 (s5x1 / 集
        :mod (s5x2 / 上))
    :ARG1 (s5e2 / 到-01
        :ARG0 (s5x3 / and
            :op1 (s5x4 / 博士)
            :op2 (s5x5 / individual-person
                :name (s5n1 / name :op1 "琼斯")))
        :ARG1 (s5x6 / city
            :name (s5n2 / name :op1 "纽约")
            :temporal (s5x7 / date-entity :year 1930))
        :purpose (s5e3 / 见证-01
            :ARG0 s5x3
            :ARG1 (s5e4 / 落成-01
                :ARG0 (s5x8 / building
                    :name (s5n3 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6e1 / but-91
    :ARG1 (s6e2 / 出现-01
        :ARG0 (s6x1 / park
            :name (s6n1 / name :op1 "中央公园"))
        :ARG1 (s6x2 / 人口
            :quant (s6x3 / 大量)
            :ARG0-of (s6e3 / 失踪-01
                :aspect performance))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7e1 / 发现-01
    :ARG0 (s7x1 / 博士)
    :ARG1 (s7e2 / and
        :op1 (s7e3 / 余下-01
            :ARG1 (s7x2 / 人
                :quant 4
                :refer-person 3rd
                :refer-number plural)
            :mod (s7x3 / 仅)
            :temporal (s7x4 / 后
                :op1 (s7x5 / show
                    :name (s7n1 / name :op1 "背水一战")))
            :aspect state)
        :op2 (s7e4 / 逃亡-01
            :ARG0 s7x2
            :ARG1 (s7x6 / 时代
                :mod (s7x7 / 这))
            :aspect performance))
    :temporal (s7x8 / 后
        :op1 (s7e5 / 查明-01
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8e1 / consecutive
    :op1 (s8e2 / 掳走-01
        :ARG0 (s8x1 / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8x2 / 人类)
        :aspect performance)
    :op2 (s8e3 / 合成-01
        :ARG0 s8x1
        :ARG1 (s8x3 / 人
            :ARG0-of (s8e4 / 具-01
                :ARG1 (s8x4 / 智慧)
                :aspect state))
        :ARG2 (s8x5 / 人
            :mod (s8x6 / ethnic-group
                :name (s8n1 / name :op1 "戴" :op2 "立克")))
        :aspect performance)
    :purpose (s8e5 / 壮大-01
        :ARG0 s8x1
        :ARG1 (s8x7 / 势力
            :possessor s8x1)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9e1 / consecutive
    :op1 (s9e2 / 改造-01
        :ARG0 (s9x1 / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s9x2 / individual-person
            :name (s9n1 / name :op1 "格拉斯")
            :ARG1-of (s9e3 / identity-91
                :ARG2 (s9x3 / 人类
                    :ord (s9x4 / ordinal-entity :value 1 :unit (s9x5 / 名)))
                :aspect state)
            :ARG1-of (s9e4 / identity-91
                :ARG2 (s9x6 / 富商)
                :aspect state))
        :ARG2 (s9x7 / 人
            :mod (s9x8 / ethnic-group
                :name (s9n2 / name :op1 "戴" :op2 "立克")))
        :mod (s9x9 / 已)
        :mod (s9x10 / 成功)
        :aspect performance)
    :op2 (s9e5 / 推举-01
        :ARG0 s9x1
        :ARG1 s9x2
        :ARG2 (s9x11 / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10e1 / consecutive
    :op1 (s10e2 / 称-02
        :ARG0 (s10x1 / individual-person
            :name (s10n1 / name :op1 "格拉斯"))
        :ARG1 (s10e3 / 感觉-01
            :ARG0 s10x1
            :ARG1 (s10x2 / 体验
                :mod (s10x3 / 前所未有)
                :ARG1-of (s10e4 / identity-91
                    :ARG2 (s10x4 / 感情)
                    :aspect state))
            :temporal (s10x5 / 后
                :op1 (s10e5 / 当上-01
                    :ARG0 s10x1
                    :ARG1 (s10x6 / 人
                        :mod (s10x7 / ethnic-group
                            :name (s10n2 / name :op1 "戴" :op2 "立克")))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10e6 / 认为-01
        :ARG0 s10x1
        :ARG1 (s10e7 / 拥有-01
            :ARG0 (s10x8 / ethnic-group
                :name (s10n3 / name :op1 "戴" :op2 "立克"))
            :ARG1 s10x4
            :purpose (s10e8 / 进步-01
                :ARG0 s10x8
                :mod (s10x9 / 真正)
                :aspect process)
            :aspect state)
        :aspect state)
    :op3 (s10e9 / 提倡-01
        :ARG0 s10x1
        :ARG1 (s10e10 / 合为一-00
            :ARG1 (s10x10 / and
                :op1 (s10x11 / 人类)
                :op2 s10x8)
            :aspect performance)
        :manner (s10x12 / 极力)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11e1 / 打算-01
    :ARG0 (s11x1 / individual-person
        :name (s11n1 / name :op1 "格拉斯"))
    :ARG1 (s11e2 / 合成-01
        :ARG0 s11x1
        :ARG1 (s11x2 / 人
            :example (s11x3 / and
                :op1 (s11x4 / individual-person
                    :name (s11n2 / name :op1 "琼斯"))
                :op2 (s11x5 / 等)))
        :ARG2 (s11x6 / 人
            :mod (s11x7 / ethnic-group
                :name (s11n3 / name :op1 "戴" :op2 "立克")))
        :aspect performance)
    :reason (s11x8 / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12e1 / consecutive
    :op1 (s12e2 / 同意-01
        :ARG0 (s12x1 / 博士)
        :polarity -
        :aspect state)
    :op2 (s12e3 / 利用-01
        :ARG0 s12x1
        :ARG1 (s12e4 / 协助-02
            :ARG0 s12x1
            :ARG1 (s12x2 / 人
                :quant (s12x3 / 众))
            :ARG2 (s12e5 / 逃走-01
                :ARG0 s12x2
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13e1 / but-91
    :ARG1 (s13e2 / consecutive
        :op1 (s13e3 / 回到-01
            :ARG0 (s13x1 / and
                :op1 (s13x2 / 博士)
                :op2 (s13x3 / individual-person
                    :name (s13n1 / name :op1 "琼斯")))
            :ARG1 (s13x4 / city-district
                :name (s13n2 / name :op1 "胡佛" :op2 "村"))
            :aspect performance)
        :op2 (s13e4 / 告诉-01
            :ARG0 s13x1
            :ARG1 (s13e5 / 发动-01
                :ARG0 (s13x5 / ethnic-group
                    :name (s13n3 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s13e6 / 袭击-01
                    :quant 1
                    :unit (s13x6 / 场)
                    :aspect performance)
                :aspect performance)
            :ARG2 (s13x7 / individual-person
                :name (s13n4 / name :op1 "所罗门"))
            :aspect performance))
    :ARG2 (s13e7 / 认为-01
        :ARG0 s13x7
        :ARG1 (s13e8 / 化解-01
            :ARG0 s13x7
            :ARG1 (s13x8 / 危机
                :mod (s13x9 / 这场))
            :manner (s13e9 / 谈判-01
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14e1 / contrast-91
    :op1 (s14e2 / 杀害-01
        :ARG0 (s14x1 / ethnic-group
            :name (s14n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14x2 / person
            :refer-person 3rd
            :refer-number singular)
        :mod (s14x3 / 也)
        :mod (s14x4 / 不料)
        :aspect performance)
    :op2 (s14e3 / 带到-01
        :ARG0 (s14x5 / 戴立克
            :mod (s14x6 / 一众))
        :ARG1 (s14x7 / 博士)
        :ARG2 (s14x8 / 实验室
            :quant 1
            :unit (s14x9 / 个)
            :part-of (s14x10 / building
                :name (s14n2 / name :op1 "帝国大厦")))
        :cause (s14x11 / 指令
            :possessor (s14x12 / individual-person
                :name (s14n3 / name :op1 "格拉斯")))
        :mod (s14x13 / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15e1 / consecutive
    :op1 (s15e2 / 继续-01
        :ARG1 (s15e3 / 游说-01
            :ARG0 (s15x1 / individual-person
                :name (s15n1 / name :op1 "格拉斯"))
            :ARG1 (s15x2 / 博士)
            :ARG2 (s15x3 / 计划-01
                :ARG0 s15x1
                :topic (s15e4 / 合成-01
                    :aspect performance)
                :aspect state)
            :aspect activity)
        :aspect activity)
    :op2 (s15e5 / 退而求其次-00
        :ARG0 s15x1
        :aspect performance)
    :op3 (s15e6 / 指-02
        :ARG0 s15x1
        :ARG1 (s15e7 / and
            :op1 (s15e8 / 重过新生-00
                :ARG0 (s15x4 / person
                    :refer-person 3rd
                    :refer-number plural)
                :companion (s15x5 / 人
                    :mod (s15x6 / ethnic-group
                        :name (s15n2 / name :op1 "戴" :op2 "立克")))
                :place (s15x7 / 星球
                    :quant 1
                    :unit (s15x8 / 个)
                    :mod (s15x9 / 新))
                :aspect performance)
            :op2 (s15e9 / 改掉-01
                :ARG0 s15x4
                :ARG1 (s15x10 / 惯性
                    :mod (s15e10 / and
                        :op1 (s15e11 / 入侵-01
                            :aspect habitual)
                        :op2 (s15e12 / 杀戮-01
                            :aspect habitual)))
                :aspect performance))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16e1 / consecutive
    :op1 (s16e2 / 同意-01
        :ARG0 (s16x1 / 博士)
        :aspect state)
    :op2 (s16e3 / 协助-02
        :ARG0 s16x1
        :ARG1 (s16x2 / individual-person
            :name (s16n1 / name :op1 "格拉斯"))
        :ARG2 (s16e4 / 注入-01
            :ARG0 s16x2
            :ARG1 (s16x3 / DNA
                :possessor (s16x4 / ethnic-group
                    :name (s16n2 / name :op1 "戴" :op2 "立克")))
            :ARG2 (s16x5 / 人
                :mod (s16x6 / 地球)
                :ARG0-of (s16e5 / 死-01
                    :mod (s16x7 / 已)
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op3 (s16e6 / 令-01
        :ARG0 s16e4
        :ARG1 s16x5
        :ARG2 (s16e7 / 成为-01
            :ARG0 s16x5
            :ARG1 (s16x8 / 人
                :mod s16x4)
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17e1 / 解释-01
    :ARG0 (s17x1 / individual-person
        :name (s17n1 / name :op1 "格拉斯"))
    :ARG1 (s17e2 / and
        :op1 (s17e3 / 需要-02
            :ARG0 (s17x2 / 基因工程
                :mod (s17x3 / 这))
            :ARG2 (s17x4 / 能源
                :quant (s17x5 / 大量))
            :aspect state)
        :op2 (s17e4 / consecutive
            :op1 (s17e5 / 建立-01
                :ARG0 (s17x6 / person
                    :refer-person 3rd
                    :refer-number plural)
                :ARG1 (s17x7 / building
                    :name (s17n2 / name :op1 "帝国大厦"))
                :place (s17x8 / city
                    :name (s17n3 / name :op1 "纽约市"))
                :manner (s17x9 / 身份
                    :possessor s17x6
                    :ARG1-of (s17e6 / identity-91
                        :ARG2 (s17x10 / 业主)
                        :aspect state))
                :aspect performance)
            :op2 (s17e7 / 安装-01
                :ARG0 s17x6
                :ARG1 (s17x11 / 接收器
                    :quant 1
                    :unit (s17x12 / 个)
                    :ARG0-of (s17e8 / 特别-01
                        :aspect state))
                :ARG2 (s17x13 / 天台)
                :aspect performance)
            :op3 (s17e9 / 变成-01
                :ARG1 (s17x14 / 人类
                    :mod (s17x15 / 这些))
                :ARG2 (s17x16 / 人
                    :mod (s17x17 / ethnic-group
                        :name (s17n4 / name :op1 "戴" :op2 "立克")))
                :temporal (s17x18 / 后
                    :op1 (s17x19 / temporal-quantity
                        :quant 10
                        :unit (s17x20 / 分钟)
                        :mod (s17x21 / 多)))
                :aspect performance)))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18e1 / and
    :op1 (s18e2 / and
        :op1 (s18e3 / 完成-01
            :ARG1 (s18x1 / 基因工程)
            :mod (s18x2 / 已)
            :temporal (s18x3 / 这时)
            :aspect performance)
        :op2 (s18e4 / 等待-01
            :ARG0 (s18x4 / 人
                :quant (s18x5 / 众))
            :ARG1 (s18e5 / 来临-01
                :ARG0 (s18x6 / 耀斑)
                :aspect performance)
            :mod (s18x7 / 正在)
            :aspect process))
    :op2 (s18e6 / 发现-01
        :ARG0 (s18x8 / individual-person
            :name (s18n1 / name :op1 "格拉斯"))
        :ARG1 (s18e7 / 出现异常-00
            :ARG1 (s18x9 / 基因)
            :aspect performance)
        :manner (s18x10 / 忽然)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19e1 / have-reason-91
    :ARG1 (s19e0 / implicit-predicate)
    :ARG2 (s19e2 / consecutive
        :op1 (s19e3 / 产生-01
            :ARG0 (s19x1 / ethnic-group
                :name (s19n1 / name :op1 "戴" :op2 "立克")
                :part (s19x2 / 其余))
            :ARG1 (s19x3 / 怀疑-01
                :ARG0 s19x1
                :ARG1 (s19x4 / individual-person
                    :name (s19n2 / name :op1 "格拉斯"))
                :aspect state)
            :mod (s19x5 / 已)
            :aspect performance)
        :op2 (s19e4 / 认为-01
            :ARG0 s19x1
            :ARG1 (s19e5 / and
                :op1 (s19e6 / 偏软-01
                    :ARG0 (s19x6 / 态度
                        :possessor s19x4)
                    :aspect state)
                :op2 (s19e7 / 格格不入-01
                    :ARG0 s19x6
                    :ARG1 (s19x7 / 作风
                        :temporal (s19x8 / 过去)
                        :possessor s19x1)
                    :aspect state))
            :aspect state)
        :op3 (s19e8 / 动手脚-00
            :ARG0 s19x1
            :place (s19x9 / 工程)
            :cause-of (s19e9 / 使得-00
                :ARG1 (s19e10 / 变成-01
                    :ARG1 (s19x10 / 人类)
                    :ARG2 s19x1
                    :manner (s19x11 / 直接)
                    :aspect performance)
                :aspect performance)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20e1 / 制伏-00
    :ARG0 (s20x1 / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s20x2 / individual-person
        :name (s20n1 / name :op1 "格拉斯"))
    :temporal (s20x3 / 同时)
    :mod (s20x4 / 还)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21e1 / consecutive
    :op1 (s21e2 / 明白-01
        :ARG0 (s21x1 / individual-person
            :name (s21n1 / name :op1 "琼斯"))
        :ARG1 (s21x2 / 指示-02
            :ARG0 (s21x3 / 博士)
            :ARG1 (s21x4 / person
                :refer-person 3rd
                :refer-number singular)
            :temporal (s21x5 / 此前)
            :place (s21x6 / city-district
                :name (s21n2 / name :op1 "胡佛" :op2 "村"))
            :aspect performance)
        :temporal (s21x7 / 终于)
        :temporal (s21x8 / 另一边厢)
        :aspect performance)
    :op2 (s21e3 / 走到-00
        :ARG0 (s21x9 / and
            :op1 s21x1
            :op2 (s21x10 / individual-person
                :name (s21n3 / name :op1 "塔罗" :op2 "拉")))
        :ARG1 (s21x11 / 天台
            :part-of (s21x12 / building
                :name (s21n4 / name :op1 "帝国大厦")))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22e1 / consecutive
    :op1 (s22e2 / 赶到-01
        :ARG0 (s22x1 / 博士)
        :ARG1 (s22x2 / 天台)
        :temporal (s22x3 / 这时)
        :mod (s22x4 / 也)
        :aspect performance)
    :op2 (s22e3 / 试图-01
        :ARG0 s22x1
        :ARG1 (s22e4 / 拆-01
            :ARG0 s22x1
            :ARG1 (s22x5 / 接收器
                :mod (s22x6 / 那))
            :aspect performance)
        :aspect performance)
    :op3 (s22e5 / and-but
        :op1 (s22e6 / 成功-01
            :ARG0 s22x1
            :polarity -
            :aspect performance)
        :op2 (s22e7 / 击致-00
            :ARG0 (s22x7 / 闪电)
            :ARG1 s22x1
            :ARG2 (s22e8 / 昏倒-01
                :ARG0 s22x1
                :aspect performance)
            :aspect performance)))

# ::snt 23
# sentence level graph:
(s23e1 / consecutive
    :op1 (s23e2 / 派出-01
        :ARG0 (s23x1 / ethnic-group
            :name (s23n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23x2 / 奴隶
            :mod (s23x3 / 猪))
        :ARG2 (s23e3 / 试图-01
            :ARG0 s23x2
            :ARG1 (s23e4 / 杀掉-01
                :ARG0 s23x2
                :ARG1 (s23x4 / 博士)
                :aspect performance)
            :aspect performance)
        :temporal (s23x5 / 此时)
        :aspect performance)
    :op2 (s23e5 / 幸免于难-01
        :ARG0 s23x4
        :cause (s23e6 / 相救-00
            :ARG0 (s23x6 / individual-person
                :name (s23n2 / name :op1 "琼斯"))
            :ARG1 s23x4
            :aspect performance)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24e1 / consecutive
    :op1 (s24e2 / 醒来-01
        :ARG0 (s24x1 / 博士)
        :temporal (s24x2 / 后
            :op1 (s24x3 / 不久))
        :aspect performance)
    :op2 (s24e3 / 意识到-00
        :ARG0 s24x1
        :ARG1 (s24e4 / 改造-01
            :ARG1 (s24x4 / 人
                :refer-number plural)
            :ARG2 (s24x5 / ethnic-group
                :name (s24n1 / name :op1 "戴" :op2 "立克"))
            :mod (s24x6 / 已)
            :aspect performance)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25e1 / consecutive
    :op1 (s25e2 / 深信-01
        :ARG0 (s25x1 / 博士)
        :ARG1 (s25e3 / 改造-01
            :ARG0 (s25x2 / ethnic-group
                :name (s25n1 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s25x3 / 人类
                :quant (s25x4 / 更多))
            :aspect performance)
        :aspect state)
    :op2 (s25e4 / 诱使-00
        :ARG0 s25x1
        :ARG1 s25x2
        :ARG2 (s25e5 / 来到-01
            :ARG0 s25x2
            :ARG1 (s25x5 / 剧院
                :place-of (s25e6 / 工作-01
                    :ARG0 (s25x6 / individual-person
                        :name (s25n2 / name :op1 "塔罗" :op2 "拉"))
                    :aspect habitual))
            :aspect performance)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26e1 / and
    :op1 (s26e2 / 试图-01
        :ARG0 (s26x1 / ethnic-group
            :name (s26n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26e3 / 杀死-01
            :ARG0 s26x1
            :ARG1 (s26x2 / 博士)
            :aspect performance)
        :temporal (s26x3 / 后
            :op1 (s26e4 / 发现-01
                :ARG0 s26x1
                :ARG1 (s26x4 / 踪影
                    :possessor s26x2)
                :aspect performance))
        :aspect performance)
    :op2 (s26e5 / 救-01
        :ARG0 (s26x5 / individual-person
            :name (s26n2 / name :op1 "格拉斯"))
        :ARG1 s26x2
        :manner (s26e6 / 舍身取命-00
            :aspect performance)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27e1 / but-91
    :ARG1 (s27e2 / 见-01
        :ARG0 (s27x1 / ethnic-group
            :name (s27n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s27e3 / 令-01
            :ARG1 (s27x2 / 戴立克
                :ARG1-of (s27e4 / 改造-01
                    :mod (s27x3 / 刚)
                    :aspect performance))
            :ARG2 (s27e5 / 攻击-01
                :ARG0 s27x2
                :ARG1 (s27x4 / 博士)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :ARG2 (s27e6 / and
        :op1 (s27e7 / 服从-01
            :ARG0 (s27x5 / person
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s27x6 / 指令)
            :polarity -
            :aspect performance)
        :op2 (s27e8 / 开火-01
            :ARG0 s27x5
            :ARG1 s27x1
            :mod (s27x7 / 反)
            :aspect performance)))

# ::snt 28
# sentence level graph:
(s28e1 / have-reason-91
    :ARG1 (s28e0 / implicit-predicate)
    :ARG2 (s28e2 / 加入-02
        :ARG0 (s28x1 / 博士)
        :ARG1 (s28x2 / 基因
            :part-of (s28x3 / 时间领主))
        :ARG2 (s28x4 / 基因工程)
        :mod (s28x5 / 还)
        :manner (s28x6 / 悄悄地)
        :temporal (s28e3 / 协助-02
            :ARG0 s28x1
            :ARG1 (s28x7 / individual-person
                :name (s28n1 / name :op1 "格拉斯"))
            :ARG2 (s28e4 / 进入-01
                :ARG0 s28x7
                :ARG1 s28x4
                :aspect performance)
            :aspect performance)
        :cause-of (s28e5 / 使得-00
            :ARG1 (s28e6 / 有-03
                :ARG0 (s28x8 / 戴立克
                    :ARG1-of (s28e7 / 改造-01
                        :aspect performance))
                :ARG1 (s28x9 / 意识
                    :mod (s28e8 / 反抗-01
                        :aspect performance))
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29e1 / consecutive
    :op1 (s29e2 / 不敌-01
        :ARG0 (s29x1 / ethnic-group
            :name (s29n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29x2 / 袭击-01
            :ARG0-of (s29e3 / 强劲-01
                :aspect state)
            :instrument (s29x3 / 火力)
            :aspect performance)
        :aspect performance)
    :op2 (s29e4 / 全军覆没-01
        :ARG0 s29x1
        :mod (s29x4 / 几乎)
        :aspect performance)
    :op3 (s29e5 / 决定-01
        :ARG0 (s29x5 / 台
            :quant 1
            :ARG1-of (s29e6 / 硕果仅存-01
                :aspect state))
        :ARG1 (s29e7 / 逃到-01
            :ARG0 s29x5
            :ARG1 (s29x6 / 时空
                :quant 1
                :mod (s29x7 / 别))
            :aspect performance)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30e1 / and
    :op1 (s30e2 / 道别-01
        :ARG0 (s30x1 / and
            :op1 (s30x2 / 博士)
            :op2 (s30x3 / individual-person
                :name (s30n1 / name :op1 "钟斯")))
        :ARG1 (s30x4 / 人
            :example (s30x5 / and
                :op1 (s30x6 / individual-person
                    :name (s30n2 / name :op1 "培" :op2 "罗拉"))
                :op2 (s30x7 / 等)))
        :aspect performance)
    :op2 (s30e3 / consecutive
        :op1 (s30e4 / 回到-01
            :ARG0 s30x1
            :ARG1 (s30x8 / 底部
                :part-of (s30x9 / work-of-art
                    :name (s30n3 / name :op1 "自由" :op2 "神像")))
            :aspect performance)
        :op2 (s30e5 / 乘坐-01
            :ARG0 s30x1
            :ARG1 (s30x10 / ship
                :name (s30n4 / name :op1 "TARDIS"))
            :aspect performance)
        :op3 (s30e6 / 离开-01
            :ARG0 s30x1
            :aspect performance)))

# ::snt 31
# sentence level graph:
(s31e1 / and
    :op1 (s31e2 / identity-91
        :ARG1 (s31x1 / 集
            :mod (s31x2 / 这))
        :ARG2 (s31e3 / 改造-01
            :ARG0 (s31x3 / ethnic-group
                :name (s31n1 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s31x4 / 人类)
            :ARG2 (s31x5 / 同类
                :possessor s31x3)
            :ord (s31x6 / ordinal-entity :value 1)
            :aspect performance)
        :polarity -
        :aspect state)
    :op2 (s31e4 / have-91
        :ARG1 s31x3
        :ARG2 (s31x7 / 计划
            :mod (s31x8 / 此))
        :place (s31x9 / show
            :name (s31n2 / name :op1 "背水一战"))
        :mod (s31x10 / 就)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32e1 / 目睹-01
    :ARG1 (s32e2 / 成为-01
        :ARG0 (s32x1 / individual-person
            :name (s32n1 / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德")
            :ARG1-of (s32e3 / identity-91
                :ARG2 (s32x2 / 女子
                    :mod (s32x3 / 神秘))
                :aspect state))
        :ARG1 (s32x4 / ethnic-group
            :name (s32n2 / name :op1 "戴" :op2 "立克"))
        :aspect performance)
    :manner (s32x5 / 亲眼)
    :place (s32x6 / 集
        :part (s32x7 / 系列
            :ord (s32x8 / ordinal-entity :value 8)))
    :mod (s32x9 / 就)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33e1 / and
    :op1 (s33e2 / identity-91
        :ARG1 (s33x1 / 集
            :mod (s33x2 / 这))
        :ARG2 (s33x3 / 剧集
            :ord (s33x4 / ordinal-entity :value 1)
            :mod (s33x5 / show
                :name (s33n1 / name :op1 "异世" :op2 "奇人"))
            :ARG1-of (s33e3 / 为-02
                :ARG1 (s33x6 / 背景)
                :ARG0 (s33x7 / building
                    :name (s33n2 / name :op1 "帝国大厦"))
                :aspect state))
        :polarity -
        :mod (s33x8 / 也)
        :aspect state)
    :op2 (s33e4 / 到-01
        :ARG0 (s33x9 / show
            :name (s33n3 / name :op1 "追捕")
            :temporal (s33x10 / date-entity :year 1966))
        :ARG1 (s33x11 / 这儿)
        :mod (s33x12 / 就)
        :aspect performance)
    :op3 (s33e5 / identity-91
        :ARG1 (s33x13 / 对手
            :possessor (s33x14 / person
                :refer-person 3rd
                :refer-number singular))
        :ARG2 (s33x15 / ethnic-group
            :name (s33n4 / name :op1 "戴" :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34e1 / consecutive
    :op1 (s34e2 / 问-01
        :ARG0 (s34x1 / individual-person
            :name (s34n1 / name :op1 "塔罗" :op2 "拉"))
        :ARG1 (s34e3 / 认识-01
            :ARG0 (s34x2 / individual-person
                :name (s34n2 / name :op1 "琼斯"))
            :ARG1 (s34x3 / 博士)
            :manner (s34x4 / umr-unknown)
            :aspect performance)
        :ARG2 s34x2
        :temporal (s34e4 / 闲聊-01
            :ARG0 (s34x5 / and
                :op1 s34x1
                :op2 s34x2)
            :aspect activity)
        :aspect performance)
    :op2 (s34e5 / 指-02
        :ARG0 s34x2
        :ARG1 (s34e6 / 相识-01
            :ARG0 (s34x6 / person
                :refer-person 3rd
                :refer-number plural)
            :place (s34x7 / 医院)
            :aspect performance)
        :aspect performance)
    :op3 (s34e7 / 指-01
        :ARG0 s34x2
        :ARG2 (s34x8 / 事
            :ARG1-of (s34e8 / 相遇-01
                :ARG0 (s34x9 / 人
                    :quant 2)
                :ord (s34x10 / ordinal-entity :value 1)
                :place (s34x11 / show
                    :name (s34n3 / name :op1 "史密斯" :op2 "与" :op3 "琼斯"))
                :aspect performance))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35e1 / but-91
    :ARG1 (s35e2 / 编写-01
        :ARG0 (s35x1 / individual-person
            :name (s35n1 / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35x2 / 剧本
            :possessor (s35x3 / 集
                :mod (s35x4 / 这))
            :part-of (s35x5 / show
                :name (s35n2 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")))
        :mod (s35x6 / 原本)
        :aspect performance)
    :ARG2 (s35e3 / and
        :op1 (s35e4 / 出任-01
            :ARG0 s35x1
            :ARG1 (s35x7 / 编剧-00
                :place (s35x8 / show
                    :name (s35n3 / name :op1 "眨眼")))
            :temporal (s35x9 / 后来)
            :aspect performance)
        :op2 (s35e5 / 交-01
            :ARG1 s35x2
            :ARG2 (s35x10 / person
                :refer-person 3rd
                :refer-number singular)
            :mod (s35x11 / 才)
            :aspect performance)))

# ::snt 36
# sentence level graph:
(s36e1 / and
    :op1 (s36e2 / 安排-01
        :ARG1 (s36e3 / 设在-01
            :ARG1 (s36x1 / 背景
                :possessor (s36x2 / 集
                    :mod (s36x3 / 这)))
            :ARG2 (s36x4 / date-entity :year 1930)
            :aspect state)
        :manner (s36x5 / 特意)
        :temporal (s36x6 / 同时)
        :aspect performance)
    :op2 (s36e4 / 认为-01
        :ARG0 (s36x7 / individual-person
            :name (s36n1 / name :op1 "戴维斯"))
        :ARG1 (s36e5 / 侧重于-00
            :ARG0 (s36x8 / 系列
                :quant 2
                :unit (s36x9 / 个)
                :temporal (s36x10 / 过去))
            :ARG1 (s36x11 / and
                :op1 (s36x12 / 当代)
                :op2 (s36x13 / 未来))
            :degree (s36x14 / 过于)
            :aspect state)
        :aspect state)
    :op3 (s36e6 / 认为-01
        :ARG0 s36x7
        :ARG1 (s36e7 / 吸引-01
            :ARG0 (s36e8 / 制作-01
                :ARG1 (s36x15 / 剧集
                    :ARG0-of (s36e9 / 有关-01
                        :ARG2 (s36x16 / 过凡))
                    )
                :aspect performance)
            :ARG1 (s36x17 / 目光
                :possessor (s36x18 / 观众))
            :aspect performance)
        :aspect state))

# ::snt 37
# sentence level graph:
(s37e1 / and
    :op1 (s37e2 / 观看-01
        :ARG0 (s37x1 / individual-person
            :name (s37n1 / name :op1 "雷娜"))
        :ARG1 (s37x2 / 电影
            :quant (s37x3 / 一些)
            :mod (s37x4 / 怪兽)
            :mod (s37x5 / 旧时)
            :ARG0-of (s37e3 / 包括-01
                :ARG1 (s37x6 / work-of-art
                    :name (s37n2 / name :op1 "科学" :op2 "怪人")
                    :ARG1-of (s37e4 / 上映-01
                        :temporal (s37x7 / date-entity :year 1931)
                        :aspect performance))
                :aspect state))
        :mod (s37x8 / 特意)
        :reason (s37x9 / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op2 (s37e5 / 使-00
        :ARG0 (s37x10 / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 s37x1
        :ARG2 (s37e6 / 把-00
            :ARG0 s37x1
            :ARG1 (s37x11 / 集
                :mod (s37x12 / 这))
            :ARG2 (s37x13 / 时代背景
                :ARG1-of (s37e7 / identity-91
                    :ARG2 (s37x14 / event
                        :name (s37n3 / name :op1 "大" :op2 "萧条"))
                    :aspect state))
            :aspect performance)
        :temporal (s37x15 / 最终)
        :mod (s37x16 / 也)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38e1 / have-91
    :ARG1 (s38x1 / and
        :op1 (s38x2 / 稿
            :ord (s38x3 / ordinal-entity :value 1)
            :possessor (s38x4 / 集
                :mod (s38x5 / 这)))
        :op2 (s38x6 / 剧本
            :mod (s38x7 / 最终)))
    :ARG2 (s38x8 / 出入
        :quant (s38x9 / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39e1 / but-91
    :ARG1 (s39e2 / 打算-01
        :ARG0 (s39x1 / individual-person
            :name (s39n1 / name :op1 "雷娜"))
        :ARG1 (s39e3 / 设在-01
            :ARG0 s39x1
            :ARG1 (s39x2 / 背景)
            :ARG2 (s39x3 / 内
                :op1 (s39x4 / 酒吧))
            :aspect performance)
        :temporal (s39x5 / 起初)
        :aspect state)
    :ARG2 (s39e4 / consecutive
        :op1 (s39e5 / 认为-01
            :ARG0 (s39x6 / individual-person
                :name (s39n2 / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯")
                :ARG1-of (s39e6 / have-org-role-91
                    :ARG3 (s39x7 / and
                        :op1 (s39x8 / 执行制作人)
                        :op2 (s39x9 / 编剧
                            :mod (s39x10 / 总)))
                    :aspect state))
            :ARG1 (s39e7 / 相符-01
                :ARG0 (s39x11 / 风格
                    :possessor (s39x12 / 爵士乐
                        :ARG1-of (s39e8 / 播出-01
                            :place (s39x13 / 酒吧)
                            :aspect habitual)))
                :ARG1 (s39x14 / 剧情)
                :polarity -
                :aspect state)
            :aspect state)
        :op2 (s39e9 / 改为-01
            :ARG0 s39x1
            :ARG1 s39x2
            :ARG2 (s39x15 / city-district
                :name (s39n3 / name :op1 "胡佛" :op2 "村"))
            :temporal (s39x16 / 最终)
            :aspect performance)))

# ::snt 40
# sentence level graph:
(s40e1 / and
    :op1 (s40e2 / 删除-01
        :ARG1 (s40x1 / 情节
            :ARG1-of (s40e3 / identity-91
                :ARG2 (s40e4 / 发现-01
                    :ARG0 (s40x2 / individual-person
                        :name (s40n1 / name :op1 "塔罗" :op2 "拉"))
                    :ARG1 (s40x3 / 笼子
                        :quant 1
                        :unit (s40x4 / 个)
                        :ARG0-of (s40e5 / 装满-01
                            :ARG1 (s40x5 / 品
                                :mod (s40x6 / 失败)
                                :topic (s40e6 / 实验-01
                                    :ARG1 (s40e7 / 改造-01
                                        :aspect performance)
                                    :aspect performance))
                            :aspect state))
                    :place (s40x7 / building
                        :name (s40n2 / name :op1 "帝国大厦"))
                    :aspect performance)
                :aspect state))
        :mod (s40x8 / 也)
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41e1 / and
    :op1 (s41e2 / 取景-01
        :ARG0 (s41x1 / 镜头
            :quant (s41x2 / 大部份)
            :part-of (s41x3 / 集
                :mod (s41x4 / 这)))
        :ARG1 (s41x5 / city
            :name (s41n1 / name :op1 "纽约"))
        :mod (s41x6 / 都)
        :aspect habitual)
    :op2 (s41e3 / 包括-01
        :ARG0 s41x5
        :ARG1 (s41x7 / and
            :op1 (s41x8 / park
                :name (s41n2 / name :op1 "中央公园"))
            :op2 (s41x9 / building
                :name (s41n3 / name :op1 "帝国大厦"))
            :op3 (s41x10 / work-of-art
                :name (s41n4 / name :op1 "自由" :op2 "神像")))
        :aspect state))

# ::snt 42
# sentence level graph:
(s42e1 / have-concession-91
    :ARG1 (s42e2 / 完成-01
        :ARG0 (s42x1 / individual-person
            :name (s42n1 / name :op1 "占士" :op2 "·" :op3 "史唐")
            :ARG1-of (s42e3 / identity-91
                :ARG2 (s42x2 / 导演)
                :aspect state))
        :ARG1 (s42x3 / 拍摄-01
            :mod (s42x4 / 外景)
            :quant (s42x5 / 所有)
            :aspect habitual)
        :duration (s42x6 / temporal-quantity
            :quant 3
            :unit (s42x7 / 天))
        :mod (s42x8 / 只)
        :aspect performance)
    :ARG2 (s42e4 / 众多-01
        :ARG0 (s42x9 / 地点
            :place-of (s42e5 / 拍摄-01
                :aspect habitual))
        :aspect state))

# ::snt 43
# sentence level graph:
(s43e1 / and
    :op1 (s43e2 / 取景-01
        :ARG1 (s43x1 / country
            :name (s43n1 / name :op1 "英国"))
        :ARG0 (s43x2 / 镜头
            :part (s43x3 / 其余))
        :mod (s43x4 / 则)
        :aspect habitual)
    :op2 (s43e3 / 充当-01
        :ARG0 (s43x5 / park
            :name (s43n2 / name :op1 "布特" :op2 "公园")
            :ARG0-of (s43e4 / 位于-01
                :ARG1 (s43x6 / city
                    :name (s43n3 / name :op1 "卡迪夫"))
                :aspect state))
        :ARG2 (s43x7 / city-district
            :name (s43n4 / name :op1 "胡佛" :op2 "村"))
        :aspect state)
    :op3 (s43e5 / 拍摄-01
        :ARG1 (s43x8 / 剧院)
        :place (s43x9 / city
            :name (s43n5 / name :op1 "朗" :op2 "达喀尔" :op3 "嫩" :op4 "塔夫"))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44e1 / have-concession-91
    :ARG1 (s44e2 / 修改-01
        :ARG1 (s44x1 / 距离
            :place (s44x2 / 之间
                :op1 (s44x3 / 地标
                    :quant (s44x4 / 一些))))
        :reason (s44e3 / 考虑-01
            :ARG1 (s44x5 / 需要
                :possessor (s44x6 / 剧情))
            :aspect state)
        :aspect performance)
    :ARG2 (s44e4 / 实景拍摄-00
        :ARG1 (s44x7 / 集
            :mod (s44x8 / 这))
        :place (s44x9 / country
            :name (s44n1 / name :op1 "美国"))
        :aspect habitual))

# ::snt 45
# sentence level graph:
(s45e1 / have-reason-91
    :ARG1 (s45e2 / 看到-01
        :ARG0 (s45x1 / person
            :refer-number plural)
        :ARG1 (s45x2 / 正面
            :part-of (s45x3 / building
                :name (s45n1 / name :op1 "帝国大厦")))
        :place (s45x4 / city-district
            :name (s45n2 / name :op1 "胡佛" :op2 "村"))
        :manner (s45x5 / 清楚)
        :topic (s45x6 / 剧)
        :aspect performance)
    :ARG2 (s45e3 / and
        :op1 (s45e4 / 距离-01
            :ARG0 (s45x7 / and
                :op1 (s45x8 / park
                    :name (s45n3 / name :op1 "中央公园"))
                :op2 s45x3)
            :ARG1 (s45x9 / distance-quantity
                :quant 2
                :unit (s45x10 / 公里)
                :mod (s45x11 / 左右))
            :aspect state)
        :op2 (s45e5 / 错-01
            :ARG0 (s45x12 / 设定
                :mod (s45x13 / 这))
            :aspect state)))

# ::snt 46
# sentence level graph:
(s46e1 / but-91
    :ARG1 (s46e2 / 有限-01
        :ARG1 (s46e3 / 距离-01
            :ARG0 (s46x1 / and
                :op1 (s46x2 / work-of-art
                    :name (s46n1 / name :op1 "自由" :op2 "神像"))
                :op2 (s46x3 / building
                    :name (s46n2 / name :op1 "帝国大厦")))
            :place (s46x4 / 剧)
            :aspect state)
        :degree (s46x5 / 相当)
        :aspect state)
    :ARG2 (s46e4 / 距离-01
        :ARG0 (s46x6 / 两者)
        :ARG1 (s46x7 / distance-quantity
            :quant 8
            :unit (s46x8 / 公里))
        :mod (s46x9 / 事实上)
        :aspect state))

# ::snt 47
# sentence level graph:
(s47e1 / 遇到-01
    :ARG0 (s47x1 / 过程
        :ARG1-of (s47e2 / 拍摄-01
            :aspect habitual)
        :possessor (s47x2 / 集
            :mod (s47x3 / 这)))
    :ARG1 (s47x4 / 障碍
        :quant (s47x5 / 一些))
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48e1 / exist-91
    :ARG1 (s48x1 / 问题
        :topic (s48x2 / 经费)
        :ARG1-of (s48e2 / identity-91
            :ARG2 (s48e3 / but-91
                :ARG1 (s48e4 / 打算-01
                    :ARG0 (s48x3 / individual-person
                        :name (s48n1 / name :op1 "雷娜"))
                    :ARG1 (s48e5 / 停泊-01
                        :ARG0 (s48x4 / ship
                            :name (s48n2 / name :op1 "TARDIS"))
                        :ARG1 (s48x5 / 屋顶
                            :part-of (s48x6 / building
                                :name (s48n3 / name :op1 "百老汇" :op2 "剧院")))
                        :aspect performance)
                    :temporal (s48x7 / 原先)
                    :aspect state)
                :ARG2 (s48e6 / 改-01
                    :ARG0 s48x3
                    :ARG1 (s48x8 / 地点)
                    :ARG2 (s48x9 / 下
                        :op1 (s48x10 / work-of-art
                            :name (s48n4 / name :op1 "自由" :op2 "神像")))
                    :mod (s48x11 / 只能)
                    :cause (s48e7 / 考虑-01
                        :ARG1 (s48e8 / 有限-01
                            :ARG0 (s48x12 / 资金)
                            :aspect state)
                        :aspect state)
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 49
# sentence level graph:
(s49e1 / exist-91
    :ARG1 (s49x1 / 问题
        :topic (s49x2 / 道具)
        :ARG1-of (s49e2 / identity-91
            :ARG2 (s49e3 / 发现-01
                :ARG0 (s49x3 / 剧组)
                :ARG1 (s49e4 / 准备-01
                    :ARG1 (s49x4 / 手套
                        :mod (s49x5 / 特制)
                        :possessor (s49x6 / individual-person
                            :name (s49n1 / name :op1 "格拉斯")))
                    :polarity -
                    :aspect performance)
                :temporal (s49x7 / 直到
                    :op1 (s49x8 / 前一刻
                        :part-of (s49e5 / 拍摄-01
                            :aspect habitual)))
                :mod (s49x9 / 才)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 50
# sentence level graph:
(s50e1 / 要求-02
    :ARG0 (s50x1 / 剧组)
    :ARG1 (s50x2 / 演员)
    :ARG2 (s50e2 / 戴上-01
        :ARG0 s50x2
        :ARG1 (s50x3 / 手套
            :mod (s50x4 / 皮制)
            :ARG1-of (s50e3 / 专用-01
                :ARG2 (s50e4 / 烧焊-01
                    :aspect habitual)
                :aspect state))
        :aspect performance)
    :mod (s50x5 / 只能)
    :purpose (s50e5 / 解决-01
        :ARG0 s50x1
        :ARG1 (s50x6 / 问题
            :mod (s50x7 / 这))
        :aspect performance)
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51e1 / exist-91
    :ARG1 (s51x1 / 难题
        :topic (s51e2 / 拍摄-01
            :aspect habitual)
        :ARG1-of (s51e3 / identity-91
            :ARG2 (s51e4 / 延迟-01
                :ARG1 (s51x2 / 拍摄-01
                    :place (s51x3 / 一幕
                        :mod (s51x4 / 其中)
                        :place (s51x5 / park
                            :name (s51n1 / name :op1 "中央公园")))
                    :aspect habitual)
                :cause (s51e5 / 不足-01
                    :ARG0 (s51x6 / 光线)
                    :aspect state)
                :manner (s51x7 / 被迫)
                :mod (s51x8 / 就)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 52
# sentence level graph:
(s52e1 / and
    :op1 (s52e2 / 首播-01
        :ARG1 (s52x1 / show
            :name (s52n1 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :ARG0 (s52x2 / broadcast-program
            :name (s52n2 / name :op1 "BBC" :op2 "One"))
        :temporal (s52x3 / date-entity :year 2007 :month 4 :day 28)
        :aspect performance)
    :op2 (s52e3 / 吸引-02
        :ARG0 (s52x4 / 集
            :mod (s52x5 / 这))
        :ARG1 (s52x6 / 人
            :quant 6970000)
        :ARG2 (s52e4 / 收看-01
            :ARG0 s52x6
            :ARG1 s52x4
            :aspect performance)
        :mod (s52x7 / 共)
        :aspect performance)
    :op3 (s52e5 / 名列-01
        :ARG0 s52x4
        :ARG1 (s52x8 / ordinal-entity :value 7)
        :place (s52x9 / 榜
            :mod (s52x10 / 收视排行)
            :temporal (s52x11 / 星期
                :mod (s52x12 / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53e1 / and
    :op1 (s53e2 / identity-91
        :ARG1 (s53x1 / 得分-00
            :ARG0 (s53x2 / 集
                :mod (s53x3 / 这))
            :topic (s53x4 / 欣赏指数))
        :ARG2 (s53x5 / score-entity
            :value 85
            :unit (s53x6 / 分))
        :aspect state)
    :op2 (s53e3 / 满意-01
        :ARG0 (s53x7 / 人
            :ARG0-of (s53e4 / 影评-00
                :aspect habitual))
        :ARG1 s53x2
        :manner (s53x8 / 大致)
        :aspect state))

# ::snt 54
# sentence level graph:
(s54e1 / and
    :op1 (s54e2 / 给-01
        :ARG0 (s54x1 / individual-person
            :name (s54n1 / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")
            :ARG1-of (s54e3 / have-org-role-91
                :ARG2 (s54x2 / company
                    :name (s54n2 / name :op1 "IGN"))
                :aspect state))
        :ARG1 (s54x3 / score-on-scale-91
            :ARG1 6.7
            :ARG3 10)
        :ARG2 (s54x4 / 集
            :mod (s54x5 / 这))
        :mod (s54x6 / 不过不失)
        :aspect performance)
    :op2 (s54e4 / but-91
        :ARG1 (s54e5 / 欣赏-01
            :ARG0 s54x1
            :ARG1 (s54x7 / and
                :op1 (s54x8 / 反应
                    :mod (s54x9 / 化学)
                    :possessor (s54x10 / and
                        :op1 (s54x11 / individual-person
                            :name (s54n3 / name :op1 "田纳特"))
                        :op2 (s54x12 / individual-person
                            :name (s54n4 / name :op1 "阿吉曼"))))
                :op2 (s54x13 / 化妆
                    :possessor (s54x14 / 奴隶
                        :mod (s54x15 / 猪)))
                :op3 (s54x16 / 人性化
                    :possessor (s54x17 / ethnic-group
                        :name (s54n5 / name :op1 "戴" :op2 "立克"))))
            :aspect state)
        :ARG2 (s54e6 / 直言-01
            :ARG0 s54x1
            :ARG1 (s54e7 / exist-91
                :ARG1 s54x4
                :ARG2 (s54x18 / 地方
                    :quant (s54x19 / 太多)
                    :ARG0-of (s54e8 / 不合理-01
                        :aspect state))
                :aspect state)
            :temporal (s54x20 / 同时)
            :aspect performance)
        :cause-of (s54e9 / 令-01
            :ARG0 s54e7
            :ARG1 s54x4
            :ARG2 (s54e10 / 打折扣-00
                :ARG1 s54x4
                :mod (s54x21 / 大)
                :aspect performance)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55e1 / and
    :op1 (s55e2 / 给-01
        :ARG0 (s55x1 / individual-person
            :name (s55n1 / name :op1 "阿拉斯" :op2 "代尔")
            :ARG1-of (s55e3 / have-org-role-91
                :ARG2 (s55x2 / newspaper
                    :name (s55n2 / name :op1 "影音" :op2 "俱乐部")
                    :ARG1-of (s55e4 / identity-91
                        :ARG2 (s55x3 / 报纸
                            :mod (s55x4 / 娱乐))
                        :aspect state))
                :aspect state))
        :ARG1 (s55x5 / 评分
            :mod (s55x6 / B))
        :ARG2 (s55x7 / 集
            :mod (s55x8 / 这))
        :aspect performance)
    :op2 (s55e5 / 赞扬-02
        :ARG0 s55x1
        :ARG1 (s55x9 / and
            :op1 (s55x10 / 作用
                :ARG1-of (s55e6 / 起到-00
                    :ARG0 (s55x11 / individual-person
                        :name (s55n3 / name :op1 "琼斯"))
                    :place (s55x12 / 剧)
                    :aspect performance))
            :op2 (s55x13 / 演出
                :possessor (s55x14 / 配角
                    :refer-number plural)))
        :aspect performance)
    :op3 (s55e7 / but-91
        :ARG1 s55e5
        :ARG2 (s55e8 / 表示-01
            :ARG0 s55x1
            :ARG1 (s55e9 / 不解-01
                :ARG0 s55x1
                :ARG1 (s55e10 / 把-00
                    :ARG0 (s55x15 / ethnic-group
                        :name (s55n4 / name :op1 "戴" :op2 "立克"))
                    :ARG1 (s55x16 / 人
                        :refer-number plural)
                    :ARG2 (s55x17 / 奴隶
                        :mod (s55x18 / 猪))
                    :reason (s55x19 / umr-unknown)
                    :aspect performance)
                :aspect state)
            :temporal (s55x20 / 同时)
            :aspect performance))
    :op4 (s55e11 / 认为-01
        :ARG0 s55x1
        :ARG1 (s55e12 / 严重-01
            :ARG0 (s55x21 / 种族歧视
                :place (s55x22 / city
                    :name (s55n5 / name :op1 "纽约")
                    :temporal (s55x23 / date-entity :era 1930)))
            :aspect state)
        :aspect state)
    :op5 (s55e13 / 成为-01
        :ARG0 (s55x24 / individual-person
            :name (s55n6 / name :op1 "罗所门")
            :ARG1-of (s55e14 / identity-91
                :ARG2 (s55x25 / 黑人)
                :aspect state))
        :ARG1 (s55x26 / 领袖
            :ARG3-of (s55e15 / have-org-role-91
                :ARG2 (s55x27 / city-district
                    :name (s55n7 / name :op1 "胡佛" :op2 "村"))
                :aspect state))
        :aspect performance))

# ::snt 56
# sentence level graph:
(s56e1 / but-91
    :ARG1 (s56e2 / 喜欢-01
        :ARG0 (s56x1 / individual-person
            :name (s56n1 / name :op1 "尼克" :op2 "·" :op3 "里昂斯")
            :ARG1-of (s56e3 / have-org-role-91
                :ARG2 (s56x2 / magazine
                    :name (s56n2 / name :op1 "DVD" :op2 "Talk"))
                :aspect state))
        :ARG1 (s56x3 / 人
            :mod (s56x4 / ethnic-group
                :name (s56n3 / name :op1 "戴" :op2 "立克")))
        :aspect state)
    :ARG2 (s56e4 / 指-02
        :ARG0 s56x1
        :ARG1 (s56e5 / and
            :op1 (s56e6 / 为主-01
                :ARG0 (s56x5 / 集
                    :mod (s56x6 / 这))
                :ARG1 (s56x7 / and
                    :op1 (s56x8 / 杀戮)
                    :op2 (s56x9 / 逃跑))
                :aspect state)
            :op2 (s56e7 / 沉闷-01
                :ARG0 s56x5
                :ARG1-of (s56e8 / 令-01
                    :ARG2 (s56x10 / 觉得-00
                        :ARG0 (s56x11 / 人)
                        :aspect state)
                    :aspect state)
                :aspect state))
        :mod (s56x12 / 也)
        :aspect performance))

# ::snt 57
# sentence level graph:
(s57e1 / and
    :op1 (s57e2 / 认为-01
        :ARG0 (s57x1 / 作者)
        :ARG1 (s57e3 / 有趣-01
            :ARG0 (s57e4 / 加入-02
                :ARG1 (s57x2 / 演员
                    :place (s57x3 / country
                        :name (s57n1 / name :op1 "美国"))
                    :example (s57x4 / and
                        :op1 (s57x5 / individual-person
                            :name (s57n2 / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲"))
                        :op2 (s57x6 / individual-person
                            :name (s57n3 / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))
                        :op3 (s57x7 / 等)))
                :aspect performance)
            :aspect state)
        :place (s57x8 / book
            :name (s57n4 / name :op1 "谁" :op2 "是" :op3 "博士")
            :quant 1
            :unit (s57x9 / 本))
        :aspect state)
    :op2 (s57e5 / 赞许-00
        :ARG0 s57x1
        :mod (s57x10 / 又)
        :aspect state))

# ::snt 58
# sentence level graph:
(s58e1 / but-91
    :ARG1 (s58e2 / 欣赏-01
        :ARG0 (s58x1 / 作者)
        :ARG1 (s58e3 / and
            :op1 (s58e4 / 企图-01
                :ARG0 (s58x2 / ethnic-group
                    :name (s58n1 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s58e5 / 改造-01
                    :ARG0 s58x2
                    :ARG1 (s58x3 / 人类)
                    :aspect performance)
                :aspect performance)
            :op2 (s58e6 / 设在-01
                :ARG1 (s58x4 / 背景)
                :ARG2 (s58x5 / city
                    :name (s58n2 / name :op1 "纽约市")
                    :temporal (s58x6 / event
                        :name (s58n3 / name :op1 "大" :op2 "萧条")))
                :aspect state))
        :mod (s58x7 / 还)
        :aspect state)
    :ARG2 (s58e7 / 认为-01
        :ARG0 s58x1
        :ARG1 (s58e8 / 发挥-01
            :ARG0 (s58x8 / individual-person
                :name (s58n4 / name :op1 "雷娜"))
            :ARG1 (s58x9 / 点
                :quant 2
                :mod (s58x10 / 这))
            :manner (s58x11 / 好好)
            :polarity -
            :cause-of (s58e9 / 令-01
                :ARG1 (s58x12 / 深度
                    :possessor (s58x13 / 故事))
                :ARG2 (s58e10 / 不足-01
                    :ARG0 s58x12
                    :aspect state)
                :aspect state)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59e1 / 满意-01
    :ARG0 (s59x1 / person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s59x2 / 集
        :mod (s59x3 / 这))
    :mod (s59x4 / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x11)
               (s1x11 :overlap s1e4)
               (document-creation-time :before s1e4)
               (document-creation-time :overlap s1e2)
               (document-creation-time :overlap s2e1)
               (document-creation-time :overlap s3e2)
               (s3e2 :overlap s3e3)
               (s3e5 :after s3e7)
               (document-creation-time :before s4e2)
               (document-creation-time :overlap s4e4)
               (document-creation-time :before s5x7)
               (s5x7 :overlap s5e2)
               (document-creation-time :before s5e1)
               (s5e1 :after s6e2)
               (s6e2 :after s7e1)
               (s7e1 :before s7e5)
               (s7e1 :after s7e4)
               (s7e4 :after s8e2)
               (s8e2 :after s8e3)
               (s8e3 :after s9e2)
               (s9e2 :after s9e5)
               (s9e5 :after s10e2)
               (s10e2 :after s10e6)
               (s10e6 :after s10e9)
               (s10e9 :after s11e1)
               (s11e1 :after s12e2)
               (s12e2 :after s12e3)
               (s12e3 :after s13e3)
               (s13e3 :after s13e4)
               (s13e4 :after s13e7)
               (s13e7 :after s14e2)
               (s14e2 :overlap s14e3)
               (s14e3 :after s15e2)
               (s15e2 :after s15e5)
               (s15e5 :after s15e6)
               (s15e6 :after s16e2)
               (s16e2 :after s16e3)
               (s16e3 :after s16e6)
               (s16e6 :after s17e1)
               (s17e1 :overlap s17e3)
               (s17e5 :after s17e7)
               (s17e7 :after s17e9)
               (s17e9 :after s18e3)
               (s18e3 :overlap s18e4)
               (s18e4 :after s18e6)
               (s18e6 :after s19e3)
               (s19e3 :after s19e4)
               (s19e4 :after s19e8)
               (s19e8 :after s20e1)
               (s20e1 :after s21e2)
               (s21e2 :after s21e3)
               (s21e3 :after s22e2)
               (s22e2 :after s22e3)
               (s22e3 :after s22e7)
               (s22e7 :after s23e2)
               (s23e2 :after s23e5)
               (s23e5 :after s24e2)
               (s24e2 :after s24e3)
               (s24e3 :after s25e2)
               (s25e2 :after s25e4)
               (s25e4 :after s26e4)
               (s26e4 :after s26e2)
               (s26e2 :overlap s26e5)
               (s26e5 :after s27e2)
               (s27e2 :after s27e7)
               (s27e7 :overlap s27e8)
               (s27e8 :after s28e2)
               (s28e2 :after s29e2)
               (s29e2 :after s29e4)
               (s29e4 :after s29e5)
               (s29e5 :after s30e2)
               (s30e2 :after s30e4)
               (s30e4 :after s30e5)
               (s30e5 :after s30e6)
               (document-creation-time :overlap s31e2)
               (document-creation-time :before s31e4)
               (document-creation-time :before s32e1)
               (document-creation-time :overlap s33e2)
               (document-creation-time :before s33x10)
               (s33x10 :overlap s33e4)
               (document-creation-time :before s34e2)
               (s34e2 :overlap s34e4)
               (s34e2 :after s34e5)
               (document-creation-time :before s35e2)
               (s35e2 :after s35e4)
               (s35e4 :after s35e5)
               (document-creation-time :before s36e2)
               (s36e2 :overlap s36e4)
               (document-creation-time :before s37e2)
               (s37e2 :after s37e5)
               (document-creation-time :before s37x7)
               (s37x7 :overlap s37e4)
               (document-creation-time :overlap s38e1)
               (document-creation-time :before s39e2)
               (s39e2 :after s39e5)
               (s39e5 :after s39e9)
               (document-creation-time :before s40e2)
               (document-creation-time :before s41e2)
               (document-creation-time :before s42e2)
               (document-creation-time :before s43e2)
               (document-creation-time :before s44e4)
               (document-creation-time :before s44e2)
               (document-creation-time :overlap s45e2)
               (document-creation-time :overlap s46e2)
               (document-creation-time :before s47e1)
               (document-creation-time :before s48e4)
               (s48e4 :after s48e6)
               (document-creation-time :before s49e3)
               (document-creation-time :before s50e1)
               (document-creation-time :before s51e4)
               (document-creation-time :before s52x3)
               (s52x3 :overlap s52e2)
               (s52e2 :after s52e3)
               (document-creation-time :before s52e5)
               (document-creation-time :overlap s53e2)
               (document-creation-time :before s53e3)
               (document-creation-time :before s54e2)
               (s54e2 :overlap s54e6)
               (document-creation-time :before s55e2)
               (s55e2 :overlap s55e5)
               (document-creation-time :before s56e2)
               (document-creation-time :before s57e2)
               (document-creation-time :before s58e2)
               (document-creation-time :before s59e1))
    :modal ((root :modal author)
            (author :full-affirmative s1e2)
            (author :full-affirmative s1e3)
            (author :full-affirmative s1e4)
            (author :full-affirmative s2e1)
            (author :full-affirmative s2e2)
            (author :full-affirmative s2e3)
            (author :full-affirmative s2e6)
            (author :full-affirmative s2e7)
            (author :full-affirmative s3e2)
            (author :full-affirmative s3e3)
            (author :full-affirmative s3e5)
            (author :full-affirmative s3e6)
            (author :full-affirmative s3e7)
            (author :full-affirmative s3e8)
            (author :full-affirmative s4e2)
            (author :full-affirmative s4e3)
            (author :full-affirmative s4e4)
            (author :full-affirmative s5e1)
            (author :full-affirmative s5e2)
            (author :full-affirmative s5e3)
            (author :full-affirmative s5e4)
            (author :full-affirmative s6e2)
            (author :full-affirmative s6e3)
            (author :full-affirmative s7e1)
            (author :full-affirmative s7e3)
            (author :full-affirmative s7e4)
            (author :full-affirmative s7e5)
            (author :full-affirmative s8e2)
            (author :full-affirmative s8e3)
            (author :full-affirmative s8e4)
            (author :full-affirmative s8e5)
            (author :full-affirmative s9e2)
            (author :full-affirmative s9e3)
            (author :full-affirmative s9e4)
            (author :full-affirmative s9e5)
            (author :full-affirmative s10e2)
            (author :full-affirmative s10e3)
            (author :full-affirmative s10e4)
            (author :full-affirmative s10e5)
            (author :full-affirmative s10e6)
            (author :full-affirmative s10e7)
            (author :full-affirmative s10e8)
            (author :full-affirmative s10e9)
            (author :full-affirmative s10e10)
            (author :full-affirmative s11e1)
            (author :full-affirmative s11e2)
            (author :full-negative s12e2)
            (author :full-affirmative s12e3)
            (author :full-affirmative s12e4)
            (author :full-affirmative s12e5)
            (author :full-affirmative s13e3)
            (author :full-affirmative s13e4)
            (author :partial-affirmative s13e5)
            (author :partial-affirmative s13e6)
            (author :full-affirmative s13e7)
            (author :neutral-affirmative s13e8)
            (author :full-affirmative s13e9)
            (author :full-affirmative s14e2)
            (author :full-affirmative s14e3)
            (author :full-affirmative s15e2)
            (author :full-affirmative s15e3)
            (author :full-affirmative s15e4)
            (author :full-affirmative s15e5)
            (author :full-affirmative s15e6)
            (author :partial-affirmative s15e8)
            (author :partial-affirmative s15e9)
            (author :full-affirmative s15e11)
            (author :full-affirmative s15e12)
            (author :full-affirmative s16e2)
            (author :full-affirmative s16e3)
            (author :full-affirmative s16e4)
            (author :full-affirmative s16e5)
            (author :full-affirmative s16e6)
            (author :full-affirmative s16e7)
            (author :full-affirmative s17e1)
            (author :full-affirmative s17e3)
            (author :full-affirmative s17e5)
            (author :full-affirmative s17e6)
            (author :full-affirmative s17e7)
            (author :full-affirmative s17e8)
            (author :partial-affirmative s17e9)
            (author :full-affirmative s18e3)
            (author :full-affirmative s18e4)
            (author :full-affirmative s18e5)
            (author :full-affirmative s18e6)
            (author :full-affirmative s18e7)
            (author :full-affirmative s19e2)
            (author :full-affirmative s19e3)
            (author :full-affirmative s19e4)
            (author :full-affirmative s19e6)
            (author :full-affirmative s19e7)
            (author :full-affirmative s19e8)
            (author :full-affirmative s19e9)
            (author :full-affirmative s19e10)
            (author :full-affirmative s20e1)
            (author :full-affirmative s21e2)
            (author :full-affirmative s21e3)
            (author :full-affirmative s21x2)
            (author :full-affirmative s22e2)
            (author :full-affirmative s22e3)
            (author :full-affirmative s22e4)
            (author :full-negative s22e6)
            (author :full-affirmative s22e7)
            (author :full-affirmative s22e8)
            (author :full-affirmative s23e2)
            (author :full-affirmative s23e3)
            (author :full-affirmative s23e4)
            (author :full-affirmative s23e5)
            (author :full-affirmative s23e6)
            (author :full-affirmative s24e2)
            (author :full-affirmative s24e3)
            (author :full-affirmative s24e4)
            (author :full-affirmative s25e2)
            (author :partial-affirmative s25e3)
            (author :full-affirmative s25e4)
            (author :full-affirmative s25e5)
            (author :full-affirmative s25e6)
            (author :full-affirmative s26e2)
            (author :full-affirmative s26e3)
            (author :full-affirmative s26e4)
            (author :full-affirmative s26e5)
            (author :full-affirmative s26e6)
            (author :full-affirmative s27e2)
            (author :full-affirmative s27e3)
            (author :full-affirmative s27e4)
            (author :full-affirmative s27e5)
            (author :full-negative s27e7)
            (author :full-affirmative s27e8)
            (author :full-affirmative s28e2)
            (author :full-affirmative s28e3)
            (author :full-affirmative s28e4)
            (author :full-affirmative s28e5)
            (author :full-affirmative s28e6)
            (author :full-affirmative s28e7)
            (author :full-affirmative s28e8)
            (author :full-affirmative s29e2)
            (author :full-affirmative s29e3)
            (author :full-affirmative s29e4)
            (author :full-affirmative s29e5)
            (author :full-affirmative s29e6)
            (author :full-affirmative s29e7)
            (author :full-affirmative s30e2)
            (author :full-affirmative s30e4)
            (author :full-affirmative s30e5)
            (author :full-affirmative s30e6)
            (author :full-negative s31e2)
            (author :full-affirmative s31e3)
            (author :full-affirmative s31e4)
            (author :full-affirmative s32e1)
            (author :full-affirmative s32e2)
            (author :full-affirmative s32e3)
            (author :full-negative s33e2)
            (author :full-affirmative s33e3)
            (author :full-affirmative s33e4)
            (author :full-affirmative s33e5)
            (author :full-affirmative s34e2)
            (author :full-affirmative s34e3)
            (author :full-affirmative s34e4)
            (author :full-affirmative s34e5)
            (author :full-affirmative s34e6)
            (author :full-affirmative s34e7)
            (author :full-affirmative s34e8)
            (author :full-affirmative s35e2)
            (author :full-affirmative s35e4)
            (author :full-affirmative s35e5)
            (author :full-affirmative s36e2)
            (author :full-affirmative s36e3)
            (author :full-affirmative s36e4)
            (author :full-affirmative s36e5)
            (author :full-affirmative s36e6)
            (author :full-affirmative s36e7)
            (author :full-affirmative s36e8)
            (author :full-affirmative s36e9)
            (author :full-affirmative s37e2)
            (author :full-affirmative s37e3)
            (author :full-affirmative s37e4)
            (author :full-affirmative s37e5)
            (author :full-affirmative s37e6)
            (author :full-affirmative s37e7)
            (author :full-affirmative s38e1)
            (author :full-affirmative s39e2)
            (author :full-affirmative s39e3)
            (author :full-affirmative s39e5)
            (author :full-affirmative s39e6)
            (author :full-negative s39e7)
            (author :full-affirmative s39e8)
            (author :full-affirmative s39e9)
            (author :full-affirmative s40e2)
            (author :full-affirmative s40e3)
            (author :full-affirmative s40e4)
            (author :full-affirmative s40e5)
            (author :full-affirmative s40e6)
            (author :full-affirmative s40e7)
            (author :full-affirmative s41e2)
            (author :full-affirmative s41e3)
            (author :full-affirmative s42e2)
            (author :full-affirmative s42e3)
            (author :full-affirmative s42e4)
            (author :full-affirmative s42e5)
            (author :full-affirmative s43e2)
            (author :full-affirmative s43e3)
            (author :full-affirmative s43e4)
            (author :full-affirmative s43e5)
            (author :full-affirmative s44e2)
            (author :full-affirmative s44e3)
            (author :full-affirmative s44e4)
            (author :full-affirmative s45e2)
            (author :full-affirmative s45e4)
            (author :full-affirmative s45e5)
            (author :full-affirmative s46e2)
            (author :full-affirmative s46e3)
            (author :full-affirmative s46e4)
            (author :full-affirmative s47e1)
            (author :full-affirmative s47e2)
            (author :full-affirmative s48e1)
            (author :full-affirmative s48e2)
            (author :full-affirmative s48e4)
            (author :full-affirmative s48e5)
            (author :full-affirmative s48e6)
            (author :full-affirmative s48e7)
            (author :full-affirmative s48e8)
            (author :full-affirmative s49e1)
            (author :full-affirmative s49e2)
            (author :full-affirmative s49e3)
            (author :full-negative s49e4)
            (author :full-affirmative s49e5)
            (author :full-affirmative s50e1)
            (author :full-affirmative s50e2)
            (author :full-affirmative s50e3)
            (author :full-affirmative s50e4)
            (author :full-affirmative s50e5)
            (author :full-affirmative s51e1)
            (author :full-affirmative s51e2)
            (author :full-affirmative s51e3)
            (author :full-affirmative s51e4)
            (author :full-affirmative s51e5)
            (author :full-affirmative s52e2)
            (author :full-affirmative s52e3)
            (author :full-affirmative s52e4)
            (author :full-affirmative s52e5)
            (author :full-affirmative s53e2)
            (author :full-affirmative s53e3)
            (author :full-affirmative s53e4)
            (author :full-affirmative s54e2)
            (author :full-affirmative s54e3)
            (author :full-affirmative s54e5)
            (author :full-affirmative s54e6)
            (author :full-affirmative s54e7)
            (author :full-affirmative s54e8)
            (author :full-affirmative s54e9)
            (author :full-affirmative s54e10)
            (author :full-affirmative s55e2)
            (author :full-affirmative s55e3)
            (author :full-affirmative s55e4)
            (author :full-affirmative s55e5)
            (author :full-affirmative s55e6)
            (author :full-affirmative s55e8)
            (author :full-affirmative s55e9)
            (author :full-affirmative s55e10)
            (author :full-affirmative s55e11)
            (author :full-affirmative s55e12)
            (author :full-affirmative s55e13)
            (author :full-affirmative s55e14)
            (author :full-affirmative s55e15)
            (author :full-affirmative s56e2)
            (author :full-affirmative s56e3)
            (author :full-affirmative s56e4)
            (author :full-affirmative s56e6)
            (author :full-affirmative s56e7)
            (author :full-affirmative s56e8)
            (author :full-affirmative s57e2)
            (author :full-affirmative s57e3)
            (author :full-affirmative s57e4)
            (author :full-affirmative s57e5)
            (author :full-affirmative s58e2)
            (author :full-affirmative s58e4)
            (author :full-affirmative s58e5)
            (author :full-affirmative s58e6)
            (author :full-affirmative s58e7)
            (author :full-negative s58e8)
            (author :full-affirmative s58e9)
            (author :full-affirmative s58e10)
            (author :partial-negative s59e1))
    :coref ((s1x1 :same-entity s35x5)
            (s35x5 :same-entity s52x1)
            (s3x1 :same-entity s4x1)
            (s4x1 :same-entity s31x1)
            (s31x1 :same-entity s33x1)
            (s33x1 :same-entity s52x4)
            (s3x4 :same-entity s7x2)
            (s3x4 :same-entity s10x8)
            (s10x8 :same-entity s13x5)
            (s13x5 :same-entity s14x1)
            (s14x1 :same-entity s19x1)
            (s19x1 :same-entity s23x1)
            (s23x1 :same-entity s26x1)
            (s26x1 :same-entity s27x1)
            (s27x1 :same-entity s29x1)
            (s29x1 :same-entity s31x3)
            (s3x14 :same-entity s5x4)
            (s5x4 :same-entity s7x1)
            (s7x1 :same-entity s12x1)
            (s12x1 :same-entity s16x1)
            (s16x1 :same-entity s22x1)
            (s22x1 :same-entity s24x1)
            (s24x1 :same-entity s25x1)
            (s25x1 :same-entity s26x2)
            (s3x15 :same-entity s5x5)
            (s5x5 :same-entity s13x3)
            (s13x3 :same-entity s21x1)
            (s21x1 :same-entity s23x6)
            (s23x6 :same-entity s34x2)
            (s34x2 :same-entity s55x11)
            (s9x2 :same-entity s10x1)
            (s10x1 :same-entity s11x1)
            (s11x1 :same-entity s15x1)
            (s15x1 :same-entity s16x2)
            (s16x2 :same-entity s17x1)
            (s17x1 :same-entity s18x8)
            (s18x8 :same-entity s20x2)
            (s20x2 :same-entity s26x5)
            (s26x5 :same-entity s28x7)
            (s28x7 :same-entity s49x6)
            (s3x8 :same-entity s5x8)
            (s5x8 :same-entity s14x10)
            (s14x10 :same-entity s17x7)
            (s17x7 :same-entity s21x12)
            (s21x12 :same-entity s40x7)
            (s40x7 :same-entity s41x9)
            (s41x9 :same-entity s45x3)
            (s45x3 :same-entity s46x3)
            (s6x1 :same-entity s41x8)
            (s41x8 :same-entity s45x8)
            (s45x8 :same-entity s51x5)
            (s13x4 :same-entity s21x6)
            (s21x6 :same-entity s39x15)
            (s39x15 :same-entity s43x7)
            (s43x7 :same-entity s45x4)
            (s30x9 :same-entity s41x10)
            (s41x10 :same-entity s46x2)
            (s46x2 :same-entity s48x10)
            (s13x7 :same-entity s14x2)
            (s34x1 :same-entity s40x2)
            (s30x10 :same-entity s48x4)
            (s39x1 :same-entity s37x1)
            (s37x1 :same-entity s48x3)
            (s48x3 :same-entity s58x8)
            (s6e3 :same-event s7e5)
            (s1e4 :same-event s52e2)
            (s3e6 :same-event s9e2)
            (s31e3 :same-event s3e6)
            (s4e2 :same-event s52e3)
            (s37x14 :same-entity s55x17)
            (s37x14 :same-entity s58x6))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / identity-91
        :ARG1 (s1c / show
            :name (s1d / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :ARG2 (s1e / 集
            :ord (s1f / ordinal-entity :value 5)
            :part (s1g / 系列
                :ord (s1h / ordinal-entity :value 3)
                :part (s1i / show
                    :name (s1j / name :op1 "异世" :op2 "奇人")
                    :ARG1-of (s1k / identity-91
                        :ARG2 (s1l / 电视剧
                            :topic (s1m / 科幻)
                            :place (s1n / country
                                :name (s1o / name :op1 "英国")))
                        :aspect state))))
        :aspect state)
    :op2 (s1p / 播放-01
        :ARG0 (s1q / company
            :name (s1r / name :op1 "BBC" :op2 "One"))
        :ARG1 s1c
        :temporal (s1s / date-entity :year 2007 :month 4 :day 28)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / have-91
    :ARG1 (s2b / 人
        :ARG0-of (s2c / 出演-00
            :ARG1 (s2d / individual-person
                :name (s2e / name :op1 "格拉斯")
                :mod (s2f / ethnic-group
                    :name (s2g / name :op1 "戴" :op2 "立克")))
            :aspect state))
    :ARG2 (s2h / 戏份
        :mod (s2i / 重
            :degree intensifier))
    :topic (s2j / 演员)
    :mod (s2k / 也)
    :ARG1-of (s2l / subtract-91
        :ARG2 (s2m / and
            :op1 (s2n / individual-person
                :name (s2o / name :op1 "戴维" :op2 "·" :op3 "田纳特")
                :mod (s2p / 固有)
                :ARG0-of (s2q / 饰演-01
                    :ARG1 (s2r / 博士)
                    :aspect state))
            :op2 (s2s / individual-person
                :name (s2t / name :op1 "费马" :op2 "·" :op3 "阿吉曼")
                :ARG0-of (s2u / 扮演-01
                    :ARG1 (s2v / individual-person
                        :name (s2w / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
                    :aspect state))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 继承-01
        :ARG0 (s3c / 集
            :mod (s3d / 这))
        :ARG1 (s3e / show
            :name (s3f / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3g / 讲述-01
        :ARG0 s3c
        :ARG1 (s3h / 试图-01
            :ARG0 (s3i / ethnic-group
                :name (s3j / name :op1 "戴" :op2 "立克"))
            :ARG1 (s3k / 改造-01
                :ARG0 s3i
                :ARG1 (s3l / 人类
                    :quant (s3m / 所有))
                :ARG2 (s3n / 同类
                    :possessor s3i)
                :medium (s3o / building
                    :name (s3p / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect activity)
        :aspect state)
    :op3 (s3q / 阻止-01
        :ARG0 (s3r / 人
            :quant (s3s / 众))
        :ARG1 (s3t / 阴谋
            :possessor s3i)
        :mod (s3u / 成功)
        :manner (s3v / 合作-01
            :ARG0 (s3w / and
                :op1 (s3x / 博士)
                :op2 (s3y / individual-person
                    :name (s3z / name :op1 "琼斯")))
            :aspect state)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 吸引-02
        :ARG0 (s4c / 集
            :mod (s4d / 这))
        :ARG1 (s4e / 人
            :quant 6970000)
        :ARG2 (s4f / 收看-01
            :ARG0 s4e
            :aspect performance)
        :temporal (s4g / 最终)
        :mod (s4h / 共)
        :aspect performance)
    :op2 (s4i / 为主-01
        :ARG0 (s4j / 评价-01
            :aspect state)
        :ARG1 (s4k / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 提到-01
    :ARG0 (s5b / 上集)
    :ARG1 (s5c / 到-01
        :ARG0 (s5d / and
            :op1 (s5e / 博士)
            :op2 (s5f / individual-person
                :name (s5g / name :op1 "琼斯")))
        :ARG1 (s5h / city
            :name (s5i / name :op1 "纽约")
            :temporal (s5j / date-entity :year 1930))
        :purpose (s5k / 见证-01
            :ARG0 s5d
            :ARG1 (s5l / 落成-01
                :ARG1 (s5m / building
                    :name (s5n / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 出现-01
        :ARG0 (s6c / park
            :name (s6d / name :op1 "中央公园"))
        :ARG1 (s6e / 人口
            :quant (s6f / 大量)
            :ARG0-of (s6g / 失踪-01
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7b / 发现-01
        :ARG0 (s7c / 博士)
        :ARG1 (s7d / 余下-01
            :ARG0 (s7e / ethnic-group
                :name (s7f / name :op1 "戴" :op2 "立克"))
            :ARG1 (s7g / 人
                :quant 4)
            :temporal (s7h / 后
                :op1 (s7i / show
                    :name (s7j / name :op1 "背水一战")))
            :mod (s7k / 仅)
            :aspect state)
        :temporal (s7l / 后
            :op1 (s7m / 查明-01
                :aspect performance))
        :aspect performance)
    :op2 (s7n / 逃亡-01
        :ARG0 s7e
        :ARG1 (s7o / 时代
            :mod (s7p / 这))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8b / 掳走-01
        :ARG0 (s8c / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8d / 人类)
        :purpose (s8e / 壮大-01
            :ARG0 s8c
            :ARG1 (s8f / 势力
                :possessor s8c)
            :aspect process)
        :aspect performance)
    :op2 (s8g / 合成-01
        :ARG0 s8c
        :ARG1 (s8h / 人
            :ARG0-of (s8i / 具-01
                :ARG1 (s8j / 智慧)
                :aspect state))
        :ARG2 (s8k / 人
            :mod (s8l / ethnic-group
                :name (s8m / name :op1 "戴" :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9b / 改造-01
        :ARG0 (s9c / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s9d / 人类
            :ord (s9e / ordinal-entity :value 1 :unit (s9f / 名))
            :ARG1-of (s9g / identity-91
                :ARG2 (s9h / individual-person
                    :name (s9i / name :op1 "格拉斯")
                    :ARG1-of (s9j / identity-91
                        :ARG2 (s9k / 富商)
                        :aspect state))
                :aspect state))
        :ARG2 (s9l / 人
            :mod (s9m / ethnic-group
                :name (s9n / name :op1 "戴" :op2 "立克")))
        :mod (s9o / 已)
        :mod (s9p / 成功)
        :aspect performance)
    :op2 (s9q / 推举-01
        :ARG0 s9c
        :ARG1 s9h
        :ARG2 (s9r / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 称-02
    :ARG0 (s10b / individual-person
        :name (s10c / name :op1 "格拉斯"))
    :ARG1 (s10d / and
        :op1 (s10e / 感觉-01
            :ARG0 (s10f / person
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s10g / 体验
                :mod (s10h / 前所未有)
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10j / 感情)
                    :aspect state))
            :temporal (s10k / 后
                :op1 (s10l / 当上-01
                    :ARG0 s10f
                    :ARG1 (s10m / 人
                        :mod (s10n / ethnic-group
                            :name (s10o / name :op1 "戴" :op2 "立克")))
                    :aspect performance))
            :aspect state)
        :op2 (s10p / 认为-01
            :ARG0 s10f
            :ARG1 (s10q / 拥有-01
                :ARG0 s10n
                :ARG1 s10j
                :mod (s10r / 应)
                :purpose (s10s / 进步-01
                    :ARG0 s10n
                    :manner (s10t / 真正)
                    :aspect process)
                :aspect state)
            :aspect state)
        :op3 (s10u / 提倡-01
            :ARG0 s10f
            :ARG1 (s10v / 合-01
                :ARG1 (s10w / and
                    :op1 (s10x / 人类)
                    :op2 s10n)
                :ARG2 1
                :aspect performance)
            :manner (s10y / 极力)
            :aspect habitual))
    :aspect state)

# ::snt 11
# sentence level graph:
(s11a / 打算-01
    :ARG0 (s11b / person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s11c / 合成-01
        :ARG0 s11b
        :ARG1 (s11d / 人
            :example (s11e / and
                :op1 (s11f / individual-person
                    :name (s11g / name :op1 "琼斯"))
                :op2 (s11h / 等)))
        :ARG2 (s11i / 人
            :mod (s11j / ethnic-group
                :name (s11k / name :op1 "戴" :op2 "立克")))
        :aspect performance)
    :reason (s11l / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12b / 同意-01
        :polarity -
        :ARG0 (s12c / 博士)
        :aspect state)
    :op2 (s12d / 利用-01
        :ARG0 s12c
        :ARG1 (s12e / 协助-02
            :ARG0 s12c
            :ARG1 (s12f / 人
                :quant (s12g / 众))
            :ARG2 (s12h / 逃走-01
                :ARG0 s12f
                :aspect performance)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / 告诉-01
        :ARG0 (s13c / and
            :op1 (s13d / 博士)
            :op2 (s13e / individual-person
                :name (s13f / name :op1 "琼斯")))
        :ARG1 (s13g / 发动-01
            :ARG0 (s13h / ethnic-group
                :name (s13i / name :op1 "戴" :op2 "立克"))
            :ARG1 (s13j / 袭击-01
                :quant 1
                :unit (s13k / 场)
                :aspect performance)
            :aspect performance)
        :ARG2 (s13l / individual-person
            :name (s13m / name :op1 "所罗门"))
        :temporal (s13n / 回到-01
            :ARG0 s13c
            :ARG1 (s13o / city-district
                :name (s13p / name :op1 "胡佛" :op2 "村"))
            :aspect performance)
        :aspect performance)
    :ARG2 (s13q / 认为-01
        :ARG0 s13l
        :ARG1 (s13r / 化解-01
            :ARG1 (s13s / 危机
                :mod (s13t / 这场))
            :medium (s13u / 谈判-01
                :aspect process)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / contrast-91
    :op1 (s14b / 杀害-01
        :ARG0 (s14c / ethnic-group
            :name (s14d / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14e / person
            :refer-person 3rd
            :refer-number singular)
        :mod (s14f / 也)
        :mod (s14g / 不料)
        :aspect performance)
    :op2 (s14h / 带到-01
        :ARG0 (s14i / ethnic-group
            :name (s14j / name :op1 "戴" :op2 "立克")
            :mod (s14k / 一众))
        :ARG1 (s14l / 博士)
        :ARG2 (s14m / 实验室
            :quant 1
            :unit (s14n / 个)
            :part-of (s14o / building
                :name (s14p / name :op1 "帝国大厦")))
        :cause (s14q / 指令
            :possessor (s14r / individual-person
                :name (s14s / name :op1 "格拉斯")))
        :mod (s14t / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / 继续-01
        :ARG1 (s15c / 游说-01
            :ARG0 (s15d / individual-person
                :name (s15e / name :op1 "格拉斯"))
            :ARG1 (s15f / 博士)
            :ARG2 (s15g / 计划-01
                :ARG0 s15d
                :ARG1 (s15h / 合成-01
                    :aspect performance)
                :aspect state)
            :aspect activity)
        :aspect process)
    :op2 (s15i / 指-02
        :ARG0 s15d
        :ARG1 (s15j / and
            :op1 (s15k / 到-01
                :ARG0 (s15l / person
                    :refer-person 3rd
                    :refer-number plural)
                :ARG1 (s15m / 星球
                    :mod (s15n / 新)
                    :quant 1
                    :unit (s15o / 个))
                :companion (s15p / 人
                    :mod (s15q / ethnic-group
                        :name (s15r / name :op1 "戴" :op2 "立克")))
                :purpose (s15s / 重过-01
                    :ARG0 s15l
                    :ARG1 (s15t / 新生)
                    :aspect process)
                :aspect performance)
            :op2 (s15u / 改掉-01
                :ARG0 s15l
                :ARG1 (s15v / 惯性
                    :mod (s15w / and
                        :op1 (s15x / 入侵)
                        :op2 (s15y / 杀戮)))
                :aspect performance))
        :manner (s15z / 退而求其次)
        :aspect state))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 同意-01
        :ARG0 (s16c / 博士)
        :aspect state)
    :op2 (s16d / 协助-02
        :ARG0 s16c
        :ARG1 (s16e / individual-person
            :name (s16f / name :op1 "格拉斯"))
        :ARG2 (s16g / 注入-01
            :ARG0 s16e
            :ARG1 (s16h / DNA
                :possessor (s16i / ethnic-group
                    :name (s16j / name :op1 "戴" :op2 "立克")))
            :ARG2 (s16k / 人
                :place (s16l / planet
                    :name (s16m / name :op1 "地球"))
                :ARG1-of (s16n / 死-01
                    :mod (s16o / 已)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :op3 (s16p / 令-01
        :ARG0 s16g
        :ARG1 s16k
        :ARG2 (s16q / 成为-01
            :ARG0 s16k
            :ARG1 (s16r / 人
                :mod s16i)
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / implicit-predicate)
    :op2 (s17c / 解释-01
        :ARG0 (s17d / individual-person
            :name (s17e / name :op1 "格拉斯"))
        :ARG1 (s17f / and
            :op1 (s17g / 建立-01
                :ARG0 (s17h / person
                    :refer-person 3rd
                    :refer-number plural)
                :ARG1 (s17i / building
                    :name (s17j / name :op1 "帝国大厦"))
                :place (s17k / city
                    :name (s17l / name :op1 "纽约"))
                :manner (s17m / 身份
                    :ARG1-of (s17n / identity-91
                        :ARG2 (s17o / 业主)
                        :aspect state))
                :cause (s17p / 需要-01
                    :ARG0 (s17q / 基因工程
                        :mod (s17r / 这))
                    :ARG1 (s17s / 能源
                        :quant (s17t / 大量))
                    :aspect state)
                :aspect performance)
            :op2 (s17u / 安装-01
                :ARG0 s17h
                :ARG1 (s17v / 接收器
                    :mod (s17w / 特别)
                    :quant 1
                    :unit (s17x / 个))
                :place (s17y / 天台)
                :aspect performance)
            :op3 (s17z / 变成-01
                :ARG1 (s17a2 / 人类
                    :mod (s17b2 / 这些))
                :ARG2 (s17c2 / 人
                    :mod (s17d2 / ethnic-group
                        :name (s17e2 / name :op1 "戴" :op2 "立克")))
                :temporal (s17f2 / 后
                    :op1 (s17g2 / temporal-quantity
                        :quant (s17h2 / 十多)
                        :unit (s17i2 / 分钟)))
                :aspect performance))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 完成-01
        :ARG1 (s18c / 基因工程)
        :mod (s18d / 已)
        :temporal (s18e / 这时)
        :aspect performance)
    :op2 (s18f / 等待-01
        :ARG0 (s18g / 人
            :quant (s18h / 众))
        :ARG1 (s18i / 来临-01
            :ARG1 (s18j / 耀斑)
            :aspect performance)
        :aspect process)
    :op3 (s18k / 发现-01
        :ARG0 (s18l / individual-person
            :name (s18m / name :op1 "格拉斯"))
        :ARG1 (s18n / 出现-01
            :ARG0 (s18o / 基因)
            :ARG1 (s18p / 异常)
            :aspect performance)
        :manner (s18q / 忽然)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / have-reason-91
    :ARG1 (s19b / implicit-predicate)
    :ARG2 (s19c / and
        :op1 (s19d / 怀疑-01
            :ARG0 (s19e / 其余
                :part (s19f / ethnic-group
                    :name (s19g / name :op1 "戴" :op2 "立克")))
            :ARG1 (s19h / individual-person
                :name (s19i / name :op1 "格拉斯"))
            :mod (s19j / 已)
            :aspect state)
        :op2 (s19k / 认为-01
            :ARG0 s19e
            :ARG1 (s19l / and
                :op1 (s19m / 软-01
                    :ARG0 (s19n / 态度
                        :possessor s19h)
                    :mod (s19o / 偏)
                    :aspect state)
                :op2 (s19p / 格格不入-01
                    :ARG0 s19n
                    :ARG1 (s19q / 作风
                        :possessor s19f
                        :temporal (s19r / 过去))
                    :aspect state))
            :aspect state)
        :op3 (s19s / 动-01
            :ARG0 s19e
            :ARG1 (s19t / 手脚)
            :place (s19u / 工程)
            :reason (s19v / thing
                :refer-person 3rd
                :refer-number singular)
            :aspect performance)
        :op4 (s19w / 令-01
            :ARG0 s19s
            :ARG1 (s19x / 人类)
            :ARG2 (s19y / 变成-01
                :ARG1 s19x
                :ARG2 (s19z / ethnic-group
                    :name (s19a2 / name :op1 "戴" :op2 "立克"))
                :manner (s19b2 / 直接)
                :aspect performance)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20a / 制伏-00
    :ARG0 (s20b / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s20c / individual-person
        :name (s20d / name :op1 "格拉斯"))
    :mod (s20e / 还)
    :temporal (s20f / 同时)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21b / 明白-01
        :ARG0 (s21c / individual-person
            :name (s21d / name :op1 "琼斯"))
        :ARG1 (s21e / 指示-02
            :ARG0 (s21f / 博士)
            :ARG1 s21c
            :temporal (s21g / 此前)
            :place (s21h / city-district
                :name (s21i / name :op1 "胡佛" :op2 "村"))
            :aspect performance)
        :temporal (s21j / 终于)
        :mod (s21k / 另一边厢)
        :aspect performance)
    :op2 (s21l / 到-01
        :ARG0 (s21m / and
            :op1 s21c
            :op2 (s21n / individual-person
                :name (s21o / name :op1 "塔罗" :op2 "拉")))
        :ARG1 (s21p / 天台
            :part-of (s21q / building
                :name (s21r / name :op1 "帝国大厦")))
        :manner (s21s / 走-01
            :aspect activity)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / consecutive
    :op1 (s22b / 赶到-01
        :ARG0 (s22c / 博士)
        :ARG1 (s22d / 天台)
        :mod (s22e / 也)
        :temporal (s22f / 这时)
        :aspect performance)
    :op2 (s22g / 试图-01
        :ARG0 s22c
        :ARG1 (s22h / 拆走-00
            :ARG0 s22c
            :ARG1 (s22i / 接收器
                :mod (s22j / 那))
            :aspect performance)
        :aspect activity)
    :op3 (s22k / 昏倒-01
        :ARG0 s22c
        :cause (s22l / 击-01
            :ARG0 (s22m / 闪电)
            :ARG1 s22c
            :aspect performance)
        :substitute (s22n / 成功-01
            :polarity -
            :ARG0 s22c
            :aspect performance)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23a / consecutive
    :op1 (s23b / 派出-01
        :ARG0 (s23c / ethnic-group
            :name (s23d / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23e / 奴隶
            :mod (s23f / 猪))
        :ARG2 (s23g / 试图-01
            :ARG0 s23e
            :ARG1 (s23h / 杀掉-01
                :ARG0 s23e
                :ARG1 (s23i / 博士)
                :aspect performance)
            :aspect activity)
        :temporal (s23j / 此时)
        :aspect performance)
    :op2 (s23k / 幸免于难-01
        :ARG0 s23i
        :cause (s23l / 救-01
            :ARG0 (s23m / individual-person
                :name (s23n / name :op1 "琼斯"))
            :ARG1 s23i
            :manner (s23o / 出手)
            :aspect performance)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24b / 醒来-01
        :ARG0 (s24c / 博士)
        :temporal (s24d / 后
            :op1 (s24e / 不久))
        :aspect performance)
    :op2 (s24f / 意识-01
        :ARG0 s24c
        :ARG1 (s24g / 改造-01
            :ARG1 (s24h / 人
                :refer-number plural)
            :ARG2 (s24i / ethnic-group
                :name (s24j / name :op1 "戴" :op2 "立克"))
            :mod (s24k / 已)
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / consecutive
    :op1 (s25b / 深信-01
        :ARG0 (s25c / 博士)
        :ARG1 (s25d / 改造-01
            :ARG0 (s25e / ethnic-group
                :name (s25f / name :op1 "戴" :op2 "立克"))
            :ARG1 (s25g / 人类
                :quant (s25h / 更多))
            :aspect performance)
        :aspect state)
    :op2 (s25i / 诱使-00
        :ARG0 s25c
        :ARG1 s25e
        :ARG2 (s25j / 来到-01
            :ARG0 s25e
            :ARG1 (s25k / 剧院
                :place-of (s25l / 工作-01
                    :ARG0 (s25m / individual-person
                        :name (s25n / name :op1 "塔罗" :op2 "拉"))
                    :aspect habitual))
            :aspect performance)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 试图-01
        :ARG0 (s26c / ethnic-group
            :name (s26d / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26e / 杀死-01
            :ARG0 s26c
            :ARG1 (s26f / 博士)
            :aspect performance)
        :temporal (s26g / 后
            :op1 (s26h / 发现-01
                :ARG0 s26c
                :ARG1 (s26i / 踪影
                    :possessor s26f)
                :aspect performance))
        :aspect activity)
    :op2 (s26j / 救-01
        :ARG0 (s26k / individual-person
            :name (s26l / name :op1 "格拉斯"))
        :ARG1 s26f
        :manner (s26m / 舍身取命-00)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / but-91
    :ARG1 (s27b / 令-01
        :ARG0 (s27c / ethnic-group
            :name (s27d / name :op1 "戴" :op2 "立克"))
        :ARG1 (s27e / ethnic-group
            :name (s27f / name :op1 "戴" :op2 "立克")
            :ARG1-of (s27g / 改造-01
                :temporal (s27h / 刚)
                :aspect performance))
        :ARG2 (s27i / 攻击-01
            :ARG0 s27e
            :ARG1 (s27j / 博士)
            :aspect performance)
        :aspect performance)
    :ARG2 (s27k / 开火-01
        :ARG0 s27e
        :ARG1 s27c
        :substitute (s27l / 服从-01
            :polarity -
            :ARG0 s27e
            :ARG1 (s27m / 指令)
            :aspect performance)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / have-reason-91
    :ARG1 (s28b / implicit-predicate)
    :ARG2 (s28c / 令-01
        :ARG0 (s28d / 加入-02
            :ARG0 (s28e / 博士)
            :ARG1 (s28f / 基因
                :possessor (s28g / ethnic-group
                    :name (s28h / name :op1 "时间" :op2 "领主")))
            :manner (s28i / 悄悄地)
            :mod (s28j / 还)
            :temporal (s28k / 协助-02
                :ARG0 s28e
                :ARG1 (s28l / individual-person
                    :name (s28m / name :op1 "格拉斯"))
                :ARG2 (s28n / 进入-01
                    :ARG0 s28l
                    :ARG1 (s28o / 基因工程)
                    :aspect performance)
                :aspect state)
            :aspect performance)
        :ARG1 (s28p / ethnic-group
            :name (s28q / name :op1 "戴" :op2 "立克")
            :ARG1-of (s28r / 改造-01
                :aspect performance))
        :ARG2 (s28s / have-91
            :ARG1 s28p
            :ARG2 (s28t / 意识
                :mod (s28u / 反抗-01
                    :aspect state))
            :aspect state)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 不敌-01
        :ARG0 (s29c / ethnic-group
            :name (s29d / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29e / 袭击-01
            :instrument (s29f / 火力
                :mod (s29g / 强劲))
            :aspect performance)
        :aspect performance)
    :op2 (s29h / 全军覆没-01
        :ARG0 s29c
        :mod (s29i / 几乎)
        :aspect performance)
    :op3 (s29j / 决定-01
        :ARG0 (s29k / ethnic-group
            :name (s29l / name :op1 "戴" :op2 "立克")
            :quant 1
            :unit (s29m / 台)
            :ARG1-of (s29n / 硕果仅存-01
                :aspect state))
        :ARG1 (s29o / 逃-01
            :ARG0 s29k
            :ARG1 (s29p / 时空
                :mod (s29q / 别)
                :quant 1
                :unit (s29r / 个))
            :aspect performance)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / consecutive
    :op1 (s30b / 道别-01
        :ARG0 (s30c / and
            :op1 (s30d / 博士)
            :op2 (s30e / individual-person
                :name (s30f / name :op1 "钟斯")))
        :ARG1 (s30g / 人
            :example (s30h / and
                :op1 (s30i / individual-person
                    :name (s30j / name :op1 "培" :op2 "罗拉"))
                :op2 (s30k / 等)))
        :aspect performance)
    :op2 (s30l / 回到-01
        :ARG0 s30c
        :ARG1 (s30m / 底部
            :part-of (s30n / work-of-art
                :name (s30o / name :op1 "自由" :op2 "神像")))
        :aspect performance)
    :op3 (s30p / 离开-01
        :ARG0 s30c
        :manner (s30q / 乘坐-01
            :ARG0 s30c
            :ARG1 (s30r / ship
                :name (s30s / name :op1 "TARDIS"))
            :aspect performance)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / identity-91
        :polarity -
        :ARG1 (s31c / 集
            :mod (s31d / 这))
        :ARG2 (s31e / 改造-01
            :ARG0 (s31f / ethnic-group
                :name (s31g / name :op1 "戴" :op2 "立克"))
            :ARG1 (s31h / 人类)
            :ARG2 (s31i / 同类
                :possessor s31f)
            :ord (s31j / ordinal-entity :value 1 :unit (s31k / 次))
            :aspect performance)
        :aspect state)
    :op2 (s31l / have-91
        :ARG1 s31f
        :ARG2 (s31m / 计划
            :mod (s31n / 此))
        :topic (s31o / show
            :name (s31p / name :op1 "背水一战"))
        :mod (s31q / 就)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / 目睹-01
    :ARG0 (s32b / implicit-argument)
    :ARG1 (s32c / 成为-01
        :ARG0 (s32d / 女子
            :mod (s32e / 神秘)
            :ARG1-of (s32f / identity-91
                :ARG2 (s32g / individual-person
                    :name (s32h / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德"))
                :aspect state))
        :ARG1 (s32i / ethnic-group
            :name (s32j / name :op1 "戴" :op2 "立克"))
        :aspect performance)
    :place (s32k / 集
        :quant 1
        :part (s32l / 系列
            :ord (s32m / ordinal-entity :value 8)))
    :manner (s32n / 亲眼)
    :mod (s32o / 就)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33b / identity-91
        :polarity -
        :ARG1 (s33c / 集
            :mod (s33d / 这))
        :ARG2 (s33e / 剧集
            :ord (s33f / ordinal-entity :value 1 :unit (s33g / 部))
            :mod (s33h / show
                :name (s33i / name :op1 "异世" :op2 "奇人"))
            :ARG1-of (s33j / 为-02
                :ARG0 (s33k / building
                    :name (s33l / name :op1 "帝国大厦"))
                :ARG1 (s33m / 背景)
                :aspect state))
        :mod (s33n / 也)
        :aspect state)
    :op2 (s33o / 到-01
        :ARG0 (s33p / 博士)
        :ARG1 (s33q / 这儿)
        :place (s33r / show
            :name (s33s / name :op1 "追捕")
            :temporal (s33t / date-entity :year 1966))
        :mod (s33u / 就)
        :aspect performance)
    :op3 (s33v / identity-91
        :ARG1 (s33w / 对手
            :possessor s33p)
        :ARG2 (s33x / ethnic-group
            :name (s33y / name :op1 "戴" :op2 "立克"))
        :mod (s33z / 正是)
        :aspect state))

# ::snt 34
# sentence level graph:
(s34a / consecutive
    :op1 (s34b / 问-01
        :ARG0 (s34c / individual-person
            :name (s34d / name :op1 "塔罗" :op2 "拉"))
        :ARG1 (s34e / 认识-01
            :ARG0 (s34f / individual-person
                :name (s34g / name :op1 "琼斯"))
            :ARG1 (s34h / 博士)
            :manner (s34i / umr-unknown)
            :aspect state)
        :ARG2 s34f
        :temporal (s34j / 闲聊-01
            :ARG0 (s34k / and
                :op1 s34c
                :op2 s34f)
            :aspect activity)
        :aspect performance)
    :op2 (s34l / 指-02
        :ARG0 s34f
        :ARG1 (s34m / 相识-01
            :ARG0 (s34n / person
                :refer-person 3rd
                :refer-number plural)
            :place (s34o / 医院)
            :aspect state)
        :aspect performance)
    :op3 (s34p / identity-91
        :ARG1 s34m
        :ARG2 (s34q / 相遇-01
            :ARG0 (s34r / 人
                :quant 2)
            :ord (s34s / ordinal-entity :value 1)
            :place (s34t / show
                :name (s34u / name :op1 "史密斯" :op2 "与" :op3 "琼斯"))
            :aspect performance)
        :aspect state))

# ::snt 35
# sentence level graph:
(s35a / but-91
    :ARG1 (s35b / 编写-01
        :ARG0 (s35c / individual-person
            :name (s35d / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35e / 剧本
            :possessor (s35f / show
                :name (s35g / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")))
        :temporal (s35h / 原本)
        :aspect performance)
    :ARG2 (s35i / consecutive
        :op1 (s35j / 出任-01
            :ARG0 s35c
            :ARG1 (s35k / 编剧-00
                :ARG0 s35c
                :ARG1 (s35l / show
                    :name (s35m / name :op1 "眨眼"))
                :aspect state)
            :temporal (s35n / 后来)
            :aspect performance)
        :op2 (s35o / 交-01
            :ARG1 (s35p / 剧本
                :possessor (s35q / 集
                    :mod (s35r / 这)))
            :ARG2 (s35s / 负责-01
                :ARG0 (s35t / implicit-argument)
                :aspect state)
            :mod (s35u / 才)
            :aspect performance)))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 安排-01
        :ARG1 (s36c / 设在-01
            :ARG1 (s36d / 背景
                :possessor (s36e / 集
                    :mod (s36f / 这)))
            :ARG2 (s36g / date-entity :year 1930)
            :aspect state)
        :manner (s36h / 特意)
        :temporal (s36i / 同时)
        :aspect performance)
    :op2 (s36j / 认为-01
        :ARG0 (s36k / individual-person
            :name (s36l / name :op1 "戴维斯"))
        :ARG1 (s36m / 侧重-01
            :ARG1 (s36n / 系列
                :quant 2
                :unit (s36o / 个)
                :mod (s36p / 过去))
            :ARG2 (s36q / and
                :op1 (s36r / 当代)
                :op2 (s36s / 未来))
            :degree (s36t / 过于)
            :aspect state)
        :aspect state)
    :op3 (s36u / 认为-01
        :ARG0 s36k
        :ARG1 (s36v / 吸引-01
            :ARG0 (s36w / 制作-01
                :ARG1 (s36x / 剧集
                    :ARG0-of (s36y / 有关-01
                        :ARG2 (s36z / 过凡)
                        :aspect state))
                :aspect performance)
            :ARG1 (s36a2 / 目光
                :possessor (s36b2 / 观众))
            :aspect performance)
        :reason (s36c2 / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect state))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37b / 观看-01
        :ARG0 (s37c / individual-person
            :name (s37d / name :op1 "雷娜"))
        :ARG1 (s37e / 电影
            :quant (s37f / 一些)
            :mod (s37g / 旧时)
            :topic (s37h / 怪兽)
            :ARG0-of (s37i / 包括-01
                :ARG1 (s37j / work-of-art
                    :name (s37k / name :op1 "科学" :op2 "怪人")
                    :ARG1-of (s37l / 上映-01
                        :temporal (s37m / date-entity :year 1931)
                        :aspect performance))
                :aspect state))
        :manner (s37n / 特意)
        :reason (s37o / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op2 (s37p / 令-01
        :ARG0 (s37q / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 s37c
        :ARG2 (s37r / 为-02
            :ARG0 (s37s / event
                :name (s37t / name :op1 "大" :op2 "萧条"))
            :ARG1 (s37u / 时代背景
                :part-of (s37v / 集
                    :mod (s37w / 这)))
            :temporal (s37x / 最终)
            :aspect performance)
        :mod (s37y / 也)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / have-91
    :ARG1 (s38b / and
        :op1 (s38c / 稿
            :ord (s38d / ordinal-entity :value 1)
            :possessor (s38e / 集
                :mod (s38f / 这)))
        :op2 (s38g / 剧本
            :mod (s38h / 最终)))
    :ARG2 (s38i / 出入
        :quant (s38j / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39a / have-example-91
    :ARG1 (s39b / implicit-predicate)
    :ARG2 (s39c / but-91
        :ARG1 (s39d / 打算-01
            :ARG0 (s39e / individual-person
                :name (s39f / name :op1 "雷娜"))
            :ARG1 (s39g / 设-01
                :ARG1 (s39h / 背景)
                :ARG3 (s39i / 内
                    :op1 (s39j / 酒吧))
                :aspect performance)
            :temporal (s39k / 起初)
            :aspect state)
        :ARG2 (s39l / consecutive
            :op1 (s39m / 认为-01
                :ARG0 (s39n / individual-person
                    :name (s39o / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯")
                    :ARG1-of (s39p / identity-91
                        :ARG2 (s39q / and
                            :op1 (s39r / 制作人
                                :mod (s39s / 执行))
                            :op2 (s39t / 编剧
                                :mod (s39u / 总)))
                        :aspect state))
                :ARG1 (s39v / 相符-01
                    :polarity -
                    :ARG0 (s39w / 风格
                        :possessor (s39x / 爵士乐
                            :ARG1-of (s39y / 播出-01
                                :place s39j
                                :aspect performance)))
                    :ARG1 (s39z / 剧情)
                    :aspect state)
                :aspect state)
            :op2 (s39a2 / 改-01
                :ARG0 s39e
                :ARG1 s39h
                :ARG2 (s39b2 / city-district
                    :name (s39c2 / name :op1 "胡佛" :op2 "村"))
                :temporal (s39d2 / 最终)
                :aspect performance))))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / implicit-predicate)
    :op2 (s40c / 删除-01
        :ARG1 (s40d / 情节
            :ARG1-of (s40e / identity-91
                :ARG2 (s40f / 发现-01
                    :ARG0 (s40g / individual-person
                        :name (s40h / name :op1 "塔罗" :op2 "拉"))
                    :ARG1 (s40i / 笼子
                        :quant 1
                        :unit (s40j / 个)
                        :ARG1-of (s40k / 装满-01
                            :ARG2 (s40l / 品
                                :mod (s40m / 失败)
                                :mod (s40n / 实验
                                    :topic (s40o / 改造-01
                                        :ARG1 (s40p / 人
                                            :mod (s40q / ethnic-group
                                                :name (s40r / name :op1 "戴" :op2 "立克")))
                                        :aspect performance)))
                            :aspect state))
                    :place (s40s / building
                        :name (s40t / name :op1 "帝国大厦"))
                    :aspect performance)
                :aspect state))
        :mod (s40u / 也)
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / 取景-01
    :ARG0 (s41b / 镜头
        :quant (s41c / 大部份)
        :possessor (s41d / 集
            :mod (s41e / 这))
        :ARG0-of (s41f / 包括-01
            :ARG1 (s41g / and
                :op1 (s41h / park
                    :name (s41i / name :op1 "中央公园"))
                :op2 (s41j / building
                    :name (s41k / name :op1 "帝国大厦"))
                :op3 (s41l / work-of-art
                    :name (s41m / name :op1 "自由" :op2 "神像")))
            :aspect state))
    :ARG1 (s41n / city
        :name (s41o / name :op1 "纽约"))
    :mod (s41p / 都)
    :aspect habitual)

# ::snt 42
# sentence level graph:
(s42a / 完成-01
    :ARG0 (s42b / individual-person
        :name (s42c / name :op1 "占士" :op2 "·" :op3 "史唐")
        :ARG1-of (s42d / identity-91
            :ARG2 (s42e / 导演)
            :aspect state))
    :ARG1 (s42f / 拍摄-01
        :mod (s42g / 外景)
        :quant (s42h / 所有)
        :aspect habitual)
    :duration (s42i / temporal-quantity
        :quant 3
        :unit (s42j / 天))
    :mod (s42k / 只)
    :mod (s42l / 就)
    :concession (s42m / 众多-01
        :ARG0 (s42n / 地点
            :place-of (s42o / 拍摄-01
                :aspect habitual))
        :aspect state)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43b / 取景-01
        :ARG0 (s43c / 其余
            :part (s43d / 镜头))
        :ARG1 (s43e / country
            :name (s43f / name :op1 "英国"))
        :mod (s43g / 则)
        :aspect habitual)
    :op2 (s43h / 充当-01
        :ARG0 (s43i / park
            :name (s43j / name :op1 "布特" :op2 "公园")
            :ARG0-of (s43k / 位于-01
                :ARG1 (s43l / city
                    :name (s43m / name :op1 "卡迪夫"))
                :aspect state))
        :ARG2 (s43n / city-district
            :name (s43o / name :op1 "胡佛" :op2 "村"))
        :aspect state)
    :op3 (s43p / 拍摄-01
        :ARG1 (s43q / 剧院)
        :place (s43r / city
            :name (s43s / name :op1 "朗" :op2 "达喀尔嫩" :op3 "塔夫"))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44a / but-91
    :ARG1 (s44b / 拍摄-01
        :ARG1 (s44c / 集
            :mod (s44d / 这))
        :place (s44e / country
            :name (s44f / name :op1 "美国"))
        :manner (s44g / 实景)
        :aspect habitual)
    :ARG2 (s44h / 修改-01
        :ARG1 (s44i / 距离-01
            :ARG0 (s44j / 地标
                :quant (s44k / 一些))
            :aspect state)
        :reason (s44l / 考虑-01
            :ARG1 (s44m / 需要-01
                :ARG0 (s44n / 剧情)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 45
# sentence level graph:
(s45a / have-example-91
    :ARG1 (s45b / implicit-predicate)
    :ARG2 (s45c / and
        :op1 (s45d / 看到-01
            :ARG0 (s45e / implicit-argument)
            :ARG1 (s45f / 正面
                :part-of (s45g / building
                    :name (s45h / name :op1 "帝国大厦")))
            :place (s45i / city-district
                :name (s45j / name :op1 "胡佛" :op2 "村"))
            :topic (s45k / 剧)
            :manner (s45l / 清楚)
            :aspect performance)
        :op2 (s45m / 距离-01
            :ARG0 (s45n / and
                :op1 (s45o / park
                    :name (s45p / name :op1 "中央公园"))
                :op2 (s45q / 大厦
                    :mod (s45r / 这)))
            :ARG1 (s45s / distance-quantity
                :quant (s45t / 左右
                    :op1 2)
                :unit (s45u / 公里))
            :mod (s45v / 事实上)
            :aspect state)
        :op3 (s45w / 错-01
            :ARG0 (s45x / 设定
                :mod (s45y / 这))
            :aspect state)))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / implicit-predicate)
    :op2 (s46c / but-91
        :ARG1 (s46d / 有限-01
            :ARG1 (s46e / 距离-01
                :ARG0 (s46f / and
                    :op1 (s46g / work-of-art
                        :name (s46h / name :op1 "自由" :op2 "神像"))
                    :op2 (s46i / building
                        :name (s46j / name :op1 "帝国大厦")))
                :aspect state)
            :mod (s46k / 相当)
            :topic (s46l / 剧)
            :aspect state)
        :ARG2 (s46m / 距离-01
            :ARG0 s46f
            :ARG1 (s46n / distance-quantity
                :quant 8
                :unit (s46o / 公里))
            :mod (s46p / 事实上)
            :aspect state)))

# ::snt 47
# sentence level graph:
(s47a / 遇到-01
    :ARG0 (s47b / 过程
        :mod (s47c / 拍摄-01
            :ARG1 (s47d / 集
                :mod (s47e / 这))
            :aspect habitual))
    :ARG1 (s47f / 障碍
        :quant (s47g / 一些))
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48a / exist-91
    :ARG1 (s48b / 问题
        :topic (s48c / 经费)
        :ARG1-of (s48d / identity-91
            :ARG2 (s48e / but-91
                :ARG1 (s48f / 打算-01
                    :ARG0 (s48g / individual-person
                        :name (s48h / name :op1 "雷娜"))
                    :ARG1 (s48i / 停泊-01
                        :ARG0 (s48j / ship
                            :name (s48k / name :op1 "TARDIS"))
                        :ARG1 (s48l / 屋顶
                            :part-of (s48m / theater
                                :name (s48n / name :op1 "百老汇" :op2 "剧院")))
                        :aspect performance)
                    :temporal (s48o / 原先)
                    :aspect state)
                :ARG2 (s48p / 改-01
                    :ARG0 s48g
                    :ARG1 (s48q / 地点)
                    :ARG2 (s48r / 下
                        :op1 (s48s / work-of-art
                            :name (s48t / name :op1 "自由" :op2 "神像")))
                    :mod (s48u / 只能)
                    :cause (s48v / 考虑-01
                        :ARG1 (s48w / 有限-01
                            :ARG0 (s48x / 资金)
                            :aspect state)
                        :aspect state)
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / exist-91
    :ARG1 (s49b / 问题
        :topic (s49c / 道具)
        :ARG1-of (s49d / identity-91
            :ARG2 (s49e / 发现-01
                :ARG0 (s49f / 剧组)
                :ARG1 (s49g / 准备-01
                    :polarity -
                    :ARG0 s49f
                    :ARG1 (s49h / 手套
                        :possessor (s49i / individual-person
                            :name (s49j / name :op1 "格拉斯"))
                        :mod (s49k / 特制))
                    :aspect performance)
                :temporal (s49l / 直到
                    :op1 (s49m / 前一刻
                        :op1 (s49n / 拍摄-01
                            :aspect habitual)))
                :mod (s49o / 才)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 50
# sentence level graph:
(s50a / 要求-02
    :ARG0 (s50b / 剧组)
    :ARG1 (s50c / 演员)
    :ARG2 (s50d / 戴上-01
        :ARG0 s50c
        :ARG1 (s50e / 手套
            :material (s50f / 皮制)
            :purpose (s50g / 烧焊-01
                :aspect habitual))
        :aspect performance)
    :purpose (s50h / 解决-01
        :ARG0 s50b
        :ARG1 (s50i / 问题
            :mod (s50j / 这))
        :aspect performance)
    :mod (s50k / 只能)
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51a / exist-91
    :ARG1 (s51b / 难题
        :topic (s51c / 拍摄-01
            :aspect habitual)
        :ARG1-of (s51d / identity-91
            :ARG2 (s51e / 延迟-01
                :ARG0 (s51f / 幕
                    :quant 1
                    :mod (s51g / 其中)
                    :place (s51h / park
                        :name (s51i / name :op1 "中央公园")))
                :cause (s51j / 不足-01
                    :ARG0 (s51k / 光线)
                    :aspect state)
                :manner (s51l / 被迫)
                :mod (s51m / 就)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52b / 首播-01
        :ARG0 (s52c / company
            :name (s52d / name :op1 "BBC" :op2 "One"))
        :ARG1 (s52e / show
            :name (s52f / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :temporal (s52g / date-entity :year 2007 :month 4 :day 28)
        :aspect performance)
    :op2 (s52h / 吸引-02
        :ARG0 (s52i / 集
            :mod (s52j / 这))
        :ARG1 (s52k / 人
            :quant 6970000)
        :ARG2 (s52l / 收看-01
            :ARG0 s52k
            :aspect performance)
        :mod (s52m / 共)
        :aspect performance)
    :op3 (s52n / 名列-01
        :ARG0 s52i
        :ARG1 (s52o / ordinal-entity :value 7)
        :place (s52p / 榜
            :mod (s52q / 收视排行)
            :possessor (s52r / 星期
                :mod (s52s / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53b / identity-91
        :ARG1 (s53c / 得分-00
            :ARG0 (s53d / 集
                :mod (s53e / 这))
            :topic (s53f / 指数
                :mod (s53g / 欣赏))
            :aspect state)
        :ARG2 (s53h / score-entity
            :value 85
            :unit (s53i / 分))
        :aspect state)
    :op2 (s53j / 满意-01
        :ARG0 (s53k / 影评人)
        :ARG1 s53d
        :manner (s53l / 大致)
        :aspect state))

# ::snt 54
# sentence level graph:
(s54a / but-91
    :ARG1 (s54b / and
        :op1 (s54c / 给-01
            :ARG0 (s54d / individual-person
                :name (s54e / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")
                :ARG1-of (s54f / have-org-role-91
                    :ARG2 (s54g / company
                        :name (s54h / name :op1 "IGN"))))
            :ARG1 (s54i / 集
                :mod (s54j / 这))
            :ARG2 (s54k / score-on-scale-91
                :ARG1 6.7
                :ARG3 10
                :mod (s54l / 不过不失))
            :aspect performance)
        :op2 (s54m / 欣赏-01
            :ARG0 s54d
            :ARG1 (s54n / and
                :op1 (s54o / 反应
                    :mod (s54p / 化学)
                    :possessor (s54q / and
                        :op1 (s54r / individual-person
                            :name (s54s / name :op1 "田纳特"))
                        :op2 (s54t / individual-person
                            :name (s54u / name :op1 "阿吉曼"))))
                :op2 (s54v / 化妆
                    :possessor (s54w / 奴隶
                        :mod (s54x / 猪)))
                :op3 (s54y / 人性化
                    :possessor (s54z / ethnic-group
                        :name (s54a2 / name :op1 "戴" :op2 "立克"))))
            :aspect state))
    :ARG2 (s54b2 / and
        :op1 (s54c2 / 直言-01
            :ARG0 s54d
            :ARG1 (s54d2 / have-91
                :ARG1 s54i
                :ARG2 (s54e2 / 地方
                    :quant (s54f2 / 太多)
                    :ARG0-of (s54g2 / 不合理-01
                        :aspect state))
                :aspect state)
            :temporal (s54h2 / 同时)
            :aspect performance)
        :op2 (s54i2 / 令-01
            :ARG0 s54e2
            :ARG1 s54i
            :ARG2 (s54j2 / 打-01
                :ARG1 (s54k2 / 折扣
                    :mod (s54l2 / 大))
                :aspect performance)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55a / but-91
    :ARG1 (s55b / and
        :op1 (s55c / 给-01
            :ARG0 (s55d / individual-person
                :name (s55e / name :op1 "阿拉斯代尔")
                :ARG1-of (s55f / have-org-role-91
                    :ARG2 (s55g / newspaper
                        :name (s55h / name :op1 "影音" :op2 "俱乐部")
                        :ARG1-of (s55i / identity-91
                            :ARG2 (s55j / 报纸
                                :mod (s55k / 娱乐))
                            :aspect state))))
            :ARG1 (s55l / 集
                :mod (s55m / 这))
            :ARG2 (s55n / 评分
                :mod (s55o / B))
            :aspect performance)
        :op2 (s55p / 赞扬-01
            :ARG0 s55d
            :ARG1 (s55q / and
                :op1 (s55r / 作用
                    :ARG1-of (s55s / 起到-01
                        :ARG0 (s55t / individual-person
                            :name (s55u / name :op1 "琼斯"))
                        :place (s55v / 剧)
                        :aspect performance))
                :op2 (s55w / 演出
                    :possessor (s55x / 配角
                        :refer-number plural)))
            :aspect performance))
    :ARG2 (s55y / and
        :op1 (s55z / 不解-01
            :ARG0 s55d
            :ARG1 (s55a2 / 变成-01
                :ARG0 (s55b2 / ethnic-group
                    :name (s55c2 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s55d2 / 人
                    :refer-number plural)
                :ARG2 (s55e2 / 奴隶
                    :mod (s55f2 / 猪))
                :reason (s55g2 / umr-unknown)
                :aspect performance)
            :temporal (s55h2 / 同时)
            :aspect state)
        :op2 (s55i2 / 认为-01
            :ARG0 s55d
            :ARG1 (s55j2 / 成为-01
                :ARG0 (s55k2 / individual-person
                    :name (s55l2 / name :op1 "罗所门")
                    :ARG1-of (s55m2 / identity-91
                        :ARG2 (s55n2 / 黑人)
                        :aspect state))
                :ARG1 (s55o2 / 领袖
                    :possessor (s55p2 / city-district
                        :name (s55q2 / name :op1 "胡佛" :op2 "村")))
                :cause (s55r2 / 严重-01
                    :ARG0 (s55s2 / 种族歧视)
                    :place (s55t2 / city
                        :name (s55u2 / name :op1 "纽约")
                        :temporal (s55v2 / date-entity :era 1930))
                    :aspect state)
                :aspect performance)
            :aspect state)))

# ::snt 56
# sentence level graph:
(s56a / but-91
    :ARG1 (s56b / 喜欢-01
        :ARG0 (s56c / individual-person
            :name (s56d / name :op1 "尼克" :op2 "·" :op3 "里昂斯")
            :ARG1-of (s56e / have-org-role-91
                :ARG2 (s56f / magazine
                    :name (s56g / name :op1 "DVD" :op2 "Talk"))))
        :ARG1 (s56h / 人
            :mod (s56i / ethnic-group
                :name (s56j / name :op1 "戴" :op2 "立克")))
        :aspect state)
    :ARG2 (s56k / and
        :op1 (s56l / 指-02
            :ARG0 s56c
            :ARG1 (s56m / 为主-01
                :ARG0 (s56n / 集
                    :mod (s56o / 这))
                :ARG1 (s56p / and
                    :op1 (s56q / 杀戮)
                    :op2 (s56r / 逃跑))
                :aspect state)
            :mod (s56s / 也)
            :aspect performance)
        :op2 (s56t / 令-01
            :ARG0 s56m
            :ARG1 (s56u / 人)
            :ARG2 (s56v / 觉得-01
                :ARG0 s56u
                :ARG1 (s56w / 沉闷-01
                    :ARG0 s56n
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57b / 认为-01
        :ARG0 (s57c / 作者)
        :ARG1 (s57d / 有趣-01
            :ARG0 (s57e / 事
                :quant 1
                :unit (s57f / 件)
                :ARG1-of (s57g / identity-91
                    :ARG2 (s57h / 加入-02
                        :ARG1 (s57i / 演员
                            :place (s57j / country
                                :name (s57k / name :op1 "美国"))
                            :example (s57l / and
                                :op1 (s57m / individual-person
                                    :name (s57n / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲"))
                                :op2 (s57o / individual-person
                                    :name (s57p / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))
                                :op3 (s57q / 等)))
                        :aspect performance)
                    :aspect state))
            :aspect state)
        :place (s57r / book
            :name (s57s / name :op1 "谁" :op2 "是" :op3 "博士")
            :ARG1-of (s57t / identity-91
                :ARG2 (s57u / book
                    :name (s57v / name :op1 "Who" :op2 "Is" :op3 "the" :op4 "Doctor"))
                :aspect state))
        :aspect state)
    :op2 (s57w / 赞许-01
        :ARG0 s57c
        :mod (s57x / 又)
        :aspect state))

# ::snt 58
# sentence level graph:
(s58a / but-91
    :ARG1 (s58b / 欣赏-01
        :ARG0 (s58c / 作者)
        :ARG1 (s58d / and
            :op1 (s58e / 企图-01
                :ARG0 (s58f / ethnic-group
                    :name (s58g / name :op1 "戴" :op2 "立克"))
                :ARG1 (s58h / 改造-01
                    :ARG0 s58f
                    :ARG1 (s58i / 人类)
                    :aspect performance)
                :aspect activity)
            :op2 (s58j / 设-01
                :ARG1 (s58k / 背景)
                :ARG3 (s58l / city
                    :name (s58m / name :op1 "纽约")
                    :temporal (s58n / event
                        :name (s58o / name :op1 "大" :op2 "萧条")))
                :aspect performance))
        :mod (s58p / 还)
        :aspect state)
    :ARG2 (s58q / 认为-01
        :ARG0 s58c
        :ARG1 (s58r / and
            :op1 (s58s / 发挥-01
                :polarity -
                :ARG0 (s58t / individual-person
                    :name (s58u / name :op1 "雷娜"))
                :ARG1 (s58v / 点
                    :quant 2
                    :mod (s58w / 这))
                :manner (s58x / 好好)
                :aspect performance)
            :op2 (s58y / 令-01
                :ARG0 s58s
                :ARG1 (s58z / 故事)
                :ARG2 (s58a2 / 不足-01
                    :ARG0 (s58b2 / 深度
                        :possessor s58z)
                    :aspect state)
                :aspect performance))
        :aspect state))

# ::snt 59
# sentence level graph:
(s59a / 满意-01
    :ARG0 (s59b / person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s59c / 集
        :mod (s59d / 这))
    :mod (s59e / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1s :contained s1p)
               (document-creation-time :overlap s2a)
               (document-creation-time :before s3b)
               (s3b :overlap s3g)
               (s3g :overlap s3q)
               (s3h :overlap s3g)
               (s3k :overlap s3h)
               (document-creation-time :before s4b)
               (s4b :overlap s4f)
               (document-creation-time :overlap s4i)
               (document-creation-time :before s5a)
               (s5a :after s5c)
               (s5c :overlap s5k)
               (s5c :before s5k)
               (s5k :overlap s5l)
               (s5c :after s6b)
               (s6b :after s7b)
               (s7m :before s7b)
               (s7b :after s7n)
               (s7n :after s8b)
               (s8b :after s8g)
               (s8g :after s9b)
               (s9b :after s9q)
               (s9q :after s10a)
               (s10l :before s10e)
               (s10a :after s11a)
               (s11a :after s12b)
               (s12b :after s12d)
               (s12d :after s13b)
               (s13n :before s13b)
               (s13b :after s13q)
               (s13q :after s14b)
               (s14b :after s14h)
               (s14h :after s15b)
               (s15b :after s15i)
               (s15i :after s16b)
               (s16b :after s16d)
               (s16d :after s16g)
               (s16g :after s16p)
               (s16p :after s17c)
               (s17c :after s18b)
               (s18b :after s18f)
               (s18f :after s18k)
               (s18k :after s19d)
               (s19d :after s19s)
               (s19s :after s20a)
               (s20a :after s21b)
               (s21b :after s21l)
               (s21l :after s22b)
               (s22b :after s22g)
               (s22g :after s22k)
               (s22k :after s23b)
               (s23b :after s23k)
               (s23k :after s24b)
               (s24b :after s24f)
               (s24f :after s25b)
               (s25b :after s25i)
               (s25i :after s26b)
               (s26h :before s26b)
               (s26b :after s26j)
               (s26j :after s27b)
               (s27b :after s27k)
               (s27k :after s28d)
               (s28d :after s28c)
               (s28c :after s29b)
               (s29b :after s29h)
               (s29h :after s29j)
               (s29j :after s30b)
               (s30b :after s30l)
               (s30l :after s30p)
               (document-creation-time :overlap s31b)
               (document-creation-time :overlap s31l)
               (document-creation-time :before s32a)
               (document-creation-time :before s33o)
               (s33t :contained s33o)
               (document-creation-time :before s34b)
               (s34b :overlap s34j)
               (s34b :after s34l)
               (document-creation-time :before s35b)
               (s35b :after s35j)
               (s35j :after s35o)
               (document-creation-time :before s36b)
               (document-creation-time :overlap s36j)
               (document-creation-time :before s37b)
               (s37b :after s37p)
               (document-creation-time :overlap s38a)
               (document-creation-time :before s39d)
               (s39d :after s39m)
               (s39m :after s39a2)
               (document-creation-time :before s40c)
               (document-creation-time :before s41a)
               (document-creation-time :before s42a)
               (s42a :overlap s42m)
               (document-creation-time :before s43b)
               (s43b :overlap s43h)
               (s43b :overlap s43p)
               (document-creation-time :before s44b)
               (s44b :overlap s44h)
               (document-creation-time :overlap s45d)
               (s45d :overlap s45m)
               (document-creation-time :overlap s46d)
               (document-creation-time :before s47a)
               (document-creation-time :before s48f)
               (s48f :after s48p)
               (document-creation-time :before s49e)
               (s49e :after s49g)
               (document-creation-time :before s50a)
               (s50a :after s50d)
               (document-creation-time :before s51e)
               (document-creation-time :before s52b)
               (s52b :overlap s52h)
               (s52h :overlap s52n)
               (document-creation-time :overlap s53b)
               (document-creation-time :before s53j)
               (document-creation-time :before s54c)
               (s54c :overlap s54m)
               (document-creation-time :before s55c)
               (document-creation-time :before s56b)
               (document-creation-time :before s57b)
               (document-creation-time :before s58b)
               (document-creation-time :before s59a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1p)
            (author :full-affirmative s2a)
            (author :full-affirmative s2q)
            (author :full-affirmative s2u)
            (author :full-affirmative s3b)
            (author :full-affirmative s3g)
            (author :full-affirmative s3h)
            (author :full-affirmative s3k)
            (author :full-affirmative s3q)
            (author :full-affirmative s3v)
            (author :full-affirmative s4b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4i)
            (author :full-affirmative s5a)
            (author :full-affirmative s5c)
            (author :full-affirmative s5k)
            (author :full-affirmative s5l)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s7b)
            (author :full-affirmative s7d)
            (author :full-affirmative s7m)
            (author :full-affirmative s7n)
            (author :full-affirmative s8b)
            (author :full-affirmative s8e)
            (author :full-affirmative s8g)
            (author :full-affirmative s8i)
            (author :full-affirmative s9b)
            (author :full-affirmative s9q)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10l)
            (author :full-affirmative s10p)
            (author :full-affirmative s10q)
            (author :full-affirmative s10s)
            (author :full-affirmative s10u)
            (author :full-affirmative s10v)
            (author :full-affirmative s11a)
            (author :full-affirmative s11c)
            (author :full-negative s12b)
            (author :full-affirmative s12d)
            (author :full-affirmative s12e)
            (s12e :unspecified s12h)
            (author :full-affirmative s13b)
            (author :partial-affirmative s13g)
            (author :full-affirmative s13j)
            (author :full-affirmative s13n)
            (author :full-affirmative s13q)
            (author :neutral-affirmative s13r)
            (author :full-affirmative s13u)
            (author :full-affirmative s14b)
            (author :full-affirmative s14h)
            (author :full-affirmative s15b)
            (author :full-affirmative s15c)
            (author :full-affirmative s15g)
            (author :full-affirmative s15h)
            (author :full-affirmative s15i)
            (author :partial-affirmative s15k)
            (author :partial-affirmative s15s)
            (author :partial-affirmative s15u)
            (author :full-affirmative s16b)
            (author :full-affirmative s16d)
            (author :full-affirmative s16g)
            (author :full-affirmative s16n)
            (author :full-affirmative s16p)
            (author :full-affirmative s16q)
            (author :full-affirmative s17c)
            (author :full-affirmative s17g)
            (author :full-affirmative s17p)
            (author :full-affirmative s17u)
            (author :neutral-affirmative s17z)
            (author :full-affirmative s18b)
            (author :full-affirmative s18f)
            (author :full-affirmative s18i)
            (author :full-affirmative s18k)
            (author :full-affirmative s18n)
            (author :full-affirmative s19d)
            (author :full-affirmative s19k)
            (author :full-affirmative s19m)
            (author :full-affirmative s19p)
            (author :full-affirmative s19s)
            (author :full-affirmative s19w)
            (author :full-affirmative s19y)
            (author :full-affirmative s20a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s21s)
            (author :full-affirmative s22b)
            (author :full-affirmative s22g)
            (author :full-affirmative s22h)
            (author :full-affirmative s22k)
            (author :full-affirmative s22l)
            (author :full-negative s22n)
            (author :full-affirmative s23b)
            (author :full-affirmative s23g)
            (author :full-affirmative s23h)
            (author :full-affirmative s23k)
            (author :full-affirmative s23l)
            (author :full-affirmative s24b)
            (author :full-affirmative s24f)
            (author :full-affirmative s24g)
            (author :full-affirmative s25b)
            (author :partial-affirmative s25d)
            (author :full-affirmative s25i)
            (author :full-affirmative s25j)
            (author :full-affirmative s25l)
            (author :full-affirmative s26b)
            (author :full-affirmative s26e)
            (author :full-affirmative s26h)
            (author :full-affirmative s26j)
            (author :full-affirmative s27b)
            (author :full-affirmative s27i)
            (author :full-affirmative s27g)
            (author :full-affirmative s27k)
            (author :full-negative s27l)
            (author :full-affirmative s28c)
            (author :full-affirmative s28d)
            (author :full-affirmative s28k)
            (author :full-affirmative s28n)
            (author :full-affirmative s28r)
            (author :full-affirmative s28s)
            (author :full-affirmative s29b)
            (author :full-affirmative s29e)
            (author :full-affirmative s29h)
            (author :full-affirmative s29j)
            (author :full-affirmative s29o)
            (author :full-affirmative s30b)
            (author :full-affirmative s30l)
            (author :full-affirmative s30p)
            (author :full-affirmative s30q)
            (author :full-negative s31b)
            (author :full-affirmative s31e)
            (author :full-affirmative s31l)
            (author :full-affirmative s32a)
            (author :full-affirmative s32c)
            (author :full-negative s33b)
            (author :full-affirmative s33o)
            (author :full-affirmative s33v)
            (author :full-affirmative s34b)
            (author :full-affirmative s34e)
            (author :full-affirmative s34j)
            (author :full-affirmative s34l)
            (author :full-affirmative s34m)
            (author :full-affirmative s34p)
            (author :full-affirmative s34q)
            (author :full-affirmative s35b)
            (author :full-affirmative s35j)
            (author :full-affirmative s35k)
            (author :full-affirmative s35o)
            (author :full-affirmative s35s)
            (author :full-affirmative s36b)
            (author :full-affirmative s36c)
            (author :full-affirmative s36j)
            (author :full-affirmative s36m)
            (author :full-affirmative s36u)
            (author :neutral-affirmative s36v)
            (author :full-affirmative s36w)
            (author :full-affirmative s37b)
            (author :full-affirmative s37i)
            (author :full-affirmative s37l)
            (author :full-affirmative s37p)
            (author :full-affirmative s37r)
            (author :full-affirmative s38a)
            (author :full-affirmative s39a)
            (author :full-affirmative s39d)
            (author :full-affirmative s39g)
            (author :full-affirmative s39m)
            (author :full-negative s39v)
            (author :full-affirmative s39y)
            (author :full-affirmative s39a2)
            (author :full-affirmative s40c)
            (author :full-affirmative s40f)
            (author :full-affirmative s40k)
            (author :full-affirmative s40o)
            (author :full-affirmative s41a)
            (author :full-affirmative s41f)
            (author :full-affirmative s42a)
            (author :full-affirmative s42f)
            (author :full-affirmative s42m)
            (author :full-affirmative s42o)
            (author :full-affirmative s43b)
            (author :full-affirmative s43h)
            (author :full-affirmative s43k)
            (author :full-affirmative s43p)
            (author :full-affirmative s44b)
            (author :full-affirmative s44h)
            (author :full-affirmative s44i)
            (author :full-affirmative s44l)
            (author :full-affirmative s44m)
            (author :neutral-affirmative s45d)
            (author :full-affirmative s45m)
            (author :full-affirmative s45w)
            (author :full-affirmative s46c)
            (author :full-affirmative s46d)
            (author :full-affirmative s46e)
            (author :full-affirmative s46m)
            (author :full-affirmative s47a)
            (author :full-affirmative s47c)
            (author :full-affirmative s48f)
            (author :full-affirmative s48i)
            (author :full-affirmative s48p)
            (author :full-affirmative s48v)
            (author :full-affirmative s48w)
            (author :full-affirmative s49e)
            (author :full-negative s49g)
            (author :full-affirmative s49n)
            (author :full-affirmative s50a)
            (author :full-affirmative s50d)
            (author :full-affirmative s50g)
            (author :full-affirmative s50h)
            (author :full-affirmative s51c)
            (author :full-affirmative s51e)
            (author :full-affirmative s51j)
            (author :full-affirmative s52b)
            (author :full-affirmative s52h)
            (author :full-affirmative s52l)
            (author :full-affirmative s52n)
            (author :full-affirmative s53b)
            (author :full-affirmative s53j)
            (author :full-affirmative s54c)
            (author :full-affirmative s54m)
            (author :full-affirmative s54c2)
            (author :full-affirmative s54d2)
            (author :full-affirmative s54g2)
            (author :full-affirmative s54i2)
            (author :full-affirmative s54j2)
            (author :full-affirmative s55c)
            (author :full-affirmative s55p)
            (author :full-affirmative s55s)
            (author :full-affirmative s55z)
            (author :full-affirmative s55a2)
            (author :full-affirmative s55i2)
            (author :neutral-negative s55j2)
            (author :full-affirmative s55r2)
            (author :full-affirmative s56b)
            (author :full-affirmative s56l)
            (author :full-affirmative s56m)
            (author :full-affirmative s56t)
            (author :full-affirmative s56v)
            (author :full-affirmative s56w)
            (author :full-affirmative s57b)
            (author :full-affirmative s57d)
            (author :full-affirmative s57h)
            (author :full-affirmative s57w)
            (author :full-affirmative s58b)
            (author :full-affirmative s58e)
            (author :full-affirmative s58h)
            (author :full-affirmative s58j)
            (author :full-affirmative s58q)
            (author :full-negative s58s)
            (author :full-affirmative s58y)
            (author :full-affirmative s58a2)
            (author :partial-negative s59a))
    :coref ((s1c :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s31c)
            (s31c :same-entity s33c)
            (s33c :same-entity s36e)
            (s3i :same-entity s7e)
            (s7e :same-entity s13h)
            (s13h :same-entity s14c)
            (s14c :same-entity s23c)
            (s23c :same-entity s25e)
            (s25e :same-entity s26c)
            (s26c :same-entity s27c)
            (s27c :same-entity s29c)
            (s3x :same-entity s5e)
            (s5e :same-entity s7c)
            (s7c :same-entity s12c)
            (s12c :same-entity s13d)
            (s13d :same-entity s14l)
            (s14l :same-entity s22c)
            (s22c :same-entity s23i)
            (s23i :same-entity s24c)
            (s24c :same-entity s25c)
            (s25c :same-entity s26f)
            (s3y :same-entity s5f)
            (s5f :same-entity s13e)
            (s13e :same-entity s21c)
            (s21c :same-entity s23m)
            (s9h :same-entity s10b)
            (s10b :same-entity s14r)
            (s14r :same-entity s15d)
            (s15d :same-entity s16e)
            (s16e :same-entity s18l)
            (s18l :same-entity s20c)
            (s20c :same-entity s26k)
            (s3o :same-entity s14o)
            (s14o :same-entity s17i)
            (s17i :same-entity s21q)
            (s13o :same-entity s21h)
            (s21h :same-entity s39b2)
            (s39b2 :same-entity s43n)
            (s21n :same-entity s25m)
            (s25m :same-entity s34c)
            (s34c :same-entity s40g)
            (s13l :same-entity s14e)
            (s16k :same-entity s17a2)
            (s17a2 :same-entity s19x)
            (s37c :same-entity s39e)
            (s39e :same-entity s48g)
            (s48g :same-entity s58t)
            (s49i :same-entity s54m)
            (s45g :same-entity s46i)
            (s52e :same-entity s31c)
            (s56n :same-entity s59c)
            (s54i :same-entity s55l)
            (s55l :same-entity s56n)
            (s6c :same-entity s41h)
            (s41h :same-entity s45o)
            (s45o :same-entity s51h)
            (s30n :same-entity s41l)
            (s41l :same-entity s46g)
            (s57c :same-entity s58c)
            (s58c :same-entity s58t)
            (s10a :same-event s10a)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i4 / identity-91
        :ARG1 (s1s / show
            :name (s1n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :ARG2 (s1x2 / 集
            :part (s1x3 / 系列
                :part (s1s2 / show
                    :name (s1n3 / name
                        :op1 "异世"
                        :op2 "奇人")
                    :ARG1-of (s1i3 / identity-91
                        :ARG2 (s1x4 / 电视剧
                            :topic (s1x5 / 科幻)
                            :place (s1c / country
                                :name (s1n2 / name
                                    :op1 "英国")))
                        :aspect state))
                :ord (s1o / ordinal-entity
                    :value 3))
            :ord (s1o2 / ordinal-entity
                :value 5))
        :aspect state)
    :op2 (s1x / 播放-01
        :ARG0 (s1c2 / company
            :name (s1n4 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 s1s
        :aspect performance
        :temporal (s1d / date-entity
            :year 2007
            :month 4
            :day 28)))

# ::snt 2
# sentence level graph:
(s2h / have-91
    :ARG0 (s2i7 / individual-person
        :ARG0-of (s2x2 / 出演-00
            :ARG1 (s2i2 / individual-person
                :name (s2n5 / name
                    :op1 "格拉斯")
                :ARG1-of (s2i3 / identity-91
                    :ARG2 (s2x5 / 人
                        :mod (s2e / ethnic-group
                            :name (s2n / name
                                :op1 "戴"
                                :op2 "立克")))
                    :aspect state)
                :subtraction (s2a / and
                    :op1 (s2x8 / 博士
                        :ARG1-of (s2x9 / 饰演-01
                            :ARG0 (s2i6 / individual-person
                                :name (s2n4 / name
                                    :op1 "戴维"
                                    :op2 "·"
                                    :op3 "田纳特"))
                            :aspect performance))
                    :op2 (s2i4 / individual-person
                        :name (s2n3 / name
                            :op1 "马莎"
                            :op2 "·"
                            :op3 "琼斯")
                        :mod (s2x6 / 固有)
                        :ARG1-of (s2x7 / 扮演-01
                            :ARG0 (s2i5 / individual-person
                                :name (s2n2 / name
                                    :op1 "费马"
                                    :op2 "·"
                                    :op3 "阿吉曼"))
                            :aspect performance)))
                :ARG0-of (s2x12 / 出演-01
                    :aspect performance))
            :aspect performance))
    :ARG1 (s2x3 / 戏份
        :ARG0-of (s2x4 / 重-02
            :degree intensifier
            :aspect state))
    :mod (s2x / 也)
    :aspect state
    :topic (s2x11 / 演员))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 继承-01
        :ARG0 (s3x6 / 集
            :mod (s3x7 / 这))
        :ARG1 (s3s2 / show
            :name (s3n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "在"
                :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3x2 / 讲述-01
        :ARG0 s3x6
        :ARG1 (s3c / consecutive
            :op1 (s3x3 / 试图-01
                :ARG0 (s3e / ethnic-group
                    :name (s3n2 / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s3x4 / 改造-01
                    :ARG0 s3e
                    :ARG1 (s3x8 / 人类
                        :quant (s3x9 / 所有))
                    :ARG2 (s3x10 / 同类
                        :possessor s3e)
                    :aspect process
                    :medium (s3b / building
                        :name (s3n3 / name
                            :op1 "帝国大厦")))
                :aspect performance)
            :op2 (s3x5 / 阻止-02
                :ARG0 (s3x14 / 众人)
                :ARG1 (s3x12 / 阴谋)
                :mod (s3x11 / 成功)
                :reason (s3x13 / 合作-01
                    :ARG0 (s3a2 / and
                        :op1 (s3x15 / 博士)
                        :op2 (s3i4 / individual-person
                            :name (s3n4 / name
                                :op1 "琼斯")))
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-02
        :ARG0 (s4x3 / 集
            :mod (s4x4 / 这))
        :ARG1 (s4x5 / 人
            :quant 6970000
            :mod (s4x7 / 共))
        :ARG2 (s4x6 / 收看-01
            :aspect performance)
        :temporal (s4x2 / 最终)
        :aspect performance)
    :op2 (s4x8 / 为主-01
        :ARG0 (s4x9 / 评价)
        :ARG1 (s4x10 / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / 提到-01
    :ARG0 (s5x5 / 集
        :mod (s5x6 / 上))
    :ARG1 (s5x2 / 到-01
        :ARG0 (s5a / and
            :op1 (s5i3 / individual-person
                :name (s5n2 / name
                    :op1 "琼斯"))
            :op2 (s5x7 / 博士))
        :ARG1 (s5c / city
            :name (s5n3 / name
                :op1 "纽约")
            :temporal (s5d / date-entity
                :year 1930))
        :purpose (s5x3 / 见证-01
            :ARG0 s5a
            :ARG1 (s5x4 / 落成-01
                :ARG0 (s5b / building
                    :name (s5n4 / name
                        :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG2 (s6x / 出现-01
        :ARG0 (s6p / park
            :name (s6n / name
                :op1 "中央公园"))
        :ARG1 (s6x2 / 人口
            :ARG0-of (s6x3 / 失踪-01
                :aspect state)
            :quant (s6x4 / 大量))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 发现-01
    :ARG0 (s7x10 / 博士)
    :ARG1 (s7a / and
        :op1 (s7x4 / 余下-01
            :ARG0 (s7e / ethnic-group
                :name (s7n2 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s7x9 / 人
                :quant 4
                :ARG1-of (s7i4 / identity-91
                    :ARG2 (s7p / person
                        :refer-person 3rd
                        :refer-number plural)
                    :aspect state))
            :temporal (s7x6 / 后
                :op1 (s7s2 / show
                    :name (s7n3 / name
                        :op1 "背水一战")))
            :aspect performance)
        :op2 (s7x5 / 逃亡-01
            :ARG0 s7x9
            :ARG1 (s7x7 / 时代
                :mod (s7x8 / 这))
            :aspect performance))
    :temporal (s7x2 / 后
        :op1 (s7x3 / 查明-01
            :ARG0 s7x10
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x / 掳走-01
        :ARG0 (s8p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8x2 / 人类)
        :purpose (s8x8 / 壮大-01
            :ARG1 (s8x9 / 势力
                :mod s8p)
            :aspect process)
        :aspect performance)
    :op2 (s8x3 / 合成-01
        :ARG0 s8p
        :ARG1 (s8x4 / 人
            :ARG0-of (s8x5 / 具-01
                :ARG1 (s8x6 / 智慧)
                :aspect state))
        :result (s8x7 / 人
            :mod (s8e / ethnic-group
                :name (s8n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 改造-01
        :ARG0 (s9p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s9x2 / 人类
            :ord (s9o / ordinal-entity
                :value 1
                :unit (s9x3 / 名))
            :ARG1-of (s9i2 / identity-91
                :ARG0 (s9i3 / individual-person
                    :name (s9n / name
                        :op1 "格拉斯")
                    :ARG1-of (s9i4 / identity-91
                        :ARG0 (s9x4 / 富商)
                        :aspect state))
                :aspect state))
        :ARG2 (s9x5 / 人
            :mod (s9e / ethnic-group
                :name (s9n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance
        :mod (s9x8 / 成功))
    :op2 (s9x6 / 推举-01
        :ARG0 s9p
        :ARG1 s9x2
        :ARG2 (s9x7 / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 称-02
        :ARG0 (s10i2 / individual-person
            :name (s10n / name
                :op1 "格拉斯"))
        :ARG1 (s10x2 / 感觉-01
            :ARG0 s10i2
            :ARG1 (s10x3 / 体验
                :mod (s10x4 / 前所未有)
                :ARG1-of (s10i4 / identity-91
                    :ARG0 (s10x5 / 感情)
                    :aspect state)
                :possessor (s10e / ethnic-group
                    :name (s10n2 / name
                        :op1 "戴"
                        :op2 "立克")))
            :aspect performance
            :temporal (s10x15 / 后
                :op1 (s10x17 / 当上-01
                    :ARG0 s10i2
                    :ARG1 (s10x16 / 人
                        :mod s10e)
                    :aspect performance)))
        :aspect performance)
    :op2 (s10h / have-reason-91
        :ARG0 (s10x6 / 认为-01
            :ARG0 s10i2
            :ARG1 (s10x7 / 拥有-01
                :ARG0 (s10i3 / individual-person)
                :ARG1 (s10x8 / 感情)
                :purpose (s10x9 / 进步-01
                    :ARG0 s10e
                    :mod (s10x10 / 真正)
                    :aspect process)
                :aspect process)
            :aspect state)
        :ARG1 (s10x11 / 提倡-01
            :ARG0 s10i2
            :ARG1 (s10x13 / 合为-01
                :ARG0 s10i2
                :ARG1 (s10s2 / species
                    :quant 2
                    :ARG0-of (s10i5 / identity-91
                        :ARG1 (s10a2 / and
                            :op1 (s10x14 / 人类)
                            :op2 s10e)
                        :aspect state))
                :ARG2 (s10s3 / species
                    :quant 1)
                :aspect process)
            :mod (s10x12 / 极力)
            :aspect performance)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11x / 打算-01
    :ARG0 (s11p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s11x2 / 合成-01
        :ARG0 s11p
        :ARG1 (s11x3 / 人
            :example (s11a / and
                :op1 (s11i2 / individual-person
                    :name (s11n / name
                        :op1 "琼斯"))
                :op2 (s11x4 / 等)))
        :result (s11x5 / 人
            :mod (s11e / ethnic-group
                :name (s11n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect process)
    :purpose (s11t / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect endeavor)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 同意-01
        :ARG0 (s12x2 / 博士)
        :aspect performance
        :polarity -)
    :op2 (s12x3 / 协助-02
        :ARG0 s12x2
        :ARG1 (s12x5 / 人
            :quant (s12x6 / 众))
        :ARG2 (s12x4 / 逃走-01
            :ARG0 s12x5
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 回到-01
        :ARG1 (s13c2 / city-district
            :name (s13n / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect performance)
    :op2 (s13x2 / 告诉-01
        :ARG0 (s13a / and
            :op1 (s13x3 / 博士)
            :op2 (s13i3 / individual-person
                :name (s13n3 / name
                    :op1 "琼斯")))
        :ARG1 (s13x4 / 发动-01
            :ARG0 (s13e / ethnic-group
                :name (s13n4 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s13x5 / 袭击
                :quant 1
                :unit (s13x6 / 场))
            :aspect process)
        :ARG2 (s13i2 / individual-person
            :name (s13n2 / name
                :op1 "所罗门"))
        :aspect performance)
    :op3 (s13b / but-91
        :ARG2 (s13x7 / 认为-01
            :ARG0 (s13s / s13i2)
            :ARG1 (s13x8 / 可-02
                :ARG0 (s13x9 / 化解-01
                    :ARG1 (s13x10 / 危机
                        :mod (s13x11 / 这)
                        :unit (s13x12 / 场))
                    :manner (s13x13 / 谈判-01
                        :aspect process)
                    :aspect process)
                :aspect state))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14x / 杀害-01
        :ARG0 (s14e / ethnic-group
            :name (s14n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s14p / person
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s14x3 / 带到-01
        :ARG0 s14e
        :ARG1 (s14x6 / 博士)
        :ARG2 (s14x4 / 实验室
            :quant 1
            :unit (s14x5 / 个)
            :place (s14b / building
                :name (s14n2 / name
                    :op1 "帝国大厦")))
        :cause (s14x8 / 指令
            :possessor (s14i2 / individual-person
                :name (s14n4 / name
                    :op1 "格拉斯")))
        :aspect performance)
    :manner (s14x2 / 不料))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 继续-01
        :ARG0 (s15i2 / individual-person
            :name (s15n / name
                :op1 "格拉斯"))
        :ARG1 (s15x2 / 游说-01
            :ARG0 s15i2
            :ARG1 (s15x3 / 博士)
            :ARG2 (s15x4 / 计划
                :mod (s15x5 / 合成-01
                    :aspect process)
                :possessor s15i2)
            :aspect endeavor)
        :aspect endeavor)
    :op2 (s15x6 / 退而求其次-01
        :ARG0 s15i2
        :aspect performance)
    :op3 (s15c / consecutive
        :op1 (s15x7 / 到-01
            :ARG0 (s15a2 / and
                :op1 (s15p / person
                    :refer-person 3rd
                    :refer-number plural)
                :op2 (s15e / ethnic-group
                    :name (s15n2 / name
                        :op1 "戴"
                        :op2 "立克"
                        :op3 "人")))
            :ARG1 (s15x8 / 星球
                :mod (s15x9 / 新)
                :quant 1
                :unit (s15x10 / 个))
            :aspect activity)
        :op2 (s15x11 / 过-01
            :ARG1 (s15x13 / 新生)
            :mod (s15x12 / 重)
            :aspect process))
    :op4 (s15x14 / 改掉-00
        :ARG0 s15e
        :ARG1 (s15x15 / 惯性
            :mod (s15x16 / 入侵-01
                :aspect process)
            :mod (s15x17 / 杀戮-01
                :aspect process))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 同意-01
        :ARG0 (s16x3 / 博士)
        :aspect state)
    :op2 (s16x2 / 协助-02
        :ARG0 s16x3
        :ARG1 (s16i2 / individual-person
            :name (s16n / name
                :op1 "格拉斯"))
        :ARG2 (s16x4 / 注入-01
            :ARG0 s16x3
            :ARG1 (s16d / dna
                :possessor (s16e / ethnic-group
                    :name (s16n3 / name
                        :op1 "戴"
                        :op2 "立克")))
            :ARG2 (s16x5 / 人
                :mod (s16p / planet
                    :name (s16n2 / name
                        :op1 "地球"))
                :ARG0-of (s16x6 / 死-01
                    :mod (s16x7 / 已)
                    :aspect state))
            :ARG2-of (s16x8 / 成为-01
                :ARG0 s16x5
                :ARG1 (s16x9 / 人
                    :mod s16e)
                :aspect performance)
            :aspect performance)
        :aspect endeavor))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17i2 / implicit-argument)
    :op2 (s17h / have-reason-91
        :ARG1 (s17x / 解释-01
            :ARG0 (s17i3 / individual-person
                :name (s17n / name
                    :op1 "格拉斯"))
            :ARG3 (s17x2 / 需要-03
                :ARG0 (s17x3 / 工程
                    :mod (s17x4 / 基因))
                :aspect state))
        :ARG2 (s17a2 / and
            :op1 (s17x5 / 建立-01
                :ARG0 (s17p / person
                    :refer-person 3rd
                    :refer-number plural
                    :ARG0-of (s17x23 / 以-01
                        :ARG1 (s17x24 / 身份
                            :ARG1-of (s17i4 / identity-91
                                :ARG2 (s17x25 / 业主)))
                        :aspect state))
                :ARG1 (s17b / building
                    :name (s17n3 / name
                        :op1 "帝国大厦"))
                :ARG2 (s17c / city
                    :name (s17n2 / name
                        :op1 "纽约市"))
                :aspect performance)
            :op2 (s17x6 / 安装-01
                :ARG0 s17p
                :ARG1 (s17x7 / 接收器
                    :mod (s17x8 / 特别)
                    :quant 1
                    :unit (s17x10 / 个))
                :ARG2 (s17x9 / 天台)
                :aspect performance)
            :purpose (s17x11 / 待-01
                :ARG1 (s17x12 / 时
                    :temporal-of (s17x13 / 活跃-01
                        :ARG1 (s17x14 / 耀斑)
                        :degree intensifier
                        :aspect state))
                :aspect process)
            :ARG0-of (s17x15 / 即-02
                :ARG1 (s17x16 / 变成-01
                    :ARG1 (s17x17 / 人类
                        :mod (s17x18 / 这些))
                    :ARG2 (s17x19 / 人
                        :mod (s17e / ethnic-group
                            :name (s17n4 / name
                                :op1 "戴"
                                :op2 "立克")))
                    :temporal (s17x20 / 后
                        :op1 (s17t / temporal-quantity
                            :quant (s17x21 / 十多)
                            :unit (s17x22 / 分钟)))
                    :aspect process)
                :aspect state))))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 完成-01
        :ARG0 (s18x4 / 工程
            :mod (s18x5 / 基因))
        :mod (s18x6 / 已)
        :temporal (s18x7 / 时
            :mod (s18x8 / 这)))
    :op2 (s18x2 / 等待-01
        :ARG0 (s18x11 / 人
            :refer-number plural)
        :ARG1 (s18x9 / 来临-01
            :ARG0 (s18x10 / 耀斑))
        :temporal (s18x15 / 正在))
    :op3 (s18x3 / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "格拉斯"))
        :ARG1 (s18x13 / 异常-01
            :ARG0 (s18x14 / 基因))
        :manner (s18x12 / 忽然)))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19i3 / implicit-predicate)
    :ARG2 (s19h2 / have-reason-91
        :ARG1 (s19x / 動手脚-00
            :ARG1 (s19x4 / 工程)
            :aspect performance
            :cause-of (s19x2 / 变成-01
                :ARG0 (s19x3 / 人类)
                :aspect process))
        :ARG2 (s19a / and
            :op1 (s19x12 / 怀疑-01
                :ARG0 (s19x13 / 其余
                    :part (s19e2 / ethnic-group
                        :name (s19n2 / name
                            :op1 "戴"
                            :op2 "立克")))
                :ARG1 (s19i2 / individual-person
                    :name (s19n / name
                        :op1 "格拉斯"))
                :aspect state)
            :op2 (s19x8 / 认为-01
                :ARG0 (s19e / ethnic-group)
                :ARG1 (s19h3 / have-mod-91
                    :ARG0 (s19x11 / 态度)
                    :ARG1 (s19x9 / 软
                        :mod (s19x10 / 偏))
                    :aspect state)
                :aspect state)
            :op3 (s19x5 / 格格不入-01
                :ARG0 (s19a2 / and
                    :op1 (s19x6 / 作风
                        :temporal (s19x7 / 过去)))
                :aspect state))))

# ::snt 20
# sentence level graph:
(s20x / 制伏-00
    :ARG0 (s20p / person
        :refer-number plural
        :refer-person 3rd)
    :ARG1 (s20i2 / individual-person
        :name (s20n / name
            :op1 "格拉斯"))
    :temporal (s20x2 / 同时)
    :mod (s20x3 / 还)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21c / contrast-91
    :ARG2 (s21c2 / consecutive
        :op1 (s21x3 / 明白-01
            :ARG0 (s21i3 / individual-person
                :name (s21n4 / name
                    :op1 "琼斯"))
            :ARG1 (s21x5 / 指示-02
                :ARG0 (s21x6 / 博士)
                :aspect performance
                :place (s21c3 / city-district
                    :name (s21n3 / name
                        :op1 "胡佛"
                        :op2 "村")))
            :aspect state
            :temporal (s21x4 / 终于))
        :op2 (s21x / 走到-01
            :ARG0 (s21a / and
                :op1 (s21i2 / individual-person
                    :name (s21n2 / name
                        :op1 "塔罗"
                        :op2 "拉")))
            :ARG1 (s21x2 / 天台
                :place (s21b / building
                    :name (s21n / name
                        :op1 "帝国大厦")))
            :aspect performance)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 赶到-01
        :ARG0 (s22x6 / 博士)
        :ARG1 (s22x9 / 天台)
        :temporal (s22x7 / 时
            :mod (s22x14 / 这))
        :mod (s22x8 / 也)
        :aspect performance)
    :op2 (s22x2 / 试图-01
        :ARG0 s22x6
        :ARG1 (s22x10 / 拆走
            :ARG0 s22x6
            :ARG1 (s22x11 / 接收器
                :mod (s22x12 / 那))
            :aspect process)
        :aspect performance)
    :op3 (s22x3 / 成功-01
        :ARG0 s22x10
        :aspect performance
        :polarity -)
    :op4 (s22x4 / 击-01
        :ARG0 (s22x5 / 闪电)
        :ARG1 s22x6
        :result (s22x13 / 昏倒-01
            :ARG0 s22x6
            :aspect state)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23c / consecutive
    :op1 (s23x / 派出-01
        :ARG0 (s23e / ethnic-group
            :name (s23n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s23x3 / 奴隶
            :mod (s23x4 / 猪))
        :ARG1 (s23x5 / 试图-01
            :ARG0 s23x3
            :ARG1 (s23x6 / 杀掉-01
                :ARG0 s23x3
                :ARG1 (s23x7 / 博士)
                :aspect process)
            :aspect endeavor)
        :temporal (s23x8 / 此时)
        :aspect performance)
    :op2 (s23x2 / 幸免于难-01
        :ARG0 s23x7
        :reason (s23a / and
            :op1 (s23x9 / 出手-01
                :ARG0 (s23i3 / individual-person
                    :name (s23n2 / name
                        :op1 "琼斯"))
                :aspect performance)
            :op2 (s23x10 / 相救-00
                :ARG0 s23i3
                :aspect performance))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24c / consecutive
    :op1 (s24x / 醒来-01
        :ARG0 (s24x3 / 博士)
        :temporal (s24x4 / 后
            :ARG0 (s24x5 / 不久))
        :aspect state)
    :op2 (s24x2 / 意识-01
        :ARG0 s24x3
        :ARG1 (s24x6 / 改造-01
            :ARG1 (s24x7 / 人们)
            :ARG2 (s24e / ethnic-group
                :name (s24n / name
                    :op1 "戴"
                    :op2 "立克"))
            :mod (s24x8 / 已))))

# ::snt 25
# sentence level graph:
(s25h / have-reason-91
    :ARG0 (s25x / 深信-01
        :ARG0 (s25x3 / 博士)
        :ARG1 (s25x4 / 改造-01
            :ARG0 (s25e / ethnic-group
                :name (s25n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s25x5 / 人类
                :quant (s25x6 / 更多))
            :aspect process)
        :aspect state)
    :ARG1 (s25x2 / 诱使-00
        :ARG0 s25x3
        :ARG1 (s25e2 / ethnic-group
            :name (s25n2 / name
                :op1 "戴"
                :op2 "立克"))
        :ARG2 (s25x7 / 来到-01
            :ARG0 s25e2
            :ARG1 (s25x8 / 剧院
                :place-of (s25x9 / 工作-01
                    :ARG0 (s25i2 / individual-person
                        :name (s25n3 / name
                            :op1 "塔罗"
                            :op2 "拉"))
                    :aspect habitual))
            :aspect performance)
        :aspect endeavor))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 试图-01
        :ARG0 (s26e / ethnic-group
            :name (s26n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s26x3 / 杀死-01
            :ARG0 s26e
            :ARG1 (s26x4 / 博士))
        :temporal (s26x5 / 后
            :op1 (s26x6 / 发现-01
                :ARG0 s26e
                :ARG1 (s26x7 / 踪影
                    :possessor s26x4))))
    :op2 (s26x2 / 舍身取命-00
        :ARG0 (s26i2 / individual-person
            :name (s26n2 / name
                :op1 "格拉斯")))
    :op3 (s26x8 / 救-01
        :ARG0 s26i2
        :ARG1 s26x4
        :frequency (s26r / rate-entity-91
            :ARG1 1)))

# ::snt 27
# sentence level graph:
(s27b / but-91
    :ARG0 (s27c / consecutive
        :op1 (s27x / 见-01
            :ARG0 (s27e / ethnic-group
                :name (s27n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s27x2 / 此)
            :aspect state)
        :op2 (s27x3 / 令-01
            :ARG0 s27e
            :ARG1 (s27e2 / ethnic-group
                :name (s27n2 / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s27x6 / 改造-01
                    :temporal (s27x7 / 刚)
                    :aspect performance))
            :ARG2 (s27x4 / 攻击-01
                :ARG0 s27e2
                :ARG1 (s27x5 / 博士)
                :aspect process)
            :aspect endeavor))
    :ARG1 (s27x8 / 开火-01
        :ARG0 s27e2
        :ARG1 s27e
        :substitute (s27x9 / 服从-01
            :ARG0 s27e2
            :ARG1 (s27x10 / 指令)
            :aspect performance
            :polarity -)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28h / have-reason-91
    :ARG2 (s28x / 加入-02
        :ARG0 (s28x12 / 博士)
        :ARG2 (s28x9 / 基因
            :part-of (s28x10 / 领主
                :mod (s28x11 / 时间)))
        :aspect performance
        :causer (s28h2 / have-91
            :ARG0 (s28e / ethnic-group
                :name (s28n / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s28x4 / 改造-01
                    :aspect performance))
            :ARG1 (s28x2 / 意识
                :mod (s28x3 / 反抗-01
                    :aspect habitual))
            :aspect state)
        :temporal (s28x5 / 协助-02
            :ARG1 (s28i2 / individual-person
                :name (s28n2 / name
                    :op1 "格拉斯"))
            :ARG2 (s28x6 / 进入-01
                :ARG1 (s28x7 / 工程
                    :mod (s28x8 / 基因)))
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 不敌-01
        :ARG0 (s29e / ethnic-group
            :name (s29n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s29x4 / 袭击
            :mod (s29x5 / 火力)
            :mod (s29x6 / 强劲))
        :aspect state)
    :op2 (s29x2 / 全军覆没-01
        :mod (s29x7 / 几乎)
        :aspect state)
    :op3 (s29x3 / 决定-01
        :ARG0 (s29x12 / 台
            :quant 1
            :ARG0-of (s29x13 / 硕果仅存-01
                :aspect state))
        :ARG1 (s29x8 / 逃到-01
            :ARG1 (s29x9 / 时空
                :mod (s29x10 / 别)
                :quant 1
                :unit (s29x11 / 个))
            :aspect process)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30c / consecutive
    :op1 (s30x / 道别-01
        :ARG0 (s30a2 / and
            :op1 (s30x6 / 博士)
            :op2 (s30i3 / individual-person
                :name (s30n2 / name
                    :op1 "钟斯")))
        :ARG1 (s30x4 / 人
            :example (s30a / and
                :op1 (s30i2 / individual-person
                    :name (s30n / name
                        :op1 "培"
                        :op2 "罗拉"))
                :op2 (s30x5 / 等)))
        :aspect performance)
    :op2 (s30x2 / 回到-01
        :ARG0 s30a2
        :ARG1 (s30x7 / 底部
            :part-of (s30w / work-of-art
                :name (s30n4 / name
                    :op1 "自由"
                    :op2 "神像")))
        :aspect performance)
    :op3 (s30x3 / 乘坐-01
        :ARG0 s30a2
        :ARG1 (s30s / ship
            :name (s30n3 / name
                :op1 "TARDIS"))
        :aspect state)
    :op4 (s30x9 / 离开-01
        :ARG0 s30a2
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i2 / identity-91
        :ARG1 (s31x / 集
            :mod (s31x2 / 这))
        :ARG2 (s31x3 / 改造-01
            :ARG0 (s31e / ethnic-group
                :name (s31n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s31x4 / 人类)
            :ARG2 (s31x5 / 同类
                :possessor s31e)
            :ord (s31o / ordinal-entity
                :value 1
                :unit (s31x6 / 次))
            :aspect performance)
        :aspect state
        :polarity -)
    :op2 (s31h2 / have-91
        :ARG0 s31e
        :ARG1 (s31x7 / 计划
            :mod (s31x8 / 此))
        :mod (s31x9 / 就)
        :aspect state
        :place (s31s / show
            :name (s31n2 / name
                :op1 "背水一战"))))

# ::snt 32
# sentence level graph:
(s32x / 目睹-01
    :ARG1 (s32x2 / 成为-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "克拉拉"
                :op2 "·"
                :op3 "奥"
                :op4 "斯瓦尔德")
            :ARG1-of (s32i3 / identity-91
                :ARG2 (s32x3 / 女子
                    :mod (s32x4 / 神秘))
                :aspect state))
        :ARG1 (s32e / ethnic-group
            :name (s32n2 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect performance)
    :mod (s32x5 / 亲眼)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33i2 / identity-91
        :ARG1 (s33x2 / 集
            :mod (s33x3 / 这))
        :ARG2 (s33x4 / 剧集
            :part-of (s33s2 / show
                :name (s33n4 / name
                    :op1 (s33x14 / 异世)
                    :op2 (s33x13 / 奇人))
                :ord (s33o / ordinal-entity
                    :unit (s33x6 / 部)
                    :value 1)
                :ARG0-of (s33x11 / 为-02
                    :ARG1 (s33x12 / 背景)
                    :ARG2 (s33b / building
                        :name (s33n / name
                            :op1 "帝国大厦"))
                    :aspect state)))
        :aspect state
        :polarity -)
    :op2 (s33x / 到-01
        :ARG1 (s33x7 / 这儿)
        :mod (s33x8 / 就)
        :temporal (s33s / show
            :name (s33n2 / name
                :op1 "追捕")
            :temporal (s33d / date-entity
                :year 1966))
        :mod (s33x9 / 早)
        :aspect performance)
    :op3 (s33i3 / identity-91
        :ARG1 (s33x10 / 对手
            :possessor (s33p / person
                :refer-number singular
                :refer-person 3rd))
        :ARG2 (s33e / ethnic-group
            :name (s33n3 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 问-01
        :ARG0 s34i2
        :ARG1 (s34x5 / 认识-01
            :ARG0 s34i3
            :ARG1 (s34x6 / 博士)
            :manner (s34u / umr-unknown)
            :aspect state)
        :ARG2 s34i3
        :temporal (s34x3 / 时
            :op1 (s34x4 / 闲聊-01
                :ARG0 (s34a / and
                    :op1 (s34i2 / individual-person
                        :name (s34n / name
                            :op1 "塔罗拉"))
                    :op2 (s34i3 / individual-person
                        :name (s34n2 / name
                            :op1 "琼斯")))
                :aspect activity))
        :aspect performance)
    :op2 (s34x2 / 指-02
        :ARG0 s34i3
        :ARG1 (s34x7 / 相识-01
            :ARG0 (s34a2 / and
                :op1 s34i3
                :op2 s34x6)
            :place (s34x8 / 医院)
            :ARG1-of (s34i4 / identity-91
                :ARG2 (s34x9 / 事
                    :ARG1-of (s34i5 / identity-91
                        :ARG2 (s34x10 / 相遇-01
                            :ARG0 (s34x11 / 人
                                :quant 2)
                            :ord (s34o / ordinal-entity
                                :value 1
                                :unit (s34x12 / 次))
                            :temporal (s34s / show
                                :name (s34n3 / name
                                    :op1 "史密斯"
                                    :op2 "与"
                                    :op3 "琼斯"))
                            :aspect state))))
            :aspect performance)
        :aspect state))

# ::snt 35
# sentence level graph:
(s35b / but-91
    :ARG1 (s35x / 编写-01
        :ARG0 (s35i2 / individual-person
            :name (s35n / name
                :op1 "史蒂芬"
                :op2 "·"
                :op3 "莫法特"))
        :ARG1 (s35x2 / 剧本
            :part-of (s35s / show
                :name (s35n2 / name
                    :op1 "戴"
                    :op2 "立克"
                    :op3 "的"
                    :op4 "进化")))
        :aspect performance
        :mod (s35x12 / 原本))
    :ARG2 (s35h / have-reason-91
        :ARG0 (s35x3 / 出任-01
            :ARG0 s35i2
            :ARG1 (s35x10 / 编剧-00
                :ARG1 (s35s2 / show
                    :name (s35n3 / name
                        :op1 "眨眼"))
                :aspect habitual)
            :temporal (s35x11 / 后来)
            :aspect state)
        :ARG1 (s35x4 / 交由-01
            :ARG2 (s35x5 / 负责-01
                :ARG1 (s35x6 / 剧本
                    :part-of (s35x7 / 集
                        :mod (s35x8 / 这)))
                :aspect state)
            :mod (s35x9 / 才)
            :aspect performance)
        :aspect state))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 安排-01
        :ARG1 (s36x2 / 设在-01
            :ARG1 (s36x3 / 背景
                :possessor (s36x4 / 集
                    :mod (s36x5 / 这)))
            :ARG2 (s36d / date-entity
                :year 1930)
            :aspect state)
        :manner (s36x6 / 特意)
        :aspect performance)
    :op2 (s36h / have-reason-91
        :ARG0 (s36x7 / 认为-01
            :ARG0 (s36i2 / individual-person
                :name (s36n / name
                    :op1 "戴维斯"))
            :ARG1 (s36x8 / 侧重-01
                :ARG1 (s36x9 / 系列
                    :quant 2
                    :unit (s36x10 / 个))
                :ARG2 (s36a2 / and
                    :op1 (s36x11 / 当代)
                    :op2 (s36x12 / 未来))
                :aspect state
                :mod (s36x18 / 过于))
            :aspect state)
        :ARG1 (s36x13 / 认为-01
            :ARG0 s36i2
            :ARG1 (s36x14 / 吸引-01
                :ARG0 (s36x17 / 剧集)
                :ARG1 (s36x15 / 目光
                    :possessor (s36x16 / 观众))
                :aspect state)
            :aspect state)
        :aspect state))

# ::snt 37
# sentence level graph:
(s37x / 观看-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "雷娜"))
    :ARG1 (s37x3 / 电影
        :mod (s37x4 / 怪兽)
        :temporal (s37x5 / 旧时)
        :quant (s37x6 / 一些)
        :ARG0-of (s37x7 / 包括-01
            :ARG1 (s37w / work-of-art
                :name (s37n2 / name
                    :op1 "科学"
                    :op2 "怪人")
                :ARG1-of (s37x8 / 上映-01
                    :temporal (s37d / date-entity
                        :year 1931)
                    :aspect performance))
            :aspect state))
    :reason (s37t / thing
        :refer-person 3rd
        :refer-number singular)
    :manner (s37x2 / 特意)
    :aspect habitual
    :cause-of (s37x9 / 为-02
        :ARG0 s37i2
        :ARG1 (s37x10 / 背景
            :mod (s37x11 / 时代)
            :possessor (s37x14 / 集
                :mod (s37x15 / 这)))
        :ARG2 (s37d2 / date-entity
            :era (s37x12 / 大萧条))
        :temporal (s37x13 / 最终)
        :aspect state))

# ::snt 38
# sentence level graph:
(s38h / have-91
    :ARG0 (s38a / and
        :op1 (s38x3 / 稿
            :part-of (s38x5 / 集
                :mod (s38x6 / 这))
            :ord (s38o / ordinal-entity
                :value 1))
        :op2 (s38x7 / 剧本
            :mod (s38x8 / 最终)))
    :ARG1 (s38x / 出入
        :quant (s38x2 / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39i2 / implicit-argument
    :example (s39h / have-reason-91
        :ARG1 (s39b / but-91
            :ARG1 (s39x / 打算-01
                :ARG0 (s39i3 / individual-person
                    :name (s39n / name
                        :op1 "雷娜"))
                :ARG1 (s39x2 / 设在-01
                    :ARG0 s39i3
                    :ARG1 (s39x3 / 背景)
                    :ARG2 (s39x4 / 内
                        :op1 (s39x5 / 酒吧))
                    :aspect state)
                :aspect state)
            :ARG2 (s39x19 / 认为-01
                :ARG0 (s39i6 / individual-person
                    :name (s39n4 / name
                        :op1 "拉塞尔"
                        :op2 "·"
                        :op3 "T"
                        :op4 "·"
                        :op5 "戴维斯")
                    :ARG0-of (s39i7 / identity-91
                        :ARG1 (s39a4 / and
                            :op1 (s39x28 / 制作人
                                :place (s39x29 / 剧集)
                                :mod (s39x30 / 执行-01
                                    :aspect habitual))
                            :op2 (s39x26 / 编剧
                                :mod (s39x27 / 总)))
                        :aspect state))
                :ARG1 (s39x20 / 相符-01
                    :ARG0 (s39a3 / and
                        :op1 (s39x22 / 风格
                            :manner-of (s39x23 / 爵士乐
                                :ARG1-of (s39x24 / 播出-01
                                    :ARG0 (s39x25 / 酒吧)
                                    :aspect habitual)))
                        :op2 (s39x21 / 剧情))
                    :polarity -
                    :aspect state)
                :aspect state))
        :ARG2 (s39x6 / 改为-01
            :ARG0 s39i3
            :ARG1 s39x4
            :ARG2 (s39c / city-district
                :name (s39n2 / name
                    :op1 "胡佛"
                    :op2 "村")))
        :aspect performance))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40i4 / implicit-predicate)
    :op2 (s40x / 删除-01
        :ARG1 (s40x2 / 情节
            :ARG0-of (s40x3 / 发现-01
                :ARG0 (s40i3 / individual-person
                    :name (s40n3 / name
                        :op1 "塔罗拉"))
                :ARG1 (s40x9 / 笼子)
                :aspect performance
                :place (s40b / building
                    :name (s40n2 / name
                        :op1 "帝国大厦")
                    :ARG2-of (s40x4 / 装满-01
                        :ARG1 (s40x5 / 失败品
                            :ARG1-of (s40x6 / 实验-01
                                :aspect performance
                                :ARG0-of (s40i2 / identity-91
                                    :ARG1 (s40x7 / 改造-01
                                        :ARG2 (s40x8 / 人
                                            :mod (s40e / ethnic-group
                                                :name (s40n / name
                                                    :op1 "戴"
                                                    :op2 "立克")))
                                        :aspect performance))))
                        :aspect state))))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41x / 取景-01
        :ARG1 (s41c / city
            :name (s41n / name
                :op1 "纽约"))
        :aspect habitual)
    :op2 (s41i2 / implicit-predicate
        :ARG1 (s41x2 / 镜头
            :quant (s41x3 / 大部份)
            :part-of (s41x4 / 集
                :mod (s41x5 / 这))
            :ARG0-of (s41x6 / 包括-01
                :ARG1 (s41a2 / and
                    :op1 (s41p / park
                        :name (s41n2 / name
                            :op1 "中央公园"))
                    :op2 (s41b / building
                        :name (s41n3 / name
                            :op1 "帝国大厦"))
                    :op3 (s41w / work-of-art
                        :name (s41n4 / name
                            :op1 "自由"
                            :op2 "神像")))
                :aspect state))))

# ::snt 42
# sentence level graph:
(s42b / but-91
    :ARG0 (s42x / 众多-01
        :ARG0 (s42x2 / 地点
            :place-of (s42x3 / 拍摄-01
                :aspect habitual))
        :aspect state)
    :ARG1 (s42x4 / 完成-01
        :ARG0 (s42i2 / individual-person
            :name (s42n / name
                :op1 "占士"
                :op2 "·"
                :op3 "史唐")
            :ARG1-of (s42i3 / identity-91
                :ARG2 (s42x10 / 导演)
                :aspect state))
        :ARG1 (s42x7 / 拍摄-01
            :aspect habitual
            :quant (s42x8 / 所有)
            :place (s42x9 / 外景))
        :duration (s42t / temporal-quantity
            :mod (s42x5 / 只)
            :unit (s42x6 / 天)
            :quant 3)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43a2 / and
        :op1 (s43x / 取景-01
            :ARG1 (s43c / country
                :name (s43n / name
                    :op1 "英国"))
            :aspect habitual)
        :op2 (s43i2 / implicit-predicate
            :ARG1 (s43x8 / 其余
                :part (s43x9 / 镜头))))
    :op2 (s43x2 / 充当-01
        :ARG1 (s43p / park
            :name (s43n2 / name
                :op1 "布特"
                :op2 "公园")
            :ARG0-of (s43x3 / 位于-01
                :ARG1 (s43c3 / city
                    :name (s43n4 / name
                        :op1 "卡迪夫"))
                :aspect state))
        :ARG2 (s43c2 / city-district
            :name (s43n3 / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect state)
    :op3 (s43x4 / 拍摄-01
        :ARG1 (s43x5 / 剧院)
        :place (s43c4 / city
            :name (s43n5 / name
                :op1 "朗达卡嫩塔夫"))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44b / but-91
    :ARG1 (s44x / 拍摄-01
        :ARG1 (s44x2 / 实景
            :part-of (s44x3 / 集
                :mod (s44x4 / 这)))
        :place (s44c / country
            :name (s44n / name
                :op1 "美国"))
        :aspect habitual)
    :ARG2 (s44x5 / 修改-01
        :ARG1 (s44x6 / 距离
            :ARG0-of (s44i2 / identity-91
                :ARG1 (s44x10 / 之间
                    :op1 (s44x11 / 地标
                        :quant (s44x12 / 一些)))
                :aspect state))
        :reason (s44x7 / 考虑-01
            :ARG1 (s44x8 / 需要-01
                :ARG1 (s44x9 / 剧情)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 45
# sentence level graph:
(s45i2 / implicit-argument
    :example (s45a / and
        :op1 (s45h / have-reason-91
            :ARG1 (s45a2 / and
                :op1 (s45x / 看到-01
                    :ARG1 (s45x2 / 正面
                        :part-of (s45b / building
                            :name (s45n / name
                                :op1 "帝国大厦")))
                    :place (s45c / city-district
                        :name (s45n2 / name
                            :op1 "胡佛"
                            :op2 "村"))
                    :place (s45x3 / 中
                        :op1 (s45x4 / 剧))
                    :aspect state)
                :op2 (s45b2 / but-91
                    :ARG2 (s45x5 / 距离-01
                        :ARG0 (s45a3 / and
                            :op1 (s45p / park
                                :name (s45n3 / name
                                    :op1 "中央公园"))
                            :op2 s45b)
                        :ARG1 (s45x6 / 左右
                            :op1 (s45d / distance-quantity
                                :value 2
                                :unit (s45x7 / 公里)))
                        :mod (s45x11 / 事实上)
                        :aspect state)))
            :ARG2 (s45x8 / 错-01
                :ARG0 (s45x9 / 设定
                    :mod (s45x10 / 这))
                :aspect state)
            :aspect state)))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46i2 / implicit-predicate)
    :op2 (s46b / but-91
        :ARG1 (s46x / 有限-01
            :ARG1 (s46x2 / 距离-01
                :ARG0 (s46a2 / and
                    :op1 (s46w / work-of-art
                        :name (s46n / name
                            :op1 "自由"
                            :op2 "神像")
                        :place (s46x6 / 剧中))
                    :op2 (s46b2 / building
                        :name (s46n2 / name
                            :op1 "帝国大厦")))
                :aspect state)
            :aspect state
            :mod (s46x7 / 相当))
        :ARG2 (s46x3 / 距离-01
            :ARG1 (s46x5 / 两者)
            :ARG2 (s46d / distance-quantity
                :unit (s46x4 / 公里)
                :value 8)
            :aspect state
            :mod (s46x8 / 事实上))))

# ::snt 47
# sentence level graph:
(s47x / 遇到-01
    :ARG1 (s47x2 / 障碍
        :quant (s47x3 / 一些))
    :duration (s47x4 / 拍摄-01
        :ARG1 (s47x5 / 集
            :mod (s47x6 / 这))
        :aspect performance)
    :aspect state)

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48e / exist-91
        :ARG1 (s48x2 / 问题
            :ARG1-of (s48i2 / identity-91
                :ARG2 (s48b / but-91
                    :ARG1 (s48x9 / 打算-01
                        :ARG0 (s48i3 / individual-person
                            :name (s48n4 / name
                                :op1 "雷娜"))
                        :ARG1 (s48x11 / 停泊-01
                            :ARG0 (s48s / ship
                                :name (s48n3 / name
                                    :op1 "TARDIS"))
                            :ARG1 (s48x12 / 屋顶
                                :part-of (s48t / theater
                                    :name (s48n2 / name
                                        :op1 "百老汇"
                                        :op2 "剧院")))
                            :aspect process)
                        :aspect state
                        :mod (s48x10 / 原先))
                    :ARG2 (s48x3 / 改-01
                        :ARG1 (s48x8 / 地点)
                        :ARG2 (s48x7 / 下
                            :op1 (s48w / work-of-art
                                :name (s48n / name
                                    :op1 "自由"
                                    :op2 "神像")))
                        :aspect performance
                        :reason (s48x4 / 考虑-01
                            :ARG1 (s48x5 / 有限-01
                                :ARG0 (s48x6 / 资金)
                                :aspect state)
                            :aspect state)))
                :aspect state)
            :topic (s48x13 / 经费))
        :aspect state))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / implicit-predicate)
    :op2 (s49e / exist-91
        :ARG1 (s49x2 / 问题
            :ARG1-of (s49i3 / identity-91
                :ARG2 (s49x3 / 发现-01
                    :ARG0 (s49x12 / 剧组)
                    :ARG1 (s49x9 / 准备-01
                        :ARG1 (s49x10 / 手套
                            :possessor (s49i4 / individual-person
                                :name (s49n / name
                                    :op1 "格拉斯"))
                            :mod (s49x11 / 特制))
                        :aspect performance)
                    :aspect state
                    :temporal (s49x4 / 直到
                        :op1 (s49t / temporal-quantity
                            :mod (s49x5 / 前
                                :op1 (s49x6 / 拍摄-01))
                            :unit (s49x7 / 刻)
                            :value 1))
                    :mod (s49x8 / 才))
                :aspect state)
            :topic (s49x13 / 道具))
        :aspect state))

# ::snt 50
# sentence level graph:
(s50x / 要求-01
    :ARG0 (s50x2 / 剧组)
    :ARG1 (s50x3 / 演员)
    :ARG2 (s50x4 / 戴上-01
        :ARG0 s50x3
        :ARG1 (s50x5 / 手套
            :material (s50x6 / 皮制)
            :ARG1-of (s50x7 / 专用-01
                :ARG2 (s50x8 / 烧焊)
                :aspect state))
        :aspect process)
    :purpose (s50x9 / 解决-01
        :ARG1 (s50x10 / 问题
            :mod (s50x11 / 这))
        :aspect process)
    :aspect state
    :mod (s50x12 / 只能))

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51x / 难题
        :mod (s51x2 / 拍摄-01
            :aspect habitual)
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x3 / 被迫-01
                :ARG1 (s51x4 / 延迟-01
                    :ARG0 (s51x5 / 拍摄-01
                        :ARG1 (s51x6 / 幕
                            :quant 1
                            :mod (s51x7 / 其中)
                            :place (s51p / park
                                :name (s51n / name
                                    :op1 "中央公园")))
                        :aspect habitual)
                    :aspect state)
                :reason (s51x8 / 不足-01
                    :ARG0 (s51x9 / 光线)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x / 首播-01
        :ARG0 (s52c / company
            :name (s52n2 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 (s52s / show
            :name (s52n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :temporal (s52d / date-entity
            :year 2007
            :month 4
            :day 28)
        :aspect performance)
    :op2 (s52x2 / 吸引-02
        :ARG0 s52s
        :ARG1 (s52x3 / 人
            :quant 6970000)
        :ARG2 (s52x5 / 收看-01
            :aspect performance)
        :mod (s52x4 / 共)
        :aspect performance)
    :op3 (s52x6 / 名列-01
        :ARG0 s52s
        :ARG1 (s52o / ordinal-entity
            :value 7)
        :place (s52x7 / 排行榜
            :mod (s52x8 / 收视)
            :temporal (s52x9 / 星期
                :mod (s52x10 / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53i2 / identity-91
        :ARG1 (s53x6 / 得分-00
            :ARG0 (s53x7 / 集
                :mod (s53x8 / 这))
            :aspect performance)
        :ARG2 (s53s / score-entity
            :value 85
            :unit (s53x9 / 分))
        :aspect state)
    :op2 (s53x / 满意-01
        :ARG0 (s53x2 / 影评人)
        :ARG1 s53x7
        :mod (s53x5 / 大致)
        :aspect state)
    :topic (s53x3 / 指数
        :degree-of (s53x4 / 欣赏-01
            :aspect habitual)))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x16 / 给-01
        :ARG0 (s54i5 / individual-person
            :name (s54n4 / name
                :op1 "特"
                :op2 "拉维斯"
                :op3 "·"
                :op4 "费科")
            :ARG0-of (s54h2 / have-org-role-91
                :ARG1 (s54c / company
                    :name (s54n5 / name
                        :op1 "IGN"))))
        :ARG1 (s54x18 / 集
            :mod (s54x19 / 这))
        :ARG2 (s54s / score-on-scale-91
            :ARG1 6.7
            :ARG3 10
            :ARG1-of (s54h3 / have-mod-91
                :ARG2 (s54x20 / 不过不失)
                :aspect state))
        :aspect performance)
    :op2 (s54x / 欣赏-01
        :ARG0 s54i5
        :ARG1 (s54a2 / and
            :op1 (s54x2 / 反应-01
                :ARG0 (s54x3 / 化学)
                :ARG1 (s54a3 / and
                    :op1 (s54i2 / individual-person
                        :name (s54n / name
                            :op1 "田纳特"))
                    :op2 (s54i3 / individual-person
                        :name (s54n2 / name
                            :op1 "阿吉曼")))
                :aspect performance)
            :op2 (s54x4 / 化妆-01
                :ARG1 (s54x5 / 奴隶
                    :mod (s54x6 / 猪))
                :aspect performance)
            :op3 (s54x7 / 人性化
                :mod (s54e / ethnic-group
                    :name (s54n3 / name
                        :op1 "戴"
                        :op2 "立克"))))
        :aspect state)
    :op3 (s54b / but-91
        :ARG2 (s54x8 / 直言-01
            :ARG0 s54i5
            :ARG1 (s54h / have-91
                :ARG0 s54x18
                :ARG1 (s54x12 / 地方
                    :mod (s54x13 / 合理
                        :polarity -)
                    :quant (s54x14 / 太多))
                :cause-of (s54x15 / 大打折扣-01
                    :ARG0 s54x18
                    :aspect performance)
                :aspect state)
            :temporal (s54x9 / 同时)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x4 / 给-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "阿拉斯"
                :op2 "代尔")
            :ARG0-of (s55h / have-org-role-91
                :ARG1 (s55n2 / newspaper
                    :name (s55n3 / name
                        :op1 "影音"
                        :op2 "俱乐部")
                    :ARG1 (s55i3 / identity-91
                        :ARG2 (s55x5 / 报纸
                            :mod (s55x6 / 娱乐))
                        :aspect state))))
        :ARG1 (s55x8 / 集
            :mod (s55x9 / 这))
        :ARG2 (s55s / score-on-scale-91
            :ARG1 (s55b / b))
        :aspect performance)
    :op2 (s55x / 赞扬-02
        :ARG0 s55i2
        :ARG1 (s55a2 / and
            :op1 (s55x7 / 作用-01
                :ARG0 (s55i5 / individual-person
                    :name (s55n8 / name
                        :op1 "琼斯"))
                :place (s55x10 / 剧中)
                :aspect performance)
            :op2 (s55x2 / 演出-01
                :ARG0 (s55x3 / 配角
                    :refer-number plural)
                :aspect habitual))
        :aspect performance)
    :op3 (s55b2 / but-91
        :ARG2 (s55x11 / 表示-02
            :ARG0 s55i2
            :ARG1 (s55x12 / 不解-01
                :ARG0 s55i2
                :ARG1 (s55u / umr-unknown
                    :reason-of (s55x13 / 变成-01
                        :ARG0 (s55e / ethnic-group
                            :name (s55n4 / name
                                :op1 "戴"
                                :op2 "立克"))
                        :ARG1 (s55x14 / 人
                            :refer-number plural)
                        :ARG2 (s55x15 / 奴隶
                            :mod (s55x16 / 猪))
                        :aspect performance))
                :aspect state)
            :aspect performance))
    :op4 (s55x17 / 认为-01
        :ARG0 s55i2
        :ARG1 (s55h2 / have-reason-91
            :ARG1 (s55x18 / 严重-01
                :ARG0 (s55x19 / 歧视
                    :mod (s55x20 / 种族))
                :place (s55c / city
                    :name (s55n5 / name
                        :op1 "纽约"))
                :temporal (s55d / date-entity
                    :era 1930)
                :aspect state)
            :ARG2 (s55x21 / 成为-01
                :ARG0 (s55i4 / individual-person
                    :name (s55n7 / name
                        :op1 "罗所门")
                    :ARG0-of (s55x23 / 身为-01
                        :ARG1 (s55x24 / 黑人)
                        :aspect state))
                :ARG1 (s55x22 / 领袖
                    :place (s55c2 / city-district
                        :name (s55n6 / name
                            :op1 "胡佛"
                            :op2 "村")))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56a / and
    :op1 (s56x / 喜欢-01
        :ARG0 (s56i2 / individual-person
            :name (s56n2 / name
                :op1 "尼克"
                :op2 "·"
                :op3 "里昂斯")
            :ARG1-of (s56h / have-org-role-91
                :ARG2 (s56m / magazine
                    :name (s56n3 / name
                        :op1 "DVD"
                        :op2 "Talk"))))
        :ARG1 (s56x9 / 人
            :mod (s56e / ethnic-group
                :name (s56n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect state)
    :op2 (s56b / but-91
        :ARG2 (s56x2 / 指-02
            :ARG0 s56i2
            :ARG1 (s56x3 / 为主-01
                :ARG0 (s56x10 / 集
                    :mod (s56x11 / 这))
                :ARG1 (s56a2 / and
                    :op1 (s56x4 / 杀戮-01
                        :aspect process)
                    :op2 (s56x5 / 逃跑-01
                        :aspect process))
                :cause-of (s56x6 / 觉得-01
                    :ARG0 (s56x7 / 人)
                    :ARG1 (s56x8 / 沉闷)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 认为-02
        :ARG0 (s57x3 / 作者
            :ARG0-of (s57i4 / implicit-predicate
                :ARG1 (s57b / book
                    :name (s57n4 / name
                        :op1 "谁"
                        :op2 "是"
                        :op3 "博士")
                    :ARG1-of (s57i5 / identity-91
                        :ARG2 (s57b2 / book
                            :name (s57n5 / name
                                :op1 "Who"
                                :op2 "Is"
                                :op3 "the"
                                :op4 "Doctor"))))))
        :ARG1 (s57x4 / 加入-02
            :ARG1 (s57x5 / 演员
                :mod (s57c / country
                    :name (s57n / name
                        :op1 "美国"))
                :example (s57a2 / and
                    :op1 (s57i2 / individual-person
                        :name (s57n2 / name
                            :op1 "安德鲁"
                            :op2 "·"
                            :op3 "嘉菲"))
                    :op2 (s57i3 / individual-person
                        :name (s57n3 / name
                            :op1 "赖安"
                            :op2 "·"
                            :op3 "卡恩斯"))))
            :aspect performance)
        :ARG2 (s57x6 / 事
            :value 1
            :unit (s57x7 / 件)
            :ARG0-of (s57x8 / 有趣-01))
        :aspect state)
    :op2 (s57x2 / 赞许-01
        :aspect state))

# ::snt 58
# sentence level graph:
(s58b / but-91
    :ARG1 (s58x / 欣赏-01
        :ARG0 (s58x3 / 作者)
        :ARG1 (s58a / and
            :op1 (s58x4 / 企图-01
                :ARG0 (s58e / ethnic-group
                    :name (s58n / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s58x5 / 改造-01
                    :ARG1 (s58x6 / 人类)
                    :aspect process)
                :aspect state)
            :op2 (s58x7 / 设在-01
                :ARG1 (s58x8 / 背景)
                :ARG2 (s58c / city
                    :name (s58n2 / name
                        :op1 "纽约市")
                    :temporal (s58d / date-entity
                        :era (s58x9 / 大萧条)))
                :aspect state))
        :aspect state)
    :ARG2 (s58x2 / 认为-01
        :ARG0 s58x3
        :ARG1 (s58x10 / 发挥-01
            :ARG0 (s58i2 / individual-person
                :name (s58n3 / name
                    :op1 "雷娜"))
            :ARG1 s58a
            :mod (s58x11 / 好好)
            :cause-of (s58x12 / 不足-01
                :ARG0 (s58x13 / 深度
                    :possessor (s58x14 / 故事))
                :aspect state)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59x / 满意-01
    :ARG0 (s59p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s59x2 / 集
        :mod (s59x3 / 这))
    :mod (s59x4 / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1i4 :overlap s1x)
        (s1x :overlap s1d)
        (s2x2 :overlap s2x6)
        (s2x6 :overlap s2x7)
        (s2h :overlap s2x2)
        (s2x7 :overlap s2x4)
        (document-creation-time :before s2x2)
        (s3x :overlap s3x2)
        (s3x2 :overlap s3x3)
        (s3x3 :overlap s3x4)
        (s3x4 :after s3x5)
        (s3x5 :after s3x13)
        (document-creation-time :before s3x)
        (s4x :overlap s4x6)
        (s4x :overlap s4x8)
        (document-creation-time :before s4x)
        (s3x :overlap s5x2)
        (s5x2 :overlap s5x3)
        (document-creation-time :before s5x)
        (s5x2 :after s6x)
        (s6x :overlap s6x3)
        (s7x :before s7x4)
        (s7x4 :after s7x5)
        (s7x4 :overlap s7x5)
        (s7x :before s7x2)
        (s6x :after s7x)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x :after s8x3)
        (s8x3 :overlap s8x5)
        (s8x :after s9x)
        (s9x :after s9x6)
        (s9x6 :after s10x)
        (s10x :overlap s10x2)
        (s10x2 :before s10x17)
        (s10x2 :after s10x6)
        (s10x6 :overlap s10x7)
        (s10x7 :after s10x9)
        (s10x6 :overlap s10x11)
        (s10x6 :after s10x13)
        (s10x2 :after s11x)
        (s11x :overlap s11x2)
        (s11x :after s12x)
        (s12x :overlap s12x3)
        (s12x3 :overlap s12x4)
        (s12x4 :after s13x)
        (s13x :after s13x2)
        (s13x2 :overlap s13x7)
        (s13x2 :after s13x4)
        (s13x7 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (s13x9 :overlap s13x13)
        (s13x7 :after s14x)
        (s14x :overlap s14x3)
        (s14x3 :after s15x)
        (s15x :overlap s15x2)
        (s15x2 :overlap s15x5)
        (s15x :overlap s15x6)
        (s15x6 :after s15x7)
        (s15x7 :overlap s15x11)
        (s15x6 :overlap s15x14)
        (s15x :after s16x)
        (s16x :overlap s16x2)
        (s16x2 :before s16x6)
        (s16x2 :overlap s16x4)
        (s16x4 :after s16x8)
        (s15x :overlap s17x)
        (s17x :overlap s17x2)
        (s17x2 :before s17x5)
        (s17x5 :overlap s17x23)
        (s17x5 :overlap s17x6)
        (s17x6 :overlap s17x11)
        (s17x11 :after s17x13)
        (s17x :overlap s17x15)
        (s17x15 :overlap s17x16)
        (s17x :after s18x)
        (s18x :overlap s18x2)
        (s18x :overlap s18x3)
        (s18x3 :overlap s18x13)
        (s18x3 :before s19x)
        (s19x :after s19x2)
        (s19x :before s19x12)
        (s19x12 :overlap s19x8)
        (s19x8 :overlap s19h3)
        (s19x8 :overlap s19x5)
        (s19x :overlap s20x)
        (document-creation-time :before s21x3)
        (s21x3 :before s21x5)
        (s21x3 :after s21x)
        (s21x :overlap s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x3)
        (s22x3 :after s22x4)
        (s22x4 :overlap s22x13)
        (s22x13 :overlap s23x)
        (s23x :overlap s23x5)
        (s23x5 :overlap s23x6)
        (s22x5 :after s23x2)
        (s23x2 :before s23x9)
        (s23x9 :overlap s23x10)
        (s23x10 :after s24x)
        (s24x :after s24x2)
        (s24x2 :before s24x6)
        (s24x2 :overlap s25x)
        (s25x :after s25x4)
        (s25x :overlap s25x2)
        (s25x2 :overlap s25x7)
        (s25x9 :contained s25x7)
        (s25x2 :after s26x)
        (s26x :overlap s26x3)
        (s26x :before s26x6)
        (s26x :after s26x2)
        (s26x2 :overlap s26x8)
        (s26x8 :after s27x)
        (s27x :overlap s27x3)
        (s27x3 :before s27x6)
        (s27x3 :overlap s27x4)
        (s27x3 :after s27x8)
        (s27x8 :overlap s27x9)
        (s27x8 :before s28x)
        (s27x :overlap s28x4)
        (s27x4 :overlap s28x5)
        (s28x5 :overlap s28x6)
        (s28x :after s29x)
        (s29x :overlap s29x2)
        (s29x2 :after s29x3)
        (s29x3 :overlap s29x13)
        (s29x3 :overlap s29x8)
        (s29x8 :after s30x)
        (s30x :after s30x2)
        (s30x2 :after s30x3)
        (s30x3 :overlap s30x9)
        (document-creation-time :before s31x3)
        (s31x3 :overlap s31h2)
        (document-creation-time :before s32x)
        (s32x :overlap s32x2)
        (document-creation-time :before s33d)
        (s33x :overlap s33d)
        (document-creation-time :before s34x)
        (s34x :before s34x5)
        (s34x :overlap s34x4)
        (s34x :overlap s34x2)
        (s34x7 :overlap s34x10)
        (s34x2 :before s34x7)
        (document-creation-time :before s35x)
        (s35x :after s35x3)
        (s35x3 :after s35x4)
        (s35x4 :overlap s35x5)
        (document-creation-time :before s36x)
        (s36x :overlap s36x2)
        (s36x :overlap s36x7)
        (s36x7 :overlap s36x8)
        (s36x7 :overlap s36x13)
        (s36x13 :after s36x14)
        (document-creation-time :before s37x)
        (s37x :overlap s37x7)
        (s37x :before s37x8)
        (s36x :after s37x)
        (document-creation-time :before s38h)
        (document-creation-time :before s39x)
        (s39x :overlap s39x2)
        (s39x2 :overlap s39x19)
        (s39x19 :overlap s39x20)
        (s39x20 :overlap s39x24)
        (s39x :after s39x6)
        (document-creation-time :before s40x)
        (s40x :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x4 :before s40x6)
        (s40x6 :overlap s40x7)
        (document-creation-time :before s41x)
        (s41x :overlap s41x6)
        (document-creation-time :before s42x)
        (s42x :overlap s42x3)
        (s42x3 :overlap s42x4)
        (s42x4 :overlap s42x7)
        (document-creation-time :before s43x)
        (s43x :overlap s43x2)
        (s43x2 :overlap s43x3)
        (s43x :overlap s43x4)
        (document-creation-time :before s44x)
        (s44x :before s44x5)
        (s44x5 :overlap s44x7)
        (s44x7 :overlap s44x8)
        (s1x :after s47x)
        (document-creation-time :before s48x9)
        (s48x9 :overlap s48x11)
        (s48x9 :after s48x3)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x5)
        (document-creation-time :before s49x3)
        (s49x2 :after s50x)
        (s50x :overlap s50x4)
        (s50x :overlap s50x9)
        (document-creation-time :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :overlap s51x5)
        (s51x3 :overlap s51x8)
        (s52d :overlap s52x)
        (document-creation-time :before s52d)
        (s52x :overlap s52x2)
        (s52x2 :overlap s52x5)
        (s52x2 :overlap s52x6)
        (document-creation-time :before s53x6)
        (s53x6 :overlap s53x)
        (document-creation-time :before s54x16)
        (s54x16 :overlap s54x)
        (s54x :overlap s54x2)
        (s54x :overlap s54x4)
        (s54x :overlap s54x8)
        (s54x8 :overlap s54h)
        (s54x8 :overlap s54x15)
        (document-creation-time :before s55x4)
        (s55x4 :overlap s55x)
        (s55x :overlap s55x7)
        (s55x :overlap s55x2)
        (s55x :overlap s55x11)
        (s55x11 :overlap s55x12)
        (s55x12 :overlap s55x13)
        (s55x11 :overlap s55x17)
        (s55x17 :overlap s55x18)
        (s55x18 :overlap s55x21)
        (s55x21 :overlap s55x23)
        (document-creation-time :before s56x)
        (s56x :overlap s56x2)
        (s56x2 :overlap s56x3)
        (s56x3 :before s56x6)
        (document-creation-time :before s57x)
        (s57x :before s57x4)
        (s57x :overlap s57x8)
        (s57x2 :overlap s58x)
        (s58x :before s58x4)
        (s58x4 :overlap s58x5)
        (s58x4 :overlap s58x7)
        (s58x :overlap s58x2)
        (s58x2 :before s58x10)
        (s58x10 :after s58x12)
        (s58x2 :overlap s59x))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2h)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x4)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x2)
        (root :modal author)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x8)
        (root :modal author)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x3)
        (root :modal author)
        (author :full-affirmative s9i4)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x6)
        (author :full-affirmative s10i5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x17)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x3)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :partial-affirmative s13x4)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (root :modal author)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x11)
        (author :full-affirmative s15x16)
        (author :full-affirmative s15x17)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x8)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x2)
        (root :modal author)
        (author :full-affirmative s17x2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x23)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x13)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x15)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19h2)
        (author :full-affirmative s19x2)
        (author :full-negative s19x7)
        (author :full-affirmative s19x12)
        (author :full-affirmative s19x10)
        (author :full-affirmative s19h3)
        (author :full-affirmative s19x8)
        (author :full-negative s19x5)
        (root :modal author)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x10)
        (author :full-affirmative s22x2)
        (author :full-negative s22x3)
        (author :full-affirmative s22x13)
        (author :full-affirmative s22x4)
        (root :modal author)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x2)
        (root :modal author)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x3)
        (author :full-negative s27x9)
        (author :full-affirmative s27x8)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x10)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28h)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x3)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x2)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x3)
        (author :full-negative s31i2)
        (author :full-affirmative s31h2)
        (root :modal author)
        (author :full-affirmative s32i3)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-negative s33i2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x11)
        (root :modal author)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x10)
        (author :full-affirmative s34x7)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x10)
        (author :full-affirmative s35x3)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35h)
        (root :modal author)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x8)
        (author :full-affirmative s36x7)
        (author :partial-affirmative s36x14)
        (author :neutral-affirmative s36x14)
        (author :full-affirmative s36h)
        (root :modal author)
        (author :full-affirmative s37x8)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x9)
        (root :modal author)
        (author :full-affirmative s38h)
        (root :modal author)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x30)
        (author :full-affirmative s39i7)
        (author :full-affirmative s39x24)
        (author :full-negative s39x20)
        (author :full-affirmative s39x19)
        (author :full-affirmative s39h)
        (root :modal author)
        (author :full-affirmative s40x8)
        (author :full-affirmative s40x7)
        (author :full-affirmative s40x5)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x6)
        (author :full-affirmative s40x4)
        (root :modal author)
        (author :full-affirmative s41x)
        (author :full-affirmative s41x6)
        (root :modal author)
        (author :full-affirmative s42x3)
        (author :full-affirmative s42x)
        (author :full-affirmative s42i3)
        (author :full-affirmative s42x7)
        (author :full-affirmative s42x4)
        (root :modal author)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x3)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x4)
        (root :modal author)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x8)
        (author :full-affirmative s44x7)
        (author :full-affirmative s44x5)
        (root :modal author)
        (author :neutral-affirmative s45x)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x8)
        (author :full-affirmative s45h)
        (root :modal author)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46x)
        (author :full-affirmative s46x3)
        (root :modal author)
        (author :full-affirmative s47x4)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x12)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x8)
        (author :full-affirmative s48i3)
        (author :full-affirmative s48i2)
        (root :modal author)
        (author :full-affirmative s49x6)
        (author :full-affirmative s49x4)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x9)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49e)
        (root :modal author)
        (author :full-affirmative s50x7)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x9)
        (author :full-affirmative s50x)
        (root :modal author)
        (author :full-affirmative s51x2)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x4)
        (author :full-negative s51x8)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51i2)
        (root :modal author)
        (author :full-affirmative s52x)
        (author :full-affirmative s52x5)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x6)
        (root :modal author)
        (author :full-affirmative s53x6)
        (author :full-affirmative s53i2)
        (author :full-affirmative s53x)
        (root :modal author)
        (author :full-affirmative s54h3)
        (author :full-affirmative s54x16)
        (author :full-affirmative s54x2)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-negative s54x13)
        (author :full-affirmative s54x15)
        (author :full-affirmative s54h)
        (author :full-affirmative s54x8)
        (root :modal author)
        (author :full-affirmative s55i3)
        (author :full-affirmative s55x4)
        (author :full-affirmative s55x7)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x13)
        (author :full-affirmative s55x12)
        (author :full-affirmative s55x11)
        (author :full-affirmative s55x18)
        (author :full-affirmative s55x23)
        (author :neutral-negative s55x21)
        (author :full-affirmative s55h2)
        (author :full-affirmative s55x17)
        (root :modal author)
        (author :full-affirmative s56x)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56x6)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (author :full-affirmative s58x5)
        (author :full-affirmative s58x4)
        (author :full-affirmative s58x7)
        (author :full-affirmative s58x)
        (author :full-negative s58x10)
        (author :full-affirmative s58x12)
        (author :full-negative s58x10)
        (author :full-affirmative s58x2)
        (root :modal author)
        (author :partial-negative s59x)
        (author :partial-negative s59x))
    :coref ((s1s :same-entity s3x6)
        (s2x5 :same-entity s3x15)
        (s2i4 :same-entity s3i4)
        (s3x6 :same-entity s4x3)
        (s3s2 :same-entity s5x5)
        (s3s2 :same-entity s5x5)
        (s3x15 :same-entity s5x7)
        (s3i4 :same-entity s5i3)
        (s3b :same-entity s5b)
        (s7e :subset-of s7x9)
        (s5x7 :same-entity s7x10)
        (s3e :same-entity s7e)
        (s7x9 :same-entity s8p)
        (s7e :same-entity s8e)
        (s7x9 :same-entity s9p)
        (s8e :same-entity s9e)
        (s9i3 :same-entity s10i2)
        (s9e :same-entity s10e)
        (s10x9 :same-event s11t)
        (s10i2 :same-entity s11p)
        (s5a :same-entity s11x3)
        (s10e :same-entity s11e)
        (s11x3 :same-entity s12x5)
        (s12x2 :same-entity s13x3)
        (s11i2 :same-entity s13i3)
        (s11e :same-entity s13e)
        (s13x4 :same-event s13x10)
        (s13x3 :same-entity s14x6)
        (s10i2 :same-entity s14i2)
        (s13i2 :same-entity s14p)
        (s13e :same-entity s14e)
        (s14i2 :same-entity s15i2)
        (s14x6 :same-entity s15x3)
        (s14x3 :same-entity s15x)
        (s15x3 :same-entity s16x3)
        (s15i2 :same-entity s16i2)
        (s15e :same-entity s16e)
        (s16x :same-event s17i2)
        (s16i2 :same-entity s17i3)
        (s14b :same-entity s17b)
        (s5c :same-entity s17c)
        (s16e :same-entity s17e)
        (s17i3 :same-entity s18i2)
        (s17x14 :same-entity s18x10)
        (s18i2 :same-entity s19i2)
        (s17e :same-entity s19e)
        (s18x3 :same-event s19i3)
        (s19i2 :same-entity s20i2)
        (s19e :same-entity s20p)
        (s13i3 :same-entity s21i2)
        (s16x3 :same-entity s21x4)
        (s17b :same-entity s21b)
        (s13c2 :same-entity s21c2)
        (s21x4 :same-entity s22x6)
        (s21x5 :same-entity s22x9)
        (s17x7 :same-entity s22x11)
        (s22x6 :same-entity s23x7)
        (s21i2 :same-entity s23i3)
        (s19e :same-entity s23e)
        (s23x7 :same-entity s24x3)
        (s17x17 :same-entity s24x7)
        (s23e :same-entity s24e)
        (s24x3 :same-entity s25x3)
        (s23e :same-entity s25e)
        (s21i3 :same-entity s25i2)
        (s25e :same-entity s26e)
        (s25x3 :same-entity s26x4)
        (s19i2 :same-entity s26i2)
        (s26e :same-entity s27e)
        (s24x6 :same-event s27x6)
        (s26x4 :same-entity s27x5)
        (s26x2 :same-event s27x2)
        (s27x5 :same-entity s28x2)
        (s26i2 :same-entity s28i2)
        (s27x6 :same-event s28x10)
        (s27e2 :same-entity s28e)
        (s27e2 :same-entity s29e)
        (s28x2 :same-entity s30x6)
        (s21i3 :same-entity s30i2)
        (s23i3 :same-entity s30i3)
        (s1s :same-entity s31x)
        (s28x10 :subset-of s31x3)
        (s29e :same-entity s31e)
        (s31e :same-entity s32e)
        (s21b :same-entity s33b)
        (s1s2 :same-entity s33s2)
        (s3e :same-entity s33e)
        (s30x6 :same-entity s34x6)
        (s30i2 :same-entity s34i2)
        (s23i3 :same-entity s34i3)
        (s34x5 :same-event s34x7)
        (s34x7 :same-event s34x10)
        (s1s :same-entity s35s)
        (s35s :same-entity s36x4)
        (s36x13 :same-event s37t)
        (s36x4 :same-entity s37x14)
        (s37x14 :same-entity s38x5)
        (s37i2 :same-entity s39i3)
        (s13c2 :same-entity s39c)
        (s36i2 :same-entity s39i6)
        (s1s2 :same-entity s39x29)
        (s34i2 :same-entity s40i2)
        (s5b :same-entity s40b)
        (s33e :same-entity s40e)
        (s39h :same-event s40i4)
        (s38x5 :same-entity s41x4)
        (s6p :same-entity s41p)
        (s5b :same-entity s41b)
        (s30w :same-entity s41w)
        (s5c :same-entity s41c)
        (s39c :same-entity s43c2)
        (s1s :same-entity s44x3)
        (s40b :same-entity s45b)
        (s43c2 :same-entity s45c)
        (s41p :same-entity s45p)
        (s41w :same-entity s46w)
        (s45b :same-entity s46b2)
        (s45a :same-event s46i2)
        (s46w :same-entity s48w)
        (s28i2 :same-entity s49i4)
        (s48e :same-event s49i2)
        (s49x5 :same-entity s50x2)
        (s49x6 :same-event s50x10)
        (s45p :same-entity s51p)
        (s1s :same-entity s52s)
        (s1x :same-event s52x)
        (s52s :same-entity s53x7)
        (s53x7 :same-entity s54x18)
        (s2i7 :same-entity s54i2)
        (s2i6 :same-entity s54i3)
        (s3e :same-entity s54e)
        (s54x18 :same-entity s55x8)
        (s34i3 :same-entity s55i5)
        (s54e :same-entity s55e)
        (s54x5 :same-entity s55x15)
        (s13i2 :same-entity s55i4)
        (s45c :same-entity s55c2)
        (s55e :same-entity s56e)
        (s1s :same-entity s56x10)
        (s57x3 :same-entity s58x3)
        (s56e :same-entity s58e)
        (s5c :same-entity s58c)
        (s39i3 :same-entity s58i2)
        (s58x3 :same-entity s59p)
        (s56x10 :same-entity s59x2)))

### Differences between run 1 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: 播放-01 :ARG0 company; company; company :name name
  you have, the gold does not: 播放-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; individual-person :subtraction and; and :op1 博士; 饰演-01 :aspect performance; and :op2 individual-person; individual-person :mod 固有; individual-person; 扮演-01 :aspect performance; 出演-01 :ARG0 individual-person; 出演-01; 出演-01 :aspect performance; have-91 :ARG1 戏份; 重-02 :ARG0 戏份 ... (3 more)
  you have, the gold does not: have-91 :ARG1 人; 出演-00 :ARG0 人; 人; have-91 :ARG2 戏份; 戏份 :mod 很重; 很重; subtract-91 :ARG1 have-91; subtract-91; subtract-91 :ARG2 and; and :op1 饰演-01; 饰演-01 :mod 固有; 饰演-01 :aspect state; and :op2 扮演-01; 扮演-01 :aspect state ... (1 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 继承-01 :aspect performance; 改造-01 :aspect process; 改造-01 :medium building; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 阻止-02 :reason 合作-01; 阻止-02 :aspect performance; 讲述-01 :aspect performance
  you have, the gold does not: 继承-01 :aspect state; 改造-01 :path building; 改造-01 :aspect performance; consecutive :op2 阻止-01; 阻止-01; 阻止-01 :ARG0 人; 人; 人 :quant 众; 众; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :mod 成功; 阻止-01 :manner 合作-01; 阻止-01 :aspect performance ... (1 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共; 为主-01 :ARG0 评价; 评价
  you have, the gold does not: 收看-01 :ARG0 人; 收看-01 :ARG1 集; 吸引-02 :mod 共; 为主-01 :ARG0 评价-02; 评价-02; 评价-02 :aspect state
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: and :op1 individual-person; and :op2 博士
  you have, the gold does not: and :op1 博士; and :op2 individual-person
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91 :ARG2 出现-01; 失踪-01 :aspect state
  you have, the gold does not: but-91 :ARG1 出现-01; 失踪-01 :aspect performance
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 余下-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; person; person :refer-person 3rd; person :refer-number plural; identity-91 :aspect state; name; 余下-01 :aspect performance ... (1 more)
  you have, the gold does not: 人 :refer-person 3rd; 人 :refer-number plural; 余下-01 :mod 仅; 仅; 余下-01 :aspect state
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 掳走-01 :purpose 壮大-01; 势力 :mod person; 壮大-01 :aspect process; 合成-01 :result 人
  you have, the gold does not: 合成-01 :ARG2 人; consecutive :purpose 壮大-01; 壮大-01 :ARG0 person; 势力 :possessor person; 壮大-01 :aspect performance
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: 改造-01 :ARG1 人类; identity-91 :ARG1 人类; identity-91 :ARG0 individual-person; identity-91 :ARG0 富商; 推举-01 :ARG1 人类
  you have, the gold does not: 改造-01 :ARG1 individual-person; identity-91 :ARG2 人类; identity-91 :ARG1 individual-person; identity-91 :ARG2 富商; 改造-01 :mod 已; 已; 推举-01 :ARG1 individual-person
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: and :op1 称-02; identity-91 :ARG0 感情; 体验 :possessor ethnic-group; 称-02 :aspect performance; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG0 认为-01; 拥有-01 :ARG0 individual-person; individual-person; 感情; 拥有-01 :aspect process; have-reason-91 :ARG1 提倡-01; 提倡-01 :ARG1 合为-01; 合为-01 ... (15 more)
  you have, the gold does not: consecutive; consecutive :op1 称-02; identity-91 :ARG2 感情; 称-02 :aspect state; consecutive :op2 认为-01; 拥有-01 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; 拥有-01 :aspect state; consecutive :op3 提倡-01; 提倡-01 :ARG1 合为一-00 ... (4 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 打算-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 合成-01 :ARG0 person; 合成-01 :result 人; 合成-01 :aspect process; 打算-01 :purpose thing; 打算-01 :aspect endeavor
  you have, the gold does not: 打算-01 :ARG0 individual-person; name :op1 "格拉斯"; 合成-01 :ARG0 individual-person; individual-person; individual-person :name name; 合成-01 :ARG2 人; name; 合成-01 :aspect performance; 打算-01 :reason thing; 打算-01 :aspect state
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01 :aspect performance; and :op2 协助-02
  you have, the gold does not: consecutive; consecutive :op1 同意-01; 同意-01 :aspect state; consecutive :op2 利用-01; 利用-01; 利用-01 :ARG0 博士; 利用-01 :ARG1 协助-02; 利用-01 :aspect performance
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: 发动-01 :ARG1 袭击; 袭击; 袭击 :quant 1; 袭击 :unit 场; 发动-01 :aspect process; consecutive :op3 but-91; 认为-01 :ARG0 s13i2; s13i2; 认为-01 :ARG1 可-02; 可-02; 可-02 :ARG0 化解-01; 危机 :mod 这; 这; 危机 :unit 场 ... (4 more)
  you have, the gold does not: but-91 :ARG1 consecutive; 回到-01 :ARG0 and; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :quant 1; 袭击-01 :unit 场; 袭击-01 :aspect performance; 发动-01 :aspect performance; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 化解-01; 化解-01 :ARG0 individual-person; 危机 :mod 这场; 这场; 谈判-01 :aspect performance ... (2 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; and :op2 带到-01; 带到-01 :ARG0 ethnic-group; 实验室 :place building; and :manner 不料
  you have, the gold does not: contrast-91; contrast-91 :op1 杀害-01; 杀害-01 :mod 也; 也; 杀害-01 :mod 不料; contrast-91 :op2 带到-01; 带到-01 :ARG0 戴立克; 戴立克; 戴立克 :mod 一众; 一众; building :part 实验室; 带到-01 :mod 则; 则
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and :op1 继续-01; 继续-01 :ARG0 individual-person; 游说-01 :ARG2 计划; 计划; 计划 :mod 合成-01; 合成-01 :aspect process; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01; 退而求其次-01; 退而求其次-01 :ARG0 individual-person; 退而求其次-01 :aspect performance; and :op3 consecutive ... (24 more)
  you have, the gold does not: consecutive :op1 继续-01; 游说-01 :ARG2 计划-01; 计划-01; 计划-01 :ARG0 individual-person; 计划-01 :topic 合成-01; 合成-01 :aspect performance; 计划-01 :aspect state; 游说-01 :aspect activity; 继续-01 :aspect activity; consecutive :op2 退而求其次-00; 退而求其次-00; 退而求其次-00 :ARG0 individual-person; 退而求其次-00 :aspect performance; consecutive :op3 指-02 ... (22 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and; and :op1 同意-01; and :op2 协助-02; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 人 :mod planet; planet; planet :name name; name; name :op1 "地球"; 成为-01 :ARG2 注入-01; 协助-02 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 同意-01; consecutive :op2 协助-02; 注入-01 :ARG0 individual-person; 注入-01 :ARG1 DNA; DNA; DNA :possessor ethnic-group; 人 :mod 地球; 地球; 协助-02 :aspect performance; consecutive :op3 令-01; 令-01; 令-01 :ARG0 注入-01; 令-01 :ARG1 人 ... (2 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and; and ... (27 more)
  you have, the gold does not: 解释-01 :ARG1 and; and :op1 需要-02; 需要-02; 需要-02 :ARG0 基因工程; 基因工程; 基因工程 :mod 这; 这; 需要-02 :ARG2 能源; 能源; 能源 :quant 大量; 大量; 需要-02 :aspect state; and :op2 consecutive; consecutive ... (15 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :temporal 时; 时; 时 :mod 这; 这; 人 :refer-number plural; 等待-01 :temporal 正在; and :op3 发现-01; 发现-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG0 基因; 基因
  you have, the gold does not: and :op1 and; and; 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 完成-01 :aspect performance; 人 :quant 众; 众; 来临-01 :aspect performance; 等待-01 :mod 正在; 等待-01 :aspect process; and :op2 发现-01; 发现-01 :ARG1 出现异常-00 ... (4 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; 变成-01 :aspect process; have-reason-91 :ARG2 and; and :op1 怀疑-01; 怀疑-01 :ARG0 其余; 其余 :part ethnic-group; and :op2 认为-01 ... (13 more)
  you have, the gold does not: have-reason-91 :ARG2 consecutive; consecutive; consecutive :op1 产生-01; 产生-01; 产生-01 :ARG0 ethnic-group; ethnic-group :part 其余; 产生-01 :ARG1 怀疑-01; 怀疑-01 :ARG0 ethnic-group; 产生-01 :mod 已; 已; 产生-01 :aspect performance; consecutive :op2 认为-01; 认为-01 :ARG1 and; and :op1 偏软-01 ... (22 more)
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; 明白-01 :aspect state; consecutive :op2 走到-01; 走到-01; 走到-01 :ARG0 and; 走到-01 :ARG1 天台; 天台 :place building; 走到-01 :aspect performance
  you have, the gold does not: 指示-02 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 指示-02 :temporal 此前; 此前; 明白-01 :temporal 另一边厢; 另一边厢; 明白-01 :aspect performance; consecutive :op2 走到-00; 走到-00; 走到-00 :ARG0 and; and :op2 individual-person; 走到-00 :ARG1 天台 ... (2 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 试图-01; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process; and :op3 成功-01; 成功-01 :ARG0 拆走 ... (7 more)
  you have, the gold does not: consecutive; consecutive :op1 赶到-01; 赶到-01 :temporal 这时; 这时; consecutive :op2 试图-01; 试图-01 :ARG1 拆-01; 拆-01; 拆-01 :ARG0 博士; 拆-01 :ARG1 接收器; 拆-01 :aspect performance; consecutive :op3 and-but; and-but; and-but :op1 成功-01; 成功-01 :ARG0 博士 ... (7 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: 派出-01 :ARG1 试图-01; 杀掉-01 :aspect process; 试图-01 :aspect endeavor; 幸免于难-01 :reason and; and; and :op1 出手-01; 出手-01; 出手-01 :ARG0 individual-person; 出手-01 :aspect performance; and :op2 相救-00; 幸免于难-01 :aspect state
  you have, the gold does not: 派出-01 :ARG2 试图-01; 杀掉-01 :aspect performance; 试图-01 :aspect performance; 幸免于难-01 :cause 相救-00; 相救-00 :ARG1 博士; 幸免于难-01 :aspect performance
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: 后 :ARG0 不久; 醒来-01 :aspect state; consecutive :op2 意识-01; 意识-01; 意识-01 :ARG0 博士; 意识-01 :ARG1 改造-01; 改造-01 :ARG1 人们; 人们
  you have, the gold does not: 后 :op1 不久; 醒来-01 :aspect performance; consecutive :op2 意识到-00; 意识到-00; 意识到-00 :ARG0 博士; 意识到-00 :ARG1 改造-01; 改造-01 :ARG1 人; 人; 人 :refer-number plural; 改造-01 :aspect performance; 意识到-00 :aspect state
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 改造-01 :aspect process; have-reason-91 :ARG1 诱使-00; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; name; 诱使-00 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 深信-01; 改造-01 :aspect performance; consecutive :op2 诱使-00; 诱使-00 :aspect performance
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; consecutive :op2 舍身取命-00; 舍身取命-00 :ARG0 individual-person; consecutive :op3 救-01; 救-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1
  you have, the gold does not: and; and :op1 试图-01; 杀死-01 :aspect performance; 发现-01 :aspect performance; 试图-01 :aspect performance; and :op2 救-01; 救-01 :manner 舍身取命-00; 舍身取命-00 :aspect performance; 救-01 :aspect performance
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 令-01 :ARG0 ethnic-group; 令-01 :ARG1 ethnic-group; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克" ... (9 more)
  you have, the gold does not: but-91 :ARG1 见-01; 见-01 :ARG1 令-01; 令-01 :ARG1 戴立克; 戴立克; 改造-01 :ARG1 戴立克; 改造-01 :mod 刚; 攻击-01 :ARG0 戴立克; 攻击-01 :aspect performance; 令-01 :aspect performance; 见-01 :aspect performance; but-91 :ARG2 and; and; and :op1 服从-01; 服从-01 :ARG0 person ... (7 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: 加入-02 :ARG2 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :causer have-91; have-91; have-91 :ARG0 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 改造-01 :ARG1 ethnic-group; have-91 :ARG1 意识 ... (7 more)
  you have, the gold does not: have-reason-91 :ARG1 implicit-predicate; implicit-predicate; 加入-02 :ARG1 基因; 时间领主 :part 基因; 时间领主; 加入-02 :ARG2 基因工程; 基因工程; 加入-02 :mod 还; 还; 加入-02 :manner 悄悄地; 悄悄地; 协助-02 :ARG0 博士; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 基因工程 ... (12 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 强劲; 不敌-01 :aspect state; 全军覆没-01 :aspect state; 硕果仅存-01 :ARG0 台; 时空 :unit 个; 个; 逃到-01 :aspect process; 决定-01 :aspect state
  you have, the gold does not: 不敌-01 :ARG1 袭击-01; 袭击-01; 强劲-01 :ARG0 袭击-01; 强劲-01; 强劲-01 :aspect state; 袭击-01 :instrument 火力; 袭击-01 :aspect performance; 不敌-01 :aspect performance; 全军覆没-01 :ARG0 ethnic-group; 全军覆没-01 :aspect performance; 硕果仅存-01 :ARG1 台; 逃到-01 :ARG0 台; 逃到-01 :aspect performance; 决定-01 :aspect performance
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive :op1 道别-01; consecutive :op2 回到-01; consecutive :op3 乘坐-01; 乘坐-01 :aspect state; consecutive :op4 离开-01
  you have, the gold does not: and :op1 道别-01; and; and :op2 consecutive; consecutive :op1 回到-01; consecutive :op2 乘坐-01; 乘坐-01 :aspect performance; consecutive :op3 离开-01
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: ordinal-entity :unit 次; 次; have-91 :ARG0 ethnic-group; have-91 :ARG1 计划
  you have, the gold does not: have-91 :ARG1 ethnic-group; have-91 :ARG2 计划
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 目睹-01 :mod 亲眼; 目睹-01 :aspect state
  you have, the gold does not: 目睹-01 :manner 亲眼; 目睹-01 :place 集; 集; 集 :part 系列; 系列; 系列 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 8; 目睹-01 :mod 就; 就; 目睹-01 :aspect performance
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: show :part 剧集; name :op1 异世; 异世; name :op2 奇人; 奇人; show :ord ordinal-entity; ordinal-entity :unit 部; 部; 为-02 :ARG0 show; 为-02 :ARG2 building; 到-01 :temporal show; 到-01 :mod 早; 早
  you have, the gold does not: 剧集 :ord ordinal-entity; 剧集 :mod show; name :op1 "异世"; name :op2 "奇人"; 为-02 :ARG1 剧集; 为-02 :ARG0 building; identity-91 :mod 也; 也; 到-01 :ARG0 show
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: 认识-01 :aspect state; 问-01 :temporal 时; 时; 时 :op1 闲聊-01; name :op1 "塔罗拉"; 相识-01 :ARG0 and; and; and :op1 individual-person; and :op2 博士; identity-91 :ARG1 相识-01; identity-91; identity-91 :ARG2 事; identity-91 :ARG1 事; identity-91 ... (6 more)
  you have, the gold does not: name :op1 "塔罗"; name :op2 "拉"; 认识-01 :aspect performance; 问-01 :temporal 闲聊-01; 相识-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 指-02 :aspect performance; consecutive :op3 指-01; 指-01; 指-01 :ARG0 individual-person; 指-01 :ARG2 事; 相遇-01 :ARG1 事 ... (3 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 编剧-00 :ARG1 show; 编剧-00 :aspect habitual; 出任-01 :aspect state; have-reason-91 :ARG1 交由-01; 交由-01; 交由-01 :ARG2 负责-01; 负责-01; 负责-01 :ARG1 剧本; 剧本; 集 :part 剧本; 负责-01 :aspect state ... (3 more)
  you have, the gold does not: 剧本 :possessor 集; but-91 :ARG2 and; and; and :op1 出任-01; 编剧-00 :place show; 出任-01 :aspect performance; and :op2 交-01; 交-01; 交-01 :ARG1 剧本; 交-01 :ARG2 person; person; person :refer-person 3rd; person :refer-number singular; 交-01 :mod 才 ... (1 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG0 认为-01; 认为-01 :ARG1 侧重-01; 侧重-01; 侧重-01 :ARG1 系列; 侧重-01 :ARG2 and; 侧重-01 :aspect state; 侧重-01 :mod 过于; have-reason-91 :ARG1 认为-01; 吸引-01 :ARG0 剧集; 吸引-01 :aspect state; have-reason-91 :aspect state
  you have, the gold does not: 安排-01 :temporal 同时; 同时; and :op2 认为-01; 认为-01 :ARG1 侧重于-00; 侧重于-00; 侧重于-00 :ARG0 系列; 系列 :temporal 过去; 过去; 侧重于-00 :ARG1 and; 侧重于-00 :degree 过于; 侧重于-00 :aspect state; and :op3 认为-01; 吸引-01 :ARG0 制作-01; 制作-01 ... (7 more)
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :temporal 旧时; 观看-01 :manner 特意; 观看-01 :aspect habitual; 为-02 :cause 观看-01; 为-02; 为-02 :ARG0 individual-person; 为-02 :ARG1 背景; 背景; 背景 :mod 时代; 时代; 背景 :possessor 集; 为-02 :ARG2 date-entity; date-entity; date-entity :era 大萧条 ... (3 more)
  you have, the gold does not: and; and :op1 观看-01; 电影 :mod 旧时; 观看-01 :mod 特意; 观看-01 :aspect performance; and :op2 使-00; 使-00; 使-00 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 使-00 :ARG1 individual-person; 使-00 :ARG2 把-00; 把-00 ... (18 more)
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91 :ARG0 and; 集 :part 稿; have-91 :ARG1 出入
  you have, the gold does not: have-91 :ARG1 and; 稿 :possessor 集; have-91 :ARG2 出入
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; 设在-01 :aspect state; but-91 :ARG2 认为-01; identity-91 :ARG0 individual-person; identity-91; identity-91 :ARG1 and; and :op1 制作人; 制作人; 制作人 :place 剧集; 剧集; 制作人 :mod 执行-01 ... (12 more)
  you have, the gold does not: 设在-01 :aspect performance; 打算-01 :temporal 起初; 起初; but-91 :ARG2 consecutive; consecutive; consecutive :op1 认为-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 and; and :op1 执行制作人; 执行制作人; have-org-role-91 :aspect state; 相符-01 :ARG0 风格; 风格 :possessor 爵士乐 ... (7 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 装满-01 :ARG2 building; 装满-01 :ARG1 失败品; 失败品; 实验-01 :ARG1 失败品; identity-91 :ARG0 实验-01; identity-91 :ARG1 改造-01; 改造-01 :ARG2 人; 人; 人 :mod ethnic-group ... (5 more)
  you have, the gold does not: and :op1 删除-01; identity-91 :ARG1 情节; identity-91 :ARG2 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :quant 1; 笼子 :unit 个; 个; 装满-01 :ARG0 笼子; 装满-01 :ARG1 品; 品; 品 :mod 失败; 失败; 品 :topic 实验-01 ... (4 more)
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 包括-01 :ARG0 镜头
  you have, the gold does not: 取景-01 :ARG0 镜头; 取景-01 :mod 都; 都; and :op2 包括-01; 包括-01 :ARG0 city
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; but-91 :ARG1 完成-01; 拍摄-01 :place 外景; temporal-quantity :mod 只
  you have, the gold does not: have-concession-91; have-concession-91 :ARG1 完成-01; 拍摄-01 :mod 外景; 完成-01 :mod 只; have-concession-91 :ARG2 众多-01
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 其余 :part 镜头; 充当-01 :ARG1 park; name :op1 "朗达卡嫩塔夫"
  you have, the gold does not: 取景-01 :ARG0 镜头; 镜头 :part 其余; 取景-01 :mod 则; 则; 充当-01 :ARG0 park; name :op1 "朗"; name :op2 "达喀尔"; name :op3 "嫩"; name :op4 "塔夫"
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 实景; 实景; 集 :part 实景; 拍摄-01 :place country; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间; identity-91 :aspect state; 考虑-01 :ARG1 需要-01 ... (3 more)
  you have, the gold does not: have-concession-91; have-concession-91 :ARG1 修改-01; 距离 :place 之间; 考虑-01 :ARG1 需要; 需要; 需要 :possessor 剧情; have-concession-91 :ARG2 实景拍摄-00; 实景拍摄-00; 实景拍摄-00 :ARG1 集; 实景拍摄-00 :place country; 实景拍摄-00 :aspect habitual
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and :op1 have-reason-91; have-reason-91 :ARG1 and; and :op1 看到-01; 看到-01 :place 中; 中; 中 :op1 剧; 看到-01 :aspect state; and :op2 but-91; but-91; but-91 :ARG2 距离-01; and; 距离-01 :ARG1 左右 ... (6 more)
  you have, the gold does not: have-reason-91 :ARG1 看到-01; 看到-01 :ARG0 person; person; person :refer-number plural; 看到-01 :manner 清楚; 清楚; 看到-01 :topic 剧; 看到-01 :aspect performance; have-reason-91 :ARG2 and; and :op1 距离-01; 距离-01 :ARG1 distance-quantity; distance-quantity :quant 2; distance-quantity :mod 左右; and :op2 错-01
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; and; work-of-art :place 剧中; 剧中; 有限-01 :mod 相当; 距离-01 :ARG1 两者; 距离-01 :ARG2 distance-quantity; distance-quantity :value 8
  you have, the gold does not: 距离-01 :place 剧; 剧; 有限-01 :degree 相当; 距离-01 :ARG0 两者; 距离-01 :ARG1 distance-quantity; distance-quantity :quant 8
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01 :ARG1 集; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 过程; 过程; 拍摄-01 :ARG1 过程; 拍摄-01 :aspect habitual; 过程 :possessor 集; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; theater :part 屋顶; theater; theater :name name; 停泊-01 :aspect process; 打算-01 :mod 原先; 改-01 :reason 考虑-01
  you have, the gold does not: building :part 屋顶; building; building :name name; 停泊-01 :aspect performance; 打算-01 :temporal 原先; 改-01 :ARG0 individual-person; 改-01 :mod 只能; 只能; 改-01 :cause 考虑-01
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; 发现-01 :aspect state; 直到 :op1 temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前; 前 :op1 拍摄-01; temporal-quantity :unit 刻; 刻; temporal-quantity :value 1
  you have, the gold does not: 准备-01 :polarity -; 直到 :op1 前一刻; 前一刻; 拍摄-01 :part 前一刻; 拍摄-01 :aspect habitual; 发现-01 :aspect performance
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 要求-01 :ARG1 演员; 要求-01 :ARG2 戴上-01; 手套 :material 皮制; 专用-01 :ARG2 烧焊; 烧焊; 戴上-01 :aspect process; 要求-01 :purpose 解决-01; 解决-01 :aspect process; 要求-01 :aspect state; 要求-01 :mod 只能
  you have, the gold does not: 要求-02; 要求-02 :ARG0 剧组; 要求-02 :ARG1 演员; 要求-02 :ARG2 戴上-01; 手套 :mod 皮制; 专用-01 :ARG2 烧焊-01; 烧焊-01; 烧焊-01 :aspect habitual; 戴上-01 :aspect performance; 要求-02 :mod 只能; 要求-02 :purpose 解决-01; 解决-01 :ARG0 剧组; 解决-01 :aspect performance; 要求-02 :aspect performance
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and; and :op1 难题; 难题 :mod 拍摄-01; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01 :ARG1 幕; 幕; 幕 :quant 1; 幕 :mod 其中; 幕 :place park; 延迟-01 :aspect state; 被迫-01 :reason 不足-01 ... (1 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 难题; 难题 :topic 拍摄-01; identity-91 :ARG2 延迟-01; 延迟-01 :ARG1 拍摄-01; 拍摄-01 :place 一幕; 一幕; 一幕 :mod 其中; 一幕 :place park; 延迟-01 :cause 不足-01; 延迟-01 :manner 被迫; 被迫; 延迟-01 :mod 就; 就 ... (2 more)
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 首播-01 :ARG0 company; company; company :name name; 吸引-02 :ARG0 show; 名列-01 :ARG0 show; 名列-01 :place 排行榜; 排行榜; 排行榜 :mod 收视; 收视; 排行榜 :temporal 星期
  you have, the gold does not: 首播-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name; 吸引-02 :ARG0 集; 集; 集 :mod 这; 这; 收看-01 :ARG0 人; 收看-01 :ARG1 集; 名列-01 :ARG0 集; 名列-01 :place 榜; 榜; 榜 :mod 收视排行; 收视排行 ... (1 more)
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: 得分-00 :aspect performance; 满意-01 :ARG0 影评人; 影评人; 满意-01 :mod 大致; and :topic 指数; 指数; 欣赏-01 :degree 指数; 欣赏-01; 欣赏-01 :aspect habitual
  you have, the gold does not: 得分-00 :topic 欣赏指数; 欣赏指数; 满意-01 :ARG0 人; 人; 影评-00 :ARG0 人; 影评-00; 影评-00 :aspect habitual; 满意-01 :manner 大致
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 company; 给-01 :ARG1 集; 给-01 :ARG2 score-on-scale-91; have-mod-91 :ARG1 score-on-scale-91; have-mod-91; have-mod-91 :ARG2 不过不失; have-mod-91 :aspect state; and :op2 欣赏-01; and :op1 反应-01; 反应-01; 反应-01 :ARG0 化学; 反应-01 :ARG1 and; 反应-01 :aspect performance ... (18 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 company; have-org-role-91 :aspect state; 给-01 :ARG1 score-on-scale-91; 给-01 :ARG2 集; 给-01 :mod 不过不失; and :op2 but-91; but-91 :ARG1 欣赏-01; and :op1 反应; 反应; 反应 :mod 化学; 反应 :possessor and; and :op2 化妆; 化妆 ... (21 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 newspaper; newspaper :ARG1 identity-91; 给-01 :ARG1 集; 给-01 :ARG2 score-on-scale-91; score-on-scale-91; score-on-scale-91 :ARG1 b; b; and :op1 作用-01; 作用-01; 作用-01 :ARG0 individual-person; 作用-01 :place 剧中; 剧中; 作用-01 :aspect performance ... (32 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 newspaper; identity-91 :ARG1 newspaper; have-org-role-91 :aspect state; 给-01 :ARG1 评分; 评分; 评分 :mod B; B; 给-01 :ARG2 集; and :op1 作用; 作用; 起到-00 :ARG1 作用; 起到-00; 起到-00 :ARG0 individual-person ... (35 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and :op1 喜欢-01; and :op2 but-91; 指-02 :ARG1 为主-01; and :op1 杀戮-01; 杀戮-01; 杀戮-01 :aspect process; and :op2 逃跑-01; 逃跑-01; 逃跑-01 :aspect process; 觉得-01 :cause 为主-01; 觉得-01; 觉得-01 :ARG0 人; 觉得-01 :ARG1 沉闷; 沉闷 ... (2 more)
  you have, the gold does not: but-91 :ARG1 喜欢-01; have-org-role-91 :aspect state; 指-02 :ARG1 and; and :op1 为主-01; and :op1 杀戮; 杀戮; and :op2 逃跑; 逃跑; and :op2 沉闷-01; 沉闷-01; 沉闷-01 :ARG0 集; 令-01 :ARG1 沉闷-01; 令-01; 令-01 :ARG2 觉得-00 ... (8 more)
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; identity-91 :ARG1 book; identity-91; identity-91 :ARG2 book; book; book :name name; name :op1 "Who"; name :op2 "Is"; name :op3 "the" ... (14 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :ARG0 作者; 认为-01 :ARG1 有趣-01; 有趣-01 :ARG0 加入-02; 演员 :place country; and :op3 等; 等; 有趣-01 :aspect state; 认为-01 :place book; book :quant 1; book :unit 本; 本; 认为-01 :aspect state ... (6 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: 改造-01 :aspect process; 企图-01 :aspect state; city :temporal date-entity; date-entity; date-entity :era 大萧条; 大萧条; 发挥-01 :ARG1 and; 发挥-01 :mod 好好; 不足-01 :cause 发挥-01
  you have, the gold does not: 改造-01 :ARG0 ethnic-group; 改造-01 :aspect performance; 企图-01 :aspect performance; city :temporal event; event; event :name name; name :op1 "大"; name :op2 "萧条"; 欣赏-01 :mod 还; 还; name; 发挥-01 :ARG1 点; 点; 点 :quant 2 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 重-02(s2)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (author :full-affirmative 阻止-02(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (individual-person(s2) :same-entity individual-person(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (吸引-02(s4) :overlap 为主-01(s4)); (继承-01(s3) :overlap 到-01(s5)); (到-01(s5) :overlap 见证-01(s5)); (show(s3) :same-entity 集(s5)); (show(s3) :same-entity 集(s5)); (到-01(s5) :after 出现-01(s6)); (出现-01(s6) :overlap 失踪-01(s6)); (发现-01(s7) :before 余下-01(s7)); (余下-01(s7) :after 逃亡-01(s7)) ... (366 more)
  you have, the gold does not: (date-entity(s1) :overlap 播放-01(s1)); (document-creation-time :before 播放-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :overlap have-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 饰演-01(s2)); (document-creation-time :overlap 继承-01(s3)); (试图-01(s3) :after 阻止-01(s3)); (author :full-affirmative 阻止-01(s3)); (document-creation-time :overlap 为主-01(s4)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 到-01(s5)); (author :full-affirmative 落成-01(s5)); (提到-01(s5) :after 出现-01(s6)); (发现-01(s7) :before 查明-01(s7)); (发现-01(s7) :after 逃亡-01(s7)); (ethnic-group(s3) :same-entity 人(s7)); (失踪-01(s6) :same-event 查明-01(s7)); (逃亡-01(s7) :after 掳走-01(s8)); (合成-01(s8) :after 改造-01(s9)); (改造-01(s3) :same-event 改造-01(s9)); (称-02(s10) :after 认为-01(s10)); (认为-01(s10) :after 提倡-01(s10)); (author :full-affirmative 合为一-00(s10)); (ethnic-group(s3) :same-entity ethnic-group(s10)); (提倡-01(s10) :after 打算-01(s11)); (individual-person(s10) :same-entity individual-person(s11)) ... (184 more)

### Differences between run 2 and the gold

Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 人; 人 :mod ethnic-group; identity-91 :aspect state; individual-person :subtraction and; and :op1 博士; 饰演-01 :aspect performance; individual-person; 扮演-01 :aspect performance; 出演-01 :ARG0 individual-person; 出演-01 ... (7 more)
  you have, the gold does not: have-91 :ARG1 人; 出演-00 :ARG0 人; individual-person :mod ethnic-group; 出演-00 :aspect state; have-91 :ARG2 戏份; 戏份 :mod 重; 重; 重 :degree intensifier; subtract-91 :ARG1 have-91; subtract-91; subtract-91 :ARG2 and; and :op1 individual-person; 饰演-01 :aspect state; 扮演-01 :aspect state
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 改造-01 :aspect process; 试图-01 :aspect performance; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 阻止-02 :reason 合作-01; 合作-01 :aspect performance; 阻止-02 :aspect performance ... (1 more)
  you have, the gold does not: 讲述-01 :ARG1 试图-01; 改造-01 :aspect performance; 试图-01 :aspect activity; 讲述-01 :aspect state; and :op3 阻止-01; 阻止-01; 阻止-01 :ARG0 人; 人; 人 :quant 众; 众; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :mod 成功; 阻止-01 :manner 合作-01 ... (2 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共; 为主-01 :ARG0 评价; 评价
  you have, the gold does not: 收看-01 :ARG0 人; 吸引-02 :mod 共; 为主-01 :ARG0 评价-01; 评价-01; 评价-01 :aspect state
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 提到-01 :ARG0 集; 集; 集 :mod 上; 上; and :op1 individual-person; and :op2 博士; 落成-01 :ARG0 building
  you have, the gold does not: 提到-01 :ARG0 上集; 上集; and :op1 博士; and :op2 individual-person; 落成-01 :ARG1 building
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91 :ARG2 出现-01
  you have, the gold does not: but-91 :ARG1 出现-01
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG1 and; and; and :op1 余下-01; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; person; person :refer-person 3rd; person :refer-number plural; identity-91 :aspect state; 余下-01 :aspect performance; and :op2 逃亡-01; 逃亡-01 :ARG0 人; 查明-01 :ARG0 博士
  you have, the gold does not: consecutive; consecutive :op1 发现-01; 发现-01 :ARG1 余下-01; 余下-01 :mod 仅; 仅; 余下-01 :aspect state; consecutive :op2 逃亡-01; 逃亡-01 :ARG0 ethnic-group
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 势力 :mod person; 合成-01 :result 人
  you have, the gold does not: 壮大-01 :ARG0 person; 势力 :possessor person; 合成-01 :ARG2 人
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: identity-91 :ARG0 individual-person; identity-91 :ARG0 富商; 推举-01 :ARG1 人类
  you have, the gold does not: identity-91 :ARG2 individual-person; identity-91 :ARG2 富商; 改造-01 :mod 已; 已; 推举-01 :ARG1 individual-person
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG1 感觉-01; 感觉-01 :ARG0 individual-person; identity-91 :ARG0 感情; 体验 :possessor ethnic-group; 感觉-01 :aspect performance; 当上-01 :ARG0 individual-person; 称-02 :aspect performance; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG0 认为-01; 认为-01 :ARG0 individual-person; 拥有-01 :ARG0 individual-person; individual-person ... (22 more)
  you have, the gold does not: 称-02 :ARG1 and; and :op1 感觉-01; 感觉-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG2 感情; 当上-01 :ARG0 person; 感觉-01 :aspect state; and :op2 认为-01; 认为-01 :ARG0 person; 拥有-01 :ARG0 ethnic-group; 拥有-01 :mod 应; 应 ... (12 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 合成-01 :result 人; 合成-01 :aspect process; 打算-01 :purpose thing; 打算-01 :aspect endeavor
  you have, the gold does not: 合成-01 :ARG2 人; 合成-01 :aspect performance; 打算-01 :reason thing; 打算-01 :aspect state
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01 :aspect performance; and :op2 协助-02; 协助-02 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 同意-01; 同意-01 :aspect state; consecutive :op2 利用-01; 利用-01; 利用-01 :ARG0 博士; 利用-01 :ARG1 协助-02; 协助-02 :aspect state; 利用-01 :aspect performance
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; consecutive :op2 告诉-01; 发动-01 :ARG1 袭击; 袭击; 袭击 :quant 1; 袭击 :unit 场; 发动-01 :aspect process; consecutive :op3 but-91; 认为-01 :ARG0 s13i2; s13i2; 认为-01 :ARG1 可-02; 可-02; 可-02 :ARG0 化解-01 ... (7 more)
  you have, the gold does not: but-91 :ARG1 告诉-01; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :quant 1; 袭击-01 :unit 场; 袭击-01 :aspect performance; 发动-01 :aspect performance; 告诉-01 :temporal 回到-01; 回到-01 :ARG0 and; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 化解-01; 危机 :mod 这场; 这场; 化解-01 :medium 谈判-01 ... (2 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; and :op2 带到-01; 实验室 :place building; and :manner 不料
  you have, the gold does not: contrast-91; contrast-91 :op1 杀害-01; 杀害-01 :mod 也; 也; 杀害-01 :mod 不料; contrast-91 :op2 带到-01; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; ethnic-group :mod 一众; 一众; building :part 实验室; name ... (2 more)
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and :op1 继续-01; 继续-01 :ARG0 individual-person; 游说-01 :ARG2 计划; 计划; 计划 :mod 合成-01; 合成-01 :aspect process; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01; 退而求其次-01; 退而求其次-01 :ARG0 individual-person; 退而求其次-01 :aspect performance; and :op3 consecutive ... (23 more)
  you have, the gold does not: consecutive :op1 继续-01; 游说-01 :ARG2 计划-01; 计划-01; 计划-01 :ARG0 individual-person; 计划-01 :ARG1 合成-01; 合成-01 :aspect performance; 计划-01 :aspect state; 游说-01 :aspect activity; 继续-01 :aspect process; consecutive :op2 指-02; 指-02; 指-02 :ARG0 individual-person; 指-02 :ARG1 and; and :op1 到-01 ... (23 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and; and :op1 同意-01; and :op2 协助-02; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 人 :mod planet; 死-01 :ARG0 人; 成为-01 :ARG2 注入-01; 协助-02 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 同意-01; consecutive :op2 协助-02; 注入-01 :ARG0 individual-person; 注入-01 :ARG1 DNA; DNA; DNA :possessor ethnic-group; 人 :place planet; 死-01 :ARG1 人; 协助-02 :aspect state; consecutive :op3 令-01; 令-01; 令-01 :ARG0 注入-01; 令-01 :ARG1 人 ... (2 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and; 以-01 :ARG0 person ... (22 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 解释-01; 解释-01 :ARG1 and; 建立-01 :place city; name :op1 "纽约"; 建立-01 :manner 身份; identity-91 :aspect state; 建立-01 :cause 需要-01; 需要-01; 需要-01 :ARG0 基因工程; 基因工程; 基因工程 :mod 这; 这 ... (9 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: and; and :op1 完成-01; 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 等待-01; 人 :refer-number plural; 来临-01 :ARG0 耀斑; 等待-01 :temporal 正在; 正在 ... (5 more)
  you have, the gold does not: consecutive; consecutive :op1 完成-01; 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 完成-01 :aspect performance; consecutive :op2 等待-01; 人 :quant 众; 众; 来临-01 :ARG1 耀斑; 来临-01 :aspect performance; 等待-01 :aspect process; consecutive :op3 发现-01 ... (7 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; 变成-01 :aspect process; 认为-01 :ARG0 ethnic-group; 认为-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG0 态度; have-mod-91 :ARG1 软 ... (6 more)
  you have, the gold does not: 怀疑-01 :mod 已; 已; 认为-01 :ARG0 其余; 认为-01 :ARG1 and; and :op1 软-01; 软-01; 软-01 :ARG0 态度; 态度 :possessor individual-person; 软-01 :mod 偏; 软-01 :aspect state; and :op2 格格不入-01; 格格不入-01 :ARG0 态度; 格格不入-01 :ARG1 作风; 作风 :possessor ethnic-group ... (26 more)
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; 明白-01 :aspect state; consecutive :op2 走到-01; 走到-01; 走到-01 :ARG0 and; 走到-01 :ARG1 天台; 天台 :place building; 走到-01 :aspect performance
  you have, the gold does not: 指示-02 :ARG1 individual-person; 指示-02 :temporal 此前; 此前; 明白-01 :mod 另一边厢; 另一边厢; 明白-01 :aspect performance; consecutive :op2 到-01; 到-01; 到-01 :ARG0 and; and :op2 individual-person; 到-01 :ARG1 天台; building :part 天台; 到-01 :manner 走-01; 走-01 ... (2 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 试图-01; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process; 试图-01 :aspect performance; and :op3 成功-01 ... (4 more)
  you have, the gold does not: consecutive; consecutive :op1 赶到-01; 赶到-01 :temporal 这时; 这时; consecutive :op2 试图-01; 试图-01 :ARG1 拆走-00; 拆走-00; 拆走-00 :ARG0 博士; 拆走-00 :ARG1 接收器; 拆走-00 :aspect performance; 试图-01 :aspect activity; consecutive :op3 昏倒-01; 昏倒-01 :cause 击-01; 昏倒-01 :substitute 成功-01 ... (2 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: 派出-01 :ARG1 试图-01; 杀掉-01 :aspect process; 试图-01 :aspect endeavor; 幸免于难-01 :reason and; and; and :op1 出手-01; 出手-01; 出手-01 :ARG0 individual-person; 出手-01 :aspect performance; and :op2 相救-00; 相救-00; 相救-00 :ARG0 individual-person; 相救-00 :aspect performance; 幸免于难-01 :aspect state
  you have, the gold does not: 派出-01 :ARG2 试图-01; 杀掉-01 :aspect performance; 试图-01 :aspect activity; 幸免于难-01 :cause 救-01; 救-01; 救-01 :ARG0 individual-person; 救-01 :ARG1 博士; 救-01 :manner 出手; 出手; 救-01 :aspect performance; 幸免于难-01 :aspect performance
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: 后 :ARG0 不久; 醒来-01 :aspect state; 改造-01 :ARG1 人们; 人们
  you have, the gold does not: 后 :op1 不久; 醒来-01 :aspect performance; 改造-01 :ARG1 人; 人; 人 :refer-number plural; 改造-01 :aspect performance; 意识-01 :aspect performance
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 改造-01 :aspect process; have-reason-91 :ARG1 诱使-00; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; name; 诱使-00 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 深信-01; 改造-01 :aspect performance; consecutive :op2 诱使-00; 诱使-00 :aspect performance
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; consecutive :op2 舍身取命-00; 舍身取命-00 :ARG0 individual-person; consecutive :op3 救-01; 救-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1
  you have, the gold does not: and; and :op1 试图-01; 杀死-01 :aspect performance; 发现-01 :aspect performance; 试图-01 :aspect activity; and :op2 救-01; 救-01 :manner 舍身取命-00; 救-01 :aspect performance
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01; 见-01 :ARG0 ethnic-group; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 攻击-01 :aspect process; 令-01 :aspect endeavor; but-91 :ARG1 开火-01
  you have, the gold does not: but-91 :ARG1 令-01; 攻击-01 :aspect performance; 令-01 :aspect performance; but-91 :ARG2 开火-01
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91 :ARG2 加入-02; 加入-02 :ARG2 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :causer have-91; have-91 :ARG0 ethnic-group; have-91 :ARG1 意识; 反抗-01 :aspect habitual; 进入-01 :ARG1 工程; 工程; 工程 :mod 基因; 基因 ... (1 more)
  you have, the gold does not: have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 令-01; 令-01; 令-01 :ARG0 加入-02; 加入-02 :ARG1 基因; 基因 :possessor ethnic-group; name :op1 "时间"; name :op2 "领主"; 加入-02 :manner 悄悄地; 悄悄地; 加入-02 :mod 还; 还; 协助-02 :ARG0 博士 ... (14 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 不敌-01 :aspect state; consecutive :op2 全军覆没-01; 全军覆没-01 :aspect state; consecutive :op3 决定-01; 决定-01 :ARG0 台; 台 :quant 1; 硕果仅存-01 :ARG0 台; 决定-01 :ARG1 逃到-01 ... (4 more)
  you have, the gold does not: and; and :op1 不敌-01; 不敌-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :instrument 火力; 火力 :mod 强劲; 袭击-01 :aspect performance; 不敌-01 :aspect performance; and :op2 全军覆没-01; 全军覆没-01 :ARG0 ethnic-group; 全军覆没-01 :aspect performance; and :op3 决定-01; 决定-01 :ARG0 ethnic-group; ethnic-group ... (13 more)
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: consecutive :op3 乘坐-01; 乘坐-01 :aspect state; consecutive :op4 离开-01
  you have, the gold does not: consecutive :op3 离开-01; 离开-01 :manner 乘坐-01; 乘坐-01 :aspect performance
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: have-91 :ARG0 ethnic-group; have-91 :ARG1 计划; have-91 :place show
  you have, the gold does not: have-91 :ARG1 ethnic-group; have-91 :ARG2 计划; have-91 :topic show
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 成为-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 女子; 目睹-01 :mod 亲眼; 目睹-01 :aspect state
  you have, the gold does not: 目睹-01 :ARG0 implicit-argument; implicit-argument; 成为-01 :ARG0 女子; identity-91 :ARG1 女子; identity-91 :ARG2 individual-person; 目睹-01 :place 集; 集; 集 :quant 1; 集 :part 系列; 系列; 系列 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 8; 目睹-01 :manner 亲眼 ... (3 more)
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: show :part 剧集; name :op1 异世; 异世; name :op2 奇人; 奇人; show :ord ordinal-entity; 为-02 :ARG0 show; 为-02 :ARG2 building; 到-01 :temporal show; 到-01 :mod 早; 早; 对手 :possessor person; person; person :refer-number singular ... (1 more)
  you have, the gold does not: 剧集 :ord ordinal-entity; 剧集 :mod show; name :op1 "异世"; name :op2 "奇人"; 为-02 :ARG1 剧集; 为-02 :ARG0 building; identity-91 :mod 也; 也; 到-01 :ARG0 博士; 博士; 到-01 :place show; 对手 :possessor 博士; identity-91 :mod 正是; 正是
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: 问-01 :temporal 时; 时; 时 :op1 闲聊-01; name :op1 "塔罗拉"; 相识-01 :ARG0 and; and; and :op1 individual-person; and :op2 博士; identity-91 :ARG2 事; 事; identity-91 :ARG1 事; identity-91; ordinal-entity :unit 次; 次 ... (4 more)
  you have, the gold does not: name :op1 "塔罗"; name :op2 "拉"; 问-01 :temporal 闲聊-01; 相识-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 相识-01 :aspect state; 指-02 :aspect performance; consecutive :op3 identity-91; 相遇-01 :place show; 相遇-01 :aspect performance; identity-91 :aspect state
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: show :part 剧本; 编写-01 :mod 原本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 编剧-00 :aspect habitual; 出任-01 :aspect state; have-reason-91 :ARG1 交由-01; 交由-01; 交由-01 :ARG2 负责-01; 负责-01 :ARG1 剧本; 集 :part 剧本; 交由-01 :mod 才; 交由-01 :aspect performance ... (1 more)
  you have, the gold does not: 剧本 :possessor show; 编写-01 :temporal 原本; but-91 :ARG2 consecutive; consecutive; consecutive :op1 出任-01; 编剧-00 :ARG0 individual-person; 编剧-00 :aspect state; 出任-01 :aspect performance; consecutive :op2 交-01; 交-01; 交-01 :ARG1 剧本; 剧本 :possessor 集; 交-01 :ARG2 负责-01; 负责-01 :ARG0 implicit-argument ... (3 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG0 认为-01; 侧重-01 :mod 过于; have-reason-91 :ARG1 认为-01; 吸引-01 :ARG0 剧集; 吸引-01 :aspect state; have-reason-91 :aspect state
  you have, the gold does not: 安排-01 :temporal 同时; 同时; and :op2 认为-01; 系列 :mod 过去; 过去; 侧重-01 :degree 过于; and :op3 认为-01; 吸引-01 :ARG0 制作-01; 制作-01; 制作-01 :ARG1 剧集; 有关-01 :ARG0 剧集; 有关-01; 有关-01 :ARG2 过凡; 过凡 ... (7 more)
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :mod 怪兽; 电影 :temporal 旧时; 观看-01 :aspect habitual; 为-02 :cause 观看-01; 为-02 :ARG0 individual-person; 为-02 :ARG1 背景; 背景; 背景 :mod 时代; 时代; 背景 :possessor 集; 为-02 :ARG2 date-entity; date-entity; date-entity :era 大萧条; 大萧条 ... (1 more)
  you have, the gold does not: and; and :op1 观看-01; 电影 :mod 旧时; 电影 :topic 怪兽; 观看-01 :aspect performance; and :op2 令-01; 令-01; 令-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 令-01 :ARG1 individual-person; 令-01 :ARG2 为-02; 为-02 :ARG0 event ... (12 more)
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91 :ARG0 and; 集 :part 稿; have-91 :ARG1 出入
  you have, the gold does not: have-91 :ARG1 and; 稿 :possessor 集; have-91 :ARG2 出入
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; 打算-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG0 individual-person; 设在-01 :ARG1 背景; 设在-01 :ARG2 内; 设在-01 :aspect state; but-91 :ARG2 认为-01; identity-91 :ARG0 individual-person; identity-91 :ARG1 and; 制作人 :place 剧集 ... (18 more)
  you have, the gold does not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 but-91; 打算-01 :ARG1 设-01; 设-01; 设-01 :ARG1 背景; 设-01 :ARG3 内; 设-01 :aspect performance; 打算-01 :temporal 起初; 起初; but-91 :ARG2 consecutive; consecutive; consecutive :op1 认为-01 ... (17 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 装满-01 :ARG2 building; 装满-01 :ARG1 失败品; 失败品; 实验-01 :ARG1 失败品; 实验-01; 实验-01 :aspect performance; identity-91 :ARG0 实验-01; identity-91 :ARG1 改造-01; 改造-01 :ARG2 人
  you have, the gold does not: identity-91 :ARG1 情节; identity-91 :ARG2 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :quant 1; 笼子 :unit 个; 个; 装满-01 :ARG1 笼子; 装满-01 :ARG2 品; 品; 品 :mod 失败; 失败; 品 :mod 实验; 实验 ... (5 more)
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: and :op1 取景-01; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 集 :part 镜头; and
  you have, the gold does not: 取景-01 :ARG0 镜头; 镜头 :possessor 集; 取景-01 :mod 都; 都
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; but-91 :ARG1 完成-01; 拍摄-01 :place 外景; temporal-quantity :mod 只
  you have, the gold does not: 拍摄-01 :mod 外景; 完成-01 :mod 只; 完成-01 :mod 就; 就; 完成-01 :concession 众多-01
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 充当-01 :ARG1 park; name :op1 "朗达卡嫩塔夫"
  you have, the gold does not: 取景-01 :ARG0 其余; 取景-01 :mod 则; 则; 充当-01 :ARG0 park; name :op1 "朗"; name :op2 "达喀尔嫩"; name :op3 "塔夫"
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: 拍摄-01 :ARG1 实景; 集 :part 实景; 修改-01 :ARG1 距离; 距离; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间; 之间; 之间 :op1 地标; identity-91 :aspect state; 需要-01 :ARG1 剧情
  you have, the gold does not: 拍摄-01 :ARG1 集; 拍摄-01 :manner 实景; 修改-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 地标; 距离-01 :aspect state; 需要-01 :ARG0 剧情
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument :example and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; 看到-01 :place 中; 中; 中 :op1 剧; 看到-01 :aspect state; and :op2 but-91; but-91; but-91 :ARG2 距离-01; and; and :op2 building; 距离-01 :ARG1 左右 ... (4 more)
  you have, the gold does not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 and; 看到-01 :ARG0 implicit-argument; 看到-01 :topic 剧; 看到-01 :manner 清楚; 清楚; 看到-01 :aspect performance; and :op2 距离-01; and :op2 大厦; 大厦; 大厦 :mod 这; 距离-01 :ARG1 distance-quantity ... (4 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: work-of-art :place 剧中; 剧中; 距离-01 :ARG1 两者; 两者; 距离-01 :ARG2 distance-quantity; distance-quantity :value 8
  you have, the gold does not: 有限-01 :topic 剧; 剧; 距离-01 :ARG0 and; 距离-01 :ARG1 distance-quantity; distance-quantity :quant 8
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 过程; 过程; 过程 :mod 拍摄-01; 拍摄-01 :aspect habitual; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; 停泊-01 :aspect process; 打算-01 :mod 原先; 改-01 :reason 考虑-01
  you have, the gold does not: 停泊-01 :aspect performance; 打算-01 :temporal 原先; 改-01 :ARG0 individual-person; 改-01 :mod 只能; 只能; 改-01 :cause 考虑-01
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; 发现-01 :aspect state; 直到 :op1 temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前; 前 :op1 拍摄-01; temporal-quantity :unit 刻; 刻; temporal-quantity :value 1
  you have, the gold does not: 准备-01 :polarity -; 准备-01 :ARG0 剧组; 直到 :op1 前一刻; 前一刻; 前一刻 :op1 拍摄-01; 拍摄-01 :aspect habitual; 发现-01 :aspect performance
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 要求-01 :ARG1 演员; 要求-01 :ARG2 戴上-01; 专用-01 :ARG1 手套; 专用-01; 专用-01 :ARG2 烧焊; 烧焊; 专用-01 :aspect state; 戴上-01 :aspect process; 要求-01 :purpose 解决-01; 解决-01 :aspect process; 要求-01 :aspect state; 要求-01 :mod 只能
  you have, the gold does not: 要求-02; 要求-02 :ARG0 剧组; 要求-02 :ARG1 演员; 要求-02 :ARG2 戴上-01; 手套 :purpose 烧焊-01; 烧焊-01; 烧焊-01 :aspect habitual; 戴上-01 :aspect performance; 要求-02 :purpose 解决-01; 解决-01 :ARG0 剧组; 解决-01 :aspect performance; 要求-02 :mod 只能; 要求-02 :aspect performance
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and; and :op1 难题; 难题 :mod 拍摄-01; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 幕; 拍摄-01 :aspect habitual; 延迟-01 :aspect state; 被迫-01 :reason 不足-01; 被迫-01 :aspect state
  you have, the gold does not: exist-91; exist-91 :ARG1 难题; 难题 :topic 拍摄-01; identity-91 :ARG2 延迟-01; 延迟-01 :ARG0 幕; 延迟-01 :cause 不足-01; 延迟-01 :manner 被迫; 被迫; 延迟-01 :mod 就; 就; 延迟-01 :aspect performance; exist-91 :aspect state
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 吸引-02 :ARG0 show; 名列-01 :ARG0 show; 名列-01 :place 排行榜; 排行榜; 排行榜 :mod 收视; 收视; 排行榜 :temporal 星期
  you have, the gold does not: 吸引-02 :ARG0 集; 集; 集 :mod 这; 这; 收看-01 :ARG0 人; 名列-01 :ARG0 集; 名列-01 :place 榜; 榜; 榜 :mod 收视排行; 收视排行; 榜 :possessor 星期
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: 得分-00 :aspect performance; 满意-01 :mod 大致; and :topic 指数; 欣赏-01 :degree 指数; 欣赏-01; 欣赏-01 :aspect habitual
  you have, the gold does not: 得分-00 :topic 指数; 指数 :mod 欣赏; 欣赏; 得分-00 :aspect state; 满意-01 :manner 大致
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 company; have-mod-91 :ARG1 score-on-scale-91; have-mod-91; have-mod-91 :ARG2 不过不失; have-mod-91 :aspect state; and :op1 反应-01; 反应-01; 反应-01 :ARG0 化学; 反应-01 :ARG1 and; 反应-01 :aspect performance; and :op2 化妆-01; 化妆-01; 化妆-01 :ARG1 奴隶 ... (13 more)
  you have, the gold does not: but-91 :ARG1 and; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 company; score-on-scale-91 :mod 不过不失; and :op1 反应; 反应; 反应 :mod 化学; 反应 :possessor and; and :op2 化妆; 化妆; 化妆 :possessor 奴隶; 人性化 :possessor ethnic-group; but-91 :ARG2 and; and ... (18 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 newspaper; newspaper :ARG1 identity-91; 给-01 :ARG2 score-on-scale-91; score-on-scale-91; score-on-scale-91 :ARG1 b; b; and :op2 赞扬-02; 赞扬-02; 赞扬-02 :ARG0 individual-person; 赞扬-02 :ARG1 and; and :op1 作用-01 ... (33 more)
  you have, the gold does not: but-91 :ARG1 and; name :op1 "阿拉斯代尔"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 newspaper; identity-91 :ARG1 newspaper; 给-01 :ARG2 评分; 评分; 评分 :mod B; B; and :op2 赞扬-01; 赞扬-01; 赞扬-01 :ARG0 individual-person; 赞扬-01 :ARG1 and; and :op1 作用 ... (28 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and :op1 喜欢-01; and :op2 but-91; but-91 :ARG2 指-02; and :op1 杀戮-01; 杀戮-01; 杀戮-01 :aspect process; and :op2 逃跑-01; 逃跑-01; 逃跑-01 :aspect process; 觉得-01 :cause 为主-01; 觉得-01 :ARG1 沉闷; 沉闷; 指-02 :aspect state
  you have, the gold does not: but-91 :ARG1 喜欢-01; but-91 :ARG2 and; and :op1 指-02; and :op1 杀戮; 杀戮; and :op2 逃跑; 逃跑; 指-02 :mod 也; 也; 指-02 :aspect performance; and :op2 令-01; 令-01; 令-01 :ARG0 为主-01; 令-01 :ARG1 人 ... (6 more)
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; 认为-02 :ARG1 加入-02; 演员 :mod country; 认为-02 :ARG2 事; 事 :value 1; 认为-02 :aspect state
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :ARG0 作者; 认为-01 :ARG1 有趣-01; 事 :quant 1; identity-91 :ARG1 事; identity-91 :ARG2 加入-02; 演员 :place country; and :op3 等; 等; identity-91 :aspect state; 有趣-01 :aspect state; 认为-01 :place book; identity-91 ... (5 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: 改造-01 :aspect process; 企图-01 :aspect state; and :op2 设在-01; 设在-01; 设在-01 :ARG1 背景; 设在-01 :ARG2 city; name :op1 "纽约市"; city :temporal date-entity; date-entity; date-entity :era 大萧条; 大萧条; 设在-01 :aspect state; 认为-01 :ARG1 发挥-01; 发挥-01 :ARG1 and ... (2 more)
  you have, the gold does not: 改造-01 :ARG0 ethnic-group; 改造-01 :aspect performance; 企图-01 :aspect activity; and :op2 设-01; 设-01; 设-01 :ARG1 背景; 设-01 :ARG3 city; name :op1 "纽约"; city :temporal event; event; event :name name; name :op1 "大"; name :op2 "萧条"; 设-01 :aspect performance ... (19 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before date-entity(s1)); (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 重-02(s2)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (author :full-affirmative 阻止-02(s3)); (人(s2) :same-entity 博士(s3)); (individual-person(s2) :same-entity individual-person(s3)); (吸引-02(s4) :overlap 为主-01(s4)); (继承-01(s3) :overlap 到-01(s5)); (show(s3) :same-entity 集(s5)); (show(s3) :same-entity 集(s5)); (building(s3) :same-entity building(s5)); (出现-01(s6) :overlap 失踪-01(s6)); (发现-01(s7) :before 余下-01(s7)); (余下-01(s7) :after 逃亡-01(s7)); (余下-01(s7) :overlap 逃亡-01(s7)); (发现-01(s7) :before 后(s7)) ... (369 more)
  you have, the gold does not: (document-creation-time :before 播放-01(s1)); (date-entity(s1) :contained 播放-01(s1)); (document-creation-time :overlap have-91(s2)); (author :full-affirmative 饰演-01(s2)); (讲述-01(s3) :overlap 阻止-01(s3)); (试图-01(s3) :overlap 讲述-01(s3)); (改造-01(s3) :overlap 试图-01(s3)); (author :full-affirmative 阻止-01(s3)); (document-creation-time :overlap 为主-01(s4)); (提到-01(s5) :after 到-01(s5)); (到-01(s5) :before 见证-01(s5)); (见证-01(s5) :overlap 落成-01(s5)); (author :full-affirmative 落成-01(s5)); (查明-01(s7) :before 发现-01(s7)); (发现-01(s7) :after 逃亡-01(s7)); (逃亡-01(s7) :after 掳走-01(s8)); (合成-01(s8) :after 改造-01(s9)); (当上-01(s10) :before 感觉-01(s10)); (author :full-affirmative 合-01(s10)); (称-02(s10) :same-event 称-02(s10)); (称-02(s10) :after 打算-01(s11)); (同意-01(s12) :after 利用-01(s12)); (author :full-affirmative 利用-01(s12)); (协助-02(s12) :unspecified 逃走-01(s12)); (博士(s7) :same-entity 博士(s12)); (利用-01(s12) :after 告诉-01(s13)); (回到-01(s13) :before 告诉-01(s13)); (告诉-01(s13) :after 认为-01(s13)) ... (149 more)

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
